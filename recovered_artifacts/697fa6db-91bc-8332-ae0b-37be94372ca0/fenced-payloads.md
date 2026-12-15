# Aletheia Forensis — Project Index (d)

Source: `TrueTrace/Aletheia Forensis d_ The Reel Forensics Engine – Project Index_697fa6db-91bc-8332-ae0b-37be94372ca0.md`
Source blob: `f4dd97efb0ecb8457d8e2ee8e9fc963dab4068c6`

Historical evidence; not current implementation authority. Line references are 1-based.

## Complete fenced payload — Assistant, lines 460–462

```bash
PYTHONPATH=src .venv/bin/python -m aletheia_forensis.run_library --help
```

## Complete fenced payload — Assistant, lines 466–468

```bash
PYTHONPATH=src .venv/bin/python src/aletheia_forensis/run_library.py --help
```

## Complete fenced payload — Assistant, lines 478–480

```bash
rg -n --hidden --no-ignore-vcs -S "apply_plan|execute_plan|executor|apply_rename|apply_move|os.rename|Path.rename|shutil.move|unlink\(" src/aletheia_forensis
```

## Complete fenced payload — Assistant, lines 490–492

```bash
rg -n --hidden --no-ignore-vcs -S "PlanSchema|plan_id|would_happen|DryRunReportSchema|ApprovalRequestSchema" src/aletheia_forensis
```

## Complete fenced payload — Assistant, lines 502–505

```bash
rg -n --hidden --no-ignore-vcs -S "CatalogOutput|assemble_catalog_output|archive.build|archive.assemble" \
src/aletheia_forensis/run_library.py src/aletheia_forensis/runners
```

## Complete fenced payload — Assistant, lines 563–565

```bash
PYTHONPATH=src .venv/bin/python -m aletheia_forensis.run_library --help
```

## Complete fenced payload — Assistant, lines 567–569

```bash
PYTHONPATH=src .venv/bin/python src/aletheia_forensis/run_library.py --help
```

## Complete fenced payload — Assistant, lines 573–575

```bash
rg -n --hidden --no-ignore-vcs -S "PlanSchema|plan_id|would_happen|DryRunReportSchema|ApprovalRequestSchema" src/aletheia_forensis
```

## Complete fenced payload — Assistant, lines 579–582

```bash
rg -n --hidden --no-ignore-vcs -S "CatalogOutput|assemble_catalog_output|archive.build|archive.assemble" \
src/aletheia_forensis/run_library.py src/aletheia_forensis/runners
```

## Complete fenced payload — Assistant, lines 823–825

```bash
PYTHONPATH=src .venv/bin/python -m aletheia_forensis.run_library --help
```

## Complete fenced payload — Assistant, lines 827–829

```bash
PYTHONPATH=src .venv/bin/python src/aletheia_forensis/run_library.py --help
```

## Complete fenced payload — Assistant, lines 833–836

```bash
rg -n --hidden --no-ignore-vcs -S "CatalogOutput|assemble_catalog_output|archive.build|archive.assemble" \
src/aletheia_forensis/run_library.py src/aletheia_forensis/runners
```

## Complete fenced payload — Assistant, lines 880–882

```bash
PYTHONPATH=src .venv/bin/python -m aletheia_forensis.run_library --help
```

## Complete fenced payload — Assistant, lines 886–888

```bash
PYTHONPATH=src .venv/bin/python src/aletheia_forensis/run_library.py --help
```

## Complete fenced payload — Assistant, lines 907–910

```bash
PYTHONPATH=src .venv/bin/python -m aletheia_forensis.run_library --help
# (no output)
```

## Complete fenced payload — Assistant, lines 999–1234

