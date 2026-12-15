from __future__ import annotations

import json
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


# Conservative allowlist until/unless PlanSchema dictates a different taxonomy.
_ALLOWED_KINDS = {
    "MOVE",
    "COPY",
    "RENAME",
    "DELETE",
    "QUARANTINE",
    "TAG",
    "NOOP",
}

# If present, any of these implies the plan mutates data and therefore may require approval.
_MUTATING_KINDS = {
    "MOVE",
    "COPY",
    "RENAME",
    "DELETE",
    "QUARANTINE",
    "TAG",
}


def _stable_json(obj: Any) -> str:
    # Deterministic serialization for notes/details.
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def _stop(
    *,
    inputs: SafetyEvaluatorInputs,
    stop_state: str,
    reasons: List[str],
    blocking_object_ids: Optional[List[str]] = None,
    notes: Optional[str] = None,
) -> SafetyStopResult:
    stop = build_stop_artifact(
        evidence_snapshot_id=inputs.evidence_snapshot_id,
        policy_snapshot_id=inputs.policy_snapshot_id,
        stop_state=stop_state,
        reasons=reasons,
        blocking_object_ids=list(blocking_object_ids or []),
        toolchain_manifest_id=inputs.toolchain_manifest_id,
        notes=notes,
    )
    validate_stop_artifact_strict(stop)
    return SafetyStopResult(kind="STOP", stop_artifact=stop)


def _reject(
    *,
    inputs: SafetyEvaluatorInputs,
    stop_state: str,
    reasons: List[str],
    blocking_object_ids: Optional[List[str]] = None,
    notes: Optional[str] = None,
) -> SafetyRejectionResult:
    rej = build_rejection_record(
        evidence_snapshot_id=inputs.evidence_snapshot_id,
        policy_snapshot_id=inputs.policy_snapshot_id,
        stop_state=stop_state,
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
            notes=_stable_json(
                {
                    "plan_policy_snapshot_id": plan_pol,
                    "plan_evidence_snapshot_id": plan_evi,
                }
            ),
        )

    if plan_pol != inputs.policy_snapshot_id or plan_evi != inputs.evidence_snapshot_id:
        return _stop(
            inputs=inputs,
            stop_state="HALT_CONFLICT",
            reasons=["SNAPSHOT_ID_MISMATCH"],
            notes=_stable_json(
                {
                    "inputs_policy_snapshot_id": inputs.policy_snapshot_id,
                    "inputs_evidence_snapshot_id": inputs.evidence_snapshot_id,
                    "plan_policy_snapshot_id": plan_pol,
                    "plan_evidence_snapshot_id": plan_evi,
                }
            ),
        )

    return None


def _extract_actions(inputs: SafetyEvaluatorInputs) -> tuple[Optional[List[Dict[str, Any]]], Optional[SafetyStopResult]]:
    plan = inputs.plan
    actions = plan.get("actions")

    if actions is None:
        return None, _stop(
            inputs=inputs,
            stop_state="HALT_STRUCTURAL",
            reasons=["PLAN_MISSING_ACTIONS"],
        )

    if not isinstance(actions, list):
        return None, _stop(
            inputs=inputs,
            stop_state="HALT_STRUCTURAL",
            reasons=["PLAN_ACTIONS_NOT_LIST"],
            notes=_stable_json({"type": str(type(actions))}),
        )

    normalized: List[Dict[str, Any]] = []
    for idx, act in enumerate(actions):
        if not isinstance(act, dict):
            return None, _stop(
                inputs=inputs,
                stop_state="HALT_STRUCTURAL",
                reasons=["ACTION_NOT_OBJECT"],
                notes=_stable_json({"index": idx}),
            )

        kind = act.get("kind")
        if kind is None or not isinstance(kind, str):
            return None, _stop(
                inputs=inputs,
                stop_state="HALT_STRUCTURAL",
                reasons=["ACTION_KIND_MISSING"],
                notes=_stable_json({"index": idx}),
            )

        if kind not in _ALLOWED_KINDS:
            return None, _stop(
                inputs=inputs,
                stop_state="HALT_STRUCTURAL",
                reasons=["UNKNOWN_ACTION_KIND"],
                notes=_stable_json({"index": idx, "kind": kind}),
            )

        # Preserve action payload verbatim (authoritative intent), but add stable index for traceability.
        a2 = dict(act)
        a2.setdefault("index", idx)
        normalized.append(a2)

    return normalized, None


