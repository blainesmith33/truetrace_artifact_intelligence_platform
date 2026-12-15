import pytest

from aletheia_forensis.safety.validate import SafetySchemaError, validate_safety_artifact


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def test_rejection_record_valid_minimal():
    obj = {
        "schema_version": "SafetyRejectionRecordSchema:1",
        "artifact_type": "RejectionRecord",
        "artifact_id": _fake_id("r"),
        "created_utc": "2026-01-31T00:00:00Z",
        "evidence_snapshot_id": _fake_id("e"),
        "policy_snapshot_id": _fake_id("p"),
        "stop_state": "HALT_STRUCTURAL",
        "reasons": ["policy violation"],
        "blocking_object_ids": [],
    }
    validate_safety_artifact(obj)


def test_rejection_record_wrong_stop_state_hard_fails():
    obj = {
        "schema_version": "SafetyRejectionRecordSchema:1",
        "artifact_type": "RejectionRecord",
        "artifact_id": _fake_id("r"),
        "created_utc": "2026-01-31T00:00:00Z",
        "evidence_snapshot_id": _fake_id("e"),
        "policy_snapshot_id": _fake_id("p"),
        "stop_state": "UNKNOWN",
        "reasons": ["nope"],
        "blocking_object_ids": [],
    }
    with pytest.raises(SafetySchemaError):
        validate_safety_artifact(obj)
