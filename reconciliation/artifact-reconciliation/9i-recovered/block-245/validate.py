from __future__ import annotations

from typing import Any, Dict, Mapping

import jsonschema

from .schemas import load_schema


class SafetySchemaError(ValueError):
    pass


class SafetySchemaVersionError(SafetySchemaError):
    pass


def validate_safety_artifact(obj: Mapping[str, Any]) -> Dict[str, Any]:
    """
    Strict validator for safety artifacts (Subsystem 5d schemas).

    IMPORTANT:
      - This MUST NOT route through dupe_mislabel.validate (different schema registry).
      - Hard-fail on unknown schema_version.
    """
    if not isinstance(obj, Mapping):
        raise SafetySchemaError("artifact must be a mapping")

    sv = obj.get("schema_version")
    if not isinstance(sv, str) or not sv:
        raise SafetySchemaError("missing/invalid schema_version")

    try:
        schema = load_schema(sv)
    except KeyError as e:
        raise SafetySchemaVersionError(f"Unsupported schema_version: {sv}") from e

    try:
        jsonschema.validate(instance=dict(obj), schema=schema)
    except jsonschema.ValidationError as e:
        raise SafetySchemaError(str(e)) from e

    return dict(obj)


__all__ = ["SafetySchemaError", "SafetySchemaVersionError", "validate_safety_artifact"]
