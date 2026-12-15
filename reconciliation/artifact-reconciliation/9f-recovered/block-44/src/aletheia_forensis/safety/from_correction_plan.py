from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Dict, List, Sequence, Tuple

from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.ids.primitives import blake3_id

# Import validate module (API surface differs across iterations)
from aletheia_forensis.safety import validate as safety_validate


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _id_from_obj(obj: Dict[str, Any]) -> str:
    # ids.primitives.blake3_id already returns "blake3:<hex>"
    return blake3_id(canonical_json_bytes(obj))


def _validate_safety(obj: Dict[str, Any]) -> None:
    """
    Safety validate surface varies. Support the common variants without guessing names in callers.
    Hard-fail if no validation function exists.
    """
    # Preferred: single entrypoint
    fn = getattr(safety_validate, "validate_artifact", None)
    if callable(fn):
        fn(obj)
        return

    # Alternate common names
    fn = getattr(safety_validate, "validate", None)
    if callable(fn):
        fn(obj)
        return

    # Schema-specific validators (if present)
    sv = str(obj.get("schema_version", ""))
    if sv == "SafetyPlanSchema:1":
        fn = getattr(safety_validate, "validate_plan", None) or getattr(safety_validate, "validate_safety_plan", None)
        if callable(fn):
            fn(obj)
            return
    if sv == "SafetyDryRunReportSchema:1":
        fn = getattr(safety_validate, "validate_dry_run_report", None) or getattr(
            safety_validate, "validate_dryrun_report", None
        )
        if callable(fn):
            fn(obj)
            return
    if sv == "SafetyApprovalRequestSchema:1":
        fn = getattr(safety_validate, "validate_approval_request", None)
        if callable(fn):
            fn(obj)
            return
    if sv == "SafetyApprovalRecordSchema:1":
        fn = getattr(safety_validate, "validate_approval_record", None)
        if callable(fn):
            fn(obj)
            return

    raise RuntimeError("Safety validation entrypoint not found in aletheia_forensis.safety.validate")


@dataclass(frozen=True)
class SafetyBridgeOutputs:
    safety_plan: Dict[str, Any]
    dry_run_report: Dict[str, Any]
    approval_request: Dict[str, Any]


def _plan_step_from_item(item: Dict[str, Any]) -> Tuple[str, List[str], bool, str]:
    action = str(item.get("action_type", ""))
    target = str(item.get("target_file_id", ""))
    reversible = True  # schema requires reversal_recipe; treat as reversible
    notes = ""
    rr = item.get("reversal_recipe")
    if isinstance(rr, str) and rr:
        notes = f"reversal_recipe={rr}"
    return (action, [target], reversible, notes)


