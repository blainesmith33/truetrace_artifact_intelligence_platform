import pytest

from aletheia_forensis.safety.validate import SafetySchemaError, validate_safety_artifact


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def test_dry_run_report_valid_minimal():
    obj = {
        "schema_version": "SafetyDryRunReportSchema:1",
        "artifact_type": "DryRunReport",
        "artifact_id": _fake_id("d"),
        "created_utc": "2026-01-31T00:00:00Z",
        "evidence_snapshot_id": _fake_id("e"),
        "policy_snapshot_id": _fake_id("p"),
        "inputs": {
            "plan_ids": [_fake_id("c")],
            "upstream_object_ids": [_fake_id("i"), _fake_id("q")],
        },
        "would_happen": [
            {"action": "rename", "target_ids": [_fake_id("f")], "reversible": True}
        ],
        "would_not_happen": ["no delete"],
        "cannot_happen": [],
        "stop_state": "BLOCKED_HUMAN",
        "approval_request_allowed": True,
    }
    validate_safety_artifact(obj)


def test_approval_request_forces_blocked_human():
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


def test_approval_record_valid_minimal_resolved():
    obj = {
        "schema_version": "SafetyApprovalRecordSchema:1",
        "artifact_type": "ApprovalRecord",
        "artifact_id": _fake_id("r"),
        "created_utc": "2026-01-31T00:00:00Z",
        "evidence_snapshot_id": _fake_id("e"),
        "policy_snapshot_id": _fake_id("p"),
        "approval_request_id": _fake_id("a"),
        "plan_ids": [_fake_id("c")],
        "decision": "APPROVED",
        "human_identity": "blAine",
        "stop_state": "RESOLVED",
    }
    validate_safety_artifact(obj)


def test_stop_artifact_valid_minimal():
    obj = {
        "schema_version": "SafetyStopArtifactSchema:1",
        "artifact_type": "StopArtifact",
        "artifact_id": _fake_id("s"),
        "created_utc": "2026-01-31T00:00:00Z",
        "evidence_snapshot_id": _fake_id("e"),
        "policy_snapshot_id": _fake_id("p"),
        "stop_state": "HALT_STRUCTURAL",
        "reasons": ["schema mismatch"],
        "blocking_object_ids": [],
    }
    validate_safety_artifact(obj)


def test_unsupported_schema_version_hard_fails():
    with pytest.raises(SafetySchemaError):
        validate_safety_artifact({"schema_version": "SafetyDryRunReportSchema:999"})


def test_missing_schema_version_hard_fails():
    with pytest.raises(SafetySchemaError):
        validate_safety_artifact({"artifact_type": "DryRunReport"})


def test_invalid_stop_state_hard_fails():
    obj = {
        "schema_version": "SafetyStopArtifactSchema:1",
        "artifact_type": "StopArtifact",
        "artifact_id": _fake_id("s"),
        "created_utc": "2026-01-31T00:00:00Z",
        "evidence_snapshot_id": _fake_id("e"),
        "policy_snapshot_id": _fake_id("p"),
        "stop_state": "NOT_A_STATE",
        "reasons": ["nope"],
        "blocking_object_ids": [],
    }
    with pytest.raises(SafetySchemaError):
        validate_safety_artifact(obj)
