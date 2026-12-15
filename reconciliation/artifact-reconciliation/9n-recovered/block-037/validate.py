from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Any, Dict, Mapping, Optional

import json
import jsonschema


class SchemaVersionError(ValueError):
    """Raised when an artifact claims a schema_version not supported by this subsystem."""
    pass


class SchemaValidationError(ValueError):
    """Raised when an artifact fails JSON-schema validation."""
    pass


@dataclass(frozen=True)
class _LoadedSchema:
    schema_id: str
    schema: Dict[str, Any]
    source_path: Path


def _schemas_dir() -> Path:
    return Path(__file__).resolve().parent / "schemas"


@lru_cache(maxsize=1)
def _index_schemas() -> Dict[str, _LoadedSchema]:
    """
    Load all JSON schemas in dupe_mislabel/schemas and index them by:

      - $id  (preferred)
      - title (fallback)

    This prevents hardcoding filenames and supports multiple schema versions
    (e.g. CorrectionPlanSchema:1, CorrectionPlanSchema:2) automatically.
    """
    d = _schemas_dir()
    if not d.exists() or not d.is_dir():
        raise RuntimeError(f"schemas directory missing: {d}")

    idx: Dict[str, _LoadedSchema] = {}
    for p in sorted(d.glob("*.json"), key=lambda x: x.as_posix()):
        try:
            schema = json.loads(p.read_text("utf-8"))
        except Exception:
            continue
        if not isinstance(schema, dict):
            continue

        sid = schema.get("$id")
        title = schema.get("title")

        if isinstance(sid, str) and sid:
            idx[sid] = _LoadedSchema(schema_id=sid, schema=schema, source_path=p)
        if isinstance(title, str) and title and title not in idx:
            # Title-only fallback so older schemas without $id still work.
            idx[title] = _LoadedSchema(schema_id=title, schema=schema, source_path=p)

    if not idx:
        raise RuntimeError(f"no schemas discovered in: {d}")

    return idx


def _load_schema(schema_version: str) -> Dict[str, Any]:
    loaded = _index_schemas().get(schema_version)
    if loaded is None:
        raise SchemaVersionError(f"Unsupported schema_version: {schema_version}")
    return loaded.schema


def validate_artifact(obj: Mapping[str, Any]) -> None:
    """
    Validate a dupe_mislabel artifact against its declared schema_version.
    Raises SchemaVersionError or SchemaValidationError.
    """
    if not isinstance(obj, Mapping):
        raise TypeError("artifact must be a mapping")

    schema_version = obj.get("schema_version")
    if not isinstance(schema_version, str) or not schema_version:
        raise SchemaValidationError("artifact missing/invalid schema_version")

    schema = _load_schema(schema_version)

    try:
        # Note: schemas here declare draft-07; jsonschema handles this.
        jsonschema.validate(instance=dict(obj), schema=schema)
    except jsonschema.ValidationError as e:
        raise SchemaValidationError(str(e)) from e
    except jsonschema.SchemaError as e:
        # Indicates our schema file is invalid.
        raise SchemaValidationError(f"Invalid JSON schema for {schema_version}: {e}") from e


def validate_artifact_strict(obj: Mapping[str, Any]) -> None:
    # Kept for API stability; strict == validate_artifact in this subsystem.
    validate_artifact(obj)


__all__ = [
    "SchemaVersionError",
    "SchemaValidationError",
    "validate_artifact",
    "validate_artifact_strict",
]
