## Original message b4a9b6d1-e586-470c-aa6e-9bbebf71e3bb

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

---

## Original message 3996ed89-4e9f-4a04-a771-f173f7d8a9f1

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

---

## Subsystem 5d implementation contract

Below is a concrete, code-facing contract for the evaluator (no redesign of 5c—this is purely how 5d should *use* the already-locked schemas/builders/validators).

### Inputs (authoritative only)
The evaluator should accept a single “bundle” of already-persisted upstream artifacts (or their parsed dicts), at minimum:

- `policy_snapshot_id` (string, blake3:…)
- `evidence_snapshot_id` (string, blake3:…)
- `toolchain_manifest_id` (string, if your project now enforces it globally)
- `SafetyPlan` (schema `SafetyPlanSchema:1`) — the *only* thing describing intended actions/non-actions
- Optional “supporting context” artifacts for explanation only (never decision-driving):
  - correction plan (from dupe/mislabel)
  - identity/quality/duplicate objects
  - any prior safety artifacts (for audit trails)

**Hard rule (already aligned to your governance):** if any required ID link is missing or mismatched (plan says one evidence_snapshot_id but caller provides another), the evaluator returns a **StopArtifact** with a structural halt classification (see below).

### Outputs (exactly one)
- **DryRunReport** *(always produced if the plan is structurally valid and policy-allowable)*  
  - If approvals are required: also produce an **ApprovalRequest** paired to the same scope-lock digest.
- **StopArtifact** *(for structural invalidity or authoritative conflicts)*  
- **RejectionRecord** *(for policy-based refusal where the plan is “well-formed” but disallowed)*

That last split matters: **StopArtifact = “cannot even safely describe/queue this”** vs **RejectionRecord = “we can describe it, but policy forbids it.”**

---

## Stop-state mapping for 5d (using your locked algebra)

Even if Safety has its own schema names, the evaluator should classify halts consistently:

- **HALT_STRUCTURAL**  
  Use when:
  - schema version unsupported / validation hard-fails
  - missing required IDs (policy/evidence/toolchain) or mismatched IDs
  - invalid scope-lock digest computation prerequisites
  - references to non-existent upstream authoritative artifacts
  - plan contains unknown action kinds / malformed action payloads

- **HALT_CONFLICT**  
  Use when:
  - authoritative artifacts contradict each other in a way that makes safety evaluation non-deterministic or ambiguous (e.g., two authoritative plans both “current” for same scope; or evidence snapshot mismatch inside referenced authoritative objects)

- **BLOCKED_HUMAN**  
  Use when:
  - the only reason evaluation cannot proceed is missing human-provided approval artifacts *and the evaluator’s job is to require them at this stage*  
  (In your stated scope, though, 5d mainly *requests* approval; it shouldn’t require an existing approval unless you explicitly route “approval checking” into 5d.)

Everything else should end in a DryRunReport (+ ApprovalRequest) or a RejectionRecord.

---

## Determinism envelope for 5d

5d must be bitwise deterministic given identical inputs. Practically:

- Never read the filesystem (except for explicitly provided, already-digested artifact bytes if that’s your pattern)
- Never consult time for decisions (timestamps can exist, but must be builder-provided in a controlled way consistent with 5c)
- Never consult advisory sources
- Use only:
  - canonical-validated plan + policy snapshot + evidence snapshot IDs
  - scope-lock digest computation (already locked in 5c)
  - fixed decision rules that map plan → outcome

If the evaluator *adds any new derived artifact IDs*, they must be derived using the same deterministic ID machinery you already have in 5c (no “random” UUIDs, no current time in the hash input unless that time is itself part of the authoritative input).

---

## Policy enforcement: the minimal set 5d must check

5d’s policy checks should be framed as “allow/deny with reasons,” never as reinterpretation of upstream intent.

At minimum:

1. **Read-only default / no execution guarantee**
   - Ensure no step implies execution (but since 5d doesn’t execute, this becomes a validation: the plan action-types must be purely declarative “proposed operations,” not shell commands or runner instructions).

2. **Action allowlist**
   - Each action kind in the SafetyPlan must be in a policy allowlist (or a policy rule-table).
   - Unknown action kind ⇒ HALT_STRUCTURAL (not reject), because it’s not safely interpretable.

3. **Destructive classification**
   - Any action that mutates, deletes, moves, overwrites, or alters library state must be flagged “requires approval.”
   - If policy forbids destructive actions entirely (or forbids a subset), return **RejectionRecord** with explicit policy rule references.

4. **Reversibility requirement**
   - If the plan includes an action class that is not reversible (by definition or by missing rollback fields), policy may:
     - forbid it ⇒ RejectionRecord
     - or require elevated approval class (if your schemas support tiers)

5. **Scope-lock integrity**
   - Recompute scope-lock digest from the plan (via 5c builder logic) and assert it matches what the plan claims (if the plan carries it), or store it into the outputs.
   - Any mismatch ⇒ HALT_STRUCTURAL.

---

## Concrete module shape (suggested)

This is the smallest clean split that keeps 5d focused and testable:

- `src/aletheia_forensis/safety/evaluator.py`
  - `evaluate_safety(bundle: SafetyBundle) -> SafetyEvaluationResult`
  - Does: validate inputs, recompute scope-lock, run structural checks, run policy checks, emit exactly one result.

- `src/aletheia_forensis/safety/types.py`
  - dataclasses/TypedDicts for:
    - `SafetyBundle`
    - `SafetyEvaluationResult` (a tagged union: DRY_RUN | STOP | REJECT)

- `src/aletheia_forensis/tests/test_safety_evaluator_*.py`
  - Tests for:
    - determinism (shuffle-insensitivity if any lists exist)
    - structural halt cases
    - policy reject cases
    - “happy path” producing DryRunReport (+ ApprovalRequest when needed)

This should *reuse* your existing:
- safety schema validator
- safety builders
- deterministic ID helper(s)

No new schema versions. No new stop-states. No runner code.

---

## What I need from you to start producing full-file replacements

Per your rule, I won’t invent file contents and then “patch” them. To generate correct full replacements, paste the full current contents of whichever of these exists already (even if empty):

1. `src/aletheia_forensis/safety/__init__.py`
2. `src/aletheia_forensis/safety/` (list files that already exist in this package, if any)
3. Any existing safety plan / builder / validator module paths in your tree (5c outputs)
4. The canonical deterministic ID helper module (where you hash canonical JSON to `blake3:...`)

If none of 5d files exist yet, you can instead paste:
- the *current* `tree -a -L 3 src/aletheia_forensis/safety` output (just text), and
- any existing `safety/*.py` files (full contents)

Then I’ll respond with **complete replacement files** for the evaluator/types/tests (and any required `__init__.py` exports), consistent with your 5c foundation and your repo conventions.