# Alternate branch versions

Historical source recovery, 2026-12-15. Raw export: `TrueTrace/9b. AI Operator _ Library Doctor_69812eb7-8824-8331-8fc7-bac55e04638a.raw.json` (blob `70b4dae03b73baecfdcc25baa2e30480e15d6e28`); Markdown blob `5fb24eef929ae03db9be2aa0615f36756b84203a`. Source messages reproduced as historical evidence, not present-day runtime certification or new authorization.

These off-active-branch messages are not established as adopted; incomplete responses remain incomplete.

## user `22895352-f5a7-4901-a6c8-1e49089770c4`

{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "schema_id": "https://aletheia-forensis/schemas/operator/DoctorReportSchema_1.json",
  "schema_version": "1.0",
  "title": "DoctorReportSchema_1",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_id",
    "schema_version",
    "doctor_report_id",
    "evidence_snapshot_id",
    "policy_snapshot_id",
    "toolchain_manifest_id",
    "operator_scope",
    "inputs",
    "findings",
    "determinism"
  ],
  "properties": {
    "schema_id": {
      "const": "https://aletheia-forensis/schemas/operator/DoctorReportSchema_1.json"
    },
    "schema_version": { "const": "1.0" },
    "doctor_report_id": { "type": "string", "minLength": 1 },

    "evidence_snapshot_id": { "type": "string", "minLength": 1 },
    "policy_snapshot_id": { "type": "string", "minLength": 1 },
    "toolchain_manifest_id": { "type": "string", "minLength": 1 },

    "operator_scope": {
      "type": "object",
      "additionalProperties": false,
      "required": ["schema_id", "schema_version", "identity_scope_ids", "allowed_issue_types"],
      "properties": {
        "schema_id": { "const": "https://aletheia-forensis/schemas/operator/OperatorScopeSchema_1.json" },
        "schema_version": { "const": "1.0" },
        "identity_scope_ids": { "type": "array", "minItems": 1, "items": { "type": "string" } },
        "allowed_issue_types": { "type": "array", "minItems": 1, "items": { "type": "string" } }
      }
    },

    "inputs": {
      "type": "array",
      "minItems": 1,
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": ["artifact_id", "schema_key", "authoritative"],
        "properties": {
          "artifact_id": { "type": "string", "minLength": 1 },
          "schema_key": { "type": "string", "minLength": 1 },
          "authoritative": { "const": true }
        }
      }
    },

    "findings": {
      "type": "array",
      "minItems": 1,
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": ["finding_code", "severity", "stop_state", "authoritative_refs"],
        "properties": {
          "finding_code": { "type": "string", "minLength": 1 },
          "severity": { "type": "string", "enum": ["INFO", "WARNING", "ACTIONABLE"] },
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
          "authoritative_refs": {
            "type": "array",
            "minItems": 1,
            "items": { "type": "string", "minLength": 1 }
          },
          "recommended_action": { "type": "string" },
          "explanation": { "type": "string" }
        }
      }
    },

    "advisory_refs": {
      "type": "array",
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": ["advisory_packet_id", "used_for"],
        "properties": {
          "advisory_packet_id": { "type": "string", "minLength": 1 },
          "used_for": { "const": "explanation_only" }
        }
      }
    },

    "determinism": {
      "type": "object",
      "additionalProperties": false,
      "required": ["input_artifact_ids", "model_hash", "advisory_retrieval_set_id"],
      "properties": {
        "input_artifact_ids": { "type": "array", "items": { "type": "string" } },
        "model_hash": { "type": ["string", "null"] },
        "advisory_retrieval_set_id": { "type": ["string", "null"] }
      }
    },

    "created_at": { "type": "string" }
  }
}

DoctorReportSchema_1.json

---

## assistant `4f857bf3-ef0c-49aa-ac0b-49c9840f8d75`

Fair call. I’ll be concise.

**What I did wrong:**  
I over-explained. You already have the runner and schema; you didn’t need a lecture.

**Where

---

## user `8c6a9022-c0bc-4f19-9ecf-ab4260f2f492`

