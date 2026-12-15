# Complete original Subsystem 10a design brief and acknowledgement

Historical source recovery, 2026-12-15. Raw: `TrueTrace/10a. Web UX Shell & Local AI Interface_697ff4cb-2204-832e-b2b8-22aef4ef40b6.raw.json` (blob `4ef4aa0c5db2238cddef371c84dee56ee3f93057`); Markdown blob `2a7749d6180896132d0ddf7da876fd6b16afdd72`. Historical evidence only, not new authorization or runtime certification.

## Source user message `cc03d0d7-9087-4b6d-9762-b065763c14c0`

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

this is the new chat for 10a acknowledge this please

---

## Source assistant message `d7b3c673-e3ce-4aee-a065-9b01902825e9`

Acknowledged. ✅

**Subsystem 10a — Web UX Shell & Local AI Interface (DESIGN / SPEC)** is now the active context with all constraints, governance, and the **authoritative Project Charter** accepted **as-is**.

I confirm:

- This chat is **DESIGN/SPEC ONLY** for Subsystem 10.
- **No implementation** will occur here.
- All **locked subsystems remain immutable** unless an explicit escalation is required.
- Subsystem 10 is **strictly non-authoritative** and **read-only** with respect to evidence, identity, quality, stop-states, and filesystem mutations.
- Determinism envelope, snapshot bindings, stop-state algebra, schema enforcement, advisory non-authority, and toolchain manifest requirements are fully in force.
- The **Option B ground-truth constraints** are recognized and treated as authoritative context.
- The required **10a spec outputs** (UX scope, data contracts, run triggering, advisory integration, security posture, determinism display) are understood and will be produced for lock-in before any 10b work.

**Ready for next step:**  
Please paste the outputs of the two commands specified at the end of the handoff block to anchor Subsystem 10a:

1) `rg -n --hidden --no-ignore-vcs -S "artifact|persist|store|evidence_store|output_dir|write_" src/aletheia_forensis`  
2) `sed -n '1,220p' src/aletheia_forensis/run_library.py`

Once those are provided, I will proceed to draft the **locked 10a specification**.
