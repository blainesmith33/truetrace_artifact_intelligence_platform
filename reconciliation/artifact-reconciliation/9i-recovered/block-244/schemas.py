from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict


# Maps schema_version -> JSON filename (stored in ./schemas/)
_SCHEMA_MAP: dict[str, str] = {
    "ApprovalRecordSchema:1": "ApprovalRecordSchema_1.json",
    "ApprovalRequestSchema:1": "ApprovalRequestSchema_1.json",
    "DryRunReportSchema:1": "DryRunReportSchema_1.json",
    "PlanSchema:1": "PlanSchema_1.json",
    "RejectionRecordSchema:1": "RejectionRecordSchema_1.json",
    "StopArtifactSchema:1": "StopArtifactSchema_1.json",
}


def _schemas_dir() -> Path:
    return Path(__file__).resolve().parent / "schemas"


def load_schema(schema_version: str) -> Dict[str, Any]:
    if schema_version not in _SCHEMA_MAP:
        raise KeyError(schema_version)
    p = _schemas_dir() / _SCHEMA_MAP[schema_version]
    return json.loads(p.read_text(encoding="utf-8"))


__all__ = ["load_schema"]
