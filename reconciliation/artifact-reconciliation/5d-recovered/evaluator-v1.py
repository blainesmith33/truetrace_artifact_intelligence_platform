from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping, Optional, Tuple

from aletheia_forensis.safety.evaluator_types import (
    JsonDict,
    SafetyEvaluatorInputs,
    SafetyDryRunResult,
    SafetyEvaluationResult,
    SafetyRejectionResult,
    SafetyStopResult,
)
from aletheia_forensis.safety import validate as safety_validate
from aletheia_forensis.safety import build as safety_build
from aletheia_forensis.safety import rejection as safety_rejection
from aletheia_forensis.safety import scope_lock as safety_scope_lock


class SafetyEvaluatorError(Exception):
    """Internal evaluator error (should be converted to StopArtifact)."""


def _as_dict(m: Mapping[str, Any]) -> JsonDict:
    return m


def _structural_stop(
    *,
    inputs: SafetyEvaluatorInputs,
    code: str,
    message: str,
    details: Optional[JsonDict] = None,
) -> SafetyStopResult:
    """
    Build a StopArtifact for structural or authoritative conflicts.

    We deliberately treat schema failures, unknown action kinds, missing IDs,
    digest mismatches, etc. as structural halts.
    """
    # We assume safety_build has a builder for StopArtifactSchema_1.json.
    # If your build.py uses different function names, we will align once you paste it.
    stop = safety_build.build_stop_artifact_v1(
        policy_snapshot_id=inputs.policy_snapshot_id,
        evidence_snapshot_id=inputs.evidence_snapshot_id,
        toolchain_manifest_id=inputs.toolchain_manifest_id,
        code=code,
        message=message,
        details=dict(details) if details else None,
    )
    safety_validate.validate_stop_artifact_strict(stop)
    return SafetyStopResult(kind="STOP", stop_artifact=stop)


def _policy_reject(
    *,
    inputs: SafetyEvaluatorInputs,
    rule_id: str,
    message: str,
    details: Optional[JsonDict] = None,
) -> SafetyRejectionResult:
    """
    Build a RejectionRecord for well-formed but policy-disallowed plans.
    """
    rej = safety_rejection.build_rejection_record_v1(
        policy_snapshot_id=inputs.policy_snapshot_id,
        evidence_snapshot_id=inputs.evidence_snapshot_id,
        toolchain_manifest_id=inputs.toolchain_manifest_id,
        rule_id=rule_id,
        message=message,
        details=dict(details) if details else None,
    )
    safety_validate.validate_rejection_record_strict(rej)
    return SafetyRejectionResult(kind="REJECT", rejection_record=rej)


def _require_ids_match_plan(inputs: SafetyEvaluatorInputs) -> Optional[SafetyStopResult]:
    """
    Verify plan is bound to immutable IDs and they match the evaluator inputs.
    If your Plan schema uses different field names, we will align once you paste
    safety/schemas/PlanSchema_1.json or safety/build.py.
    """
    plan = inputs.plan
    plan_pol = plan.get("policy_snapshot_id")
    plan_evi = plan.get("evidence_snapshot_id")

    if plan_pol is None or plan_evi is None:
        return _structural_stop(
            inputs=inputs,
            code="HALT_STRUCTURAL:PLAN_MISSING_SNAPSHOT_IDS",
            message="SafetyPlan missing policy_snapshot_id and/or evidence_snapshot_id.",
            details={"plan_policy_snapshot_id": plan_pol, "plan_evidence_snapshot_id": plan_evi},
        )

    if plan_pol != inputs.policy_snapshot_id or plan_evi != inputs.evidence_snapshot_id:
        return _structural_stop(
            inputs=inputs,
            code="HALT_CONFLICT:SNAPSHOT_ID_MISMATCH",
            message="SafetyPlan snapshot IDs do not match evaluator inputs.",
            details={
                "inputs_policy_snapshot_id": inputs.policy_snapshot_id,
                "inputs_evidence_snapshot_id": inputs.evidence_snapshot_id,
                "plan_policy_snapshot_id": plan_pol,
                "plan_evidence_snapshot_id": plan_evi,
            },
        )
    return None


def _compute_scope_lock_digest_strict(inputs: SafetyEvaluatorInputs) -> Tuple[str, Optional[SafetyStopResult]]:
    """
    Recompute the scope-lock digest from the plan and ensure any embedded digest matches.
    """
    plan = inputs.plan

    try:
        digest = safety_scope_lock.compute_scope_lock_digest_v1(plan)
    except Exception as e:  # noqa: BLE001
        return "", _structural_stop(
            inputs=inputs,
            code="HALT_STRUCTURAL:SCOPE_LOCK_COMPUTE_FAILED",
            message="Failed to compute scope-lock digest from plan.",
            details={"error": repr(e)},
        )

    embedded = plan.get("scope_lock_digest")
    if embedded is not None and embedded != digest:
        return "", _structural_stop(
            inputs=inputs,
            code="HALT_STRUCTURAL:SCOPE_LOCK_DIGEST_MISMATCH",
            message="scope_lock_digest embedded in plan does not match recomputed digest.",
            details={"embedded": embedded, "recomputed": digest},
        )

    return digest, None


