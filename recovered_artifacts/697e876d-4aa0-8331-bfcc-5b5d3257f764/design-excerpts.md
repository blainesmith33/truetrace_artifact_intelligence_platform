# Historical design excerpts — 4b

Source: `TrueTrace/4b. Duplicate & Mislabel Detection_697e876d-4aa0-8331-bfcc-5b5d3257f764.md`

Source blob: `835b6fe2fd768cbc7b3e746084c5fd2884f67a84`

Exact line slices; boundaries are recovery selections, not authoritative document boundaries. Original wording retained.


## Recovery selection: opening-context (lines 1–180)

# 4b. Duplicate & Mislabel Detection

- Conversation ID: `697e876d-4aa0-8331-bfcc-5b5d3257f764`
- Exported: 2026-12-14T23:09:49.508Z
- Scope: human-visible user/assistant messages on the active conversation branch
- Raw source: matching .raw.json archive containing the complete ChatGPT conversation endpoint response

---

## User

🔒 SUBSYSTEM 4b — DUPLICATE & MISLABEL DETECTION (IMPLEMENTATION)

PROJECT: Aletheia Forensis
SYSTEM: Movie Library Quality Control & Archive System

CHAT ROLE
IMPLEMENTATION ONLY — DESIGN IS FROZEN

This chat is a direct hand-off from Subsystem 4 — Design / Specification (Chat 4).
All design decisions are final and authoritative.
This chat exists only to implement the locked design in code.

PROJECT CHARTER (AUTHORITATIVE)

PURPOSE

This project defines and enforces truth, quality, and correctness for a
personal movie library.

Its purpose is to:

determine what each video file actually contains,

detect and explain errors (mislabels, duplicates, inferior versions),

rank versions by objective playback quality,

produce trusted, reviewable outputs, including a complete movie archive
list (catalog) derived after truth and quality are established.

The system is designed to analyze, explain, and propose — never to silently act.

PRIMARY OBJECTIVES (PRIORITY ORDER)

Establish truth

Enforce correctness

Assess quality

Protect data

Produce trusted outputs

CORE PRINCIPLES (NON-NEGOTIABLE)

Determinism

Evidence over assumption

Safety by design

Human authority

When unsure, the system MUST stop.
Silence or refusal is always preferable to being wrong.

AUTHORITATIVE DESIGN SOURCE

Subsystem 4 — Design / Specification (Chat 4)
Status: COMPLETE and LOCKED

The following artifacts and rules are defined there and MUST be implemented exactly:

Artifacts (v1.0)

DuplicateObject

MislabelObject

DuplicateCluster

CorrectionPlan (dry-run only)

Core Concepts

Tier 1 / Tier 2 / Tier 3 duplicate logic

Requirements accounting (satisfied / missing / failed)

IdentityScopeKey derivation and gating

Deterministic clustering with explicit transitivity rules

Claimed vs resolved identity comparison for mislabels

Deterministic, approval-gated correction plans

IMPLEMENTATION CONSTRAINTS (ABSOLUTE)

❌ NO design changes

❌ NO reinterpretation or “clarification”

❌ NO heuristic invention

❌ NO best-effort or fallback logic

If a true design ambiguity or contradiction is discovered:

STOP implementation immediately

Return to Subsystem 4 Design (Chat 4)

Apply an explicit amendment

Resume implementation only after re-lock

GOVERNANCE REQUIREMENTS (MUST BE ENFORCED)

EvidenceObjects + EvidenceSnapshots are authoritative

PolicySnapshot binding is mandatory

ToolchainManifest binding is mandatory

Schema version enforcement is strict (unknown ⇒ hard-fail)

Stop-state algebra must be respected

Descriptive data (filenames, paths, metadata) is never authoritative

Advisory outputs are non-authoritative

Determinism envelope must be preserved

NON-GOALS (DO NOT IMPLEMENT)

Identity resolution (Subsystem 2)

Quality ranking (Subsystem 3)

Filesystem mutation

Media modification

Auto-correction

IMPLEMENTATION ORDER (RECOMMENDED)

Schema definitions + validators

Deterministic canonicalization + ID derivation

DuplicateObject logic (Tier 1 / 2 / 3)

IdentityScopeKey handling

MislabelObject logic

DuplicateCluster construction