def build_safety_bundle_from_correction_plan(
    *,
    correction_plan: Dict[str, Any],
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    toolchain_manifest_id: str,
) -> SafetyBridgeOutputs:
    """
    Bridge CorrectionPlan -> SafetyPlan + DryRunReport + ApprovalRequest.

    This produces governance artifacts only. No filesystem mutation.
    """
    if correction_plan.get("schema_version") != "CorrectionPlanSchema:1":
        raise ValueError("correction_plan must be CorrectionPlanSchema:1")

    upstream_plan_id = correction_plan.get("plan_id")
    if not isinstance(upstream_plan_id, str) or not upstream_plan_id:
        raise ValueError("correction_plan.plan_id missing/invalid")

    # -------------------------
    # SafetyPlan
    # -------------------------
    safety_plan_core: Dict[str, Any] = {
        "schema_version": "SafetyPlanSchema:1",
        "artifact_type": "SafetyPlan",
        "plan_id": "",  # set after hash
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "upstream_plan_ids": [upstream_plan_id],
    }
    safety_plan_id = _id_from_obj({k: v for k, v in safety_plan_core.items() if k != "plan_id"})
    safety_plan_core["plan_id"] = safety_plan_id
    _validate_safety(safety_plan_core)

    # -------------------------
    # DryRunReport
    # -------------------------
    plan_items = correction_plan.get("plan_items", [])
    if not isinstance(plan_items, list) or not plan_items:
        raise ValueError("correction_plan.plan_items missing/invalid")

    would_happen: List[Dict[str, Any]] = []
    upstream_object_ids: List[str] = []
    for it in plan_items:
        if not isinstance(it, dict):
            continue
        item_id = it.get("item_id")
        if isinstance(item_id, str) and item_id:
            upstream_object_ids.append(item_id)

        action, target_ids, reversible, notes = _plan_step_from_item(it)
        step: Dict[str, Any] = {"action": action, "target_ids": target_ids, "reversible": reversible}
        if notes:
            step["notes"] = notes
        would_happen.append(step)

    if not would_happen:
        raise ValueError("No valid plan steps derived from correction_plan.plan_items")

    would_not_happen = [
        "DELETE will not occur (forbidden).",
        "OVERWRITE will not occur (forbidden).",
        "TRANSCODE/REMUX will not occur (forbidden).",
        "METADATA MUTATION will not occur (forbidden).",
        "No filesystem changes occur in dry-run.",
    ]

    cannot_happen: List[Dict[str, Any]] = [
        {
            "action": "EXECUTE_FILESYSTEM_MUTATION",
            "blocked_by_object_ids": [safety_plan_id],
            "reason": "Execution is blocked pending Subsystem 5 human approval.",
        }
    ]

    dry_run_core: Dict[str, Any] = {
        "schema_version": "SafetyDryRunReportSchema:1",
        "artifact_type": "DryRunReport",
        "artifact_id": "",  # set after hash
        "created_utc": _now_utc_iso(),
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "inputs": {
            "plan_ids": [safety_plan_id],
            "upstream_object_ids": sorted(set(upstream_object_ids)) or [upstream_plan_id],
        },
        "would_happen": would_happen,
        "would_not_happen": would_not_happen,
        "cannot_happen": cannot_happen,
        "stop_state": "BLOCKED_HUMAN",
        "approval_request_allowed": True,
        "explanation": "Dry-run derived from dupe_mislabel CorrectionPlan. No execution performed.",
    }

    dry_run_for_id = dict(dry_run_core)
    dry_run_for_id.pop("created_utc", None)
    dry_run_for_id.pop("artifact_id", None)
    dry_run_id = _id_from_obj(dry_run_for_id)
    dry_run_core["artifact_id"] = dry_run_id
    _validate_safety(dry_run_core)

    # -------------------------
    # ApprovalRequest
    # -------------------------
    actions_digest = _id_from_obj({"would_happen": would_happen})
    non_actions_digest = _id_from_obj({"would_not_happen": would_not_happen, "cannot_happen": cannot_happen})

    approval_req_core: Dict[str, Any] = {
        "schema_version": "SafetyApprovalRequestSchema:1",
        "artifact_type": "ApprovalRequest",
        "artifact_id": "",  # set after hash
        "created_utc": _now_utc_iso(),
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "plan_ids": [safety_plan_id],
        "dry_run_report_id": dry_run_id,
        "stop_state": "BLOCKED_HUMAN",
        "scope_lock": {
            "actions_digest": actions_digest,
            "non_actions_digest": non_actions_digest,
        },
        "explanation": "Approval required to proceed beyond dry-run. Request binds to digests of the dry-run semantics.",
    }

    approval_for_id = dict(approval_req_core)
    approval_for_id.pop("created_utc", None)
    approval_for_id.pop("artifact_id", None)
    approval_id = _id_from_obj(approval_for_id)
    approval_req_core["artifact_id"] = approval_id
    _validate_safety(approval_req_core)

    return SafetyBridgeOutputs(
        safety_plan=safety_plan_core,
        dry_run_report=dry_run_core,
        approval_request=approval_req_core,
    )
