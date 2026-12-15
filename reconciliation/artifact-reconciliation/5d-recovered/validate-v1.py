from __future__ import annotations

import json
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Any, Dict, Mapping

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
        "SafetyApprovalRecordSchema:

## User

sorry, didn't mean to stop you please do this again

## Assistant

All good. Here’s the **complete full-file replacement** for `src/aletheia_forensis/safety/validate.py` (no truncation).

## ✅ REPLACE: `src/aletheia_forensis/safety/validate.py`

```python
from __future__ import annotations

import json
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Any, Dict, Mapping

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


@lru_cache(maxsize=64)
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


@lru_cache(maxsize=64)
def _validator_for(schema_version: str) -> jsonschema.Draft202012Validator:
    schema = _load_schema(schema_version)
    try:
        jsonschema.Draft202012Validator.check_schema(schema)
    except Exception as e:  # noqa: BLE001
        raise SafetySchemaError(
            f"invalid JSON schema for {schema_version}: {e!r}"
        ) from e
    return jsonschema.Draft202012Validator(schema)


def validate_safety_artifact(obj: Mapping[str, Any]) -> None:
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

    v = _validator_for(sv)
    try:
        v.validate(instance=dict(obj))
    except jsonschema.ValidationError as e:
        raise SafetySchemaError(f"schema validation failed for {sv}: {e.message}") from e


# -----------------------------------------------------------------------------
# Strict convenience entrypoints (used by evaluator/tests)
# -----------------------------------------------------------------------------


def validate_plan_strict(obj: Mapping[str, Any]) -> None:
    validate_safety_artifact(_require_schema_version(obj, "SafetyPlanSchema:1"))


def validate_dry_run_report_strict(obj: Mapping[str, Any]) -> None:
    validate_safety_artifact(_require_schema_version(obj, "SafetyDryRunReportSchema:1"))


def validate_approval_request_strict(obj: Mapping[str, Any]) -> None:
    validate_safety_artifact(_require_schema_version(obj, "SafetyApprovalRequestSchema:1"))


def validate_approval_record_strict(obj: Mapping[str, Any]) -> None:
    validate_safety_artifact(_require_schema_version(obj, "SafetyApprovalRecordSchema:1"))


def validate_stop_artifact_strict(obj: Mapping[str, Any]) -> None:
    validate_safety_artifact(_require_schema_version(obj, "SafetyStopArtifactSchema:1"))


def validate_rejection_record_strict(obj: Mapping[str, Any]) -> None:
    validate_safety_artifact(_require_schema_version(obj, "SafetyRejectionRecordSchema:1"))


def _require_schema_version(obj: Mapping[str, Any], expected: str) -> Dict[str, Any]:
    sv = obj.get("schema_version")
    if sv != expected:
        raise SafetySchemaError(
            f"schema_version mismatch: expected {expected!r}, got {sv!r}"
        )
    return dict(obj)
