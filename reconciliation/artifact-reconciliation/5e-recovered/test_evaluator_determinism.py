from __future__ import annotations

from copy import deepcopy

from aletheia_forensis.safety.evaluator import evaluate_safety
from aletheia_forensis.safety.evaluator_types import SafetyEvaluatorInputs


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def _base_plan() -> dict:
    return {
        "schema_version": "SafetyPlanSchema:1",
        "artifact_type": "SafetyPlan",
        "plan_id": _fake_id("1"),
        "policy_snapshot_id": _fake_id("p"),
        "evidence_snapshot_id": _fake_id("e"),
        "upstream_plan_ids": [_fake_id("u")],
    }


def _strip_nondeterministic_fields(report: dict) -> dict:
    """
    Determinism rule (LOCKED):
    - artifact_id must be deterministic for identical inputs
    - created_utc is explicitly wall-clock / human-readable and is allowed to differ
    """
    d = dict(report)
    d.pop("created_utc", None)
    return d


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

    assert isinstance(r1.dry_run_report, dict)
    assert isinstance(r2.dry_run_report, dict)

    # The deterministic identity of the artifact must match.
    assert r1.dry_run_report.get("artifact_id") == r2.dry_run_report.get("artifact_id")

    # Full deterministic equality excluding wall-clock fields.
    dr1 = _strip_nondeterministic_fields(r1.dry_run_report)
    dr2 = _strip_nondeterministic_fields(r2.dry_run_report)
    assert dr1 == dr2
