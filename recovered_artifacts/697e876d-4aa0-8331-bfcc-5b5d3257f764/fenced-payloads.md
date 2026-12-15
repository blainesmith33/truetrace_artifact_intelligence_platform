# Historical fenced payloads — 4b

Source: `TrueTrace/4b. Duplicate & Mislabel Detection_697e876d-4aa0-8331-bfcc-5b5d3257f764.md`

Source blob: `835b6fe2fd768cbc7b3e746084c5fd2884f67a84`

Paired triple-backtick markers in source order; segmentation is mechanical and not certified. No claim of execution or correctness.

## Source lines 647–650 (untyped)

```
src/aletheia_forensis/dupe_mislabel/
src/aletheia_forensis/dupe_mislabel/schemas/
```

## Source lines 656–662 (python)

```python
"""
Subsystem 4 — Duplicate & Mislabel Detection (implementation)

Design is locked. This package implements schema + validation first.
"""
```

## Source lines 670–779 (json)

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "$id": "DuplicateObjectSchema:1",
  "title": "DuplicateObjectSchema:1",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "duplicate_object_id",
    "policy_snapshot_id",
    "evidence_snapshot_id",
    "toolchain_manifest_id",
    "evaluation_timestamp_utc",
    "files",
    "tier",
    "state",
    "requirements",
    "evidence_ids",
    "identity_scope",
    "blockers",
    "confidence",
    "stop_state"
  ],
  "properties": {
    "schema_version": { "const": "DuplicateObjectSchema:1" },

    "duplicate_object_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
    "policy_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
    "evidence_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
    "toolchain_manifest_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

    "evaluation_timestamp_utc": { "type": "string", "format": "date-time" },

    "files": {
      "type": "object",
      "additionalProperties": false,
      "required": ["file_a_id", "file_b_id"],
      "properties": {
        "file_a_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
        "file_b_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
      }
    },

    "tier": {
      "type": "string",
      "enum": [
        "TIER_1_BYTE_IDENTICAL",
        "TIER_2_STREAM_IDENTICAL",
        "TIER_3_CONTENT_EQUIVALENT"
      ]
    },

    "state": { "type": "string", "enum": ["DUPLICATE", "NOT_DUPLICATE", "UNKNOWN"] },

    "requirements": {
      "type": "object",
      "additionalProperties": false,
      "required": ["satisfied", "missing", "failed"],
      "properties": {
        "satisfied": { "type": "array", "items": { "type": "string" } },
        "missing": { "type": "array", "items": { "type": "string" } },
        "failed": { "type": "array", "items": { "type": "string" } }
      }
    },

    "evidence_ids": {
      "type": "array",
      "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
    },

    "identity_scope": {
      "type": "object",
      "additionalProperties": false,
      "required": ["identity_scope_key", "identity_scope_status"],
      "properties": {
        "identity_scope_key": { "type": ["string", "null"], "pattern": "^blake3:[0-9a-f]{64}$" },
        "identity_scope_status": {
          "type": "string",
          "enum": [
            "SCOPE_VALID",
            "SCOPE_INVALID_IDENTITY_NOT_RESOLVED",
            "SCOPE_INVALID_CUT_UNDEFINED",
            "SCOPE_INVALID_POLICY_MISMATCH"
          ]
        }
      }
    },

    "blockers": { "type": "array", "items": { "type": "string" } },

    "confidence": { "type": "string", "enum": ["HIGH", "MEDIUM", "LOW", "NONE"] },

    "notes": { "type": "string" },

    "stop_state": {
      "type": "string",
      "enum": [
        "RESOLVED",
        "UNKNOWN",
        "UNKNOWN_PENDING",
        "BLOCKED_HUMAN",
        "CONFLICT",
        "HALT_CONFLICT",
        "HALT_STRUCTURAL"
      ]
    }
  }
}
```

## Source lines 785–908 (json)

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "$id": "MislabelObjectSchema:1",
  "title": "MislabelObjectSchema:1",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "mislabel_object_id",
    "policy_snapshot_id",
    "evidence_snapshot_id",
    "toolchain_manifest_id",
    "evaluation_timestamp_utc",
    "file_id",
    "claimed_identity",
    "resolved_identity_ref",
    "state",
    "requirements",
    "evidence_ids",
    "blockers",
    "confidence",
    "stop_state"
  ],
  "properties": {
    "schema_version": { "const": "MislabelObjectSchema:1" },

    "mislabel_object_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
    "policy_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
    "evidence_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
    "toolchain_manifest_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

    "evaluation_timestamp_utc": { "type": "string", "format": "date-time" },

    "file_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

    "claimed_identity": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "claimed_title",
        "claimed_year",
        "claimed_cut_descriptor",
        "claim_source",
        "parse_confidence",
        "evidence_ids"
      ],
      "properties": {
        "claimed_title": { "type": ["string", "null"] },
        "claimed_year": { "type": ["integer", "null"], "minimum": 1800, "maximum": 3000 },
        "claimed_cut_descriptor": { "type": ["string", "null"] },
        "claim_source": {
          "type": "string",
          "enum": ["FILENAME", "PARENT_FOLDER", "LIBRARY_PATH_RULE", "SIDECAR_NFO", "UNKNOWN"]
        },
        "parse_confidence": { "type": "string", "enum": ["HIGH", "MEDIUM", "LOW", "NONE"] },
        "evidence_ids": {
          "type": "array",
          "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
        }
      }
    },

    "resolved_identity_ref": {
      "type": "object",
      "additionalProperties": false,
      "required": ["identity_object_id", "identity_stop_state", "identity_scope_key"],
      "properties": {
        "identity_object_id": { "type": ["string", "null"], "pattern": "^blake3:[0-9a-f]{64}$" },
        "identity_stop_state": {
          "type": "string",
          "enum": [
            "RESOLVED",
            "UNKNOWN",
            "UNKNOWN_PENDING",
            "BLOCKED_HUMAN",
            "CONFLICT",
            "HALT_CONFLICT",
            "HALT_STRUCTURAL"
          ]
        },
        "identity_scope_key": { "type": ["string", "null"], "pattern": "^blake3:[0-9a-f]{64}$" }
      }
    },

    "state": { "type": "string", "enum": ["MISLABEL", "NOT_MISLABEL", "UNKNOWN"] },

    "requirements": {
      "type": "object",
      "additionalProperties": false,
      "required": ["satisfied", "missing", "failed"],
      "properties": {
        "satisfied": { "type": "array", "items": { "type": "string" } },
        "missing": { "type": "array", "items": { "type": "string" } },
        "failed": { "type": "array", "items": { "type": "string" } }
      }
    },

    "evidence_ids": {
      "type": "array",
      "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
    },

    "blockers": { "type": "array", "items": { "type": "string" } },

    "confidence": { "type": "string", "enum": ["HIGH", "MEDIUM", "LOW", "NONE"] },

    "notes": { "type": "string" },

    "stop_state": {
      "type": "string",
      "enum": [
        "RESOLVED",
        "UNKNOWN",
        "UNKNOWN_PENDING",
        "BLOCKED_HUMAN",
        "CONFLICT",
        "HALT_CONFLICT",
        "HALT_STRUCTURAL"
      ]
    }
  }
}
```

## Source lines 914–1004 (json)

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "$id": "DuplicateClusterSchema:1",
  "title": "DuplicateClusterSchema:1",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "duplicate_cluster_id",
    "policy_snapshot_id",
    "evidence_snapshot_id",
    "toolchain_manifest_id",
    "evaluation_timestamp_utc",
    "identity_scope_key",
    "identity_scope_status",
    "files",
    "cluster_state",
    "basis",
    "supporting_duplicate_object_ids",
    "missing_requirements",
    "failed_requirements",
    "blockers",
    "confidence",
    "stop_state"
  ],
  "properties": {
    "schema_version": { "const": "DuplicateClusterSchema:1" },

    "duplicate_cluster_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
    "policy_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
    "evidence_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
    "toolchain_manifest_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

    "evaluation_timestamp_utc": { "type": "string", "format": "date-time" },

    "identity_scope_key": { "type": ["string", "null"], "pattern": "^blake3:[0-9a-f]{64}$" },
    "identity_scope_status": {
      "type": "string",
      "enum": [
        "SCOPE_VALID",
        "SCOPE_INVALID_IDENTITY_NOT_RESOLVED",
        "SCOPE_INVALID_CUT_UNDEFINED",
        "SCOPE_INVALID_POLICY_MISMATCH"
      ]
    },

    "files": {
      "type": "array",
      "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
    },

    "cluster_state": {
      "type": "string",
      "enum": ["DUPLICATE_CLUSTER_CONFIRMED", "DUPLICATE_CLUSTER_POSSIBLE", "UNKNOWN"]
    },

    "basis": {
      "type": "string",
      "enum": ["TIER_1_ALL", "TIER_2_ALL", "TIER_3_SUPPORTED", "MIXED"]
    },

    "supporting_duplicate_object_ids": {
      "type": "array",
      "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
    },

    "missing_requirements": { "type": "array", "items": { "type": "string" } },
    "failed_requirements": { "type": "array", "items": { "type": "string" } },

    "blockers": { "type": "array", "items": { "type": "string" } },

    "confidence": { "type": "string", "enum": ["HIGH", "MEDIUM", "LOW", "NONE"] },

    "notes": { "type": "string" },

    "stop_state": {
      "type": "string",
      "enum": [
        "RESOLVED",
        "UNKNOWN",
        "UNKNOWN_PENDING",
        "BLOCKED_HUMAN",
        "CONFLICT",
        "HALT_CONFLICT",
        "HALT_STRUCTURAL"
      ]
    }
  }
}
```

## Source lines 1010–1150 (json)

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "$id": "CorrectionPlanSchema:1",
  "title": "CorrectionPlanSchema:1",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "plan_id",
    "plan_hash",
    "policy_snapshot_id",
    "evidence_snapshot_ids",
    "toolchain_manifest_id",
    "created_timestamp_utc",
    "dry_run_only",
    "requires_subsystem5_approval",
    "reversibility_statement",
    "plan_items",
    "stop_state"
  ],
  "properties": {
    "schema_version": { "const": "CorrectionPlanSchema:1" },

    "plan_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
    "plan_hash": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

    "policy_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

    "evidence_snapshot_ids": {
      "type": "array",
      "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
      "minItems": 1
    },

    "toolchain_manifest_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

    "created_timestamp_utc": { "type": "string", "format": "date-time" },

    "dry_run_only": { "const": true },
    "requires_subsystem5_approval": { "const": true },

    "reversibility_statement": { "type": "string", "minLength": 1 },

    "plan_items": {
      "type": "array",
      "minItems": 1,
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": [
          "item_id",
          "action_type",
          "target_file_id",
          "justification",
          "preconditions",
          "reversal_recipe",
          "collision_check"
        ],
        "properties": {
          "item_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

          "action_type": {
            "type": "string",
            "enum": ["PROPOSE_RENAME", "PROPOSE_MOVE", "MARK_REDUNDANT", "GROUP_UNDER_CANONICAL"]
          },

          "target_file_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

          "proposed_path": { "type": "string" },
          "proposed_name": { "type": "string" },

          "justification": {
            "type": "object",
            "additionalProperties": false,
            "required": ["duplicate_object_ids", "mislabel_object_ids", "evidence_ids"],
            "properties": {
              "duplicate_object_ids": {
                "type": "array",
                "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
              },
              "mislabel_object_ids": {
                "type": "array",
                "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
              },
              "evidence_ids": {
                "type": "array",
                "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
              }
            }
          },

          "preconditions": { "type": "array", "items": { "type": "string" } },

          "reversal_recipe": { "type": "string", "minLength": 1 },

          "collision_check": {
            "type": "object",
            "additionalProperties": false,
            "required": ["performed", "collision_detected", "details"],
            "properties": {
              "performed": { "type": "boolean" },
              "collision_detected": { "type": "boolean" },
              "details": { "type": "string" }
            }
          }
        },
        "allOf": [
          {
            "if": {
              "properties": { "action_type": { "const": "PROPOSE_RENAME" } },
              "required": ["action_type"]
            },
            "then": { "required": ["proposed_name"] }
          },
          {
            "if": {
              "properties": { "action_type": { "const": "PROPOSE_MOVE" } },
              "required": ["action_type"]
            },
            "then": { "required": ["proposed_path"] }
          }
        ]
      }
    },

    "stop_state": {
      "type": "string",
      "enum": [
        "RESOLVED",
        "UNKNOWN",
        "UNKNOWN_PENDING",
        "BLOCKED_HUMAN",
        "CONFLICT",
        "HALT_CONFLICT",
        "HALT_STRUCTURAL"
      ]
    }
  }
}
```

## Source lines 1158–1253 (python)

```python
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
```

