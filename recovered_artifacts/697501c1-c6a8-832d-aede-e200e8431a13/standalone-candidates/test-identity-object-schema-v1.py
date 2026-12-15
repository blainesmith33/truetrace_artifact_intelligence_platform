# Historical standalone artifact — src/aletheia_forensis/tests/test_identity_object_schema.py

Conversation: 2a (697501c1-c6a8-832d-aede-e200e8431a13)
Raw JSON message ID: b5466717-b76a-4db2-b2c8-fa112a0a1132
Payload ordinal: 40
Original path: src/aletheia_forensis/tests/test_identity_object_schema.py

Historical candidate; not executed in the current canonical repository.

import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError


def _schema_path(name: str) -> Path:
    base = Path(__file__).resolve().parents[1] / "schema" / "schemas"
    return base / name


def _load_schema(name: str) -> dict:
    return json.loads(_schema_path(name).read_text(encoding="utf-8"))


def test_identity_object_schema_is_valid_jsonschema():
    schema = _load_schema("identity_object.schema.json")
    Draft202012Validator.check_schema(schema)


def test_identity_object_minimal_valid_instance_passes():
    schema = _load_schema("identity_object.schema.json")
    v = Draft202012Validator(schema)

    obj = {
        "schema_version": "IdentityObjectSchema:1.0",
        "identity_object_id": "blake3:" + "1" * 64,
        "identity_id": "blake3:" + "2" * 64,
        "identity_decision_id": "blake3:" + "3" * 64,
        "file_id": "blake3:" + "a" * 64,
        "evidence_snapshot_id": "blake3:" + "b" * 64,
        "policy_snapshot_id": "blake3:" + "c" * 64,
        "stop_state": "RESOLVED",
        "identity_confidence": "CONFIRMED",
        "safe_for_action": "SAFE_FOR_ACTION",
        "identity_components": {
            "title": "Example Movie",
            "release_year": 2000,
            "cut_descriptor_id": "blake3:" + "d" * 64
        },
        "cut_descriptor_id": "blake3:" + "d" * 64,
        "evidence_ids": ["blake3:" + "e" * 64],
        "evidence_gap_ids": [],
        "determinism_envelope": {
            "file_id": "blake3:" + "a" * 64,
            "extractors": [
                {"binary_hash": "blake3:" + "f" * 64, "config_hash": "blake3:" + "0" * 64}
            ],
            "schema_versions": {
                "IdentityObjectSchema": "1.0",
                "CutDescriptorSchema": "1.0"
            },
            "policy_snapshot_id": "blake3:" + "c" * 64,
            "evidence_snapshot_id": "blake3:" + "b" * 64,
            "model_hash": "NONE",
            "advisory_retrieval_set_id": "NONE"
        },
        "citations": [
            {"evidence_id": "blake3:" + "e" * 64, "probe_id_or_claim_type": "runtime_seconds"}
        ],
        "rejected_hypotheses": [],
        "created_at": "2026-01-31T00:00:00Z"
    }

    errors = sorted(v.iter_errors(obj), key=lambda e: e.path)
    assert errors == []


def test_identity_object_missing_required_field_hard_fails():
    schema = _load_schema("identity_object.schema.json")
    v = Draft202012Validator(schema)

    obj = {
        "schema_version": "IdentityObjectSchema:1.0",
        # missing identity_object_id (required)
        "identity_id": "blake3:" + "2" * 64,
        "identity_decision_id": "blake3:" + "3" * 64,
        "file_id": "blake3:" + "a" * 64,
        "evidence_snapshot_id": "blake3:" + "b" * 64,
        "policy_snapshot_id": "blake3:" + "c" * 64,
        "stop_state": "UNKNOWN",
        "identity_confidence": "UNKNOWN",
        "safe_for_action": "NOT_SAFE_FOR_ACTION",
        "identity_components": {"title": "X", "release_year": "UNKNOWN", "cut_descriptor_id": "UNKNOWN"},
        "cut_descriptor_id": "UNKNOWN",
        "evidence_ids": ["blake3:" + "e" * 64],
        "evidence_gap_ids": [],
        "determinism_envelope": {
            "file_id": "blake3:" + "a" * 64,
            "extractors": [{"binary_hash": "blake3:" + "f" * 64, "config_hash": "blake3:" + "0" * 64}],
            "schema_versions": {"IdentityObjectSchema": "1.0"},
            "policy_snapshot_id": "blake3:" + "c" * 64,
            "evidence_snapshot_id": "blake3:" + "b" * 64,
            "model_hash": "NONE",
            "advisory_retrieval_set_id": "NONE"
        },
        "citations": [{"evidence_id": "blake3:" + "e" * 64, "probe_id_or_claim_type": "x"}],
        "rejected_hypotheses": [],
        "created_at": "2026-01-31T00:00:00Z"
    }

    with pytest.raises(ValidationError):
        v.validate(obj)