def evaluate_safety(inputs: SafetyEvaluatorInputs) -> SafetyEvaluationResult:
    """
    Safety Evaluator (Subsystem 5d)

    Output: exactly one of
      - DryRunReport (+ ApprovalRequest if approvals required)
      - StopArtifact
      - RejectionRecord
    """
    # 1) Strict plan schema validation (hard-fail => StopArtifact).
    try:
        validate_plan_strict(inputs.plan)
    except SafetySchemaError as e:
        return _stop(
            inputs=inputs,
            stop_state="HALT_STRUCTURAL",
            reasons=["PLAN_SCHEMA_INVALID"],
            notes=str(e),
        )

    # 2) Enforce plan snapshot IDs match evaluator inputs.
    stop = _require_ids_match_plan(inputs)
    if stop is not None:
        return stop

    # 3) Extract + validate actions structurally.
    actions, stop2 = _extract_actions(inputs)
    if stop2 is not None:
        return stop2
    assert actions is not None

    # 4) Determine whether approval is required.
    approvals_required = bool(inputs.plan.get("approvals_required", False))
    mutates = any(a.get("kind") in _MUTATING_KINDS for a in actions)
    # Policy hook point: today, approvals are driven by plan flag; mutating actions are informational.
    approval_request_allowed = approvals_required

    # 5) Build DryRunReport.
    # The schema requires these fields; we keep this deterministic and conservative.
    dr_inputs: Dict[str, Any] = {
        "policy_snapshot_id": inputs.policy_snapshot_id,
        "evidence_snapshot_id": inputs.evidence_snapshot_id,
    }
    if inputs.toolchain_manifest_id:
        dr_inputs["toolchain_manifest_id"] = inputs.toolchain_manifest_id

    explanation = None
    if mutates and not approvals_required:
        # Descriptive note only; does not change decision.
        explanation = "Plan contains mutating actions but approvals_required is false."

    dry_run = build_dry_run_report(
        evidence_snapshot_id=inputs.evidence_snapshot_id,
        policy_snapshot_id=inputs.policy_snapshot_id,
        toolchain_manifest_id=inputs.toolchain_manifest_id,
        inputs=dr_inputs,
        would_happen=actions,
        would_not_happen=[],
        cannot_happen=[],
        stop_state="BLOCKED_HUMAN" if approvals_required else "RESOLVED",
        approval_request_allowed=approval_request_allowed,
        explanation=explanation,
    )
    validate_dry_run_report_strict(dry_run)

    # 6) If approvals required, build ApprovalRequest.
    approval_req = None
    if approvals_required:
        # PlanSchema_1.json is not yet provided here; we conservatively accept either:
        # - plan_ids field (list[str]) OR
        # - plan_id (single str)
        plan_ids_raw = inputs.plan.get("plan_ids")
        if isinstance(plan_ids_raw, list) and all(isinstance(x, str) for x in plan_ids_raw):
            plan_ids = list(plan_ids_raw)
        else:
            plan_id = inputs.plan.get("plan_id")
            plan_ids = [plan_id] if isinstance(plan_id, str) else []

        approval_req = build_approval_request(
            evidence_snapshot_id=inputs.evidence_snapshot_id,
            policy_snapshot_id=inputs.policy_snapshot_id,
            toolchain_manifest_id=inputs.toolchain_manifest_id,
            plan_ids=plan_ids,
            dry_run_report=dry_run,
        )
        validate_approval_request_strict(approval_req)

    return SafetyDryRunResult(kind="DRY_RUN", dry_run_report=dry_run, approval_request=approval_req)