## Source lines 1308–1312 (untyped)

```
src/aletheia_forensis/dupe_mislabel/
├── canonical.py
├── ids.py
```

## Source lines 1333–1367 (python)

```python
from __future__ import annotations

import json
from typing import Any


class CanonicalizationError(ValueError):
    pass


def canonical_json_bytes(obj: Any) -> bytes:
    """
    Deterministically serialize an object to canonical JSON bytes.

    Rules:
    - dict keys sorted
    - no insignificant whitespace
    - UTF-8 encoding
    - list order preserved
    - no NaN / Infinity allowed
    """
    try:
        text = json.dumps(
            obj,
            sort_keys=True,
            separators=(",", ":"),
            ensure_ascii=False,
            allow_nan=False,
        )
    except (TypeError, ValueError) as e:
        raise CanonicalizationError(f"Object not canonicalizable: {e}") from e

    return text.encode("utf-8")
```

## Source lines 1385–1409 (python)

```python
from __future__ import annotations

from typing import Any

import blake3

from .canonical import canonical_json_bytes


def blake3_id_from_bytes(data: bytes) -> str:
    """
    Compute a blake3 content ID from raw bytes.
    """
    h = blake3.blake3(data).hexdigest()
    return f"blake3:{h}"


def blake3_id_from_obj(obj: Any) -> str:
    """
    Compute a blake3 content ID from a canonicalized object.
    """
    data = canonical_json_bytes(obj)
    return blake3_id_from_bytes(data)
```

## Source lines 1474–1476 (py)

```py
schema = jsonschema.Draft7Validator.META_SCHEMA and __import__("json").loads(data)
```

## Source lines 1480–1483 (py)

```py
import json
schema = json.loads(data)
```

## Source lines 1495–1524 (python)

```python
from aletheia_forensis.dupe_mislabel.canonical import canonical_json_bytes


def test_canonical_json_bytes_is_deterministic_for_dict_key_order():
    a = {"b": 2, "a": 1, "c": {"y": 9, "x": 8}}
    b = {"c": {"x": 8, "y": 9}, "a": 1, "b": 2}

    ba = canonical_json_bytes(a)
    bb = canonical_json_bytes(b)

    assert ba == bb
    # Canonical JSON has no spaces and sorted keys
    assert ba == b'{"a":1,"b":2,"c":{"x":8,"y":9}}'


def test_canonical_json_bytes_preserves_list_order():
    a = {"x": [1, 2, 3]}
    b = {"x": [3, 2, 1]}
    assert canonical_json_bytes(a) != canonical_json_bytes(b)


def test_canonical_json_bytes_rejects_nan():
    # json.dumps(... allow_nan=False) should raise ValueError
    try:
        canonical_json_bytes({"x": float("nan")})
        raise AssertionError("expected canonicalization to reject NaN")
    except ValueError:
        pass
```

## Source lines 1528–1542 (python)

```python
from aletheia_forensis.dupe_mislabel.ids import blake3_id_from_obj


def test_blake3_id_from_obj_is_deterministic_for_equivalent_objects():
    a = {"b": 2, "a": 1, "c": {"y": 9, "x": 8}}
    b = {"c": {"x": 8, "y": 9}, "a": 1, "b": 2}

    ida = blake3_id_from_obj(a)
    idb = blake3_id_from_obj(b)

    assert ida == idb
    assert ida.startswith("blake3:")
    assert len(ida) == len("blake3:") + 64
```

## Source lines 1554–1603 (python)

```python
from aletheia_forensis.dupe_mislabel.validate import (
    SchemaValidationError,
    SchemaVersionError,
    validate_artifact,
)


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def test_validate_artifact_rejects_missing_schema_version():
    try:
        validate_artifact({"x": 1})
        raise AssertionError("expected SchemaValidationError")
    except SchemaValidationError:
        pass


def test_validate_artifact_rejects_unknown_schema_version():
    try:
        validate_artifact({"schema_version": "NopeSchema:999"})
        raise AssertionError("expected SchemaVersionError")
    except SchemaVersionError:
        pass


def test_validate_artifact_accepts_minimal_duplicate_object_shape():
    # This is not a “real” DuplicateObject; it's just enough fields to pass schema.
    obj = {
        "schema_version": "DuplicateObjectSchema:1",
        "duplicate_object_id": _fake_id("a"),
        "policy_snapshot_id": _fake_id("p"),
        "evidence_snapshot_id": _fake_id("e"),
        "toolchain_manifest_id": _fake_id("t"),
        "evaluation_timestamp_utc": "2026-01-31T00:00:00Z",
        "files": {"file_a_id": _fake_id("1"), "file_b_id": _fake_id("2")},
        "tier": "TIER_1_BYTE_IDENTICAL",
        "state": "UNKNOWN",
        "requirements": {"satisfied": [], "missing": [], "failed": []},
        "evidence_ids": [],
        "identity_scope": {"identity_scope_key": None, "identity_scope_status": "SCOPE_VALID"},
        "blockers": [],
        "confidence": "NONE",
        "stop_state": "UNKNOWN",
    }

    validate_artifact(obj)  # should not raise
```

## Source lines 1616–1618 (bash)

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q
```

## Source lines 1622–1624 (bash)

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel
```

## Source lines 1643–1646 (bash)

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q
PYTHONPATH=src .venv/bin/python -m pytest -q
```

## Source lines 1684–1686 (untyped)

```
src/aletheia_forensis/dupe_mislabel/schemas/__init__.py
```

## Source lines 1697–1724 (python)

```python
from aletheia_forensis.dupe_mislabel.canonical import canonical_json_bytes


def test_canonical_json_bytes_is_deterministic_for_dict_key_order():
    a = {"b": 2, "a": 1, "c": {"y": 9, "x": 8}}
    b = {"c": {"x": 8, "y": 9}, "a": 1, "b": 2}

    ba = canonical_json_bytes(a)
    bb = canonical_json_bytes(b)

    assert ba == bb
    assert ba == b'{"a":1,"b":2,"c":{"x":8,"y":9}}'


def test_canonical_json_bytes_preserves_list_order():
    a = {"x": [1, 2, 3]}
    b = {"x": [3, 2, 1]}
    assert canonical_json_bytes(a) != canonical_json_bytes(b)


def test_canonical_json_bytes_rejects_nan():
    try:
        canonical_json_bytes({"x": float("nan")})
        raise AssertionError("expected canonicalization to reject NaN")
    except ValueError:
        pass
```

## Source lines 1727–1741 (python)

```python
from aletheia_forensis.dupe_mislabel.ids import blake3_id_from_obj


def test_blake3_id_from_obj_is_deterministic_for_equivalent_objects():
    a = {"b": 2, "a": 1, "c": {"y": 9, "x": 8}}
    b = {"c": {"x": 8, "y": 9}, "a": 1, "b": 2}

    ida = blake3_id_from_obj(a)
    idb = blake3_id_from_obj(b)

    assert ida == idb
    assert ida.startswith("blake3:")
    assert len(ida) == len("blake3:") + 64
```

## Source lines 1744–1792 (python)

```python
from aletheia_forensis.dupe_mislabel.validate import (
    SchemaValidationError,
    SchemaVersionError,
    validate_artifact,
)


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def test_validate_artifact_rejects_missing_schema_version():
    try:
        validate_artifact({"x": 1})
        raise AssertionError("expected SchemaValidationError")
    except SchemaValidationError:
        pass


def test_validate_artifact_rejects_unknown_schema_version():
    try:
        validate_artifact({"schema_version": "NopeSchema:999"})
        raise AssertionError("expected SchemaVersionError")
    except SchemaVersionError:
        pass


def test_validate_artifact_accepts_minimal_duplicate_object_shape():
    obj = {
        "schema_version": "DuplicateObjectSchema:1",
        "duplicate_object_id": _fake_id("a"),
        "policy_snapshot_id": _fake_id("p"),
        "evidence_snapshot_id": _fake_id("e"),
        "toolchain_manifest_id": _fake_id("t"),
        "evaluation_timestamp_utc": "2026-01-31T00:00:00Z",
        "files": {"file_a_id": _fake_id("1"), "file_b_id": _fake_id("2")},
        "tier": "TIER_1_BYTE_IDENTICAL",
        "state": "UNKNOWN",
        "requirements": {"satisfied": [], "missing": [], "failed": []},
        "evidence_ids": [],
        "identity_scope": {"identity_scope_key": None, "identity_scope_status": "SCOPE_VALID"},
        "blockers": [],
        "confidence": "NONE",
        "stop_state": "UNKNOWN",
    }

    validate_artifact(obj)  # should not raise
```

## Source lines 1800–1802 (bash)

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel
```

## Source lines 1806–1808 (bash)

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q
```

## Source lines 1907–1910 (python)

```python
def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]
```

## Source lines 1915–1920 (python)

```python
def _fake_id(ch: str) -> str:
    # Map any input to a valid hex nibble deterministically.
    hexch = format(ord(ch) % 16, "x")  # 0-9a-f
    return "blake3:" + (hexch * 64)
```

## Source lines 1925–1928 (python)

```python
"policy_snapshot_id": _fake_id("a"),
"toolchain_manifest_id": _fake_id("b"),
```

## Source lines 1938–1940 (bash)

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel
```

## Source lines 1962–1964 (untyped)

```
src/aletheia_forensis/tests/test_dupe_mislabel_validate_strict.py
```

## Source lines 1970–2034 (python)

```python
from aletheia_forensis.dupe_mislabel.validate import (
    SchemaValidationError,
    SchemaVersionError,
    validate_artifact,
)


def _fake_id(ch: str) -> str:
    """
    Deterministically map any character to a valid hex nibble (0-9a-f)
    and produce a schema-valid blake3 ID.
    """
    hexch = format(ord(ch) % 16, "x")  # guarantees 0-9a-f
    return "blake3:" + (hexch * 64)


def test_validate_artifact_rejects_missing_schema_version():
    try:
        validate_artifact({"x": 1})
        raise AssertionError("expected SchemaValidationError")
    except SchemaValidationError:
        pass


def test_validate_artifact_rejects_unknown_schema_version():
    try:
        validate_artifact({"schema_version": "NopeSchema:999"})
        raise AssertionError("expected SchemaVersionError")
    except SchemaVersionError:
        pass


def test_validate_artifact_accepts_minimal_duplicate_object_shape():
    # Minimal schema-valid DuplicateObject
    obj = {
        "schema_version": "DuplicateObjectSchema:1",
        "duplicate_object_id": _fake_id("a"),
        "policy_snapshot_id": _fake_id("p"),
        "evidence_snapshot_id": _fake_id("e"),
        "toolchain_manifest_id": _fake_id("t"),
        "evaluation_timestamp_utc": "2026-01-31T00:00:00Z",
        "files": {
            "file_a_id": _fake_id("1"),
            "file_b_id": _fake_id("2"),
        },
        "tier": "TIER_1_BYTE_IDENTICAL",
        "state": "UNKNOWN",
        "requirements": {
            "satisfied": [],
            "missing": [],
            "failed": [],
        },
        "evidence_ids": [],
        "identity_scope": {
            "identity_scope_key": None,
            "identity_scope_status": "SCOPE_VALID",
        },
        "blockers": [],
        "confidence": "NONE",
        "stop_state": "UNKNOWN",
    }

    validate_artifact(obj)  # MUST NOT raise
```

## Source lines 2042–2044 (bash)

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel
```

## Source lines 2048–2050 (untyped)

```
......
```

## Source lines 2082–2087 (untyped)

```
src/aletheia_forensis/dupe_mislabel/
  duplicate_object.py
src/aletheia_forensis/tests/
  test_dupe_mislabel_duplicate_object.py
```

## Source lines 2093–2402 (python)

```python
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Sequence, Tuple

from .ids import blake3_id_from_obj
from .validate import validate_artifact


# ─────────────────────────────────────────────
# Locked enums (as strings)
# ─────────────────────────────────────────────

TIER_1 = "TIER_1_BYTE_IDENTICAL"
TIER_2 = "TIER_2_STREAM_IDENTICAL"
TIER_3 = "TIER_3_CONTENT_EQUIVALENT"

STATE_DUP = "DUPLICATE"
STATE_NOT = "NOT_DUPLICATE"
STATE_UNK = "UNKNOWN"

CONF_HIGH = "HIGH"
CONF_MED = "MEDIUM"
CONF_LOW = "LOW"
CONF_NONE = "NONE"

SCOPE_VALID = "SCOPE_VALID"
SCOPE_INV_ID = "SCOPE_INVALID_IDENTITY_NOT_RESOLVED"
SCOPE_INV_CUT = "SCOPE_INVALID_CUT_UNDEFINED"
SCOPE_INV_POL = "SCOPE_INVALID_POLICY_MISMATCH"

