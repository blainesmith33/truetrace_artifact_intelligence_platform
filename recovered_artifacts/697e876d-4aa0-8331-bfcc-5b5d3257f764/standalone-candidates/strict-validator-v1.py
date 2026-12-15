# Historical standalone artifact — src/aletheia_forensis/dupe_mislabel/validate.py

Conversation: 4b (697e876d-4aa0-8331-bfcc-5b5d3257f764)
Raw JSON message ID: c9556696-8968-4398-9000-0a484a7fcc56
Payload ordinal: 62
Original path: src/aletheia_forensis/dupe_mislabel/validate.py

Historical versioned candidate. Not current canonical implementation and not executed here.

from __future__ import annotations

from dataclasses import dataclass
from importlib import resources
from typing import Any, Dict

import jsonschema


class SchemaVersionError(ValueError):
    pass


class SchemaValidationError(ValueError):
    pass


# Locked schema versions (v1.0)
SCHEMA_FILES: dict[str, str] = {
    "DuplicateObjectSchema:1": "duplicate_object.schema.json",
    "MislabelObjectSchema:1": "mislabel_object.schema.json",
    "DuplicateClusterSchema:1": "duplicate_cluster.schema.json",
    "CorrectionPlanSchema:1": "correction_plan.schema.json",
}


@dataclass(frozen=True)
class LoadedSchema:
    schema_version: str
    schema: Dict[str, Any]
    validator: jsonschema.Validator


def _load_schema(schema_version: str) -> LoadedSchema:
    if schema_version not in SCHEMA_FILES:
        raise SchemaVersionError(f"Unsupported schema_version: {schema_version}")

    fname = SCHEMA_FILES[schema_version]
    data = resources.files("aletheia_forensis.dupe_mislabel.schemas").joinpath(fname).read_text(encoding="utf-8")

    schema = jsonschema.Draft7Validator.META_SCHEMA and __import__("json").loads(data)  # type: ignore
    validator = jsonschema.Draft7Validator(schema)
    return LoadedSchema(schema_version=schema_version, schema=schema, validator=validator)


def validate_artifact(obj: Dict[str, Any]) -> None:
    """
    Strict schema enforcement:
    - unknown schema_version => hard-fail
    - jsonschema validation errors => hard-fail
    """
    if "schema_version" not in obj:
        raise SchemaValidationError("Missing required field: schema_version")

    schema_version = obj["schema_version"]
    if not isinstance(schema_version, str):
        raise SchemaValidationError("schema_version must be a string")

    loaded = _load_schema(schema_version)

    errors = sorted(loaded.validator.iter_errors(obj), key=lambda e: e.path)
    if errors:
        msg = "; ".join([f"{'/'.join([str(p) for p in e.path]) or '<root>'}: {e.message}" for e in errors])
        raise SchemaValidationError(msg)

    # Locked additional enforcement: forbidden operations MUST hard-fail.
    if schema_version == "CorrectionPlanSchema:1":
        _validate_correction_plan_forbidden_ops(obj)


def _validate_correction_plan_forbidden_ops(plan: Dict[str, Any]) -> None:
    """
    Enforce "Forbidden: delete / overwrite / transcode/remux / metadata mutation
    Violations MUST hard-fail."
    """
    # Design defines allowed action_type enum; schema already constrains it.
    # This guard is here to hard-fail if additionalProperties or an altered enum
    # ever allows forbidden operations through.
    allowed = {"PROPOSE_RENAME", "PROPOSE_MOVE", "MARK_REDUNDANT", "GROUP_UNDER_CANONICAL"}
    for i, item in enumerate(plan.get("plan_items", [])):
        at = item.get("action_type")
        if at not in allowed:
            raise SchemaValidationError(f"CorrectionPlan forbidden action_type at plan_items[{i}]: {at!r}")

        # Optional: if future fields are introduced, we still do not allow "delete"/etc.
        # We hard-fail if any string field explicitly names forbidden operations.
        forbidden_tokens = ("delete", "overwrite", "transcode", "remux", "metadata_mutation")
        for k, v in item.items():
            if isinstance(v, str):
                lv = v.lower()
                if any(tok in lv for tok in forbidden_tokens):
                    raise SchemaValidationError(
                        f"CorrectionPlan forbidden operation token in plan_items[{i}].{k}"
                    )
