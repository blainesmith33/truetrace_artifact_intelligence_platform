# Historical fenced payloads — 2a

Source: `TrueTrace/2a. Identity Resolution & Cut Logic_697501c1-c6a8-832d-aede-e200e8431a13.md`

Source blob: `d216033341477c64df54d5d67ed0d8ca0756db69`

Paired triple-backtick markers in source order; segmentation is mechanical and not certified. No claim of execution or correctness.

## Source lines 312–319 (untyped)

```
Identity Object:
- title
- year
- cut / edition
- confidence
- evidence references
```

## Source lines 323–337 (json)

```json
{
  "title": "Blade Runner",
  "year": 1982,
  "cut": "Final Cut",
  "confidence": 0.97,
  "evidence": [
    {"type": "runtime", "value": "01:57:06.120", "weight": "high"},
    {"type": "credit_fingerprint", "hash": "...", "match": "BR_FinalCut_2007"},
    {"type": "chapter_structure", "signature": "..."}
  ],
  "conflicts": [],
  "ambiguity": false
}
```

## Source lines 490–498 (json)

```json
{
  "identity": "UNKNOWN",
  "reason": "conflicting_runtime_and_fingerprint",
  "confidence": "LOW",
  "evidence": [...],
  "blocked": true
}
```

## Source lines 702–711 (json)

```json
{
  "title": "Blade Runner",
  "year": 1982,
  "cut": "Final Cut",
  "confidence": "HIGH",
  "evidence_refs": [...],
  "ambiguity": false
}
```

## Source lines 715–721 (json)

```json
{
  "confidence_score": 0.91,
  "evidence_weights": {...},
  "conflict_flags": []
}
```

## Source lines 1224–1231 (json)

```json
{
  "cut": "Director's Cut",
  "confidence": "HIGH",
  "evidence_refs": [...],
  "ambiguity": false
}
```

## Source lines 1235–1243 (json)

```json
{
  "cut": "Unknown Cut",
  "confidence": "UNKNOWN",
  "evidence_refs": [...],
  "ambiguity": true,
  "reason": "authoritative_conflict"
}
```

## Source lines 1442–1462 (json)

```json
{
  "file": "/movies/SciFi/Blade Runner DC.mkv",
  "resolved_identity": {
    "title": "Blade Runner",
    "year": 1982,
    "cut": "Theatrical",
    "confidence": "HIGH"
  },
  "detected_mislabels": [
    {
      "type": "CUT_MISLABEL",
      "observed": "Director's Cut",
      "expected": "Theatrical",
      "severity": "HIGH"
    }
  ],
  "evidence_refs": [...],
  "action_taken": "NONE"
}
```

## Source lines 1602–1610 (json)

```json
{
  "hypotheses": [
    {"identity": "...", "confidence": "LOW"},
    {"identity": "...", "confidence": "LOW"}
  ],
  "active": "NONE"
}
```

## Source lines 1802–1807 (json)

```json
{
  "identity": "UNKNOWN",
  "reason": "unreadable_or_incomplete_file"
}
```

## Source lines 1826–1836 (json)

```json
{
  "type": "runtime",
  "class": "AUTHORITATIVE",
  "scope": ["CUT"],
  "value": "...",
  "confidence": "HIGH",
  "hash": "...",
  "source": "local_file"
}
```

## Source lines 1879–1884 (json)

```json
{
  "identity": "UNKNOWN",
  "reason": "no_authoritative_identity_signals"
}
```

## Source lines 1899–1905 (json)

```json
{
  "candidate": "...",
  "cut_match": "PASS | FAIL | AMBIGUOUS",
  "conflicts": []
}
```

## Source lines 1920–1926 (json)

```json
{
  "identity": "UNKNOWN",
  "reason": "authoritative_conflict",
  "conflict_refs": [...]
}
```

## Source lines 1974–1983 (json)

```json
{
  "title": "...",
  "year": 19XX,
  "cut": "...",
  "confidence": "HIGH",
  "evidence_refs": [...],
  "ambiguity": false
}
```

## Source lines 1989–1996 (json)

```json
{
  "identity": "AMBIGUOUS",
  "candidates": [...],
  "confidence": "LOW",
  "evidence_refs": [...]
}
```

## Source lines 2002–2008 (json)

```json
{
  "identity": "UNKNOWN",
  "reason": "...",
  "confidence": "UNKNOWN"
}
```

## Source lines 2189–2191 (untyped)

```
ACS = Σ (weight_i × agreement_i)
```

## Source lines 2206–2208 (untyped)

