from __future__ import annotations

from typing import Any, Dict, List, Optional

from aletheia_forensis.safety.evaluator_types import (
    SafetyDryRunResult,
    SafetyEvaluationResult,
    SafetyEvaluatorInputs,
    SafetyRejectionResult,
    SafetyStopResult,
)
from aletheia_forensis.safety.build import (
    build_approval_request,
    build_dry_run_report,
    build_stop_artifact,
)
from aletheia_forensis.safety.rejection import build_rejection_record
from aletheia_forensis.safety.validate import (
    SafetySchemaError,
    validate_approval_request_strict,
    validate_dry_run_report_strict,
    validate_plan_strict,
    validate_rejection_record_strict,
    validate_stop_artifact_strict,
)


def _detail_reason(detail: Optional[str]) -> List[str]:
    """
    StopArtifactSchema:1 does not allow notes or extra properties.
    Any detail must be encoded into reasons[].
    """
    if not detail:
        return []
    return [f"DETAIL:{detail}"]


def _stop(
    *,
    inputs: SafetyEvaluatorInputs,
    stop_state: str,
    reasons: List[str],
    blocking_object_ids: Optional[List[str]] = None,
    detail: Optional[str] = None,
) -> SafetyStopResult:
    stop = build_stop_artifact(
        evidence_snapshot_id=inputs.evidence_snapshot_id,
        policy_snapshot_id=inputs.policy_snapshot_id,
        stop_state=stop_state,
        reasons=list(reasons) + _detail_reason(detail),
        blocking_object_ids=list(blocking_object_ids or []),
        toolchain_manifest_id=inputs.toolchain_manifest_id,
    )
    validate_stop_artifact_strict(stop)
    return SafetyStopResult(kind="STOP", stop_artifact=stop)


def _reject(
    *,
    inputs: SafetyEvaluatorInputs,
    reasons: List[str],
    blocking_object_ids: Optional[List[str]] = None,
    notes: Optional[str] = None,
) -> SafetyRejectionResult:
    """
    Build a RejectionRecord.

    IMPORTANT (schema-locked):
    - RejectionRecordSchema_1.json sets stop_state = const "HALT_STRUCTURAL".
      Therefore callers MUST NOT supply an arbitrary stop_state.
    """
    rej = build_rejection_record(
        evidence_snapshot_id=inputs.evidence_snapshot_id,
        policy_snapshot_id=inputs.policy_snapshot_id,
        reasons=reasons,
        blocking_object_ids=list(blocking_object_ids or []),
        toolchain_manifest_id=inputs.toolchain_manifest_id,
        notes=notes,
    )
    validate_rejection_record_strict(rej)
    return SafetyRejectionResult(kind="REJECT", rejection_record=rej)


def _require_ids_match_plan(inputs: SafetyEvaluatorInputs) -> Optional[SafetyStopResult]:
    plan = inputs.plan
    plan_pol = plan.get("policy_snapshot_id")
    plan_evi = plan.get("evidence_snapshot_id")

    if plan_pol is None or plan_evi is None:
        return _stop(
            inputs=inputs,
            stop_state="HALT_STRUCTURAL",
            reasons=["PLAN_MISSING_SNAPSHOT_IDS"],
        )

    if plan_pol != inputs.policy_snapshot_id or plan_evi != inputs.evidence_snapshot_id:
        return _stop(
            inputs=inputs,
            stop_state="HALT_CONFLICT",
            reasons=["SNAPSHOT_ID_MISMATCH"],
        )

    return None


