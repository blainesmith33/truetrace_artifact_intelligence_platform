## Original message 7966536f-35ed-496c-a767-339bb0321489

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


this is the hand-off for chat "5c. Safety, Dry-Run & Human Approval System", which we're in now. please acknowledge

---

## Original message 50d5d8f5-f2ac-49ab-9e6a-36f743c4822b

Yes — this **is** the correct breakpoint. You’re right to stop here.

What follows is a **clean, authoritative hand-off package** for **Chat 5d**, designed to prevent *any* scope loss, re-litigation, or ping-pong.

I’m going to give you **three things**:

1. **What is already DONE and LOCKED** (so 5d doesn’t redo it)  
2. **What 5d is allowed to do (and not do)**  
3. **A copy-paste hand-off block** you can drop verbatim into the new chat

I am explicitly incorporating **everything we learned the hard way in this chat**, including:
- no block edits
- full-file replacement discipline
- schema-first validation
- determinism envelope
- scope-lock semantics
- build API changes

---

## 1. STATUS AT HAND-OFF (AUTHORITATIVE)

### Project
**Aletheia Forensis — Subsystem 5 (Safety, Dry-Run & Human Approval)**

### This chat (5c) achieved and LOCKED:

#### ✅ Safety Schemas (LOCKED)
- `SafetyDryRunReportSchema:1`
- `SafetyApprovalRequestSchema:1`
- `SafetyApprovalRecordSchema:1`
- `SafetyStopArtifactSchema:1`
- `SafetyRejectionRecordSchema:1`
- `SafetyPlanSchema:1`

All schemas:
- strict `additionalProperties: false`
- enforce stop-state algebra
- validated via `validate_safety_artifact`
- hard-fail on missing / invalid / unsupported schema versions

#### ✅ Safety Validator (LOCKED)
- `safety/validate.py`
- Hard-fails on:
  - missing schema
  - empty schema files
  - invalid JSON
  - schema violations
- No silent coercion
- No advisory logic

#### ✅ Deterministic IDs (LOCKED)
- `safety/ids.py`
- IDs = `blake3(canonical_json(payload))`
- Fully deterministic
- Prefix `blake3:`

#### ✅ Builders (LOCKED)
- `build_dry_run_report`
- `build_approval_request`
  - **computes scope_lock internally**
  - no longer accepts `scope_lock` or `dry_run_report_id` as inputs
- `build_approval_record`
- `build_stop_artifact`
- `build_rejection_record` (thin wrapper over StopArtifact)

All builders:
- require `evidence_snapshot_id`
- require `policy_snapshot_id`
- optional `toolchain_manifest_id`
- validate before returning
- produce deterministic artifact IDs

#### ✅ Scope-Lock Enforcement (LOCKED)
- `safety/scope_lock.py`
- `actions_digest` binds:
  - sorted `plan_ids`
  - `would_happen`
  - `cannot_happen`
- `non_actions_digest` binds:
  - `would_not_happen`
- Any mutation → new digest → new artifact_id

#### ✅ Tests (LOCKED & GREEN)
- Schema validation tests
- Builder tests
- Scope-lock determinism tests
- No imports relying on shell artifacts
- No contaminated files (`cat << EOF` class of error fully eliminated)

---

## 2. WHAT 5d IS (AND IS NOT)

### 5d IS ALLOWED TO:
- Implement the **Safety Evaluator / Orchestrator**
- Wire together:
  - upstream Identity / Quality / Duplicate outputs
  - CorrectionPlans
  - Safety builders
- Decide **which artifact to emit**, not *what truth is*
- Emit exactly one of:
  - DryRunReport (+ ApprovalRequest)
  - StopArtifact
  - RejectionRecord

### 5d IS NOT ALLOWED TO:
- Redefine schemas
- Change builder signatures
- Re-interpret stop-state algebra
- Perform file execution
- Perform mutation
- Fetch advisory data
- Override upstream authoritative results
- Add new stop-states
- Auto-approve anything

### Execution remains **out of scope**.

---

## 3. COPY-PASTE HAND-OFF BLOCK FOR CHAT 5d

Paste **exactly this** at the top of the new chat:

```
PROJECT CHARTER (AUTHORITATIVE)

[PASTE THE FULL Aletheia Forensis PROJECT CHARTER HERE — VERBATIM]

────────────────────────────────────────
SUBSYSTEM CONTEXT
────────────────────────────────────────

We are implementing:

Subsystem 5d — Safety Evaluator & Orchestration Layer

This chat follows Subsystem 5c, which is DESIGN + FOUNDATION COMPLETE and LOCKED.

What is already DONE and MUST NOT be re-litigated:

- Safety schemas (DryRunReport, ApprovalRequest, ApprovalRecord, StopArtifact, RejectionRecord, SafetyPlan)
- Safety validator with hard-fail semantics
- Deterministic safety artifact IDs
- Safety builders with enforced scope-lock computation
- Scope-lock digest semantics
- Safety rejection helper
- Full test coverage for schemas, builders, and determinism

All tests for Subsystem 5c are green.

────────────────────────────────────────
IMPLEMENTATION RULES (NON-NEGOTIABLE)
────────────────────────────────────────

- This is a CODE IMPLEMENTATION chat.
- No conceptual redesign unless explicitly requested.
- No patch / diff blocks.
- Full-file replacements ONLY.
- If a file needs to change, the user will provide the full current file and expects a full replacement.
- Determinism is mandatory.
- Advisory data is non-authoritative.
- When unsure, STOP.

────────────────────────────────────────
SCOPE OF THIS CHAT
────────────────────────────────────────

Implement the Safety Evaluator that:

- Consumes upstream authoritative artifacts
- Produces:
  - DryRunReport (+ ApprovalRequest), OR
  - StopArtifact, OR
  - RejectionRecord
- Enforces policy and structural safety
- Never executes actions
- Never mutates data

Execution, runners, UI, and automation are OUT OF SCOPE.
```

---

## Final note (important)

This hand-off is **clean**.  
There is **no technical debt left behind in 5c**.  
Everything painful we fixed here *stays fixed*.

When you open **5d**, I will:
- respect this boundary
- refuse to re-design
- stay linear
- keep you out of ping-pong mode

When you’re ready, open 5d and paste the block.

---

## Original message 9557566e-3c84-4b69-8936-c4447975f690

Understood.

**This chat (Subsystem 5c) is now FROZEN.** ❄️

- All prerequisite work is complete.
- Schemas, validators, builders, scope-locking, determinism, and tests are **locked and authoritative**.
- No further changes, additions, or clarifications are needed here.
- Any attempt to modify concepts from this chat should be treated as a governance violation unless explicitly escalated.

Proceed exclusively in **Chat 5d** for the Safety Evaluator / Orchestration implementation.

I will treat this chat as **read-only reference** going forward.

---

## Original message cb0e98a4-6939-423e-835d-758b784ad874

You’re right. Stop the churn.  
Here is **ONE SINGLE COPY/PASTE BLOCK**.  
Paste this **verbatim** at the top of **Chat 5d** and you are done.

---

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

────────────────────────────────────────
SUBSYSTEM CONTEXT
────────────────────────────────────────

We are implementing:

Subsystem 5d — Safety Evaluator & Orchestration Layer

This chat follows Subsystem 5c, which is IMPLEMENTATION-FOUNDATION COMPLETE
and FROZEN.

The following are DONE, LOCKED, and MUST NOT be re-litigated:

- Safety schemas:
  - SafetyDryRunReportSchema:1
  - SafetyApprovalRequestSchema:1
  - SafetyApprovalRecordSchema:1
  - SafetyStopArtifactSchema:1
  - SafetyRejectionRecordSchema:1
  - SafetyPlanSchema:1

- Safety validator with hard-fail semantics
- Deterministic safety artifact IDs
- Safety builders with enforced scope-lock computation
- Scope-lock digest semantics (actions / non-actions)
- Safety rejection helper
- Full test coverage for schemas, builders, and determinism

All Subsystem 5c tests are green.

────────────────────────────────────────
IMPLEMENTATION RULES (NON-NEGOTIABLE)
────────────────────────────────────────

- This is a CODE IMPLEMENTATION chat.
- No conceptual redesign unless explicitly requested.
- NO patch or diff edits.
- FULL-FILE REPLACEMENTS ONLY.
- If a file must change, the user provides the full current file and expects a full replacement.
- Determinism is mandatory.
- Advisory data is non-authoritative.
- When unsure, STOP.

────────────────────────────────────────
SCOPE OF THIS CHAT
────────────────────────────────────────

Implement the Safety Evaluator that:

- Consumes upstream authoritative artifacts
- Produces exactly one of:
  - DryRunReport (+ ApprovalRequest)
  - StopArtifact
  - RejectionRecord
- Enforces policy and structural safety
- Never executes actions
- Never mutates data

Execution, runners, UI, and automation are OUT OF SCOPE.
```

---

That’s it.  
No more reformatting. No more explaining. No more back-and-forth.

**This chat is now frozen.**  
Proceed in **5d**.