```
CF = (sum of weights of present authoritative evidence)
```

## Source lines 2214–2216 (untyped)

```
CF = 0.30 + 0.30 = 0.60
```

## Source lines 2220–2222 (untyped)

```
Adjusted Score = ACS × CF
```

## Source lines 2242–2244 (untyped)

```
Modifier ∈ [-0.05, +0.05]
```

## Source lines 2248–2250 (untyped)

```
Final Score = clamp(Adjusted Score + Modifier, 0.0, 1.0)
```

## Source lines 2268–2270 (untyped)

```
Category = UNKNOWN
```

## Source lines 2283–2288 (json)

```json
{
  "identity": "AMBIGUOUS",
  "confidence": "LOW"
}
```

## Source lines 2809–2816 (untyped)

```
{
  title_normalized,
  release_year_or_unknown,
  cut_descriptor_id_or_unknown,
  supporting_evidence_ids[]
}
```

## Source lines 3041–3043 (untyped)

```
identity_object_hash = SHA256(canonical_json(identity_object))
```

## Source lines 3079–3121 (json)

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "IdentityObject.v1.0",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_id",
    "identity_state",
    "file_ref",
    "cut_descriptor",
    "confidence",
    "evidence_refs",
    "rejected_hypotheses",
    "created_at",
    "ruleset_id",
    "policy_snapshot_id"
  ],
  "properties": {
    "schema_id": {
      "const": "IdentityObject.v1.0"
    },
    "identity_state": {
      "enum": ["RESOLVED", "UNKNOWN", "UNKNOWN_PENDING", "BLOCKED_HUMAN", "CONFLICT"]
    },
    "confidence": {
      "enum": ["CERTAIN", "HIGH", "MEDIUM", "LOW", "UNKNOWN"]
    },
    "created_at": {
      "type": "string",
      "format": "date-time"
    },
    "ruleset_id": {
      "type": "string",
      "minLength": 8
    },
    "policy_snapshot_id": {
      "type": "string",
      "minLength": 8
    }
  }
}
```

## Source lines 3151–3160 (untyped)

```
candidate_hash = SHA256(
  canonical_json({
    title_normalized,
    release_year_or_unknown,
    cut_descriptor_id_or_unknown,
    sorted(supporting_evidence_ids)
  })
)
```

## Source lines 4448–4477 (text)

```text
identity_id                (string, stable)
identity_components        (object)
  ├─ title                 (string)
  ├─ release_year          (int)
  └─ cut_descriptor_id     (string | UNKNOWN)

identity_confidence        (enum)
  ├─ CONFIRMED
  ├─ AMBIGUOUS
  └─ UNKNOWN

identity_basis             (structured list)
  ├─ evidence_ids[]
  ├─ fingerprint_ids[]
  ├─ runtime_alignment_refs[]
  └─ structure_match_refs[]

evidence_ids[]             (all EvidenceObjects used)
evidence_gap_ids[]         (EvidenceGapObjects only)

policy_snapshot_id         (string)
ruleset_id                 (string)

extractor_versions[]       (see §8)

explanation[]              (see §7)

identity_decision_id       (string, deterministic hash)
```

## Source lines 4485–4489 (text)

```text
CONFIRMED  – Single identity established, no conflicts
AMBIGUOUS  – Multiple plausible identities OR authoritative conflict
UNKNOWN    – Insufficient evidence to form plausible identity
```

## Source lines 4503–4509 (text)

```text
RESOLVED
UNKNOWN
UNKNOWN_PENDING
BLOCKED_HUMAN
CONFLICT
```

## Source lines 4590–4602 (text)

```text
claim_type       (enum)
  ├─ TITLE_RESOLUTION
  ├─ YEAR_RESOLUTION
  ├─ CUT_RESOLUTION
  ├─ AMBIGUITY_REASON
  ├─ CONFLICT_REASON
  └─ UNKNOWN_REASON

