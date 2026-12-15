from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict


# Canonical schema_version strings (what artifacts carry in "schema_version")
SAFETY_APPROVAL_REQUEST_SV = "SafetyApprovalRequestSchema:1"
SAFETY_APPROVAL_RECORD_SV = "SafetyApprovalRecordSchema:1"
SAFETY_PLAN_SV = "SafetyPlanSchema:1"
SAFETY_REJECTION_RECORD_SV = "SafetyRejectionRecordSchema:1"
SAFETY_STOP_ARTIFACT_SV = "SafetyStopArtifactSchema:1"
SAFETY_DRY_RUN_REPORT_SV = "SafetyDryRunReportSchema:1"

# Backing filenames (what exists on disk under src/aletheia_forensis/safety/schemas/)
_SCHEMA_FILES: Dict[str, str] = {
    SAFETY_APPROVAL_REQUEST_SV: "ApprovalRequestSchema_1.json",
    SAFETY_APPROVAL_RECORD_SV: "ApprovalRecordSchema_1.json",
    SAFETY_PLAN_SV: "PlanSchema_1.json",
    SAFETY_REJECTION_RECORD_SV: "RejectionRecordSchema_1.json",
    SAFETY_STOP_ARTIFACT_SV: "StopArtifactSchema_1.json",
    # NOTE: the on-disk file is named DryRunReportSchema_1.json, but its schema_version is SafetyDryRunReportSchema:1
    SAFETY_DRY_RUN_REPORT_SV: "DryRunReportSchema_1.json",
}


def _schemas_dir() -> Path:
    return Path(__file__).resolve().parent / "schemas"


def load_schema(schema_version: str) -> Dict[str, Any]:
    """
    Load a safety schema by its schema_version string.
    Raises KeyError if unknown.
    """
    fn = _SCHEMA_FILES[schema_version]  # KeyError if unsupported
    p = _schemas_dir() / fn
    return json.loads(p.read_text(encoding="utf-8"))


__all__ = [
    "SAFETY_APPROVAL_REQUEST_SV",
    "SAFETY_APPROVAL_RECORD_SV",
    "SAFETY_PLAN_SV",
    "SAFETY_REJECTION_RECORD_SV",
    "SAFETY_STOP_ARTIFACT_SV",
    "SAFETY_DRY_RUN_REPORT_SV",
    "load_schema",
]
