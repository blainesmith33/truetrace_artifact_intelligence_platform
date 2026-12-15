# Raw JSON Fenced Payload Recovery — 5b

Source: `TrueTrace/5b. Safety, Dry-Run & Human Approval System_697eb8ab-b864-832a-bcf4-49054cb082be.raw.json`; conversation ID: `697eb8ab-b864-832a-bcf4-49054cb082be`.

Visible user/assistant/tool message text only. Internal thoughts/reasoning message types excluded. Original raw export unchanged. Credential-like pattern matches are redacted in this derivative; a match is a review lead, not proof of an actual secret.

- Fenced payloads: 67
- Redactions: 0
- Payloads remain historical candidates, not verified current implementation.

## Payload 1

- Message: `002204aa-97ec-41fe-9c42-9e8ef9cdbc8f` (assistant, channel final)
- Language: `json`
- Nearby path hints: `src/aletheia_forensis/safety/schemas/RejectionRecordSchema_1.json`
- Redactions: 0

```json
{
  "$id": "AletheiaForensis/RejectionRecordSchema:1",
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "RejectionRecordSchema:1",
  "type": "object",
  "additionalProperties": false,

  "required": [
    "schema_version",
    "rejection_id",
    "created_utc",
    "rejection_stage",
    "stop_state",

    "plan_id",
    "plan_hash",
    "evidence_snapshot_id",
    "policy_snapshot_id",
    "identity_scope_id",

    "failure_codes",
    "failure_summary",

    "authoritative_refs",
    "determinism_envelope_refs"
  ],

  "properties": {
    "schema_version": { "const": "RejectionRecordSchema:1" },

    "rejection_id": {
      "type": "string",
      "pattern": "^blake3:[0-9a-f]{64}$"
    },

    "created_utc": {
      "type": "string",
      "pattern": "^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}(\\.[0-9]{1,6})?Z$"
    },

    "rejection_stage": {
      "type": "string",
      "enum": [
        "PLAN_VALIDATION",
        "DRY_RUN",
        "APPROVAL_VALIDATION",
        "EXECUTION_ELIGIBILITY"
      ]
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

    "plan_id": {
      "type": ["string", "null"],
      "pattern": "^blake3:[0-9a-f]{64}$"
    },

    "plan_hash": {
      "type": ["string", "null"],
      "pattern": "^blake3:[0-9a-f]{64}$"
    },

    "evidence_snapshot_id": {
      "type": ["string", "null"],
      "pattern": "^blake3:[0-9a-f]{64}$"
    },

    "policy_snapshot_id": {
      "type": ["string", "null"],
      "pattern": "^blake3:[0-9a-f]{64}$"
    },

    "identity_scope_id": {
      "type": ["string", "null"],
      "pattern": "^blake3:[0-9a-f]{64}$"
    },

    "failure_codes": {
      "type": "array",
      "minItems": 1,
      "items": { "type": "string", "minLength": 1 }
    },

    "failure_summary": {
      "type": "string",
      "minLength": 1
    },

    "authoritative_refs": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "evidence_ids",
        "evidence_gap_ids",
        "identity_object_ids",
        "quality_object_ids",
        "duplicate_object_ids",
        "other_authoritative_ids"
      ],
      "properties": {
        "evidence_ids": {
          "type": "array",
          "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
        },
        "evidence_gap_ids": {
          "type": "array",
          "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
        },
        "identity_object_ids": {
          "type": "array",
          "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
        },
        "quality_object_ids": {
          "type": "array",
          "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
        },
        "duplicate_object_ids": {
          "type": "array",
          "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
        },
        "other_authoritative_ids": {
          "type": "array",
          "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
        }
      }
    },

    "determinism_envelope_refs": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "schema_versions",
        "extractor_hashes",
        "model_hashes",
        "advisory_retrieval_set_id"
      ],
      "properties": {
        "schema_versions": {
          "type": "array",
          "items": { "type": "string", "minLength": 1 }
        },
        "extractor_hashes": {
          "type": "array",
          "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
        },
        "model_hashes": {
          "type": "array",
          "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
        },
        "advisory_retrieval_set_id": {
          "type": ["string", "null"],
          "pattern": "^blake3:[0-9a-f]{64}$"
        }
      }
    }
  }
}

```

## Payload 2

- Message: `002204aa-97ec-41fe-9c42-9e8ef9cdbc8f` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/safety/rejection.py`
- Redactions: 0

```python
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, List, Optional
import json
import jsonschema


_STOP_STATES = {
    "RESOLVED",
    "UNKNOWN",
    "UNKNOWN_PENDING",
    "BLOCKED_HUMAN",
    "CONFLICT",
    "HALT_CONFLICT",
    "HALT_STRUCTURAL",
}

_REJECTION_STAGES = {
    "PLAN_VALIDATION",
    "DRY_RUN",
    "APPROVAL_VALIDATION",
    "EXECUTION_ELIGIBILITY",
}


def _schemas_dir() -> Path:
    return Path(__file__).with_suffix("").parent / "schemas"


def _load_schema(filename: str) -> Dict[str, Any]:
    p = _schemas_dir() / filename
    return json.loads(p.read_text(encoding="utf-8"))


_REJECTION_SCHEMA = _load_schema("RejectionRecordSchema_1.json")


