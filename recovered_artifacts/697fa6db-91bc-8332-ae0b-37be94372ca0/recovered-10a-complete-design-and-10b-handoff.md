# Later 10a specification, default FastAPI path and 10b handoff

Historical source recovery, 2026-12-15. Raw: `TrueTrace/Aletheia Forensis d_ The Reel Forensics Engine – Project Index_697fa6db-91bc-8332-ae0b-37be94372ca0.raw.json` (blob `03f598ed8994894de3a531d2b7e97daf8bfe9cff`); Markdown blob `f4dd97efb0ecb8457d8e2ee8e9fc963dab4068c6`. Historical evidence only, not new authorization or runtime certification.

## Source assistant message `23501aa6-0f3d-4a1e-a387-1444dc2ed5df`

Below is the **locked Subsystem 10a specification (DESIGN / SPEC)**, anchored to the two authoritative observations you pasted:

- persistence surface: `PROJECT_ROOT/evidence_store` + module-level persist functions
- runtime entrypoint: `run_library.run_library(evaluated_claims, all_claim_ids)` is **termination-only** and accepts **already evaluated** `Claim` objects (it is **not** a pipeline runner)

This spec is written so you can open **Subsystem 10b (implementation)** without guesswork.

---

## SUBSYSTEM 10a — Web UX Shell & Local AI Interface  
**STATUS:** DESIGN COMPLETE → READY FOR IMPLEMENTATION (10b)  
**ROLE:** UI shell only; non-authoritative; local-first

### 10a.0 Non-negotiable boundaries (hard requirements)

**Subsystem 10 is never authoritative.** It may:
- read persisted artifacts from `evidence_store`
- display bindings (evidence_snapshot_id / policy_snapshot_id / toolchain_manifest_id / determinism envelope)
- trigger runs via explicitly defined runner interfaces
- request advisory explanations (non-authoritative) and label them as such

It must never:
- generate or modify authoritative artifacts
- drive decisions, comparisons, stop-states, or identity/quality outcomes
- treat filenames/folders/tags as authoritative inputs
- apply filesystem mutations (rename/move/delete). (No executor exists; don’t invent one.)

### 10a.1 Authoritative storage contract (what the UI reads)

**Canonical storage root** (as defined by core constants and dev_smoke usage):
- `PROJECT_ROOT/evidence_store/`

**Known canonical subdirectories** (from constants):
- `evidence_store/objects/blake3/`
- `evidence_store/artifacts/blake3/`
- `evidence_store/snapshots/blake3/`
- `evidence_store/locks/`

**UI discovery rule (locked):**
- The UI shell accepts a `PROJECT_ROOT` path.
- It must verify `PROJECT_ROOT/evidence_store` exists.
- It must treat everything under `evidence_store` as **read-only**.
- It must never “fix,” “reformat,” or rewrite JSON artifacts.

**Artifact reading rule (locked):**
- The UI must parse JSON artifacts as stored and display:
  - `schema_version`
  - snapshot bindings (`policy_snapshot_id`, `evidence_snapshot_id`)
  - `toolchain_manifest_id` when present/required
  - any determinism envelope object(s) where present
- If JSON parse fails, the UI must display it as **corrupt/unreadable** and stop short of inference.

### 10a.2 Authoritative “run” contract (what the UI can trigger)

Your `run_library.py` establishes a key constraint:

- `run_library.run_library(...)` is a **termination gate**, not a compute pipeline.
- It requires **already evaluated** `Claim` objects and `all_claim_ids`.
- Therefore, Subsystem 10 **cannot** treat `run_library` as “run the system on my library.”

**Locked conclusion:**
Subsystem 10 “Run” buttons cannot call `run_library.run_library` directly unless they are operating inside a context that already has evaluated `Claim`s (which the UI does not and should not fabricate).

**Permitted run triggers for Subsystem 10 (locked):**
- Trigger **specific runners** that are already designed to build/persist artifacts (example present: `runners/quality_snapshot.py` persists quality objects).
- Trigger **dev_smoke-like flows** only if you choose to expose them explicitly as “demo/dev”.

**Rule:** Any run trigger must:
- accept an explicit `root_evidence_dir` (or derive it strictly from `PROJECT_ROOT/evidence_store`)
- persist outputs into `evidence_store` only via existing persistence functions
- emit a user-visible log of what was invoked and what artifacts were written (paths/IDs)

### 10a.3 Advisory / local AI integration (non-authoritative by construction)

Subsystem 10 may provide “Explain / Summarize / Compare” features by invoking the advisory layer.

**Locked constraints:**
- Advisory outputs must be labeled **NON-AUTHORITATIVE**
- Advisory outputs must never be used to choose winners, resolve conflicts, or change stop-states
- When advisory conflicts with authoritative artifacts, UI must display:  
  **“Authoritative evidence prevails; advisory is explanatory only.”**

### 10a.4 UX scope (minimum viable UI)

Subsystem 10 UI is a **forensics console**. Minimum screens:

