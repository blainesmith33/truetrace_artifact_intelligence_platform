from __future__ import annotations

from aletheia_forensis.safety.evaluator import evaluate_safety
from aletheia_forensis.safety.evaluator_types import SafetyEvaluatorInputs


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def test_evaluator_halts_on_schema_invalid_plan():
    inputs = SafetyEvaluatorInputs(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=None,
        plan={"not": "a valid plan"},
        inputs={"test": "schema_invalid"},
        upstream_artifacts=None,
    )
    res = evaluate_safety(inputs)
    assert res.kind == "STOP"
    assert isinstance(res.stop_artifact, dict)


def test_evaluator_halts_on_snapshot_id_mismatch():
    plan = {
        "schema_version": "SafetyPlanSchema:1",
        "artifact_type": "SafetyPlan",
        "plan_id": _fake_id("1"),
        "policy_snapshot_id": _fake_id("p"),
        "evidence_snapshot_id": _fake_id("e"),
        "upstream_plan_ids": [_fake_id("u")],
    }
    inputs = SafetyEvaluatorInputs(
        policy_snapshot_id=_fake_id("x"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=None,
        plan=plan,
        inputs={"test": "snapshot_mismatch"},
        upstream_artifacts=None,
    )
    res = evaluate_safety(inputs)
    assert res.kind == "STOP"
    assert isinstance(res.stop_artifact, dict)
