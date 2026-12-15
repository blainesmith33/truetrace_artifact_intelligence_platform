PROJECT: Aletheia Forensis
CHAT: 7a — Naming Convention Subsystem (Primary / Required)
ROLE: IMPLEMENTATION CHAT (Naming / Presentation Layer)
DATE: 2026-02-01
TIMEZONE: America/Phoenix

NON-NEGOTIABLE RULES FOR THIS CHAT
- Implementation ONLY. No subsystem design changes permitted here.
- Subsystems 1–6 are immutable and LOCKED.
- Subsystem numbering has been reordered by importance:
  - 7: Naming Convention Subsystem (THIS CHAT) — PRIMARY / REQUIRED
  - 8: Advisory Intelligence Layer (local AI intelligence layer) — OPTIONAL
  - 9: Content Filtering & Editing — OPTIONAL
- Full-file replacement only. No patch blocks. User does NOT edit. Assistant must provide complete replacement files.
- Governance is LOCKED. If an implementation defect implies a design issue:
  STOP → escalate to the relevant frozen design chat → return here.

────────────────────────────────────────
PROJECT CHARTER (AUTHORITATIVE – DO NOT MODIFY) 🎬
────────────────────────────────────────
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
────────────────────────────────────────

GLOBAL GOVERNANCE (LOCKED; APPLIES TO ALL SUBSYSTEMS)
1) Determinism envelope: outputs deterministic iff all identical:
   - file_hash/file_bytes (authoritative)
   - extractor_binary_hash
   - extractor_config_hash
   - schema_version
   - policy_snapshot_id
   - evidence_snapshot_id
   - toolchain_manifest_id
   - model_hash (if used)
   - advisory_retrieval_set_id (if referenced)
   Any change => new evaluation => new artifact IDs.

2) Evidence snapshot binding required:
   Every persisted artifact must reference immutable evidence_snapshot_id and policy_snapshot_id.

3) Schema compatibility & version enforcement:
   Unknown/unsupported schema_version => HARD FAIL.

4) Stop-state algebra is authoritative and exclusive:
   RESOLVED, UNKNOWN, UNKNOWN_PENDING, BLOCKED_HUMAN, CONFLICT, HALT_CONFLICT, HALT_STRUCTURAL
   No aliases or new states permitted.

5) Authoritative vs descriptive boundary:
   Filenames/folders/tags are NEVER authoritative and cannot drive decisions.

6) Advisory outputs are strictly non-authoritative:
   Advisory data may only explain/display; it must never influence decisions, comparisons, or stop-state transitions.

7) Toolchain Manifest is mandatory for any run producing persisted artifacts:
   - toolchain_manifest_id
   - created_utc
   - platform_fingerprint (OS/kernel/arch)
   - tools[] {name, version_string, binary_hash, config_hash (if any)}
   - policy_snapshot_id
   All persisted artifacts must reference toolchain_manifest_id.
   Missing manifest => HARD FAIL.

IMPLEMENTATION BASELINE STATUS
- Full pytest suite passing (confirmed by user on 2026-02-01).
- Subsystems 1–6 implemented and LOCKED:
  evidence/, identity/, quality/, dupe_mislabel/, safety/, termination/, toolchain/ (+ tests)
- Prior operational run: run_library scan started once and stopped early (no further integration assumed).

AUTHORITATIVE REPO TREE ANCHOR (FROM MEMORY; MUST BE RE-PASTED FRESH IN THIS CHAT)
Top-level modules include:
core/, dupe_mislabel/, evidence/, identity/, ids/, policy/, provenance/, quality/,
runners/, schema/, storage/, termination/, toolchain/, util/, run_library.py,
plus dev_smoke scripts and full tests.

IMPORTANT: The user MUST paste a fresh `tree -a -L 5 src/aletheia_forensis` at the start of work.
No inferred files, packages, or symbols may be assumed beyond that pasted tree.

────────────────────────────────────────
SUBSYSTEM 7 (THIS CHAT) — NAMING CONVENTION SUBSYSTEM
────────────────────────────────────────

STATUS: REQUIRED / PRIMARY
SCOPE: Presentation + deterministic rendering ONLY (descriptive; non-authoritative)

PRIMARY PURPOSE
- Produce trusted, reviewable outputs promised by the charter:
  - Canonical movie archive list
  - Deterministic naming outputs (proposed filenames / folder layout)
  - Human-readable catalogs / reports (presentation layer)
- This subsystem consumes authoritative artifacts produced by subsystems 1–6.
- This subsystem MUST NOT influence identity, quality, duplicate, mislabel decisions.
- This subsystem MUST NOT perform any filesystem mutations.
  (Execution / file operations are handled later in Subsystem 9 and must be safety-gated.)

CORE REQUIREMENTS (MUST IMPLEMENT)
1) Naming Template System (user-configurable)
   - Templates are descriptive only.
   - Templates can select fields from authoritative artifacts (identity, quality, etc.).
   - Templates must be versioned and schema-validated (hard fail on mismatch).
   - Rendering must be deterministic (canonical ordering, stable formatting rules).

2) Deterministic Renderer
   - Converts authoritative decisions into:
     - Proposed filename
     - Proposed folder path
     - Proposed “display title” strings
   - Must produce identical output given identical determinism envelope inputs.

3) Archive / Catalog Output
   - Generate a canonical “movie archive list” artifact/output.
   - Must be reviewable and stable.
   - Must clearly label descriptive vs authoritative data.

4) Safety / Termination Integration (read-only)
   - Must respect stop-states:
     - If upstream terminal output is HALT_* / CONFLICT / UNKNOWN, naming output must be explicit and conservative.
   - Must never “paper over” conflicts.
   - Naming may still render “preview strings,” but must clearly show blocked status.

NON-GOALS (EXPLICITLY OUT OF SCOPE FOR 7a)
- No RAG / LoRA / AI model integration (Subsystem 8, optional)
- No content filtering / editing / transcoding (Subsystem 9, optional)
- No rename/delete/move execution (Subsystem 9; requires approvals + scope lock)
- No changes to schemas or governance of subsystems 1–6
- No heuristic identity guessing from filenames (descriptive never authoritative)

DELIVERABLES FOR THIS CHAT (DEFINITION OF DONE)
A) New module/package for naming/presentation (exact location decided in implementation)
   - Includes strict JSON Schemas for:
     - NamingTemplate
     - RenderedNamePreview (or equivalent)
     - ArchiveList output artifact
   - Includes validation + build helpers
   - Includes deterministic IDs (blake3 over canonical JSON)

B) CLI-visible output path
   - A deterministic command/entrypoint (can be `python -m ...` or integrated runner)
   - Generates:
     - archive list output
     - naming preview outputs

C) Tests
   - Schema hard-fail tests
   - Determinism tests (shuffle/order insensitivity)
   - Invariant tests (no authoritative decisions derived from descriptive input)
   - Snapshot binding tests (policy_snapshot_id, evidence_snapshot_id, toolchain_manifest_id present)

WORKFLOW FOR THIS CHAT
1) User pastes fresh repo tree.
2) Assistant identifies where naming/presentation modules should live without conflicting with locked subsystems.
3) Implement schemas/build/validate/persist (write-once/idempotent).
4) Integrate with run_library output reading (read-only).
5) Produce tests and confirm `pytest -q` passes.

IMMEDIATE NEXT STEP
- User will paste:
  - `tree -a -L 5 src/aletheia_forensis`
  - and (if present) any existing naming/archive-related files
- Then implementation begins.

END HANDOFF FOR 7a
