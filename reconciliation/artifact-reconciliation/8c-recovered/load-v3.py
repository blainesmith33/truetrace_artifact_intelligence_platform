"""
Subsystem 8 — Advisory Intelligence Layer
Schema loader (authoritative, package-relative).

No callers should hardcode filesystem paths to schemas.

HARDENING:
- Enforce Draft 2020-12 schema dialect via $schema
- Enforce stable schema identity via $id
- Enforce schema structural correctness via Draft202012Validator.check_schema()
- Enforce caller isolation: returned schema dicts MUST NOT be shared/mutable across calls
"""

from __future__ import annotations

import copy
import json
from typing import Dict, Any
import importlib.resources as resources

from jsonschema import Draft202012Validator


_EXPECTED_DRAFT_2020_12 = "https://json-schema.org/draft/2020-12/schema"

# Stable identity constraints for Subsystem 8 schemas (MUST match schema $id verbatim)
_EXPECTED_SCHEMA_IDS: dict[str, str] = {
    "AdvisoryPacketSchema_1.json": "https://aletheia-forensis/schemas/advisory/AdvisoryPacketSchema_1.json",
    "RetrievalSetSchema_1.json": "https://aletheia-forensis/schemas/advisory/RetrievalSetSchema_1.json",
}

# Internal cache of validated schema objects.
# NOTE: Callers MUST never receive these objects directly. Always deep-copy on return.
_SCHEMA_CACHE: dict[str, Dict[str, Any]] = {}


def load_advisory_packet_schema_v1() -> Dict[str, Any]:
    return _load_schema_json("AdvisoryPacketSchema_1.json")


def load_retrieval_set_schema_v1() -> Dict[str, Any]:
    return _load_schema_json("RetrievalSetSchema_1.json")


def _load_schema_json(filename: str) -> Dict[str, Any]:
    """
    Load a schema JSON from src/aletheia_forensis/advisory/schemas/.

    Uses package resources so it works the same in:
    - editable installs
    - wheels
    - tests

    HARD FAILS:
    - unknown schema filename (defense-in-depth)
    - missing schema resource
    - invalid JSON
    - wrong $schema dialect
    - wrong $id
    - invalid schema (check_schema)

    ISOLATION GUARANTEE:
    - Each call returns a deep copy, so caller mutation cannot affect future loads.
    """
    if filename not in _EXPECTED_SCHEMA_IDS:
        raise RuntimeError(f"Unknown advisory schema resource requested: {filename}")

    cached = _SCHEMA_CACHE.get(filename)
    if cached is not None:
        return copy.deepcopy(cached)

    try:
        schema_pkg = resources.files("aletheia_forensis.advisory.schemas")
        schema_path = schema_pkg.joinpath(filename)

        # Read as bytes for strict UTF-8 enforcement.
        raw = schema_path.read_bytes()
        text = raw.decode("utf-8")
        schema = json.loads(text)
    except UnicodeDecodeError as exc:
        raise RuntimeError(f"Schema resource is not valid UTF-8: {filename}") from exc
    except Exception as exc:
        raise RuntimeError(f"Failed to load advisory schema resource: {filename}") from exc

    if not isinstance(schema, dict):
        raise RuntimeError(f"Invalid schema resource (not an object): {filename}")

    # Enforce draft dialect
    schema_dialect = schema.get("$schema")
    if schema_dialect != _EXPECTED_DRAFT_2020_12:
        raise RuntimeError(
            f"Schema dialect mismatch for {filename}: expected {_EXPECTED_DRAFT_2020_12}, got {schema_dialect!r}"
        )

    # Enforce stable schema identity
    expected_id = _EXPECTED_SCHEMA_IDS[filename]
    actual_id = schema.get("$id")
    if actual_id != expected_id:
        raise RuntimeError(
            f"Schema $id mismatch for {filename}: expected {expected_id!r}, got {actual_id!r}"
        )

    # Enforce schema structural correctness
    try:
        Draft202012Validator.check_schema(schema)
    except Exception as exc:
        raise RuntimeError(f"Schema failed check_schema(): {filename}") from exc

    # Cache the validated schema (never return directly).
    _SCHEMA_CACHE[filename] = schema
    return copy.deepcopy(schema)
