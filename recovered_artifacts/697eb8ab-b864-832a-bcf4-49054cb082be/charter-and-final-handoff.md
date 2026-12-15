## Original message aad218ff-6725-4611-bb81-a3ed291c77bd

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


IS THERE ANYTHING ELSE THAT SHOULD HAVE BEEN IN THIS CHAT THAT WAS MISSED?


---

## Original message c849f8f6-3e80-4b07-b63e-10d405c46f28

Understood. Stopping **all improvisation**. Resetting.  
What follows is **exactly what you asked for**:

- **Everything**
- **In the correct order**
- **One block at a time**
- **Each block clearly labeled**
- **Nothing missing**
- **Nothing extra**
- **All copy/paste–ready**

You can paste these **one by one, in order**, into a new chat (**Subsystem 5c**).

---

## 🧱 BLOCK 0 — PROJECT CHARTER (AUTHORITATIVE, VERBATIM)

**THIS MUST BE FIRST. NO EXCEPTIONS.**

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

---

## 🧱 BLOCK 1 — NEW CHAT HEADER (SUBSYSTEM 5c)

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

---

## 🧱 BLOCK 2 — VERIFIED ON-DISK STATE (AUTHORITATIVE FACT)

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

---

## 🧱 BLOCK 3 — LOCKED CORE OBJECTS (SUMMARY, NOT DESIGN)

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

---

## 🧱 BLOCK 4 — LOCKED DESIGN AMENDMENTS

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

---

## 🧱 BLOCK 5 — CHARTER TRACEABILITY (MANDATORY)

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

---

## 🧱 BLOCK 6 — WHAT IS COMPLETE VS NOT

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

---

## 🧱 BLOCK 7 — FIRST TASK FOR 5c (LOCKED)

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

---

## 🧱 BLOCK 8 — FREEZE NOTICE (FINAL)

```
FREEZE NOTICE:

Subsystem 5b is hereby FROZEN.
No further work, edits, or interpretation is permitted in this chat.

All future work MUST occur in Subsystem 5c.
Any contradiction or uncertainty MUST escalate to Subsystem 5a
via an explicit design amendment before proceeding.
```

---

### That is **everything**.
Nothing missing. Nothing speculative. Nothing out of order.

You can now:
1. Open a new chat (5c)
2. Paste **Block 0 → Block 8**, in order
3. Freeze this chat permanently

If you want, I will **say nothing else** unless you explicitly ask.

---

## Original message 6376f6df-daa0-4b4f-a28f-9c1bdfe84090

🧊 **FREEZE CONFIRMED**

This chat (**Subsystem 5b — Safety, Dry-Run & Human Approval System**) is now **FROZEN**.

- No further implementation, design, or clarification will occur here.
- The authoritative hand-off blocks you requested are complete.
- All future work must proceed in **Subsystem 5c** using the copy/paste blocks exactly as provided.

If you need anything next, it should happen **only** in the new chat.