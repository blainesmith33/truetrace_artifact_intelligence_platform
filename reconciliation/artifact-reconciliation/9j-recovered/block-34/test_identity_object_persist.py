from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path

import pytest

from aletheia_forensis.identity.build import build_identity_object
from aletheia_forensis.identity.persist import (
    persist_identity_object_immutable,
    IdentityPersistenceCollisionError,
)

_HEX = "0123456789abcdef"


def _fake_id(seed: str) -> str:
    idx = sum(ord(c) for c in seed) % 16
    ch = _HEX[idx]
    return "blake3:" + (ch * 64)


def _iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def _minimal_identity_material(*, file_id: str, policy_snapshot_id: str, evidence_snapshot_id: str) -> dict:
    # IMPORTANT: identity_object_id must NOT be provided; build_identity_object derives it.
    return {
        "schema_version": "IdentityObjectSchema:1.0",
        "identity_id": "IDENTITY_GROUP_PLACEHOLDER",
        "identity_decision_id": "DECISION_CLOSURE_PLACEHOLDER",
        "file_id": file_id,
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "stop_state": "UNKNOWN",
        "identity_confidence": "UNKNOWN",
        "safe_for_action": "NOT_SAFE_FOR_ACTION",
        "identity_components": {
            "title": "TEST_TITLE",
            "release_year": "UNKNOWN",
            "cut_descriptor_id": "UNKNOWN",
        },
        "cut_descriptor_id": "UNKNOWN",
        "evidence_ids": [_fake_id("e1")],
        "evidence_gap_ids": [],
        "determinism_envelope": {
            "file_id": file_id,
            "extractors": [{"binary_hash": _fake_id("xb"), "config_hash": _fake_id("xc")}],
            "schema_versions": {"IdentityObjectSchema": "1.0"},
            "policy_snapshot_id": policy_snapshot_id,
            "evidence_snapshot_id": evidence_snapshot_id,
            "model_hash": "NONE",
            "advisory_retrieval_set_id": "NONE",
        },
        "citations": [{"evidence_id": _fake_id("e1"), "probe_id_or_claim_type": "TEST_PROBE"}],
        "rejected_hypotheses": [],
        "created_at": _iso(),
    }


def test_persist_identity_object_idempotent_and_write_once(tmp_path: Path):
    evidence_store = tmp_path / "evidence_store"

    file_id = _fake_id("file")
    policy_snapshot_id = _fake_id("policy")
    evidence_snapshot_id = _fake_id("snap")

    material = _minimal_identity_material(
        file_id=file_id,
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
    )
    obj = build_identity_object(material)

    p1 = persist_identity_object_immutable(evidence_store_root=evidence_store, identity_object=obj)
    p2 = persist_identity_object_immutable(evidence_store_root=evidence_store, identity_object=obj)

    assert p1 == p2
    assert p1.exists()
    assert p1.read_bytes() == p2.read_bytes()


def test_persist_identity_object_collision_hard_fails(tmp_path: Path):
    evidence_store = tmp_path / "evidence_store"

    file_id = _fake_id("file")
    policy_snapshot_id = _fake_id("policy")
    evidence_snapshot_id = _fake_id("snap")

    material = _minimal_identity_material(
        file_id=file_id,
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
    )
    obj = dict(build_identity_object(material))

    p = persist_identity_object_immutable(evidence_store_root=evidence_store, identity_object=obj)
    assert p.exists()

    # Force a same-path, different-bytes write-once collision:
    # Keep identity_object_id the same but mutate a non-id field.
    mutated = dict(obj)
    mutated["identity_id"] = "MUTATED_IDENTITY_GROUP"

    with pytest.raises(IdentityPersistenceCollisionError):
        persist_identity_object_immutable(evidence_store_root=evidence_store, identity_object=mutated)