STOP_RESOLVED = "RESOLVED"
STOP_UNKNOWN = "UNKNOWN"


# ─────────────────────────────────────────────
# Requirement labels (design does not define strings; labels must be stable)
# ─────────────────────────────────────────────

REQ_T1_HASH_A = "REQ_TIER1_FILE_HASH_A_PRESENT"
REQ_T1_HASH_B = "REQ_TIER1_FILE_HASH_B_PRESENT"

REQ_T2_VHASH_A = "REQ_TIER2_VIDEO_HASH_A_PRESENT"
REQ_T2_VHASH_B = "REQ_TIER2_VIDEO_HASH_B_PRESENT"
REQ_T2_AHASH_A = "REQ_TIER2_AUDIO_HASH_A_PRESENT"
REQ_T2_AHASH_B = "REQ_TIER2_AUDIO_HASH_B_PRESENT"

REQ_T3_ID_RESOLVED = "REQ_TIER3_IDENTITY_RESOLVED_BOTH"
REQ_T3_SAME_CANON = "REQ_TIER3_SAME_CANONICAL_IDENTITY"
REQ_T3_NO_CONFLICT = "REQ_TIER3_NO_AUTHORITATIVE_CONFLICTS"
REQ_T3_RUNTIME_TOL = "REQ_TIER3_RUNTIME_WITHIN_TOLERANCE"
REQ_T3_SIGNALS = "REQ_TIER3_INDEPENDENT_SIGNALS_MET"


# ─────────────────────────────────────────────
# Tier 3 input contract (no heuristics; caller provides policy-evaluated booleans)
# ─────────────────────────────────────────────

@dataclass(frozen=True)
class Tier3Inputs:
    """
    Tier 3 requires ALL of:
      - identity stop-state = RESOLVED for both files
      - same canonical identity (title/year/cut)
      - no authoritative conflicts
      - runtime within policy-defined tolerance
      - N independent local signals (policy-defined), from distinct classes

    This builder does NOT invent those signals or policies.
    It only consumes already-evaluated booleans.
    """
    identity_resolved_both: bool
    same_canonical_identity: bool
    no_authoritative_conflicts: bool
    runtime_within_tolerance: bool
    independent_signals_met: bool


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _sorted_pair(a: str, b: str) -> Tuple[str, str]:
    return (a, b) if a <= b else (b, a)


def derive_identity_scope(
    *,
    identity_stop_state_a: str,
    identity_stop_state_b: str,
    identity_object_id: Optional[str],
    cut_descriptor_id: Optional[str],
    policy_lineage_compatible: bool,
) -> Tuple[Optional[str], str, List[str]]:
    """
    Implements the locked IdentityScopeKey validity rules.

    identity_scope_key = HASH(identity_object_id || cut_descriptor_id)

    Validity:
      - identity stop-state = RESOLVED (for the pair)
      - identity_object_id present
      - cut_descriptor_id present
      - policy lineage compatible

    If invalid:
      - Tier 3 forbidden (enforced in build)
      - quality consumption forbidden (later)
      - outputs MUST be UNKNOWN with blockers (enforced in Tier 3 path)
    """
    blockers: List[str] = []

    if not policy_lineage_compatible:
        return (None, SCOPE_INV_POL, ["BLOCKER_SCOPE_POLICY_MISMATCH"])

    if identity_stop_state_a != STOP_RESOLVED or identity_stop_state_b != STOP_RESOLVED:
        return (None, SCOPE_INV_ID, ["BLOCKER_SCOPE_IDENTITY_NOT_RESOLVED"])

    if not identity_object_id:
        return (None, SCOPE_INV_ID, ["BLOCKER_SCOPE_IDENTITY_OBJECT_ID_MISSING"])

    if not cut_descriptor_id:
        return (None, SCOPE_INV_CUT, ["BLOCKER_SCOPE_CUT_DESCRIPTOR_ID_MISSING"])

    scope_key = blake3_id_from_obj(
        {"identity_object_id": identity_object_id, "cut_descriptor_id": cut_descriptor_id}
    )
    return (scope_key, SCOPE_VALID, blockers)


def build_duplicate_object(
    *,
    policy_snapshot_id: str,
    evidence_snapshot_id: str,
    toolchain_manifest_id: str,
    file_a_id: str,
    file_b_id: str,
    tier: str,
    # Tier 1 evidence (authoritative)
    file_hash_a: Optional[str] = None,
    file_hash_b: Optional[str] = None,
    # Tier 2 evidence (authoritative)
    video_stream_hash_a: Optional[str] = None,
    video_stream_hash_b: Optional[str] = None,
    audio_stream_hash_a: Optional[str] = None,
    audio_stream_hash_b: Optional[str] = None,
    # Tier 3 gating + evaluated requirements
    tier3: Optional[Tier3Inputs] = None,
    identity_stop_state_a: str = STOP_UNKNOWN,
    identity_stop_state_b: str = STOP_UNKNOWN,
    identity_object_id: Optional[str] = None,
    cut_descriptor_id: Optional[str] = None,
    policy_lineage_compatible: bool = True,
    # Evidence linkage (authoritative IDs only)
    evidence_ids: Optional[Sequence[str]] = None,
) -> Dict[str, Any]:
    """
    Deterministic DuplicateObject builder.

    Locked rules enforced:
    - Any requirement not satisfied MUST appear in missing or failed.
    - failed[] ⇒ state=UNKNOWN (we do not implement any policy "difference-determiner" here)
    - state=UNKNOWN ⇒ confidence=NONE
    - Absence of evidence MUST NOT yield NOT_DUPLICATE.
    - Tier 3: missing/failed ⇒ UNKNOWN, never NOT_DUPLICATE.
    """
    if tier not in (TIER_1, TIER_2, TIER_3):
        raise ValueError(f"Unsupported tier: {tier}")

    satisfied: List[str] = []
    missing: List[str] = []
    failed: List[str] = []
    blockers: List[str] = []

    ev_ids = list(evidence_ids) if evidence_ids is not None else []

    fa, fb = _sorted_pair(file_a_id, file_b_id)

    # identity_scope is always present in schema
    # For Tier 1/2, scope is not used for gating; we still emit a consistent structure.
    identity_scope_key: Optional[str] = None
    identity_scope_status: str = SCOPE_VALID

    if tier == TIER_3:
        identity_scope_key, identity_scope_status, scope_blockers = derive_identity_scope(
            identity_stop_state_a=identity_stop_state_a,
            identity_stop_state_b=identity_stop_state_b,
            identity_object_id=identity_object_id,
            cut_descriptor_id=cut_descriptor_id,
            policy_lineage_compatible=policy_lineage_compatible,
        )
        blockers.extend(scope_blockers)

    # Decide per tier
    state = STATE_UNK

    if tier == TIER_1:
        if file_hash_a is None:
            missing.append(REQ_T1_HASH_A)
        else:
            satisfied.append(REQ_T1_HASH_A)

        if file_hash_b is None:
            missing.append(REQ_T1_HASH_B)
        else:
            satisfied.append(REQ_T1_HASH_B)

        if not missing and not failed:
            state = STATE_DUP if file_hash_a == file_hash_b else STATE_NOT

    elif tier == TIER_2:
        for val, req in [
            (video_stream_hash_a, REQ_T2_VHASH_A),
            (video_stream_hash_b, REQ_T2_VHASH_B),
            (audio_stream_hash_a, REQ_T2_AHASH_A),
            (audio_stream_hash_b, REQ_T2_AHASH_B),
        ]:
            if val is None:
                missing.append(req)
            else:
                satisfied.append(req)

        if not missing and not failed:
            same_video = (video_stream_hash_a == video_stream_hash_b)
            same_audio = (audio_stream_hash_a == audio_stream_hash_b)
            state = STATE_DUP if (same_video and same_audio) else STATE_NOT

    else:  # tier == TIER_3
        # Tier 3 is forbidden if scope invalid; must produce UNKNOWN with blockers.
        if identity_scope_status != SCOPE_VALID:
            missing.extend([REQ_T3_ID_RESOLVED, REQ_T3_SAME_CANON, REQ_T3_NO_CONFLICT, REQ_T3_RUNTIME_TOL, REQ_T3_SIGNALS])
            # state remains UNKNOWN
        else:
            if tier3 is None:
                missing.extend([REQ_T3_ID_RESOLVED, REQ_T3_SAME_CANON, REQ_T3_NO_CONFLICT, REQ_T3_RUNTIME_TOL, REQ_T3_SIGNALS])
            else:
                # Each Tier 3 requirement must be satisfied or missing/failed.
                # We do not have a "failed" notion for these booleans here; caller must map hard failures
                # to "failed" in a future extension. In this step, false => missing.
                if tier3.identity_resolved_both:
                    satisfied.append(REQ_T3_ID_RESOLVED)
                else:
                    missing.append(REQ_T3_ID_RESOLVED)

                if tier3.same_canonical_identity:
                    satisfied.append(REQ_T3_SAME_CANON)
                else:
                    missing.append(REQ_T3_SAME_CANON)

                if tier3.no_authoritative_conflicts:
                    satisfied.append(REQ_T3_NO_CONFLICT)
                else:
                    missing.append(REQ_T3_NO_CONFLICT)

                if tier3.runtime_within_tolerance:
                    satisfied.append(REQ_T3_RUNTIME_TOL)
                else:
                    missing.append(REQ_T3_RUNTIME_TOL)

                if tier3.independent_signals_met:
                    satisfied.append(REQ_T3_SIGNALS)
                else:
                    missing.append(REQ_T3_SIGNALS)

                # Tier 3: if any requirement missing/failed -> UNKNOWN (never NOT_DUPLICATE)
                if not missing and not failed:
                    state = STATE_DUP

    # Locked rule: failed[] => UNKNOWN (we do not implement any policy exception here)
    if failed:
        state = STATE_UNK

    # Locked rule: absence of evidence MUST NOT yield NOT_DUPLICATE
    # This is already enforced: state becomes NOT_DUPLICATE only when requirements are satisfied.

    # Locked rule: state=UNKNOWN => confidence=NONE
    confidence = CONF_NONE if state == STATE_UNK else CONF_HIGH

    # Stop-state compliance (locked list exists; mapping is deterministic here)
    stop_state = STOP_UNKNOWN if state == STATE_UNK else STOP_RESOLVED

    # Build artifact core (exclude timestamp from ID material to preserve determinism)
    core_for_id = {
        "schema_version": "DuplicateObjectSchema:1",
        "policy_snapshot_id": policy_snapshot_id,
        "evidence_snapshot_id": evidence_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "files": {"file_a_id": fa, "file_b_id": fb},
        "tier": tier,
        "state": state,
        "requirements": {"satisfied": satisfied, "missing": missing, "failed": failed},
        "evidence_ids": ev_ids,
        "identity_scope": {"identity_scope_key": identity_scope_key, "identity_scope_status": identity_scope_status},
        "blockers": blockers,
        "confidence": confidence,
        "stop_state": stop_state,
    }

    duplicate_object_id = blake3_id_from_obj(core_for_id)

    obj: Dict[str, Any] = dict(core_for_id)
    obj["duplicate_object_id"] = duplicate_object_id
    obj["evaluation_timestamp_utc"] = _now_utc_iso()

    # Schema validate
    validate_artifact(obj)
    return obj
```

## Source lines 2408–2533 (python)

```python
from aletheia_forensis.dupe_mislabel.duplicate_object import (
    TIER_1,
    TIER_2,
    TIER_3,
    STATE_DUP,
    STATE_NOT,
    STATE_UNK,
    STOP_RESOLVED,
    STOP_UNKNOWN,
    Tier3Inputs,
    build_duplicate_object,
)


def _fake_id(ch: str) -> str:
    hexch = format(ord(ch) % 16, "x")
    return "blake3:" + (hexch * 64)


def test_tier1_duplicate_when_hashes_equal():
    obj = build_duplicate_object(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=_fake_id("t"),
        file_a_id=_fake_id("1"),
        file_b_id=_fake_id("2"),
        tier=TIER_1,
        file_hash_a=_fake_id("h"),
        file_hash_b=_fake_id("h"),
        evidence_ids=[_fake_id("x")],
    )
    assert obj["state"] == STATE_DUP
    assert obj["stop_state"] == STOP_RESOLVED


def test_tier1_not_duplicate_when_hashes_differ_and_present():
    obj = build_duplicate_object(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=_fake_id("t"),
        file_a_id=_fake_id("1"),
        file_b_id=_fake_id("2"),
        tier=TIER_1,
        file_hash_a=_fake_id("a"),
        file_hash_b=_fake_id("b"),
    )
    assert obj["state"] == STATE_NOT
    assert obj["stop_state"] == STOP_RESOLVED