def test_identity_object_unknown_schema_version_hard_fails():
    schema = _load_schema("identity_object.schema.json")
    v = Draft202012Validator(schema)

    obj = {
        "schema_version": "IdentityObjectSchema:999.0",
        "identity_object_id": "blake3:" + "1" * 64,
        "identity_id": "blake3:" + "2" * 64,
        "identity_decision_id": "blake3:" + "3" * 64,
        "file_id": "blake3:" + "a" * 64,
        "evidence_snapshot_id": "blake3:" + "b" * 64,
        "policy_snapshot_id": "blake3:" + "c" * 64,
        "stop_state": "UNKNOWN",
        "identity_confidence": "UNKNOWN",
        "safe_for_action": "NOT_SAFE_FOR_ACTION",
        "identity_components": {"title": "X", "release_year": "UNKNOWN", "cut_descriptor_id": "UNKNOWN"},
        "cut_descriptor_id": "UNKNOWN",
        "evidence_ids": ["blake3:" + "e" * 64],
        "evidence_gap_ids": [],
        "determinism_envelope": {
            "file_id": "blake3:" + "a" * 64,
            "extractors": [{"binary_hash": "blake3:" + "f" * 64, "config_hash": "blake3:" + "0" * 64}],
            "schema_versions": {"IdentityObjectSchema": "999.0"},
            "policy_snapshot_id": "blake3:" + "c" * 64,
            "evidence_snapshot_id": "blake3:" + "b" * 64,
            "model_hash": "NONE",
            "advisory_retrieval_set_id": "NONE"
        },
        "citations": [{"evidence_id": "blake3:" + "e" * 64, "probe_id_or_claim_type": "x"}],
        "rejected_hypotheses": [],
        "created_at": "2026-01-31T00:00:00Z"
    }

    with pytest.raises(ValidationError):
        v.validate(obj)


def test_identity_object_allows_unknown_optional_fields_but_still_validates():
    schema = _load_schema("identity_object.schema.json")
    v = Draft202012Validator(schema)

    obj = {
        "schema_version": "IdentityObjectSchema:1.0",
        "identity_object_id": "blake3:" + "1" * 64,
        "identity_id": "blake3:" + "2" * 64,
        "identity_decision_id": "blake3:" + "3" * 64,
        "file_id": "blake3:" + "a" * 64,
        "evidence_snapshot_id": "blake3:" + "b" * 64,
        "policy_snapshot_id": "blake3:" + "c" * 64,
        "stop_state": "UNKNOWN",
        "identity_confidence": "UNKNOWN",
        "safe_for_action": "NOT_SAFE_FOR_ACTION",
        "identity_components": {"title": "X", "release_year": "UNKNOWN", "cut_descriptor_id": "UNKNOWN"},
        "cut_descriptor_id": "UNKNOWN",
        "evidence_ids": ["blake3:" + "e" * 64],
        "evidence_gap_ids": [],
        "determinism_envelope": {
            "file_id": "blake3:" + "a" * 64,
            "extractors": [{"binary_hash": "blake3:" + "f" * 64, "config_hash": "blake3:" + "0" * 64}],
            "schema_versions": {"IdentityObjectSchema": "1.0"},
            "policy_snapshot_id": "blake3:" + "c" * 64,
            "evidence_snapshot_id": "blake3:" + "b" * 64,
            "model_hash": "NONE",
            "advisory_retrieval_set_id": "NONE"
        },
        "citations": [{"evidence_id": "blake3:" + "e" * 64, "probe_id_or_claim_type": "x"}],
        "rejected_hypotheses": [],
        "created_at": "2026-01-31T00:00:00Z",

        "some_future_optional_field": {"this": "should be tolerated and ignored"}
    }

    errors = sorted(v.iter_errors(obj), key=lambda e: e.path)
    assert errors == []
