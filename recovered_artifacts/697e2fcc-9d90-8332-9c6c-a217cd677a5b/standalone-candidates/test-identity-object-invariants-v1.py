# Historical standalone artifact — src/aletheia_forensis/tests/test_identity_object_invariants.py

Conversation: 2b (697e2fcc-9d90-8332-9c6c-a217cd677a5b)
Raw JSON message ID: 01c78c2b-8404-4976-b092-6944c1bda765
Payload ordinal: 2
Original path: src/aletheia_forensis/tests/test_identity_object_invariants.py

Versioned historical candidate. Preserve separately; not current canonical implementation and not executed here.

import copy
import pytest

from aletheia_forensis.identity.object import (
    validate_identity_object,
    IdentityInvariantViolation,
)
from aletheia_forensis.identity.ids import (
    derive_identity_object_id,
    IDENTITY_OBJECT_SCHEMA_V1,
)


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def _base_identity_object() -> dict:
    """
    Return a minimal, schema-valid IdentityObject suitable for invariant tests.
    identity_object_id is intentionally a placeholder and must be set per test.
    """
    return {
        "schema_version": IDENTITY_OBJECT_SCHEMA_V1,
        "identity_object_id": "PLACEHOLDER",
        "identity_id": _fake_id("2"),
        "identity_decision_id": _fake_id("3"),
        "file_id": _fake_id("a"),
        "evidence_snapshot_id": _fake_id("b"),
        "policy_snapshot_id": _fake_id("c"),
        "stop_state": "UNKNOWN",
        "identity_confidence": "UNKNOWN",
        "safe_for_action": "NOT_SAFE_FOR_ACTION",
        "identity_components": {
            "title": "Alien",
            "release_year": 1979,
            "cut_descriptor_id": "UNKNOWN",
        },
        "cut_descriptor_id": "UNKNOWN",
        "evidence_ids": [_fake_id("e")],
        "evidence_gap_ids": [],
        "determinism_envelope": {
            "file_id": _fake_id("a"),
            "extractors": [
                {
                    "binary_hash": _fake_id("f"),
                    "config_hash": _fake_id("0"),
                }
            ],
            "schema_versions": {"IdentityObjectSchema": "1.0"},
            "policy_snapshot_id": _fake_id("c"),
            "evidence_snapshot_id": _fake_id("b"),
            "model_hash": "NONE",
            "advisory_retrieval_set_id": "NONE",
        },
        "citations": [
            {
                "evidence_id": _fake_id("e"),
                "probe_id_or_claim_type": "x",
            }
        ],
        "rejected_hypotheses": [],
        "created_at": "2026-01-31T00:00:00Z",
    }


def _derive_identity_object_id_from_material(obj: dict) -> str:
    """
    Helper used ONLY in tests:
    derive identity_object_id from the correct material
    (identity_object_id excluded).
    """
    material = copy.deepcopy(obj)
    material.pop("identity_object_id")
    return derive_identity_object_id(material)


def test_identity_object_passes_when_declared_id_matches_derived():
    obj = _base_identity_object()

    obj["identity_object_id"] = _derive_identity_object_id_from_material(obj)

    validated = validate_identity_object(obj)

    assert validated == obj
    assert validated is not obj


def test_identity_object_fails_when_declared_id_is_incorrect():
    obj = _base_identity_object()
    obj["identity_object_id"] = _fake_id("x")

    with pytest.raises(IdentityInvariantViolation):
        validate_identity_object(obj)


def test_identity_object_fails_if_identity_object_id_missing():
    obj = _base_identity_object()
    obj.pop("identity_object_id")

    with pytest.raises(IdentityInvariantViolation):
        validate_identity_object(obj)


def test_identity_object_fails_if_identity_object_id_not_string():
    obj = _base_identity_object()
    obj["identity_object_id"] = 12345

    with pytest.raises(IdentityInvariantViolation):
        validate_identity_object(obj)


def test_identity_object_fails_if_material_changes_after_id_derivation():
    obj = _base_identity_object()
    obj["identity_object_id"] = _derive_identity_object_id_from_material(obj)

    mutated = copy.deepcopy(obj)
    mutated["identity_components"]["release_year"] = 1980

    with pytest.raises(IdentityInvariantViolation):
        validate_identity_object(mutated)
