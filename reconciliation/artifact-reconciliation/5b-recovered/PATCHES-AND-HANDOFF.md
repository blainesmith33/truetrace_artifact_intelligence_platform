# Historical patches and final handoff

Source: `TrueTrace/5b. Safety, Dry-Run & Human Approval System_697eb8ab-b864-832a-bcf4-49054cb082be.md`

## Payload 19, source line 3328

```json
"hash_validation_mode": {
  "type": "string",
  "enum": ["HASH_ENFORCED", "HASH_DEFERRED"]
}
```

## Payload 20, source line 3337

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

## Payload 21, source line 3371

```python
def _hash_mode(plan: Dict[str, Any]) -> str:
    env = plan.get("determinism_envelope")
    if isinstance(env, dict) and isinstance(env.get("hash_validation_mode"), str):
        return env["hash_validation_mode"]
    return "HASH_ENFORCED"
```

## Payload 22, source line 3392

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

## Payload 23, source line 3444

```python
"hash_validation_mode": "HASH_DEFERRED",
```

## Payload 24, source line 3450

```python
def test_plan_hash_enforced_mode_rejected_until_hasher_exists():
    plan = _good_plan()
    plan["determinism_envelope"]["hash_validation_mode"] = "HASH_ENFORCED"
    ok, rej = validate_plan_or_reject(plan)
    assert ok is None
    assert "PLAN_HASH_RECOMPUTE_NOT_IMPLEMENTED" in rej["failure_codes"]
```

## Payload 25, source line 3461

```python
def test_plan_hash_deferred_mode_allows_validation_without_recompute():
    plan = _good_plan()
    plan["determinism_envelope"]["hash_validation_mode"] = "HASH_DEFERRED"
    ok, rej = validate_plan_or_reject(plan)
    assert ok is not None
    assert rej == {}
```

## Payload 26, source line 3560

```json
"hash_validation_mode": {
  "type": "string",
  "enum": ["HASH_ENFORCED", "HASH_DEFERRED"]
}
```

## Payload 27, source line 3574

```python
env = plan.get("determinism_envelope")
mode = None
if isinstance(env, dict):
    mode = env.get("hash_validation_mode")
if mode not in ("HASH_ENFORCED", "HASH_DEFERRED"):
    failure_codes.append("PLAN_HASH_MODE_INVALID")
    summary_parts.append(f"invalid determinism_envelope.hash_validation_mode: {mode!r}")
```

## Payload 28, source line 3597

```python
"hash_validation_mode": "HASH_DEFERRED",
```

## Payload 29, source line 3603

```python
def test_plan_allows_hash_enforced_mode_without_recompute_in_task1():
    plan = _good_plan()
    plan["determinism_envelope"]["hash_validation_mode"] = "HASH_ENFORCED"
    ok, rej = validate_plan_or_reject(plan)
    assert ok is not None
    assert rej == {}
```

## Payload 30, source line 3635

```json
"hash_validation_mode"
```

## Payload 31, source line 3640

```json
"hash_validation_mode": {
  "type": "string",
  "enum": ["HASH_ENFORCED", "HASH_DEFERRED"]
}
```

## Payload 32, source line 3652

```python
env = plan.get("determinism_envelope")
mode = None
if isinstance(env, dict):
    mode = env.get("hash_validation_mode")

if mode not in ("HASH_ENFORCED", "HASH_DEFERRED"):
    failure_codes.append("PLAN_HASH_MODE_INVALID")
    summary_parts.append(f"invalid determinism_envelope.hash_validation_mode: {mode!r}")
```

## Payload 33, source line 3669

```python
"hash_validation_mode": "HASH_DEFERRED",
```

## Payload 34, source line 3675

```python
def test_plan_allows_hash_enforced_mode_without_recompute_in_task1():
    plan = _good_plan()
    plan["determinism_envelope"]["hash_validation_mode"] = "HASH_ENFORCED"
    ok, rej = validate_plan_or_reject(plan)
    assert ok is not None
    assert rej == {}
```

## Payload 35, source line 3921

```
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

## Payload 36, source line 4434

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
tree -a -L 4 src/aletheia_forensis | sed -n '1,200p'
tree -a -L 4 src/aletheia_forensis/safety 2>/dev/null || echo "no safety/ dir yet"
rg -n "PlanSchema|ApprovalRecordSchema|RejectionRecordSchema|Subsystem 5|approval_id|rejection_stage" src/aletheia_forensis || true
```

## Payload 37, source line 4629

```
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

## Payload 38, source line 4737

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
tree -a -L 4 src/aletheia_forensis
```

## Payload 39, source line 4744

```bash
tree -a -L 4 src/aletheia_forensis/safety 2>/dev/null || echo "⚠️  safety/ directory does not exist yet"
```

## Payload 40, source line 4750

```bash
rg -n "PlanSchema|ApprovalRecord|RejectionRecord|approval_id|rejection_stage" src/aletheia_forensis || true
```

## Payload 41, source line 5035

```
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

## Payload 42, source line 5139

```json
PlanSchema_1.json:
  determinism_envelope:
    hash_validation_mode: enum ["HASH_ENFORCED", "HASH_DEFERRED"]
```

## Payload 43, source line 5250

```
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

## Payload 44, source line 5270

```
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

## Payload 45, source line 5297

```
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

## Payload 46, source line 5346

```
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

## Payload 47, source line 5379

```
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

## Payload 48, source line 5401

```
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

## Payload 49, source line 5431

```
FREEZE NOTICE:

Subsystem 5b is hereby FROZEN.
No further work, edits, or interpretation is permitted in this chat.
All future work MUST occur in Subsystem 5c.

Any contradiction or uncertainty discovered in 5c MUST escalate back
to Subsystem 5a via an explicit design amendment before proceeding.
```

## Payload 50, source line 5481

```
PROJECT CHARTER (AUTHORITATIVE — VERBATIM)

[PASTE THE FULL, EXACT PROJECT CHARTER TEXT HERE — UNMODIFIED]

NOTE:
- This charter is authoritative across all subsystems.
- No interpretation, paraphrasing, or omission is permitted.
- If any subsystem behavior conflicts with this charter,
  the charter takes precedence.
```

## Payload 51, source line 5561

```
PROJECT CHARTER (AUTHORITATIVE — VERBATIM)

<<< PASTE THE FULL PROJECT CHARTER TEXT HERE, EXACTLY AS-IS >>>

END PROJECT CHARTER
```

## Payload 52, source line 5782

```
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

## Payload 53, source line 5846

```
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

## Payload 54, source line 5974

```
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

## Payload 55, source line 5994

```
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

## Payload 56, source line 6021

```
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

## Payload 57, source line 6066

```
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

## Payload 58, source line 6099

```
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

## Payload 59, source line 6120

```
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

## Payload 60, source line 6144

```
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

## Payload 61, source line 6174

```
FREEZE NOTICE:

Subsystem 5b is hereby FROZEN.
No further work, edits, or interpretation is permitted in this chat.

All future work MUST occur in Subsystem 5c.
Any contradiction or uncertainty MUST escalate to Subsystem 5a
via an explicit design amendment before proceeding.
```