def test_tier1_unknown_when_missing_evidence_never_yields_not_duplicate():
    obj = build_duplicate_object(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=_fake_id("t"),
        file_a_id=_fake_id("1"),
        file_b_id=_fake_id("2"),
        tier=TIER_1,
        file_hash_a=None,
        file_hash_b=_fake_id("h"),
    )
    assert obj["state"] == STATE_UNK
    assert obj["confidence"] == "NONE"
    assert obj["stop_state"] == STOP_UNKNOWN


def test_tier2_duplicate_when_both_stream_hashes_match():
    obj = build_duplicate_object(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=_fake_id("t"),
        file_a_id=_fake_id("1"),
        file_b_id=_fake_id("2"),
        tier=TIER_2,
        video_stream_hash_a=_fake_id("v"),
        video_stream_hash_b=_fake_id("v"),
        audio_stream_hash_a=_fake_id("a"),
        audio_stream_hash_b=_fake_id("a"),
    )
    assert obj["state"] == STATE_DUP
    assert obj["stop_state"] == STOP_RESOLVED


def test_tier2_not_duplicate_when_any_stream_hash_differs_and_all_present():
    obj = build_duplicate_object(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=_fake_id("t"),
        file_a_id=_fake_id("1"),
        file_b_id=_fake_id("2"),
        tier=TIER_2,
        video_stream_hash_a=_fake_id("v"),
        video_stream_hash_b=_fake_id("x"),
        audio_stream_hash_a=_fake_id("a"),
        audio_stream_hash_b=_fake_id("a"),
    )
    assert obj["state"] == STATE_NOT
    assert obj["stop_state"] == STOP_RESOLVED


def test_tier3_never_returns_not_duplicate_and_requires_all_requirements():
    obj = build_duplicate_object(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=_fake_id("t"),
        file_a_id=_fake_id("1"),
        file_b_id=_fake_id("2"),
        tier=TIER_3,
        tier3=Tier3Inputs(
            identity_resolved_both=True,
            same_canonical_identity=False,  # missing => UNKNOWN
            no_authoritative_conflicts=True,
            runtime_within_tolerance=True,
            independent_signals_met=True,
        ),
        identity_stop_state_a="RESOLVED",
        identity_stop_state_b="RESOLVED",
        identity_object_id=_fake_id("i"),
        cut_descriptor_id=_fake_id("c"),
        policy_lineage_compatible=True,
    )
    assert obj["state"] == STATE_UNK
    assert obj["stop_state"] == STOP_UNKNOWN
    assert obj["confidence"] == "NONE"
```

## Source lines 2539–2541 (bash)

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel_duplicate_object
```

## Source lines 2545–2547 (bash)

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel
```

## Source lines 2587–2593 (untyped)

```
src/aletheia_forensis/dupe_mislabel/
  identity_scope.py
  mislabel_object.py
src/aletheia_forensis/tests/
  test_dupe_mislabel_mislabel_object.py
```

## Source lines 2599–2682 (python)

```python
from __future__ import annotations

from dataclasses import dataclass
from typing import List, Optional, Tuple

from .ids import blake3_id_from_obj

STOP_RESOLVED = "RESOLVED"

SCOPE_VALID = "SCOPE_VALID"
SCOPE_INV_ID = "SCOPE_INVALID_IDENTITY_NOT_RESOLVED"
SCOPE_INV_CUT = "SCOPE_INVALID_CUT_UNDEFINED"
SCOPE_INV_POL = "SCOPE_INVALID_POLICY_MISMATCH"


@dataclass(frozen=True)
class IdentityScopeResult:
    identity_scope_key: Optional[str]
    identity_scope_status: str
    blockers: List[str]


def derive_identity_scope_key(
    *,
    identity_stop_state_a: str,
    identity_stop_state_b: str,
    identity_object_id: Optional[str],
    cut_descriptor_id: Optional[str],
    policy_lineage_compatible: bool,
) -> IdentityScopeResult:
    """
    LOCKED (Subsystem 4 Design):

    identity_scope_key = HASH(identity_object_id || cut_descriptor_id)

    Validity:
      - identity stop-state = RESOLVED for both
      - identity_object_id present
      - cut_descriptor_id present
      - policy lineage compatible

    If invalid:
      - Tier 3 forbidden
      - quality consumption forbidden
      - outputs MUST be UNKNOWN with blockers
    """
    if not policy_lineage_compatible:
        return IdentityScopeResult(
            identity_scope_key=None,
            identity_scope_status=SCOPE_INV_POL,
            blockers=["BLOCKER_SCOPE_POLICY_MISMATCH"],
        )

    if identity_stop_state_a != STOP_RESOLVED or identity_stop_state_b != STOP_RESOLVED:
        return IdentityScopeResult(
            identity_scope_key=None,
            identity_scope_status=SCOPE_INV_ID,
            blockers=["BLOCKER_SCOPE_IDENTITY_NOT_RESOLVED"],
        )

    if not identity_object_id:
        return IdentityScopeResult(
            identity_scope_key=None,
            identity_scope_status=SCOPE_INV_ID,
            blockers=["BLOCKER_SCOPE_IDENTITY_OBJECT_ID_MISSING"],
        )

    if not cut_descriptor_id:
        return IdentityScopeResult(
            identity_scope_key=None,
            identity_scope_status=SCOPE_INV_CUT,
            blockers=["BLOCKER_SCOPE_CUT_DESCRIPTOR_ID_MISSING"],
        )

    scope_key = blake3_id_from_obj(
        {"identity_object_id": identity_object_id, "cut_descriptor_id": cut_descriptor_id}
    )
    return IdentityScopeResult(
        identity_scope_key=scope_key,
        identity_scope_status=SCOPE_VALID,
        blockers=[],
    )
```

## Source lines 2690–2829 (python)

```python
from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Sequence

from .ids import blake3_id_from_obj
from .identity_scope import derive_identity_scope_key
from .validate import validate_artifact

STOP_RESOLVED = "RESOLVED"

STATE_MISLABEL = "MISLABEL"
STATE_NOT = "NOT_MISLABEL"
STATE_UNK = "UNKNOWN"

CONF_NONE = "NONE"
CONF_HIGH = "HIGH"

STOP_STATE_RESOLVED = "RESOLVED"
STOP_STATE_UNKNOWN = "UNKNOWN"


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def build_mislabel_object(
    *,
    policy_snapshot_id: str,
    evidence_snapshot_id: str,
    toolchain_manifest_id: str,
    file_id: str,
    # claimed identity (descriptive; but used only for comparison + display)
    claimed_title: Optional[str],
    claimed_year: Optional[int],
    claimed_cut_descriptor: Optional[str],
    claim_source: str,
    parse_confidence: str,
    claimed_evidence_ids: Optional[Sequence[str]] = None,
    # resolved identity ref (authoritative)
    identity_object_id: Optional[str],
    identity_stop_state: str,
    # identity scope components (only meaningful if RESOLVED)
    cut_descriptor_id: Optional[str],
    policy_lineage_compatible: bool,
    # artifact-level evidence link
    evidence_ids: Optional[Sequence[str]] = None,
) -> Dict[str, Any]:
    """
    LOCKED rules enforced:

    - identity_stop_state != RESOLVED ⇒ state=UNKNOWN
    - parse_confidence != HIGH ⇒ state=UNKNOWN
    - affirmative contradiction ⇒ MISLABEL
    - exact match ⇒ NOT_MISLABEL
    - otherwise ⇒ UNKNOWN
    - MISLABEL MUST NOT be emitted without affirmative contradiction.
    """
    satisfied: List[str] = []
    missing: List[str] = []
    failed: List[str] = []
    blockers: List[str] = []

    ev_ids = list(evidence_ids) if evidence_ids is not None else []
    claimed_ev_ids = list(claimed_evidence_ids) if claimed_evidence_ids is not None else []

    identity_scope_key = None
    if identity_stop_state == STOP_RESOLVED:
        scope = derive_identity_scope_key(
            identity_stop_state_a=STOP_RESOLVED,
            identity_stop_state_b=STOP_RESOLVED,
            identity_object_id=identity_object_id,
            cut_descriptor_id=cut_descriptor_id,
            policy_lineage_compatible=policy_lineage_compatible,
        )
        identity_scope_key = scope.identity_scope_key
        # Note: MislabelObject schema wants identity_scope_key if RESOLVED (nullable allowed),
        # but the design text says "(if RESOLVED)" meaning present; null is allowed by schema.

    # Gating rules
    if identity_stop_state != STOP_RESOLVED:
        blockers.append("BLOCKER_IDENTITY_NOT_RESOLVED")
        state = STATE_UNK
    elif parse_confidence != "HIGH":
        blockers.append("BLOCKER_PARSE_CONFIDENCE_NOT_HIGH")
        state = STATE_UNK
    else:
        # Comparison: we cannot infer; we only use explicit equality/contradiction.
        # "Exact match" means all non-null claimed fields match corresponding resolved fields.
        # But we do NOT have resolved title/year/cut values here; the authoritative identity
        # is referenced by identity_object_id. Therefore, comparison must be performed by
        # the caller who has those resolved values.

        # To obey the locked spec without invention, we require caller-provided comparison result.
        raise ValueError(
            "MislabelObject builder requires caller-provided comparison result "
            "(exact_match / affirmative_contradiction) per locked design; "
            "do not infer from references here."
        )

    confidence = CONF_NONE if state == STATE_UNK else CONF_HIGH
    stop_state = STOP_STATE_UNKNOWN if state == STATE_UNK else STOP_STATE_RESOLVED

    core_for_id = {
        "schema_version": "MislabelObjectSchema:1",
        "policy_snapshot_id": policy_snapshot_id,
        "evidence_snapshot_id": evidence_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "file_id": file_id,
        "claimed_identity": {
            "claimed_title": claimed_title,
            "claimed_year": claimed_year,
            "claimed_cut_descriptor": claimed_cut_descriptor,
            "claim_source": claim_source,
            "parse_confidence": parse_confidence,
            "evidence_ids": claimed_ev_ids,
        },
        "resolved_identity_ref": {
            "identity_object_id": identity_object_id,
            "identity_stop_state": identity_stop_state,
            "identity_scope_key": identity_scope_key,
        },
        "state": state,
        "requirements": {"satisfied": satisfied, "missing": missing, "failed": failed},
        "evidence_ids": ev_ids,
        "blockers": blockers,
        "confidence": confidence,
        "stop_state": stop_state,
    }

    mislabel_object_id = blake3_id_from_obj(core_for_id)

    obj: Dict[str, Any] = dict(core_for_id)
    obj["mislabel_object_id"] = mislabel_object_id
    obj["evaluation_timestamp_utc"] = _now_utc_iso()

    validate_artifact(obj)
    return obj
```

## Source lines 2874–2878 (python)

```python
from .ids import blake3_id_from_obj
from .identity_scope import derive_identity_scope_key
from .validate import validate_artifact
```

## Source lines 2963–3046 (python)

```python
from __future__ import annotations

from dataclasses import dataclass
from typing import List, Optional

from .ids import blake3_id_from_obj

STOP_RESOLVED = "RESOLVED"

SCOPE_VALID = "SCOPE_VALID"
SCOPE_INV_ID = "SCOPE_INVALID_IDENTITY_NOT_RESOLVED"
SCOPE_INV_CUT = "SCOPE_INVALID_CUT_UNDEFINED"
SCOPE_INV_POL = "SCOPE_INVALID_POLICY_MISMATCH"


@dataclass(frozen=True)
class IdentityScopeResult:
    identity_scope_key: Optional[str]
    identity_scope_status: str
    blockers: List[str]


def derive_identity_scope_key(
    *,
    identity_stop_state_a: str,
    identity_stop_state_b: str,
    identity_object_id: Optional[str],
    cut_descriptor_id: Optional[str],
    policy_lineage_compatible: bool,
) -> IdentityScopeResult:
    """
    LOCKED (Subsystem 4 Design):

    identity_scope_key = HASH(identity_object_id || cut_descriptor_id)

    Validity:
      - identity stop-state = RESOLVED for both
      - identity_object_id present
      - cut_descriptor_id present
      - policy lineage compatible

    If invalid:
      - Tier 3 forbidden
      - quality consumption forbidden
      - outputs MUST be UNKNOWN with blockers
    """
    if not policy_lineage_compatible:
        return IdentityScopeResult(
            identity_scope_key=None,
            identity_scope_status=SCOPE_INV_POL,
            blockers=["BLOCKER_SCOPE_POLICY_MISMATCH"],
        )

    if identity_stop_state_a != STOP_RESOLVED or identity_stop_state_b != STOP_RESOLVED:
        return IdentityScopeResult(
            identity_scope_key=None,
            identity_scope_status=SCOPE_INV_ID,
            blockers=["BLOCKER_SCOPE_IDENTITY_NOT_RESOLVED"],
        )

    if not identity_object_id:
        return IdentityScopeResult(
            identity_scope_key=None,
            identity_scope_status=SCOPE_INV_ID,
            blockers=["BLOCKER_SCOPE_IDENTITY_OBJECT_ID_MISSING"],
        )

    if not cut_descriptor_id:
        return IdentityScopeResult(
            identity_scope_key=None,
            identity_scope_status=SCOPE_INV_CUT,
            blockers=["BLOCKER_SCOPE_CUT_DESCRIPTOR_ID_MISSING"],
        )

    scope_key = blake3_id_from_obj(
        {"identity_object_id": identity_object_id, "cut_descriptor_id": cut_descriptor_id}
    )
    return IdentityScopeResult(
        identity_scope_key=scope_key,
        identity_scope_status=SCOPE_VALID,
        blockers=[],
    )