```text
PROJECT: Aletheia Forensis
CHAT: Subsystem 7a — Naming Conventions & Presentation (IMPLEMENTATION / HARDENING)
CHAT ROLE: IMPLEMENTATION-ONLY (NO DESIGN CHANGES)
DATE: 2026-02-01
TIMEZONE: America/Phoenix

NON-NEGOTIABLE RULES FOR THIS CHAT

This chat performs implementation/hardening only for naming & presentation.
NO subsystem design changes are permitted here.
If a design change is required: STOP and escalate to the relevant frozen design chat, then return here.

Full-file replacement only (no patch blocks).
User does NOT edit.
Assistant must provide complete replacement files when fixes are required.

When a file does NOT need replacement: do NOT output a replacement block.
When a file DOES need replacement: assistant must provide full-file replacement only.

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

Determinism envelope: outputs deterministic iff all identical:

file_hash/file_bytes (authoritative)
extractor_binary_hash
extractor_config_hash
schema_version
policy_snapshot_id
evidence_snapshot_id
toolchain_manifest_id
model_hash (if used)
advisory_retrieval_set_id (if referenced)

Any change => new evaluation => new artifact IDs.

Evidence snapshot binding required:
Every persisted artifact must reference immutable evidence_snapshot_id and policy_snapshot_id.

Schema compatibility & version enforcement:
Unknown/unsupported schema_version => HARD FAIL.

Stop-state algebra is authoritative and exclusive:
RESOLVED, UNKNOWN, UNKNOWN_PENDING, BLOCKED_HUMAN, CONFLICT, HALT_CONFLICT, HALT_STRUCTURAL
No aliases or new states permitted.

Authoritative vs descriptive boundary:
Filenames/folders/tags are NEVER authoritative and cannot drive decisions.

Advisory outputs are strictly non-authoritative:
Advisory data may only explain/display; it must never influence decisions, comparisons, or stop-state transitions.

Toolchain Manifest is mandatory for any run producing persisted artifacts:
- toolchain_manifest_id
- created_utc
- platform_fingerprint (OS/kernel/arch)
- tools[] {name, version_string, binary_hash, config_hash (if any)}
- policy_snapshot_id

All persisted artifacts must reference toolchain_manifest_id.
Missing manifest => HARD FAIL.

────────────────────────────────────────
CURRENT REPO RUNTIME ANCHOR (AUTHORITATIVE FOR START OF CHAT 7a)
────────────────────────────────────────
User-provided tree snapshot (src/aletheia_forensis):

archive/ (assemble.py, build.py, ids.py, naming.py, naming_schemas.py, naming_templates.py, object.py, output.py, presentation.py, schemas/, tests/, README.md)

core/, dupe_mislabel/, evidence/, identity/, ids/, policy/, provenance/, quality/, runners/, safety/, schema/, storage/, termination/, toolchain/, util/

run_library.py, dev_smoke.py, dev_smoke_quality.py

Tree size: 51 directories, 328 files
pytest: PASSING (100%) as of 2026-02-01

────────────────────────────────────────
OPTION B SANITY PASS FINDINGS (AUTHORITATIVE CONTEXT FOR 7a)
────────────────────────────────────────
1) run_library has no CLI help surface:
   PYTHONPATH=src .venv/bin/python -m aletheia_forensis.run_library --help
   produced no output.

2) No executor found for applying filesystem mutations (rename/move/delete) beyond lock cleanup:
   rg search found only os.unlink(self.lock_path) in storage/locks.py.

3) No archive/catalog wiring found in run_library or runners using:
   CatalogOutput / assemble_catalog_output / archive.build / archive.assemble
   (rg returned zero matches in run_library.py and runners/).

4) SafetyPlanSchema:1 is IDs-only; safety evaluator does not derive executable actions.

Implication for 7a:
Naming/presentation should be treated as a deterministic rendering subsystem and output generator,
not as an on-disk mutation executor unless/until a separate wiring + executor layer exists.

────────────────────────────────────────
SUBSYSTEM 7a SCOPE (NAMING CONVENTIONS & PRESENTATION)
────────────────────────────────────────
IN SCOPE (implementation/hardening):
- Deterministic naming rendering for archive outputs (paths, filenames, labels) using archive/naming.py + templates.
- Schema validation + strictness for naming-related objects/schemas.
- Ensuring naming output never violates authoritative vs descriptive boundary:
  naming uses authoritative Identity/Quality/Evidence outputs as inputs; filenames are display-only.
- Tests that prove determinism, stability, schema hard-fails, and rejection on invalid inputs.
- Documentation updates inside archive/README.md if needed (no design changes).

OUT OF SCOPE (do not implement here unless explicitly escalated):
- Wiring archive/catalog generation into run_library/runners.
- Any filesystem mutation executor (rename/move/delete).
- Any changes to locked governance or stop-state algebra.

────────────────────────────────────────
IMMEDIATE GOAL FOR 7a (FIRST STEP)
────────────────────────────────────────
Map the naming subsystem’s actual public surface and invariants, using the repo as source of truth:
- Identify entry functions/classes in archive/naming.py, naming_templates.py, presentation.py, output.py
- Identify which schema objects are emitted by archive/build.py and archive/assemble.py
- Identify required inputs (identity object? quality object? policy snapshot?) and what is purely descriptive
- Identify current test coverage under archive/tests and gaps (determinism, schema hard-fail, template completeness)

User will provide file contents as needed; assistant will respond with full-file replacements only when required.

END HANDOFF BLOCK
```

## Complete fenced payload — Assistant, lines 1240–1242

