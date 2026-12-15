from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Dict

from aletheia_forensis.ids.primitives import blake3_id_from_obj
from aletheia_forensis.dupe_mislabel.validate import validate_artifact


def _now_utc_iso() -> str:
    return (
        datetime.now(timezone.utc)
        .replace(microsecond=0)
        .isoformat()
        .replace("+00:00", "Z")
    )


def build_dry_run_report(*, correction_plan: Dict[str, Any]) -> Dict[str, Any]:
    """
    Build a DryRunReportSchema:1 from a validated CorrectionPlanSchema:1.
    This is purely descriptive and non-authoritative.
    """

    report: Dict[str, Any] = {
        "schema_version": "DryRunReportSchema:1",
        "policy_snapshot_id": correction_plan["policy_snapshot_id"],
        "evidence_snapshot_ids": correction_plan["evidence_snapshot_ids"],
        "toolchain_manifest_id": correction_plan["toolchain_manifest_id"],
        "created_timestamp_utc": _now_utc_iso(),
        "plan_id": correction_plan["plan_id"],
        "plan_hash": correction_plan["plan_hash"],
        "dry_run_only": True,
        "results": [
            {
                "plan_item_id": item["item_id"],
                "action_type": item["action_type"],
                "target_file_id": item["target_file_id"],
                "would_execute": False,
                "reason": "DRY_RUN_ONLY",
            }
            for item in correction_plan["plan_items"]
        ],
    }

    report["report_id"] = blake3_id_from_obj(report)

    validate_artifact(report)
    return report
