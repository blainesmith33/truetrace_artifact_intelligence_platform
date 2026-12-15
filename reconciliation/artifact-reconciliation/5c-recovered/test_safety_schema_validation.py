import pytest

from aletheia_forensis.safety.validate import SafetySchemaError, validate_safety_artifact


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def test_approval_request_valid_minimal():
    obj = {
        "schema_version": "SafetyApprovalRequestSchema:1",
        "artifact_type": "ApprovalRequest",
        "artifact_id": _fake_id("a"),
        "created_utc": "2026-01-31T00:00:00Z",
        "evidence_snapshot_id": _fake_id("e"),
        "policy_snapshot_id": _fake_id("p"),
        "plan_ids": [_fake_id("c")],
        "dry_run_report_id": _fake_id("d"),
        "stop_state": "BLOCKED_HUMAN",
        "scope_lock": {
            "actions_digest": _fake_id("x"),
            "non_actions_digest": _fake_id("y"),
        },
    }
    validate_safety_artifact(obj)


def test_approval_request_wrong_stop_state_hard_fails():
    obj = {
        "schema_version": "SafetyApprovalRequestSchema:1",
        "artifact_type": "ApprovalRequest",
        "artifact_id": _fake_id("a"),
        "created_utc": "2026-01-31T00:00:00Z",
        "evidence_snapshot_id": _fake_id("e"),
        "policy_snapshot_id": _fake_id("p"),
        "plan_ids": [_fake_id("c")],
        "dry_run_report_id": _fake_id("d"),
        "stop_state": "UNKNOWN",
        "scope_lock": {
            "actions_digest": _fake_id("x"),
            "non_actions_digest": _fake_id("y"),
        },
    }
    with pytest.raises(SafetySchemaError):
        validate_safety_artifact(obj)


def test_approval_record_valid_minimal():
    obj = {
        "schema_version": "SafetyApprovalRecordSchema:1",
        "artifact_type": "ApprovalRecord",
        "artifact_id": _fake_id("r"),
        "created_utc": "2026-01-31T00:00:00Z",
        "evidence_snapshot_id": _fake_id("e"),
        "policy_snapshot_id": _fake_id("p"),
        "approval_request_id": _fake_id("a"),
        "plan_ids": [_fake_id("c")],
        "decision": "DENIED",
        "human_identity": "blAine",
        "stop_state": "RESOLVED",
    }
    validate_safety_artifact(obj)