def evaluate_safety(inputs: SafetyEvaluatorInputs) -> SafetyEvaluationResult:
    """
    Safety Evaluator (Subsystem 5d)

    Input SafetyPlanSchema:1 contains only orchestration IDs:
      - plan_id
      - upstream_plan_ids

    This evaluator therefore:
      - validates schema + snapshot binding
      - emits a DryRunReport
      - never executes anything, never mutates anything
    """
    # 1) Strict plan schema validation (hard-fail => StopArtifact).
    try:
        validate_plan_strict(inputs.plan)
    except SafetySchemaError as e:
        return _stop(
            inputs=inputs,
            stop_state="HALT_STRUCTURAL",
            reasons=["PLAN_SCHEMA_INVALID"],
            detail=str(e),
        )

    # 2) Enforce plan snapshot IDs match evaluator inputs.
    stop = _require_ids_match_plan(inputs)
    if stop is not None:
        return stop

    # 3) Extract plan IDs (schema-required).
    plan_id = inputs.plan.get("plan_id")
    upstream_plan_ids = inputs.plan.get("upstream_plan_ids")

    if not isinstance(plan_id, str) or len(plan_id) < 10:
        return _stop(
            inputs=inputs,
            stop_state="HALT_STRUCTURAL",
            reasons=["PLAN_ID_INVALID"],
        )

    # HARDENING: validate upstream_plan_ids items + normalize deterministically.
    if not isinstance(upstream_plan_ids, list) or not upstream_plan_ids:
        return _stop(
            inputs=inputs,
            stop_state="HALT_STRUCTURAL",
            reasons=["UPSTREAM_PLAN_IDS_INVALID"],
        )

    normalized_upstream_ids: List[str] = []
    for x in upstream_plan_ids:
        if not isinstance(x, str) or len(x) < 10:
            return _stop(
                inputs=inputs,
                stop_state="HALT_STRUCTURAL",
                reasons=["UPSTREAM_PLAN_IDS_INVALID"],
            )
        normalized_upstream_ids.append(x)

    # Deterministic ordering so artifact_id cannot drift due to input ordering.
    normalized_upstream_ids = sorted(normalized_upstream_ids)

    # 4) Build DryRunReport.
    #
    # SafetyDryRunReportSchema:1 requires:
    # - inputs.plan_ids, inputs.upstream_object_ids (and no other keys)
    # - would_happen minItems=1 with plan_step objects
    # - would_not_happen minItems=1 (strings)
    dr_inputs: Dict[str, Any] = {
        "plan_ids": [plan_id],
        "upstream_object_ids": normalized_upstream_ids,
    }

    # Minimal schema-valid placeholder step.
    # Because SafetyPlanSchema:1 does not encode actions, we emit a deterministic
    # "NOOP/PLACEHOLDER" step indicating evaluation did not derive executable actions.
    would_happen = [
        {
            "action": "NOOP_PLACEHOLDER",
            "target_ids": [plan_id],
            "reversible": True,
            "notes": "SafetyPlanSchema:1 contains IDs only; evaluator did not derive executable actions.",
        }
    ]

    would_not_happen = [
        "No executable actions derived by evaluator from SafetyPlanSchema:1 (IDs-only)."
    ]

    dry_run = build_dry_run_report(
        evidence_snapshot_id=inputs.evidence_snapshot_id,
        policy_snapshot_id=inputs.policy_snapshot_id,
        toolchain_manifest_id=inputs.toolchain_manifest_id,
        inputs=dr_inputs,
        would_happen=would_happen,
        would_not_happen=would_not_happen,
        cannot_happen=[],
        stop_state="UNKNOWN_PENDING",
        approval_request_allowed=False,
        explanation=(
            "SafetyPlanSchema:1 contains orchestration IDs only; evaluator did not derive "
            "executable actions."
        ),
    )
    validate_dry_run_report_strict(dry_run)

    # 5) Approval request is not emitted here because we did not derive actions.
    approval_req = None

    # Keep these referenced so the module remains “wired” for future evolution without lint churn.
    _ = build_approval_request
    _ = validate_approval_request_strict
    _ = _reject

    return SafetyDryRunResult(kind="DRY_RUN", dry_run_report=dry_run, approval_request=approval_req)