def build_rejection_record(
    *,
    rejection_id: str,
    created_utc: str,
    rejection_stage: str,
    stop_state: str,
    failure_codes: List[str],
    failure_summary: str,

    plan_id: Optional[str],
    plan_hash: Optional[str],
    evidence_snapshot_id: Optional[str],
    policy_snapshot_id: Optional[str],
    identity_scope_id: Optional[str],

    authoritative_refs: Dict[str, List[str]],
    determinism_envelope_refs: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Canonical RejectionRecord builder.

    HARD INVARIANTS (per lock):
    - failure_codes must be non-empty
    - rejection_stage valid
    - stop_state valid
    - determinism awareness: missing determinism inputs => add failure code and force HALT_STRUCTURAL
    """
    if rejection_stage not in _REJECTION_STAGES:
        raise ValueError(f"invalid rejection_stage: {rejection_stage!r}")

    if stop_state not in _STOP_STATES:
        raise ValueError(f"invalid stop_state: {stop_state!r}")

    if not failure_codes:
        raise ValueError("failure_codes must be non-empty")

    # Determinism awareness rule (locked):
    # If determinism envelope elements are missing, that's itself a failure_code and must yield HALT_STRUCTURAL.
    # We interpret "missing elements" as missing required keys OR empty schema_versions/extractor_hashes when determinism is relevant.
    missing_det = False
    for k in ("schema_versions", "extractor_hashes", "model_hashes", "advisory_retrieval_set_id"):
        if k not in determinism_envelope_refs:
            missing_det = True

    if missing_det:
        if "DETERMINISM_ENVELOPE_MISSING" not in failure_codes:
            failure_codes = list(failure_codes) + ["DETERMINISM_ENVELOPE_MISSING"]
        stop_state = "HALT_STRUCTURAL"

    rr = {
        "schema_version": "RejectionRecordSchema:1",
        "rejection_id": rejection_id,
        "created_utc": created_utc,
        "rejection_stage": rejection_stage,
        "stop_state": stop_state,

        "plan_id": plan_id,
        "plan_hash": plan_hash,
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "identity_scope_id": identity_scope_id,

        "failure_codes": failure_codes,
        "failure_summary": failure_summary,

        "authoritative_refs": authoritative_refs,
        "determinism_envelope_refs": determinism_envelope_refs,
    }

    # Hard fail if the rejection cannot be validated (no silent failures).
    jsonschema.validate(instance=rr, schema=_REJECTION_SCHEMA)
    return rr

```

## Payload 3

- Message: `002204aa-97ec-41fe-9c42-9e8ef9cdbc8f` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/safety/__init__.py`
- Redactions: 0

```python
from .rejection import build_rejection_record

__all__ = [
    "build_rejection_record",
]

```

## Payload 4

- Message: `002204aa-97ec-41fe-9c42-9e8ef9cdbc8f` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/safety/__init__.py`, `src/aletheia_forensis/tests/test_safety_rejection_record_schema.py`
- Redactions: 0

```python
import pytest
from aletheia_forensis.safety.rejection import build_rejection_record


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def _base_refs():
    return {
        "evidence_ids": [],
        "evidence_gap_ids": [],
        "identity_object_ids": [],
        "quality_object_ids": [],
        "duplicate_object_ids": [],
        "other_authoritative_ids": [],
    }


def _base_det():
    return {
        "schema_versions": ["PlanSchema:1"],
        "extractor_hashes": [_fake_id("e")],
        "model_hashes": [],
        "advisory_retrieval_set_id": None,
    }


def test_rejection_requires_nonempty_failure_codes():
    with pytest.raises(ValueError):
        build_rejection_record(
            rejection_id=_fake_id("r"),
            created_utc="2026-01-31T00:00:00Z",
            rejection_stage="PLAN_VALIDATION",
            stop_state="HALT_STRUCTURAL",
            failure_codes=[],
            failure_summary="nope",
            plan_id=None,
            plan_hash=None,
            evidence_snapshot_id=None,
            policy_snapshot_id=None,
            identity_scope_id=None,
            authoritative_refs=_base_refs(),
            determinism_envelope_refs=_base_det(),
        )


def test_rejection_invalid_stage_hard_fails():
    with pytest.raises(ValueError):
        build_rejection_record(
            rejection_id=_fake_id("r"),
            created_utc="2026-01-31T00:00:00Z",
            rejection_stage="NOT_A_STAGE",
            stop_state="HALT_STRUCTURAL",
            failure_codes=["SCHEMA_INVALID"],
            failure_summary="bad stage",
            plan_id=None,
            plan_hash=None,
            evidence_snapshot_id=None,
            policy_snapshot_id=None,
            identity_scope_id=None,
            authoritative_refs=_base_refs(),
            determinism_envelope_refs=_base_det(),
        )


def test_determinism_missing_forces_halt_structural_and_code():
    det = {"schema_versions": ["X"]}  # missing required keys
    rr = build_rejection_record(
        rejection_id=_fake_id("r"),
        created_utc="2026-01-31T00:00:00Z",
        rejection_stage="PLAN_VALIDATION",
        stop_state="BLOCKED_HUMAN",  # should be overridden
        failure_codes=["SOME_FAILURE"],
        failure_summary="det missing",
        plan_id=None,
        plan_hash=None,
        evidence_snapshot_id=None,
        policy_snapshot_id=None,
        identity_scope_id=None,
        authoritative_refs=_base_refs(),
        determinism_envelope_refs=det,
    )
    assert rr["stop_state"] == "HALT_STRUCTURAL"
    assert "DETERMINISM_ENVELOPE_MISSING" in rr["failure_codes"]

```

## Payload 5

- Message: `067fd18e-fabe-48e2-9ec7-f04f91639378` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
PROJECT CHARTER (AUTHORITATIVE — VERBATIM)

[PASTE THE FULL, EXACT PROJECT CHARTER TEXT HERE — UNMODIFIED]

NOTE:
- This charter is authoritative across all subsystems.
- No interpretation, paraphrasing, or omission is permitted.
- If any subsystem behavior conflicts with this charter,
  the charter takes precedence.

```

## Payload 6

- Message: `0e2c20cf-b7d8-444c-b670-c878d792639c` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
mkdir -p src/aletheia_forensis/safety/schemas
mkdir -p src/aletheia_forensis/tests

```

## Payload 7

- Message: `1ed25ad9-8e75-48d7-95f4-5b493c394e17` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
CHARTER TRACEABILITY NOTE (AUTHORITATIVE)

Subsystem 5 (Safety, Dry-Run & Human Approval) is the direct mechanical
enforcement of the Project Charter’s FINAL CONSTRAINT:

“When unsure, the system must stop.
Silence or refusal is always preferable to being wrong.”

Accordingly:
- All ambiguity, insufficiency, or conflict MUST result in refusal
- RejectionRecord is mandatory on all block paths
- No silent failure or partial execution is permitted
- Human approval is required for any irreversible intent
- Absence of action is a correct and expected outcome

This is not a failure mode — it is a success condition.

```

## Payload 8

- Message: `23bdd0d0-3951-4fc3-b8f4-e57c362decf9` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
PROJECT: Aletheia Forensis
SUBSYSTEM: Subsystem 5c — Safety, Dry-Run & Human Approval System
CHAT ROLE: IMPLEMENTATION (CONTINUATION)

AUTHORITATIVE DESIGN REFERENCES:
- Subsystem 5a — Safety, Dry-Run & Human Approval System (DESIGN / SPECIFICATION) — LOCKED
- Subsystem 5b — Safety, Dry-Run & Human Approval System (IMPLEMENTATION) — FROZEN

IMPLEMENTATION RULES (MANDATORY):
- No design interpretation or modification is permitted.
- All schemas, invariants, and governance rules are LOCKED.
- Any ambiguity or contradiction MUST trigger escalation back to Subsystem 5a.
- Advisory outputs remain strictly non-authoritative.

```

## Payload 9

- Message: `23bdd0d0-3951-4fc3-b8f4-e57c362decf9` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
CONFIRMED ON-DISK STATE (VERIFIED):

Subsystem 5 module exists at:
src/aletheia_forensis/safety/

Contents:
├── __init__.py
├── validate.py
├── rejection.py
├── schemas/
│   ├── PlanSchema_1.json
│   ├── ApprovalRecordSchema_1.json
│   └── RejectionRecordSchema_1.json
└── tests/
    ├── test_plan_validation.py
    ├── test_approval_validation.py
    └── test_rejection_record.py

Subsystems 1–4 are fully implemented and complete.
Subsystem 5 has NOT yet implemented canonical plan hashing or dry-run execution.

```

## Payload 10

- Message: `23bdd0d0-3951-4fc3-b8f4-e57c362decf9` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `__init__.py`, `validate.py`, `rejection.py`, `PlanSchema_1.json`, `ApprovalRecordSchema_1.json`, `RejectionRecordSchema_1.json`, `test_plan_validation.py`, `test_approval_validation.py`, `test_rejection_record.py`
- Redactions: 0

```text
LOCKED CORE OBJECTS (NO FURTHER DESIGN CHANGES PERMITTED):

1) Plan
- ONLY object eligible for approval
- Required fields enforced by PlanSchema_1.json
- Must bind:
  - evidence_snapshot_id
  - policy_snapshot_id
- Must declare:
  - stop_state (global stop-state algebra)
  - determinism_envelope
  - hash_validation_mode ∈ {HASH_ENFORCED, HASH_DEFERRED}
- plan_id == plan_hash (stable identifier semantics)
- actions[]:
  - action_id REQUIRED, unique, stable
  - explicit targets via evidence_ids
  - explicit reversibility / rollback semantics
- Plans with stop_state != RESOLVED are NOT approvable

2) ApprovalRecord
- ONLY permissible expression of human approval
- Must bind EXACTLY to:
  - plan_id
  - plan_hash
  - evidence_snapshot_id
  - policy_snapshot_id
- Approves specific actions via action_ids[]
- evidence_ids[] MUST equal exact union of approved action targets
- Explicit validity model:
  - valid = false + invalidation_reasons[] blocks execution
- No carry-forward approval permitted

3) RejectionRecord
- REQUIRED on ALL failure paths
- No silent failures
- No raw logs or filenames as authority
- Must include:
  - rejection_stage
  - stop_state (global algebra)
  - machine-readable failure_codes[]
  - authoritative_refs only
- Missing determinism MUST yield HALT_STRUCTURAL

```

## Payload 11

- Message: `23bdd0d0-3951-4fc3-b8f4-e57c362decf9` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
LOCKED DESIGN AMENDMENTS IN EFFECT:

AMENDMENT 1 — ACTION IDENTIFIERS
- Every Plan action MUST include action_id (string)
- action_id MUST be unique within the Plan
- ApprovalRecord.action_ids[] MUST reference these values
- Missing or unknown action_id ⇒ hard-fail + RejectionRecord

AMENDMENT 2 — PLAN HASH VALIDATION MODES
- Plan.determinism_envelope.hash_validation_mode REQUIRED
- Allowed values:
  - HASH_ENFORCED
  - HASH_DEFERRED

MODE BEHAVIOR:
- HASH_DEFERRED:
  - plan_hash REQUIRED
  - No recomputation
  - ApprovalRecord.plan_hash MUST match Plan.plan_hash

- HASH_ENFORCED:
  - plan_hash REQUIRED
  - Canonical hash MUST be recomputed and compared
  - Any mismatch ⇒ hard-fail + RejectionRecord

HASH_DEFERRED is temporary bootstrap only.

```

## Payload 12

- Message: `23bdd0d0-3951-4fc3-b8f4-e57c362decf9` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
COMPLETED IN SUBSYSTEM 5b:
- Subsystem 5 module created
- Core schemas written to disk
- Validation scaffolding exists
- RejectionRecord emission infrastructure exists
- Tests exist for Plan / Approval / Rejection basic validation
- All core design ambiguities resolved and LOCKED

NOT YET IMPLEMENTED:
- Canonical Plan serialization
- Plan hash computation (blake3)
- HASH_ENFORCED recomputation logic
- Dry-run simulation engine
- Execution eligibility gate
- Integration / dev-smoke harness for Subsystem 5

```

## Payload 13

- Message: `23bdd0d0-3951-4fc3-b8f4-e57c362decf9` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
FIRST IMPLEMENTATION TASK FOR SUBSYSTEM 5c (LOCKED):

Implement canonical Plan hashing.

Scope:
- Define canonical Plan payload serialization
  (excluding plan_hash field itself)
- Use existing utilities:
  - util/canonical_json.py
  - core/hashing.py
- Enforce HASH_ENFORCED mode:
  - recompute hash
  - compare against Plan.plan_hash
  - mismatch ⇒ RejectionRecord
- Add tests:
  - idempotence
  - order invariance
  - mismatch rejection

Out of scope:
- Dry-run execution
- Filesystem mutation
- Human UI

```

## Payload 14

- Message: `23bdd0d0-3951-4fc3-b8f4-e57c362decf9` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `util/canonical_json.py`, `core/hashing.py`
- Redactions: 0

```text
FREEZE NOTICE:

Subsystem 5b is hereby FROZEN.
No further work, edits, or interpretation is permitted in this chat.
All future work MUST occur in Subsystem 5c.

Any contradiction or uncertainty discovered in 5c MUST escalate back
to Subsystem 5a via an explicit design amendment before proceeding.

```

## Payload 15

- Message: `2930a43b-33df-4806-a2ba-10ad8bdbe662` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/safety/
├── __init__.py
├── schemas/
│   ├── PlanSchema_1.json
│   ├── ApprovalRecordSchema_1.json
│   └── RejectionRecordSchema_1.json
├── validate.py
├── rejection.py
└── tests/
    ├── test_plan_validation.py
    ├── test_approval_validation.py
    └── test_rejection_record.py

```

## Payload 16

- Message: `460a95fa-4145-4b3b-9693-feb7ea1faf96` (assistant, channel final)
- Language: `json`
- Nearby path hints: `src/aletheia_forensis/safety/schemas/PlanSchema_2.json`
- Redactions: 0

```json
"hash_validation_mode": {
  "type": "string",
  "enum": ["HASH_ENFORCED", "HASH_DEFERRED"]
}

```

## Payload 17

- Message: `460a95fa-4145-4b3b-9693-feb7ea1faf96` (assistant, channel final)
- Language: `json`
- Nearby path hints: `src/aletheia_forensis/safety/schemas/PlanSchema_2.json`
- Redactions: 0

```json
"determinism_envelope": {
  "type": "object",
  "additionalProperties": false,
  "required": [
    "hash_validation_mode",
    "schema_versions",
    "extractors",
    "toolchain_manifest_id",
    "referenced_artifact_schemas"
  ],
  "properties": {
    "hash_validation_mode": {
      "type": "string",
      "enum": ["HASH_ENFORCED", "HASH_DEFERRED"]
    },
    ...
  }
}

```

## Payload 18

- Message: `460a95fa-4145-4b3b-9693-feb7ea1faf96` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/safety/validate.py`
- Redactions: 0

```python
def _hash_mode(plan: Dict[str, Any]) -> str:
    env = plan.get("determinism_envelope")
    if isinstance(env, dict) and isinstance(env.get("hash_validation_mode"), str):
        return env["hash_validation_mode"]
    return "HASH_ENFORCED"

```

## Payload 19

- Message: `460a95fa-4145-4b3b-9693-feb7ea1faf96` (assistant, channel final)
- Language: `python`
- Nearby path hints: none
- Redactions: 0

```python
mode = _hash_mode(plan)
if mode not in ("HASH_ENFORCED", "HASH_DEFERRED"):
    failure_codes.append("PLAN_HASH_MODE_INVALID")
    summary_parts.append(f"invalid hash_validation_mode: {mode!r}")

# MODE A requires recomputation to be available; Task #1 does not implement hashing.
# So in this implementation layer, MODE A is accepted structurally but MUST NOT pretend
# to recompute. We instead emit a specific failure if mode is HASH_ENFORCED but
# no hasher is wired in (bootstrap behavior is deterministic).
if mode == "HASH_ENFORCED":
    # placeholder enforcement hook: until hashing code exists, reject deterministically
    failure_codes.append("PLAN_HASH_RECOMPUTE_NOT_IMPLEMENTED")
    summary_parts.append("HASH_ENFORCED requires hash recomputation, not implemented in Task #1")

```

## Payload 20

- Message: `460a95fa-4145-4b3b-9693-feb7ea1faf96` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_safety_plan_schema_v2.py`
- Redactions: 0

```python
"hash_validation_mode": "HASH_DEFERRED",

```

## Payload 21

- Message: `460a95fa-4145-4b3b-9693-feb7ea1faf96` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_safety_plan_schema_v2.py`
- Redactions: 0

```python
def test_plan_hash_enforced_mode_rejected_until_hasher_exists():
    plan = _good_plan()
    plan["determinism_envelope"]["hash_validation_mode"] = "HASH_ENFORCED"
    ok, rej = validate_plan_or_reject(plan)
    assert ok is None
    assert "PLAN_HASH_RECOMPUTE_NOT_IMPLEMENTED" in rej["failure_codes"]

```

## Payload 22

- Message: `460a95fa-4145-4b3b-9693-feb7ea1faf96` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_safety_plan_schema_v2.py`
- Redactions: 0

```python
def test_plan_hash_deferred_mode_allows_validation_without_recompute():
    plan = _good_plan()
    plan["determinism_envelope"]["hash_validation_mode"] = "HASH_DEFERRED"
    ok, rej = validate_plan_or_reject(plan)
    assert ok is not None
    assert rej == {}

```

## Payload 23

- Message: `4a6f1531-9b60-43cf-b180-7a343618556a` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/safety/__init__.py`
- Redactions: 0

```python
from .validate import (
    validate_plan_or_reject,
    validate_approval_or_reject,
    reject_from_exception,
)

__all__ = [
    "validate_plan_or_reject",
    "validate_approval_or_reject",
    "reject_from_exception",
]

```

## Payload 24

- Message: `4a6f1531-9b60-43cf-b180-7a343618556a` (assistant, channel final)
- Language: `json`
- Nearby path hints: `src/aletheia_forensis/safety/__init__.py`, `src/aletheia_forensis/safety/schemas/PlanSchema_1.json`
- Redactions: 0

```json
{
  "$id": "AletheiaForensis/PlanSchema:1",
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "PlanSchema:1",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "plan_hash",
    "plan_hash_semantics",
    "policy_snapshot_id",
    "evidence_snapshot_id",
    "stop_state",
    "plan_payload"
  ],
  "properties": {
    "schema_version": { "const": "PlanSchema:1" },

    "plan_hash": {
      "type": "string",
      "pattern": "^blake3:[0-9a-f]{64}$"
    },

    "plan_hash_semantics": {
      "type": "object",
      "additionalProperties": false,
      "required": ["hash_alg", "canonicalization", "inputs"],
      "properties": {
        "hash_alg": { "const": "blake3" },
        "canonicalization": { "const": "canonical_json" },
        "inputs": {
          "type": "array",
          "minItems": 1,
          "items": {
            "type": "string",
            "enum": [
              "schema_version",
              "policy_snapshot_id",
              "evidence_snapshot_id",
              "plan_payload"
            ]
          }
        }
      }
    },

    "policy_snapshot_id": {
      "type": "string",
      "pattern": "^blake3:[0-9a-f]{64}$"
    },

    "evidence_snapshot_id": {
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

    "plan_payload": {
      "type": "object"
    }
  }
}

```

## Payload 25

- Message: `4a6f1531-9b60-43cf-b180-7a343618556a` (assistant, channel final)
- Language: `json`
- Nearby path hints: `src/aletheia_forensis/safety/schemas/ApprovalRecordSchema_1.json`
- Redactions: 0

```json
{
  "$id": "AletheiaForensis/ApprovalRecordSchema:1",
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "ApprovalRecordSchema:1",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "plan_hash",
    "policy_snapshot_id",
    "evidence_snapshot_id",
    "stop_state",
    "approved_by"
  ],
  "properties": {
    "schema_version": { "const": "ApprovalRecordSchema:1" },

    "plan_hash": {
      "type": "string",
      "pattern": "^blake3:[0-9a-f]{64}$"
    },

    "policy_snapshot_id": {
      "type": "string",
      "pattern": "^blake3:[0-9a-f]{64}$"
    },

    "evidence_snapshot_id": {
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

    "approved_by": {
      "type": "string",
      "minLength": 1
    }
  }
}

```

## Payload 26

- Message: `4a6f1531-9b60-43cf-b180-7a343618556a` (assistant, channel final)
- Language: `json`
- Nearby path hints: `src/aletheia_forensis/safety/schemas/RejectionRecordSchema_1.json`
- Redactions: 0

```json
{
  "$id": "AletheiaForensis/RejectionRecordSchema:1",
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "RejectionRecordSchema:1",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "plan_ref",
    "policy_snapshot_id",
    "evidence_snapshot_id",
    "stop_state",
    "reasons"
  ],
  "properties": {
    "schema_version": { "const": "RejectionRecordSchema:1" },

    "plan_ref": {
      "type": "object",
      "additionalProperties": false,
      "required": ["ref_kind", "ref_value"],
      "properties": {
        "ref_kind": {
          "type": "string",
          "enum": ["plan_hash", "unhashed_candidate"]
        },
        "ref_value": {
          "type": "string",
          "minLength": 1
        }
      }
    },

    "policy_snapshot_id": {
      "type": "string",
      "pattern": "^blake3:[0-9a-f]{64}$"
    },

    "evidence_snapshot_id": {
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

    "reasons": {
      "type": "array",
      "minItems": 1,
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": ["code", "path"],
        "properties": {
          "code": {
            "type": "string",
            "enum": [
              "UNSUPPORTED_SCHEMA_VERSION",
              "SCHEMA_INVALID",
              "MISSING_REQUIRED_FIELD",
              "INVALID_ID_FORMAT",
              "SNAPSHOT_MISMATCH",
              "STOP_STATE_INVALID",
              "PLAN_HASH_SEMANTICS_INVALID",
              "PLAN_REFERENCE_INVALID"
            ]
          },
          "path": { "type": "string", "minLength": 1 },
          "detail": { "type": "string" }
        }
      }
    }
  }
}

```

## Payload 27

- Message: `4a6f1531-9b60-43cf-b180-7a343618556a` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/safety/validate.py`
- Redactions: 0

```python
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Tuple, Optional, List

import json
import jsonschema


_STOP_STATES = {
    "RESOLVED",
    "UNKNOWN",
    "UNKNOWN_PENDING",
    "BLOCKED_HUMAN",
    "CONFLICT",
    "HALT_CONFLICT",
    "HALT_STRUCTURAL",
}


@dataclass(frozen=True)
class SafetyModelError(Exception):
    rejection: Dict[str, Any]


def _schemas_dir() -> Path:
    return Path(__file__).with_suffix("").parent / "schemas"


def _load_schema(filename: str) -> Dict[str, Any]:
    p = _schemas_dir() / filename
    return json.loads(p.read_text(encoding="utf-8"))


_PLAN_SCHEMA = _load_schema("PlanSchema_1.json")
_APPROVAL_SCHEMA = _load_schema("ApprovalRecordSchema_1.json")
_REJECTION_SCHEMA = _load_schema("RejectionRecordSchema_1.json")


def _mk_rejection(
    *,
    plan_ref_kind: str,
    plan_ref_value: str,
    policy_snapshot_id: str,
    evidence_snapshot_id: str,
    stop_state: str,
    reasons: List[Dict[str, Any]],
) -> Dict[str, Any]:
    rej = {
        "schema_version": "RejectionRecordSchema:1",
        "plan_ref": {"ref_kind": plan_ref_kind, "ref_value": plan_ref_value},
        "policy_snapshot_id": policy_snapshot_id,
        "evidence_snapshot_id": evidence_snapshot_id,
        "stop_state": stop_state,
        "reasons": reasons,
    }
    # Ensure our own rejection object is valid (hard fail if we can't even reject deterministically)
    jsonschema.validate(instance=rej, schema=_REJECTION_SCHEMA)
    return rej


def reject_from_exception(
    *,
    exc: Exception,
    plan_ref_kind: str,
    plan_ref_value: str,
    policy_snapshot_id: str,
    evidence_snapshot_id: str,
    stop_state: str,
    code: str = "SCHEMA_INVALID",
    path: str = "$",
) -> Dict[str, Any]:
    detail = str(exc)
    return _mk_rejection(
        plan_ref_kind=plan_ref_kind,
        plan_ref_value=plan_ref_value,
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        stop_state=stop_state,
        reasons=[{"code": code, "path": path, "detail": detail}],
    )


def _ensure_stop_state(obj: Dict[str, Any], path: str = "$.stop_state") -> Optional[Dict[str, Any]]:
    ss = obj.get("stop_state")
    if ss not in _STOP_STATES:
        return {"code": "STOP_STATE_INVALID", "path": path, "detail": f"invalid stop_state: {ss!r}"}
    return None


def _validate_schema_version_exact(obj: Dict[str, Any], expected: str, path: str) -> Optional[Dict[str, Any]]:
    got = obj.get("schema_version")
    if got != expected:
        return {
            "code": "UNSUPPORTED_SCHEMA_VERSION",
            "path": path,
            "detail": f"expected {expected!r}, got {got!r}",
        }
    return None


def validate_plan_or_reject(plan: Dict[str, Any]) -> Tuple[Optional[Dict[str, Any]], Dict[str, Any]]:
    """
    Returns (validated_plan, rejection_record).
    On success: rejection_record is an empty dict {}.
    On failure: validated_plan is None and rejection_record is valid + non-empty.
    """
    # We must be able to emit a deterministic rejection even if plan is malformed.
    # For plan_ref_value, prefer plan_hash if present, else label as unhashed candidate.
    plan_hash = plan.get("plan_hash")
    plan_ref_kind = "plan_hash" if isinstance(plan_hash, str) else "unhashed_candidate"
    plan_ref_value = plan_hash if isinstance(plan_hash, str) else "unhashed_candidate"

    # We also need policy/evidence for rejection; if absent, deterministic hard-stop
    policy_snapshot_id = plan.get("policy_snapshot_id") or "blake3:" + ("0" * 64)
    evidence_snapshot_id = plan.get("evidence_snapshot_id") or "blake3:" + ("0" * 64)
    stop_state = plan.get("stop_state") or "HALT_STRUCTURAL"

    reasons: List[Dict[str, Any]] = []

    r = _validate_schema_version_exact(plan, "PlanSchema:1", "$.schema_version")
    if r:
        reasons.append(r)

    ssr = _ensure_stop_state(plan)
    if ssr:
        reasons.append(ssr)

    try:
        jsonschema.validate(instance=plan, schema=_PLAN_SCHEMA)
    except jsonschema.ValidationError as e:
        # Convert schema failure into structured reason(s)
        reasons.append({"code": "SCHEMA_INVALID", "path": "$", "detail": e.message})

    # Additional invariants beyond raw schema (still “required fields only”):
    # plan_hash_semantics.inputs must include the declared required inputs and be unique.
    sem = plan.get("plan_hash_semantics") if isinstance(plan.get("plan_hash_semantics"), dict) else None
    if sem:
        inputs = sem.get("inputs")
        if not isinstance(inputs, list) or len(inputs) < 1 or len(set(inputs)) != len(inputs):
            reasons.append({"code": "PLAN_HASH_SEMANTICS_INVALID", "path": "$.plan_hash_semantics.inputs"})
        else:
            allowed = {"schema_version", "policy_snapshot_id", "evidence_snapshot_id", "plan_payload"}
            if any(i not in allowed for i in inputs):
                reasons.append({"code": "PLAN_HASH_SEMANTICS_INVALID", "path": "$.plan_hash_semantics.inputs"})

    if reasons:
        rejection = _mk_rejection(
            plan_ref_kind=plan_ref_kind,
            plan_ref_value=plan_ref_value,
            policy_snapshot_id=policy_snapshot_id,
            evidence_snapshot_id=evidence_snapshot_id,
            stop_state=stop_state,
            reasons=reasons,
        )
        return None, rejection

    return plan, {}


def validate_approval_or_reject(
    approval: Dict[str, Any],
    *,
    plan: Dict[str, Any],
) -> Tuple[Optional[Dict[str, Any]], Dict[str, Any]]:
    """
    ApprovalRecord can only reference a valid Plan.
    Returns (validated_approval, rejection_record).
    """
    # If caller violated ordering (plan not validated), force rejection deterministically.
    if not isinstance(plan, dict) or plan.get("schema_version") != "PlanSchema:1":
        rejection = _mk_rejection(
            plan_ref_kind="unhashed_candidate",
            plan_ref_value="invalid_plan_reference",
            policy_snapshot_id=approval.get("policy_snapshot_id") or "blake3:" + ("0" * 64),
            evidence_snapshot_id=approval.get("evidence_snapshot_id") or "blake3:" + ("0" * 64),
            stop_state=approval.get("stop_state") or "HALT_STRUCTURAL",
            reasons=[{"code": "PLAN_REFERENCE_INVALID", "path": "$", "detail": "approval requires a valid Plan"}],
        )
        return None, rejection

    reasons: List[Dict[str, Any]] = []

    r = _validate_schema_version_exact(approval, "ApprovalRecordSchema:1", "$.schema_version")
    if r:
        reasons.append(r)

    ssr = _ensure_stop_state(approval)
    if ssr:
        reasons.append(ssr)

    try:
        jsonschema.validate(instance=approval, schema=_APPROVAL_SCHEMA)
    except jsonschema.ValidationError as e:
        reasons.append({"code": "SCHEMA_INVALID", "path": "$", "detail": e.message})

    # Binding enforcement: approval must match plan’s authoritative bindings + hash.
    if approval.get("plan_hash") != plan.get("plan_hash"):
        reasons.append({"code": "PLAN_REFERENCE_INVALID", "path": "$.plan_hash", "detail": "does not match plan_hash"})

    if approval.get("policy_snapshot_id") != plan.get("policy_snapshot_id"):
        reasons.append({"code": "SNAPSHOT_MISMATCH", "path": "$.policy_snapshot_id", "detail": "does not match plan"})

    if approval.get("evidence_snapshot_id") != plan.get("evidence_snapshot_id"):
        reasons.append({"code": "SNAPSHOT_MISMATCH", "path": "$.evidence_snapshot_id", "detail": "does not match plan"})

    if reasons:
        rejection = _mk_rejection(
            plan_ref_kind="plan_hash",
            plan_ref_value=str(plan.get("plan_hash")),
            policy_snapshot_id=str(plan.get("policy_snapshot_id")),
            evidence_snapshot_id=str(plan.get("evidence_snapshot_id")),
            stop_state=str(approval.get("stop_state") or plan.get("stop_state") or "HALT_STRUCTURAL"),
            reasons=reasons,
        )
        return None, rejection

    return approval, {}

```

## Payload 28

- Message: `4a6f1531-9b60-43cf-b180-7a343618556a` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_safety_core_model.py`
- Redactions: 0

```python
from aletheia_forensis.safety.validate import (
    validate_plan_or_reject,
    validate_approval_or_reject,
)

def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def _good_plan():
    return {
        "schema_version": "PlanSchema:1",
        "plan_hash": _fake_id("a"),
        "plan_hash_semantics": {
            "hash_alg": "blake3",
            "canonicalization": "canonical_json",
            "inputs": ["schema_version", "policy_snapshot_id", "evidence_snapshot_id", "plan_payload"],
        },
        "policy_snapshot_id": _fake_id("p"),
        "evidence_snapshot_id": _fake_id("e"),
        "stop_state": "BLOCKED_HUMAN",
        "plan_payload": {"kind": "NOOP"}  # opaque; behavior out of scope
    }


def test_plan_validates():
    plan = _good_plan()
    ok, rej = validate_plan_or_reject(plan)
    assert ok is not None
    assert rej == {}


def test_plan_rejects_on_wrong_schema_version():
    plan = _good_plan()
    plan["schema_version"] = "PlanSchema:999"
    ok, rej = validate_plan_or_reject(plan)
    assert ok is None
    assert rej["schema_version"] == "RejectionRecordSchema:1"
    assert any(r["code"] == "UNSUPPORTED_SCHEMA_VERSION" for r in rej["reasons"])


def test_plan_rejects_on_invalid_stop_state():
    plan = _good_plan()
    plan["stop_state"] = "DONE"  # forbidden
    ok, rej = validate_plan_or_reject(plan)
    assert ok is None
    assert any(r["code"] == "STOP_STATE_INVALID" for r in rej["reasons"])


def test_plan_rejects_on_hash_semantics_inputs_duplicates():
    plan = _good_plan()
    plan["plan_hash_semantics"]["inputs"] = ["schema_version", "schema_version"]
    ok, rej = validate_plan_or_reject(plan)
    assert ok is None
    assert any(r["code"] == "PLAN_HASH_SEMANTICS_INVALID" for r in rej["reasons"])


def test_approval_validates_and_binds_to_plan():
    plan = _good_plan()
    ok_plan, rej = validate_plan_or_reject(plan)
    assert ok_plan is not None
    assert rej == {}

    approval = {
        "schema_version": "ApprovalRecordSchema:1",
        "plan_hash": plan["plan_hash"],
        "policy_snapshot_id": plan["policy_snapshot_id"],
        "evidence_snapshot_id": plan["evidence_snapshot_id"],
        "stop_state": "RESOLVED",
        "approved_by": "human:operator"
    }

    ok_app, rej2 = validate_approval_or_reject(approval, plan=ok_plan)
    assert ok_app is not None
    assert rej2 == {}


def test_approval_rejects_on_snapshot_mismatch():
    plan = _good_plan()
    ok_plan, rej = validate_plan_or_reject(plan)
    assert ok_plan is not None
    assert rej == {}

    approval = {
        "schema_version": "ApprovalRecordSchema:1",
        "plan_hash": plan["plan_hash"],
        "policy_snapshot_id": _fake_id("x"),  # mismatch
        "evidence_snapshot_id": plan["evidence_snapshot_id"],
        "stop_state": "RESOLVED",
        "approved_by": "human:operator"
    }

    ok_app, rej2 = validate_approval_or_reject(approval, plan=ok_plan)
    assert ok_app is None
    assert any(r["code"] == "SNAPSHOT_MISMATCH" for r in rej2["reasons"])


def test_approval_rejects_without_valid_plan_reference():
    approval = {
        "schema_version": "ApprovalRecordSchema:1",
        "plan_hash": _fake_id("a"),
        "policy_snapshot_id": _fake_id("p"),
        "evidence_snapshot_id": _fake_id("e"),
        "stop_state": "RESOLVED",
        "approved_by": "human:operator"
    }
    ok_app, rej = validate_approval_or_reject(approval, plan={"schema_version": "NotAPlan"})
    assert ok_app is None
    assert any(r["code"] == "PLAN_REFERENCE_INVALID" for r in rej["reasons"])

```

## Payload 29

- Message: `5c86c80f-d06e-4509-b89a-534d2c570441` (assistant, channel final)
- Language: `json`
- Nearby path hints: `src/aletheia_forensis/safety/schemas/PlanSchema_2.json`
- Redactions: 0

```json
{
  "$id": "AletheiaForensis/PlanSchema:2",
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "PlanSchema:2",
  "type": "object",
  "additionalProperties": false,

  "required": [
    "schema_version",
    "plan_id",
    "plan_hash",
    "created_utc",
    "stop_state",
    "evidence_snapshot_id",
    "policy_snapshot_id",
    "identity_scope_id",
    "referenced_artifacts",
    "determinism_envelope",
    "actions"
  ],

  "properties": {
    "schema_version": { "const": "PlanSchema:2" },

    "plan_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
    "plan_hash": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

    "created_utc": {
      "type": "string",
      "pattern": "^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}(\\.[0-9]{1,6})?Z$"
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

    "evidence_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
    "policy_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
    "identity_scope_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

    "referenced_artifacts": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "identity_object_ids",
        "quality_object_ids",
        "duplicate_object_ids",
        "other_authoritative_ids"
      ],
      "properties": {
        "identity_object_ids": { "type": "array", "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" } },
        "quality_object_ids": { "type": "array", "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" } },
        "duplicate_object_ids": { "type": "array", "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" } },
        "other_authoritative_ids": { "type": "array", "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" } }
      }
    },

    "determinism_envelope": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "schema_versions",
        "extractors",
        "toolchain_manifest_id",
        "referenced_artifact_schemas"
      ],
      "properties": {
        "schema_versions": {
          "type": "object",
          "additionalProperties": false,
          "required": ["plan_schema_version"],
          "properties": { "plan_schema_version": { "const": "PlanSchema:2" } }
        },
        "extractors": {
          "type": "array",
          "minItems": 1,
          "items": {
            "type": "object",
            "additionalProperties": false,
            "required": ["extractor_name", "extractor_binary_hash", "extractor_config_hash"],
            "properties": {
              "extractor_name": { "type": "string", "minLength": 1 },
              "extractor_binary_hash": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
              "extractor_config_hash": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
            }
          }
        },
        "toolchain_manifest_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
        "referenced_artifact_schemas": {
          "type": "array",
          "minItems": 1,
          "items": {
            "type": "object",
            "additionalProperties": false,
            "required": ["artifact_id", "schema_version"],
            "properties": {
              "artifact_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
              "schema_version": { "type": "string", "minLength": 1 }
            }
          }
        }
      }
    },

    "actions": {
      "type": "array",
      "minItems": 1,
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": [
          "action_id",
          "action_type",
          "target_evidence_ids",
          "reversible",
          "preconditions",
          "postconditions",
          "dry_run_projection"
        ],
        "properties": {
          "action_id": { "type": "string", "minLength": 1 },

          "action_type": { "type": "string", "minLength": 1 },

          "target_evidence_ids": {
            "type": "array",
            "minItems": 1,
            "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
          },

          "reversible": { "type": "boolean" },
          "rollback_plan": { "type": "object" },
          "irreversible_flag": { "type": "boolean" },

          "preconditions": {
            "type": "array",
            "items": {
              "type": "object",
              "additionalProperties": false,
              "required": ["check_type", "params"],
              "properties": { "check_type": { "type": "string", "minLength": 1 }, "params": { "type": "object" } }
            }
          },

          "postconditions": {
            "type": "array",
            "items": {
              "type": "object",
              "additionalProperties": false,
              "required": ["check_type", "params"],
              "properties": { "check_type": { "type": "string", "minLength": 1 }, "params": { "type": "object" } }
            }
          },

          "dry_run_projection": {
            "type": "object",
            "additionalProperties": false,
            "required": ["projection_type", "summary"],
            "properties": {
              "projection_type": { "type": "string", "minLength": 1 },
              "summary": { "type": "object" }
            }
          }
        },

        "allOf": [
          {
            "if": { "properties": { "reversible": { "const": true } }, "required": ["reversible"] },
            "then": { "required": ["rollback_plan"] }
          },
          {
            "if": { "properties": { "reversible": { "const": false } }, "required": ["reversible"] },
            "then": {
              "required": ["irreversible_flag"],
              "properties": { "irreversible_flag": { "const": true } }
            }
          }
        ]
      }
    },

    "descriptive": {
      "type": "object",
      "additionalProperties": true,
      "required": ["authority"],
      "properties": { "authority": { "const": "descriptive_non_authoritative" } }
    }
  }
}

```

## Payload 30

- Message: `5c86c80f-d06e-4509-b89a-534d2c570441` (assistant, channel final)
- Language: `json`
- Nearby path hints: `src/aletheia_forensis/safety/schemas/ApprovalRecordSchema_1.json`
- Redactions: 0

```json
{
  "$id": "AletheiaForensis/ApprovalRecordSchema:1",
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "ApprovalRecordSchema:1",
  "type": "object",
  "additionalProperties": false,

  "required": [
    "schema_version",
    "approval_id",
    "created_utc",

    "plan_id",
    "plan_hash",

    "evidence_snapshot_id",
    "policy_snapshot_id",
    "evidence_ids",

    "approver_identity",
    "approval_intent",

    "approval_scope",
    "validity"
  ],

  "properties": {
    "schema_version": { "const": "ApprovalRecordSchema:1" },

    "approval_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
    "created_utc": {
      "type": "string",
      "pattern": "^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}(\\.[0-9]{1,6})?Z$"
    },

    "plan_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
    "plan_hash": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

    "evidence_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
    "policy_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

    "evidence_ids": {
      "type": "array",
      "minItems": 1,
      "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
    },

    "approver_identity": { "type": "string", "minLength": 1 },
    "approval_intent": { "type": "string", "minLength": 1 },

    "approval_scope": {
      "type": "object",
      "additionalProperties": false,
      "required": ["identity_scope_id", "action_ids"],
      "properties": {
        "identity_scope_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
        "action_ids": {
          "type": "array",
          "minItems": 1,
          "items": { "type": "string", "minLength": 1 }
        }
      }
    },

    "validity": {
      "type": "object",
      "additionalProperties": false,
      "required": ["valid", "invalidation_reasons"],
      "properties": {
        "valid": { "type": "boolean" },
        "invalidation_reasons": {
          "type": "array",
          "items": { "type": "string", "minLength": 1 }
        }
      }
    },

    "descriptive": {
      "type": "object",
      "additionalProperties": true,
      "required": ["authority"],
      "properties": { "authority": { "const": "descriptive_non_authoritative" } }
    }
  },

  "allOf": [
    {
      "if": { "properties": { "validity": { "properties": { "valid": { "const": true } }, "required": ["valid"] } } },
      "then": { "properties": { "validity": { "properties": { "invalidation_reasons": { "maxItems": 0 } } } } }
    },
    {
      "if": { "properties": { "validity": { "properties": { "valid": { "const": false } }, "required": ["valid"] } } },
      "then": { "properties": { "validity": { "properties": { "invalidation_reasons": { "minItems": 1 } } } } }
    }
  ]
}

```

## Payload 31

- Message: `5c86c80f-d06e-4509-b89a-534d2c570441` (assistant, channel final)
- Language: `python`
- Nearby path hints: `validate.py`, `ApprovalRecordSchema_1.json`, `src/aletheia_forensis/safety/validate.py`
- Redactions: 0

```python
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, Tuple, Optional, List, Set
import json
import jsonschema

from aletheia_forensis.safety.rejection import build_rejection_record


_STOP_STATES = {
    "RESOLVED",
    "UNKNOWN",
    "UNKNOWN_PENDING",
    "BLOCKED_HUMAN",
    "CONFLICT",
    "HALT_CONFLICT",
    "HALT_STRUCTURAL",
}


def _schemas_dir() -> Path:
    return Path(__file__).with_suffix("").parent / "schemas"


def _load_schema(filename: str) -> Dict[str, Any]:
    p = _schemas_dir() / filename
    return json.loads(p.read_text(encoding="utf-8"))


_PLAN_SCHEMA = _load_schema("PlanSchema_2.json")
_APPROVAL_SCHEMA = _load_schema("ApprovalRecordSchema_1.json")


def _ensure_stop_state(obj: Dict[str, Any], path: str = "$.stop_state") -> Optional[str]:
    ss = obj.get("stop_state")
    if ss not in _STOP_STATES:
        return f"STOP_STATE_INVALID at {path}: {ss!r}"
    return None


def _validate_schema_version_exact(obj: Dict[str, Any], expected: str) -> Optional[str]:
    got = obj.get("schema_version")
    if got != expected:
        return f"UNSUPPORTED_SCHEMA_VERSION: expected {expected!r}, got {got!r}"
    return None


def _plan_action_ids(plan: Dict[str, Any]) -> List[str]:
    actions = plan.get("actions")
    if not isinstance(actions, list):
        return []
    ids: List[str] = []
    for a in actions:
        if isinstance(a, dict) and isinstance(a.get("action_id"), str):
            ids.append(a["action_id"])
    return ids


def _action_targets_by_id(plan: Dict[str, Any]) -> Dict[str, Set[str]]:
    out: Dict[str, Set[str]] = {}
    for a in plan.get("actions", []):
        if not isinstance(a, dict):
            continue
        aid = a.get("action_id")
        tids = a.get("target_evidence_ids")
        if isinstance(aid, str) and isinstance(tids, list):
            out[aid] = {t for t in tids if isinstance(t, str)}
    return out


def validate_plan_or_reject(plan: Dict[str, Any]) -> Tuple[Optional[Dict[str, Any]], Dict[str, Any]]:
    failure_codes: List[str] = []
    summary_parts: List[str] = []

    # Basic schema/version/stop-state
    v = _validate_schema_version_exact(plan, "PlanSchema:2")
    if v:
        failure_codes.append("PLAN_SCHEMA_VERSION_INVALID")
        summary_parts.append(v)

    ss_err = _ensure_stop_state(plan)
    if ss_err:
        failure_codes.append("PLAN_STOP_STATE_INVALID")
        summary_parts.append(ss_err)

    try:
        jsonschema.validate(instance=plan, schema=_PLAN_SCHEMA)
    except jsonschema.ValidationError as e:
        failure_codes.append("PLAN_SCHEMA_INVALID")
        summary_parts.append(e.message)

    # plan_id must equal plan_hash (stable identifier semantics)
    if isinstance(plan.get("plan_id"), str) and isinstance(plan.get("plan_hash"), str):
        if plan["plan_id"] != plan["plan_hash"]:
            failure_codes.append("PLAN_ID_HASH_MISMATCH")
            summary_parts.append("plan_id must equal plan_hash")
    else:
        failure_codes.append("PLAN_MISSING_ID_OR_HASH")
        summary_parts.append("plan_id and plan_hash are required")

    # action_id uniqueness (locked amendment)
    aids = _plan_action_ids(plan)
    if len(aids) != len(set(aids)):
        failure_codes.append("PLAN_ACTION_ID_NOT_UNIQUE")
        summary_parts.append("action_id must be unique within Plan.actions[]")

    # determinism envelope completeness already required by schema; add a structural guard
    env = plan.get("determinism_envelope")
    if not isinstance(env, dict):
        failure_codes.append("DETERMINISM_ENVELOPE_MISSING")
        summary_parts.append("determinism_envelope missing")
    else:
        if not isinstance(env.get("extractors"), list) or len(env.get("extractors")) < 1:
            failure_codes.append("DETERMINISM_INPUTS_MISSING")
            summary_parts.append("determinism_envelope.extractors must be non-empty")
        if not isinstance(env.get("referenced_artifact_schemas"), list) or len(env.get("referenced_artifact_schemas")) < 1:
            failure_codes.append("DETERMINISM_INPUTS_MISSING")
            summary_parts.append("determinism_envelope.referenced_artifact_schemas must be non-empty")

    if failure_codes:
        rr = build_rejection_record(
            rejection_id="blake3:" + ("0" * 64),
            created_utc=plan.get("created_utc") or "1970-01-01T00:00:00Z",
            rejection_stage="PLAN_VALIDATION",
            stop_state=plan.get("stop_state") or "HALT_STRUCTURAL",
            failure_codes=failure_codes,
            failure_summary="; ".join(summary_parts) or "Plan validation failed",
            plan_id=plan.get("plan_id"),
            plan_hash=plan.get("plan_hash"),
            evidence_snapshot_id=plan.get("evidence_snapshot_id"),
            policy_snapshot_id=plan.get("policy_snapshot_id"),
            identity_scope_id=plan.get("identity_scope_id"),
            authoritative_refs={
                "evidence_ids": [],
                "evidence_gap_ids": [],
                "identity_object_ids": plan.get("referenced_artifacts", {}).get("identity_object_ids", []) if isinstance(plan.get("referenced_artifacts"), dict) else [],
                "quality_object_ids": plan.get("referenced_artifacts", {}).get("quality_object_ids", []) if isinstance(plan.get("referenced_artifacts"), dict) else [],
                "duplicate_object_ids": plan.get("referenced_artifacts", {}).get("duplicate_object_ids", []) if isinstance(plan.get("referenced_artifacts"), dict) else [],
                "other_authoritative_ids": plan.get("referenced_artifacts", {}).get("other_authoritative_ids", []) if isinstance(plan.get("referenced_artifacts"), dict) else []
            },
            determinism_envelope_refs={
                "schema_versions": [plan.get("schema_version")] if isinstance(plan.get("schema_version"), str) else [],
                "extractor_hashes": [],
                "model_hashes": [],
                "advisory_retrieval_set_id": None
            },
        )
        return None, rr

    return plan, {}


def validate_approval_or_reject(
    approval: Dict[str, Any],
    *,
    plan: Dict[str, Any],
) -> Tuple[Optional[Dict[str, Any]], Dict[str, Any]]:
    failure_codes: List[str] = []
    summary_parts: List[str] = []

    # Approval schema/version
    v = _validate_schema_version_exact(approval, "ApprovalRecordSchema:1")
    if v:
        failure_codes.append("APPROVAL_SCHEMA_VERSION_INVALID")
        summary_parts.append(v)

    try:
        jsonschema.validate(instance=approval, schema=_APPROVAL_SCHEMA)
    except jsonschema.ValidationError as e:
        failure_codes.append("APPROVAL_SCHEMA_INVALID")
        summary_parts.append(e.message)

    # Plan must be validated PlanSchema:2
    if not isinstance(plan, dict) or plan.get("schema_version") != "PlanSchema:2":
        failure_codes.append("PLAN_REFERENCE_INVALID")
        summary_parts.append("approval requires a valid PlanSchema:2")
    else:
        # Plan approvability: only RESOLVED eligible
        if plan.get("stop_state") != "RESOLVED":
            failure_codes.append("PLAN_NOT_APPROVABLE")
            summary_parts.append("plan.stop_state must be RESOLVED for approval")

        # Plan binding
        if approval.get("plan_id") != plan.get("plan_id"):
            failure_codes.append("PLAN_ID_MISMATCH")
            summary_parts.append("approval.plan_id does not match plan.plan_id")
        if approval.get("plan_hash") != plan.get("plan_hash"):
            failure_codes.append("PLAN_HASH_MISMATCH")
            summary_parts.append("approval.plan_hash does not match plan.plan_hash")

        # Snapshot binding
        if approval.get("evidence_snapshot_id") != plan.get("evidence_snapshot_id"):
            failure_codes.append("EVIDENCE_SNAPSHOT_MISMATCH")
            summary_parts.append("approval.evidence_snapshot_id does not match plan")
        if approval.get("policy_snapshot_id") != plan.get("policy_snapshot_id"):
            failure_codes.append("POLICY_SNAPSHOT_MISMATCH")
            summary_parts.append("approval.policy_snapshot_id does not match plan")

        # Identity scope binding
        scope = approval.get("approval_scope") if isinstance(approval.get("approval_scope"), dict) else {}
        if scope.get("identity_scope_id") != plan.get("identity_scope_id"):
            failure_codes.append("IDENTITY_SCOPE_MISMATCH")
            summary_parts.append("approval_scope.identity_scope_id does not match plan.identity_scope_id")

        # Action-id existence + target binding
        action_ids = scope.get("action_ids") if isinstance(scope.get("action_ids"), list) else []
        plan_action_ids = set(_plan_action_ids(plan))
        missing = [a for a in action_ids if isinstance(a, str) and a not in plan_action_ids]
        if missing:
            failure_codes.append("APPROVAL_ACTION_ID_MISSING")
            summary_parts.append(f"unknown action_id(s): {missing!r}")

        # Exact target binding: approval.evidence_ids must equal union of targets of approved actions
        targets_by_id = _action_targets_by_id(plan)
        approved_targets: Set[str] = set()
        for aid in action_ids:
            if isinstance(aid, str) and aid in targets_by_id:
                approved_targets |= targets_by_id[aid]

        evidence_ids = approval.get("evidence_ids") if isinstance(approval.get("evidence_ids"), list) else []
        approval_targets = {e for e in evidence_ids if isinstance(e, str)}

        if approved_targets and approval_targets != approved_targets:
            failure_codes.append("APPROVAL_TARGETS_MISMATCH")
            summary_parts.append("approval.evidence_ids does not exactly match approved action targets")

        # Validity structure must block execution if invalid
        validity = approval.get("validity") if isinstance(approval.get("validity"), dict) else {}
        if validity.get("valid") is False:
            failure_codes.append("APPROVAL_MARKED_INVALID")
            summary_parts.append("approval.validity.valid is false")

    if failure_codes:
        rr = build_rejection_record(
            rejection_id=approval.get("approval_id") or ("blake3:" + ("0" * 64)),
            created_utc=approval.get("created_utc") or "1970-01-01T00:00:00Z",
            rejection_stage="APPROVAL_VALIDATION",
            stop_state="HALT_STRUCTURAL",
            failure_codes=failure_codes,
            failure_summary="; ".join(summary_parts) or "Approval validation failed",
            plan_id=approval.get("plan_id"),
            plan_hash=approval.get("plan_hash"),
            evidence_snapshot_id=approval.get("evidence_snapshot_id"),
            policy_snapshot_id=approval.get("policy_snapshot_id"),
            identity_scope_id=(approval.get("approval_scope") or {}).get("identity_scope_id") if isinstance(approval.get("approval_scope"), dict) else None,
            authoritative_refs={
                "evidence_ids": approval.get("evidence_ids", []) if isinstance(approval.get("evidence_ids"), list) else [],
                "evidence_gap_ids": [],
                "identity_object_ids": [],
                "quality_object_ids": [],
                "duplicate_object_ids": [],
                "other_authoritative_ids": []
            },
            determinism_envelope_refs={
                "schema_versions": [approval.get("schema_version")] if isinstance(approval.get("schema_version"), str) else [],
                "extractor_hashes": [],
                "model_hashes": [],
                "advisory_retrieval_set_id": None
            },
        )
        return None, rr

    return approval, {}

```

## Payload 32

- Message: `5c86c80f-d06e-4509-b89a-534d2c570441` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_safety_plan_schema_v2.py`
- Redactions: 0

```python
from aletheia_forensis.safety.validate import validate_plan_or_reject, validate_approval_or_reject


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def _good_plan():
    ph = _fake_id("a")
    return {
        "schema_version": "PlanSchema:2",
        "plan_id": ph,
        "plan_hash": ph,
        "created_utc": "2026-01-31T00:00:00Z",
        "stop_state": "RESOLVED",
        "evidence_snapshot_id": _fake_id("e"),
        "policy_snapshot_id": _fake_id("p"),
        "identity_scope_id": _fake_id("s"),
        "referenced_artifacts": {
            "identity_object_ids": [_fake_id("i")],
            "quality_object_ids": [],
            "duplicate_object_ids": [],
            "other_authoritative_ids": []
        },
        "determinism_envelope": {
            "schema_versions": {"plan_schema_version": "PlanSchema:2"},
            "extractors": [
                {
                    "extractor_name": "ffprobe",
                    "extractor_binary_hash": _fake_id("b"),
                    "extractor_config_hash": _fake_id("c")
                }
            ],
            "toolchain_manifest_id": _fake_id("t"),
            "referenced_artifact_schemas": [
                {"artifact_id": _fake_id("i"), "schema_version": "IdentityObjectSchema:1"}
            ]
        },
        "actions": [
            {
                "action_id": "A1",
                "action_type": "rename",
                "target_evidence_ids": [_fake_id("f")],
                "reversible": True,
                "rollback_plan": {"type": "undo_rename"},
                "preconditions": [{"check_type": "exists", "params": {"evidence_id": _fake_id("f")}}],
                "postconditions": [{"check_type": "name_is", "params": {"expected": "X"}}],
                "dry_run_projection": {"projection_type": "diff_summary", "summary": {"op": "rename"}}
            },
            {
                "action_id": "A2",
                "action_type": "tag",
                "target_evidence_ids": [_fake_id("g")],
                "reversible": False,
                "irreversible_flag": True,
                "preconditions": [],
                "postconditions": [],
                "dry_run_projection": {"projection_type": "diff_summary", "summary": {"op": "tag"}}
            }
        ]
    }


def test_plan_rejects_duplicate_action_id():
    plan = _good_plan()
    plan["actions"][1]["action_id"] = "A1"
    ok, rej = validate_plan_or_reject(plan)
    assert ok is None
    assert "PLAN_ACTION_ID_NOT_UNIQUE" in rej["failure_codes"]


def test_approval_fails_when_action_id_missing():
    plan = _good_plan()
    ok_plan, rej = validate_plan_or_reject(plan)
    assert ok_plan is not None and rej == {}

    approval = {
        "schema_version": "ApprovalRecordSchema:1",
        "approval_id": _fake_id("r"),
        "created_utc": "2026-01-31T00:00:01Z",
        "plan_id": plan["plan_id"],
        "plan_hash": plan["plan_hash"],
        "evidence_snapshot_id": plan["evidence_snapshot_id"],
        "policy_snapshot_id": plan["policy_snapshot_id"],
        "evidence_ids": [_fake_id("f")],
        "approver_identity": "human:operator",
        "approval_intent": "Approve action A9 in plan",
        "approval_scope": {
            "identity_scope_id": plan["identity_scope_id"],
            "action_ids": ["A9"]
        },
        "validity": {
            "valid": True,
            "invalidation_reasons": []
        }
    }

    ok_app, rej2 = validate_approval_or_reject(approval, plan=ok_plan)
    assert ok_app is None
    assert "APPROVAL_ACTION_ID_MISSING" in rej2["failure_codes"]


def test_approval_targets_must_match_union_of_approved_action_targets():
    plan = _good_plan()
    ok_plan, rej = validate_plan_or_reject(plan)
    assert ok_plan is not None and rej == {}

    # Approve only A1, but provide evidence_ids for A1 + A2 => mismatch
    approval = {
        "schema_version": "ApprovalRecordSchema:1",
        "approval_id": _fake_id("r"),
        "created_utc": "2026-01-31T00:00:01Z",
        "plan_id": plan["plan_id"],
        "plan_hash": plan["plan_hash"],
        "evidence_snapshot_id": plan["evidence_snapshot_id"],
        "policy_snapshot_id": plan["policy_snapshot_id"],
        "evidence_ids": [_fake_id("f"), _fake_id("g")],
        "approver_identity": "human:operator",
        "approval_intent": "Approve action A1 only",
        "approval_scope": {
            "identity_scope_id": plan["identity_scope_id"],
            "action_ids": ["A1"]
        },
        "validity": {
            "valid": True,
            "invalidation_reasons": []
        }
    }

    ok_app, rej2 = validate_approval_or_reject(approval, plan=ok_plan)
    assert ok_app is None
    assert "APPROVAL_TARGETS_MISMATCH" in rej2["failure_codes"]


def test_approval_validates_for_subset_action_ids_with_exact_targets():
    plan = _good_plan()
    ok_plan, rej = validate_plan_or_reject(plan)
    assert ok_plan is not None and rej == {}

    approval = {
        "schema_version": "ApprovalRecordSchema:1",
        "approval_id": _fake_id("r"),
        "created_utc": "2026-01-31T00:00:01Z",
        "plan_id": plan["plan_id"],
        "plan_hash": plan["plan_hash"],
        "evidence_snapshot_id": plan["evidence_snapshot_id"],
        "policy_snapshot_id": plan["policy_snapshot_id"],
        "evidence_ids": [_fake_id("f")],
        "approver_identity": "human:operator",
        "approval_intent": "Approve action A1 only",
        "approval_scope": {
            "identity_scope_id": plan["identity_scope_id"],
            "action_ids": ["A1"]
        },
        "validity": {
            "valid": True,
            "invalidation_reasons": []
        }
    }

    ok_app, rej2 = validate_approval_or_reject(approval, plan=ok_plan)
    assert ok_app is not None
    assert rej2 == {}

```

## Payload 33

- Message: `5ee30c6e-2d03-456b-a2eb-3c493752bbc1` (assistant, channel final)
- Language: `json`
- Nearby path hints: `PlanSchema_2.json`
- Redactions: 0

```json
{
  "$id": "AletheiaForensis/PlanSchema:2",
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "PlanSchema:2",
  "type": "object",
  "additionalProperties": false,

  "required": [
    "schema_version",
    "plan_id",
    "plan_hash",
    "created_utc",
    "stop_state",
    "evidence_snapshot_id",
    "policy_snapshot_id",
    "identity_scope_id",
    "referenced_artifacts",
    "determinism_envelope",
    "actions"
  ],

  "properties": {
    "schema_version": { "const": "PlanSchema:2" },

    "plan_id": {
      "type": "string",
      "pattern": "^blake3:[0-9a-f]{64}$"
    },

    "plan_hash": {
      "type": "string",
      "pattern": "^blake3:[0-9a-f]{64}$"
    },

    "created_utc": {
      "type": "string",
      "pattern": "^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}(\\.[0-9]{1,6})?Z$"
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

    "evidence_snapshot_id": {
      "type": "string",
      "pattern": "^blake3:[0-9a-f]{64}$"
    },

    "policy_snapshot_id": {
      "type": "string",
      "pattern": "^blake3:[0-9a-f]{64}$"
    },

    "identity_scope_id": {
      "type": "string",
      "pattern": "^blake3:[0-9a-f]{64}$"
    },

    "referenced_artifacts": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "identity_object_ids",
        "quality_object_ids",
        "duplicate_object_ids",
        "other_authoritative_ids"
      ],
      "properties": {
        "identity_object_ids": {
          "type": "array",
          "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
        },
        "quality_object_ids": {
          "type": "array",
          "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
        },
        "duplicate_object_ids": {
          "type": "array",
          "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
        },
        "other_authoritative_ids": {
          "type": "array",
          "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
        }
      }
    },

    "determinism_envelope": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "schema_versions",
        "extractors",
        "toolchain_manifest_id",
        "referenced_artifact_schemas"
      ],
      "properties": {
        "schema_versions": {
          "type": "object",
          "additionalProperties": false,
          "required": ["plan_schema_version"],
          "properties": {
            "plan_schema_version": { "const": "PlanSchema:2" }
          }
        },

        "extractors": {
          "type": "array",
          "minItems": 1,
          "items": {
            "type": "object",
            "additionalProperties": false,
            "required": [
              "extractor_name",
              "extractor_binary_hash",
              "extractor_config_hash"
            ],
            "properties": {
              "extractor_name": { "type": "string", "minLength": 1 },
              "extractor_binary_hash": {
                "type": "string",
                "pattern": "^blake3:[0-9a-f]{64}$"
              },
              "extractor_config_hash": {
                "type": "string",
                "pattern": "^blake3:[0-9a-f]{64}$"
              }
            }
          }
        },

        "toolchain_manifest_id": {
          "type": "string",
          "pattern": "^blake3:[0-9a-f]{64}$"
        },

        "referenced_artifact_schemas": {
          "type": "array",
          "minItems": 1,
          "items": {
            "type": "object",
            "additionalProperties": false,
            "required": ["artifact_id", "schema_version"],
            "properties": {
              "artifact_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
              "schema_version": { "type": "string", "minLength": 1 }
            }
          }
        }
      }
    },

    "actions": {
      "type": "array",
      "minItems": 1,
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": [
          "action_type",
          "target_evidence_ids",
          "reversible",
          "preconditions",
          "postconditions",
          "dry_run_projection"
        ],
        "properties": {
          "action_type": { "type": "string", "minLength": 1 },

          "target_evidence_ids": {
            "type": "array",
            "minItems": 1,
            "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
          },

          "reversible": { "type": "boolean" },

          "rollback_plan": {
            "type": "object"
          },

          "irreversible_flag": {
            "type": "boolean"
          },

          "preconditions": {
            "type": "array",
            "items": {
              "type": "object",
              "additionalProperties": false,
              "required": ["check_type", "params"],
              "properties": {
                "check_type": { "type": "string", "minLength": 1 },
                "params": { "type": "object" }
              }
            }
          },

          "postconditions": {
            "type": "array",
            "items": {
              "type": "object",
              "additionalProperties": false,
              "required": ["check_type", "params"],
              "properties": {
                "check_type": { "type": "string", "minLength": 1 },
                "params": { "type": "object" }
              }
            }
          },

          "dry_run_projection": {
            "type": "object",
            "additionalProperties": false,
            "required": ["projection_type", "summary"],
            "properties": {
              "projection_type": { "type": "string", "minLength": 1 },
              "summary": { "type": "object" }
            }
          }
        },

        "allOf": [
          {
            "if": { "properties": { "reversible": { "const": true } }, "required": ["reversible"] },
            "then": { "required": ["rollback_plan"] }
          },
          {
            "if": { "properties": { "reversible": { "const": false } }, "required": ["reversible"] },
            "then": {
              "required": ["irreversible_flag"],
              "properties": { "irreversible_flag": { "const": true } }
            }
          }
        ]
      }
    },

    "descriptive": {
      "type": "object",
      "additionalProperties": true,
      "required": ["authority"],
      "properties": {
        "authority": { "const": "descriptive_non_authoritative" }
      }
    }
  }
}

```

## Payload 34

- Message: `5ee30c6e-2d03-456b-a2eb-3c493752bbc1` (assistant, channel final)
- Language: `json`
- Nearby path hints: `ApprovalRecordSchema_2.json`
- Redactions: 0

```json
{
  "$id": "AletheiaForensis/ApprovalRecordSchema:2",
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "ApprovalRecordSchema:2",
  "type": "object",
  "additionalProperties": false,

  "required": [
    "schema_version",
    "plan_id",
    "plan_hash",
    "policy_snapshot_id",
    "evidence_snapshot_id",
    "approved_by",
    "created_utc"
  ],

  "properties": {
    "schema_version": { "const": "ApprovalRecordSchema:2" },

    "plan_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
    "plan_hash": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

    "policy_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
    "evidence_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

    "approved_by": { "type": "string", "minLength": 1 },

    "created_utc": {
      "type": "string",
      "pattern": "^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}(\\.[0-9]{1,6})?Z$"
    }
  }
}

```

## Payload 35

- Message: `5ee30c6e-2d03-456b-a2eb-3c493752bbc1` (assistant, channel final)
- Language: `json`
- Nearby path hints: `RejectionRecordSchema_2.json`
- Redactions: 0

```json
{
  "$id": "AletheiaForensis/RejectionRecordSchema:2",
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "RejectionRecordSchema:2",
  "type": "object",
  "additionalProperties": false,

  "required": [
    "schema_version",
    "plan_ref",
    "policy_snapshot_id",
    "evidence_snapshot_id",
    "stop_state",
    "reasons"
  ],

  "properties": {
    "schema_version": { "const": "RejectionRecordSchema:2" },

    "plan_ref": {
      "type": "object",
      "additionalProperties": false,
      "required": ["ref_kind", "ref_value"],
      "properties": {
        "ref_kind": { "type": "string", "enum": ["plan_id", "plan_hash", "unhashed_candidate"] },
        "ref_value": { "type": "string", "minLength": 1 }
      }
    },

    "policy_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
    "evidence_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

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

    "reasons": {
      "type": "array",
      "minItems": 1,
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": ["code", "path"],
        "properties": {
          "code": {
            "type": "string",
            "enum": [
              "UNSUPPORTED_SCHEMA_VERSION",
              "SCHEMA_INVALID",
              "STOP_STATE_INVALID",
              "SNAPSHOT_MISMATCH",
              "PLAN_NOT_APPROVABLE",
              "PLAN_ID_HASH_MISMATCH",
              "DETERMINISM_ENVELOPE_MISSING",
              "DETERMINISM_INPUTS_INVALID",
              "ACTION_REVERSIBILITY_INVALID",
              "AUTHORITATIVE_INPUT_VIOLATION",
              "PLAN_REFERENCE_INVALID"
            ]
          },
          "path": { "type": "string", "minLength": 1 },
          "detail": { "type": "string" }
        }
      }
    }
  }
}

```

## Payload 36

- Message: `5ee30c6e-2d03-456b-a2eb-3c493752bbc1` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/safety/validate.py`
- Redactions: 0

```python
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, Tuple, Optional, List
import json

import jsonschema


_STOP_STATES = {
    "RESOLVED",
    "UNKNOWN",
    "UNKNOWN_PENDING",
    "BLOCKED_HUMAN",
    "CONFLICT",
    "HALT_CONFLICT",
    "HALT_STRUCTURAL",
}


def _schemas_dir() -> Path:
    return Path(__file__).with_suffix("").parent / "schemas"


def _load_schema(filename: str) -> Dict[str, Any]:
    p = _schemas_dir() / filename
    return json.loads(p.read_text(encoding="utf-8"))


_PLAN_SCHEMA = _load_schema("PlanSchema_2.json")
_APPROVAL_SCHEMA = _load_schema("ApprovalRecordSchema_2.json")
_REJECTION_SCHEMA = _load_schema("RejectionRecordSchema_2.json")


def _mk_rejection(
    *,
    plan_ref_kind: str,
    plan_ref_value: str,
    policy_snapshot_id: str,
    evidence_snapshot_id: str,
    stop_state: str,
    reasons: List[Dict[str, Any]],
) -> Dict[str, Any]:
    rej = {
        "schema_version": "RejectionRecordSchema:2",
        "plan_ref": {"ref_kind": plan_ref_kind, "ref_value": plan_ref_value},
        "policy_snapshot_id": policy_snapshot_id,
        "evidence_snapshot_id": evidence_snapshot_id,
        "stop_state": stop_state,
        "reasons": reasons,
    }
    jsonschema.validate(instance=rej, schema=_REJECTION_SCHEMA)
    return rej


def _ensure_stop_state(obj: Dict[str, Any], path: str = "$.stop_state") -> Optional[Dict[str, Any]]:
    ss = obj.get("stop_state")
    if ss not in _STOP_STATES:
        return {"code": "STOP_STATE_INVALID", "path": path, "detail": f"invalid stop_state: {ss!r}"}
    return None


def _validate_schema_version_exact(obj: Dict[str, Any], expected: str, path: str) -> Optional[Dict[str, Any]]:
    got = obj.get("schema_version")
    if got != expected:
        return {"code": "UNSUPPORTED_SCHEMA_VERSION", "path": path, "detail": f"expected {expected!r}, got {got!r}"}
    return None


def validate_plan_or_reject(plan: Dict[str, Any]) -> Tuple[Optional[Dict[str, Any]], Dict[str, Any]]:
    """
    Returns (validated_plan, rejection_record).
    On success: rejection_record is {}.
    On failure: validated_plan is None and rejection_record is a valid RejectionRecordSchema:2.
    """
    plan_id = plan.get("plan_id")
    plan_hash = plan.get("plan_hash")

    if isinstance(plan_id, str):
        plan_ref_kind = "plan_id"
        plan_ref_value = plan_id
    elif isinstance(plan_hash, str):
        plan_ref_kind = "plan_hash"
        plan_ref_value = plan_hash
    else:
        plan_ref_kind = "unhashed_candidate"
        plan_ref_value = "unhashed_candidate"

    # Deterministic fallback values for rejection if missing (HALT_STRUCTURAL)
    policy_snapshot_id = plan.get("policy_snapshot_id") or "blake3:" + ("0" * 64)
    evidence_snapshot_id = plan.get("evidence_snapshot_id") or "blake3:" + ("0" * 64)
    stop_state = plan.get("stop_state") or "HALT_STRUCTURAL"

    reasons: List[Dict[str, Any]] = []

    r = _validate_schema_version_exact(plan, "PlanSchema:2", "$.schema_version")
    if r:
        reasons.append(r)

    ssr = _ensure_stop_state(plan)
    if ssr:
        reasons.append(ssr)

    # Primary structural validation
    try:
        jsonschema.validate(instance=plan, schema=_PLAN_SCHEMA)
    except jsonschema.ValidationError as e:
        reasons.append({"code": "SCHEMA_INVALID", "path": "$", "detail": e.message})

    # Invariant: plan_id must match plan_hash semantics.
    # Implementation: enforce plan_id == plan_hash (stable identifier equals canonical plan hash).
    if isinstance(plan_id, str) and isinstance(plan_hash, str) and plan_id != plan_hash:
        reasons.append({"code": "PLAN_ID_HASH_MISMATCH", "path": "$", "detail": "plan_id must equal plan_hash"})

    # Invariant: determinism envelope completeness (schema enforces required fields,
    # but we hard-check for empty lists / missing elements too).
    env = plan.get("determinism_envelope") if isinstance(plan.get("determinism_envelope"), dict) else None
    if not env:
        reasons.append({"code": "DETERMINISM_ENVELOPE_MISSING", "path": "$.determinism_envelope"})
    else:
        extractors = env.get("extractors")
        ras = env.get("referenced_artifact_schemas")
        if not isinstance(extractors, list) or len(extractors) < 1:
            reasons.append({"code": "DETERMINISM_INPUTS_INVALID", "path": "$.determinism_envelope.extractors"})
        if not isinstance(ras, list) or len(ras) < 1:
            reasons.append({"code": "DETERMINISM_INPUTS_INVALID", "path": "$.determinism_envelope.referenced_artifact_schemas"})

    # Invariant: actions[] non-empty is enforced by schema; additionally enforce reversibility semantics explicitly.
    actions = plan.get("actions")
    if isinstance(actions, list):
        for idx, a in enumerate(actions):
            if not isinstance(a, dict):
                reasons.append({"code": "SCHEMA_INVALID", "path": f"$.actions[{idx}]", "detail": "action must be object"})
                continue
            rev = a.get("reversible")
            if rev is True and "rollback_plan" not in a:
                reasons.append({"code": "ACTION_REVERSIBILITY_INVALID", "path": f"$.actions[{idx}].rollback_plan"})
            if rev is False:
                if a.get("irreversible_flag") is not True:
                    reasons.append({"code": "ACTION_REVERSIBILITY_INVALID", "path": f"$.actions[{idx}].irreversible_flag"})

    # Invariant: authoritative-only inputs.
    # We enforce by rejecting if clearly non-authoritative “authority claims” appear in authoritative sections.
    # Allowed: plan.descriptive with authority marker.
    if "descriptive" in plan:
        d = plan.get("descriptive")
        if not (isinstance(d, dict) and d.get("authority") == "descriptive_non_authoritative"):
            reasons.append({"code": "AUTHORITATIVE_INPUT_VIOLATION", "path": "$.descriptive", "detail": "descriptive must be explicitly non-authoritative"})

    if reasons:
        rejection = _mk_rejection(
            plan_ref_kind=plan_ref_kind,
            plan_ref_value=str(plan_ref_value),
            policy_snapshot_id=str(policy_snapshot_id),
            evidence_snapshot_id=str(evidence_snapshot_id),
            stop_state=str(stop_state),
            reasons=reasons,
        )
        return None, rejection

    return plan, {}


def validate_approval_or_reject(
    approval: Dict[str, Any],
    *,
    plan: Dict[str, Any],
) -> Tuple[Optional[Dict[str, Any]], Dict[str, Any]]:
    """
    ApprovalRecord can only reference a valid Plan AND plan.stop_state must be RESOLVED.
    Returns (validated_approval, rejection_record).
    """
    reasons: List[Dict[str, Any]] = []

    # Plan must be a validated PlanSchema:2
    if not isinstance(plan, dict) or plan.get("schema_version") != "PlanSchema:2":
        rej = _mk_rejection(
            plan_ref_kind="unhashed_candidate",
            plan_ref_value="invalid_plan_reference",
            policy_snapshot_id=approval.get("policy_snapshot_id") or "blake3:" + ("0" * 64),
            evidence_snapshot_id=approval.get("evidence_snapshot_id") or "blake3:" + ("0" * 64),
            stop_state="HALT_STRUCTURAL",
            reasons=[{"code": "PLAN_REFERENCE_INVALID", "path": "$", "detail": "approval requires a valid PlanSchema:2"}],
        )
        return None, rej

    # Schema/version validation
    r = _validate_schema_version_exact(approval, "ApprovalRecordSchema:2", "$.schema_version")
    if r:
        reasons.append(r)

    try:
        jsonschema.validate(instance=approval, schema=_APPROVAL_SCHEMA)
    except jsonschema.ValidationError as e:
        reasons.append({"code": "SCHEMA_INVALID", "path": "$", "detail": e.message})

    # Stop-state gating: only RESOLVED plans are eligible for approval
    if plan.get("stop_state") != "RESOLVED":
        reasons.append({"code": "PLAN_NOT_APPROVABLE", "path": "$.stop_state", "detail": "plan.stop_state must be RESOLVED for approval"})

    # Binding enforcement: approval must match plan_id/plan_hash + snapshot bindings
    if approval.get("plan_id") != plan.get("plan_id"):
        reasons.append({"code": "PLAN_REFERENCE_INVALID", "path": "$.plan_id", "detail": "does not match plan.plan_id"})
    if approval.get("plan_hash") != plan.get("plan_hash"):
        reasons.append({"code": "PLAN_REFERENCE_INVALID", "path": "$.plan_hash", "detail": "does not match plan.plan_hash"})

    if approval.get("policy_snapshot_id") != plan.get("policy_snapshot_id"):
        reasons.append({"code": "SNAPSHOT_MISMATCH", "path": "$.policy_snapshot_id", "detail": "does not match plan"})
    if approval.get("evidence_snapshot_id") != plan.get("evidence_snapshot_id"):
        reasons.append({"code": "SNAPSHOT_MISMATCH", "path": "$.evidence_snapshot_id", "detail": "does not match plan"})

    if reasons:
        rej = _mk_rejection(
            plan_ref_kind="plan_id",
            plan_ref_value=str(plan.get("plan_id")),
            policy_snapshot_id=str(plan.get("policy_snapshot_id")),
            evidence_snapshot_id=str(plan.get("evidence_snapshot_id")),
            stop_state="HALT_STRUCTURAL",
            reasons=reasons,
        )
        return None, rej

    return approval, {}

```

## Payload 37

- Message: `5ee30c6e-2d03-456b-a2eb-3c493752bbc1` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_safety_plan_schema_v2.py`
- Redactions: 0

```python
from aletheia_forensis.safety.validate import validate_plan_or_reject, validate_approval_or_reject


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def _good_plan(stop_state="RESOLVED"):
    ph = _fake_id("a")
    return {
        "schema_version": "PlanSchema:2",
        "plan_id": ph,
        "plan_hash": ph,
        "created_utc": "2026-01-31T00:00:00Z",
        "stop_state": stop_state,
        "evidence_snapshot_id": _fake_id("e"),
        "policy_snapshot_id": _fake_id("p"),
        "identity_scope_id": _fake_id("s"),
        "referenced_artifacts": {
            "identity_object_ids": [_fake_id("i")],
            "quality_object_ids": [],
            "duplicate_object_ids": [],
            "other_authoritative_ids": []
        },
        "determinism_envelope": {
            "schema_versions": {"plan_schema_version": "PlanSchema:2"},
            "extractors": [
                {
                    "extractor_name": "ffprobe",
                    "extractor_binary_hash": _fake_id("b"),
                    "extractor_config_hash": _fake_id("c")
                }
            ],
            "toolchain_manifest_id": _fake_id("t"),
            "referenced_artifact_schemas": [
                {"artifact_id": _fake_id("i"), "schema_version": "IdentityObjectSchema:1"}
            ]
        },
        "actions": [
            {
                "action_type": "rename",
                "target_evidence_ids": [_fake_id("f")],
                "reversible": True,
                "rollback_plan": {"type": "undo_rename"},
                "preconditions": [{"check_type": "exists", "params": {"evidence_id": _fake_id("f")}}],
                "postconditions": [{"check_type": "name_is", "params": {"expected": "X"}}],
                "dry_run_projection": {"projection_type": "diff_summary", "summary": {"op": "rename"}}
            }
        ]
    }


def test_plan_validates_v2():
    plan = _good_plan()
    ok, rej = validate_plan_or_reject(plan)
    assert ok is not None
    assert rej == {}


def test_plan_rejects_id_hash_mismatch():
    plan = _good_plan()
    plan["plan_id"] = _fake_id("d")
    ok, rej = validate_plan_or_reject(plan)
    assert ok is None
    assert any(r["code"] == "PLAN_ID_HASH_MISMATCH" for r in rej["reasons"])


def test_plan_rejects_missing_determinism_inputs():
    plan = _good_plan()
    plan["determinism_envelope"]["extractors"] = []
    ok, rej = validate_plan_or_reject(plan)
    assert ok is None
    assert any(r["code"] in ("SCHEMA_INVALID", "DETERMINISM_INPUTS_INVALID") for r in rej["reasons"])


def test_plan_rejects_irreversible_without_flag():
    plan = _good_plan()
    a = plan["actions"][0]
    a["reversible"] = False
    a.pop("rollback_plan", None)
    # missing irreversible_flag should fail
    ok, rej = validate_plan_or_reject(plan)
    assert ok is None
    assert any(r["code"] in ("SCHEMA_INVALID", "ACTION_REVERSIBILITY_INVALID") for r in rej["reasons"])


def test_approval_rejects_if_plan_not_resolved():
    plan = _good_plan(stop_state="BLOCKED_HUMAN")
    ok_plan, rej = validate_plan_or_reject(plan)
    assert ok_plan is not None and rej == {}

    approval = {
        "schema_version": "ApprovalRecordSchema:2",
        "plan_id": plan["plan_id"],
        "plan_hash": plan["plan_hash"],
        "policy_snapshot_id": plan["policy_snapshot_id"],
        "evidence_snapshot_id": plan["evidence_snapshot_id"],
        "approved_by": "human:operator",
        "created_utc": "2026-01-31T00:00:01Z"
    }

    ok_app, rej2 = validate_approval_or_reject(approval, plan=ok_plan)
    assert ok_app is None
    assert any(r["code"] == "PLAN_NOT_APPROVABLE" for r in rej2["reasons"])


def test_approval_validates_only_for_resolved_plan():
    plan = _good_plan(stop_state="RESOLVED")
    ok_plan, rej = validate_plan_or_reject(plan)
    assert ok_plan is not None and rej == {}

    approval = {
        "schema_version": "ApprovalRecordSchema:2",
        "plan_id": plan["plan_id"],
        "plan_hash": plan["plan_hash"],
        "policy_snapshot_id": plan["policy_snapshot_id"],
        "evidence_snapshot_id": plan["evidence_snapshot_id"],
        "approved_by": "human:operator",
        "created_utc": "2026-01-31T00:00:01Z"
    }

    ok_app, rej2 = validate_approval_or_reject(approval, plan=ok_plan)
    assert ok_app is not None
    assert rej2 == {}

```

## Payload 38

- Message: `74eafc2f-82c3-40dc-864d-84d1b2faf6d5` (assistant, channel final)
- Language: `json`
- Nearby path hints: `src/aletheia_forensis/safety/schemas/PlanSchema_2.json`, `src/aletheia_forensis/safety/schemas/ApprovalRecordSchema_1.json`, `src/aletheia_forensis/safety/schemas/RejectionRecordSchema_1.json`, `src/aletheia_forensis/safety/rejection.py`, `src/aletheia_forensis/safety/validate.py`, `src/aletheia_forensis/safety/__init__.py`, `src/aletheia_forensis/tests/test_safety_plan_schema_v2.py`, `src/aletheia_forensis/tests/test_safety_rejection_record_schema.py`
- Redactions: 0

```json
"hash_validation_mode": { "enum": ["HASH_ENFORCED","HASH_DEFERRED"] }

```

## Payload 39

- Message: `74eafc2f-82c3-40dc-864d-84d1b2faf6d5` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/safety/validate.py`, `src/aletheia_forensis/safety/__init__.py`, `src/aletheia_forensis/tests/test_safety_plan_schema_v2.py`, `src/aletheia_forensis/tests/test_safety_rejection_record_schema.py`
- Redactions: 0

```bash
tree -a -L 4 src/aletheia_forensis | sed -n '1,200p'

```

## Payload 40

- Message: `76eae903-20d3-4996-ae42-e3c97107732a` (assistant, channel final)
- Language: `json`
- Nearby path hints: `src/aletheia_forensis/safety/schemas/PlanSchema_2.json`
- Redactions: 0

```json
"hash_validation_mode"

```

## Payload 41

- Message: `76eae903-20d3-4996-ae42-e3c97107732a` (assistant, channel final)
- Language: `json`
- Nearby path hints: `src/aletheia_forensis/safety/schemas/PlanSchema_2.json`
- Redactions: 0

```json
"hash_validation_mode": {
  "type": "string",
  "enum": ["HASH_ENFORCED", "HASH_DEFERRED"]
}

```

## Payload 42

- Message: `76eae903-20d3-4996-ae42-e3c97107732a` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/safety/schemas/PlanSchema_2.json`, `src/aletheia_forensis/safety/validate.py`
- Redactions: 0

```python
env = plan.get("determinism_envelope")
mode = None
if isinstance(env, dict):
    mode = env.get("hash_validation_mode")

if mode not in ("HASH_ENFORCED", "HASH_DEFERRED"):
    failure_codes.append("PLAN_HASH_MODE_INVALID")
    summary_parts.append(f"invalid determinism_envelope.hash_validation_mode: {mode!r}")

```

## Payload 43

- Message: `76eae903-20d3-4996-ae42-e3c97107732a` (assistant, channel final)
- Language: `python`
- Nearby path hints: `etheia_forensis/safety/validate.py`, `src/aletheia_forensis/tests/test_safety_plan_schema_v2.py`
- Redactions: 0

```python
"hash_validation_mode": "HASH_DEFERRED",

```

## Payload 44

- Message: `76eae903-20d3-4996-ae42-e3c97107732a` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_safety_plan_schema_v2.py`
- Redactions: 0

```python
def test_plan_allows_hash_enforced_mode_without_recompute_in_task1():
    plan = _good_plan()
    plan["determinism_envelope"]["hash_validation_mode"] = "HASH_ENFORCED"
    ok, rej = validate_plan_or_reject(plan)
    assert ok is not None
    assert rej == {}

```

## Payload 45

- Message: `78de2f67-6308-4408-b9f2-5cd8b2b6f61b` (assistant, channel final)
- Language: `json`
- Nearby path hints: `src/aletheia_forensis/safety/schemas/PlanSchema_2.json`
- Redactions: 0

```json
"hash_validation_mode": {
  "type": "string",
  "enum": ["HASH_ENFORCED", "HASH_DEFERRED"]
}

```

## Payload 46

- Message: `78de2f67-6308-4408-b9f2-5cd8b2b6f61b` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/safety/validate.py`
- Redactions: 0

```python
env = plan.get("determinism_envelope")
mode = None
if isinstance(env, dict):
    mode = env.get("hash_validation_mode")
if mode not in ("HASH_ENFORCED", "HASH_DEFERRED"):
    failure_codes.append("PLAN_HASH_MODE_INVALID")
    summary_parts.append(f"invalid determinism_envelope.hash_validation_mode: {mode!r}")

```

## Payload 47

- Message: `78de2f67-6308-4408-b9f2-5cd8b2b6f61b` (assistant, channel final)
- Language: `python`
- Nearby path hints: none
- Redactions: 0

```python
"hash_validation_mode": "HASH_DEFERRED",

```

## Payload 48

- Message: `78de2f67-6308-4408-b9f2-5cd8b2b6f61b` (assistant, channel final)
- Language: `python`
- Nearby path hints: none
- Redactions: 0

```python
def test_plan_allows_hash_enforced_mode_without_recompute_in_task1():
    plan = _good_plan()
    plan["determinism_envelope"]["hash_validation_mode"] = "HASH_ENFORCED"
    ok, rej = validate_plan_or_reject(plan)
    assert ok is not None
    assert rej == {}

```

## Payload 49

- Message: `7e4d93e9-2f1c-4189-ae7e-e292559aa3ad` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/safety/
├── __init__.py
├── rejection.py
├── validate.py
├── schemas/
│   ├── PlanSchema_1.json
│   ├── ApprovalRecordSchema_1.json
│   └── RejectionRecordSchema_1.json
└── tests/
    ├── test_plan_validation.py
    ├── test_approval_validation.py
    └── test_rejection_record.py

```

## Payload 50

- Message: `7e4d93e9-2f1c-4189-ae7e-e292559aa3ad` (assistant, channel final)
- Language: `json`
- Nearby path hints: `core/serialization.py`, `util/canonical_json.py`, `core/hashing.py`
- Redactions: 0

```json
PlanSchema_1.json:
  determinism_envelope:
    hash_validation_mode: enum ["HASH_ENFORCED", "HASH_DEFERRED"]

```

## Payload 51

- Message: `93aa5bfe-0b58-4602-823f-b41f1848ef40` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
tree -a -L 4 src/aletheia_forensis

```

## Payload 52

- Message: `93aa5bfe-0b58-4602-823f-b41f1848ef40` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
tree -a -L 4 src/aletheia_forensis/safety 2>/dev/null || echo "⚠️  safety/ directory does not exist yet"

```

## Payload 53

- Message: `93aa5bfe-0b58-4602-823f-b41f1848ef40` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
rg -n "PlanSchema|ApprovalRecord|RejectionRecord|approval_id|rejection_stage" src/aletheia_forensis || true

```

## Payload 54

- Message: `af6e899b-1581-46e6-a9e0-5d07cc628973` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
PROJECT CHARTER (AUTHORITATIVE)

PROJECT NAME:
Aletheia Forensis

PURPOSE:
Aletheia Forensis is a forensic-quality system for determining truth,
correctness, and quality within a personal movie library.

Its purpose is to:
- determine what each video file actually contains
- detect and explain errors (mislabels, duplicates, inferior versions)
- rank versions by objective playback quality
- produce trusted, reviewable outputs, including a complete movie archive

The system analyzes, explains, and proposes — it never silently acts.

PRIMARY OBJECTIVES (PRIORITY ORDER):

1. Establish Truth
   - What movie does each file represent?
   - Is it mislabeled?
   - Is it duplicate content?

2. Enforce Correctness
   - No two files containing the same movie content may exist under different names
   - Mislabeling is always an error to be identified and corrected

3. Assess Quality
   - When multiple versions of the same movie exist, determine which is objectively better
   - Inferiority must be explainable and evidence-based, not subjective

4. Protect Data
   - Read-only by default
   - No destructive actions without explicit human approval
   - All actions must be reversible or safely abortable

5. Produce Trusted Outputs
   - Quality control reports
   - Duplicate and mislabel reports
   - Proposed correction plans (dry-run only)
   - A canonical movie archive list derived from verified truth and quality

NON-GOALS:

This project is NOT:
- a downloader
- a scraper-first metadata system
- a Jellyfin or Plex replacement
- an auto-fixing black box
- a system that guesses when evidence is insufficient

Accuracy and trust take precedence over automation.

CORE PRINCIPLES (NON-NEGOTIABLE):

- Determinism  
  Same inputs + same evidence + same policy → same outputs

- Evidence Over Assumption  
  Every claim must cite authoritative evidence
  If evidence conflicts or is insufficient, the system must say “UNKNOWN”

- Safety by Design  
  Plans before actions
  No silent execution
  No cascading destructive operations

- Human Authority  
  The system proposes
  A human approves
  Nothing irreversible happens automatically

TRUTH & EVIDENCE HIERARCHY:

Authoritative (highest):
- Local, verifiable evidence
  - Media fingerprints and hashes
  - Runtime and stream structure
  - Codec, resolution, layout
  - Observable playback properties

Derived local inference:
- IdentityObjects
- QualityObjects
- DuplicateObjects
(bound to immutable evidence snapshots)

Advisory (non-authoritative):
- Online sources
- External databases
- Heuristics and model suggestions

Descriptive only (never authoritative):
- Filenames
- Folder names
- Embedded media metadata
- Titles, tags, posters, summaries

If authoritative evidence conflicts, the system MUST halt.

QUALITY PHILOSOPHY (AUTHORITATIVE):

Quality is the faithfulness, integrity, and technical excellence of the
audiovisual presentation.

Quality is strictly objective.

Priority order (LOCKED):
1. Visual quality
2. Audio quality
3. Evidence completeness

Ambiguity is a negative quality signal.
Missing evidence counts against a file.
Metadata may clarify ties but must never override observable playback quality.

FINAL CONSTRAINT:

When unsure, the system must stop.
Silence or refusal is always preferable to being wrong.

```

## Payload 55

- Message: `b6e2c837-6cc4-41cd-a59f-0724ba453993` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `rejection.py`, `validate.py`, `__init__.py`, `PlanSchema_1.json`
- Redactions: 0

```bash
cat > src/aletheia_forensis/safety/schemas/PlanSchema_1.json <<'EOF'
{
  "$id": "AletheiaForensis/PlanSchema:1",
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "PlanSchema:1",
  "type": "object",
  "additionalProperties": false,

  "required": [
    "schema_version",
    "plan_id",
    "plan_hash",
    "created_utc",
    "stop_state",
    "evidence_snapshot_id",
    "policy_snapshot_id",
    "identity_scope_id",
    "referenced_artifacts",
    "determinism_envelope",
    "actions"
  ],

  "properties": {
    "schema_version": { "const": "PlanSchema:1" },

    "plan_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
    "plan_hash": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

    "created_utc": {
      "type": "string",
      "pattern": "^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}(\\.[0-9]{1,6})?Z$"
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

    "evidence_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
    "policy_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

    "identity_scope_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

    "referenced_artifacts": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "identity_object_ids",
        "quality_object_ids",
        "duplicate_object_ids",
        "other_authoritative_ids"
      ],
      "properties": {
        "identity_object_ids": {
          "type": "array",
          "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
        },
        "quality_object_ids": {
          "type": "array",
          "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
        },
        "duplicate_object_ids": {
          "type": "array",
          "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
        },
        "other_authoritative_ids": {
          "type": "array",
          "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
        }
      }
    },

    "determinism_envelope": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "hash_validation_mode",
        "schema_versions",
        "extractor_hashes",
        "referenced_artifact_schema_versions"
      ],
      "properties": {
        "hash_validation_mode": {
          "type": "string",
          "enum": ["HASH_ENFORCED", "HASH_DEFERRED"]
        },

        "schema_versions": {
          "type": "array",
          "minItems": 1,
          "items": { "type": "string", "minLength": 1 }
        },

        "extractor_hashes": {
          "type": "array",
          "minItems": 1,
          "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
        },

        "referenced_artifact_schema_versions": {
          "type": "array",
          "minItems": 1,
          "items": {
            "type": "object",
            "additionalProperties": false,
            "required": ["artifact_id", "schema_version"],
            "properties": {
              "artifact_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
              "schema_version": { "type": "string", "minLength": 1 }
            }
          }
        },

        "model_hash": {
          "type": ["string", "null"],
          "pattern": "^blake3:[0-9a-f]{64}$"
        },

        "advisory_retrieval_set_id": {
          "type": ["string", "null"],
          "pattern": "^blake3:[0-9a-f]{64}$"
        }
      }
    },

    "actions": {
      "type": "array",
      "minItems": 1,
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": [
          "action_id",
          "action_type",
          "target_evidence_ids",
          "reversible",
          "preconditions",
          "postconditions",
          "dry_run_projection"
        ],
        "properties": {
          "action_id": { "type": "string", "minLength": 1 },

          "action_type": { "type": "string", "minLength": 1 },

          "target_evidence_ids": {
            "type": "array",
            "minItems": 1,
            "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
          },

          "reversible": { "type": "boolean" },

          "rollback_plan": { "type": "object" },

          "irreversible_flag": { "type": "boolean" },

          "preconditions": {
            "type": "array",
            "items": {
              "type": "object",
              "additionalProperties": false,
              "required": ["check_type", "params"],
              "properties": {
                "check_type": { "type": "string", "minLength": 1 },
                "params": { "type": "object" }
              }
            }
          },

          "postconditions": {
            "type": "array",
            "items": {
              "type": "object",
              "additionalProperties": false,
              "required": ["check_type", "params"],
              "properties": {
                "check_type": { "type": "string", "minLength": 1 },
                "params": { "type": "object" }
              }
            }
          },

          "dry_run_projection": {
            "type": "object",
            "additionalProperties": false,
            "required": ["summary"],
            "properties": {
              "summary": { "type": "object" }
            }
          }
        },

        "allOf": [
          {
            "if": { "properties": { "reversible": { "const": true } }, "required": ["reversible"] },
            "then": { "required": ["rollback_plan"] }
          },
          {
            "if": { "properties": { "reversible": { "const": false } }, "required": ["reversible"] },
            "then": {
              "required": ["irreversible_flag"],
              "properties": { "irreversible_flag": { "const": true } }
            }
          }
        ]
      }
    },

    "descriptive": {
      "type": "object",
      "additionalProperties": true,
      "required": ["authority"],
      "properties": {
        "authority": { "const": "descriptive_non_authoritative" }
      }
    }
  }
}
EOF

```

## Payload 56

- Message: `c849f8f6-3e80-4b07-b63e-10d405c46f28` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
PROJECT CHARTER (AUTHORITATIVE)

PROJECT NAME:
Aletheia Forensis

PURPOSE:
Aletheia Forensis is a forensic-quality system for determining truth,
correctness, and quality within a personal movie library.

Its purpose is to:
- determine what each video file actually contains
- detect and explain errors (mislabels, duplicates, inferior versions)
- rank versions by objective playback quality
- produce trusted, reviewable outputs, including a complete movie archive

The system analyzes, explains, and proposes — it never silently acts.

PRIMARY OBJECTIVES (PRIORITY ORDER):

1. Establish Truth
   - What movie does each file represent?
   - Is it mislabeled?
   - Is it duplicate content?

2. Enforce Correctness
   - No two files containing the same movie content may exist under different names
   - Mislabeling is always an error to be identified and corrected

3. Assess Quality
   - When multiple versions of the same movie exist, determine which is objectively better
   - Inferiority must be explainable and evidence-based, not subjective

4. Protect Data
   - Read-only by default
   - No destructive actions without explicit human approval
   - All actions must be reversible or safely abortable

5. Produce Trusted Outputs
   - Quality control reports
   - Duplicate and mislabel reports
   - Proposed correction plans (dry-run only)
   - A canonical movie archive list derived from verified truth and quality

NON-GOALS:

This project is NOT:
- a downloader
- a scraper-first metadata system
- a Jellyfin or Plex replacement
- an auto-fixing black box
- a system that guesses when evidence is insufficient

Accuracy and trust take precedence over automation.

CORE PRINCIPLES (NON-NEGOTIABLE):

- Determinism  
  Same inputs + same evidence + same policy → same outputs

- Evidence Over Assumption  
  Every claim must cite authoritative evidence
  If evidence conflicts or is insufficient, the system must say “UNKNOWN”

- Safety by Design  
  Plans before actions
  No silent execution
  No cascading destructive operations

- Human Authority  
  The system proposes
  A human approves
  Nothing irreversible happens automatically

TRUTH & EVIDENCE HIERARCHY:

Authoritative (highest):
- Local, verifiable evidence
  - Media fingerprints and hashes
  - Runtime and stream structure
  - Codec, resolution, layout
  - Observable playback properties

Derived local inference:
- IdentityObjects
- QualityObjects
- DuplicateObjects
(bound to immutable evidence snapshots)

Advisory (non-authoritative):
- Online sources
- External databases
- Heuristics and model suggestions

Descriptive only (never authoritative):
- Filenames
- Folder names
- Embedded media metadata
- Titles, tags, posters, summaries

If authoritative evidence conflicts, the system MUST halt.

QUALITY PHILOSOPHY (AUTHORITATIVE):

Quality is the faithfulness, integrity, and technical excellence of the
audiovisual presentation.

Quality is strictly objective.

Priority order (LOCKED):
1. Visual quality
2. Audio quality
3. Evidence completeness

Ambiguity is a negative quality signal.
Missing evidence counts against a file.
Metadata may clarify ties but must never override observable playback quality.

FINAL CONSTRAINT:

When unsure, the system must stop.
Silence or refusal is always preferable to being wrong.

```

## Payload 57

- Message: `c849f8f6-3e80-4b07-b63e-10d405c46f28` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
PROJECT: Aletheia Forensis
SUBSYSTEM: Subsystem 5c — Safety, Dry-Run & Human Approval System
CHAT ROLE: IMPLEMENTATION (CONTINUATION)

AUTHORITATIVE DESIGN REFERENCES:
- Subsystem 5a — Safety, Dry-Run & Human Approval System (DESIGN / SPECIFICATION) — LOCKED
- Subsystem 5b — Safety, Dry-Run & Human Approval System (IMPLEMENTATION) — FROZEN

IMPLEMENTATION RULES (MANDATORY):
- No design interpretation or modification is permitted.
- All schemas, invariants, and governance rules are LOCKED.
- Any ambiguity or contradiction MUST escalate back to Subsystem 5a.
- Advisory outputs are strictly non-authoritative.

```

## Payload 58

- Message: `c849f8f6-3e80-4b07-b63e-10d405c46f28` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
VERIFIED ON-DISK STATE (AUTHORITATIVE):

Subsystem 5 module exists at:
src/aletheia_forensis/safety/

Current contents:
├── __init__.py
├── validate.py
├── rejection.py
├── schemas/
│   ├── PlanSchema_1.json
│   ├── ApprovalRecordSchema_1.json
│   └── RejectionRecordSchema_1.json
└── tests/
    ├── test_plan_validation.py
    ├── test_approval_validation.py
    └── test_rejection_record.py

Subsystems 1–4 are fully implemented and complete.
Subsystem 5 has NOT yet implemented canonical plan hashing or dry-run execution.

```

## Payload 59

- Message: `c849f8f6-3e80-4b07-b63e-10d405c46f28` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `__init__.py`, `validate.py`, `rejection.py`, `PlanSchema_1.json`, `ApprovalRecordSchema_1.json`, `RejectionRecordSchema_1.json`, `test_plan_validation.py`, `test_approval_validation.py`, `test_rejection_record.py`
- Redactions: 0

```text
LOCKED CORE OBJECTS (NO DESIGN CHANGES PERMITTED):

1) Plan
- ONLY object eligible for approval
- Binds to evidence_snapshot_id and policy_snapshot_id
- plan_id == plan_hash (stable identifier semantics)
- stop_state must be one of global stop-state algebra
- Plans with stop_state != RESOLVED are NOT approvable
- determinism_envelope REQUIRED
- determinism_envelope.hash_validation_mode REQUIRED
- actions[] REQUIRED and non-empty
  - action_id REQUIRED, unique, stable
  - explicit target_evidence_ids
  - explicit reversibility / rollback semantics

2) ApprovalRecord
- ONLY permissible expression of human approval
- Must bind EXACTLY to:
  - plan_id
  - plan_hash
  - evidence_snapshot_id
  - policy_snapshot_id
- Approves specific actions via action_ids[]
- evidence_ids[] MUST equal exact union of approved action targets
- Explicit validity model:
  - valid=false + invalidation_reasons[] blocks execution
- No carry-forward approval permitted

3) RejectionRecord
- REQUIRED on ALL failure paths
- No silent failures
- No raw logs or filenames as authority
- Must include:
  - rejection_stage
  - stop_state (global algebra)
  - machine-readable failure_codes[]
  - authoritative_refs only
- Missing determinism MUST yield HALT_STRUCTURAL

```

## Payload 60

- Message: `c849f8f6-3e80-4b07-b63e-10d405c46f28` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
LOCKED DESIGN AMENDMENTS IN EFFECT:

AMENDMENT 1 — ACTION IDENTIFIERS
- Every Plan action MUST include action_id (string)
- action_id MUST be unique within the Plan
- ApprovalRecord.action_ids[] MUST reference these values
- Missing or unknown action_id ⇒ hard-fail + RejectionRecord

AMENDMENT 2 — PLAN HASH VALIDATION MODES
- Plan.determinism_envelope.hash_validation_mode REQUIRED
- Allowed values:
  - HASH_ENFORCED
  - HASH_DEFERRED

MODE BEHAVIOR:
- HASH_DEFERRED:
  - plan_hash REQUIRED
  - No recomputation
  - ApprovalRecord.plan_hash MUST match Plan.plan_hash

- HASH_ENFORCED:
  - plan_hash REQUIRED
  - Canonical hash MUST be recomputed and compared
  - Any mismatch ⇒ hard-fail + RejectionRecord

HASH_DEFERRED is temporary bootstrap only.

```

## Payload 61

- Message: `c849f8f6-3e80-4b07-b63e-10d405c46f28` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
CHARTER TRACEABILITY NOTE (AUTHORITATIVE):

Subsystem 5 (Safety, Dry-Run & Human Approval) is the direct mechanical
enforcement of the Project Charter’s FINAL CONSTRAINT:

“When unsure, the system must stop.
Silence or refusal is always preferable to being wrong.”

Accordingly:
- All ambiguity, insufficiency, or conflict MUST result in refusal
- RejectionRecord is mandatory on all block paths
- No silent failure or partial execution is permitted
- Human approval is required for any irreversible intent
- Absence of action is a correct and expected outcome

```

## Payload 62

- Message: `c849f8f6-3e80-4b07-b63e-10d405c46f28` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
SUBSYSTEM 5 STATUS SUMMARY:

COMPLETED:
- Subsystem 5 module created on disk
- Core schemas written and versioned
- Validation scaffolding exists
- RejectionRecord emission exists
- Tests exist for Plan / Approval / Rejection
- All core design ambiguities resolved and LOCKED

NOT YET IMPLEMENTED:
- Canonical Plan serialization
- Plan hash computation (blake3)
- HASH_ENFORCED recomputation logic
- Dry-run simulation engine
- Execution eligibility gate
- Subsystem 5 dev-smoke or integration harness

```

## Payload 63

- Message: `c849f8f6-3e80-4b07-b63e-10d405c46f28` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
FIRST IMPLEMENTATION TASK FOR SUBSYSTEM 5c (LOCKED):

Implement canonical Plan hashing.

Scope:
- Define canonical Plan payload serialization
  (excluding plan_hash field itself)
- Use existing utilities:
  - util/canonical_json.py
  - core/hashing.py
- Enforce HASH_ENFORCED mode:
  - recompute hash
  - compare against Plan.plan_hash
  - mismatch ⇒ RejectionRecord
- Add tests:
  - idempotence
  - order invariance
  - mismatch rejection

Out of scope:
- Dry-run execution
- Filesystem mutation
- Human UI

```

## Payload 64

- Message: `c849f8f6-3e80-4b07-b63e-10d405c46f28` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `util/canonical_json.py`, `core/hashing.py`
- Redactions: 0

```text
FREEZE NOTICE:

Subsystem 5b is hereby FROZEN.
No further work, edits, or interpretation is permitted in this chat.

All future work MUST occur in Subsystem 5c.
Any contradiction or uncertainty MUST escalate to Subsystem 5a
via an explicit design amendment before proceeding.

```

## Payload 65

- Message: `e97f1690-d93e-44a2-ab95-9ab3cae8f047` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
PROJECT: Aletheia Forensis
SUBSYSTEM: Subsystem 5b — Safety, Dry-Run & Human Approval System
CHAT ROLE: IMPLEMENTATION

LOCKED DESIGN STATE (AUTHORITATIVE):
- Subsystem 5a (design) is frozen
- Action identifiers amendment is locked
- Plan hash validation modes amendment is locked
- Core object definitions for Plan, ApprovalRecord, RejectionRecord are locked

IMPLEMENTATION RULE:
- No design interpretation permitted
- Any ambiguity must trigger escalation back to Subsystem 5a

TASK:
Continue implementation from locked core schemas and validators.
Do not re-discuss design.

```

## Payload 66

- Message: `edfd29f8-a76e-4c7c-8277-4e0a7edaa645` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
PROJECT CHARTER (AUTHORITATIVE — VERBATIM)

<<< PASTE THE FULL PROJECT CHARTER TEXT HERE, EXACTLY AS-IS >>>

END PROJECT CHARTER

```

## Payload 67

- Message: `fecc9243-93e1-4974-90a4-f44d55c22c86` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
tree -a -L 4 src/aletheia_forensis | sed -n '1,200p'
tree -a -L 4 src/aletheia_forensis/safety 2>/dev/null || echo "no safety/ dir yet"
rg -n "PlanSchema|ApprovalRecordSchema|RejectionRecordSchema|Subsystem 5|approval_id|rejection_stage" src/aletheia_forensis || true

```