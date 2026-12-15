from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict

import jsonschema


class SafetySchemaError(ValueError):
    """Hard-fail for any safety artifact schema incompatibility or invalid payload."""


@dataclass(frozen=True)
class _SchemaRef:
    schema_version: str
    filename: str


_SCHEMA_DIR = Path(__file__).resolve().parent / "schemas"

# Authoritative list of supported safety schemas.
_SCHEMAS: Dict[str, _SchemaRef] = {
    "SafetyDryRunReportSchema:1": _SchemaRef(
        "SafetyDryRunReportSchema:1", "DryRunReportSchema_1.json"
    ),
    "SafetyApprovalRequestSchema:1": _SchemaRef(
        "SafetyApprovalRequestSchema:1", "ApprovalRequestSchema_1.json"
    ),
    "SafetyApprovalRecordSchema:1": _SchemaRef(
        "SafetyApprovalRecordSchema:1", "ApprovalRecordSchema_1.json"
    ),
    "SafetyStopArtifactSchema:1": _SchemaRef(
        "SafetyStopArtifactSchema:1", "StopArtifactSchema_1.json"
    ),
    "SafetyRejectionRecordSchema:1": _SchemaRef(
        "SafetyRejectionRecordSchema:1", "RejectionRecordSchema_1.json"
    ),
    "SafetyPlanSchema:1": _SchemaRef("SafetyPlanSchema:1", "PlanSchema_1.json"),
}


def _load_schema(schema_version: str) -> Dict[str, Any]:
    ref = _SCHEMAS.get(schema_version)
    if ref is None:
        raise SafetySchemaError(f"unsupported schema_version: {schema_version!r}")

    p = _SCHEMA_DIR / ref.filename
    try:
        raw = p.read_text(encoding="utf-8")
    except FileNotFoundError as e:
        raise SafetySchemaError(f"missing schema file for {schema_version}: {p}") from e

    if not raw.strip():
        raise SafetySchemaError(f"schema file is empty for {schema_version}: {p}")

    try:
        return json.loads(raw)
    except json.JSONDecodeError as e:
        raise SafetySchemaError(
            f"schema file is not valid JSON for {schema_version}: {p} ({e.msg})"
        ) from e


def validate_safety_artifact(obj: Dict[str, Any]) -> None:
    """
    Validate a Safety subsystem artifact.

    HARD FAILS:
    - missing schema_version
    - unsupported schema_version
    - any jsonschema validation error
    """
    sv = obj.get("schema_version")
    if not isinstance(sv, str) or not sv:
        raise SafetySchemaError("missing or invalid schema_version")

    schema = _load_schema(sv)
    try:
        jsonschema.validate(instance=obj, schema=schema)
    except jsonschema.ValidationError as e:
        raise SafetySchemaError(f"schema validation failed for {sv}: {e.message}") from e
