from __future__ import annotations

from aletheia_forensis.safety.evaluator import evaluate_safety
from aletheia_forensis.safety.evaluator_types import SafetyEvaluatorInputs


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def test_evaluator_produces_dry_run_for_minimal_plan():
    """
    SafetyPlanSchema:1 is IDs-only (LOCKED):
      - NO actions
      - NO approvals_required
    A minimal, schema-valid plan must be accepted by the evaluator and should
    yield a DRY_RUN result with no approval request.
    """
    plan_id = _fake_id("1")
    policy_snapshot_id = _fake_id("p")
    evidence_snapshot_id = _fake_id("e")
    upstream_plan_id = _fake_id("u")

    plan = {
        "schema_version": "SafetyPlanSchema:1",
        "artifact_type": "SafetyPlan",
        "plan_id": plan_id,
        "policy_snapshot_id": policy_snapshot_id,
        "evidence_snapshot_id": evidence_snapshot_id,
        "upstream_plan_ids": [upstream_plan_id],
    }

    inputs = SafetyEvaluatorInputs(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=None,
        plan=plan,
        inputs={"test": "minimal"},
        upstream_artifacts=None,
    )

    res = evaluate_safety(inputs)

    assert res.kind == "DRY_RUN"
    assert res.approval_request is None

    report = res.dry_run_report
    assert isinstance(report, dict)

    # Dry-run reports must be bound to the same immutable snapshots.
    # (We assert the minimum that must be true regardless of any optional fields.)
    assert report.get("policy_snapshot_id") == policy_snapshot_id
    assert report.get("evidence_snapshot_id") == evidence_snapshot_id
    assert report.get("plan_id") == plan_id
