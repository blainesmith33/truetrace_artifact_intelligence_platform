# 2b — User source and historical evidence

## 87250764-c4f1-426b-a55d-8103039de15d

````text
Aletheia Forensis
Reel Forensics System

SUBSYSTEM 2 — Identity Resolution & Cut Logic
IMPLEMENTATION CHAT (2b)

STATUS:
- Subsystem 1 complete
- Subsystem 2 specification fully locked
- All governance addendums enforced
- IdentityObject and CutDescriptor JSON Schemas implemented
- Schema validation tests passing
- Tooling environment aligned (.venv + PYTHONPATH=src)

SCOPE OF THIS CHAT:
- Code implementation ONLY
- No changes to governance, policy, or subsystem contracts
- No new schema fields unless explicitly required by implementation bugs
- Deterministic, test-driven implementation

NEXT STEP:
- Implement deterministic identity ID derivation utilities
  (identity/ids.py + tests)

PROJECT CHARTER (AUTHORITATIVE – DO NOT MODIFY) 🎬
Purpose

Aletheia Forensis defines and enforces truth, quality, and correctness for a personal movie library. Its purpose is to:

determine what each video file actually contains

detect and explain errors (mislabels, duplicates, inferior versions)

rank versions by objective playback quality

produce trusted, reviewable outputs, including a complete movie archive list

The system analyzes, explains, and proposes — it never silently acts.

Primary Objectives (priority order)
Establish truth

What movie does each file represent?

Is it mislabeled?

Is it duplicate content?

Enforce correctness

Duplicate content under different names is always an error

Mislabeling must be identified and explained

Assess quality

Quality is objective, explainable, and evidence-based

Visual quality dominates, audio second

Protect data

Read-only by default

No destructive actions without explicit human approval

All actions reversible

Produce trusted outputs

QC reports

Proposed correction plans (dry-run)

Canonical movie archive list

Core Principles (non-negotiable)

Determinism

Evidence over assumption

Safety by design

Human authority

Silence/refusal is preferable to being wrong

Evidence Hierarchy (highest to lowest authority)

Local, verifiable evidence (fingerprints, hashes, runtime, streams, observable playback)

Derived local inference

Online evidence (advisory only)

Descriptive metadata (never authoritative)

Conflicting authoritative evidence halts action.

Identity Rules

A movie identity is defined by:

Title

Release year

Cut / edition

Different cuts are always separate identities.

Quality Rules (locked)

Quality is objective playback quality

Visual > Audio > Evidence Completeness

Any lack of evidence lowers score

Ambiguity is a negative signal

Playback Quality (PQ) is monotonic

Evidence Completeness (EC) may change as evidence is added

Final Constraint

When unsure, the system must stop.

END PROJECT CHARTER
````

## 34ed9404-1b26-490c-bc56-0eff6d297e00