```bash
tree -a -L 4 src/aletheia_forensis/archive
```

## Complete fenced payload — Assistant, lines 1776–1782

```
Core Engine (authoritative, deterministic)
        ↑
   Read-only / proposal interface
        ↑
       Web UI
```

## Complete fenced payload — Assistant, lines 1842–1844

```
UI → Advisory Layer → Core Evidence
```

## Complete fenced payload — Assistant, lines 1847–1849

```
UI → Core Decision Logic
```

## Complete fenced payload — Assistant, lines 1915–2169

```text
PROJECT: Aletheia Forensis — The Reel Forensics Engine
CHAT: Subsystem 10a — Web UX Shell & Local AI Interface (DESIGN / SPEC)
DATE: 2026-02-01
TIMEZONE: America/Phoenix

NON-NEGOTIABLE RULES FOR THIS CHAT

This chat is DESIGN / SPECIFICATION for Subsystem 10 only.
NO implementation work occurs here.

If we discover changes required in locked subsystems: STOP and escalate to the relevant frozen design chat.

Full-file replacement only (no patch blocks) applies to implementation chats only (10b+).
User does NOT edit.
Assistant must provide complete replacement files when fixes are required (implementation chats only).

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

Determinism envelope: outputs deterministic iff all identical:

file_hash/file_bytes (authoritative)
extractor_binary_hash
extractor_config_hash
schema_version
policy_snapshot_id
evidence_snapshot_id
toolchain_manifest_id
model_hash (if used)
advisory_retrieval_set_id (if referenced)

Any change => new evaluation => new artifact IDs.

Evidence snapshot binding required:
Every persisted artifact must reference immutable evidence_snapshot_id and policy_snapshot_id.

Schema compatibility & version enforcement:
Unknown/unsupported schema_version => HARD FAIL.

Stop-state algebra is authoritative and exclusive:
RESOLVED, UNKNOWN, UNKNOWN_PENDING, BLOCKED_HUMAN, CONFLICT, HALT_CONFLICT, HALT_STRUCTURAL
No aliases or new states permitted.

Authoritative vs descriptive boundary:
Filenames/folders/tags are NEVER authoritative and cannot drive decisions.

Advisory outputs are strictly non-authoritative:
Advisory data may only explain/display; it must never influence decisions, comparisons, or stop-state transitions.

Toolchain Manifest is mandatory for any run producing persisted artifacts:
All persisted artifacts must reference toolchain_manifest_id. Missing manifest => HARD FAIL.

────────────────────────────────────────
CURRENT REPO RUNTIME ANCHOR (AUTHORITATIVE AT SUBSYSTEM 10 START)
────────────────────────────────────────
Repo: src/aletheia_forensis (51 directories, 328 files; pytest PASS 100% as of 2026-02-01)

Key modules present:
- archive/ (Naming Conventions & Presentation) — LOCKED post-7a
- advisory subsystem exists (Subsystem 8) — advisory-only, non-authoritative
- safety subsystem exists — approvals/dry-run, IDs-only plan wrapper

Option B ground-truth constraints (authoritative context):
1) run_library has no CLI help surface.
2) No executor found that applies renames/moves/deletes beyond lock cleanup.
3) archive/catalog output not wired into run_library/runners by searched integration points.
4) SafetyPlanSchema:1 is IDs-only; evaluator does not derive executable actions.

────────────────────────────────────────
SUBSYSTEM 10 GOAL (WEB UX SHELL + LOCAL AI INTERFACE)
────────────────────────────────────────
Build a local Web UX shell that:
- provides a clean user interface to run/inspect Aletheia Forensis outputs
- integrates with local AI for explanations/summaries (advisory only)
- never compromises determinism, evidence hierarchy, or safety

Critical boundary:
Subsystem 10 is ALWAYS non-authoritative.
It may display artifacts, trigger runs, and request advisory explanations,
but it must never generate/modify authoritative artifacts or drive decisions.

Subsystem 10 must never apply filesystem mutations.
Any “rename/move/delete” remains proposal-only unless/until an executor exists in a dedicated subsystem.

────────────────────────────────────────
ALLOWED INTERACTIONS (AUTHORITATIVE SAFE INTERFACE)
────────────────────────────────────────
Subsystem 10 may:
- Read persisted artifacts from storage (QC outputs, identity outputs, quality outputs, archive catalog outputs).
- Display determinism envelope and evidence/policy snapshot bindings.
- Trigger a “run” ONLY via an explicit, logged interface (e.g., calling Python entrypoints or a narrow API).
- Request advisory explanations (from Subsystem 8), explicitly labeled NON-AUTHORITATIVE.

Subsystem 10 may NOT:
- Create authoritative artifacts itself.
- Change identity/quality/stop-states.
- Execute filesystem changes.
- Treat descriptive metadata as authoritative.

────────────────────────────────────────
IMPLEMENTATION OPTIONS (TO BE DECIDED IN 10a; NO CODING HERE)
────────────────────────────────────────
Option 10-A: Custom Web App
- Backend API: FastAPI (Python) for artifact browsing + run triggering. (FastAPI official docs) [cite:turn0search2]
- Frontend: simple SPA (React/Vite) or server-rendered minimal UI.
- Best long-term control and governance isolation.

Option 10-B: “Python-first” UI
- Streamlit for dashboards (artifact browsing, drilldowns, reports). (Streamlit docs) [cite:turn0search0]
- Fastest path to a usable local UI.

Option 10-C: “Model UI” platform (chat UX)
- Open WebUI is a self-hosted offline-capable AI interface supporting local runners/openai-compatible APIs. [cite:turn0search4]
- SECURITY NOTE: Open WebUI has had recent vulnerability reporting; if used, pin versions and disable risky features unless you fully trust endpoints. [cite:turn0news35]
- This is good for “talking to the system,” but should not replace a deterministic artifact UI.

Subsystem 10 can also combine approaches:
- Streamlit/FastAPI for deterministic artifact UI + Open WebUI separately for chat/advisory.

────────────────────────────────────────
WHAT MUST BE LOCKED IN 10a (SPEC OUTPUT)
────────────────────────────────────────
10a must produce a locked spec defining:
1) UX scope: what pages/views exist (Runs, Library, Titles, Conflicts, Quality compare, Archive catalog, Unresolved list, Evidence drilldown).
2) Data contract: which artifact schemas are read, how they are located, and what fields are displayed.
3) Run triggering: exactly what function/API is called; what inputs allowed; logging requirements.
4) Advisory integration: how Subsystem 8 is invoked; how outputs are labeled non-authoritative; how conflicts are displayed.
5) Security posture: local-only binding defaults; auth model (if any); threat assumptions.
6) Determinism display: always show determinism envelope fields and snapshot IDs per artifact.

Once 10a is locked, implementation begins in Subsystem 10b.

────────────────────────────────────────
NEXT USER ACTIONS (FOR 10a; USER RUNS, THIS CHAT INTERPRETS)
────────────────────────────────────────
Paste outputs for these two commands to anchor 10a:
1) Where artifacts live / storage entrypoints:
   rg -n --hidden --no-ignore-vcs -S "artifact|persist|store|evidence_store|output_dir|write_" src/aletheia_forensis

2) How run_library is meant to be called (function surface):
   sed -n '1,220p' src/aletheia_forensis/run_library.py

END HANDOFF BLOCK
```

