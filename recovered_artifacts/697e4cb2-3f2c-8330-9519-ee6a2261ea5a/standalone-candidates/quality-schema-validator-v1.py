# Historical standalone artifact — src/aletheia_forensis/quality/validate.py

Conversation: 3b (697e4cb2-3f2c-8330-9519-ee6a2261ea5a)
Raw JSON message ID: 0ed1ade2-8e82-4791-9fe7-d30720594193
Payload ordinal: 4
Original path: src/aletheia_forensis/quality/validate.py

Versioned historical candidate. Preserve separately; not current canonical implementation and not executed in this repository.

from __future__ import annotations

import json
from importlib.resources import files
from typing import Any, Dict

import jsonschema


def validate_quality_object_strict(obj: Dict[str, Any]) -> None:
    """
    Strict JSON Schema validation for QualityObjectSchema:1.

    Hard-fails (raises jsonschema.ValidationError) on any mismatch.
    """
    schema_path = files("aletheia_forensis.quality").joinpath("quality_object_schema_v1.json")
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    jsonschema.validate(instance=obj, schema=schema)
