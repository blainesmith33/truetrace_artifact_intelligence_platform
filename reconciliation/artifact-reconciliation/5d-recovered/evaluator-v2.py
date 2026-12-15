from __future__ import annotations

from typing import Any, Callable, Optional, Tuple

from aletheia_forensis.safety.evaluator_types import (
    JsonDict,
    SafetyDryRunResult,
    SafetyEvaluationResult,
    SafetyEvaluatorInputs,
    SafetyRejectionResult,
    SafetyStopResult,
)
from aletheia_forensis.safety import build as safety_build
from aletheia_forensis.safety import rejection as safety_rejection
from aletheia_forensis.safety import scope_lock as safety_scope_lock
from aletheia_forensis.safety import validate as safety_validate


class SafetyEvaluatorError(Exception):
    """Internal evaluator error (should be converted to StopArtifact)."""


def _get_callable(mod: Any, names: list[str]) -> Optional[Callable[..., Any]]:
    for n in names:
        fn = getattr(mod, n, None)
        if callable(fn):
            return fn
    return None


def _call_validate(mod: Any, names: list[str], obj: Any) -> None:
    fn = _get_callable(mod, names)
    if fn is None:
        # If strict validator entrypoint name differs, halt structurally.
        raise SafetyEvaluatorError(f"Missing validator function: one of {names}")
    fn(obj)


def _structural_stop(
    *,
    inputs: SafetyEvaluatorInputs,
    code: str,
    message: str,
    details: Optional[JsonDict] = None,
) -> SafetyStopResult:
    """
    Build a StopArtifact for structural errors / authoritative conflicts.
    """
    build_stop = _get_callable(
        safety_build,
        [
            "build_stop_artifact_v1",
            "build_stop_artifact",
            "build_stop_artifact_schema_1",
            "build_stop",
        ],
    )
    if build_stop is None:
        # Can't even build a StopArtifact => raise hard (tests will catch).
        raise SafetyEvaluatorError(
            "Missing stop artifact builder in safety.build (expected build_stop_artifact_*)."
        )

    stop = build_stop(
        policy_snapshot_id=inputs.policy_snapshot_id,
        evidence_snapshot_id=inputs.evidence_snapshot_id,
        toolchain_manifest_id=inputs.toolchain_manifest_id,
        code=code,
        message=message,
        details=dict(details) if details else None,
    )

    _call_validate(
        safety_validate,
        ["validate_stop_artifact_strict", "validate_stop_artifact", "validate_stop"],
        stop,
    )
    return SafetyStopResult(kind="STOP", stop_artifact=stop)


def _policy_reject(
    *,
    inputs: SafetyEvaluatorInputs,
    rule_id: str,
    message: str,
    details: Optional[JsonDict] = None,
) -> SafetyRejectionResult:
    build_rej = _get_callable(
        safety_rejection,
        [
            "build_rejection_record_v1",
            "build_rejection_record",
            "build_rejection_record_schema_1",
            "build_rejection",
        ],
    )
    if build_rej is None:
        raise SafetyEvaluatorError(
            "Missing rejection builder in safety.rejection (expected build_rejection_record_*)."
        )

    rej = build_rej(
        policy_snapshot_id=inputs.policy_snapshot_id,
        evidence_snapshot_id=inputs.evidence_snapshot_id,
        toolchain_manifest_id=inputs.toolchain_manifest_id,
        rule_id=rule_id,
        message=message,
        details=dict(details) if details else None,
    )

    _call_validate(
        safety_validate,
        ["validate_rejection_record_strict", "validate_rejection_record", "validate_rejection"],
        rej,
    )
    return SafetyRejectionResult(kind="REJECT", rejection_record=rej)


def _require_ids_match_plan(inputs: SafetyEvaluatorInputs) -> Optional[SafetyStopResult]:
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
    plan = inputs.plan

    compute_digest = _get_callable(
        safety_scope_lock,
        [
            "compute_scope_lock_digest_v1",
            "compute_scope_lock_digest",
            "scope_lock_digest_v1",
            "scope_lock_digest",
        ],
    )
    if compute_digest is None:
        return (
            "",
            _structural_stop(
                inputs=inputs,
                code="HALT_STRUCTURAL:SCOPE_LOCK_API_MISSING",
                message="Safety scope_lock digest function is missing.",
                details={"expected_any_of": ["compute_scope_lock_digest_v1", "compute_scope_lock_digest"]},
            ),
        )

    try:
        digest = compute_digest(plan)
    except Exception as e:  # noqa: BLE001
        return (
            "",
            _structural_stop(
                inputs=inputs,
                code="HALT_STRUCTURAL:SCOPE_LOCK_COMPUTE_FAILED",
                message="Failed to compute scope-lock digest from plan.",
                details={"error": repr(e)},
            ),
        )

    embedded = plan.get("scope_lock_digest")
    if embedded is not None and embedded != digest:
        return (
            "",
            _structural_stop(
                inputs=inputs,
                code="HALT_STRUCTURAL:SCOPE_LOCK_DIGEST_MISMATCH",
                message="scope_lock_digest embedded in plan does not match recomputed digest.",
                details={"embedded": embedded, "recomputed": digest},
            ),
        )

    return digest, None