CorrectionPlan generation (dry-run only)

Exhaustive negative tests

READY STATE

Subsystems 1, 2, 3 are complete and trusted

Subsystem 4 design is locked

This chat begins pure implementation

Proceed with code.

THIS IS SUBSYSTEM 4, CHAT 4b. please acknowledge you know what I'm saying

## Assistant

## Recovery selection: four-schema-contracts (lines 627–1175)

### Step 1 — Add **Schema definitions + strict validators** (v1.0)

Below is a **drop-in file set** implementing the locked v1.0 schemas for:

- `DuplicateObjectSchema:1`
- `MislabelObjectSchema:1`
- `DuplicateClusterSchema:1`
- `CorrectionPlanSchema:1`

It also includes a **strict validator module** that:
- hard-fails unknown schema versions
- enforces JSON Schema validation
- enforces the locked “forbidden operations MUST hard-fail” rule for `CorrectionPlan`

> **Placement**: I’m choosing a new package `aletheia_forensis/dupe_mislabel/` because Subsystems 1–3 already use top-level packages (`evidence/`, `identity/`, `quality/`). This is a code organization choice only; it does not change any design rules.

---

## 1) Create directories

```
src/aletheia_forensis/dupe_mislabel/
src/aletheia_forensis/dupe_mislabel/schemas/
```

---

## 2) Add: `src/aletheia_forensis/dupe_mislabel/__init__.py`

```python
"""
Subsystem 4 — Duplicate & Mislabel Detection (implementation)

Design is locked. This package implements schema + validation first.
"""
```

---

## 3) Add schemas (JSON Schema Draft 7)

### A) `src/aletheia_forensis/dupe_mislabel/schemas/duplicate_object.schema.json`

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

---

### B) `src/aletheia_forensis/dupe_mislabel/schemas/mislabel_object.schema.json`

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

---

### C) `src/aletheia_forensis/dupe_mislabel/schemas/duplicate_cluster.schema.json`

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

---

### D) `src/aletheia_forensis/dupe_mislabel/schemas/correction_plan.schema.json`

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

---

## 4) Add the strict validator module

### `src/aletheia_forensis/dupe_mislabel/validate.py`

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



## Recovery selection: canonicalization-and-validation-tests (lines 1471–1630)

## 0) One quick fix before testing (important)
In the `validate.py` I gave you earlier, I accidentally used a weird loader line:

```py
schema = jsonschema.Draft7Validator.META_SCHEMA and __import__("json").loads(data)
```

Replace it with the normal thing:

```py
import json
schema = json.loads(data)
```

If you already did something sane, ignore this. But if you copied that exact line, fix it now, or schema tests will be flaky/confusing.

---

## 1) Add tests for Step 2 (canonical + ids)

Create:

### `src/aletheia_forensis/tests/test_dupe_mislabel_canonical.py`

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

### `src/aletheia_forensis/tests/test_dupe_mislabel_ids.py`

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

That’s enough to prove Step 2’s determinism primitives.

---

## 2) Add tests for Step 1 validator plumbing (schema version strictness)

Create:

### `src/aletheia_forensis/tests/test_dupe_mislabel_validate_strict.py`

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

That test proves:
- missing `schema_version` hard-fails
- unknown schema version hard-fails
- schema loads correctly from package resources

---

## 3) Run the tests (exact commands)

From your repo root (the same place you run other subsystem tests):

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q
```

If you want to run only these tests:

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel
```

If it fails with “module not found” for your new schema package, it’s usually one of:
- missing `__init__.py` in `dupe_mislabel/schemas/`
- schema files not actually present (or wrong filename)
- you didn’t add the schemas package to resources loading correctly


## Recovery selection: identifier-fixture-correction (lines 1903–1955)

## Fix: change `_fake_id()` in the test to use hex characters only

Update this helper in `test_dupe_mislabel_validate_strict.py`:

```python
def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]
```

to **either** of these safe versions:

### Option A (simple, deterministic mapping)
```python
def _fake_id(ch: str) -> str:
    # Map any input to a valid hex nibble deterministically.
    hexch = format(ord(ch) % 16, "x")  # 0-9a-f
    return "blake3:" + (hexch * 64)
```

### Option B (explicitly supply hex chars in calls)
Keep `_fake_id()` as-is, but change calls to only use hex:

