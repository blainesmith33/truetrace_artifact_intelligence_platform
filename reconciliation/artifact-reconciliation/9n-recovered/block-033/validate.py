from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any, Dict, Mapping

import jsonschema


class SchemaVersionError(ValueError):
    pass


class ArtifactValidationError(ValueError):
    pass


# Explicit overrides where filename does NOT follow the normal pattern.
_EXPLICIT: Dict[str, str] = {
    "CorrectionPlanSchema:1": "correction_plan.schema.json",
    "CorrectionPlanSchema:2": "correction_plan_v2.schema.json",
}


def _schemas_dir() -> Path:
    return Path(__file__).resolve().parent / "schemas"


def _camel_to_snake(s: str) -> str:
    # "DuplicateObject" -> "duplicate_object"
    s = re.sub(r"(.)([A-Z][a-z]+)", r"\1_\2", s)
    s = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", s)
    return s.lower()


def _infer_schema_filename(schema_version: str) -> str:
    """
    Default filename rule used across dupe_mislabel schemas:
      <ArtifactName>.schema.json

    Where schema_version is like:
      DuplicateObjectSchema:1
      DuplicateClusterSchema:1
      MislabelObjectSchema:1
      CorrectionPlanSchema:1

    We drop trailing 'Schema' and snake_case the rest:
      DuplicateObjectSchema -> duplicate_object.schema.json
    """
    name = schema_version.split(":", 1)[0]
    if not name.endswith("Schema"):
        raise SchemaVersionError(f"Unsupported schema_version: {schema_version}")
    base = name[: -len("Schema")]
    if not base:
        raise SchemaVersionError(f"Unsupported schema_version: {schema_version}")
    return f"{_camel_to_snake(base)}.schema.json"


def _load_schema(schema_version: str) -> Dict[str, Any]:
    fname = _EXPLICIT.get(schema_version) or _infer_schema_filename(schema_version)
    p = _schemas_dir() / fname
    if not p.exists():
        raise SchemaVersionError(f"Unsupported schema_version: {schema_version} (missing file {p})")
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
