# src/aletheia_forensis/safety/validate.py

from __future__ import annotations

from typing import Any, Dict

from aletheia_forensis.dupe_mislabel.validate import validate_artifact


class SafetyValidationError(ValueError):
    pass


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
        raise SafetyValidationError(
            f"Unexpected schema_version: {report.get('schema_version')!r}"
        )

    if report.get("stop_state") != "RESOLVED":
        raise SafetyValidationError(
            f"DryRunReport must be RESOLVED, got {report.get('stop_state')!r}"
        )