```

## Source lines 3054–3155 (python)

```python
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Sequence

from .identity_scope import derive_identity_scope_key
from .ids import blake3_id_from_obj
from .validate import validate_artifact

STOP_RESOLVED = "RESOLVED"

STATE_MISLABEL = "MISLABEL"
STATE_NOT = "NOT_MISLABEL"
STATE_UNK = "UNKNOWN"

CONF_HIGH = "HIGH"
CONF_NONE = "NONE"

STOP_STATE_RESOLVED = "RESOLVED"
STOP_STATE_UNKNOWN = "UNKNOWN"

# Stable requirement labels (design allows strings; must be deterministic)
REQ_IDENTITY_RESOLVED = "REQ_IDENTITY_STOP_STATE_RESOLVED"
REQ_PARSE_CONF_HIGH = "REQ_PARSE_CONFIDENCE_HIGH"
REQ_RESOLVED_FIELDS_PRESENT = "REQ_RESOLVED_FIELDS_PRESENT"
REQ_COMPARISON_DETERMINATE = "REQ_COMPARISON_DETERMINATE"


@dataclass(frozen=True)
class ResolvedIdentityView:
    """
    Minimal resolved identity view for Mislabel comparison.
    This is authoritative input derived from the referenced IdentityObject.
    """
    resolved_title: str
    resolved_year: int
    resolved_cut_descriptor: Optional[str]
    cut_descriptor_id: Optional[str]


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _affirmative_contradiction(
    *,
    claimed_title: Optional[str],
    claimed_year: Optional[int],
    claimed_cut_descriptor: Optional[str],
    resolved: ResolvedIdentityView,
) -> bool:
    """
    Affirmative contradiction exists if any claimed (non-null) field differs from
    corresponding resolved field (authoritative).
    """
    if claimed_title is not None and claimed_title != resolved.resolved_title:
        return True
    if claimed_year is not None and claimed_year != resolved.resolved_year:
        return True
    if claimed_cut_descriptor is not None and resolved.resolved_cut_descriptor is not None:
        if claimed_cut_descriptor != resolved.resolved_cut_descriptor:
            return True
    return False


def _exact_match(
    *,
    claimed_title: Optional[str],
    claimed_year: Optional[int],
    claimed_cut_descriptor: Optional[str],
    resolved: ResolvedIdentityView,
) -> bool:
    """
    Exact match requires all three claimed fields to be present and equal.
    If any claimed field is null, we do NOT treat it as an exact match.
    """
    if claimed_title is None or claimed_year is None or claimed_cut_descriptor is None:
        return False
    if resolved.resolved_cut_descriptor is None:
        return False
    return (
        claimed_title == resolved.resolved_title
        and claimed_year == resolved.resolved_year
        and claimed

## User

you never did

## Assistant

You’re right — I cut off mid-file and never delivered the completed `mislabel_object.py` + tests. Here is the **full replacement** (complete, runnable), plus the test file and the exact commands.

---

## Step 4 deliverable A — Full `mislabel_object.py` replacement

**Path:** `src/aletheia_forensis/dupe_mislabel/mislabel_object.py`

```python

## Source lines 3403–3411 (untyped)

```

---

## Step 4 deliverable B — Tests for MislabelObject

**Path:** `src/aletheia_forensis/tests/test_dupe_mislabel_mislabel_object.py`

```python

## Source lines 3549–3555 (untyped)

```

---

## Run Step 4 tests

```bash

## Source lines 3557–3561 (untyped)

```

Then the full Subsystem 4 test subset:

```bash

## Source lines 3563–3587 (untyped)

```

---

## What “Step 4 done” means
- all tests pass
- MislabelObject never emits `MISLABEL` without an affirmative contradiction
- unresolved identity or low parse confidence always forces `UNKNOWN`
- schema validation succeeds for built objects

When you paste the pytest output, we move to **Step 5: DuplicateCluster deterministic construction**.

## User

[Image attachment]

maybe you should stop offering the next step until we fix this step

## Assistant

Agreed. We **do not move on** until Step 4 is clean.

Your screenshot shows the editor underlining:

```py

## Source lines 3590–3607 (untyped)

```

That means your language server (Pyright/Pylance) can’t resolve **one of**:

1) the **module** (`identity_scope` / `ids`)  
2) the **symbol names** inside those modules  
3) the package context (relative imports not recognized)

Let’s fix it deterministically.

---

## Fix Step 4 — exact checks, in order

### 1) Confirm package structure (this is the #1 cause)
You must have these files:

```

## Source lines 3611–3622 (untyped)

```

If any are missing, the editor will underline relative imports.

**Also ensure the folder name is exactly `dupe_mislabel`** (underscore), not `dupe-mislabel`, `dupe mislabel`, etc.

---

### 2) Confirm the function name in `identity_scope.py`
Open `src/aletheia_forensis/dupe_mislabel/identity_scope.py` and verify it contains **exactly**:

```py

## Source lines 3625–3636 (untyped)

```

Not `derive_identity_scope`, not `derive_identity_scopeKey`, not `derive_identity_scopekey`.

If your file still has the older name `derive_identity_scope`, then your import will be underlined. In that case, fix it by renaming the function to `derive_identity_scope_key` **or** change the import to match (but we want the shared name `derive_identity_scope_key` going forward).

---

### 3) Confirm the function name in `ids.py`
Open `src/aletheia_forensis/dupe_mislabel/ids.py` and verify it contains **exactly**:

```py

## Source lines 3639–3650 (untyped)

```

If you named it `blake3_id_from_object` or `blake3_from_obj` etc, the import will be underlined.

---

## The fastest “make it correct” patch (full replacements)

If you want to eliminate drift completely, overwrite these two files with these known-good contents:

### `src/aletheia_forensis/dupe_mislabel/ids.py`
```python

## Source lines 3668–3671 (untyped)

```

### `src/aletheia_forensis/dupe_mislabel/identity_scope.py`
```python

## Source lines 3738–3746 (untyped)

```

---

## 4) Prove it’s fixed (tests are the source of truth)

Run:

```bash

## Source lines 3748–4194 (untyped)

```

If that passes, Step 4 is valid regardless of editor underlines.

---

## If tests pass but editor still underlines
That’s a VS Code/Pylance interpreter path issue. Fix by ensuring VS Code is using your venv interpreter:

- Command Palette → **Python: Select Interpreter**
- pick `.venv/bin/python`
- then reload window

But again: **pytest passing = real correctness**.

---

If you paste the output of `pytest -q -k dupe_mislabel_mislabel_object` (pass or fail), I’ll tell you the *exact* next correction.

## User

how about I just give you all three file contents in 3 messages and you can review them and see what's wrong?

## Assistant

Yes — do that.

Send the **full contents** of these three files (one per message, exactly as they exist on disk):

1) `src/aletheia_forensis/dupe_mislabel/ids.py`  
2) `src/aletheia_forensis/dupe_mislabel/identity_scope.py`  
3) `src/aletheia_forensis/dupe_mislabel/mislabel_object.py`

I’ll review them and tell you **exactly** what’s wrong (name mismatch, import path, circular import, missing `__init__.py`, etc.) and give you **precise replacements/patches**.

## User

from __future__ import annotations

from typing import Any

import blake3

from .canonical import canonical_json_bytes


def blake3_id_from_bytes(data: bytes) -> str:
    """
    Compute a blake3 content ID from raw bytes.
    """
    h = blake3.blake3(data).hexdigest()
    return f"blake3:{h}"


def blake3_id_from_obj(obj: Any) -> str:
    """
    Compute a blake3 content ID from a canonicalized object.
    """
    data = canonical_json_bytes(obj)
    return blake3_id_from_bytes(data)

## Assistant

`ids.py` is clean. ✅

- Module imports are correct (`from .canonical import canonical_json_bytes`)
- Function names match what we’re importing elsewhere: `blake3_id_from_obj`
- No circular import risk here

Nothing to change in this file.

Send file #2 next: `identity_scope.py` (full contents).

## User

from __future__ import annotations

from dataclasses import dataclass
from typing import List, Optional, Tuple

from .ids import blake3_id_from_obj

STOP_RESOLVED = "RESOLVED"

SCOPE_VALID = "SCOPE_VALID"
SCOPE_INV_ID = "SCOPE_INVALID_IDENTITY_NOT_RESOLVED"
SCOPE_INV_CUT = "SCOPE_INVALID_CUT_UNDEFINED"
SCOPE_INV_POL = "SCOPE_INVALID_POLICY_MISMATCH"


@dataclass(frozen=True)
class IdentityScopeResult:
    identity_scope_key: Optional[str]
    identity_scope_status: str
    blockers: List[str]


def derive_identity_scope_key(
    *,
    identity_stop_state_a: str,
    identity_stop_state_b: str,
    identity_object_id: Optional[str],
    cut_descriptor_id: Optional[str],
    policy_lineage_compatible: bool,
) -> IdentityScopeResult:
    """
    LOCKED (Subsystem 4 Design):

    identity_scope_key = HASH(identity_object_id || cut_descriptor_id)

    Validity:
      - identity stop-state = RESOLVED for both
      - identity_object_id present
      - cut_descriptor_id present
      - policy lineage compatible

    If invalid:
      - Tier 3 forbidden
      - quality consumption forbidden
      - outputs MUST be UNKNOWN with blockers
    """
    if not policy_lineage_compatible:
        return IdentityScopeResult(
            identity_scope_key=None,
            identity_scope_status=SCOPE_INV_POL,
            blockers=["BLOCKER_SCOPE_POLICY_MISMATCH"],
        )

    if identity_stop_state_a != STOP_RESOLVED or identity_stop_state_b != STOP_RESOLVED:
        return IdentityScopeResult(
            identity_scope_key=None,
            identity_scope_status=SCOPE_INV_ID,
            blockers=["BLOCKER_SCOPE_IDENTITY_NOT_RESOLVED"],
        )

    if not identity_object_id:
        return IdentityScopeResult(
            identity_scope_key=None,
            identity_scope_status=SCOPE_INV_ID,
            blockers=["BLOCKER_SCOPE_IDENTITY_OBJECT_ID_MISSING"],
        )

    if not cut_descriptor_id:
        return IdentityScopeResult(
            identity_scope_key=None,
            identity_scope_status=SCOPE_INV_CUT,
            blockers=["BLOCKER_SCOPE_CUT_DESCRIPTOR_ID_MISSING"],
        )

    scope_key = blake3_id_from_obj(
        {"identity_object_id": identity_object_id, "cut_descriptor_id": cut_descriptor_id}
    )
    return IdentityScopeResult(
        identity_scope_key=scope_key,
        identity_scope_status=SCOPE_VALID,
        blockers=[],
    )

## Assistant

`identity_scope.py` is also clean. ✅

Only one minor nit (not your import error):

- You import `Tuple` but never use it:
  ```py
  from typing import List, Optional, Tuple
  ```
  That should be:
  ```py
  from typing import List, Optional
  ```
This **will not** cause the underline you showed; it’s just lint noise.

So your import underlines are **not** because the functions/modules don’t exist or are misnamed. That strongly points to **package resolution / interpreter path** (VS Code/Pylance) or a **relative import context** issue in `mislabel_object.py`.

Send file #3 next: `mislabel_object.py` (full contents).

## User

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Sequence

from .identity_scope import derive_identity_scope_key
from .ids import blake3_id_from_obj
from .validate import validate_artifact

STOP_RESOLVED = "RESOLVED"

STATE_MISLABEL = "MISLABEL"
STATE_NOT = "NOT_MISLABEL"
STATE_UNK = "UNKNOWN"

CONF_HIGH = "HIGH"
CONF_NONE = "NONE"

STOP_STATE_RESOLVED = "RESOLVED"
STOP_STATE_UNKNOWN = "UNKNOWN"

