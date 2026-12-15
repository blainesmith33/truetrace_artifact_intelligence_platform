from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import pytest

from aletheia_forensis.quality.persist import (
    persist_quality_object,
    QualityPersistenceCollisionError,
    QualityPersistenceDeterminismError,
)


@dataclass(frozen=True)
class _StubQualityObject:
    quality_object_id: str
    payload: dict

    @classmethod
    def compute_id(cls, obj: "_StubQualityObject") -> str:
        # Deterministic for test: declared id must match recomputed id
        return obj.quality_object_id

    def to_canonical_json(self) -> str:
        # Deterministic stable JSON
        import json

        return json.dumps(self.payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def test_persist_quality_object_write_once(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    # Ensure validator (if imported) does not interfere with stub object.
    try:
        import aletheia_forensis.quality.persist as persist_mod  # noqa: F401
        monkeypatch.setattr(
            "aletheia_forensis.quality.persist.validate_quality_object",
            lambda _qo: None,
            raising=False,
        )
    except Exception:
        pass

    root = tmp_path / "evidence_store"
    qo = _StubQualityObject("blake3:" + "a" * 64, {"k": 1})

    p = persist_quality_object(root_evidence_dir=root, quality_object=qo)
    assert p.exists()
    assert p.read_text("utf-8") == qo.to_canonical_json()


def test_persist_quality_object_idempotent(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    try:
        monkeypatch.setattr(
            "aletheia_forensis.quality.persist.validate_quality_object",
            lambda _qo: None,
            raising=False,
        )
    except Exception:
        pass

    root = tmp_path / "evidence_store"
    qo = _StubQualityObject("blake3:" + "b" * 64, {"k": 1})

    p1 = persist_quality_object(root_evidence_dir=root, quality_object=qo)
    p2 = persist_quality_object(root_evidence_dir=root, quality_object=qo)
    assert p1 == p2
    assert p1.exists()


def test_persist_quality_object_collision_different_bytes(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    try:
        monkeypatch.setattr(
            "aletheia_forensis.quality.persist.validate_quality_object",
            lambda _qo: None,
            raising=False,
        )
    except Exception:
        pass

    root = tmp_path / "evidence_store"
    qid = "blake3:" + "c" * 64
    qo1 = _StubQualityObject(qid, {"k": 1})
    qo2 = _StubQualityObject(qid, {"k": 2})  # same ID, different bytes

    persist_quality_object(root_evidence_dir=root, quality_object=qo1)
    with pytest.raises(QualityPersistenceCollisionError):
        persist_quality_object(root_evidence_dir=root, quality_object=qo2)


def test_persist_quality_object_determinism_mismatch(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    try:
        monkeypatch.setattr(
            "aletheia_forensis.quality.persist.validate_quality_object",
            lambda _qo: None,
            raising=False,
        )
    except Exception:
        pass

    @dataclass(frozen=True)
    class _BadDeterminism:
        quality_object_id: str

        @classmethod
        def compute_id(cls, obj: "_BadDeterminism") -> str:
            return "blake3:" + "d" * 64  # does NOT match declared

        def to_canonical_json(self) -> str:
            return "{}"

    root = tmp_path / "evidence_store"
    qo = _BadDeterminism("blake3:" + "e" * 64)

    with pytest.raises(QualityPersistenceDeterminismError):
        persist_quality_object(root_evidence_dir=root, quality_object=qo)


def test_persist_quality_object_filename_encoding_preserves_id_integrity(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    # Invariant: filesystem-safe encoding applies ONLY to the filename.
    # The canonical ID inside JSON must remain untouched ("blake3:<hex>").
    try:
        monkeypatch.setattr(
            "aletheia_forensis.quality.persist.validate_quality_object",
            lambda _qo: None,
            raising=False,
        )
    except Exception:
        pass

    root = tmp_path / "evidence_store"
    hex64 = "f" * 64
    canonical_id = "blake3:" + hex64

    payload = {"quality_object_id": canonical_id, "k": 1}
    qo = _StubQualityObject(canonical_id, payload)

    p = persist_quality_object(root_evidence_dir=root, quality_object=qo)

    # Filename must be filesystem-safe: ':' must not appear; blake3:<hex> -> blake3_<hex>.json
    assert p.name == f"blake3_{hex64}.json"
    assert ":" not in p.name

    # JSON must preserve canonical ID verbatim.
    import json

    data = json.loads(p.read_text("utf-8"))
    assert data["quality_object_id"] == canonical_id
