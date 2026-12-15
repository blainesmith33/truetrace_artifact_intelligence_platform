# Actual filename invariant test source and historical test/log evidence

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9i. AI Operator _ Library Doctor_698bbd17-9fe0-8328-9a1c-8c1ccb6c8924.raw.json` (blob `17d340c1ffafed6b17bfe215d24f9b1241fdaa5d`); Markdown blob `7ffea1f3fd3c8173d45a06c4be4340eccc2d2922`. Historical evidence only, not new authorization or runtime certification.

## Source user message `214794c9-e0ea-4dd8-a5c6-e36d34b0485b`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,240p' src/aletheia_forensis/tests/test_quality_persist.py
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
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `d39571dd-dcb3-4077-9408-f5b01b9f4c16`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python -m pytest -q
............................................................................................................ [ 87%]
...............                                                                                              [100%]
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `2fe95285-7512-4976-ae2e-4704f751afec`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,260p' src/aletheia_forensis/tests/test_quality_persist.py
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
    assert data["quality_object_id"] == canonical_id(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `0cdb7bcc-1c6a-459b-8b2c-e29643f39353`

(128)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
git status --porcelain && \
git diff
fatal: not a git repository (or any parent up to mount point /)
Stopping at filesystem boundary (GIT_DISCOVERY_ACROSS_FILESYSTEM not set).
(128)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `2c4c2c96-31e5-49d3-a732-8526d8fbbfb9`

(128)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
b3sum src/aletheia_forensis/tests/test_quality_persist.py
bash: b3sum: command not found
(127)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `1292aefe-774c-479d-90cc-9a8a27c921d8`

(127)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python - <<'PY'
from __future__ import annotations

from pathlib import Path
from blake3 import blake3

p = Path("src/aletheia_forensis/tests/test_quality_persist.py")
h = blake3(p.read_bytes()).hexdigest()
print(f"blake3:{h}  {p}")
PY
blake3:91eabcbdcf16118903a25fec8fd5dc545332964c6c62e32e1fffd347b298e6e5  src/aletheia_forensis/tests/test_quality_persist.py
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `cb5375ce-4c01-4782-a5e6-b5eb88a1d70e`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
ts="$(date -Iseconds)" && \
out="logs/sessions/quality_persist_optionB_${ts}.log" && \
{
  echo "timestamp: ${ts}"
  echo "repo_root: /home/deck/ai-computer-diagnostician/aletheia-forensis"
  echo "changed_file: src/aletheia_forensis/tests/test_quality_persist.py"
  echo "changed_file_blake3: blake3:91eabcbdcf16118903a25fec8fd5dc545332964c6c62e32e1fffd347b298e6e5"
  echo "command: PYTHONPATH=src .venv/bin/python -m pytest -q"
  PYTHONPATH=src .venv/bin/python -m pytest -q
} | tee "${out}"
timestamp: 2026-02-10T16:28:37-07:00
repo_root: /home/deck/ai-computer-diagnostician/aletheia-forensis
changed_file: src/aletheia_forensis/tests/test_quality_persist.py
changed_file_blake3: blake3:91eabcbdcf16118903a25fec8fd5dc545332964c6c62e32e1fffd347b298e6e5
command: PYTHONPATH=src .venv/bin/python -m pytest -q
........................................................................ [ 58%]
...................................................                      [100%]
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `5011d76d-52e8-4839-8912-8e0d53c9844d`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
ls -1t logs/sessions/quality_persist_optionB_*.log | head -n 1 | xargs -I{} sh -c 'echo "LATEST_LOG: {}" && echo "-----" && cat "{}"'
LATEST_LOG: logs/sessions/quality_persist_optionB_2026-02-10T16:28:37-07:00.log
-----
timestamp: 2026-02-10T16:28:37-07:00
repo_root: /home/deck/ai-computer-diagnostician/aletheia-forensis
changed_file: src/aletheia_forensis/tests/test_quality_persist.py
changed_file_blake3: blake3:91eabcbdcf16118903a25fec8fd5dc545332964c6c62e32e1fffd347b298e6e5
command: PYTHONPATH=src .venv/bin/python -m pytest -q
........................................................................ [ 58%]
...................................................                      [100%]
(deck@steamdeck aletheia-forensis)$ 

I don't need you to explain what 9i is about. I need you to say what each step is before we do it. I don't want you fucking pasted code for me do to "SOMETHING" with, let me know what the fuck is going on in each step.


---

## Source user message `50f37928-aea7-490f-9fbd-ca33dd25cfdb`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
cat <<'EOF'
CHAT 9i — CHECKPOINT (Option B hardening: quality.persist filename encoding invariants)

WHAT WAS REQUIRED
- Add one invariant test asserting filesystem-safe filename encoding for QualityObject persistence.
- Assert encoding replaces ":" -> "_" in persisted filename.
- Assert canonical IDs inside JSON remain untouched ("blake3:<hex>").
- No production code changes.

WHAT CHANGED (AUTHORITATIVE)
- Modified file: src/aletheia_forensis/tests/test_quality_persist.py
- File content hash (BLAKE3): blake3:91eabcbdcf16118903a25fec8fd5dc545332964c6c62e32e1fffd347b298e6e5
- New test added: test_persist_quality_object_filename_encoding_preserves_id_integrity

EXECUTION PROOF (AUTHORITATIVE)
- Log: logs/sessions/quality_persist_optionB_2026-02-10T16:28:37-07:00.log
- Command recorded: PYTHONPATH=src .venv/bin/python -m pytest -q
- Result: PASS (100%)

STATUS
- Option B hardening objective satisfied.
- Ready for next gated action on user command.

EOF
CHAT 9i — CHECKPOINT (Option B hardening: quality.persist filename encoding invariants)

WHAT WAS REQUIRED
- Add one invariant test asserting filesystem-safe filename encoding for QualityObject persistence.
- Assert encoding replaces ":" -> "_" in persisted filename.
- Assert canonical IDs inside JSON remain untouched ("blake3:<hex>").
- No production code changes.

WHAT CHANGED (AUTHORITATIVE)
- Modified file: src/aletheia_forensis/tests/test_quality_persist.py
- File content hash (BLAKE3): blake3:91eabcbdcf16118903a25fec8fd5dc545332964c6c62e32e1fffd347b298e6e5
- New test added: test_persist_quality_object_filename_encoding_preserves_id_integrity

EXECUTION PROOF (AUTHORITATIVE)
- Log: logs/sessions/quality_persist_optionB_2026-02-10T16:28:37-07:00.log
- Command recorded: PYTHONPATH=src .venv/bin/python -m pytest -q
- Result: PASS (100%)

STATUS
- Option B hardening objective satisfied.
- Ready for next gated action on user command.

(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `4cf42218-1941-4d07-a820-8edbcaf544ac`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
find src/aletheia_forensis -type f -name '*.py' -printf '%TY-%Tm-%Td %TH:%TM:%TS %p\n' | sort | tail -n 25
2026-02-07 19:24:27.7396319960 src/aletheia_forensis/tests/test_schema_validate_tripwire.py
2026-02-07 19:58:16.3458260370 src/aletheia_forensis/evidence/file_location_index.py
2026-02-07 19:58:23.3492679650 src/aletheia_forensis/tests/test_file_location_index.py
2026-02-07 19:59:28.7402825280 src/aletheia_forensis/dupe_mislabel/persist.py
2026-02-07 19:59:33.9803638740 src/aletheia_forensis/runners/correction_plan_snapshot.py
2026-02-07 19:59:39.1837779930 src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan_persist.py
2026-02-07 20:01:02.6450746710 src/aletheia_forensis/tests/test_safety_from_correction_plan.py
2026-02-07 20:11:22.2775608610 src/aletheia_forensis/safety/from_correction_plan.py
2026-02-07 20:24:35.9975864320 src/aletheia_forensis/runners/correction_dry_run.py
2026-02-07 20:24:42.8543469000 src/aletheia_forensis/tests/test_correction_dry_run.py
2026-02-07 20:32:50.2878119810 src/aletheia_forensis/runners/correction_apply.py
2026-02-07 20:32:59.7912797030 src/aletheia_forensis/tests/test_correction_apply.py
2026-02-07 20:34:42.2827319700 src/aletheia_forensis/tests/test_dev_file_location_index.py
2026-02-07 20:49:21.9606124180 src/aletheia_forensis/dev_file_location_index.py
2026-02-09 16:42:26.0264725120 src/aletheia_forensis/schema/validate.py
2026-02-09 17:01:45.2411727760 src/aletheia_forensis/dupe_mislabel/duplicate_object.py
2026-02-09 17:31:43.4573174340 src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py
2026-02-09 17:53:44.1496851540 src/aletheia_forensis/quality/signals.py
2026-02-09 18:05:07.9198708280 src/aletheia_forensis/quality/enums.py
2026-02-09 19:30:18.7660814700 src/aletheia_forensis/quality/ec.py
2026-02-09 19:35:38.7548947650 src/aletheia_forensis/quality/object.py
2026-02-09 19:35:44.0416517620 src/aletheia_forensis/quality/build.py
2026-02-10 16:14:08.6290979580 src/aletheia_forensis/quality/persist.py
2026-02-10 16:14:46.2868950910 src/aletheia_forensis/runners/quality_snapshot.py
2026-02-10 16:24:35.5049973580 src/aletheia_forensis/tests/test_quality_persist.py
(deck@steamdeck aletheia-forensis)$ 