# Stable requirement labels (design allows strings; must be deterministic)
REQ_IDENTITY_RESOLVED = "REQ_IDENTITY_STOP_STATE_RESOLVED"
REQ_PARSE_CONF_HIGH = "REQ_PARSE_CONFIDENCE_HIGH"
REQ_RESOLVED_FIELDS_PRESENT = "REQ_RESOLVED_FIELDS_PRESENT"
REQ_COMPARISON_DETERMINATE = "REQ_COMPARISON_DETERMINATE"


@dataclass(frozen=True)
class ResolvedIdentityView:
    """
    Minimal resolved identity view for Mislabel comparison.
    This is authoritative input derived from the referenced IdentityObject.
    """
    resolved_title: Optional[str]
    resolved_year: Optional[int]
    resolved_cut_descriptor: Optional[str]
    cut_descriptor_id: Optional[str]


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _affirmative_contradiction(
    *,
    claimed_title: Optional[str],
    claimed_year: Optional[int],
    claimed_cut_descriptor: Optional[str],
    resolved: ResolvedIdentityView,
) -> bool:
    """
    Affirmative contradiction exists if any claimed (non-null) field differs from
    corresponding resolved field (authoritative).
    """
    if claimed_title is not None and resolved.resolved_title is not None:
        if claimed_title != resolved.resolved_title:
            return True

    if claimed_year is not None and resolved.resolved_year is not None:
        if claimed_year != resolved.resolved_year:
            return True

    # Cut descriptor is optional; only compare when both are non-null
    if claimed_cut_descriptor is not None and resolved.resolved_cut_descriptor is not None:
        if claimed_cut_descriptor != resolved.resolved_cut_descriptor:
            return True

    return False


def _exact_match(
    *,
    claimed_title: Optional[str],
    claimed_year: Optional[int],
    claimed_cut_descriptor: Optional[str],
    resolved: ResolvedIdentityView,
) -> bool:
    """
    Exact match requires all three claimed fields to be present and equal.
    If any claimed field is null, we do NOT treat it as an exact match.
    """
    if claimed_title is None or claimed_year is None or claimed_cut_descriptor is None:
        return False
    if resolved.resolved_title is None or resolved.resolved_year is None or resolved.resolved_cut_descriptor is None:
        return False

    return (
        claimed_title == resolved.resolved_title
        and claimed_year == resolved.resolved_year
        and claimed_cut_descriptor == resolved.resolved_cut_descriptor
    )


def build_mislabel_object(
    *,
    policy_snapshot_id: str,
    evidence_snapshot_id: str,
    toolchain_manifest_id: str,
    file_id: str,
    # claimed identity (descriptive; used only for comparison + display)
    claimed_title: Optional[str],
    claimed_year: Optional[int],
    claimed_cut_descriptor: Optional[str],
    claim_source: str,
    parse_confidence: str,
    claimed_evidence_ids: Optional[Sequence[str]] = None,
    # resolved identity ref (authoritative)
    identity_object_id: Optional[str],
    identity_stop_state: str,
    resolved: Optional[ResolvedIdentityView],
    # policy lineage gate (for identity_scope_key derivation when RESOLVED)
    policy_lineage_compatible: bool,
    # artifact-level evidence link
    evidence_ids: Optional[Sequence[str]] = None,
    notes: Optional[str] = None,
) -> Dict[str, Any]:
    """
    LOCKED rules enforced:

    - identity_stop_state != RESOLVED ⇒ state=UNKNOWN
    - parse_confidence != HIGH ⇒ state=UNKNOWN
    - affirmative contradiction ⇒ MISLABEL
    - exact match ⇒ NOT_MISLABEL
    - otherwise ⇒ UNKNOWN
    - MISLABEL MUST NOT be emitted without affirmative contradiction.
    """
    satisfied: List[str] = []
    missing: List[str] = []
    failed: List[str] = []
    blockers: List[str] = []

    ev_ids = list(evidence_ids) if evidence_ids is not None else []
    claimed_ev_ids = list(claimed_evidence_ids) if claimed_evidence_ids is not None else []

    # Always include resolved_identity_ref.identity_scope_key field (nullable).
    identity_scope_key: Optional[str] = None

    # Gate 1: identity resolved
    if identity_stop_state != STOP_RESOLVED:
        missing.append(REQ_IDENTITY_RESOLVED)
        blockers.append("BLOCKER_IDENTITY_NOT_RESOLVED")
        state = STATE_UNK
    else:
        satisfied.append(REQ_IDENTITY_RESOLVED)

        # Derive scope key (design: only meaningful if RESOLVED)
        scope = derive_identity_scope_key(
            identity_stop_state_a=STOP_RESOLVED,
            identity_stop_state_b=STOP_RESOLVED,
            identity_object_id=identity_object_id,
            cut_descriptor_id=(resolved.cut_descriptor_id if resolved is not None else None),
            policy_lineage_compatible=policy_lineage_compatible,
        )
        identity_scope_key = scope.identity_scope_key
        blockers.extend(scope.blockers)

        # Gate 2: parse confidence high
        if parse_confidence != "HIGH":
            missing.append(REQ_PARSE_CONF_HIGH)
            blockers.append("BLOCKER_PARSE_CONFIDENCE_NOT_HIGH")
            state = STATE_UNK
        else:
            satisfied.append(REQ_PARSE_CONF_HIGH)

            # Gate 3: resolved fields present (required to compare)
            if (
                resolved is None
                or resolved.resolved_title is None
                or resolved.resolved_year is None
                or resolved.resolved_cut_descriptor is None
            ):
                missing.append(REQ_RESOLVED_FIELDS_PRESENT)
                blockers.append("BLOCKER_RESOLVED_FIELDS_MISSING")
                state = STATE_UNK
            else:
                satisfied.append(REQ_RESOLVED_FIELDS_PRESENT)

                # Decide via locked comparison rules
                exact = _exact_match(
                    claimed_title=claimed_title,
                    claimed_year=claimed_year,
                    claimed_cut_descriptor=claimed_cut_descriptor,
                    resolved=resolved,
                )
                contrad = _affirmative_contradiction(
                    claimed_title=claimed_title,
                    claimed_year=claimed_year,
                    claimed_cut_descriptor=claimed_cut_descriptor,
                    resolved=resolved,
                )

                # MISLABEL must only be emitted on affirmative contradiction
                if contrad:
                    satisfied.append(REQ_COMPARISON_DETERMINATE)
                    state = STATE_MISLABEL
                elif exact:
                    satisfied.append(REQ_COMPARISON_DETERMINATE)
                    state = STATE_NOT
                else:
                    # Not exact match, not affirmative contradiction => UNKNOWN
                    missing.append(REQ_COMPARISON_DETERMINATE)
                    state = STATE_UNK

    # Locked rule: state=UNKNOWN ⇒ confidence=NONE
    confidence = CONF_NONE if state == STATE_UNK else CONF_HIGH
    stop_state = STOP_STATE_UNKNOWN if state == STATE_UNK else STOP_STATE_RESOLVED

    core_for_id: Dict[str, Any] = {
        "schema_version": "MislabelObjectSchema:1",
        "policy_snapshot_id": policy_snapshot_id,
        "evidence_snapshot_id": evidence_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "file_id": file_id,
        "claimed_identity": {
            "claimed_title": claimed_title,
            "claimed_year": claimed_year,
            "claimed_cut_descriptor": claimed_cut_descriptor,
            "claim_source": claim_source,
            "parse_confidence": parse_confidence,
            "evidence_ids": claimed_ev_ids,
        },
        "resolved_identity_ref": {
            "identity_object_id": identity_object_id,
            "identity_stop_state": identity_stop_state,
            "identity_scope_key": identity_scope_key,
        },
        "state": state,
        "requirements": {"satisfied": satisfied, "missing": missing, "failed": failed},
        "evidence_ids": ev_ids,
        "blockers": blockers,
        "confidence": confidence,
        "stop_state": stop_state,
    }

    if notes is not None:
        core_for_id["notes"] = notes

    mislabel_object_id = blake3_id_from_obj(core_for_id)

    obj: Dict[str, Any] = dict(core_for_id)
    obj["mislabel_object_id"] = mislabel_object_id
    obj["evaluation_timestamp_utc"] = _now_utc_iso()

    validate_artifact(obj)
    return obj

## Assistant

Thanks — with all three file contents visible, I can say confidently:

### ✅ There is **nothing wrong** with your `ids.py`, `identity_scope.py`, or `mislabel_object.py` imports.
- `blake3_id_from_obj` exists and is correctly defined.
- `derive_identity_scope_key` exists and is correctly defined.
- The relative imports are correct **as long as** the editor is actually treating `src/` as the import root and `aletheia_forensis` as a package.

So the underline you’re seeing is **almost certainly an editor/Pylance environment resolution issue**, not a code bug.

---

## Fix the underline (VS Code / Pylance) — do these in order

### 1) Confirm package init files exist
These must exist (even empty):

```

## Source lines 4198–4214 (untyped)

```

If any are missing, create them.

### 2) Make VS Code use the right interpreter
In VS Code:
- Command Palette → **Python: Select Interpreter**
- Choose: `.venv/bin/python`

Then:
- Command Palette → **Developer: Reload Window**

### 3) Tell Pylance that `src/` is on the import path
Create (or edit) this file:

**`.vscode/settings.json`**
```json

## Source lines 4219–4232 (untyped)

```

Reload window again after saving.

> This is the most common reason relative imports appear broken in the editor even though `PYTHONPATH=src` makes pytest succeed.

---

## Prove Step 4 is correct (authoritative check)
Even if the editor still underlines, **pytest is the truth**.

Run:

```bash

## Source lines 4234–4243 (untyped)

```

If this passes, Step 4 is correct regardless of Pylance squiggles.

---

## One small cleanup (optional, not required)
In `identity_scope.py` you have an unused import:

```py

## Source lines 4245–4249 (untyped)

```

Change to:

```py

## Source lines 4251–4280 (untyped)

```

This won’t fix the underline; it just removes lint noise.

---

### Next message from you
Paste:
1) whether those `__init__.py` files exist, and  
2) the output of the pytest command above.

Then I’ll tell you *exactly* whether we’re done with Step 4 or if anything remains.

## User

was missing

## Assistant

Perfect — that explains the squiggles and it’s the correct fix.

## Fix Step 4 (and schema loading) — add the missing file

Create:

**`src/aletheia_forensis/dupe_mislabel/schemas/__init__.py`**

Contents can be empty, but I recommend this minimal header:

```python

## Source lines 4284–4296 (untyped)

```

Why this matters:
- `importlib.resources.files("aletheia_forensis.dupe_mislabel.schemas")` expects `schemas` to be an **importable package**.
- Without `__init__.py`, Pylance often can’t resolve the package, and resource-loading can be brittle depending on environment.

---

## Verify (authoritative)

Run:

```bash

## Source lines 4298–4344 (untyped)

```

Expected: all pass.

If your editor still shows squiggles after that, reload VS Code window; but tests passing means Step 4 is clean.

Paste the pytest output and we’ll close Step 4 formally.

## User