text             (string, factual)
evidence_ids[]   (non-empty)
authority_class  (≤ authority of cited evidence)
```

## Source lines 4612–4617 (text)

```text
binary_hash
config_hash
determinism_claim        (deterministic | platform_sensitive | heuristic)
platform_fingerprint    (required if platform_sensitive)
```

## Source lines 4627–4633 (text)

```text
IDENTITY_FINGERPRINT_CONFLICT
RUNTIME_ALIGNMENT_INCONCLUSIVE
CUT_DETERMINATION_FAILED
SUBSYS2_NONDETERMINISTIC_INPUT
IDENTITY_POLICY_INCONSISTENT
```

## Source lines 4903–4905 (untyped)

```
identity_scope_key = HASH(identity_object_id || cut_descriptor_id)
```

## Source lines 4923–4925 (untyped)

```
identity_object_id + ":" + cut_descriptor_id
```

## Source lines 7023–7026 (untyped)

```
src/aletheia_forensis/identity/__init__.py
src/aletheia_forensis/identity/schema/
```

## Source lines 7081–7083 (untyped)

```
src/aletheia_forensis/identity/ids.py
```

## Source lines 7107–7109 (untyped)

```
src/aletheia_forensis/identity/candidates.py
```

## Source lines 7128–7130 (untyped)

```
src/aletheia_forensis/identity/resolve.py
```

## Source lines 7389–7394 (untyped)

```
src/aletheia_forensis/schema/schemas/
  identity_object.schema.json
  cut_descriptor.schema.json
  identity_failure.schema.json   (if you make one)
```

## Source lines 7417–7420 (untyped)

```
evidence_store/identity_objects/blake3/...
evidence_store/cut_descriptors/blake3/...
```

## Source lines 7429–7431 (untyped)

```
tree -a -L 5 /home/deck/.../aletheia-forensis/home/deck/.../aletheia-forensis
```

## Source lines 7486–7488 (untyped)

```
src/aletheia_forensis/schema/schemas/
```

## Source lines 7516–7518 (untyped)

```
src/aletheia_forensis/identity/schema/
```

## Source lines 7539–7542 (untyped)

```
src/aletheia_forensis/schema/schemas/identity_object.schema.json
src/aletheia_forensis/schema/schemas/cut_descriptor.schema.json
```

## Source lines 7560–7563 (untyped)

```
src/aletheia_forensis/tests/test_identity_object_schema.py
src/aletheia_forensis/tests/test_cut_descriptor_schema.py
```

## Source lines 7731–8004 (json)

```json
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
```

## Source lines 8010–8145 (json)

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://aletheia-forensis.local/schema/cut_descriptor.schema.json",
  "title": "CutDescriptor",
  "type": "object",

  "required": [
    "schema_version",
    "cut_descriptor_id",
    "evidence_snapshot_id",
    "policy_snapshot_id",
    "stop_state",
    "cut_kind",
    "identity_defining",
    "boundary_basis",
    "citations",
    "created_at"
  ],

  "properties": {
    "schema_version": {
      "type": "string",
      "enum": ["CutDescriptorSchema:1.0"]
    },

    "cut_descriptor_id": {
      "type": "string",
      "description": "Canonical identity-defining cut descriptor id."
    },

    "evidence_snapshot_id": {
      "type": "string",
      "pattern": "^blake3:[0-9a-f]{64}$"
    },

    "policy_snapshot_id": {
      "type": "string",
      "pattern": "^blake3:[0-9a-f]{64}$"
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

    "cut_kind": {
      "type": "string",
      "enum": [
        "THEATRICAL",
        "DIRECTORS_CUT",
        "EXTENDED",
        "FINAL_CUT",
        "INTERNATIONAL",
        "TV_CUT",
        "FAN_EDIT",
        "UNKNOWN"
      ],
      "description": "Identity-defining cut boundary classification only."
    },

    "identity_defining": {
      "type": "boolean",
      "const": true,
      "description": "Hard rule: CutDescriptor is identity-defining."
    },

    "boundary_basis": {
      "type": "object",
      "required": [
        "evidence_ids",
        "fingerprint_refs",
        "runtime_alignment_refs",
        "structure_refs"
      ],
      "properties": {
        "evidence_ids": {
          "type": "array",
          "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
          "minItems": 1
        },

        "fingerprint_refs": {
          "type": "array",
          "items": { "type": "string", "minLength": 1 },
          "minItems": 0
        },

        "runtime_alignment_refs": {
          "type": "array",
          "items": { "type": "string", "minLength": 1 },
          "minItems": 0
        },

        "structure_refs": {
          "type": "array",
          "items": { "type": "string", "minLength": 1 },
          "minItems": 0
        }
      },
      "additionalProperties": true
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
          "artifact_locator": { "type": "object" }
        },
        "additionalProperties": true
      }
    },

    "created_at": {
      "type": "string",
      "format": "date-time"
    }
  },

  "additionalProperties": true
}
```

## Source lines 8153–8335 (python)

