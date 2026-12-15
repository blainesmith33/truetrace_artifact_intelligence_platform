PROJECT: Aletheia Forensis
CHAT ROLE: PROJECT INDEX / GOVERNANCE COORDINATION (c)
DATE: 2026-02-01
TIMEZONE: America/Phoenix

NON-NEGOTIABLE RULES FOR THIS CHAT
- This chat coordinates work only.
- NO subsystem design changes are permitted here.
- NO implementation work is performed here.
- If something must change design-wise: STOP and escalate to the relevant frozen design chat, then return here.
- Full-file replacement only (no patch blocks). User does NOT edit. Assistant must provide complete replacement files when fixes are required.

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

IMPLEMENTATION WORKFLOW (MANDATORY)
- All implementation occurs in dedicated implementation chats (e.g., 5b, 7b, etc.)
- Each implementation chat starts with:
  - current repository tree
  - current code state
  - immediate goal
- No design changes during implementation.
- If implementation reveals design defect: STOP → escalate to frozen design chat → explicit amendment → resume.

────────────────────────────────────────
CURRENT REPO RUNTIME ANCHOR (AUTHORITATIVE FOR START OF CHAT c)
────────────────────────────────────────
User-provided tree snapshot (most recent pasted in this conversation):

(tree -a -L 5 src/aletheia_forensis)

core/, dev_smoke.py, dev_smoke_quality.py,
dupe_mislabel/, evidence/, identity/, ids/, policy/, provenance/,
quality/, run_library.py, runners/, schema/, storage/, tests/, toolchain/, util/

NOTE: No archive/ module appears in this pasted tree snapshot.
If archive/naming exists elsewhere, it MUST be re-confirmed in implementation context.

────────────────────────────────────────
WHAT IS DONE (IMPLEMENTATION COMPLETE; GOVERNANCE-ENFORCED; TESTS PASS)
────────────────────────────────────────
Subsystem 1 — Evidence & Fingerprinting
- EvidenceSnapshot persistence + EvidenceObject persistence
- Deterministic hashing, provenance, snapshot binding
- Tests: passing

Subsystem 2 — Identity Resolution & Cut Logic
- IdentityObject build + strict schema validation
- Deterministic identity IDs and invariants
- Tests: passing

Subsystem 3 — Quality Assessment (PQ/EC)
- QualityObject build + compare + persist (write-once/idempotent)
- Snapshot runner exists under runners/quality_snapshot.py
- Tests: passing

Subsystem 4 — Duplicate & Mislabel Detection
- DuplicateObject, DuplicateCluster, MislabelObject, CorrectionPlan implemented and hardened
- Determinism + invariants + negative tests pass

Subsystem 5 — Safety / Dry-Run / Human Approval
- safety foundations + evaluator + schemas + validation + tests (per prior project memory)
- Enforcement: no silent execution, approval gating

Subsystem 6 — Termination & Governance Layer
- Implemented under src/aletheia_forensis/termination/ (per project memory)
- Enforces terminal outcomes, determinism envelope, stop-states, non-bypassable termination

Toolchain Manifest infrastructure
- Implemented under src/aletheia_forensis/toolchain/
- ToolchainManifest schema + build + validate + persist (write-once/idempotent)
- Tests: passing

Operational scan runner exists
- src/aletheia_forensis/run_library.py
- Proven working scan start + progress printing (user tested on Movies; stopped early due to time)

────────────────────────────────────────
WHAT IS NOT DONE (REQUIRED BEFORE “FINISHED PRODUCT” CLAIMS)
────────────────────────────────────────

A) Subsystem 7 — Content Filtering & Editing Engine (implementation missing)
- Any actual file operations beyond proposal require this contract to exist cleanly OR a minimal executor strictly gated by Subsystem 5 approvals.

B) Subsystem 8 — Advisory Intelligence Layer (implementation missing)
- Optional for v1 “works”, but required if the product promises advisory enrichment.
- Must remain non-authoritative by governance.

C) Archive / Naming / Catalog Output (as stated in charter) MUST exist somewhere
- Charter promises a “complete movie archive list” and naming outputs.
- Current pasted tree snapshot does NOT show archive/ modules.
- If archive subsystem exists in repo outside this tree snapshot, it must be re-verified and wired into the run output path.
- If it does not exist, it is REQUIRED work (presentation layer + deterministic naming + catalog generator), but MUST NOT affect decisions.

D) End-to-end “approve then execute” workflow must be verified
- The system can scan and propose.
- To claim “executes fixes”, we must confirm:
  - a Plan artifact exists
  - an Approval artifact exists
  - an Executor exists that refuses to run without approval + scope lock
  - all operations are reversible OR explicitly constrained by governance

────────────────────────────────────────
IMMEDIATE NEXT ACTION (FOR CHAT c COORDINATION)
────────────────────────────────────────
Goal: Decide the next implementation chat and single target:

Option 1 (recommended next): Validate/complete the approve→execute pipeline end-to-end
- Confirm existence of Plan/Approval artifacts + executor entrypoint
- Wire run_library output into Plan generation (dry-run), then approval gating, then execution

Option 2: Implement missing Subsystem 7 (editing/execution engine) if not already present

Option 3: Implement Archive/Naming/Catalog generator if not already present in repo

This chat (Project Index c) only coordinates and points to the correct implementation chat.

END HANDOFF BLOCK
