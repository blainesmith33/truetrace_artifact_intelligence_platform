# Historical standalone artifact — src/aletheia_forensis/tests/test_identity_object_build.py

Conversation: 2b (697e2fcc-9d90-8332-9c6c-a217cd677a5b)
Raw JSON message ID: 9540d841-3385-4b62-a106-6de9bb4a832f
Payload ordinal: 41
Original path: src/aletheia_forensis/tests/test_identity_object_build.py

Versioned historical candidate. Preserve separately; not current canonical implementation and not executed here.

import copy
import pytest

from aletheia_forensis.identity.build import build_identity_object
from aletheia_forensis.identity.object import (
    validate_identity_object,
    IdentityInvariantViolation,
)
from aletheia_forensis.identity.ids import IDENTITY_OBJECT_SCHEMA_V1


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def _base_material() -> dict:
    """
    Return material fields sufficient to build a schema-valid IdentityObject.
    Note: identity_object_id is intentionally NOT present.
    """
    return {
        "schema_version": IDENTITY_OBJECT_SCHEMA_V1,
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


def test_build_identity_object_derives_id_and_validates():
    material = _base_material()

    obj = build_identity_object(material)

    # ID must be present
    assert "identity_object_id" in obj
    assert isinstance(obj["identity_object_id"], str)

    # Must validate cleanly
    validated = validate_identity_object(obj)
    assert validated == obj

    # Builder must not mutate input
    assert "identity_object_id" not in material


def test_build_identity_object_rejects_caller_supplied_id():
    material = _base_material()
    material["identity_object_id"] = _fake_id("x")

    with pytest.raises(IdentityInvariantViolation):
        build_identity_object(material)


def test_build_identity_object_detects_post_build_mutation():
    material = _base_material()
    obj = build_identity_object(material)

    mutated = copy.deepcopy(obj)
    mutated["identity_components"]["release_year"] = 1980

    with pytest.raises(IdentityInvariantViolation):
        validate_identity_object(mutated)
