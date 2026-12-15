# Historical standalone artifact — src/aletheia_forensis/dupe_mislabel/correction_plan.py

Conversation: 4b (697e876d-4aa0-8331-bfcc-5b5d3257f764)
Raw JSON message ID: f26eb822-52e6-4dea-9ca2-b6085ffceb91
Payload ordinal: 74
Original path: src/aletheia_forensis/dupe_mislabel/correction_plan.py

Historical versioned candidate. Not current canonical implementation and not executed here.

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Sequence

from .ids import blake3_id_from_obj
from .validate import validate_artifact


# Locked action types (CorrectionPlanSchema:1)
ACTION_PROPOSE_RENAME = "PROPOSE_RENAME"
ACTION_PROPOSE_MOVE = "PROPOSE_MOVE"
ACTION_MARK_REDUNDANT = "MARK_REDUNDANT"
ACTION_GROUP_UNDER_CANONICAL = "GROUP_UNDER_CANONICAL"

_ALLOWED_ACTIONS = {
    ACTION_PROPOSE_RENAME,
    ACTION_PROPOSE_MOVE,
    ACTION_MARK_REDUNDANT,
    ACTION_GROUP_UNDER_CANONICAL,
}

# Forbidden operations (must hard-fail)
_FORBIDDEN_ACTIONS = {
    "DELETE",
    "OVERWRITE",
    "TRANSCODE",
    "REMUX",
    "MUTATE_METADATA",
}


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


@dataclass(frozen=True)
class PlanItemInput:
    """
    Minimal, schema-aligned input for a correction plan item.
    All fields here are descriptive proposals only.

    justification lists must be authoritative IDs only (no filenames).
    """
    action_type: str
    target_file_id: str
    proposed_path: Optional[str] = None
    proposed_name: Optional[str] = None
    duplicate_object_ids: Optional[Sequence[str]] = None
    mislabel_object_ids: Optional[Sequence[str]] = None
    evidence_ids: Optional[Sequence[str]] = None
    preconditions: Optional[Sequence[str]] = None
    reversal_recipe: str = "REVERSE_BY_RESTORING_PREVIOUS_PATH_AND_NAME"
    collision_check: str = "MUST_CHECK_NO_EXISTING_TARGET_COLLISION"


class CorrectionPlanError(ValueError):
    pass


def build_correction_plan(
    *,
    policy_snapshot_id: str,
    evidence_snapshot_ids: Sequence[str],
    toolchain_manifest_id: str,
    plan_items: Sequence[PlanItemInput],
    reversibility_statement: str,
    # Locked flags (must be true)
    dry_run_only: bool = True,
    requires_subsystem5_approval: bool = True,
) -> Dict[str, Any]:
    """
    LOCKED (Subsystem 4 Design):

    - dry_run_only MUST be true (hard-fail if false)
    - requires_subsystem5_approval MUST be true (hard-fail if false)
    - Forbidden operations MUST hard-fail (delete/overwrite/transcode/remux/metadata mutation)
    - Plan hash must be deterministic from canonical content
    """
    if dry_run_only is not True:
        raise CorrectionPlanError("Violation: dry_run_only must be true (dry-run only).")
    if requires_subsystem5_approval is not True:
        raise CorrectionPlanError("Violation: requires_subsystem5_approval must be true.")

    if not reversibility_statement or not isinstance(reversibility_statement, str):
        raise CorrectionPlanError("Missing required reversibility_statement.")

    # Deterministic ordering
    ev_snap_ids = sorted(set(evidence_snapshot_ids))

    built_items: List[Dict[str, Any]] = []
    for pi in plan_items:
        if pi.action_type in _FORBIDDEN_ACTIONS:
            raise CorrectionPlanError(f"Forbidden action_type: {pi.action_type}")
        if pi.action_type not in _ALLOWED_ACTIONS:
            raise CorrectionPlanError(f"Unsupported action_type: {pi.action_type}")

        if pi.action_type in (ACTION_PROPOSE_RENAME, ACTION_PROPOSE_MOVE):
            # at least one of proposed_path/proposed_name should be present
            if (pi.proposed_path is None) and (pi.proposed_name is None):
                raise CorrectionPlanError(
                    f"{pi.action_type} requires proposed_path and/or proposed_name."
                )

        item_core: Dict[str, Any] = {
            "action_type": pi.action_type,
            "target_file_id": pi.target_file_id,
            "proposed_path": pi.proposed_path,
            "proposed_name": pi.proposed_name,
            "justification": {
                "duplicate_object_ids": sorted(set(pi.duplicate_object_ids or [])),
                "mislabel_object_ids": sorted(set(pi.mislabel_object_ids or [])),
                "evidence_ids": sorted(set(pi.evidence_ids or [])),
            },
            "preconditions": list(pi.preconditions or []),
            "reversal_recipe": pi.reversal_recipe,
            "collision_check": pi.collision_check,
        }

        # Deterministic item_id from canonical content
        item_id = blake3_id_from_obj(item_core)
        item = dict(item_core)
        item["item_id"] = item_id
        built_items.append(item)

    # Deterministic item ordering by item_id
    built_items.sort(key=lambda x: x["item_id"])

    core_for_hash: Dict[str, Any] = {
        "schema_version": "CorrectionPlanSchema:1",
        "policy_snapshot_id": policy_snapshot_id,
        "evidence_snapshot_ids": ev_snap_ids,
        "toolchain_manifest_id": toolchain_manifest_id,
        "dry_run_only": True,
        "requires_subsystem5_approval": True,
        "reversibility_statement": reversibility_statement,
        "plan_items": built_items,
    }

    plan_hash = blake3_id_from_obj(core_for_hash)
    # Deterministic plan_id (content-addressed)
    plan_id = plan_hash

    obj: Dict[str, Any] = dict(core_for_hash)
    obj["plan_hash"] = plan_hash
    obj["plan_id"] = plan_id
    obj["created_timestamp_utc"] = _now_utc_iso()

    validate_artifact(obj)
    return obj
