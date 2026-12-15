from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Dict, List, Mapping, Optional, Sequence

from aletheia_forensis.ids.primitives import blake3_id
from aletheia_forensis.util.canonical_json import canonical_json_bytes

from .validate import validate_safety_artifact


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _id_from_obj(prefix: str, obj: Mapping[str, Any]) -> str:
    payload = (prefix + "\n").encode("utf-8") + canonical_json_bytes(obj) + b"\n"
    return blake3_id(payload)


def build_dry_run_report(*, correction_plan: Mapping[str, Any]) -> Dict[str, Any]:
    """
    Build a Subsystem 5 SafetyDryRunReportSchema:1 artifact from a CorrectionPlanSchema:1.
    """
    if not isinstance(correction_plan, Mapping):
        raise TypeError("correction_plan must be a mapping")

    plan_id = correction_plan.get("plan_id")
    if not isinstance(plan_id, str) or not plan_id:
        raise ValueError("correction_plan missing/invalid plan_id")

    policy_snapshot_id = correction_plan.get("policy_snapshot_id")
    if not isinstance(policy_snapshot_id, str) or not policy_snapshot_id:
        raise ValueError("correction_plan missing/invalid policy_snapshot_id")

    toolchain_manifest_id = correction_plan.get("toolchain_manifest_id")
    if not isinstance(toolchain_manifest_id, str) or not toolchain_manifest_id:
        raise ValueError("correction_plan missing/invalid toolchain_manifest_id")

    evidence_snapshot_ids = correction_plan.get("evidence_snapshot_ids")
    if not isinstance(evidence_snapshot_ids, list) or not evidence_snapshot_ids:
        raise ValueError("correction_plan missing/invalid evidence_snapshot_ids")
    if len(evidence_snapshot_ids) != 1:
        raise ValueError("SafetyDryRunReportSchema:1 requires exactly 1 evidence_snapshot_id")
    evidence_snapshot_id = evidence_snapshot_ids[0]
    if not isinstance(evidence_snapshot_id, str) or not evidence_snapshot_id:
        raise ValueError("correction_plan invalid evidence_snapshot_id[0]")

    plan_items = correction_plan.get("plan_items")
    if not isinstance(plan_items, list) or not plan_items:
        raise ValueError("correction_plan missing/invalid plan_items")

    # would_happen: one step per plan item
    would_happen: List[Dict[str, Any]] = []
    upstream_object_ids: List[str] = []

    for it in plan_items:
        if not isinstance(it, Mapping):
            continue
        action = it.get("action_type")
        target = it.get("target_file_id")
        if isinstance(action, str) and action and isinstance(target, str) and target:
            would_happen.append(
                {
                    "action": action,
                    "target_ids": [target],
                    "reversible": True,
                    "notes": "DRY_RUN_ONLY",
                }
            )

        just = it.get("justification")
        if isinstance(just, Mapping):
            for k in ("duplicate_object_ids", "mislabel_object_ids"):
                xs = just.get(k)
                if isinstance(xs, list):
                    for x in xs:
                        if isinstance(x, str) and x:
                            upstream_object_ids.append(x)

    # Schema requires minItems:1 for would_happen and inputs.upstream_object_ids.
    if not would_happen:
        would_happen = [
            {"action": "NO_OP", "target_ids": [plan_id], "reversible": True, "notes": "NO_VALID_PLAN_ITEMS"}
        ]

    upstream_set = sorted(set(upstream_object_ids))
    if not upstream_set:
        upstream_set = [plan_id]

    dry_run_only = bool(correction_plan.get("dry_run_only") is True)
    requires_subsystem5_approval = bool(correction_plan.get("requires_subsystem5_approval") is True)

    approval_request_allowed = bool(requires_subsystem5_approval and (not dry_run_only))

    # If an approval request is allowed, this report is a gating artifact -> BLOCKED_HUMAN.
    stop_state = "BLOCKED_HUMAN" if approval_request_allowed else "RESOLVED"

    core_for_id: Dict[str, Any] = {
        "schema_version": "SafetyDryRunReportSchema:1",
        "artifact_type": "DryRunReport",
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "inputs": {
            "plan_ids": [plan_id],
            "upstream_object_ids": upstream_set,
        },
        "would_happen": would_happen,
        "would_not_happen": ["NO_FILES_MODIFIED_DRY_RUN_ONLY"],
        "cannot_happen": [],
        "stop_state": stop_state,
        "approval_request_allowed": approval_request_allowed,
        "explanation": "Safety dry-run report derived from correction plan (no execution performed).",
    }

    artifact_id = _id_from_obj("SafetyDryRunReport:v1", core_for_id)

    report: Dict[str, Any] = dict(core_for_id)
    report["artifact_id"] = artifact_id
    report["created_utc"] = _now_utc_iso()

    validate_safety_artifact(report)
    return report