```python
"policy_snapshot_id": _fake_id("a"),
"toolchain_manifest_id": _fake_id("b"),
```

…and avoid `"p"`/`"t"` etc.

**I recommend Option A** because it prevents this class of mistake in future tests.

---

## Re-run the focused tests

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel
```

You should now see all passing.

---

## One more thing (small but important)
Your failure message confirms schema validation is functioning and strict. ✅  
Once the tests pass, **Step 2 is complete**.

Reply with the new `pytest -q -k dupe_mislabel` output, and we move to **Step 3: DuplicateObject builder scaffolding** (still one step at a time).

## User

option a, you give me a full replacement, since you gave me the file to begin with


## Recovery selection: identity-scope-mandate (lines 2572–2620)

## Step 4 — Implement IdentityScopeKey module + MislabelObject builder

This step adds:
- a dedicated `identity_scope.py` module implementing the **locked IdentityScopeKey derivation + validity** rules (shared by Tier 3 + later clustering/quality gating)
- a deterministic `MislabelObject` builder enforcing all locked rules:
  - `identity_stop_state != RESOLVED` ⇒ `UNKNOWN`
  - `parse_confidence != HIGH` ⇒ `UNKNOWN`
  - `MISLABEL` only on **affirmative contradiction**
  - `NOT_MISLABEL` only on **exact match**
  - otherwise `UNKNOWN`
- strict schema validation before return
- tests proving each rule and ID determinism

### Files added in this step

```
src/aletheia_forensis/dupe_mislabel/
  identity_scope.py
  mislabel_object.py
src/aletheia_forensis/tests/
  test_dupe_mislabel_mislabel_object.py
```

---

# 1) Add `src/aletheia_forensis/dupe_mislabel/identity_scope.py`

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


## Recovery selection: identity-scope-and-mislabel-replacements (lines 2959–3150)

## 1) `identity_scope.py` — full replacement

**Path:** `src/aletheia_forensis/dupe_mislabel/identity_scope.py`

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

---

## 2) `mislabel_object.py` — full implementation (minimal resolved view)

**Path:** `src/aletheia_forensis/dupe_mislabel/mislabel_object.py`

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


## Recovery selection: mislabel-tests (lines 3407–3565)

## Step 4 deliverable B — Tests for MislabelObject

**Path:** `src/aletheia_forensis/tests/test_dupe_mislabel_mislabel_object.py`

```python
from aletheia_forensis.dupe_mislabel.mislabel_object import (
    ResolvedIdentityView,
    build_mislabel_object,
)

STOP_RESOLVED = "RESOLVED"


def _fake_id(ch: str) -> str:
    hexch = format(ord(ch) % 16, "x")
    return "blake3:" + (hexch * 64)


def test_unresolved_identity_forces_unknown():
    obj = build_mislabel_object(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=_fake_id("t"),
        file_id=_fake_id("f"),
        claimed_title="Movie",
        claimed_year=2001,
        claimed_cut_descriptor="Theatrical",
        claim_source="FILENAME",
        parse_confidence="HIGH",
        identity_object_id=_fake_id("i"),
        identity_stop_state="UNKNOWN",
        resolved=None,
        policy_lineage_compatible=True,
    )
    assert obj["state"] == "UNKNOWN"
    assert obj["confidence"] == "NONE"
    assert obj["stop_state"] == "UNKNOWN"


def test_parse_confidence_not_high_forces_unknown():
    obj = build_mislabel_object(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=_fake_id("t"),
        file_id=_fake_id("f"),
        claimed_title="Movie",
        claimed_year=2001,
        claimed_cut_descriptor="Theatrical",
        claim_source="FILENAME",
        parse_confidence="MEDIUM",
        identity_object_id=_fake_id("i"),
        identity_stop_state=STOP_RESOLVED,
        resolved=ResolvedIdentityView(
            resolved_title="Movie",
            resolved_year=2001,
            resolved_cut_descriptor="Theatrical",
            cut_descriptor_id=_fake_id("c"),
        ),
        policy_lineage_compatible=True,
    )
    assert obj["state"] == "UNKNOWN"
    assert obj["confidence"] == "NONE"
    assert obj["stop_state"] == "UNKNOWN"


