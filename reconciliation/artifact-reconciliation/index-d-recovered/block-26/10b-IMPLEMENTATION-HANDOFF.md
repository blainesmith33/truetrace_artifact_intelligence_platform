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
