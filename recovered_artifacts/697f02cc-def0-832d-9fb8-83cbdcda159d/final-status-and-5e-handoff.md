## Original message b3e94785-d65d-49dd-a706-6f8651efaaf1

Memory updated with the **current `safety/` subtree** you pasted (files + schemas + tests).

Below is what’s **done**, what **still needs work**, and then the **copy/paste block** to start **Subsystem 5e** (new chat) and freeze this one.

---

## Status summary for Subsystem 5d

### ✅ DONE / LOCKED (already green before 5d)
From your Subsystem 5c foundation (you stated all tests green and frozen):

- Schemas exist and are authoritative:
  - `SafetyDryRunReportSchema:1`
  - `SafetyApprovalRequestSchema:1`
  - `SafetyApprovalRecordSchema:1`
  - `SafetyStopArtifactSchema:1`
  - `SafetyRejectionRecordSchema:1`
  - `SafetyPlanSchema:1`
- `safety/validate.py`:
  - strict hard-fail semantics
  - schema allowlist + cached loaders/validators
  - strict convenience entrypoints (`validate_*_strict`)
- Deterministic safety artifact IDs (via `safety/ids.py` + builder flow)
- Scope-lock digest semantics (`safety/scope_lock.py`)
- Rejection helper exists (`safety/rejection.py`)
- Builder layer exists (`safety/build.py`)
- Tests exist for core behaviors (validation, determinism, etc.)

### ✅ DONE in 5d (created/added)
- `safety/evaluator_types.py` defines the evaluator IO types (inputs + union results).
- `safety/evaluator.py` exists and is intended to:
  - validate plan
  - enforce snapshot binding
  - output exactly one of (DryRunReport (+ optional ApprovalRequest)) OR StopArtifact OR RejectionRecord
  - never execute, never mutate

### ❌ What is currently broken / mismatched (must be fixed in 5e)

1) **Plan schema mismatch vs tests + evaluator expectations**
   - Your `PlanSchema_1.json` (you pasted) is **IDs-only**:
     - required: `schema_version`, `artifact_type`, `plan_id`, `evidence_snapshot_id`, `policy_snapshot_id`, `upstream_plan_ids`
     - **no `actions`**, **no `approvals_required`**
   - Several tests (and earlier evaluator variants) are still building plans like:
     - `{"actions":[...], "approvals_required":...}`
   - Result: strict validation correctly halts, and tests fail expecting DRY_RUN.

2) **StopArtifact schema forbids `notes`**
   - `StopArtifactSchema_1.json` has `additionalProperties: false` and does **not** include `notes`.
   - Your builder currently tries to include `notes` (or evaluator injects detail via notes), causing:
     - `Additional properties are not allowed ('notes' was unexpected)`
   - Correct approach: **encode details into `reasons[]`** (or update schema—NOT allowed, schema is locked).

3) **RejectionRecord stop_state is schema-locked**
   - Your `RejectionRecordSchema_1.json` sets:
     - `"stop_state": { "const": "HALT_STRUCTURAL" }`
   - Any builder/evaluator that attempts to pass arbitrary stop_state into a rejection record is wrong.

4) **One file you called out as “empty”**
   - You said “this file is empty” but didn’t include which file path in that message.
   - In 5e we should locate it quickly (likely a missing evaluator/test helper) and replace it.

---

## What “done” means for freezing 5d
We freeze this chat as “we created the 5d skeleton and discovered the real breakage is *alignment* between:**
- `PlanSchema_1.json` (IDs-only, locked)
- evaluator behavior
- test suite expectations
- StopArtifact’s no-notes constraint
- RejectionRecord stop_state const constraint

The actual code fixes will be executed in 5e via full-file replacements one at a time, as you prefer.

---

# COPY/PASTE BLOCK FOR NEW CHAT: “Subsystem 5e — Safety Evaluator Alignment & Test Repair”

> Paste everything below as the first message in the new chat.

```text
PROJECT CHARTER (AUTHORITATIVE)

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

Subsystem 5e — Safety Evaluator Alignment & Test Repair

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
- Full test coverage for schemas, builders, and determinism (5c baseline)

All Subsystem 5c tests were green before 5d.

────────────────────────────────────────
IMPLEMENTATION RULES (NON-NEGOTIABLE)
────────────────────────────────────────

- This is a CODE IMPLEMENTATION chat.
- No conceptual redesign unless explicitly requested.
- NO patch or diff edits.
- FULL-FILE REPLACEMENTS ONLY.
- If a file must change, I will provide the full current file and expect a full replacement.
- Determinism is mandatory.
- Advisory data is non-authoritative.
- When unsure, STOP.

────────────────────────────────────────
SCOPE OF THIS CHAT
────────────────────────────────────────

Bring Subsystem 5d to GREEN by aligning evaluator + tests to the LOCKED schemas.

Known breakpoints to fix (do not ignore):
1) SafetyPlanSchema:1 (PlanSchema_1.json) is IDs-only:
   - required: schema_version, artifact_type, plan_id, evidence_snapshot_id, policy_snapshot_id, upstream_plan_ids
   - NO actions field
   - NO approvals_required field

2) StopArtifactSchema:1 forbids notes/extra props (additionalProperties=false).
   - If detail is needed, encode it into reasons[].

3) RejectionRecordSchema:1 has stop_state const "HALT_STRUCTURAL".
   - Builder/evaluator must not attempt arbitrary stop_state for rejections.

Workflow:
- We will go one file at a time: I paste the full file, you return a full replacement.

Execution, runners, UI, and automation are OUT OF SCOPE.
```

---

If you want, in 5e start by pasting **the single test file you most want fixed first** (I’d do `safety/tests/test_evaluator_happy_path.py`), and we’ll drive it to match `PlanSchema_1.json` exactly.

---

## Original message 82112453-e53b-41ea-aa9a-70b400f73f8a

Understood.

This chat is now **FROZEN**.

- No further design changes will be made here.
- No additional fixes or suggestions will be introduced in this thread.
- This conversation stands as the **historical record** of Subsystem 5d discovery and diagnosis.
- All further work continues **only** in **Subsystem 5e** using the copy/paste block already provided.

When you’re ready, open the new chat and paste the 5e block verbatim.