```python
import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError


def _schema_path(name: str) -> Path:
    base = Path(__file__).resolve().parents[1] / "schema" / "schemas"
    return base / name


def _load_schema(name: str) -> dict:
    return json.loads(_schema_path(name).read_text(encoding="utf-8"))


def test_identity_object_schema_is_valid_jsonschema():
    schema = _load_schema("identity_object.schema.json")
    Draft202012Validator.check_schema(schema)


def test_identity_object_minimal_valid_instance_passes():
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
        "stop_state": "RESOLVED",
        "identity_confidence": "CONFIRMED",
        "safe_for_action": "SAFE_FOR_ACTION",
        "identity_components": {
            "title": "Example Movie",
            "release_year": 2000,
            "cut_descriptor_id": "blake3:" + "d" * 64
        },
        "cut_descriptor_id": "blake3:" + "d" * 64,
        "evidence_ids": ["blake3:" + "e" * 64],
        "evidence_gap_ids": [],
        "determinism_envelope": {
            "file_id": "blake3:" + "a" * 64,
            "extractors": [
                {"binary_hash": "blake3:" + "f" * 64, "config_hash": "blake3:" + "0" * 64}
            ],
            "schema_versions": {
                "IdentityObjectSchema": "1.0",
                "CutDescriptorSchema": "1.0"
            },
            "policy_snapshot_id": "blake3:" + "c" * 64,
            "evidence_snapshot_id": "blake3:" + "b" * 64,
            "model_hash": "NONE",
            "advisory_retrieval_set_id": "NONE"
        },
        "citations": [
            {"evidence_id": "blake3:" + "e" * 64, "probe_id_or_claim_type": "runtime_seconds"}
        ],
        "rejected_hypotheses": [],
        "created_at": "2026-01-31T00:00:00Z"
    }

    errors = sorted(v.iter_errors(obj), key=lambda e: e.path)
    assert errors == []


def test_identity_object_missing_required_field_hard_fails():
    schema = _load_schema("identity_object.schema.json")
    v = Draft202012Validator(schema)

    obj = {
        "schema_version": "IdentityObjectSchema:1.0",
        # missing identity_object_id (required)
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
        "created_at": "2026-01-31T00:00:00Z"
    }

    with pytest.raises(ValidationError):
        v.validate(obj)


def test_identity_object_unknown_schema_version_hard_fails():
    schema = _load_schema("identity_object.schema.json")
    v = Draft202012Validator(schema)

    obj = {
        "schema_version": "IdentityObjectSchema:999.0",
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
            "schema_versions": {"IdentityObjectSchema": "999.0"},
            "policy_snapshot_id": "blake3:" + "c" * 64,
            "evidence_snapshot_id": "blake3:" + "b" * 64,
            "model_hash": "NONE",
            "advisory_retrieval_set_id": "NONE"
        },
        "citations": [{"evidence_id": "blake3:" + "e" * 64, "probe_id_or_claim_type": "x"}],
        "rejected_hypotheses": [],
        "created_at": "2026-01-31T00:00:00Z"
    }

    with pytest.raises(ValidationError):
        v.validate(obj)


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
    assert errors == []
```

## Source lines 8339–8467 (python)

