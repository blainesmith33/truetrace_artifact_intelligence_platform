from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Dict, List, Sequence, Tuple

from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.ids.primitives import blake3_id as blake3_hex

from .validate import validate_artifact as validate_safety_artifact


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _blake3_id_from_obj(obj: Dict[str, Any]) -> str:
    return "blake3:" + blake3_hex(canonical_json_bytes(obj))


@dataclass(frozen=True)
class SafetyBridgeOutputs:
    safety_plan: Dict[str, Any]
    dry_run_report: Dict[str, Any]
    approval_request: Dict[str, Any]


def _plan_step_from_item(item: Dict[str, Any]) -> Tuple[str, List[str], bool, str]:
    """
    Return (action, target_ids, reversible, notes)
    """
    action = str(item.get("action_type", ""))
    target = str(item.get("target_file_id", ""))
    reversible = True  # CorrectionPlan schema requires reversal_recipe; we treat as reversible if present.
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
    Bridge rules:
    - SafetyPlanSchema requires: plan_id, evidence_snapshot_id, policy_snapshot_id, upstream_plan_ids, toolchain_manifest_id
    - DryRunReportSchema requires: inputs.plan_ids, inputs.upstream_object_ids, would_happen[], would_not_happen[], cannot_happen[]
    - ApprovalRequestSchema requires: stop_state=BLOCKED_HUMAN + scope_lock digests

    NOTE: This does not execute anything. It produces governance artifacts only.
    """
    if correction_plan.get("schema_version") != "CorrectionPlanSchema:1":
        raise ValueError("correction_plan must be CorrectionPlanSchema:1")

    upstream_plan_id = correction_plan.get("plan_id")
    if not isinstance(upstream_plan_id, str):
        raise ValueError("correction_plan.plan_id missing/invalid")

    # -------------------------
    # SafetyPlan
    # -------------------------
    safety_plan_core: Dict[str, Any] = {
        "schema_version": "SafetyPlanSchema:1",
        "artifact_type": "SafetyPlan",
        # Deterministic plan_id for safety artifact from binding inputs
        "plan_id": "",  # set after hash
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "upstream_plan_ids": [upstream_plan_id],
    }
    safety_plan_id = _blake3_id_from_obj({k: v for k, v in safety_plan_core.items() if k != "plan_id"})
    safety_plan_core["plan_id"] = safety_plan_id
    validate_safety_artifact(safety_plan_core)

    # -------------------------
    # DryRunReport
    # -------------------------
    plan_items = correction_plan.get("plan_items", [])
    if not isinstance(plan_items, list) or not plan_items:
        raise ValueError("correction_plan.plan_items missing/invalid")

    # would_happen = derived plan steps (rename/move/mark redundant/group)
    would_happen: List[Dict[str, Any]] = []
    upstream_object_ids: List[str] = []
    for it in plan_items:
        if not isinstance(it, dict):
            continue
        item_id = it.get("item_id")
        if isinstance(item_id, str):
            upstream_object_ids.append(item_id)

        action, target_ids, reversible, notes = _plan_step_from_item(it)
        step: Dict[str, Any] = {"action": action, "target_ids": target_ids, "reversible": reversible}
        if notes:
            step["notes"] = notes
        would_happen.append(step)

    if not would_happen:
        raise ValueError("No valid plan steps derived from correction_plan.plan_items")

    # would_not_happen: explicitly state forbidden actions
    would_not_happen = [
        "DELETE will not occur (forbidden).",
        "OVERWRITE will not occur (forbidden).",
        "TRANSCODE/REMUX will not occur (forbidden).",
        "METADATA MUTATION will not occur (forbidden).",
        "No filesystem changes occur in dry-run.",
    ]

    cannot_happen: List[Dict[str, Any]] = []
    # We can’t compute real collisions here (CorrectionPlan encodes performed=False)
    # but we can declare that execution cannot happen without approval.
    cannot_happen.append(
        {
            "action": "EXECUTE_FILESYSTEM_MUTATION",
            "blocked_by_object_ids": [safety_plan_id],
            "reason": "Execution is blocked pending Subsystem 5 human approval.",
        }
    )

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
    dry_run_id = _blake3_id_from_obj(dry_run_for_id)
    dry_run_core["artifact_id"] = dry_run_id
    validate_safety_artifact(dry_run_core)

    # -------------------------
    # ApprovalRequest
    # -------------------------
    # Minimal scope_lock digests: bind to would_happen / would_not_happen content.
    actions_digest = _blake3_id_from_obj({"would_happen": would_happen})
    non_actions_digest = _blake3_id_from_obj({"would_not_happen": would_not_happen, "cannot_happen": cannot_happen})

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
        "explanation": "Approval required to proceed beyond dry-run. This request binds to digests of the dry-run semantics.",
    }

    approval_for_id = dict(approval_req_core)
    approval_for_id.pop("created_utc", None)
    approval_for_id.pop("artifact_id", None)
    approval_id = _blake3_id_from_obj(approval_for_id)
    approval_req_core["artifact_id"] = approval_id
    validate_safety_artifact(approval_req_core)

    return SafetyBridgeOutputs(
        safety_plan=safety_plan_core,
        dry_run_report=dry_run_core,
        approval_request=approval_req_core,
    )