def _policy_checks(inputs: SafetyEvaluatorInputs, scope_lock_digest: str) -> Optional[SafetyEvaluationResult]:
    """
    Minimal, conservative policy enforcement.

    Structural halts:
    - missing / malformed actions list
    - unknown action kind

    Rejection:
    - (none wired yet) reserved for explicit policy rules once bound to your policy snapshot structure.

    Approval requirement:
    - evaluator will emit ApprovalRequest if plan says approvals_required == True.
      (Policy-derived approval gates can be added later.)
    """
    plan = inputs.plan

    actions = plan.get("actions")
    if actions is None:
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

    # Conservative allowlist (can be tightened once PlanSchema is inspected).
    allowed_kinds = {
        "MOVE",
        "COPY",
        "RENAME",
        "DELETE",
        "QUARANTINE",
        "TAG",
        "NOOP",
    }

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

    _ = scope_lock_digest
    return None


def evaluate_safety(inputs: SafetyEvaluatorInputs) -> SafetyEvaluationResult:
    """
    Produces exactly one of:
    - DryRunReport (+ ApprovalRequest if required)
    - StopArtifact
    - RejectionRecord
    """
    # 1) Validate plan strictly (schema hard-fail => StopArtifact)
    try:
        _call_validate(
            safety_validate,
            ["validate_plan_strict", "validate_plan", "validate_plan_schema_strict"],
            inputs.plan,
        )
    except Exception as e:  # noqa: BLE001
        # If validator is missing, treat as structural halt too (wrapped below).
        try:
            return _structural_stop(
                inputs=inputs,
                code="HALT_STRUCTURAL:PLAN_SCHEMA_INVALID",
                message="SafetyPlan failed strict schema validation.",
                details={"error": repr(e)},
            )
        except SafetyEvaluatorError as ee:
            # If we cannot build stop artifacts, raise hard.
            raise ee from e

    # 2) Check plan snapshot IDs match inputs
    stop = _require_ids_match_plan(inputs)
    if stop is not None:
        return stop

    # 3) Compute scope-lock digest and ensure consistency
    digest, stop2 = _compute_scope_lock_digest_strict(inputs)
    if stop2 is not None:
        return stop2

    # 4) Policy checks (minimal for now)
    policy_outcome = _policy_checks(inputs, digest)
    if policy_outcome is not None:
        return policy_outcome

    # 5) Build dry-run report (and possibly approval request)
    build_dry_run = _get_callable(
        safety_build,
        [
            "build_dry_run_report_v1",
            "build_dry_run_report",
            "build_dry_run_report_schema_1",
            "build_dry_run",
        ],
    )
    if build_dry_run is None:
        return _structural_stop(
            inputs=inputs,
            code="HALT_STRUCTURAL:DRY_RUN_BUILDER_MISSING",
            message="Missing dry-run report builder in safety.build.",
            details={"expected_any_of": ["build_dry_run_report_v1", "build_dry_run_report"]},
        )

    try:
        dry_run = build_dry_run(
            policy_snapshot_id=inputs.policy_snapshot_id,
            evidence_snapshot_id=inputs.evidence_snapshot_id,
            toolchain_manifest_id=inputs.toolchain_manifest_id,
            plan=inputs.plan,
            scope_lock_digest=digest,
            upstream_artifacts=inputs.upstream_artifacts,
        )
        _call_validate(
            safety_validate,
            ["validate_dry_run_report_strict", "validate_dry_run_report", "validate_dry_run"],
            dry_run,
        )

        approval_req = None
        approvals_required = bool(inputs.plan.get("approvals_required", False))
        if approvals_required:
            build_approval = _get_callable(
                safety_build,
                [
                    "build_approval_request_v1",
                    "build_approval_request",
                    "build_approval_request_schema_1",
                    "build_approval_request_from_dry_run",
                ],
            )
            if build_approval is None:
                return _structural_stop(
                    inputs=inputs,
                    code="HALT_STRUCTURAL:APPROVAL_BUILDER_MISSING",
                    message="Plan requires approval but approval request builder is missing.",
                    details={"expected_any_of": ["build_approval_request_v1", "build_approval_request"]},
                )

            approval_req = build_approval(
                policy_snapshot_id=inputs.policy_snapshot_id,
                evidence_snapshot_id=inputs.evidence_snapshot_id,
                toolchain_manifest_id=inputs.toolchain_manifest_id,
                scope_lock_digest=digest,
                dry_run_report_id=dry_run.get("dry_run_report_id"),
            )
            _call_validate(
                safety_validate,
                ["validate_approval_request_strict", "validate_approval_request", "validate_approval"],
                approval_req,
            )

        return SafetyDryRunResult(kind="DRY_RUN", dry_run_report=dry_run, approval_request=approval_req)

    except Exception as e:  # noqa: BLE001
        return _structural_stop(
            inputs=inputs,
            code="HALT_STRUCTURAL:DRY_RUN_BUILD_FAILED",
            message="Failed to build safety dry-run artifacts.",
            details={"error": repr(e)},
        )