def test_exact_match_yields_not_mislabel():
    obj = build_mislabel_object(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=_fake_id("t"),
        file_id=_fake_id("f"),
        claimed_title="Movie",
        claimed_year=2001,
        claimed_cut_descriptor="Theatrical",
        claim_source="FILENAME",
        parse_confidence="HIGH",
        identity_object_id=_fake_id("i"),
        identity_stop_state=STOP_RESOLVED,
        resolved=ResolvedIdentityView(
            resolved_title="Movie",
            resolved_year=2001,
            resolved_cut_descriptor="Theatrical",
            cut_descriptor_id=_fake_id("c"),
        ),
        policy_lineage_compatible=True,
    )
    assert obj["state"] == "NOT_MISLABEL"
    assert obj["confidence"] == "HIGH"
    assert obj["stop_state"] == "RESOLVED"


def test_affirmative_contradiction_yields_mislabel():
    obj = build_mislabel_object(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=_fake_id("t"),
        file_id=_fake_id("f"),
        claimed_title="Wrong Movie",
        claimed_year=2001,
        claimed_cut_descriptor="Theatrical",
        claim_source="FILENAME",
        parse_confidence="HIGH",
        identity_object_id=_fake_id("i"),
        identity_stop_state=STOP_RESOLVED,
        resolved=ResolvedIdentityView(
            resolved_title="Movie",
            resolved_year=2001,
            resolved_cut_descriptor="Theatrical",
            cut_descriptor_id=_fake_id("c"),
        ),
        policy_lineage_compatible=True,
    )
    assert obj["state"] == "MISLABEL"
    assert obj["confidence"] == "HIGH"
    assert obj["stop_state"] == "RESOLVED"


def test_not_exact_and_not_contradiction_yields_unknown():
    # Claimed values are incomplete: not exact match; also no affirmative contradiction.
    obj = build_mislabel_object(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=_fake_id("t"),
        file_id=_fake_id("f"),
        claimed_title="Movie",
        claimed_year=None,  # incomplete
        claimed_cut_descriptor=None,  # incomplete
        claim_source="FILENAME",
        parse_confidence="HIGH",
        identity_object_id=_fake_id("i"),
        identity_stop_state=STOP_RESOLVED,
        resolved=ResolvedIdentityView(
            resolved_title="Movie",
            resolved_year=2001,
            resolved_cut_descriptor="Theatrical",
            cut_descriptor_id=_fake_id("c"),
        ),
        policy_lineage_compatible=True,
    )
    assert obj["state"] == "UNKNOWN"
    assert obj["confidence"] == "NONE"
    assert obj["stop_state"] == "UNKNOWN"
```

---

## Run Step 4 tests

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel_mislabel_object
```

Then the full Subsystem 4 test subset:

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel
```

---

## Recovery selection: schema-packaging-and-clustering (lines 4272–4350)

## Fix Step 4 (and schema loading) — add the missing file

Create:

**`src/aletheia_forensis/dupe_mislabel/schemas/__init__.py`**

Contents can be empty, but I recommend this minimal header:

```python
"""
Subsystem 4 schema package (required for importlib.resources).
"""
```

Why this matters:
- `importlib.resources.files("aletheia_forensis.dupe_mislabel.schemas")` expects `schemas` to be an **importable package**.
- Without `__init__.py`, Pylance often can’t resolve the package, and resource-loading can be brittle depending on environment.

---

## Verify (authoritative)

Run:

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel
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
src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py
src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py
```

---


## Recovery selection: cluster-test-replacement (lines 5220–5427)

## Fix Step 5 tests (full replacement)

Replace the entire file:

**`src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py`**

with this corrected version. It keeps your Option-A style but supports **any string length deterministically**.