@dataclass(frozen=True)
class SafetyBundle:
    safety_plan: Dict[str, Any]
    dry_run_report: Dict[str, Any]
    approval_request: Dict[str, Any]


def build_safety_bundle_from_correction_plan(
    *,
    correction_plan: Mapping[str, Any],
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    toolchain_manifest_id: str,
) -> SafetyBundle:
    """
    Build the minimal Subsystem 5 bundle required by tests:
      - SafetyPlanSchema:1
      - SafetyDryRunReportSchema:1
      - SafetyApprovalRequestSchema:1

    Notes:
      - We derive the dry-run report from the plan.
      - If approval is required/allowed, both the report and request are BLOCKED_HUMAN.
    """
    # Build dry run report first (validated)
    dry = build_dry_run_report(correction_plan=correction_plan)

    # Sanity-check caller-supplied bindings match (do not override plan-derived values).
    if str(dry.get("evidence_snapshot_id")) != str(evidence_snapshot_id):
        raise ValueError("evidence_snapshot_id does not match derived dry run report")
    if str(dry.get("policy_snapshot_id")) != str(policy_snapshot_id):
        raise ValueError("policy_snapshot_id does not match derived dry run report")
    if str(dry.get("toolchain_manifest_id")) != str(toolchain_manifest_id):
        raise ValueError("toolchain_manifest_id does not match derived dry run report")

    plan_ids = dry.get("inputs", {}).get("plan_ids")
    if not isinstance(plan_ids, list) or not plan_ids:
        raise ValueError("dry run report missing inputs.plan_ids")

    approval_allowed = bool(dry.get("approval_request_allowed") is True)
    stop_state = "BLOCKED_HUMAN" if approval_allowed else "RESOLVED"

    # SafetyPlanSchema:1 (minimal, deterministic)
    plan_core: Dict[str, Any] = {
        "schema_version": "SafetyPlanSchema:1",
        "artifact_type": "Plan",
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "plan_ids": plan_ids,
        "stop_state": stop_state,
        "notes": "Safety plan derived from correction plan (no execution performed).",
    }
    plan_id = _id_from_obj("SafetyPlan:v1", plan_core)
    safety_plan = dict(plan_core)
    safety_plan["artifact_id"] = plan_id
    safety_plan["created_utc"] = _now_utc_iso()
    validate_safety_artifact(safety_plan)

    # SafetyApprovalRequestSchema:1 (minimal, deterministic)
    req_core: Dict[str, Any] = {
        "schema_version": "SafetyApprovalRequestSchema:1",
        "artifact_type": "ApprovalRequest",
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "dry_run_report_id": str(dry["artifact_id"]),
        "plan_ids": plan_ids,
        "stop_state": stop_state,
        "notes": "Approval requested for correction plan execution.",
    }
    approval_request_id = _id_from_obj("SafetyApprovalRequest:v1", req_core)
    approval_request = dict(req_core)
    approval_request["artifact_id"] = approval_request_id
    approval_request["created_utc"] = _now_utc_iso()
    validate_safety_artifact(approval_request)

    return SafetyBundle(
        safety_plan=safety_plan,
        dry_run_report=dry,
        approval_request=approval_request,
    )
