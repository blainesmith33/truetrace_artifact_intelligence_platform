# src/aletheia_forensis/safety/from_correction_plan.py

from __future__ import annotations

from datetime import datetime, timezone
from typing import Dict, Any

from aletheia_forensis.safety.validate import validate_safety_artifact
from aletheia_forensis.util.blake3_id import blake3_id_from_obj


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def build_dry_run_report(
    *,
    correction_plan: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Build a DryRunReport from a validated CorrectionPlan.
    This performs NO filesystem mutations.
    """

    core = {
        "schema_version": "DryRunReportSchema:1",
        "policy_snapshot_id": correction_plan["policy_snapshot_id"],
        "plan_id": correction_plan["plan_id"],
        "plan_hash": correction_plan["plan_hash"],
        "toolchain_manifest_id": correction_plan["toolchain_manifest_id"],
        "created_timestamp_utc": _now_utc_iso(),
        "mutations": [],
        "notes": [
            "DRY_RUN_ONLY",
            "NO_FILESYSTEM_CHANGES_PERFORMED",
        ],
        "stop_state": "RESOLVED",
    }

    report_id = blake3_id_from_obj(core)

    report = dict(core)
    report["dry_run_report_id"] = report_id

    # SAFETY validator — NOT dupe/mislabel
    validate_safety_artifact(report)

    return report