```python
from aletheia_forensis.dupe_mislabel.duplicate_object import (
    TIER_1,
    TIER_2,
    TIER_3,
    Tier3Inputs,
    build_duplicate_object,
)
from aletheia_forensis.dupe_mislabel.duplicate_cluster import (
    ClusterBuildPolicy,
    build_duplicate_clusters,
)


def _fake_id(s: str) -> str:
    # Deterministically map ANY string to a valid hex nibble (0-9a-f).
    # Using sum of codepoints keeps it stable and avoids ord() length issues.
    total = sum(ord(c) for c in s) % 16
    hexch = format(total, "x")
    return "blake3:" + (hexch * 64)


def test_tier1_transitivity_creates_confirmed_cluster_of_three():
    p = _fake_id("p")
    e = _fake_id("e")
    t = _fake_id("t")
    f1, f2, f3 = _fake_id("1"), _fake_id("2"), _fake_id("3")

    ab = build_duplicate_object(
        policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
        file_a_id=f1, file_b_id=f2, tier=TIER_1,
        file_hash_a=_fake_id("h"), file_hash_b=_fake_id("h"),
    )
    bc = build_duplicate_object(
        policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
        file_a_id=f2, file_b_id=f3, tier=TIER_1,
        file_hash_a=_fake_id("x"), file_hash_b=_fake_id("x"),
    )

    clusters = build_duplicate_clusters(
        policy_snapshot_id=p,
        evidence_snapshot_id=e,
        toolchain_manifest_id=t,
        duplicate_objects=[ab, bc],
        policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
    )

    confirmed = [c for c in clusters if c["cluster_state"] == "DUPLICATE_CLUSTER_CONFIRMED"]
    assert len(confirmed) == 1
    assert confirmed[0]["files"] == sorted([f1, f2, f3])
    assert confirmed[0]["basis"] == "TIER_1_ALL"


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
        video_stream_hash_a=_fake_id("v2"), video_stream_hash_b=_fake_id("v2"),
        audio_stream_hash_a=_fake_id("a2"), audio_stream_hash_b=_fake_id("a2"),
    )

    clusters = build_duplicate_clusters(
        policy_snapshot_id=p,
        evidence_snapshot_id=e,
        toolchain_manifest_id=t,
        duplicate_objects=[ab, bc],
        policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
    )

    confirmed = [c for c in clusters if c["cluster_state"] == "DUPLICATE_CLUSTER_CONFIRMED"]
    assert len(confirmed) == 1
    assert confirmed[0]["files"] == sorted([f1, f2, f3])
    assert confirmed[0]["basis"] == "TIER_2_ALL"


def test_tier3_bridge_creates_possible_cluster_when_transitivity_disabled():
    p = _fake_id("p")
    e = _fake_id("e")
    t = _fake_id("t")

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
        video_stream_hash_a=_fake_id("v2"), video_stream_hash_b=_fake_id("v2"),
        audio_stream_hash_a=_fake_id("a2"), audio_stream_hash_b=_fake_id("a2"),
    )

    bridge = build_duplicate_object(
        policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
        file_a_id=f2, file_b_id=f3, tier=TIER_3,
        tier3=Tier3Inputs(
            identity_resolved_both=True,
            same_canonical_identity=True,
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

    clusters = build_duplicate_clusters(
        policy_snapshot_id=p,
        evidence_snapshot_id=e,
        toolchain_manifest_id=t,
        duplicate_objects=[c12, c34, bridge],
        policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
    )

    possible = [c for c in clusters if c["cluster_state"] == "DUPLICATE_CLUSTER_POSSIBLE"]
    assert len(possible) >= 1

    target_files = sorted([f1, f2, f3, f4])
    hit = [c for c in possible if c["files"] == target_files]
    assert hit, "expected a POSSIBLE bridge cluster over (1,2,3,4)"
    assert hit[0]["basis"] == "TIER_3_SUPPORTED"


def test_contradiction_not_duplicate_edge_forces_unknown_cluster():
    p = _fake_id("p")
    e = _fake_id("e")
    t = _fake_id("t")
    f1, f2, f3 = _fake_id("1"), _fake_id("2"), _fake_id("3")

    ab = build_duplicate_object(
        policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
        file_a_id=f1, file_b_id=f2, tier=TIER_1,
        file_hash_a=_fake_id("h"), file_hash_b=_fake_id("h"),
    )
    bc = build_duplicate_object(
        policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
        file_a_id=f2, file_b_id=f3, tier=TIER_1,
        file_hash_a=_fake_id("x"), file_hash_b=_fake_id("x"),
    )
    ac_not = build_duplicate_object(
        policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
        file_a_id=f1, file_b_id=f3, tier=TIER_1,
        file_hash_a=_fake_id("1"), file_hash_b=_fake_id("2"),
    )
    assert ac_not["state"] == "NOT_DUPLICATE"

    clusters = build_duplicate_clusters(
        policy_snapshot_id=p,
        evidence_snapshot_id=e,
        toolchain_manifest_id=t,
        duplicate_objects=[ab, bc, ac_not],
        policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
    )

    hit = [c for c in clusters if c["files"] == sorted([f1, f2, f3])]
    assert hit, "expected a cluster for (1,2,3)"
    assert hit[0]["cluster_state"] == "UNKNOWN"
    assert hit[0]["stop_state"] == "UNKNOWN"
    assert hit[0]["confidence"] == "NONE"
```