```python
import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError


def _schema_path(name: str) -> Path:
    base = Path(__file__).resolve().parents[1] / "schema" / "schemas"
    return base / name


def _load_schema(name: str) -> dict:
    return json.loads(_schema_path(name).read_text(encoding="utf-8"))


def test_cut_descriptor_schema_is_valid_jsonschema():
    schema = _load_schema("cut_descriptor.schema.json")
    Draft202012Validator.check_schema(schema)


def test_cut_descriptor_minimal_valid_instance_passes():
    schema = _load_schema("cut_descriptor.schema.json")
    v = Draft202012Validator(schema)

    obj = {
        "schema_version": "CutDescriptorSchema:1.0",
        "cut_descriptor_id": "blake3:" + "d" * 64,
        "evidence_snapshot_id": "blake3:" + "b" * 64,
        "policy_snapshot_id": "blake3:" + "c" * 64,
        "stop_state": "RESOLVED",
        "cut_kind": "THEATRICAL",
        "identity_defining": True,
        "boundary_basis": {
          "evidence_ids": ["blake3:" + "e" * 64],
          "fingerprint_refs": [],
          "runtime_alignment_refs": [],
          "structure_refs": []
        },
        "citations": [
            {"evidence_id": "blake3:" + "e" * 64, "probe_id_or_claim_type": "stream_topology"}
        ],
        "created_at": "2026-01-31T00:00:00Z"
    }

    errors = sorted(v.iter_errors(obj), key=lambda e: e.path)
    assert errors == []


def test_cut_descriptor_missing_required_field_hard_fails():
    schema = _load_schema("cut_descriptor.schema.json")
    v = Draft202012Validator(schema)

    obj = {
        "schema_version": "CutDescriptorSchema:1.0",
        # missing cut_descriptor_id
        "evidence_snapshot_id": "blake3:" + "b" * 64,
        "policy_snapshot_id": "blake3:" + "c" * 64,
        "stop_state": "UNKNOWN",
        "cut_kind": "UNKNOWN",
        "identity_defining": True,
        "boundary_basis": {
          "evidence_ids": ["blake3:" + "e" * 64],
          "fingerprint_refs": [],
          "runtime_alignment_refs": [],
          "structure_refs": []
        },
        "citations": [{"evidence_id": "blake3:" + "e" * 64, "probe_id_or_claim_type": "x"}],
        "created_at": "2026-01-31T00:00:00Z"
    }

    with pytest.raises(ValidationError):
        v.validate(obj)


def test_cut_descriptor_unknown_schema_version_hard_fails():
    schema = _load_schema("cut_descriptor.schema.json")
    v = Draft202012Validator(schema)

    obj = {
        "schema_version": "CutDescriptorSchema:999.0",
        "cut_descriptor_id": "blake3:" + "d" * 64,
        "evidence_snapshot_id": "blake3:" + "b" * 64,
        "policy_snapshot_id": "blake3:" + "c" * 64,
        "stop_state": "UNKNOWN",
        "cut_kind": "UNKNOWN",
        "identity_defining": True,
        "boundary_basis": {
          "evidence_ids": ["blake3:" + "e" * 64],
          "fingerprint_refs": [],
          "runtime_alignment_refs": [],
          "structure_refs": []
        },
        "citations": [{"evidence_id": "blake3:" + "e" * 64, "probe_id_or_claim_type": "x"}],
        "created_at": "2026-01-31T00:00:00Z"
    }

    with pytest.raises(ValidationError):
        v.validate(obj)


def test_cut_descriptor_allows_unknown_optional_fields_but_still_validates():
    schema = _load_schema("cut_descriptor.schema.json")
    v = Draft202012Validator(schema)

    obj = {
        "schema_version": "CutDescriptorSchema:1.0",
        "cut_descriptor_id": "blake3:" + "d" * 64,
        "evidence_snapshot_id": "blake3:" + "b" * 64,
        "policy_snapshot_id": "blake3:" + "c" * 64,
        "stop_state": "UNKNOWN",
        "cut_kind": "UNKNOWN",
        "identity_defining": True,
        "boundary_basis": {
          "evidence_ids": ["blake3:" + "e" * 64],
          "fingerprint_refs": [],
          "runtime_alignment_refs": [],
          "structure_refs": []
        },
        "citations": [{"evidence_id": "blake3:" + "e" * 64, "probe_id_or_claim_type": "x"}],
        "created_at": "2026-01-31T00:00:00Z",
        "future_field": "ignored"
    }

    errors = sorted(v.iter_errors(obj), key=lambda e: e.path)
    assert errors == []
```

## Source lines 8508–8510 (bash)

```bash
.venv/bin/python -c "import jsonschema; from jsonschema import Draft202012Validator; print('ok', jsonschema.__version__)"
```

## Source lines 8522–8527 (json)

```json
{
  "python.defaultInterpreterPath": "${workspaceFolder}/.venv/bin/python",
  "python.analysis.extraPaths": ["${workspaceFolder}/src"]
}
```

## Source lines 8573–8575 (untyped)

```
.../aletheia-forensis/.venv/bin/python
```

## Source lines 8591–8593 (untyped)

```
.vscode/settings.json
```

## Source lines 8597–8602 (json)

```json
{
  "python.defaultInterpreterPath": "${workspaceFolder}/.venv/bin/python",
  "python.analysis.extraPaths": ["${workspaceFolder}/src"]
}
```

## Source lines 8609–8613 (bash)

```bash
which python
python -c "import sys; print(sys.executable)"
python -c "import jsonschema; from jsonschema import Draft202012Validator; print('jsonschema ok')"
```

## Source lines 8627–8629 (py)

```py
_load_schema("cut_descriptor.schema.json")
```

## Source lines 8681–8683 (untyped)

```
src/aletheia_forensis/identity/ids.py
```

## Source lines 8766–8769 (untyped)

```
src/aletheia_forensis/ids/primitives.py
src/aletheia_forensis/util/canonical_json.py
```

## Source lines 8783–8785 (untyped)

```
src/aletheia_forensis/tests/test_identity_ids.py
```

## Source lines 8894–8918 (untyped)

```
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
```
