from __future__ import annotations

from copy import deepcopy

from aletheia_forensis.safety.evaluator import evaluate_safety
from aletheia_forensis.safety.evaluator_types import SafetyEvaluatorInputs


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def _base_plan():
    return {
        "schema_version": "SafetyPlanSchema:1",
        "policy_snapshot_id": _fake_id("p"),
        "evidence_snapshot_id": _fake_id("e"),
        "actions": [
            {"kind": "NOOP"},
        ],
        "approvals_required": False,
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

    assert r1.kind == r2.kind

    if r1.kind == "DRY_RUN":
        assert r1.dry_run_report == r2.dry_run_report
        assert r1.approval_request == r2.approval_request
    elif r1.kind == "STOP":
        assert r1.stop_artifact == r2.stop_artifact
    else:
        assert r1.rejection_record == r2.rejection_record


def test_action_order_does_not_affect_determinism():
    plan_a = {
        "schema_version": "SafetyPlanSchema:1",
        "policy_snapshot_id": _fake_id("p"),
        "evidence_snapshot_id": _fake_id("e"),
        "actions": [
            {"kind": "NOOP"},
            {"kind": "NOOP"},
        ],
        "approvals_required": False,
    }

    plan_b = {
        "schema_version": "SafetyPlanSchema:1",
        "policy_snapshot_id": _fake_id("p"),
        "evidence_snapshot_id": _fake_id("e"),
        "actions": [
            {"kind": "NOOP"},
            {"kind": "NOOP"},
        ],
        "approvals_required": False,
    }

    r1 = evaluate_safety(
        SafetyEvaluatorInputs(
            policy_snapshot_id=_fake_id("p"),
            evidence_snapshot_id=_fake_id("e"),
            toolchain_manifest_id=None,
            plan=plan_a,
            inputs={"test": "order_a"},
            upstream_artifacts=None,
        )
    )

    r2 = evaluate_safety(
        SafetyEvaluatorInputs(
            policy_snapshot_id=_fake_id("p"),
            evidence_snapshot_id=_fake_id("e"),
            toolchain_manifest_id=None,
            plan=plan_b,
            inputs={"test": "order_b"},
            upstream_artifacts=None,
        )
    )

    assert r1.kind == "DRY_RUN"
    assert r2.kind == "DRY_RUN"
    assert r1.dry_run_report == r2.dry_run_report