---

## Re-run Step 5 tests

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel_duplicate_cluster
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel
```

You should now get green (unless the cluster module has real logic/schema issues — we’ll handle that next if so).

## User

PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel
....                                                                                                         [100%]
.................                                                                                            [100%]
(deck@steamdeck aletheia-forensis)$

## Assistant

✅ Good — Step 5 is green. We continue.


## Recovery selection: correction-plan-mandate (lines 5428–5450)

# Step 6 — `CorrectionPlan` (dry-run only) generation

This step implements the **CorrectionPlanSchema:1** builder with **hard enforcement** of the “dry-run only / approval-gated / reversible / non-destructive” constraints.

We will **not** attempt any filesystem mutation. This is *proposal-only*.

---

## What this step adds

### New module
```
src/aletheia_forensis/dupe_mislabel/correction_plan.py
```

### New tests
```
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py
```

---

## 1) Add `src/aletheia_forensis/dupe_mislabel/correction_plan.py`

## Recovery selection: schema-compliant-plan-replacement (lines 6260–6480)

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
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Sequence

from .ids import blake3_id_from_obj
from .validate import validate_artifact


ACTION_PROPOSE_RENAME = "PROPOSE_RENAME"
ACTION_PROPOSE_MOVE = "PROPOSE_MOVE"
ACTION_MARK_REDUNDANT = "MARK_REDUNDANT"
ACTION_GROUP_UNDER_CANONICAL = "GROUP_UNDER_CANONICAL"

_ALLOWED_ACTIONS = {
    ACTION_PROPOSE_RENAME,
    ACTION_PROPOSE_MOVE,
    ACTION_MARK_REDUNDANT,
    ACTION_GROUP_UNDER_CANONICAL,
}

_FORBIDDEN_ACTIONS = {
    "DELETE",
    "OVERWRITE",
    "TRANSCODE",
    "REMUX",
    "MUTATE_METADATA",
}

STOP_STATE_RESOLVED = "RESOLVED"


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


@dataclass(frozen=True)
class PlanItemInput:
    action_type: str
    target_file_id: str
    proposed_path: Optional[str] = None
    proposed_name: Optional[str] = None
    duplicate_object_ids: Optional[Sequence[str]] = None
    mislabel_object_ids: Optional[Sequence[str]] = None
    evidence_ids: Optional[Sequence[str]] = None
    preconditions: Optional[Sequence[str]] = None

    # Schema wants reversal_recipe as a string
    reversal_recipe: str = "REVERSE_BY_RESTORING_PREVIOUS_PATH_AND_NAME"


class CorrectionPlanError(ValueError):
    pass


def build_correction_plan(
    *,
    policy_snapshot_id: str,
    evidence_snapshot_ids: Sequence[str],
    toolchain_manifest_id: str,
    plan_items: Sequence[PlanItemInput],
    reversibility_statement: str,
    dry_run_only: bool = True,
    requires_subsystem5_approval: bool = True,
) -> Dict[str, Any]:
    """
    LOCKED enforcement:
    - dry_run_only MUST be true (hard-fail if false)
    - requires_subsystem5_approval MUST be true (hard-fail if false)
    - Forbidden operations MUST hard-fail
    - Deterministic plan_hash from canonical content
    """

    if dry_run_only is not True:
        raise CorrectionPlanError("Violation: dry_run_only must be true")
    if requires_subsystem5_approval is not True:
        raise CorrectionPlanError("Violation: requires_subsystem5_approval must be true")
    if not reversibility_statement:
        raise CorrectionPlanError("Missing reversibility_statement")

    built_items: List[Dict[str, Any]] = []

    for pi in plan_items:
        if pi.action_type in _FORBIDDEN_ACTIONS:
            raise CorrectionPlanError(f"Forbidden action_type: {pi.action_type}")
        if pi.action_type not in _ALLOWED_ACTIONS:
            raise CorrectionPlanError(f"Unsupported action_type: {pi.action_type}")

        if pi.action_type in (ACTION_PROPOSE_RENAME, ACTION_PROPOSE_MOVE):
            if (pi.proposed_path is None) and (pi.proposed_name is None):
                raise CorrectionPlanError(
                    f"{pi.action_type} requires proposed_path and/or proposed_name"
                )

        item_core: Dict[str, Any] = {
            "action_type": pi.action_type,
            "target_file_id": pi.target_file_id,
            "justification": {
                "duplicate_object_ids": sorted(set(pi.duplicate_object_ids or [])),
                "mislabel_object_ids": sorted(set(pi.mislabel_object_ids or [])),
                "evidence_ids": sorted(set(pi.evidence_ids or [])),
            },
            "preconditions": list(pi.preconditions or []),

            # Schema requires reversal_recipe as a string
            "reversal_recipe": pi.reversal_recipe,

            # Schema requires collision_check object with performed/collision_detected/details
            # For this subsystem: we DO NOT touch filesystem, so checks are "not performed".
            "collision_check": {
                "performed": False,
                "collision_detected": False,
                "details": "NOT_PERFORMED_DRY_RUN_ONLY",
            },
        }

        # Omit optional fields entirely when not present (schema does not allow null)
        if pi.proposed_path is not None:
            item_core["proposed_path"] = pi.proposed_path
        if pi.proposed_name is not None:
            item_core["proposed_name"] = pi.proposed_name

        item_id = blake3_id_from_obj(item_core)
        item = dict(item_core)
        item["item_id"] = item_id
        built_items.append(item)

    built_items.sort(key=lambda x: x["item_id"])

    core_for_hash: Dict[str, Any] = {
        "schema_version": "CorrectionPlanSchema:1",
        "policy_snapshot_id": policy_snapshot_id,
        "evidence_snapshot_ids": sorted(set(evidence_snapshot_ids)),
        "toolchain_manifest_id": toolchain_manifest_id,
        "created_timestamp_utc": _now_utc_iso(),
        "dry_run_only": True,
        "requires_subsystem5_approval": True,
        "reversibility_statement": reversibility_statement,
        "plan_items": built_items,
        "stop_state": STOP_STATE_RESOLVED,
    }

    # Deterministic IDs from canonical core (minus timestamp — but timestamp is inside core now).
    # We must keep determinism: therefore plan_hash must NOT depend on created_timestamp_utc.
    # We compute the hash from a timestamp-free canonical object.
    core_for_hash_id = dict(core_for_hash)
    core_for_hash_id.pop("created_timestamp_utc", None)

    plan_hash = blake3_id_from_obj(core_for_hash_id)

    obj = dict(core_for_hash)
    obj["plan_hash"] = plan_hash
    obj["plan_id"] = plan_hash

    validate_artifact(obj)
    return obj
```

