from __future__ import annotations

from copy import deepcopy

from aletheia_forensis.safety.evaluator import evaluate_safety
from aletheia_forensis.safety.evaluator_types import SafetyEvaluatorInputs


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def _base_plan():
    return {
        "schema_version": "SafetyPlanSchema:1",
        "artifact_type": "SafetyPlan",
        "plan_id": _fake_id("1"),
        "policy_snapshot_id": _fake_id("p"),
        "evidence_snapshot_id": _fake_id("e"),
        "upstream_plan_ids": [_fake_id("u")],
    }


def test_evaluator_is_deterministic_for_identical_inputs():
    plan1 = _base_plan()
    plan2 = deepcopy(plan1)

    inputs1 = SafetyEvaluatorInputs(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=None,
        plan=plan1,
        inputs={"test": "determinism"},
        upstream_artifacts=None,
    )

    inputs2 = SafetyEvaluatorInputs(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=None,
        plan=plan2,
        inputs={"test": "determinism"},
        upstream_artifacts=None,
    )

    r1 = evaluate_safety(inputs1)
    r2 = evaluate_safety(inputs2)

    assert r1.kind == "DRY_RUN"
    assert r2.kind == "DRY_RUN"
    assert r1.dry_run_report == r2.dry_run_report
    assert r1.approval_request == r2.approval_request
