from __future__ import annotations

from typing import Any, Dict

from aletheia_forensis.ids.primitives import blake3_id
from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.safety.validate import validate_safety_artifact


def build_dry_run_report(*, correction_plan: Dict[str, Any]) -> Dict[str, Any]:
    """
    Build a DryRunReportSchema:1 artifact from a CorrectionPlanSchema:1.

    Deterministic, IO-free.
    """
    # Core report (NO self-referential id field yet)
    report: Dict[str, Any] = {
        "schema_version": "DryRunReportSchema:1",
        "policy_snapshot_id": correction_plan["policy_snapshot_id"],
        "evidence_snapshot_ids": correction_plan["evidence_snapshot_ids"],
        "toolchain_manifest_id": correction_plan["toolchain_manifest_id"],
        "plan_id": correction_plan["plan_id"],
        "dry_run_only": True,
        "results": [],
        "stop_state": correction_plan["stop_state"],
    }

    # Deterministic id from canonical content (without the id field)
    report["dry_run_report_id"] = blake3_id(canonical_json_bytes(report))

    # Safety schema validation (the safety layer owns its own dispatch)
    validate_safety_artifact(report)
    return report