1) **Project Selector**
   - choose `PROJECT_ROOT`
   - verify `evidence_store` present
   - show counts of objects/artifacts/snapshots

2) **Artifact Browser**
   - browse by directory: `snapshots/`, `objects/`, `artifacts/`
   - filter by `schema_version`, `artifact_type` (if present), and IDs
   - raw JSON viewer + “pretty” viewer
   - show bindings: `policy_snapshot_id`, `evidence_snapshot_id`, `toolchain_manifest_id`

3) **Runs**
   - list prior run outputs by discovering newly written artifacts (by timestamp on filesystem, displayed as descriptive only)
   - allow triggering *explicit supported runners* (initially: quality snapshot runner; others only when they exist)

4) **Quality View**
   - list QualityObjects (from persisted outputs)
   - compare two quality artifacts side-by-side (display-only)
   - never “pick” a winner beyond what authoritative compare outputs already declare (if such artifacts exist)

5) **Archive/Catalog View**
   - browse CatalogOutput artifacts (Subsystem 7a outputs)
   - display archive entries + unresolved entries
   - **no apply/rename actions**; proposal-only display

6) **Advisory Panel**
   - “Explain this artifact” / “Explain this conflict”
   - shows advisory packet with banner: **NON-AUTHORITATIVE**

### 10a.5 Security posture (locked defaults)

- Bind to `127.0.0.1` by default (local-only)
- No authentication required *only* if local-only; if bind address becomes non-local, auth becomes mandatory (future amendment)
- No file mutation APIs
- No “upload file to server” capability unless it writes to a separate quarantine area and never overwrites evidence_store (future amendment)
- Never execute shell commands from UI inputs

### 10a.6 Data contract: what Subsystem 10 is allowed to assume

Subsystem 10 may assume:
- `evidence_store` layout is canonical as above
- artifacts are canonical JSON bytes (do not rewrite)
- schema_version gatekeeping exists in core subsystems; UI is not a validator of record beyond basic JSON parse + display

Subsystem 10 may not assume:
- that any artifact exists (must degrade gracefully)
- that `run_library` is a pipeline runner (it is not)
- that an executor exists (it does not, per Option B)

### 10a.7 Implementation decision (choose one for 10b; spec supports all)

This spec permits any of these implementation approaches:

- Backend-first:
  - **entity["software_framework","FastAPI","python web api framework"]** + small frontend (**entity["software_framework","React","frontend ui library"]**)  
  Best long-term separation and testability.

- Python UI:
  - **entity["software_framework","Streamlit","python dashboard framework"]**  
  Fastest to a usable artifact browser; still enforce read-only.

- LLM chat UX adjunct (optional, separate):
  - **entity["software_framework","Open WebUI","self-hosted llm ui"]**  
  Only as an adjunct; must not become the authoritative interface.

**Locked recommendation for 10b:** Start with **FastAPI** (API is the stable boundary) and either:
- a minimal HTML frontend, or
- a later React frontend once the API stabilizes.

### 10a.8 Acceptance tests for 10b (design-complete criteria)

Subsystem 10b is “done” when:

- UI can open a `PROJECT_ROOT`, discover `evidence_store`, and browse artifacts read-only
- UI can render bindings and determinism envelope fields (where present) without modifying artifacts
- UI can trigger at least one supported runner (likely quality snapshot) and then show newly persisted artifacts
- UI can render CatalogOutput / Archive outputs (proposal-only)
- Advisory panel clearly labels outputs non-authoritative and never feeds decisions

---

# Immediate next step (to start 10b cleanly)

Pick your implementation lane:

1) **FastAPI API + minimal frontend**, or  
2) **Streamlit-only** initial UI

If you choose (1), the very first 10b step is to define an API surface with endpoints like:

- `GET /health`
- `GET /projects/{id}/inventory` (counts only)
- `GET /projects/{id}/artifacts?schema_version=&prefix=...`
- `GET /projects/{id}/artifact/{path_or_id}`
- `POST /projects/{id}/run/quality_snapshot` (explicit runner only)

No mutations. No executor. No “run_library”.

If you choose (2), same capabilities but implemented in Streamlit screens.

Say “10b FastAPI” or “10b Streamlit” and I’ll produce the **clean hand-off block for Subsystem 10b** (implementation) in your required format.

---

## Source user message `9c8cc6ba-af1b-4592-b2fe-701a7b9eb782`

.

---

## Source assistant message `754dcaa6-10ca-4208-aff3-372f37c8d415`

Got it. Proceeding with the **default, recommended path**.

Below is a **clean, copy/paste hand-off block** to start **Subsystem 10b — Web UX Shell (FastAPI implementation)**.  
This is **implementation-only**, fully anchored to the locked 10a spec and your repo reality.

---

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

---

You are now in a **clean, correct state**:

- 7a locked ✅  
- 10a locked ✅  
- 10b ready for implementation with **no ambiguity**  

When you’re ready, say **“start 10b step 1”** and I’ll provide the first **full-file implementation scaffold** exactly to spec.
