# src/aletheia_forensis/safety/validate.py

from __future__ import annotations

from typing import Any, Dict

from aletheia_forensis.dupe_mislabel.validate import validate_artifact


class SafetySchemaError(ValueError):
    pass


def validate_safety_artifact(obj: Dict[str, Any]) -> None:
    """
    Generic safety-layer validation.

    Enforces:
    - Schema validity
    - Presence of stop_state
    """

    validate_artifact(obj)

    if "stop_state" not in obj:
        raise SafetySchemaError("Missing required field: stop_state")


def validate_dry_run_report(report: Dict[str, Any]) -> None:
    """
    Validate a DryRunReport artifact.

    LOCKED RULES:
    - Must be schema-valid
    - Must be RESOLVED
    - Dry-run reports never apply actions
    """

    validate_artifact(report)

    if report.get("schema_version") != "DryRunReportSchema:1":
        raise SafetySchemaError(
            f"Unexpected schema_version: {report.get('schema_version')!r}"
        )

    if report.get("stop_state") != "RESOLVED":
        raise SafetySchemaError(
            f"DryRunReport must be RESOLVED, got {report.get('stop_state')!r}"
        )