````text
(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/pytest -q
...........................F........                                                                         [100%]
===================================================== FAILURES =====================================================
_____________________ test_identity_object_allows_unknown_optional_fields_but_still_validates ______________________

    def test_identity_object_allows_unknown_optional_fields_but_still_validates():
        schema = _load_schema("identity_object.schema.json")
        v = Draft202012Validator(schema)
    
        obj = {
            "schema_version": "IdentityObjectSchema:1.0",
            "identity_object_id": "blake3:" + "1" * 64,
            "identity_id": "blake3:" + "2" * 64,
            "identity_decision_id": "blake3:" + "3" * 64,
            "file_id": "blake3:" + "a" * 64,
            "evidence_snapshot_id": "blake3:" + "b" * 64,
            "policy_snapshot_id": "blake3:" + "c" * 64,
            "stop_state": "UNKNOWN",
            "identity_confidence": "UNKNOWN",
            "safe_for_action": "NOT_SAFE_FOR_ACTION",
            "identity_components": {"title": "X", "release_year": "UNKNOWN", "cut_descriptor_id": "UNKNOWN"},
            "cut_descriptor_id": "UNKNOWN",
            "evidence_ids": ["blake3:" + "e" * 64],
            "evidence_gap_ids": [],
            "determinism_envelope": {
                "file_id": "blake3:" + "a" * 64,
                "extractors": [{"binary_hash": "blake3:" + "f" * 64, "config_hash": "blake3:" + "0" * 64}],
                "schema_versions": {"IdentityObjectSchema": "1.0"},
                "policy_snapshot_id": "blake3:" + "c" * 64,
                "evidence_snapshot_id": "blake3:" + "b" * 64,
                "model_hash": "NONE",
                "advisory_retrieval_set_id": "NONE"
            },
            "citations": [{"evidence_id": "blake3:" + "e" * 64, "probe_id_or_claim_type": "x"}],
            "rejected_hypotheses": [],
            "created_at": "2026-01-31T00:00:00Z",
    
            "some_future_optional_field": {"this": "should be tolerated and ignored"}
        }
    
        errors = sorted(v.iter_errors(obj), key=lambda e: e.path)
>       assert errors == []
E       assert [<ValidationE...: 'string'}">] == []
E         
E         Left contains one more item: <ValidationError: "'UNKNOWN' is valid under each of {'type': 'string', 'enum': ['UNKNOWN']}, {'type': 'string
E         
E         ...Full output truncated (2 lines hidden), use '-vv' to show

src/aletheia_forensis/tests/test_identity_object_schema.py:181: AssertionError
============================================= short test summary info ==============================================
FAILED src/aletheia_forensis/tests/test_identity_object_schema.py::test_identity_object_allows_unknown_optional_fields_but_still_validates - assert [<ValidationE...: 'string'}">] == []
(1)(deck@steamdeck aletheia-forensis)$ 
````

## 9a64cf4f-eb19-43da-8304-211e9859bcc4

````text
(1)(deck@steamdeck aletheia-forensis)$ rg -n '"UNKNOWN"' src/aletheia_forensis/schemas/identity_object.schema.json
rg -n '"oneOf"' src/aletheia_forensis/schemas/identity_object.schema.json
rg: src/aletheia_forensis/schemas/identity_object.schema.json: IO error for operation on src/aletheia_forensis/schemas/identity_object.schema.json: No such file or directory (os error 2)
rg: src/aletheia_forensis/schemas/identity_object.schema.json: IO error for operation on src/aletheia_forensis/schemas/identity_object.schema.json: No such file or directory (os error 2)
(2)(deck@steamdeck aletheia-forensis)$ 
````

## dbf2e46e-dc47-4d55-b37f-343d6ed62e6b

````text
(2)(deck@steamdeck aletheia-forensis)$ rg -n "identity_object.schema.json"
src/aletheia_forensis/schema/schemas/identity_object.schema.json
3:  "$id": "https://aletheia-forensis.local/schema/identity_object.schema.json",

src/aletheia_forensis/tests/test_identity_object_schema.py
19:    schema = _load_schema("identity_object.schema.json")
24:    schema = _load_schema("identity_object.schema.json")
72:    schema = _load_schema("identity_object.schema.json")
109:    schema = _load_schema("identity_object.schema.json")
146:    schema = _load_schema("identity_object.schema.json")
(deck@steamdeck aletheia-forensis)$ 
````

## 8a783706-d42c-4f65-b6fa-6d025bbe8e91

````text
(2)(deck@steamdeck aletheia-forensis)$ rg -n "identity_object.schema.json"
src/aletheia_forensis/schema/schemas/identity_object.schema.json
3:  "$id": "https://aletheia-forensis.local/schema/identity_object.schema.json",

src/aletheia_forensis/tests/test_identity_object_schema.py
19:    schema = _load_schema("identity_object.schema.json")
24:    schema = _load_schema("identity_object.schema.json")
72:    schema = _load_schema("identity_object.schema.json")
109:    schema = _load_schema("identity_object.schema.json")
146:    schema = _load_schema("identity_object.schema.json")
(deck@steamdeck aletheia-forensis)$ rg -n '"UNKNOWN"' src/aletheia_forensis/schema/schemas/identity_object.schema.json
rg -n '"oneOf"' src/aletheia_forensis/schema/schemas/identity_object.schema.json
76:        "UNKNOWN",
87:      "enum": ["CONFIRMED", "AMBIGUOUS", "UNKNOWN"]
104:            { "type": "string", "enum": ["UNKNOWN"] }
110:            { "type": "string", "enum": ["UNKNOWN"] }
252:              "UNKNOWN",
102:          "oneOf": [
108:          "oneOf": [
211:          "oneOf": [
219:          "oneOf": [
(deck@steamdeck aletheia-forensis)$ 

````

## eb194594-b181-41d0-bd8b-210c654fd80e

````text
(deck@steamdeck aletheia-forensis)$ sed -n '95,125p' src/aletheia_forensis/schema/schemas/identity_object.schema.json
sed -n '200,235p' src/aletheia_forensis/schema/schemas/identity_object.schema.json

    "identity_components": {
      "type": "object",
      "required": ["title", "release_year", "cut_descriptor_id"],
      "properties": {
        "title": { "type": "string", "minLength": 1 },
        "release_year": {
          "oneOf": [
            { "type": "integer", "minimum": 1888, "maximum": 2200 },
            { "type": "string", "enum": ["UNKNOWN"] }
          ]
        },
        "cut_descriptor_id": {
          "oneOf": [
            { "type": "string" },
            { "type": "string", "enum": ["UNKNOWN"] }
          ]
        }
      },
      "additionalProperties": true
    },

    "cut_descriptor_id": {
      "type": "string",
      "description": "Canonical identity-defining CutDescriptor id. Must exist and be stable when stop_state=RESOLVED."
    },

    "evidence_ids": {
      "type": "array",
      "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
      "minItems": 1
        "schema_versions": {
          "type": "object",
          "description": "Record schema versions for all referenced artifacts.",
          "additionalProperties": { "type": "string", "minLength": 1 }
        },

        "policy_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
        "evidence_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

        "model_hash": {
          "description": "If no ML is used, set explicitly to 'NONE' (no implicit defaults).",
          "oneOf": [
            { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
            { "type": "string", "enum": ["NONE"] }
          ]
        },

        "advisory_retrieval_set_id": {
          "description": "If no advisory is referenced, set explicitly to 'NONE'.",
          "oneOf": [
            { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
            { "type": "string", "enum": ["NONE"] }
          ]
        }
      },
      "additionalProperties": true
    },

    "created_at": {
      "type": "string",
      "format": "date-time"
    }
  },

  "allOf": [
    {
(deck@steamdeck aletheia-forensis)$ 

one step at a time buddy
````

## c763a770-1179-412c-b1c4-b5b31c86748e

````text
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://aletheia-forensis.local/schema/identity_object.schema.json",
  "title": "IdentityObject",
  "type": "object",

  "required": [
    "schema_version",
    "identity_object_id",
    "identity_id",
    "identity_decision_id",
    "file_id",
    "evidence_snapshot_id",
    "policy_snapshot_id",
    "stop_state",
    "identity_confidence",
    "safe_for_action",
    "identity_components",
    "cut_descriptor_id",
    "evidence_ids",
    "evidence_gap_ids",
    "determinism_envelope",
    "citations",
    "rejected_hypotheses",
    "created_at"
  ],

  "properties": {
    "schema_version": {
      "type": "string",
      "enum": ["IdentityObjectSchema:1.0"]
    },

    "identity_object_id": {
      "type": "string",
      "description": "Stable content-addressed identifier for this IdentityObject instance (decision artifact)."
    },

    "identity_id": {
      "type": "string",
      "description": "Stable identity grouping node id (title/year/cut boundary + policy/ruleset)."
    },

    "identity_decision_id": {
      "type": "string",
      "description": "Deterministic decision closure hash (identity_id + evidence basis + envelope)."
    },

    "file_id": {
      "type": "string",
      "pattern": "^blake3:[0-9a-f]{64}$",
      "description": "Authoritative bytes hash of the file (which bytes are being evaluated)."
    },

    "evidence_snapshot_id": {
      "type": "string",
      "pattern": "^blake3:[0-9a-f]{64}$",
      "description": "Immutable snapshot binding for all authoritative evidence referenced."
    },

    "policy_snapshot_id": {
      "type": "string",
      "pattern": "^blake3:[0-9a-f]{64}$",
      "description": "Immutable policy binding for the rules used."
    },

    "ruleset_id": {
      "type": "string",
      "description": "Optional: named ruleset within a policy snapshot (if you introduce this concept)."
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
    },

    "identity_confidence": {
      "type": "string",
      "enum": ["CONFIRMED", "AMBIGUOUS", "UNKNOWN"]
    },

    "safe_for_action": {
      "type": "string",
      "enum": ["SAFE_FOR_ACTION", "NOT_SAFE_FOR_ACTION"],
      "description": "Safety-compatible gating field for Subsystem 5 consumption."
    },

    "identity_components": {
      "type": "object",
      "required": ["title", "release_year", "cut_descriptor_id"],
      "properties": {
        "title": { "type": "string", "minLength": 1 },
        "release_year": {
          "oneOf": [
            { "type": "integer", "minimum": 1888, "maximum": 2200 },
            { "type": "string", "enum": ["UNKNOWN"] }
          ]
        },
        "cut_descriptor_id": {
          "oneOf": [
            { "type": "string" },
            { "type": "string", "enum": ["UNKNOWN"] }
          ]
        }
      },
      "additionalProperties": true
    },

    "cut_descriptor_id": {
      "type": "string",
      "description": "Canonical identity-defining CutDescriptor id. Must exist and be stable when stop_state=RESOLVED."
    },

    "evidence_ids": {
      "type": "array",
      "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
      "minItems": 1
    },

    "evidence_gap_ids": {
      "type": "array",
      "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
      "minItems": 0
    },

    "citations": {
      "type": "array",
      "minItems": 1,
      "items": {
        "type": "object",
        "required": ["evidence_id", "probe_id_or_claim_type"],
        "properties": {
          "evidence_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
          "probe_id_or_claim_type": { "type": "string", "minLength": 1 },
          "mutual_exclusion_group": { "type": "string" },
          "artifact_locator": {
            "type": "object",
            "description": "Optional structured pointer only. No excerpts."
          }
        },
        "additionalProperties": true
      }
    },

    "rejected_hypotheses": {
      "type": "array",
      "description": "Explicit rejected hypotheses list with reasons + evidence ids.",
      "items": {
        "type": "object",
        "required": ["hypothesis", "reason", "evidence_ids"],
        "properties": {
          "hypothesis": { "type": "string", "minLength": 1 },
          "reason": { "type": "string", "minLength": 1 },
          "evidence_ids": {
            "type": "array",
            "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
            "minItems": 1
          }
        },
        "additionalProperties": true
      }
    },

    "determinism_envelope": {
      "type": "object",
      "required": [
        "file_id",
        "extractors",
        "schema_versions",
        "policy_snapshot_id",
        "evidence_snapshot_id",
        "model_hash",
        "advisory_retrieval_set_id"
      ],
      "properties": {
        "file_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

        "extractors": {
          "type": "array",
          "minItems": 1,
          "items": {
            "type": "object",
            "required": ["binary_hash", "config_hash"],
            "properties": {
              "binary_hash": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
              "config_hash": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
            },
            "additionalProperties": true
          }
        },

        "schema_versions": {
          "type": "object",
          "description": "Record schema versions for all referenced artifacts.",
          "additionalProperties": { "type": "string", "minLength": 1 }
        },

        "policy_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
        "evidence_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

        "model_hash": {
          "description": "If no ML is used, set explicitly to 'NONE' (no implicit defaults).",
          "oneOf": [
            { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
            { "type": "string", "enum": ["NONE"] }
          ]
        },

        "advisory_retrieval_set_id": {
          "description": "If no advisory is referenced, set explicitly to 'NONE'.",
          "oneOf": [
            { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
            { "type": "string", "enum": ["NONE"] }
          ]
        }
      },
      "additionalProperties": true
    },

    "created_at": {
      "type": "string",
      "format": "date-time"
    }
  },

  "allOf": [
    {
      "if": {
        "properties": { "stop_state": { "const": "RESOLVED" } },
        "required": ["stop_state"]
      },
      "then": {
        "properties": {
          "identity_confidence": { "const": "CONFIRMED" },
          "safe_for_action": { "const": "SAFE_FOR_ACTION" }
        }
      }
    },
    {
      "if": {
        "properties": {
          "stop_state": {
            "enum": [
              "UNKNOWN",
              "UNKNOWN_PENDING",
              "BLOCKED_HUMAN",
              "CONFLICT",
              "HALT_CONFLICT",
              "HALT_STRUCTURAL"
            ]
          }
        },
        "required": ["stop_state"]
      },
      "then": {
        "properties": {
          "safe_for_action": { "const": "NOT_SAFE_FOR_ACTION" }
        }
      }
    }
  ],

  "additionalProperties": true
}
````

## 653f2d3c-5b26-4303-87d8-14f3a54b6c1d

````text
I just gave you my file. and I just said before, and you acknowledged that you understood. and clearly you don't. I give you the contents of my file, you fix the fucking problem, you give me a replacement.  do you understand now?
````

## 309a1ee1-6263-4058-a79c-9221689b0e40

````text
(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/pytest -q
....................................                                                                         [100%]
(deck@steamdeck aletheia-forensis)$ 
````

## 52afc172-9b72-40d9-afb0-10152b7fd47a

````text
from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any, Mapping

from blake3 import blake3


# ---------------------------------------------------------------------
# Supported schema versions (hard fail on anything else)
# ---------------------------------------------------------------------

IDENTITY_OBJECT_SCHEMA_V1 = "IdentityObjectSchema:1"
CUT_DESCRIPTOR_SCHEMA_V1 = "CutDescriptorSchema:1"

SUPPORTED_IDENTITY_OBJECT_SCHEMA_VERSIONS = {IDENTITY_OBJECT_SCHEMA_V1}
SUPPORTED_CUT_DESCRIPTOR_SCHEMA_VERSIONS = {CUT_DESCRIPTOR_SCHEMA_V1}


# ---------------------------------------------------------------------
# Errors
# ---------------------------------------------------------------------

@dataclass(frozen=True)
class UnsupportedSchemaVersionError(ValueError):
    schema_version: str
    supported: tuple[str, ...]

    def __str__(self) -> str:
        return (
            f"Unsupported schema_version: {self.schema_version!r}. "
            f"Supported: {list(self.supported)!r}"
        )


@dataclass(frozen=True)
class InvalidObjectError(TypeError):
    message: str

    def __str__(self) -> str:
        return self.message


# ---------------------------------------------------------------------
# Canonicalization + hashing
# ---------------------------------------------------------------------

def _canonical_json_bytes(obj: Any) -> bytes:
    """
    Deterministic canonical JSON bytes:
    - sort_keys ensures stable map ordering
    - separators removes whitespace
    - ensure_ascii=False preserves unicode deterministically in UTF-8
    """
    s = json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return s.encode("utf-8")


def _blake3_id(data: bytes) -> str:
    return "blake3:" + blake3(data).hexdigest()


def _require_mapping(x: Any, *, what: str) -> Mapping[str, Any]:
    if not isinstance(x, Mapping):
        raise InvalidObjectError(f"{what} must be a Mapping[str, Any], got {type(x).__name__}")
    return x


def _require_schema_version(m: Mapping[str, Any], *, supported: set[str], what: str) -> str:
    sv = m.get("schema_version")
    if not isinstance(sv, str):
        raise InvalidObjectError(f"{what} missing required 'schema_version' (string)")
    if sv not in supported:
        raise UnsupportedSchemaVersionError(schema_version=sv, supported=tuple(sorted(supported)))
    return sv


# ---------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------

def derive_cut_descriptor_id(cut_descriptor: Mapping[str, Any]) -> str:
    """
    Deterministic ID for a CutDescriptor artifact.
    Uses the entire CutDescriptor mapping as authoritative material.
    """
    m = _require_mapping(cut_descriptor, what="cut_descriptor")
    _require_schema_version(m, supported=SUPPORTED_CUT_DESCRIPTOR_SCHEMA_VERSIONS, what="cut_descriptor")

    # Entire object is authoritative for ID derivation.
    material = _canonical_json_bytes(m)
    return _blake3_id(material)


def derive_identity_object_id(identity_object: Mapping[str, Any]) -> str:
    """
    Deterministic ID for an IdentityObject artifact.
    Uses the entire IdentityObject mapping as authoritative material.
    """
    m = _require_mapping(identity_object, what="identity_object")
    _require_schema_version(m, supported=SUPPORTED_IDENTITY_OBJECT_SCHEMA_VERSIONS, what="identity_object")

    material = _canonical_json_bytes(m)
    return _blake3_id(material)
````

## b9a641e2-752e-4d95-bced-68a367d6b623

````text
import copy
import re
import pytest

from aletheia_forensis.identity.ids import (
    derive_cut_descriptor_id,
    derive_identity_object_id,
    UnsupportedSchemaVersionError,
    InvalidObjectError,
    CUT_DESCRIPTOR_SCHEMA_V1,
    IDENTITY_OBJECT_SCHEMA_V1,
)


_BLAKE3_RE = re.compile(r"^blake3:[0-9a-f]{64}$")


def test_cut_descriptor_id_is_deterministic_and_format_valid():
    cd = {
        "schema_version": CUT_DESCRIPTOR_SCHEMA_V1,
        "cut_name": "Theatrical",
        "cut_notes": "Original release cut",
    }

    a = derive_cut_descriptor_id(cd)
    b = derive_cut_descriptor_id(cd)

    assert a == b
    assert _BLAKE3_RE.match(a)


def test_cut_descriptor_id_key_order_does_not_matter():
    cd1 = {
        "schema_version": CUT_DESCRIPTOR_SCHEMA_V1,
        "cut_name": "Director's Cut",
        "cut_notes": "Longer",
    }
    cd2 = {
        "cut_notes": "Longer",
        "cut_name": "Director's Cut",
        "schema_version": CUT_DESCRIPTOR_SCHEMA_V1,
    }

    assert derive_cut_descriptor_id(cd1) == derive_cut_descriptor_id(cd2)


def test_cut_descriptor_id_changes_when_material_changes():
    cd = {
        "schema_version": CUT_DESCRIPTOR_SCHEMA_V1,
        "cut_name": "Theatrical",
        "cut_notes": "Original",
    }
    cd2 = copy.deepcopy(cd)
    cd2["cut_notes"] = "Original release"

    assert derive_cut_descriptor_id(cd) != derive_cut_descriptor_id(cd2)


def test_identity_object_id_is_deterministic_and_format_valid():
    ident = {
        "schema_version": IDENTITY_OBJECT_SCHEMA_V1,
        "title": "Alien",
        "release_year": 1979,
        "cut": {
            "schema_version": CUT_DESCRIPTOR_SCHEMA_V1,
            "cut_name": "Theatrical",
            "cut_notes": "",
        },
    }

    a = derive_identity_object_id(ident)
    b = derive_identity_object_id(ident)

    assert a == b
    assert _BLAKE3_RE.match(a)


def test_identity_object_id_key_order_does_not_matter_deep():
    ident1 = {
        "schema_version": IDENTITY_OBJECT_SCHEMA_V1,
        "title": "Alien",
        "release_year": 1979,
        "cut": {
            "schema_version": CUT_DESCRIPTOR_SCHEMA_V1,
            "cut_name": "Theatrical",
            "cut_notes": "",
        },
    }
    ident2 = {
        "cut": {
            "cut_notes": "",
            "cut_name": "Theatrical",
            "schema_version": CUT_DESCRIPTOR_SCHEMA_V1,
        },
        "release_year": 1979,
        "title": "Alien",
        "schema_version": IDENTITY_OBJECT_SCHEMA_V1,
    }

    assert derive_identity_object_id(ident1) == derive_identity_object_id(ident2)


def test_identity_object_id_changes_when_any_material_field_changes():
    ident = {
        "schema_version": IDENTITY_OBJECT_SCHEMA_V1,
        "title": "Alien",
        "release_year": 1979,
        "cut": {
            "schema_version": CUT_DESCRIPTOR_SCHEMA_V1,
            "cut_name": "Theatrical",
            "cut_notes": "",
        },
    }
    ident2 = copy.deepcopy(ident)
    ident2["release_year"] = 1980

    assert derive_identity_object_id(ident) != derive_identity_object_id(ident2)


def test_hard_fail_on_unsupported_schema_versions():
    cd = {"schema_version": "CutDescriptorSchema:999", "cut_name": "X", "cut_notes": ""}
    with pytest.raises(UnsupportedSchemaVersionError):
        derive_cut_descriptor_id(cd)

    ident = {"schema_version": "IdentityObjectSchema:999", "title": "X", "release_year": 2000}
    with pytest.raises(UnsupportedSchemaVersionError):
        derive_identity_object_id(ident)


def test_hard_fail_on_non_mapping_inputs():
    with pytest.raises(InvalidObjectError):
        derive_cut_descriptor_id(["not", "a", "mapping"])

    with pytest.raises(InvalidObjectError):
        derive_identity_object_id("not a mapping")
````

## 0b959e86-7738-471f-9ba1-767283c4ab98

````text
(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/pytest -q
....................................                                                                         [100%]
(deck@steamdeck aletheia-forensis)$ 
````

## 2231e2b0-ac61-410f-983d-537c973eb30d

````text
ok, lets go ahead, and you give me the tree command again and we'll update your memory. you shouldn't be asking me what exists, you should't be asking me, "you go find x random file" you should know EXACTLY what the fuck I should need to be doing to what file. no?
````

## 912cd205-7ac1-4572-8d1b-195cfba74bf7

````text
(deck@steamdeck aletheia-forensis)$ tree -a -L 5 src/aletheia_forensis
src/aletheia_forensis
├── core
│   └── constants.py
├── dev_smoke.py
├── evidence
│   ├── gap.py
│   ├── __init__.py
│   ├── object.py
│   ├── __pycache__
│   │   ├── gap.cpython-313.pyc
│   │   ├── __init__.cpython-313.pyc
│   │   ├── object.cpython-313.pyc
│   │   └── snapshot.cpython-313.pyc
│   └── snapshot.py
├── identity
│   ├── ids.py
│   ├── __init__.py
│   ├── __pycache__
│   │   ├── ids.cpython-313.pyc
│   │   └── __init__.cpython-313.pyc
│   └── schema
├── ids
│   ├── primitives.py
│   └── __pycache__
│       └── primitives.cpython-313.pyc
├── __init__.py
├── policy
│   ├── __pycache__
│   │   └── snapshot_store.cpython-313.pyc
│   └── snapshot_store.py
├── provenance
│   ├── extractor_config.py
│   ├── extractor_provenance.py
│   ├── __init__.py
│   └── __pycache__
│       ├── extractor_config.cpython-313.pyc
│       ├── extractor_provenance.cpython-313.pyc
│       └── __init__.cpython-313.pyc
├── __pycache__
│   ├── dev_smoke.cpython-313.pyc
│   └── __init__.cpython-313.pyc
├── schema
│   ├── __pycache__
│   │   └── validate.cpython-313.pyc
│   ├── schemas
│   │   ├── cut_descriptor.schema.json
│   │   ├── evidence_gap.schema.json
│   │   ├── evidence_object.schema.json
│   │   ├── identity_object.schema.json
│   │   ├── __init__.py
│   │   └── __pycache__
│   │       └── __init__.cpython-313.pyc
│   └── validate.py
├── storage
│   ├── atomic.py
│   ├── locks.py
│   └── __pycache__
│       ├── atomic.cpython-313.pyc
│       └── locks.cpython-313.pyc
├── tests
│   ├── __pycache__
│   │   ├── test_cut_descriptor_schema.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_dev_smoke_subsystem1.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_evidence_gap.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_evidence_object.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_evidence_snapshot_min.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_evidence_snapshot_persist_min.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_exstractor_config.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_extractor_provenance.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_identity_ids.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_identity_object_schema.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_ids_primitives.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_policy_snapshot_store.cpython-313-pytest-9.0.2.pyc
│   │   └── test_primitives.cpython-313-pytest-9.0.2.pyc
│   ├── test_cut_descriptor_schema.py
│   ├── test_dev_smoke_subsystem1.py
│   ├── test_evidence_gap.py
│   ├── test_evidence_object.py
│   ├── test_evidence_snapshot_min.py
│   ├── test_evidence_snapshot_persist_min.py
│   ├── test_exstractor_config.py
│   ├── test_extractor_provenance.py
│   ├── test_identity_ids.py
│   ├── test_identity_object_schema.py
│   ├── test_ids_primitives.py
│   ├── test_policy_snapshot_store.py
│   └── test_primitives.py
└── util
    ├── canonical_json.py
    └── __pycache__
        └── canonical_json.cpython-313.pyc

24 directories, 67 files
(deck@steamdeck aletheia-forensis)$ 
````

## 6eb80974-b773-4d47-9d23-eb50315f9390

````text
(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/pytest -q
.......................F.................                                                                    [100%]
===================================================== FAILURES =====================================================
___________________________ test_identity_object_passes_when_declared_id_matches_derived ___________________________

    def test_identity_object_passes_when_declared_id_matches_derived():
        obj = _base_identity_object()
    
        # Compute correct deterministic ID
        from aletheia_forensis.identity.ids import derive_identity_object_id
        obj["identity_object_id"] = derive_identity_object_id(obj)
    
>       validated = validate_identity_object(obj)
                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src/aletheia_forensis/tests/test_identity_object_invariants.py:71: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

identity_object = {'citations': [{'evidence_id': 'blake3:eeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee', 'probe_id_or...000000000000000000'}], 'file_id': 'blake3:aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', ...}, ...}

    def validate_identity_object(identity_object: Mapping[str, Any]) -> Mapping[str, Any]:
        """
        Validate an IdentityObject artifact and enforce deterministic invariants.
    
        Guarantees:
        - schema_version is supported
        - identity_object_id equals derived identity_object_id
        - artifact is not mutated
        - hard-fail on any mismatch
    
        This function does NOT:
        - assign IDs
        - infer identity
        - apply policy logic
        - consult advisory data
        """
    
        m = _require_mapping(identity_object, what="identity_object")
    
        schema_version = m.get("schema_version")
        if schema_version != IDENTITY_OBJECT_SCHEMA_V1:
            raise UnsupportedSchemaVersionError(
                schema_version=schema_version,
                supported=(IDENTITY_OBJECT_SCHEMA_V1,),
            )
    
        if "identity_object_id" not in m:
            raise IdentityInvariantViolation(
                "IdentityObject missing required field: identity_object_id"
            )
    
        declared_id = m["identity_object_id"]
        if not isinstance(declared_id, str):
            raise IdentityInvariantViolation(
                "identity_object_id must be a string"
            )
    
        # Derive expected ID from authoritative material
        derived_id = derive_identity_object_id(m)
    
        if declared_id != derived_id:
>           raise IdentityInvariantViolation(
                "identity_object_id does not match derived value",
            )
E           aletheia_forensis.identity.object.IdentityInvariantViolation: identity_object_id does not match derived value

src/aletheia_forensis/identity/object.py:69: IdentityInvariantViolation
============================================= short test summary info ==============================================
FAILED src/aletheia_forensis/tests/test_identity_object_invariants.py::test_identity_object_passes_when_declared_id_matches_derived - aletheia_forensis.identity.object.IdentityInvariantViolation: identity_object_id does not match derived value
(1)(deck@steamdeck aletheia-forensis)$ 
````

## 2160c533-f662-4a12-863f-b040ff27360f

````text
(1)(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/pytest -q
.......................F.................                                                                    [100%]
===================================================== FAILURES =====================================================
___________________________ test_identity_object_passes_when_declared_id_matches_derived ___________________________

    def test_identity_object_passes_when_declared_id_matches_derived():
        obj = _base_identity_object()
    
        # Compute correct deterministic ID
        from aletheia_forensis.identity.ids import derive_identity_object_id
        obj["identity_object_id"] = derive_identity_object_id(obj)
    
>       validated = validate_identity_object(obj)
                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src/aletheia_forensis/tests/test_identity_object_invariants.py:71: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

identity_object = {'citations': [{'evidence_id': 'blake3:eeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee', 'probe_id_or...000000000000000000'}], 'file_id': 'blake3:aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', ...}, ...}

    def validate_identity_object(identity_object: Mapping[str, Any]) -> Mapping[str, Any]:
        """
        Validate an IdentityObject artifact and enforce deterministic invariants.
    
        Invariant:
        - identity_object_id MUST equal the deterministic hash of the
          IdentityObject with identity_object_id excluded.
    
        This function:
        - hard-fails on any mismatch
        - does not mutate input
        """
    
        m = _require_mapping(identity_object, what="identity_object")
    
        schema_version = m.get("schema_version")
        if schema_version != IDENTITY_OBJECT_SCHEMA_V1:
            raise UnsupportedSchemaVersionError(
                schema_version=schema_version,
                supported=(IDENTITY_OBJECT_SCHEMA_V1,),
            )
    
        if "identity_object_id" not in m:
            raise IdentityInvariantViolation(
                "IdentityObject missing required field: identity_object_id"
            )
    
        declared_id = m["identity_object_id"]
        if not isinstance(declared_id, str):
            raise IdentityInvariantViolation(
                "identity_object_id must be a string"
            )
    
        # ------------------------------------------------------------------
        # IMPORTANT: identity_object_id is NOT part of its own hash material
        # ------------------------------------------------------------------
        material = copy.deepcopy(m)
        material.pop("identity_object_id")
    
        derived_id = derive_identity_object_id(material)
    
        if declared_id != derived_id:
>           raise IdentityInvariantViolation(
                "identity_object_id does not match derived value"
            )
E           aletheia_forensis.identity.object.IdentityInvariantViolation: identity_object_id does not match derived value

src/aletheia_forensis/identity/object.py:70: IdentityInvariantViolation
============================================= short test summary info ==============================================
FAILED src/aletheia_forensis/tests/test_identity_object_invariants.py::test_identity_object_passes_when_declared_id_matches_derived - aletheia_forensis.identity.object.IdentityInvariantViolation: identity_object_id does not match derived value
````

## eb3d5512-fc37-43c2-a920-ec603c5d7199

````text
(1)(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/pytest -q
.........................................                                                                    [100%]
(deck@steamdeck aletheia-forensis)$ 
````

## dd8d9aa3-da38-4f77-ab7e-8abddd5e3780

````text
(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/pytest -q
............................................                                                                 [100%]
(deck@steamdeck aletheia-forensis)$ 

so each of those dots represent steps in the pipeline?
````

## 3615f5e5-0374-4767-805d-9c5e0ca3b9d0

````text
(deck@steamdeck aletheia-forensis)$ tree -a -L 5 src/aletheia_forensis
src/aletheia_forensis
├── core
│   └── constants.py
├── dev_smoke.py
├── evidence
│   ├── gap.py
│   ├── __init__.py
│   ├── object.py
│   ├── __pycache__
│   │   ├── gap.cpython-313.pyc
│   │   ├── __init__.cpython-313.pyc
│   │   ├── object.cpython-313.pyc
│   │   └── snapshot.cpython-313.pyc
│   └── snapshot.py
├── identity
│   ├── build.py
│   ├── ids.py
│   ├── __init__.py
│   ├── object.py
│   ├── __pycache__
│   │   ├── build.cpython-313.pyc
│   │   ├── ids.cpython-313.pyc
│   │   ├── __init__.cpython-313.pyc
│   │   └── object.cpython-313.pyc
│   └── schema
├── ids
│   ├── primitives.py
│   └── __pycache__
│       └── primitives.cpython-313.pyc
├── __init__.py
├── policy
│   ├── __pycache__
│   │   └── snapshot_store.cpython-313.pyc
│   └── snapshot_store.py
├── provenance
│   ├── extractor_config.py
│   ├── extractor_provenance.py
│   ├── __init__.py
│   └── __pycache__
│       ├── extractor_config.cpython-313.pyc
│       ├── extractor_provenance.cpython-313.pyc
│       └── __init__.cpython-313.pyc
├── __pycache__
│   ├── dev_smoke.cpython-313.pyc
│   └── __init__.cpython-313.pyc
├── schema
│   ├── __pycache__
│   │   └── validate.cpython-313.pyc
│   ├── schemas
│   │   ├── cut_descriptor.schema.json
│   │   ├── evidence_gap.schema.json
│   │   ├── evidence_object.schema.json
│   │   ├── identity_object.schema.json
│   │   ├── __init__.py
│   │   └── __pycache__
│   │       └── __init__.cpython-313.pyc
│   └── validate.py
├── storage
│   ├── atomic.py
│   ├── locks.py
│   └── __pycache__
│       ├── atomic.cpython-313.pyc
│       └── locks.cpython-313.pyc
├── tests
│   ├── __pycache__
│   │   ├── test_cut_descriptor_schema.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_dev_smoke_subsystem1.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_evidence_gap.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_evidence_object.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_evidence_snapshot_min.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_evidence_snapshot_persist_min.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_exstractor_config.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_extractor_provenance.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_identity_ids.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_identity_object_build.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_identity_object_invariants.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_identity_object_schema.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_ids_primitives.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_policy_snapshot_store.cpython-313-pytest-9.0.2.pyc
│   │   └── test_primitives.cpython-313-pytest-9.0.2.pyc
│   ├── test_cut_descriptor_schema.py
│   ├── test_dev_smoke_subsystem1.py
│   ├── test_evidence_gap.py
│   ├── test_evidence_object.py
│   ├── test_evidence_snapshot_min.py
│   ├── test_evidence_snapshot_persist_min.py
│   ├── test_exstractor_config.py
│   ├── test_extractor_provenance.py
│   ├── test_identity_ids.py
│   ├── test_identity_object_build.py
│   ├── test_identity_object_invariants.py
│   ├── test_identity_object_schema.py
│   ├── test_ids_primitives.py
│   ├── test_policy_snapshot_store.py
│   └── test_primitives.py
└── util
    ├── canonical_json.py
    └── __pycache__
        └── canonical_json.cpython-313.pyc

24 directories, 75 files
(deck@steamdeck aletheia-forensis)$ 
````

## 4b3e009d-6b4a-4454-8940-4691e96ad9fa

````text
SUBSYSTEM STATUS UPDATE (LOCKED)

PROJECT: Aletheia Forensis
SUBSYSTEM: Subsystem 2 — Identity Resolution & Cut Logic
CHAT ROLE: DESIGN / SPECIFICATION

PHASE STATUS:
- DESIGN COMPLETE
- CONCEPTUAL SCOPE LOCKED
- GOVERNANCE APPLIED

DESIGN CONFIRMATIONS:
- IdentityObject schema defined and authoritative
- Identity resolution is strictly evidence-driven
- Title / Year / Cut define identity; different cuts are separate identities
- CutDescriptor is a formal object, not free text
- Restoration / mastering differences do NOT create new identity
  unless structural content changes
- Fan edits are always separate identities
- Local evidence dominates; advisory data is non-authoritative
- Mislabel detection is descriptive and non-destructive
- Rejected identity hypotheses are explicitly recorded with evidence
- Stop-state algebra enforced:
  RESOLVED / UNKNOWN / UNKNOWN_PENDING / BLOCKED_HUMAN / CONFLICT
- Evidence snapshot binding enforced (no raw logs as authority)
- Schema compatibility rules enforced
- Determinism envelope acknowledged
- Toolchain Manifest requirement acknowledged
- No open conceptual questions remain for this subsystem

AUTHORITATIVE REFERENCES:
- Project Charter (AUTHORITATIVE – DO NOT MODIFY)
- Global Governance Addenda (Steps 1–8, LOCKED)
- Toolchain Manifest (LOCKED)
- Subsystem 2 design decisions contained in this chat

RULES GOING FORWARD:
- This chat is FROZEN for reference only
- NO implementation work will occur here
- NO design changes are permitted in this chat

NEXT PHASE:
- All implementation work will occur in a new chat:
  “Subsystem 2b — Identity Resolution & Cut Logic (Implementation)”

ESCALATION RULE:
If implementation reveals a design defect, ambiguity, or missing requirement:
- STOP implementation
- Return to this chat
- Apply an explicit design amendment
- Only then resume implementation in Chat 2b
````

## 0e73e8fc-baaa-48c3-9793-7fd4f2bfbdda

````text
Authoritative source tree for Aletheia Forensis (as of 2026-01-31) established via `tree -a -L 5 src/aletheia_forensis`; future implementation steps should reference this tree and update memory incrementally when sections change.
````

## 5c0e8cd5-2055-412e-b947-cccdf4e0f5f8

````text
Authoritative source tree for Aletheia Forensis updated after completing Subsystem 2. New files include identity/build.py, identity/object.py, and corresponding tests test_identity_object_build.py and test_identity_object_invariants.py; tree verified via `tree -a -L 5 src/aletheia_forensis` with 24 directories and 75 files.
````

## f950ba25-43cf-4e2d-95b9-c5c5a80b5927

````text
Subsystem 2 — Identity Resolution & Cut Logic is formally declared DESIGN COMPLETE and LOCKED. All design decisions, governance rules, stop-state algebra, determinism envelope, schema compatibility, and evidence hierarchy are finalized. This chat is frozen for reference only; all future work must occur in implementation chats, with escalation back here only for explicit design amendments.
````

## Existing candidate matches

- identity-build-v1.py: 24, 25, 63
- identity-ids-v1.py: 22, 63
- identity-ids-v2.py: 63, 73
- identity-object-schema-v2.json: 19, 20, 21, 43, 63
- identity-object-v1.py: 23, 35, 58, 59, 62, 63
- identity-object-v2.py: 23, 35, 58, 63, 64
- test-identity-ids-v1.py: 26, 63
- test-identity-ids-v2.py: 63, 74
- test-identity-object-build-v1.py: 41, 63
- test-identity-object-invariants-v1.py: 2, 63
- test-identity-object-invariants-v2.py: 1, 56, 63