## Complete fenced payload — Assistant, lines 2200–2202

```bash
rg -n --hidden --no-ignore-vcs -S "artifact|persist|store|evidence_store|output_dir|write_" src/aletheia_forensis
```

## Complete fenced payload — Assistant, lines 2205–2207

```bash
sed -n '1,220p' src/aletheia_forensis/run_library.py
```

## Complete fenced payload — Assistant, lines 2296–2298

```bash
rg -n --hidden --no-ignore-vcs -S "artifact|persist|store|evidence_store|output_dir|write_" src/aletheia_forensis
```

## Complete fenced payload — Assistant, lines 2300–2302

```bash
sed -n '1,220p' src/aletheia_forensis/run_library.py
```

## Complete fenced payload — Assistant, lines 2929–2931

```bash
sed -n '1,220p' src/aletheia_forensis/run_library.py
```

## Complete fenced payload — Assistant, lines 3212–3368

```text
PROJECT: Aletheia Forensis — The Reel Forensics Engine
CHAT: Subsystem 10b — Web UX Shell & Local AI Interface (IMPLEMENTATION)
DATE: 2026-02-01
TIMEZONE: America/Phoenix

NON-NEGOTIABLE RULES FOR THIS CHAT

This chat is IMPLEMENTATION ONLY for Subsystem 10.
NO design changes are permitted here.

If any design ambiguity or required change is discovered:
STOP immediately and escalate back to Subsystem 10a (DESIGN), then return here.

Full-file replacement only (no patch blocks).
User does NOT edit files.
Assistant must provide complete replacement files when changes are required.

When a file does NOT need replacement: do NOT output a replacement block.
When a file DOES need replacement: assistant must provide full-file replacement only.

────────────────────────────────────────
PROJECT CHARTER (AUTHORITATIVE – DO NOT MODIFY) 🎬
────────────────────────────────────────
[UNCHANGED — identical to all prior subsystems]
(The full Project Charter text is authoritative and applies verbatim.)

────────────────────────────────────────
GLOBAL GOVERNANCE (LOCKED; APPLIES TO ALL SUBSYSTEMS)
────────────────────────────────────────
[UNCHANGED — determinism envelope, authority rules, safety, toolchain manifest,
stop-state algebra, advisory non-authority, etc.]

Subsystem 10 is explicitly NON-AUTHORITATIVE.

────────────────────────────────────────
SUBSYSTEM 10a SPEC STATUS (AUTHORITATIVE)
────────────────────────────────────────
Subsystem 10a — Web UX Shell & Local AI Interface:
- DESIGN COMPLETE
- SPEC LOCKED
- READY FOR IMPLEMENTATION

Key locked facts:
- Canonical storage root: PROJECT_ROOT / evidence_store
- run_library.run_library() is TERMINATION-ONLY and NOT a pipeline runner
- No filesystem executor exists
- Archive/catalog outputs are proposal-only
- UI must be read-only with explicit, narrow run triggers

────────────────────────────────────────
SUBSYSTEM 10b IMPLEMENTATION GOAL
────────────────────────────────────────
Implement a **local-only FastAPI service** that provides a
read-only, governance-safe interface over Aletheia Forensis artifacts.

The service will:
- browse persisted artifacts under evidence_store
- expose artifact metadata, bindings, and raw JSON
- trigger explicitly supported runners only (initially: quality snapshot)
- optionally invoke advisory explanations (clearly labeled NON-AUTHORITATIVE)

The service will NOT:
- generate authoritative artifacts directly
- modify identity, quality, or stop-states
- apply filesystem mutations (rename/move/delete)
- fabricate Claim objects or call run_library directly

────────────────────────────────────────
IMPLEMENTATION SCOPE (10b)
────────────────────────────────────────

### REQUIRED (MVP)
1) FastAPI app (local-only bind by default: 127.0.0.1)
2) Project selection via filesystem path
3) evidence_store discovery + validation
4) Artifact browser:
   - list artifacts by directory
   - filter by schema_version / artifact_type (if present)
   - raw JSON fetch (read-only)
5) Determinism display:
   - show evidence_snapshot_id
   - show policy_snapshot_id
   - show toolchain_manifest_id
6) Explicit runner trigger:
   - quality snapshot runner only
   - must log invocation + resulting artifact paths/IDs
7) Hard refusal for any unsupported action

### OPTIONAL (LATER, BUT ALLOWED)
- Advisory explanation endpoint (calls Subsystem 8; label NON-AUTHORITATIVE)
- Minimal frontend (HTML or later SPA)
- Pagination / search helpers

────────────────────────────────────────
PROPOSED API SURFACE (LOCKED CONTRACT)
────────────────────────────────────────
These endpoints define the allowed UX → core interaction.

GET  /health
GET  /projects
POST /projects/open
GET  /projects/{project_id}/inventory
GET  /projects/{project_id}/artifacts
GET  /projects/{project_id}/artifact/{artifact_locator}
POST /projects/{project_id}/run/quality_snapshot

Rules:
- All endpoints are READ-ONLY except explicit /run/* endpoints
- /run/* endpoints may only call known runners (no dynamic execution)
- Every response must include enough context to trace determinism bindings

────────────────────────────────────────
SECURITY POSTURE (LOCKED)
────────────────────────────────────────
- Bind to localhost only unless explicitly configured otherwise
- No authentication required for local-only bind
- No shell execution
- No file upload into evidence_store
- No file writes except via existing runner persistence functions
- Any invalid request MUST fail closed

────────────────────────────────────────
CURRENT REPO ANCHOR (AUTHORITATIVE FOR 10b START)
────────────────────────────────────────
Repo: src/aletheia_forensis
Tree: 51 directories, 328 files
pytest: PASSING (100%) as of 2026-02-01

Key modules to integrate with:
- core/constants.py (evidence_store paths)
- runners/quality_snapshot.py
- quality/persist.py
- archive/* (read-only browsing)
- advisory/* (optional, read-only)

────────────────────────────────────────
IMMEDIATE FIRST IMPLEMENTATION STEP
────────────────────────────────────────
Create a new top-level module (location to be decided explicitly in this chat),
e.g.:

src/aletheia_forensis/ui_api/
  ├── app.py
  ├── models.py
  ├── routes/
  └── __init__.py

Step 1 is to scaffold the FastAPI app with:
- /health endpoint
- local-only bind
- no business logic yet

Assistant will provide full-file replacements only.

END HANDOFF BLOCK
```