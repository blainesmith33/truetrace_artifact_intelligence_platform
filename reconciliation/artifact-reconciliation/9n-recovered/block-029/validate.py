from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, Mapping

import jsonschema


class SchemaVersionError(ValueError):
    pass


class ArtifactValidationError(ValueError):
    pass


_SCHEMAS: Dict[str, str] = {
    "CorrectionPlanSchema:1": "correction_plan.schema.json",
    "CorrectionPlanSchema:2": "correction_plan_v2.schema.json",
}


def _schemas_dir() -> Path:
    return Path(__file__).resolve().parent / "schemas"


def _load_schema(schema_version: str) -> Dict[str, Any]:
    fname = _SCHEMAS.get(schema_version)
    if not fname:
        raise SchemaVersionError(f"Unsupported schema_version: {schema_version}")

    p = _schemas_dir() / fname
    if not p.exists():
        raise SchemaVersionError(f"Schema file missing for {schema_version}: {p}")

    return json.loads(p.read_text(encoding="utf-8"))


def validate_artifact(obj: Mapping[str, Any]) -> None:
    if not isinstance(obj, Mapping):
        raise TypeError("artifact must be a mapping")

    schema_version = obj.get("schema_version")
    if not isinstance(schema_version, str) or not schema_version:
        raise ArtifactValidationError("artifact missing/invalid schema_version")

    schema = _load_schema(schema_version)

    try:
        jsonschema.validate(instance=dict(obj), schema=schema)
    except jsonschema.ValidationError as e:
        raise ArtifactValidationError(str(e)) from e


__all__ = ["validate_artifact", "SchemaVersionError", "ArtifactValidationError"]