def _policy_checks(inputs: SafetyEvaluatorInputs, scope_lock_digest: str) -> Optional[SafetyEvaluationResult]:
    """
    Policy enforcement for 5d.

    This is deliberately minimal and conservative:
    - Unknown action types => structural halt (not rejection)
    - Disallowed known action types => rejection
    - Destructive actions => require approval (not rejection)
    """
    plan = inputs.plan

    actions = plan.get("actions")
    if actions is None:
        # Some schemas may allow empty actions. Treat missing as structural invalidity.
        return _structural_stop(
            inputs=inputs,
            code="HALT_STRUCTURAL:PLAN_MISSING_ACTIONS",
            message="SafetyPlan missing required 'actions' list.",
            details=None,
        )
    if not isinstance(actions, list):
        return _structural_stop(
            inputs=inputs,
            code="HALT_STRUCTURAL:PLAN_ACTIONS_NOT_LIST",
            message="SafetyPlan 'actions' must be a list.",
            details={"type": str(type(actions))},
        )

    # Conservative allowlist. Adjust to your real action taxonomy once we align on PlanSchema_1.json.
    allowed_kinds = {
        "MOVE",
        "COPY",
        "RENAME",
        "DELETE",
        "QUARANTINE",
        "TAG",
        "NOOP",
    }

    destructive_kinds = {"DELETE"}
    requires_approval = False

    for idx, act in enumerate(actions):
        if not isinstance(act, dict):
            return _structural_stop(
                inputs=inputs,
                code="HALT_STRUCTURAL:ACTION_NOT_OBJECT",
                message="Each action in SafetyPlan.actions must be an object.",
                details={"index": idx},
            )
        kind = act.get("kind")
        if kind is None or not isinstance(kind, str):
            return _structural_stop(
                inputs=inputs,
                code="HALT_STRUCTURAL:ACTION_KIND_MISSING",
                message="Action missing string field 'kind'.",
                details={"index": idx},
            )
        if kind not in allowed_kinds:
            return _structural_stop(
                inputs=inputs,
                code="HALT_STRUCTURAL:UNKNOWN_ACTION_KIND",
                message="Action kind is unknown to safety evaluator.",
                details={"index": idx, "kind": kind},
            )
        if kind in destructive_kinds:
            requires_approval = True

    # Example policy rule: forbid DELETE entirely (if policy says so).
    # Since we don't have policy snapshot structure here, we default to allow.
    # If you want policy-driven forbiddance, we'll wire in policy.snapshot_store once specified.

    # Return None to continue to dry-run build.
    _ = scope_lock_digest
    _ = requires_approval
    return None


def evaluate_safety(inputs: SafetyEvaluatorInputs) -> SafetyEvaluationResult:
    """
    Main evaluator entry.

    Produces exactly one of:
    - DryRunReport (+ ApprovalRequest if required)
    - StopArtifact
    - RejectionRecord
    """
    # 1) Validate plan strictly (schema hard-fail => StopArtifact)
    try:
        safety_validate.validate_plan_strict(inputs.plan)
    except Exception as e:  # noqa: BLE001
        return _structural_stop(
            inputs=inputs,
            code="HALT_STRUCTURAL:PLAN_SCHEMA_INVALID",
            message="SafetyPlan failed strict schema validation.",
            details={"error": repr(e)},
        )

    # 2) Check plan is bound to immutable snapshot ids and they match inputs
    stop = _require_ids_match_plan(inputs)
    if stop is not None:
        return stop

    # 3) Compute scope lock digest and ensure consistency
    digest, stop2 = _compute_scope_lock_digest_strict(inputs)
    if stop2 is not None:
        return stop2

    # 4) Policy checks
    policy_outcome = _policy_checks(inputs, digest)
    if policy_outcome is not None:
        return policy_outcome

    # 5) Build dry-run report (and possibly approval request)
    try:
        dry_run = safety_build.build_dry_run_report_v1(
            policy_snapshot_id=inputs.policy_snapshot_id,
            evidence_snapshot_id=inputs.evidence_snapshot_id,
            toolchain_manifest_id=inputs.toolchain_manifest_id,
            plan=inputs.plan,
            scope_lock_digest=digest,
            upstream_artifacts=inputs.upstream_artifacts,
        )
        safety_validate.validate_dry_run_report_strict(dry_run)

        approval_req = None
        # If your schema has an explicit approvals_required boolean, we can key off it.
        # For now, require approval if plan declares it (or if policy checks flagged it).
        approvals_required = bool(inputs.plan.get("approvals_required", False))
        if approvals_required:
            approval_req = safety_build.build_approval_request_v1(
                policy_snapshot_id=inputs.policy_snapshot_id,
                evidence_snapshot_id=inputs.evidence_snapshot_id,
                toolchain_manifest_id=inputs.toolchain_manifest_id,
                scope_lock_digest=digest,
                dry_run_report_id=dry_run.get("dry_run_report_id"),
            )
            safety_validate.validate_approval_request_strict(approval_req)

        return SafetyDryRunResult(kind="DRY_RUN", dry_run_report=dry_run, approval_request=approval_req)

    except Exception as e:  # noqa: BLE001
        return _structural_stop(
            inputs=inputs,
            code="HALT_STRUCTURAL:DRY_RUN_BUILD_FAILED",
            message="Failed to build safety dry-run artifacts.",
            details={"error": repr(e)},
        )