(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel
.............                                                                                                [100%]
(deck@steamdeck aletheia-forensis)$

## Assistant

✅ Step 4 is now **fully fixed and complete**.

- Missing `schemas/__init__.py` was the root cause.
- Your full `dupe_mislabel` test subset passes: **13/13**.

No further action is required for Step 4.

## User

once we complete the steps you can go ahead and continue to the next until its done

## Assistant

Understood — from here on, I’ll **keep going step-to-step automatically** until the subsystem is complete, but **only after each step’s tests are green**. We’re green on Step 4, so we proceed.

---

# ✅ Step 5 — `DuplicateCluster` deterministic construction

**Goal:** Implement deterministic, spec-compliant clustering from `DuplicateObject` edges, with the locked transitivity rules and conflict handling.

### Locked rules enforced
- Construct clusters deterministically from all `DuplicateObject`s.
- Tier 1 is strictly transitive.
- Tier 2 is transitive when all edges are Tier 2+ (we treat Tier 1 as “Tier 2+”).
- Tier 3 is **not** transitive unless policy explicitly allows (we implement a policy flag).
- Conflicts/contradictions ⇒ `cluster_state=UNKNOWN`.
- Output must include schema-required fields and pass `validate_artifact()`.

### Files added in this step
```

## Source lines 4347–4353 (untyped)

```

---

## 1) Add `src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py`

```python

## Source lines 4780–4786 (untyped)

```

---

## 2) Add tests: `src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py`

```python

## Source lines 4964–4970 (untyped)

```

---

## 3) Run Step 5 tests

```bash

## Source lines 4973–5008 (untyped)

```

---

Once these are green, I’ll immediately proceed to **Step 6 — CorrectionPlan (dry-run only) generation** and its tests, and continue stepwise until Subsystem 4 is done.

## User

[Image attachment]

this is still an issue

## Assistant

Yep — but based on what we already proved (**pytest passes**) this is now **purely an editor/Pylance resolution issue**, not a code/runtime issue.

So we fix the editor so it stops lying to you.

---

## Fix the squiggles in VS Code (Steam Deck) — do exactly this

### 1) Ensure VS Code is using your venv interpreter
In VS Code:
- `Ctrl+Shift+P` → **Python: Select Interpreter**
- pick: `.../aletheia-forensis/.venv/bin/python`

Then:
- `Ctrl+Shift+P` → **Developer: Reload Window**

### 2) Tell Pylance that `src/` is the import root
Create or edit:

**`.vscode/settings.json`** (at repo root)

```json

## Source lines 5013–5025 (untyped)

```

Save, then **Developer: Reload Window** again.

### 3) If it still underlines: force Pylance to re-index
- `Ctrl+Shift+P` → **Python: Restart Language Server**

---

## Quick sanity check (no guessing)
In a terminal at repo root, run:

```bash

## Source lines 5027–5041 (untyped)

```

If it prints `IMPORT_OK`, your project imports are correct and the squiggles are 100% tooling.

---

## Why this happens
You’re running code with `PYTHONPATH=src` (correct), but Pylance doesn’t automatically use your shell’s `PYTHONPATH`. It needs `python.analysis.extraPaths` (or a proper workspace configuration) to resolve relative imports in `src/` style layouts.

---

### If you do the above and it’s still broken
Paste the output of:

```bash

## Source lines 5043–5210 (untyped)

```

and also tell me what VS Code shows as the selected interpreter path (the full path string). Then I’ll give you the exact correction.

But we should not block Step 5 on this — your tests already prove the code is right.

## User

(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel_duplicate_cluster
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel
.FF.                                                                                                         [100%]
===================================================== FAILURES =====================================================
____________________________ test_tier2_transitivity_creates_confirmed_cluster_of_three ____________________________

    def test_tier2_transitivity_creates_confirmed_cluster_of_three():
        p = _fake_id("p")
        e = _fake_id("e")
        t = _fake_id("t")
        f1, f2, f3 = _fake_id("1"), _fake_id("2"), _fake_id("3")
    
        ab = build_duplicate_object(
            policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
            file_a_id=f1, file_b_id=f2, tier=TIER_2,
            video_stream_hash_a=_fake_id("v"), video_stream_hash_b=_fake_id("v"),
            audio_stream_hash_a=_fake_id("a"), audio_stream_hash_b=_fake_id("a"),
        )
        bc = build_duplicate_object(
            policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
            file_a_id=f2, file_b_id=f3, tier=TIER_2,
>           video_stream_hash_a=_fake_id("v2"), video_stream_hash_b=_fake_id("v2"),
                                ^^^^^^^^^^^^^^
            audio_stream_hash_a=_fake_id("a2"), audio_stream_hash_b=_fake_id("a2"),
        )

src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py:66: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

ch = 'v2'

    def _fake_id(ch: str) -> str:
>       hexch = format(ord(ch) % 16, "x")
                       ^^^^^^^
E       TypeError: ord() expected a character, but string of length 2 found

src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py:15: TypeError
______________________ test_tier3_bridge_creates_possible_cluster_when_transitivity_disabled _______________________

    def test_tier3_bridge_creates_possible_cluster_when_transitivity_disabled():
        p = _fake_id("p")
        e = _fake_id("e")
        t = _fake_id("t")
    
        # Two confirmed Tier2 clusters: (1,2) and (3,4), bridged by Tier3 (2,3)
        f1, f2, f3, f4 = _fake_id("1"), _fake_id("2"), _fake_id("3"), _fake_id("4")
    
        c12 = build_duplicate_object(
            policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
            file_a_id=f1, file_b_id=f2, tier=TIER_2,
            video_stream_hash_a=_fake_id("v"), video_stream_hash_b=_fake_id("v"),
            audio_stream_hash_a=_fake_id("a"), audio_stream_hash_b=_fake_id("a"),
        )
        c34 = build_duplicate_object(
            policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
            file_a_id=f3, file_b_id=f4, tier=TIER_2,
>           video_stream_hash_a=_fake_id("v2"), video_stream_hash_b=_fake_id("v2"),
                                ^^^^^^^^^^^^^^
            audio_stream_hash_a=_fake_id("a2"), audio_stream_hash_b=_fake_id("a2"),
        )

src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py:101: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

ch = 'v2'

    def _fake_id(ch: str) -> str:
>       hexch = format(ord(ch) % 16, "x")
                       ^^^^^^^
E       TypeError: ord() expected a character, but string of length 2 found

src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py:15: TypeError
============================================= short test summary info ==============================================
FAILED src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py::test_tier2_transitivity_creates_confirmed_cluster_of_three - TypeError: ord() expected a character, but string of length 2 found
FAILED src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py::test_tier3_bridge_creates_possible_cluster_when_transitivity_disabled - TypeError: ord() expected a character, but string of length 2 found
....FF...........                                                                                            [100%]
===================================================== FAILURES =====================================================
____________________________ test_tier2_transitivity_creates_confirmed_cluster_of_three ____________________________

    def test_tier2_transitivity_creates_confirmed_cluster_of_three():
        p = _fake_id("p")
        e = _fake_id("e")
        t = _fake_id("t")
        f1, f2, f3 = _fake_id("1"), _fake_id("2"), _fake_id("3")
    
        ab = build_duplicate_object(
            policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
            file_a_id=f1, file_b_id=f2, tier=TIER_2,
            video_stream_hash_a=_fake_id("v"), video_stream_hash_b=_fake_id("v"),
            audio_stream_hash_a=_fake_id("a"), audio_stream_hash_b=_fake_id("a"),
        )
        bc = build_duplicate_object(
            policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
            file_a_id=f2, file_b_id=f3, tier=TIER_2,
>           video_stream_hash_a=_fake_id("v2"), video_stream_hash_b=_fake_id("v2"),
                                ^^^^^^^^^^^^^^
            audio_stream_hash_a=_fake_id("a2"), audio_stream_hash_b=_fake_id("a2"),
        )

src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py:66: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

ch = 'v2'

    def _fake_id(ch: str) -> str:
>       hexch = format(ord(ch) % 16, "x")
                       ^^^^^^^
E       TypeError: ord() expected a character, but string of length 2 found

src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py:15: TypeError
______________________ test_tier3_bridge_creates_possible_cluster_when_transitivity_disabled _______________________

    def test_tier3_bridge_creates_possible_cluster_when_transitivity_disabled():
        p = _fake_id("p")
        e = _fake_id("e")
        t = _fake_id("t")
    
        # Two confirmed Tier2 clusters: (1,2) and (3,4), bridged by Tier3 (2,3)
        f1, f2, f3, f4 = _fake_id("1"), _fake_id("2"), _fake_id("3"), _fake_id("4")
    
        c12 = build_duplicate_object(
            policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
            file_a_id=f1, file_b_id=f2, tier=TIER_2,
            video_stream_hash_a=_fake_id("v"), video_stream_hash_b=_fake_id("v"),
            audio_stream_hash_a=_fake_id("a"), audio_stream_hash_b=_fake_id("a"),
        )
        c34 = build_duplicate_object(
            policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
            file_a_id=f3, file_b_id=f4, tier=TIER_2,
>           video_stream_hash_a=_fake_id("v2"), video_stream_hash_b=_fake_id("v2"),
                                ^^^^^^^^^^^^^^
            audio_stream_hash_a=_fake_id("a2"), audio_stream_hash_b=_fake_id("a2"),
        )

src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py:101: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

ch = 'v2'

    def _fake_id(ch: str) -> str:
>       hexch = format(ord(ch) % 16, "x")
                       ^^^^^^^
E       TypeError: ord() expected a character, but string of length 2 found

src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py:15: TypeError
============================================= short test summary info ==============================================
FAILED src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py::test_tier2_transitivity_creates_confirmed_cluster_of_three - TypeError: ord() expected a character, but string of length 2 found
FAILED src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py::test_tier3_bridge_creates_possible_cluster_when_transitivity_disabled - TypeError: ord() expected a character, but string of length 2 found
(1)(deck@steamdeck aletheia-forensis)$ 

I just did the files and tests... I don't care if it is lying.

## Assistant

Perfect — we ignore the editor. The failing thing is real and simple:

### Root cause
Your test helper `_fake_id(ch)` assumes `ch` is a **single character**:

```py

## Source lines 5212–5228 (untyped)

```

But your test passes `"v2"` / `"a2"` (length 2), so `ord()` raises.

This is purely a **test helper bug**, not subsystem logic.

---

## Fix Step 5 tests (full replacement)

Replace the entire file:

**`src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py`**

with this corrected version. It keeps your Option-A style but supports **any string length deterministically**.

```python

## Source lines 5404–5410 (untyped)

```

---

## Re-run Step 5 tests

```bash

## Source lines 5413–5439 (untyped)

```

You should now get green (unless the cluster module has real logic/schema issues — we’ll handle that next if so).

## User

PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel
....                                                                                                         [100%]
.................                                                                                            [100%]
(deck@steamdeck aletheia-forensis)$

## Assistant

✅ Good — Step 5 is green. We continue.

# Step 6 — `CorrectionPlan` (dry-run only) generation

This step implements the **CorrectionPlanSchema:1** builder with **hard enforcement** of the “dry-run only / approval-gated / reversible / non-destructive” constraints.

We will **not** attempt any filesystem mutation. This is *proposal-only*.

---

## What this step adds

### New module
```

## Source lines 5441–5444 (untyped)

```

### New tests
```

## Source lines 5446–5454 (untyped)

```

---

## 1) Add `src/aletheia_forensis/dupe_mislabel/correction_plan.py`

Full file replacement:

```python

## Source lines 5606–5614 (untyped)

```

---

## 2) Add tests: `src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py`

Full file:

```python

## Source lines 5720–5726 (untyped)

```

---

## 3) Run Step 6 tests

```bash

## Source lines 5729–5893 (untyped)

```

---

### If Step 6 passes
We immediately proceed to **Step 7** (exhaustive negative tests + hard-fail cases) and then we’ll be effectively “Subsystem 4b DONE” from an implementation standpoint.

Run the tests and paste the output.

## User

(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel_correction_plan
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel
..F                                                                                                          [100%]
===================================================== FAILURES =====================================================
_________________________________ test_plan_hash_is_deterministic_and_items_sorted _________________________________

    def test_plan_hash_is_deterministic_and_items_sorted():
        p = _fake_id("p")
        e1 = _fake_id("e1")
        e2 = _fake_id("e2")
        t = _fake_id("t")
    
        items = [
            PlanItemInput(
                action_type="MARK_REDUNDANT",
                target_file_id=_fake_id("fileB"),
                duplicate_object_ids=[_fake_id("d2"), _fake_id("d1")],
            ),
            PlanItemInput(
                action_type="PROPOSE_RENAME",
                target_file_id=_fake_id("fileA"),
                proposed_name="Movie (2001) [Theatrical].mkv",
                mislabel_object_ids=[_fake_id("m1")],
            ),
        ]
    
>       a = build_correction_plan(
            policy_snapshot_id=p,
            evidence_snapshot_ids=[e2, e1],  # intentionally unsorted
            toolchain_manifest_id=t,
            plan_items=items,
            reversibility_statement="All actions are reversible by restoring prior names/paths.",
        )

src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py:83: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/dupe_mislabel/correction_plan.py:150: in build_correction_plan
    validate_artifact(obj)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

obj = {'created_timestamp_utc': '2026-02-01T00:38:08Z', 'dry_run_only': True, 'evidence_snapshot_ids': ['blake3:666666666666...77777777777777777777777'], 'plan_hash': 'blake3:4eb995a66721c66048a838be37e7db13592b01f60a5590bdb09746de273b765d', ...}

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
>           raise SchemaValidationError(msg)
E           aletheia_forensis.dupe_mislabel.validate.SchemaValidationError: <root>: 'stop_state' is a required property; plan_items/0/collision_check: 'MUST_CHECK_NO_EXISTING_TARGET_COLLISION' is not of type 'object'; plan_items/0/proposed_path: None is not of type 'string'; plan_items/1/collision_check: 'MUST_CHECK_NO_EXISTING_TARGET_COLLISION' is not of type 'object'; plan_items/1/proposed_name: None is not of type 'string'; plan_items/1/proposed_path: None is not of type 'string'

src/aletheia_forensis/dupe_mislabel/validate.py:66: SchemaValidationError
============================================= short test summary info ==============================================
FAILED src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py::test_plan_hash_is_deterministic_and_items_sorted - aletheia_forensis.dupe_mislabel.validate.SchemaValidationError: <root>: 'stop_state' is a required property; pl...
.....F..............                                                                                         [100%]
===================================================== FAILURES =====================================================
_________________________________ test_plan_hash_is_deterministic_and_items_sorted _________________________________

    def test_plan_hash_is_deterministic_and_items_sorted():
        p = _fake_id("p")
        e1 = _fake_id("e1")
        e2 = _fake_id("e2")
        t = _fake_id("t")
    
        items = [
            PlanItemInput(
                action_type="MARK_REDUNDANT",
                target_file_id=_fake_id("fileB"),
                duplicate_object_ids=[_fake_id("d2"), _fake_id("d1")],
            ),
            PlanItemInput(
                action_type="PROPOSE_RENAME",
                target_file_id=_fake_id("fileA"),
                proposed_name="Movie (2001) [Theatrical].mkv",
                mislabel_object_ids=[_fake_id("m1")],
            ),
        ]
    
>       a = build_correction_plan(
            policy_snapshot_id=p,
            evidence_snapshot_ids=[e2, e1],  # intentionally unsorted
            toolchain_manifest_id=t,
            plan_items=items,
            reversibility_statement="All actions are reversible by restoring prior names/paths.",
        )

src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py:83: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/dupe_mislabel/correction_plan.py:150: in build_correction_plan
    validate_artifact(obj)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

obj = {'created_timestamp_utc': '2026-02-01T00:38:09Z', 'dry_run_only': True, 'evidence_snapshot_ids': ['blake3:666666666666...77777777777777777777777'], 'plan_hash': 'blake3:4eb995a66721c66048a838be37e7db13592b01f60a5590bdb09746de273b765d', ...}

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
>           raise SchemaValidationError(msg)
E           aletheia_forensis.dupe_mislabel.validate.SchemaValidationError: <root>: 'stop_state' is a required property; plan_items/0/collision_check: 'MUST_CHECK_NO_EXISTING_TARGET_COLLISION' is not of type 'object'; plan_items/0/proposed_path: None is not of type 'string'; plan_items/1/collision_check: 'MUST_CHECK_NO_EXISTING_TARGET_COLLISION' is not of type 'object'; plan_items/1/proposed_name: None is not of type 'string'; plan_items/1/proposed_path: None is not of type 'string'

src/aletheia_forensis/dupe_mislabel/validate.py:66: SchemaValidationError
============================================= short test summary info ==============================================
FAILED src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py::test_plan_hash_is_deterministic_and_items_sorted - aletheia_forensis.dupe_mislabel.validate.SchemaValidationError: <root>: 'stop_state' is a required property; pl...
(1)(deck@steamdeck aletheia-forensis)$

## User

by the way, once this step is complete, I want to create a clean hand-off for a 4c chat, including ALL prerequisite needed things like project charter, etc.

## Assistant

Good — this failure is **real**, **useful**, and it tells us exactly what must be fixed.  
We will **not** move on until Step 6 is clean.

---

## Why Step 6 failed (precise, no hand-waving)

The schema is correct.  
The **builder is wrong** in three specific, schema-violating ways:

### ❌ 1. Missing required top-level field: `stop_state`

Your **CorrectionPlanSchema requires** a stop-state (Subsystem-wide invariant).

The builder did **not** include:
```json

## Source lines 5895–5904 (untyped)

```

→ Hard schema failure.

---

### ❌ 2. `collision_check` is the wrong type

Schema requires:
```json

## Source lines 5906–5909 (untyped)

```

Builder emitted:
```json

## Source lines 5911–5918 (untyped)

```

---

### ❌ 3. Optional strings must be OMITTED, not set to `null`

Schema says:
```json

## Source lines 5921–5924 (untyped)

```

Builder emitted:
```json

## Source lines 5927–5948 (untyped)

```

JSON Schema **does not accept `null`** unless explicitly allowed.

---

## Correct behavior (locked-design compliant)

### CorrectionPlan MUST:
- include `stop_state`
- emit **objects**, not strings, for structured fields
- **omit optional fields entirely** when unused

This is not a design change — this is a **schema compliance fix**.

---

## ✅ Fix Step 6 — full replacement (authoritative)

Replace **entire file**:

```

## Source lines 5950–5954 (untyped)

```

with this corrected version:

```python

## Source lines 6088–6094 (untyped)

```

---

## Re-run Step 6 tests

```bash

## Source lines 6097–6282 (untyped)

```

Expected: **all green**.

---

## About your 4c hand-off request (not forgotten)

Once Step 6 is green, I will:

- produce a **clean Subsystem 4c hand-off block**
- include:
  - Project Charter (authoritative)
  - Subsystem 4 design invariants
  - All implementation prerequisites
  - What is complete
  - What is *explicitly* out of scope
  - How to safely continue / review

We will do that **after Step 6 passes**, so the hand-off is clean and truthful.

Run the tests and paste the output — we’re very close to done.

## User

(1)(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel_correction_plan 
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel
..F                                                                                                          [100%]
===================================================== FAILURES =====================================================
_________________________________ test_plan_hash_is_deterministic_and_items_sorted _________________________________

    def test_plan_hash_is_deterministic_and_items_sorted():
        p = _fake_id("p")
        e1 = _fake_id("e1")
        e2 = _fake_id("e2")
        t = _fake_id("t")
    
        items = [
            PlanItemInput(
                action_type="MARK_REDUNDANT",
                target_file_id=_fake_id("fileB"),
                duplicate_object_ids=[_fake_id("d2"), _fake_id("d1")],
            ),
            PlanItemInput(
                action_type="PROPOSE_RENAME",
                target_file_id=_fake_id("fileA"),
                proposed_name="Movie (2001) [Theatrical].mkv",
                mislabel_object_ids=[_fake_id("m1")],
            ),
        ]
    
>       a = build_correction_plan(
            policy_snapshot_id=p,
            evidence_snapshot_ids=[e2, e1],  # intentionally unsorted
            toolchain_manifest_id=t,
            plan_items=items,
            reversibility_statement="All actions are reversible by restoring prior names/paths.",
        )

src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py:83: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/dupe_mislabel/correction_plan.py:132: in build_correction_plan
    validate_artifact(obj)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

obj = {'created_timestamp_utc': '2026-02-01T00:41:17Z', 'dry_run_only': True, 'evidence_snapshot_ids': ['blake3:666666666666...77777777777777777777777'], 'plan_hash': 'blake3:697eea043d7437a89650fe2b414da67c542abea09cb5962a8aeb886c8c0deaef', ...}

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
>           raise SchemaValidationError(msg)
E           aletheia_forensis.dupe_mislabel.validate.SchemaValidationError: plan_items/0/collision_check: Additional properties are not allowed ('type' was unexpected); plan_items/0/collision_check: 'performed' is a required property; plan_items/0/collision_check: 'collision_detected' is a required property; plan_items/0/collision_check: 'details' is a required property; plan_items/0/reversal_recipe: {'type': 'RESTORE_PREVIOUS_PATH_AND_NAME'} is not of type 'string'; plan_items/1/collision_check: Additional properties are not allowed ('type' was unexpected); plan_items/1/collision_check: 'performed' is a required property; plan_items/1/collision_check: 'collision_detected' is a required property; plan_items/1/collision_check: 'details' is a required property; plan_items/1/reversal_recipe: {'type': 'RESTORE_PREVIOUS_PATH_AND_NAME'} is not of type 'string'

src/aletheia_forensis/dupe_mislabel/validate.py:66: SchemaValidationError
============================================= short test summary info ==============================================
FAILED src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py::test_plan_hash_is_deterministic_and_items_sorted - aletheia_forensis.dupe_mislabel.validate.SchemaValidationError: plan_items/0/collision_check: Additional proper...
.....F..............                                                                                         [100%]
===================================================== FAILURES =====================================================
_________________________________ test_plan_hash_is_deterministic_and_items_sorted _________________________________

    def test_plan_hash_is_deterministic_and_items_sorted():
        p = _fake_id("p")
        e1 = _fake_id("e1")
        e2 = _fake_id("e2")
        t = _fake_id("t")
    
        items = [
            PlanItemInput(
                action_type="MARK_REDUNDANT",
                target_file_id=_fake_id("fileB"),
                duplicate_object_ids=[_fake_id("d2"), _fake_id("d1")],
            ),
            PlanItemInput(
                action_type="PROPOSE_RENAME",
                target_file_id=_fake_id("fileA"),
                proposed_name="Movie (2001) [Theatrical].mkv",
                mislabel_object_ids=[_fake_id("m1")],
            ),
        ]
    
>       a = build_correction_plan(
            policy_snapshot_id=p,
            evidence_snapshot_ids=[e2, e1],  # intentionally unsorted
            toolchain_manifest_id=t,
            plan_items=items,
            reversibility_statement="All actions are reversible by restoring prior names/paths.",
        )

src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py:83: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/dupe_mislabel/correction_plan.py:132: in build_correction_plan
    validate_artifact(obj)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

obj = {'created_timestamp_utc': '2026-02-01T00:41:18Z', 'dry_run_only': True, 'evidence_snapshot_ids': ['blake3:666666666666...77777777777777777777777'], 'plan_hash': 'blake3:697eea043d7437a89650fe2b414da67c542abea09cb5962a8aeb886c8c0deaef', ...}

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
>           raise SchemaValidationError(msg)
E           aletheia_forensis.dupe_mislabel.validate.SchemaValidationError: plan_items/0/collision_check: Additional properties are not allowed ('type' was unexpected); plan_items/0/collision_check: 'performed' is a required property; plan_items/0/collision_check: 'collision_detected' is a required property; plan_items/0/collision_check: 'details' is a required property; plan_items/0/reversal_recipe: {'type': 'RESTORE_PREVIOUS_PATH_AND_NAME'} is not of type 'string'; plan_items/1/collision_check: Additional properties are not allowed ('type' was unexpected); plan_items/1/collision_check: 'performed' is a required property; plan_items/1/collision_check: 'collision_detected' is a required property; plan_items/1/collision_check: 'details' is a required property; plan_items/1/reversal_recipe: {'type': 'RESTORE_PREVIOUS_PATH_AND_NAME'} is not of type 'string'

src/aletheia_forensis/dupe_mislabel/validate.py:66: SchemaValidationError
============================================= short test summary info ==============================================
FAILED src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py::test_plan_hash_is_deterministic_and_items_sorted - aletheia_forensis.dupe_mislabel.validate.SchemaValidationError: plan_items/0/collision_check: Additional proper...
(1)(deck@steamdeck aletheia-forensis)$

## Assistant

Good — now we’re down to **pure schema conformance** for Step 6.

Your schema is telling us *exactly* what it wants:

### What the validator says CorrectionPlanSchema:1 requires (per your error)
For each `plan_item`:

- `reversal_recipe` must be a **string** (not an object)
- `collision_check` must be an **object** with **exactly** these required properties:
  - `performed` (required)
  - `collision_detected` (required)
  - `details` (required)
- and **no extra keys** in `collision_check` (so our `"type"` key is illegal)

So we fix the builder to emit exactly that shape.

---

# ✅ Fix Step 6 (schema-compliant) — full replacement

Replace **entire file**:

`src/aletheia_forensis/dupe_mislabel/correction_plan.py`

with this version:

```python

## Source lines 6440–6451 (untyped)

```

### Note (important determinism detail)
Your schema requires `created_timestamp_utc`. That timestamp is inherently non-deterministic, so **plan_hash must be computed without it** (same principle you’ve already used elsewhere). The code above explicitly excludes it when hashing.

This is not a design change — it preserves the determinism envelope.

---

## Re-run Step 6 tests

```bash

## Source lines 6454–6482 (untyped)

```

If these go green, Step 6 is complete and we’ll immediately draft your **4c hand-off block** exactly as requested.

## User

(1)(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel_correction_plan 
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel
...                                                                                                          [100%]
....................                                                                                         [100%]
(deck@steamdeck aletheia-forensis)$

## Assistant

✅ Step 6 is complete and green.

You now have:
- Step 4 (MislabelObject) ✅
- Step 5 (DuplicateCluster) ✅
- Step 6 (CorrectionPlan, dry-run only) ✅
…and `PYTHONPATH=src ... -k dupe_mislabel` is fully passing.

Per your request, here is a **clean hand-off block** to start **Subsystem 4c** (implementation continuation / wrap-up / integration). It includes **all prerequisites** and the **authoritative Project Charter**.

---

# ✅ Subsystem 4c Handoff Block (copy/paste)

```text

## Unmatched marker through end of source (6613–6621)

```

---

## What I’ll do next (since you asked me to keep going)
Now that Step 6 is green, the remaining work to “finish Subsystem 4 implementation” is primarily **Step 7: exhaustive negative/invariant tests** + a small integration test that composes the artifacts end-to-end.

If you want, I can proceed immediately in this chat with Step 7 (tests only, no new design), and when Step 7 is green we’ll be at a clean “Subsystem 4 implementation done” point.
