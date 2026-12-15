# Historical standalone artifact — src/aletheia_forensis/tests/test_identity_ids.py

Conversation: 2b (697e2fcc-9d90-8332-9c6c-a217cd677a5b)
Raw JSON message ID: 70d049d2-f5a5-45ed-abf3-d9787b0ccdce
Payload ordinal: 26
Original path: src/aletheia_forensis/tests/test_identity_ids.py

Versioned historical candidate. Preserve separately; not current canonical implementation and not executed here.

import copy
import re
import pytest

from aletheia_forensis.identity.ids import (
    derive_cut_descriptor_id,
    derive_identity_object_id,
    UnsupportedSchemaVersionError,
    InvalidObjectError,
    CUT_DESCRIPTOR_SCHEMA_V1,
    IDENTITY_OBJECT_SCHEMA_V1,
)


_BLAKE3_RE = re.compile(r"^blake3:[0-9a-f]{64}$")


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def test_cut_descriptor_id_is_deterministic_and_format_valid():
    cd = {
        "schema_version": CUT_DESCRIPTOR_SCHEMA_V1,
        "cut_name": "Theatrical",
        "cut_notes": "Original release cut",
    }

    a = derive_cut_descriptor_id(cd)
    b = derive_cut_descriptor_id(cd)

    assert a == b
    assert _BLAKE3_RE.match(a)


def test_cut_descriptor_id_key_order_does_not_matter():
    cd1 = {
        "schema_version": CUT_DESCRIPTOR_SCHEMA_V1,
        "cut_name": "Director's Cut",
        "cut_notes": "Longer",
    }
    cd2 = {
        "cut_notes": "Longer",
        "cut_name": "Director's Cut",
        "schema_version": CUT_DESCRIPTOR_SCHEMA_V1,
    }

    assert derive_cut_descriptor_id(cd1) == derive_cut_descriptor_id(cd2)


def test_cut_descriptor_id_changes_when_material_changes():
    cd = {
        "schema_version": CUT_DESCRIPTOR_SCHEMA_V1,
        "cut_name": "Theatrical",
        "cut_notes": "Original",
    }
    cd2 = copy.deepcopy(cd)
    cd2["cut_notes"] = "Original release"

    assert derive_cut_descriptor_id(cd) != derive_cut_descriptor_id(cd2)


def test_identity_object_id_is_deterministic_and_format_valid():
    ident = {
        "schema_version": IDENTITY_OBJECT_SCHEMA_V1,
        "identity_object_id": _fake_id("1"),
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
            "extractors": [{"binary_hash": _fake_id("f"), "config_hash": _fake_id("0")}],
            "schema_versions": {"IdentityObjectSchema": "1.0"},
            "policy_snapshot_id": _fake_id("c"),
            "evidence_snapshot_id": _fake_id("b"),
            "model_hash": "NONE",
            "advisory_retrieval_set_id": "NONE",
        },
        "citations": [{"evidence_id": _fake_id("e"), "probe_id_or_claim_type": "x"}],
        "rejected_hypotheses": [],
        "created_at": "2026-01-31T00:00:00Z",
    }

    a = derive_identity_object_id(ident)
    b = derive_identity_object_id(ident)

    assert a == b
    assert _BLAKE3_RE.match(a)


def test_identity_object_id_key_order_does_not_matter_deep():
    ident1 = {
        "schema_version": IDENTITY_OBJECT_SCHEMA_V1,
        "identity_object_id": _fake_id("1"),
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
            "extractors": [{"binary_hash": _fake_id("f"), "config_hash": _fake_id("0")}],
            "schema_versions": {"IdentityObjectSchema": "1.0"},
            "policy_snapshot_id": _fake_id("c"),
            "evidence_snapshot_id": _fake_id("b"),
            "model_hash": "NONE",
            "advisory_retrieval_set_id": "NONE",
        },
        "citations": [{"evidence_id": _fake_id("e"), "probe_id_or_claim_type": "x"}],
        "rejected_hypotheses": [],
        "created_at": "2026-01-31T00:00:00Z",
    }

    # Same content, different insertion orders at multiple levels
    ident2 = {
        "created_at": "2026-01-31T00:00:00Z",
        "rejected_hypotheses": [],
        "citations": [{"probe_id_or_claim_type": "x", "evidence_id": _fake_id("e")}],
        "determinism_envelope": {
            "advisory_retrieval_set_id": "NONE",
            "model_hash": "NONE",
            "evidence_snapshot_id": _fake_id("b"),
            "policy_snapshot_id": _fake_id("c"),
            "schema_versions": {"IdentityObjectSchema": "1.0"},
            "extractors": [{"config_hash": _fake_id("0"), "binary_hash": _fake_id("f")}],
            "file_id": _fake_id("a"),
        },
        "evidence_gap_ids": [],
        "evidence_ids": [_fake_id("e")],
        "cut_descriptor_id": "UNKNOWN",
        "identity_components": {
            "cut_descriptor_id": "UNKNOWN",
            "release_year": 1979,
            "title": "Alien",
        },
        "safe_for_action": "NOT_SAFE_FOR_ACTION",
        "identity_confidence": "UNKNOWN",
        "stop_state": "UNKNOWN",
        "policy_snapshot_id": _fake_id("c"),
        "evidence_snapshot_id": _fake_id("b"),
        "file_id": _fake_id("a"),
        "identity_decision_id": _fake_id("3"),
        "identity_id": _fake_id("2"),
        "identity_object_id": _fake_id("1"),
        "schema_version": IDENTITY_OBJECT_SCHEMA_V1,
    }

    assert derive_identity_object_id(ident1) == derive_identity_object_id(ident2)


def test_identity_object_id_changes_when_any_material_field_changes():
    ident = {
        "schema_version": IDENTITY_OBJECT_SCHEMA_V1,
        "identity_object_id": _fake_id("1"),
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
            "extractors": [{"binary_hash": _fake_id("f"), "config_hash": _fake_id("0")}],
            "schema_versions": {"IdentityObjectSchema": "1.0"},
            "policy_snapshot_id": _fake_id("c"),
            "evidence_snapshot_id": _fake_id("b"),
            "model_hash": "NONE",
            "advisory_retrieval_set_id": "NONE",
        },
        "citations": [{"evidence_id": _fake_id("e"), "probe_id_or_claim_type": "x"}],
        "rejected_hypotheses": [],
        "created_at": "2026-01-31T00:00:00Z",
    }

    ident2 = copy.deepcopy(ident)
    ident2["identity_components"]["release_year"] = 1980

    assert derive_identity_object_id(ident) != derive_identity_object_id(ident2)


def test_hard_fail_on_unsupported_schema_versions():
    cd = {"schema_version": "CutDescriptorSchema:999", "cut_name": "X", "cut_notes": ""}
    with pytest.raises(UnsupportedSchemaVersionError):
        derive_cut_descriptor_id(cd)

    ident = {"schema_version": "IdentityObjectSchema:999"}
    with pytest.raises(UnsupportedSchemaVersionError):
        derive_identity_object_id(ident)


def test_hard_fail_on_non_mapping_inputs():
    with pytest.raises(InvalidObjectError):
        derive_cut_descriptor_id(["not", "a", "mapping"])

    with pytest.raises(InvalidObjectError):
        derive_identity_object_id("not a mapping")
