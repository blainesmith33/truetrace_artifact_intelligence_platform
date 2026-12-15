import pytest

from aletheia_forensis.safety.validate import SafetySchemaError, validate_safety_artifact


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def test_plan_valid_minimal():
    obj = {
        "schema_version": "SafetyPlanSchema:1",
        "artifact_type": "SafetyPlan",
        "plan_id": _fake_id("p"),
        "evidence_snapshot_id": _fake_id("e"),
        "policy_snapshot_id": _fake_id("s"),
        "upstream_plan_ids": [_fake_id("u")],
    }
    validate_safety_artifact(obj)


def test_plan_missing_upstream_hard_fails():
    obj = {
        "schema_version": "SafetyPlanSchema:1",
        "artifact_type": "SafetyPlan",
        "plan_id": _fake_id("p"),
        "evidence_snapshot_id": _fake_id("e"),
        "policy_snapshot_id": _fake_id("s"),
        "upstream_plan_ids": [],
    }
    with pytest.raises(SafetySchemaError):
        validate_safety_artifact(obj)
