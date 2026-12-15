# src/aletheia_forensis/safety/from_correction_plan.py

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Dict, List

from aletheia_forensis.dupe_mislabel.validate import validate_artifact


def _now_utc_iso() -> str:
    return (
        datetime.now(timezone.utc)
        .replace(microsecond=0)
        .isoformat()
        .replace("+00:00", "Z")
    )


def build_dry_run_report(
    *,
    correction_plan: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Build a DryRunReport from a CorrectionPlan.

    LOCKED BEHAVIOR:
    - NO filesystem mutation
    - NO approval bypass
    - Each plan item is marked NOT_APPLIED
    - Deterministic except timestamp
    """

    validate_artifact(correction_plan)

    items: List[Dict[str, Any]] = []
    for pi in correction_plan["plan_items"]:
        items.append(
            {
                "item_id": pi["item_id"],
                "action_type": pi["action_type"],
                "target_file_id": pi["target_file_id"],
                "applied": False,
                "reason": "DRY_RUN_ONLY",
            }
        )

    report: Dict[str, Any] = {
        "schema_version": "DryRunReportSchema:1",
        "plan_id": correction_plan["plan_id"],
        "policy_snapshot_id": correction_plan["policy_snapshot_id"],
        "evidence_snapshot_ids": correction_plan["evidence_snapshot_ids"],
        "toolchain_manifest_id": correction_plan["toolchain_manifest_id"],
        "created_timestamp_utc": _now_utc_iso(),
        "results": items,
        "stop_state": "RESOLVED",
    }

    validate_artifact(report)
    return report
