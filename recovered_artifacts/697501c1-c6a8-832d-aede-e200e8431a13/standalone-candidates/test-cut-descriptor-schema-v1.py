# Historical standalone artifact — src/aletheia_forensis/tests/test_cut_descriptor_schema.py

Conversation: 2a (697501c1-c6a8-832d-aede-e200e8431a13)
Raw JSON message ID: b5466717-b76a-4db2-b2c8-fa112a0a1132
Payload ordinal: 41
Original path: src/aletheia_forensis/tests/test_cut_descriptor_schema.py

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


def test_cut_descriptor_schema_is_valid_jsonschema():
    schema = _load_schema("cut_descriptor.schema.json")
    Draft202012Validator.check_schema(schema)


def test_cut_descriptor_minimal_valid_instance_passes():
    schema = _load_schema("cut_descriptor.schema.json")
    v = Draft202012Validator(schema)

    obj = {
        "schema_version": "CutDescriptorSchema:1.0",
        "cut_descriptor_id": "blake3:" + "d" * 64,
        "evidence_snapshot_id": "blake3:" + "b" * 64,
        "policy_snapshot_id": "blake3:" + "c" * 64,
        "stop_state": "RESOLVED",
        "cut_kind": "THEATRICAL",
        "identity_defining": True,
        "boundary_basis": {
          "evidence_ids": ["blake3:" + "e" * 64],
          "fingerprint_refs": [],
          "runtime_alignment_refs": [],
          "structure_refs": []
        },
        "citations": [
            {"evidence_id": "blake3:" + "e" * 64, "probe_id_or_claim_type": "stream_topology"}
        ],
        "created_at": "2026-01-31T00:00:00Z"
    }

    errors = sorted(v.iter_errors(obj), key=lambda e: e.path)
    assert errors == []


def test_cut_descriptor_missing_required_field_hard_fails():
    schema = _load_schema("cut_descriptor.schema.json")
    v = Draft202012Validator(schema)

    obj = {
        "schema_version": "CutDescriptorSchema:1.0",
        # missing cut_descriptor_id
        "evidence_snapshot_id": "blake3:" + "b" * 64,
        "policy_snapshot_id": "blake3:" + "c" * 64,
        "stop_state": "UNKNOWN",
        "cut_kind": "UNKNOWN",
        "identity_defining": True,
        "boundary_basis": {
          "evidence_ids": ["blake3:" + "e" * 64],
          "fingerprint_refs": [],
          "runtime_alignment_refs": [],
          "structure_refs": []
        },
        "citations": [{"evidence_id": "blake3:" + "e" * 64, "probe_id_or_claim_type": "x"}],
        "created_at": "2026-01-31T00:00:00Z"
    }

    with pytest.raises(ValidationError):
        v.validate(obj)


def test_cut_descriptor_unknown_schema_version_hard_fails():
    schema = _load_schema("cut_descriptor.schema.json")
    v = Draft202012Validator(schema)

    obj = {
        "schema_version": "CutDescriptorSchema:999.0",
        "cut_descriptor_id": "blake3:" + "d" * 64,
        "evidence_snapshot_id": "blake3:" + "b" * 64,
        "policy_snapshot_id": "blake3:" + "c" * 64,
        "stop_state": "UNKNOWN",
        "cut_kind": "UNKNOWN",
        "identity_defining": True,
        "boundary_basis": {
          "evidence_ids": ["blake3:" + "e" * 64],
          "fingerprint_refs": [],
          "runtime_alignment_refs": [],
          "structure_refs": []
        },
        "citations": [{"evidence_id": "blake3:" + "e" * 64, "probe_id_or_claim_type": "x"}],
        "created_at": "2026-01-31T00:00:00Z"
    }

    with pytest.raises(ValidationError):
        v.validate(obj)


def test_cut_descriptor_allows_unknown_optional_fields_but_still_validates():
    schema = _load_schema("cut_descriptor.schema.json")
    v = Draft202012Validator(schema)

    obj = {
        "schema_version": "CutDescriptorSchema:1.0",
        "cut_descriptor_id": "blake3:" + "d" * 64,
        "evidence_snapshot_id": "blake3:" + "b" * 64,
        "policy_snapshot_id": "blake3:" + "c" * 64,
        "stop_state": "UNKNOWN",
        "cut_kind": "UNKNOWN",
        "identity_defining": True,
        "boundary_basis": {
          "evidence_ids": ["blake3:" + "e" * 64],
          "fingerprint_refs": [],
          "runtime_alignment_refs": [],
          "structure_refs": []
        },
        "citations": [{"evidence_id": "blake3:" + "e" * 64, "probe_id_or_claim_type": "x"}],
        "created_at": "2026-01-31T00:00:00Z",
        "future_field": "ignored"
    }

    errors = sorted(v.iter_errors(obj), key=lambda e: e.path)
    assert errors == []