I'm about to start this. it takes a couple min to finish anyway, so I need you to give me a clean hand-off and I want you to explain in that hand-off that the new chat is not to start sending books out because its a new chat. it needs to stay in this same deep dive mode we're in now. as soon as this chat started you clogged up a shit ton of memory expanding on shit you absolutely didn't need to. I'm gonna go take a shower after I start this and I'll be back.

---

## user `a327237a-46cc-4ffc-ab0d-0de1515b7c80`

wtf are you doing writing a book in here?

---

## assistant `b74d9372-f58e-4ed0-86cd-fdd7b74959a3`

Got it — this schema is **very specific**, and it also explains why your current `dev_movies_test.py` can’t just “dump a report” without using the existing operator plumbing.

### What the schema forces (non-negotiable)
A valid `DoctorReportSchema_1.json` instance **must** include:

- `toolchain_manifest_id` (**required**)
- `operator_scope` with:
  - `identity_scope_ids` (**minItems=1**, required)
  - `allowed_issue_types` (**minItems=1**, required)
- `inputs[]` with authoritative artifact references:
  - `artifact_id`, `schema_key`, `authoritative: true`
- `determinism` object with:
  - `input_artifact_ids[]`
  - `model_hash` (nullable)
  - `advisory_retrieval_set_id` (nullable)

Your `dev_movies_test.py` currently has **no toolchain manifest**, and it has **no identity_scope_ids** concept at all — meaning a compliant DoctorReport has to be built through the **existing operator scope + toolchain + ids/build** conventions you already wired into `operator/`.

If I “invent”:
- a fake `toolchain_manifest_id`, or
- a fake `identity_scope_id`,
you’ll either violate your governance *or* break your existing operator validation/tests (which you said are already passing).

So: ✅ schema received, but I still need the operator implementations that *define the valid values and how they’re computed*.

---

## One hardening step from here
**Goal:** Make `dev_movies_test.py` emit a schema-valid `DoctorReport` using your existing operator build/validate/id logic.

To do that without guessing, paste these files next (verbatim):

1) `src/aletheia_forensis/operator/object.py`  
2) `src/aletheia_forensis/operator/build.py`  
3) `src/aletheia_forensis/operator/validate.py`  
4) `src/aletheia_forensis/operator/ids.py`  
5) `src/aletheia_forensis/operator/tests/test_doctor_report_schema.py`  
6) `src/aletheia_forensis/operator/tests/test_doctor_report_determinism.py`  
7) `src/aletheia_forensis/operator/schemas/OperatorScopeSchema_1.json` *(because your DoctorReport embeds it and requires `identity_scope_ids` semantics)*  
8) `src/aletheia_forensis/toolchain/build.py` and `src/aletheia_forensis/toolchain/persist.py` *(because `toolchain_manifest_id` is required and must be produced the same way as the rest of your system)*

That’s it.

---

## What I will produce immediately after you paste those
Full-file replacements (no patches) for:

- **`src/aletheia_forensis/dev_movies_test.py`**  
  Adds a post-scan step that:
  - constructs/loads a valid `OperatorScope` (with real `identity_scope_ids`)
  - runs a `doctor` function that detects duplicates **by authoritative `file_hash`**
  - builds a DoctorReport through your existing `operator/build.py`
  - validates via `operator/validate.py`
  - binds `toolchain_manifest_id` correctly
  - prints `doctor_report_id` + summary