### Note (important determinism detail)
Your schema requires `created_timestamp_utc`. That timestamp is inherently non-deterministic, so **plan_hash must be computed without it** (same principle you’ve already used elsewhere). The code above explicitly excludes it when hashing.

This is not a design change — it preserves the determinism envelope.

---

## Re-run Step 6 tests

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel_correction_plan
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel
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

## Recovery selection: handoff (lines 6480–6621)

# ✅ Subsystem 4c Handoff Block (copy/paste)

```text
🔒 SUBSYSTEM 4c — DUPLICATE & MISLABEL DETECTION (IMPLEMENTATION CONTINUATION)

PROJECT: Aletheia Forensis
SYSTEM: Movie Library Quality Control & Archive System

CHAT ROLE
IMPLEMENTATION ONLY — DESIGN IS FROZEN

This chat is a direct continuation of Subsystem 4 implementation.
Design authority remains Subsystem 4 — Design / Specification (Chat 4), COMPLETE and LOCKED.
No design changes are permitted in this chat unless explicitly amended in Chat 4 and re-locked.

────────────────────────────────────────
PROJECT CHARTER (AUTHORITATIVE)
────────────────────────────────────────

PURPOSE

This project defines and enforces truth, quality, and correctness for a
personal movie library.

Its purpose is to:

determine what each video file actually contains,

detect and explain errors (mislabels, duplicates, inferior versions),

rank versions by objective playback quality,

produce trusted, reviewable outputs, including a complete movie archive
list (catalog) derived after truth and quality are established.

The system is designed to analyze, explain, and propose — never to silently act.

PRIMARY OBJECTIVES (PRIORITY ORDER)

Establish truth
Enforce correctness
Assess quality
Protect data
Produce trusted outputs

CORE PRINCIPLES (NON-NEGOTIABLE)

Determinism
Evidence over assumption
Safety by design
Human authority

When unsure, the system MUST stop.
Silence or refusal is always preferable to being wrong.

────────────────────────────────────────
AUTHORITATIVE DESIGN SOURCE
────────────────────────────────────────

Subsystem 4 — Design / Specification (Chat 4)
Status: COMPLETE and LOCKED

Artifacts (v1.0) defined there and implemented here:
- DuplicateObject
- MislabelObject
- DuplicateCluster
- CorrectionPlan (dry-run only)

Core Concepts enforced:
- Tier 1 / Tier 2 / Tier 3 duplicate logic
- Requirements accounting (satisfied / missing / failed)
- IdentityScopeKey derivation and gating
- Deterministic clustering with explicit transitivity rules
- Claimed vs resolved identity comparison for mislabels
- Deterministic, approval-gated correction plans

────────────────────────────────────────
GOVERNANCE REQUIREMENTS (MUST BE ENFORCED)
────────────────────────────────────────

- EvidenceObjects + EvidenceSnapshots are authoritative
- PolicySnapshot binding is mandatory
- ToolchainManifest binding is mandatory
- Schema version enforcement is strict (unknown ⇒ hard-fail)
- Stop-state algebra must be respected:
  RESOLVED, UNKNOWN, UNKNOWN_PENDING, BLOCKED_HUMAN, CONFLICT,
  HALT_CONFLICT, HALT_STRUCTURAL
- Descriptive data (filenames, paths, metadata) is never authoritative
- Advisory outputs are non-authoritative
- Determinism envelope must be preserved

────────────────────────────────────────
IMPLEMENTATION STATUS (AS OF START OF 4c)
────────────────────────────────────────

Subsystem 4b implementation completed these steps and tests are GREEN:

Step 4 — MislabelObject (minimal resolved identity view; strict rules)
- src/aletheia_forensis/dupe_mislabel/mislabel_object.py
- src/aletheia_forensis/tests/test_dupe_mislabel_mislabel_object.py

Step 5 — DuplicateCluster deterministic construction (locked transitivity + conflicts)
- src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py
- src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py

Step 6 — CorrectionPlan builder (dry-run only; approval-gated; schema-accurate)
- src/aletheia_forensis/dupe_mislabel/correction_plan.py
- src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py

Schema/resource packaging prerequisite fixed:
- src/aletheia_forensis/dupe_mislabel/schemas/__init__.py (required for importlib.resources)

Verification command (authoritative):
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel

────────────────────────────────────────
READY STATE FOR 4c
────────────────────────────────────────

Subsystems 1, 2, 3 are complete and trusted.
Subsystem 4 design is locked.
Subsystem 4b implementation is passing tests.
Subsystem 4c should proceed with remaining implementation tasks ONLY.

Recommended remaining tasks for 4c:
- Add exhaustive negative tests (schema hard-fails, forbidden ops hard-fails, missing requirements => UNKNOWN)
- Add integration-level tests that compose:
  DuplicateObject → DuplicateCluster → CorrectionPlan (dry-run only)
- Ensure all new artifacts bind:
  policy_snapshot_id, evidence_snapshot_id(s), toolchain_manifest_id
- Ensure stop_state algebra is emitted for each output and validated.

Proceed with Subsystem 4c implementation.
```

---

## What I’ll do next (since you asked me to keep going)
Now that Step 6 is green, the remaining work to “finish Subsystem 4 implementation” is primarily **Step 7: exhaustive negative/invariant tests** + a small integration test that composes the artifacts end-to-end.

If you want, I can proceed immediately in this chat with Step 7 (tests only, no new design), and when Step 7 is green we’ll be at a clean “Subsystem 4 implementation done” point.