If any operator code changes are required (e.g., adding a finding code constant or a “duplicate

---

## assistant `edf81ba0-9df6-426f-a404-a13c35f20b8b`

Got it. Here is a **clean, copy-paste hand-off** exactly in the format and tone you want.  
This is meant to be pasted **verbatim** into the new chat.

---

```
PROJECT: Aletheia Forensis — The Reel Forensics Engine
SUBSYSTEM: 9b — AI Operator / Library Doctor
CHAT ROLE: IMPLEMENTATION & HARDENING (CONTINUATION)

────────────────────────────────────────
AUTHORITATIVE CONTEXT (DO NOT REWRITE)
────────────────────────────────────────

CORE STATUS:
- Core forensic subsystems (Evidence, Identity, Quality, Dupe/Mislabel): COMPLETE & LOCKED
- Safety / Approval / Dry-Run: COMPLETE & LOCKED
- Termination & Governance (Subsystem 6): COMPLETE & LOCKED
- Advisory Intelligence Layer (Subsystem 8): COMPLETE, INERT, LOCKED
- Operator schemas, IDs, determinism, validation, import boundaries: IMPLEMENTED & PASSING
- All pytest tests: PASSING
- Operator remains IO-FREE by contract

LIVE HARNESS (MANDATORY REGRESSION):
/run/media/deck/20 TB/movies_test

Harness command:
PYTHONPATH=src .venv/bin/python -m aletheia_forensis.dev_movies_test "/run/media/deck/20 TB/movies_test"

Unit tests are NOT sufficient alone. Every Operator change must be proven on the live filesystem harness.

────────────────────────────────────────
CURRENT IMPLEMENTATION STATE
────────────────────────────────────────

- dev_movies_test.py:
  - Walks real filesystem deterministically
  - Computes authoritative BLAKE3 hashes
  - Persists PolicySnapshot
  - Persists EvidenceSnapshot
  - Persists immutable EvidenceObjects
  - Builds and persists DoctorReport
  - Prints doctor_report_id and doctor_report_path

- DoctorReport:
  - Schema-validated
  - Snapshot-bound
  - Deterministic ID
  - Persisted under evidence_store/operator_reports/

- Operator Doctor logic (current):
  1) DUPLICATE_CONTENT
     - Authoritative: identical file_hash → EvidenceObject IDs
     - Severity: ACTIONABLE
     - Stop state: BLOCKED_HUMAN
     - Filenames/paths used ONLY in explanation

  2) POSSIBLE_SAME_RUNTIME
     - Authoritative-derived: ffprobe runtime (from bytes, not names)
     - Severity: WARNING
     - Stop state: UNKNOWN_PENDING
     - Indicates possible different encodes of same movie
     - Does NOT assert identity
     - EvidenceObject IDs are authoritative refs
     - Paths are explanation-only

- ffprobe is treated as part of the dev toolchain
  - If unavailable, runtime detection is skipped deterministically
  - No fake findings are invented

────────────────────────────────────────
WHAT IS CURRENTLY RUNNING
────────────────────────────────────────

A live run is in progress against:
"/run/media/deck/20 TB/movies_test"

Expected behavior:
- Duplicate byte-identical files trigger DUPLICATE_CONTENT
- Same-movie different-encode files (same runtime, different hashes) trigger POSSIBLE_SAME_RUNTIME
- DoctorReport persisted and printed

────────────────────────────────────────
CRITICAL COMMUNICATION RULE FOR THIS CHAT
────────────────────────────────────────

This chat is in **deep-dive hardening mode**.

DO NOT:
- Write long explanations
- Re-explain established architecture
- Speculate or brainstorm
- Expand scope
- Introduce new abstractions
- Send “books”

DO:
- One step at a time
- Concrete observations
- Surgical changes only
- Full-file replacements when requested
- Treat live harness output as authoritative

If verbosity increases, STOP and correct immediately.

────────────────────────────────────────
NEXT STEP (AFTER LIVE RUN COMPLETES)
────────────────────────────────────────

- Confirm whether POSSIBLE_SAME_RUNTIME fired
- Validate findings count and stop states
- Decide whether to:
  - Lock current Doctor behavior, or
  - Add one additional byte-derived heuristic (only if justified)

No other work proceeds until the live run is reviewed.

────────────────────────────────────────
END HAND-OFF
────────────────────────────────────────
```

---

Go start the run and take your shower.  
When you’re back, paste the **new chat**, then paste **only**:

- `doctor_findings:` line
- any `POSSIBLE_SAME_RUNTIME` findings (if present)

I’ll stay in **this exact mode**.
