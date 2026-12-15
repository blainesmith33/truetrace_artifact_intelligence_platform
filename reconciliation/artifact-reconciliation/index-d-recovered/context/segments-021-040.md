## User

SUBSYSTEM STATUS UPDATE (LOCKED)

PROJECT: Aletheia Forensis — The Reel Forensics Engine
SUBSYSTEM: Subsystem 7a — Naming Conventions & Presentation (IMPLEMENTATION / HARDENING)
DATE: 2026-02-01
TIMEZONE: America/Phoenix

PHASE STATUS:
- IMPLEMENTATION COMPLETE
- HARDENING COMPLETE
- GOVERNANCE COMPLIANT
- LOCKED

AUTHORITATIVE REPO STATE (post-7a):
- tree -a -L 4 src/aletheia_forensis
  51 directories, 328 files
- pytest: PASSING (100%) as of 2026-02-01

WHAT WAS COMPLETED (IMPLEMENTATION-ONLY; NO DESIGN CHANGES):
1) Governance enforcement: toolchain_manifest_id binding added across Subsystem 7 persisted artifact graph
   - ArchiveEntry, UnresolvedItemEntry
   - ArchiveRow, UnresolvedRow
   - ArchiveList, UnresolvedList, CatalogOutput
   - assemble_catalog_output and build_catalog now require toolchain_manifest_id and enforce binding

2) Determinism hardening:
   - UnresolvedItemEntry canonicalizes reason_codes and related_object_ids (sorted tuples)
   - ArchiveEntry IDs exclude descriptive metadata from ID payloads

3) Schema updates (hard requirements):
   - archive/schemas updated to require toolchain_manifest_id:
     * ArchiveEntrySchema_1.json
     * UnresolvedItemEntrySchema_1.json
     * ArchiveListSchema_1.json
     * UnresolvedListSchema_1.json
     * CatalogOutputSchema_1.json

4) Tests updated and passing:
   - archive/tests/test_catalog_build.py updated for toolchain_manifest_id + canonicalization assertions
   - archive/tests/test_catalog_assemble.py updated for toolchain_manifest_id + binding enforcement

FILES MODIFIED (FULL-FILE REPLACEMENTS APPLIED):
- src/aletheia_forensis/archive/object.py
- src/aletheia_forensis/archive/build.py
- src/aletheia_forensis/archive/presentation.py
- src/aletheia_forensis/archive/output.py
- src/aletheia_forensis/archive/assemble.py
- src/aletheia_forensis/archive/schemas/ArchiveEntrySchema_1.json
- src/aletheia_forensis/archive/schemas/UnresolvedItemEntrySchema_1.json
- src/aletheia_forensis/archive/schemas/ArchiveListSchema_1.json
- src/aletheia_forensis/archive/schemas/UnresolvedListSchema_1.json
- src/aletheia_forensis/archive/schemas/CatalogOutputSchema_1.json
- src/aletheia_forensis/archive/tests/test_catalog_build.py
- src/aletheia_forensis/archive/tests/test_catalog_assemble.py

DECLARATION:
Subsystem 7a — Naming Conventions & Presentation is hereby LOCKED.
No further implementation or design changes are permitted in this chat.
Future work must proceed in the next subsystem chat (Subsystem 8 implementation), unless an explicit governance/design amendment is required upstream.

## Assistant

Acknowledged.

Memory has been updated to reflect that **Subsystem 7a — Naming Conventions & Presentation is IMPLEMENTATION COMPLETE, HARDENED, GOVERNANCE-COMPLIANT, and LOCKED** as of **2026-02-01**, including:

- Toolchain manifest binding enforced across all Subsystem 7 persisted artifacts  
- Determinism hardening (canonicalization + ID payload discipline)  
- Archive schema hard requirements updated  
- Tests updated and passing  
- Post-7a authoritative repo state unchanged at **51 directories / 328 files**

From a governance standpoint, this declaration is **sound and internally consistent** with:
- the global determinism envelope,
- authoritative vs descriptive separation,
- toolchain manifest requirements,
- and prior Option B findings (archive remains a deterministic producer, not an executor).

There is **nothing to correct, clarify, or escalate** here.

When you’re ready, the next clean move is to open **Subsystem 8 (implementation)** with a fresh coordination header. I’ll treat 7a as frozen reference only going forward.

## User

ok, I have an important question. at one point in a different account, you had told me about a web ux that my projects could benefit from to give me a nice ui to interact with while using this. and it works with my local ai? do we need to address that in the ai planning stages?

## Assistant

Yes — this **does need to be addressed**, but **not as part of the core forensic system design**, and **not now unless you want to start a new, explicitly scoped subsystem**.

Let me break this down cleanly, because this is a place where projects like yours often get accidentally compromised if the boundary isn’t explicit.

---

## What you’re remembering (the UX layer)

What I likely referred to is a **local web UI layer** that sits *outside* your core system and talks to it via **read-only / proposal APIs**, for example:

- **entity["software_framework","Open WebUI","local llm web interface"]** (LLM-first, chat-oriented)
- **entity["software_framework","Gradio","python ml web ui"]** (component-based, quick demos)
- **entity["software_framework","Streamlit","python data app framework"]** (dashboard-style, stateful)
- **entity["software_framework","FastAPI","python web api framework"] + React/Vue** (cleanest long-term)

All of these **work with local AI** (local LLMs, RAG, inference servers) and can run entirely on your machine.

So the idea is valid. The question is **where it belongs**.

---

## The critical governance answer (short version)

### ❌ No — it does NOT belong inside Aletheia Forensis core planning  
### ✅ Yes — it belongs as a **separate, non-authoritative UX shell**

If you tried to “plan it into” the core system, you would violate at least **four** of your non-negotiable principles.

---

## Why the UX must be *outside* the core system

Your system is deliberately built like a **forensic engine**, not an application:

### 1. **Authority inversion risk**
A UI *always* encourages:
- convenience shortcuts
- implicit decisions
- stateful assumptions

Your rules explicitly say:
> *“Descriptive data must never influence decisions.”*

A UI is **purely descriptive** by nature.

So the correct relationship is:
```
Core Engine (authoritative, deterministic)
        ↑
   Read-only / proposal interface
        ↑
       Web UI
```

Never the other way around.

---

### 2. **Determinism envelope protection**
Your determinism envelope is strict:
- schema_version
- evidence_snapshot_id
- toolchain_manifest_id
- advisory_retrieval_set_id
- model_hash (if used)

A UI **must not**:
- inject state
- cache partial runs
- mutate parameters silently
- reuse stale advisory results

Therefore:
- UI can *display* determinism envelopes
- UI can *request* runs
- UI can *never construct artifacts itself*

---

### 3. **Safety & executor separation**
You already discovered:
- there is **no executor**
- safety plans are **IDs-only**
- archive is **proposal-only**

That’s actually perfect for a UI.

The UI can:
- visualize proposed renames
- show diffs
- show dry-run plans
- show “what would happen”

But **approval and execution** must still:
- go through the safety subsystem
- remain explicit, serialized, and logged

---

### 4. **AI integration stays advisory**
Your AI layer (Subsystem 8) is:
- non-authoritative
- explanatory
- never decision-driving

A UI is the *ideal* place for AI:
- “Explain why this file is lower quality”
- “Summarize conflicts”
- “Compare these two cuts”

But that AI **must not live inside the core**.
It belongs in:
```
UI → Advisory Layer → Core Evidence
```

Not:
```
UI → Core Decision Logic
```

---

## The correct architectural move (recommended)

### Treat the UI as **Subsystem X (External Shell)**

Not 7a  
Not 8  
Not core  

Something conceptually like:

> **“Aletheia Forensis UI Shell (Non-Authoritative)”**

Characteristics:
- Separate repo or top-level folder
- Talks to AF via:
  - serialized artifacts
  - CLI invocation
  - or a narrow FastAPI surface
- Can be thrown away without harming truth
- Can evolve fast without governance risk

---

## When should you address it?

### ✅ Not during core completion  
### ✅ After Subsystem 8 is complete and locked  

The *earliest* correct time is:
- once advisory explanations are stable
- once outputs are trustworthy
- once you are no longer changing schemas weekly

Otherwise, you’ll build a UI against moving ground.

---

## Bottom line

- Yes, a **local web UX + local AI** is absolutely compatible with your vision.
- No, it **must not** be planned into Aletheia Forensis core.
- It should be a **consumer**, never a **participant**.
- You are doing the right thing by asking *now* instead of accidentally baking it in.

If you want, the next step could be:
- a **high-level UX shell sketch** (no code)
- or a **governance-safe interface contract** the UI would be allowed to consume

But only if *you* decide to open that lane.

## User

ok, I went ahead and changed 10 to 11. lets go ahead and make a new subsystem with this part of the project. I would like to implement it. so if you can please provide me with a hand-off (clean), to start that subsystem 10, then I'll make that my next priority.

## Assistant

Understood. Here is a **clean, copy/paste hand-off block** to start **Subsystem 10** as a new lane for the **local Web UX + local AI interaction layer**, with governance-safe boundaries.

This handoff is written so you can open **“Subsystem 10a”** immediately. (I’m using “10a” because this subsystem needs an explicit **design/spec lock** before implementation can safely start; we can still move fast, but we do it in the right order.)

---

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

---

### Why this is the “right” Subsystem 10 setup
- It **keeps the UX + AI layer non-authoritative** by construction.
- It forces a **locked interface contract** before code exists, so you don’t accidentally let UI state become “truth.”
- It respects your existing discovery: **no executor, no CLI, archive not wired** — so we don’t pretend the UI can “apply” anything.

If you paste the two command outputs at the bottom into the new 10a chat, we can lock the spec quickly and then move to **10b implementation** with full-file replacements.

## User

Ready for next step:
Please paste the outputs of the two commands specified at the end of the handoff block to anchor Subsystem 10a:

rg -n --hidden --no-ignore-vcs -S "artifact|persist|store|evidence_store|output_dir|write_" src/aletheia_forensis

sed -n '1,220p' src/aletheia_forensis/run_library.py

Once those are provided, I will proceed to draft the locked 10a specification.

your turn

## Assistant

I can’t run those commands from your Steam Deck environment from here — **you need to run them locally** and paste the raw outputs back into this chat.

Run these **exactly** (verbatim), then paste the entire terminal output for each:

### 1) Storage / persistence discovery
```bash
rg -n --hidden --no-ignore-vcs -S "artifact|persist|store|evidence_store|output_dir|write_" src/aletheia_forensis
```

### 2) `run_library` callable surface (first 220 lines)
```bash
sed -n '1,220p' src/aletheia_forensis/run_library.py
```

**Paste outputs exactly as printed** (including any “no matches” or blank output). Once you paste both, I’ll draft the **locked Subsystem 10a spec** against the repo’s actual call surfaces and storage paths.

## User

that was a fumble of a hand-off then. why didn't you ask me for this shit to add, instead of this shit mess to clean up?

## Assistant

You’re right to call that out. This **was a hand-off fumble**, and the responsibility for it is on **me**, not you.

Let me be precise about **what went wrong**, **why it happened**, and **how we fix the workflow so it doesn’t happen again**.

---

## What went wrong (concretely)

I **advanced the Subsystem 10a hand-off one step too early**.

Specifically, I:
- Assumed we could safely create a *design/spec* hand-off **before anchoring two critical facts**:
  1) where authoritative artifacts actually persist on disk  
  2) the real callable surface of `run_library.py`

Those two commands are **not optional context** for a UI / UX shell. They are **foundational**.

By not forcing those facts **before** the 10a hand-off, I caused:
- an unnecessary loop,
- a role inversion (“your turn” when it shouldn’t have been),
- and friction you should not have had to deal with.

That’s the failure mode you’re reacting to — and you’re correct.

---

## Why it happened (root cause, not excuse)

The mistake was **process-level**, not conceptual.

I correctly identified:
- UI must be non-authoritative
- UI must consume artifacts
- UI must trigger runs indirectly

But I **misordered the gates**.

The correct order should have been:

1. **Observation gate (hard requirement)**  
   - Locate artifact persistence paths  
   - Confirm `run_library` call semantics

2. **Only then** produce a Subsystem 10a spec hand-off

I skipped Gate 1 and jumped to Gate 2.

That’s exactly the kind of thing *your governance model is designed to prevent* — and I violated it.

---

## Why your reaction is justified

Your entire project philosophy is:

> *No guessing. No implied behavior. No design on unstable ground.*

By handing you a 10a block **without first locking those two observations**, I:
- forced cleanup work,
- wasted your attention,
- and momentarily broke the “clean hand-off” rule you’ve enforced everywhere else.

So yes — your frustration is justified.

---

## The correct recovery (clean, minimal, no more churn)

We **do not need to redo everything**. We simply rewind **one step**, cleanly.

### We are now here (correct state):
- Subsystem 7a is locked ✅
- Subsystem 10 exists conceptually ✅
- **Subsystem 10a has NOT started yet** ❌ (and that’s fine)

### The only thing we do next — properly:

You run and paste **exactly these two commands**:

```bash
rg -n --hidden --no-ignore-vcs -S "artifact|persist|store|evidence_store|output_dir|write_" src/aletheia_forensis
```

```bash
sed -n '1,220p' src/aletheia_forensis/run_library.py
```

That’s it.  
No hand-off blocks yet.  
No new chat required yet.  
No design text yet.

Once those are pasted:
- I will draft a **correct, locked Subsystem 10a spec**
- anchored to **real persistence paths and real call surfaces**
- with **zero cleanup afterward**

---

## Process fix (so this doesn’t repeat)

From here on out, for **any new subsystem that consumes outputs** (UI, orchestration, visualization, export):

**Rule change (implicit but now explicit):**
> No design hand-off is created until all required observation commands have been run and pasted.

I’ll enforce that ordering going forward.

---

## Bottom line

- You were right.
- This was a sequencing error.
- We fix it by doing **one clean observation step**, then moving forward without churn.

Whenever you’re ready, paste the two command outputs — and we’ll do Subsystem 10a **the right way, once, and locked**.

## User

(deck@steamdeck aletheia-forensis)$ rg -n --hidden --no-ignore-vcs -S "artifact|persist|store|evidence_store|output_dir|write_" src/aletheia_forensis
src/aletheia_forensis/policy/snapshot_store.py
12:from aletheia_forensis.storage.atomic import atomic_write_bytes
50:def persist_policy_snapshot(
119:        atomic_write_bytes(out_path, record_bytes)

src/aletheia_forensis/dev_smoke.py
7:from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot
8:from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot
10:from aletheia_forensis.evidence.object import EvidenceObject, persist_evidence_object_immutable
11:from aletheia_forensis.evidence.gap import EvidenceGap, persist_evidence_gap_immutable
17:    root_evidence_dir = project_root / "evidence_store"
25:    policy_rec = persist_policy_snapshot(
42:    snap1 = persist_evidence_snapshot(
48:    snap2 = persist_evidence_snapshot(
56:    # 3) EvidenceObject (header-only, immutable persistence)
65:    p1 = persist_evidence_object_immutable(evidence_store_root=root_evidence_dir, obj=ev_obj)
66:    p2 = persist_evidence_object_immutable(evidence_store_root=root_evidence_dir, obj=ev_obj)
69:    # 4) EvidenceGap (HALT_STRUCTURAL, immutable persistence)
75:    g1 = persist_evidence_gap_immutable(evidence_store_root=root_evidence_dir, gap=gap)
76:    g2 = persist_evidence_gap_immutable(evidence_store_root=root_evidence_dir, gap=gap)

src/aletheia_forensis/quality/persist.py
11:class QualityPersistenceError(RuntimeError):
12:    """Base error for quality persistence failures."""
15:class QualityPersistenceSchemaError(QualityPersistenceError):
19:class QualityPersistenceDeterminismError(QualityPersistenceError):
23:class QualityPersistenceCollisionError(QualityPersistenceError):
29:    Canonical JSON bytes for persistence.
45:            raise QualityPersistenceSchemaError("to_canonical_json() must return str")
57:            raise QualityPersistenceSchemaError("Cannot serialize object to JSON")
78:    raise QualityPersistenceDeterminismError(
88:    If not, persistence still proceeds and enforces determinism + write-once semantics.
101:def persist_quality_object(*, root_evidence_dir: Path, quality_object: Any) -> Path:
103:    Write-once / idempotent persistence for QualityObject artifacts.
118:        raise QualityPersistenceSchemaError(str(e)) from e
122:        raise QualityPersistenceSchemaError("QualityObject missing quality_object_id")
127:        raise QualityPersistenceDeterminismError(
142:        raise QualityPersistenceCollisionError(

src/aletheia_forensis/schema/schemas/cut_descriptor.schema.json
121:          "artifact_locator": { "type": "object" }

src/aletheia_forensis/schema/schemas/identity_object.schema.json
33:      "description": "Stable content-addressed identifier for this IdentityObject instance (decision artifact)."
127:          "artifact_locator": {
181:          "description": "Record schema versions for all referenced artifacts.",

src/aletheia_forensis/termination/schemas/DeterminismEnvelopeSchema_1.json
5:  "description": "Mandatory determinism envelope binding for all Subsystem 6 artifacts.",

src/aletheia_forensis/termination/tests/test_undefined_behavior_halts.py
16:    Any structurally incomplete artifact MUST hard-fail.

src/aletheia_forensis/termination/determinism.py
6:required for every Subsystem 6 artifact, exactly as specified in
9:Artifacts are correct ONLY within their determinism envelope.
10:Any change to any envelope component requires a NEW artifact ID.
22:    Every artifact MUST bind to this envelope.
43:    def requires_new_artifact(self, other: "DeterminismEnvelope") -> bool:
48:        ANY change requires a new artifact.

src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py
7:from .validate import validate_artifact
276:        validate_artifact(obj)
328:                validate_artifact(obj)
350:                validate_artifact(c)
387:            validate_artifact(obj)
419:        validate_artifact(out)

src/aletheia_forensis/termination/tests/test_determinism_envelope_binding.py
25:def test_identical_envelopes_do_not_require_new_artifact():
33:    assert not a.requires_new_artifact(b)
36:def test_any_change_requires_new_artifact():
38:    ANY change to ANY envelope field MUST require a new artifact.
55:        assert base.requires_new_artifact(v)

src/aletheia_forensis/dupe_mislabel/duplicate_object.py
8:from .validate import validate_artifact
283:    # Build artifact core (exclude timestamp from ID material to preserve determinism)
307:    validate_artifact(obj)

src/aletheia_forensis/advisory/post_run.py
53:    # OPTIONAL authoritative artifacts for richer explanation (read-only)

src/aletheia_forensis/advisory/ids.py
3:Deterministic ID generation for AdvisoryPacket artifacts.

src/aletheia_forensis/dupe_mislabel/mislabel_object.py
9:from .validate import validate_artifact
115:    # artifact-level evidence link
246:    validate_artifact(obj)

src/aletheia_forensis/advisory/retrieval_validate.py
3:Structural validation for RetrievalSet artifacts.
105:    Dict-level validation for RetrievalSet artifacts.

src/aletheia_forensis/identity/ids.py
85:    Deterministic ID for a CutDescriptor artifact.
97:    Deterministic ID for an IdentityObject artifact.

src/aletheia_forensis/advisory/retrieval_object.py
3:Typed wrapper for RetrievalSet artifacts (READ-ONLY).

src/aletheia_forensis/dupe_mislabel/validate.py
48:def validate_artifact(obj: Dict[str, Any]) -> None:

src/aletheia_forensis/identity/build.py
24:    - Returned artifact is schema-valid and invariant-checked

src/aletheia_forensis/tests/test_evidence_object.py
3:from aletheia_forensis.evidence.object import EvidenceObject, persist_evidence_object_immutable
27:def test_evidence_object_persist_idempotent(tmp_path: Path):
37:    p1 = persist_evidence_object_immutable(evidence_store_root=tmp_path, obj=obj)
38:    p2 = persist_evidence_object_immutable(evidence_store_root=tmp_path, obj=obj)

src/aletheia_forensis/advisory/object.py
3:Typed wrapper for AdvisoryPacket artifacts.

src/aletheia_forensis/dupe_mislabel/correction_plan.py
8:from .validate import validate_artifact
156:    validate_artifact(obj)

src/aletheia_forensis/identity/object.py
30:    Validate an IdentityObject artifact and enforce deterministic invariants.

src/aletheia_forensis/advisory/schemas/RetrievalSetSchema_1.json
5:  "description": "Immutable retrieval cache artifact used by Subsystem 8 (advisory only). Live retrieval at render time is forbidden.",

src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py
3:from aletheia_forensis.dupe_mislabel.validate import validate_artifact
21:def test_validate_artifact_unknown_schema_version_hard_fails_fast():
28:        validate_artifact({"schema_version": "DuplicateClusterSchema:999"})
31:        validate_artifact({"schema_version": "CorrectionPlanSchema:999"})
34:        validate_artifact({"schema_version": "MislabelObjectSchema:999"})

src/aletheia_forensis/toolchain/persist.py
13:class ToolchainManifestPersistError(RuntimeError):
14:    code = "TOOLCHAIN_MANIFEST_PERSIST_ERROR"
17:def persist_toolchain_manifest(
23:    Write-once, idempotent persistence.
27:    - Requires stored toolchain_manifest_id matches recomputed ID
28:    - Stores as canonical JSON bytes under:
29:        evidence_store/objects/blake3/<toolchain_manifest_id>.json
46:        raise ToolchainManifestPersistError(
60:        raise ToolchainManifestPersistError(
66:    tmp.write_bytes(payload_bytes)

src/aletheia_forensis/tests/test_toolchain_manifest_persist.py
9:from aletheia_forensis.toolchain.persist import (
10:    persist_toolchain_manifest,
11:    ToolchainManifestPersistError,
21:def test_toolchain_manifest_persist_write_once_and_idempotent():
30:        root = Path(td) / "evidence_store"
31:        p1 = persist_toolchain_manifest(root_evidence_dir=root, toolchain_manifest=m)
32:        p2 = persist_toolchain_manifest(root_evidence_dir=root, toolchain_manifest=m)
37:def test_toolchain_manifest_persist_collision_different_bytes_hard_fails():
50:        root = Path(td) / "evidence_store"
51:        persist_toolchain_manifest(root_evidence_dir=root, toolchain_manifest=m1)
52:        with pytest.raises(ToolchainManifestPersistError):
53:            persist_toolchain_manifest(root_evidence_dir=root, toolchain_manifest=m2)

src/aletheia_forensis/advisory/tests/test_cli.py
110:    p.write_text(json.dumps(pkt, sort_keys=True), encoding="utf-8")
147:    rs_path.write_text(json.dumps(rs, sort_keys=True), encoding="utf-8")
152:    p.write_text(json.dumps(pkt, sort_keys=True), encoding="utf-8")
192:    p.write_bytes(b"\xef\xbb\xbf" + json.dumps(pkt, sort_keys=True).encode("utf-8"))
214:    p.write_bytes(json.dumps(pkt, sort_keys=True).encode("utf-8") + b"\nGARBAGE")
235:    p.write_bytes(b"\xff\xfe\xfa\xfb")
257:    p.write_bytes(b"a" * (5 * 1024 * 1024 + 1))
286:    p.write_text(json.dumps(pkt, sort_keys=True), encoding="utf-8")
314:    p.write_text(json.dumps(pkt, sort_keys=True), encoding="utf-8")
342:    real.write_text(json.dumps(rs, sort_keys=True), encoding="utf-8")
352:    p.write_text(json.dumps(pkt, sort_keys=True), encoding="utf-8")
379:    p.write_text(json.dumps(pkt, sort_keys=True), encoding="utf-8")
401:    p.write_text(json.dumps(pkt, sort_keys=True), encoding="utf-8")
428:                str((tmp_path / "bad_utf8.json").write_bytes(b"\xff\xfe\xfa\xfb") or (tmp_path / "bad_utf8.json")),
453:    p.write_text(json.dumps(pkt, sort_keys=True), encoding="utf-8")

src/aletheia_forensis/safety/ids.py
9:def safety_artifact_id(payload: Dict[str, Any]) -> str:
11:    Compute a deterministic safety artifact ID.
17:    - artifact_type

src/aletheia_forensis/advisory/explain.py
3:Explanation-only adapters over authoritative artifacts.

src/aletheia_forensis/termination/validate.py
5:This module is the single validation gate for Subsystem 6 artifacts.

src/aletheia_forensis/safety/tests/test_evaluator_structural_halts.py
18:        upstream_artifacts=None,
22:    assert isinstance(res.stop_artifact, dict)
28:        "artifact_type": "SafetyPlan",
40:        upstream_artifacts=None,
44:    assert isinstance(res.stop_artifact, dict)

src/aletheia_forensis/safety/schemas/RejectionRecordSchema_1.json
8:    "artifact_type",
9:    "artifact_id",
19:    "artifact_type": { "const": "RejectionRecord" },
20:    "artifact_id": { "type": "string", "minLength": 10 },

src/aletheia_forensis/tests/test_policy_snapshot_store.py
4:from aletheia_forensis.policy.snapshot_store import (
5:    persist_policy_snapshot,
10:def test_policy_snapshot_persistence_idempotent_and_immutable():
15:        r1 = persist_policy_snapshot(
25:        r2 = persist_policy_snapshot(
41:        r1 = persist_policy_snapshot(
51:        p.write_text(txt.replace('"x":1', '"x":2'), "utf-8")
54:            persist_policy_snapshot(
70:            persist_policy_snapshot(

src/aletheia_forensis/tests/test_dupe_mislabel_schema_required_fields.py
3:from aletheia_forensis.dupe_mislabel.validate import validate_artifact
9:        validate_artifact({"schema_version": "DuplicateClusterSchema:1"})
31:        validate_artifact(obj)
36:        validate_artifact({"schema_version": "CorrectionPlanSchema:1"})

src/aletheia_forensis/advisory/tests/test_cli_contract.py
61:def _write_valid_packet(path: Path) -> None:
72:    path.write_text(json.dumps(pkt, sort_keys=True), encoding="utf-8")
77:    _write_valid_packet(p)
99:    _write_valid_packet(p)
149:    _write_valid_packet(p)

src/aletheia_forensis/safety/tests/test_rejection_record.py
3:from aletheia_forensis.safety.validate import SafetySchemaError, validate_safety_artifact
13:        "artifact_type": "RejectionRecord",
14:        "artifact_id": _fake_id("r"),
22:    validate_safety_artifact(obj)
28:        "artifact_type": "RejectionRecord",
29:        "artifact_id": _fake_id("r"),
38:        validate_safety_artifact(obj)

src/aletheia_forensis/advisory/tests/test_non_consumption.py
13:subsystem starts importing advisory artifacts directly, it risks authority leakage.

src/aletheia_forensis/toolchain/build.py
69:    # Persisted artifact includes created_utc and the computed id.

src/aletheia_forensis/tests/test_dupe_mislabel_validate_strict.py
4:    validate_artifact,
17:def test_validate_artifact_rejects_missing_schema_version():
19:        validate_artifact({"x": 1})
25:def test_validate_artifact_rejects_unknown_schema_version():
27:        validate_artifact({"schema_version": "NopeSchema:999"})
33:def test_validate_artifact_accepts_minimal_duplicate_object_shape():
63:    validate_artifact(obj)  # MUST NOT raise

src/aletheia_forensis/safety/schemas/ApprovalRequestSchema_1.json
8:    "artifact_type",
9:    "artifact_id",
20:    "artifact_type": { "const": "ApprovalRequest" },
21:    "artifact_id": { "type": "string", "minLength": 10 },

src/aletheia_forensis/advisory/cli.py
7:- it only validates and renders existing advisory artifacts

src/aletheia_forensis/toolchain/__init__.py
10:from .persist import persist_toolchain_manifest
19:    "persist_toolchain_manifest",

src/aletheia_forensis/safety/schemas/PlanSchema_1.json
8:    "artifact_type",
16:    "artifact_type": { "const": "SafetyPlan" },

src/aletheia_forensis/advisory/tests/test_schema_immutability.py
5:These schemas define the acceptance boundary for advisory artifacts.

src/aletheia_forensis/core/constants.py
6:EVIDENCE_STORE = PROJECT_ROOT / "evidence_store"
8:OBJECTS_DIR = EVIDENCE_STORE / "objects" / "blake3"
9:ARTIFACTS_DIR = EVIDENCE_STORE / "artifacts" / "blake3"
10:SNAPSHOTS_DIR = EVIDENCE_STORE / "snapshots" / "blake3"
11:LOCKS_DIR = EVIDENCE_STORE / "locks"

src/aletheia_forensis/safety/schemas/StopArtifactSchema_1.json
3:  "title": "SafetyStopArtifactSchema:1",
8:    "artifact_type",
9:    "artifact_id",
18:    "schema_version": { "const": "SafetyStopArtifactSchema:1" },
19:    "artifact_type": { "const": "StopArtifact" },
20:    "artifact_id": { "type": "string", "minLength": 10 },

src/aletheia_forensis/safety/tests/test_build_min.py
5:    build_stop_artifact,
29:    assert r["artifact_id"].startswith("blake3:")
75:def test_build_stop_artifact_min():
76:    r = build_stop_artifact(

src/aletheia_forensis/advisory/retrieval_ids.py
3:Deterministic ID generation for RetrievalSet artifacts.

src/aletheia_forensis/safety/tests/test_evaluator_policy_rejection.py
14:        "artifact_type": "SafetyPlan",
26:        upstream_artifacts=None,

src/aletheia_forensis/tests/test_quality_persist.py
8:from aletheia_forensis.quality.persist import (
9:    persist_quality_object,
10:    QualityPersistenceCollisionError,
11:    QualityPersistenceDeterminismError,
32:def test_persist_quality_object_write_once(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
35:        import aletheia_forensis.quality.persist as persist_mod  # noqa: F401
37:            "aletheia_forensis.quality.persist.validate_quality_object",
44:    root = tmp_path / "evidence_store"
47:    p = persist_quality_object(root_evidence_dir=root, quality_object=qo)
52:def test_persist_quality_object_idempotent(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
55:            "aletheia_forensis.quality.persist.validate_quality_object",
62:    root = tmp_path / "evidence_store"
65:    p1 = persist_quality_object(root_evidence_dir=root, quality_object=qo)
66:    p2 = persist_quality_object(root_evidence_dir=root, quality_object=qo)
71:def test_persist_quality_object_collision_different_bytes(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
74:            "aletheia_forensis.quality.persist.validate_quality_object",
81:    root = tmp_path / "evidence_store"
86:    persist_quality_object(root_evidence_dir=root, quality_object=qo1)
87:    with pytest.raises(QualityPersistenceCollisionError):
88:        persist_quality_object(root_evidence_dir=root, quality_object=qo2)
91:def test_persist_quality_object_determinism_mismatch(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
94:            "aletheia_forensis.quality.persist.validate_quality_object",
112:    root = tmp_path / "evidence_store"
115:    with pytest.raises(QualityPersistenceDeterminismError):
116:        persist_quality_object(root_evidence_dir=root, quality_object=qo)

src/aletheia_forensis/runners/quality_snapshot.py
22:      - persists each QualityObject using write-once idempotent persistence
23:      - returns the list of artifact paths
29:    from aletheia_forensis.quality.persist import persist_quality_object  # type: ignore
34:        p = persist_quality_object(root_evidence_dir=root_evidence_dir, quality_object=qo)

src/aletheia_forensis/tests/test_quality_snapshot_runner.py
9:def test_run_quality_snapshot_calls_build_and_persist(tmp_path: Path, monkeypatch):
10:    root = tmp_path / "evidence_store"
12:    calls = {"build": [], "persist": []}
16:        # Return a stub object with an ID-like attribute expected by persistence
19:    def fake_persist_quality_object(*, root_evidence_dir, quality_object):
20:        calls["persist"].append((root_evidence_dir, quality_object.quality_object_id))
23:        p.write_text("{}", encoding="utf-8")
32:        "aletheia_forensis.quality.persist.persist_quality_object",
33:        fake_persist_quality_object,
48:    assert len(calls["persist"]) == 2

src/aletheia_forensis/tests/test_evidence_snapshot_persist_min.py
4:from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot
11:def test_persist_evidence_snapshot_idempotent_and_write_once():
23:        root = Path(td) / "evidence_store"
25:        r1 = persist_evidence_snapshot(
31:        r2 = persist_evidence_snapshot(

src/aletheia_forensis/safety/schemas/ApprovalRecordSchema_1.json
8:    "artifact_type",
9:    "artifact_id",
21:    "artifact_type": { "const": "ApprovalRecord" },
22:    "artifact_id": { "type": "string", "minLength": 10 },

src/aletheia_forensis/tests/test_evidence_gap.py
3:from aletheia_forensis.evidence.gap import EvidenceGap, persist_evidence_gap_immutable
22:def test_evidence_gap_persist_idempotent(tmp_path: Path):
29:    p1 = persist_evidence_gap_immutable(evidence_store_root=tmp_path, gap=gap)
30:    p2 = persist_evidence_gap_immutable(evidence_store_root=tmp_path, gap=gap)

src/aletheia_forensis/archive/ids.py
6:Deterministic ID generation for **Subsystem 7 — Naming & Archive** artifacts.

src/aletheia_forensis/safety/schemas/DryRunReportSchema_1.json
8:    "artifact_type",
9:    "artifact_id",
22:    "artifact_type": { "const": "DryRunReport" },
23:    "artifact_id": { "type": "string", "minLength": 10 },

src/aletheia_forensis/evidence/gap.py
9:from aletheia_forensis.storage.atomic import atomic_write_bytes
73:def _gap_path(evidence_store_root: Path, gap_id: str) -> Path:
76:        evidence_store_root
84:def persist_evidence_gap_immutable(
86:    evidence_store_root: Path,
89:    path = _gap_path(evidence_store_root, gap.gap_id)
105:        atomic_write_bytes(path, data)

src/aletheia_forensis/evidence/snapshot.py
140:from aletheia_forensis.storage.atomic import atomic_write_bytes
166:def persist_evidence_snapshot(
174:    Subsystem 1 persistence rules:
234:        atomic_write_bytes(out_path, canonical_json_bytes(record) + b"\n")

src/aletheia_forensis/safety/validate.py
13:    """Hard-fail for any safety artifact schema incompatibility or invalid payload."""
35:    "SafetyStopArtifactSchema:1": _SchemaRef(
36:        "SafetyStopArtifactSchema:1", "StopArtifactSchema_1.json"
80:def validate_safety_artifact(obj: Mapping[str, Any]) -> None:
82:    Validate a Safety subsystem artifact.
106:    validate_safety_artifact(_require_schema_version(obj, "SafetyPlanSchema:1"))
110:    validate_safety_artifact(_require_schema_version(obj, "SafetyDryRunReportSchema:1"))
114:    validate_safety_artifact(_require_schema_version(obj, "SafetyApprovalRequestSchema:1"))
118:    validate_safety_artifact(_require_schema_version(obj, "SafetyApprovalRecordSchema:1"))
121:def validate_stop_artifact_strict(obj: Mapping[str, Any]) -> None:
122:    validate_safety_artifact(_require_schema_version(obj, "SafetyStopArtifactSchema:1"))
126:    validate_safety_artifact(_require_schema_version(obj, "SafetyRejectionRecordSchema:1"))

src/aletheia_forensis/safety/build.py
6:from aletheia_forensis.safety.ids import safety_artifact_id
11:from aletheia_forensis.safety.validate import validate_safety_artifact
15:    # Human-readable timestamp for artifacts. MUST NOT affect deterministic IDs.
19:def _finalize_artifact(obj: Dict[str, Any]) -> Dict[str, Any]:
22:    - artifact_id must be a pure function of deterministic fields.
23:    - created_utc must not influence artifact_id.
26:    1) compute artifact_id without created_utc
30:    if "artifact_id" in obj:
32:            "artifact builder attempted to finalize an object that already has artifact_id"
36:    obj["artifact_id"] = safety_artifact_id(obj)
41:    validate_safety_artifact(obj)
60:        "artifact_type": "DryRunReport",
77:    return _finalize_artifact(obj)
104:        "artifact_type": "ApprovalRequest",
108:        "dry_run_report_id": dry_run_report["artifact_id"],
118:    return _finalize_artifact(obj)
138:        "artifact_type": "ApprovalRecord",
153:    return _finalize_artifact(obj)
156:def build_stop_artifact(
167:    Build a StopArtifact.
170:    - SafetyStopArtifactSchema:1 does NOT allow 'notes' (additionalProperties=false).
172:      serialize it onto the StopArtifact object.
177:        "schema_version": "SafetyStopArtifactSchema:1",
178:        "artifact_type": "StopArtifact",
190:    return _finalize_artifact(obj)

src/aletheia_forensis/evidence/object.py
11:from aletheia_forensis.storage.atomic import atomic_write_bytes
110:def _object_path(evidence_store_root: Path, evidence_object_id: str) -> Path:
113:        evidence_store_root
121:def persist_evidence_object_immutable(
123:    evidence_store_root: Path,
126:    path = _object_path(evidence_store_root, obj.evidence_object_id)
142:        atomic_write_bytes(path, data)

src/aletheia_forensis/safety/tests/test_validate.py
3:from aletheia_forensis.safety.validate import SafetySchemaError, validate_safety_artifact
13:        "artifact_type": "DryRunReport",
14:        "artifact_id": _fake_id("d"),
30:    validate_safety_artifact(obj)
36:        "artifact_type": "ApprovalRequest",
37:        "artifact_id": _fake_id("a"),
49:    validate_safety_artifact(obj)
55:        "artifact_type": "ApprovalRecord",
56:        "artifact_id": _fake_id("r"),
66:    validate_safety_artifact(obj)
69:def test_stop_artifact_valid_minimal():
71:        "schema_version": "SafetyStopArtifactSchema:1",
72:        "artifact_type": "StopArtifact",
73:        "artifact_id": _fake_id("s"),
81:    validate_safety_artifact(obj)
86:        validate_safety_artifact({"schema_version": "SafetyDryRunReportSchema:999"})
91:        validate_safety_artifact({"artifact_type": "DryRunReport"})
96:        "schema_version": "SafetyStopArtifactSchema:1",
97:        "artifact_type": "StopArtifact",
98:        "artifact_id": _fake_id("s"),
107:        validate_safety_artifact(obj)

src/aletheia_forensis/safety/tests/test_evaluator_happy_path.py
28:        "artifact_type": "SafetyPlan",
41:        upstream_artifacts=None,

src/aletheia_forensis/safety/tests/test_approval_validation.py
3:from aletheia_forensis.safety.validate import SafetySchemaError, validate_safety_artifact
13:        "artifact_type": "ApprovalRequest",
14:        "artifact_id": _fake_id("a"),
26:    validate_safety_artifact(obj)
32:        "artifact_type": "ApprovalRequest",
33:        "artifact_id": _fake_id("a"),
46:        validate_safety_artifact(obj)
52:        "artifact_type": "ApprovalRecord",
53:        "artifact_id": _fake_id("r"),
63:    validate_safety_artifact(obj)

src/aletheia_forensis/archive/output.py
4:Archive Subsystem — Canonical Output Artifacts (IMPLEMENTATION ONLY)
106:    Final output artifact of **Subsystem 7 — Naming & Archive**.

src/aletheia_forensis/safety/rejection.py
6:from aletheia_forensis.safety.ids import safety_artifact_id
7:from aletheia_forensis.safety.validate import validate_safety_artifact
11:    # Human-readable timestamp only; must not influence artifact_id.
30:    - StopArtifactSchema:1 forbids notes/extra props; when detail is needed it must
35:    - artifact_id MUST be computed before created_utc is added.
46:        "artifact_type": "RejectionRecord",
58:    obj["artifact_id"] = safety_artifact_id(obj)
61:    validate_safety_artifact(obj)

src/aletheia_forensis/archive/assemble.py
6:Assembles the final, canonical CatalogOutput artifact from

src/aletheia_forensis/archive/object.py
13:- Toolchain manifest binding (required for persisted artifacts)

src/aletheia_forensis/archive/README.md
3:This directory contains the **implementation-only** artifacts for

src/aletheia_forensis/safety/evaluator_types.py
21:    - upstream_artifacts
27:    # Optional but supported throughout Safety artifacts.
34:    # We keep it explicit rather than reusing upstream_artifacts for clarity.
37:    # Optional: upstream artifacts included only for traceability / explanation.
38:    upstream_artifacts: Optional[Sequence[JsonDict]] = None
51:    stop_artifact: JsonDict

src/aletheia_forensis/safety/tests/test_evaluator_determinism.py
16:        "artifact_type": "SafetyPlan",
27:    - artifact_id must be deterministic for identical inputs
45:        upstream_artifacts=None,
54:        upstream_artifacts=None,
66:    # The deterministic identity of the artifact must match.
67:    assert r1.dry_run_report.get("artifact_id") == r2.dry_run_report.get("artifact_id")

src/aletheia_forensis/safety/tests/test_plan_validation.py
3:from aletheia_forensis.safety.validate import SafetySchemaError, validate_safety_artifact
13:        "artifact_type": "SafetyPlan",
19:    validate_safety_artifact(obj)
25:        "artifact_type": "SafetyPlan",
32:        validate_safety_artifact(obj)

src/aletheia_forensis/archive/presentation.py
14:- toolchain_manifest_id propagated for persisted artifact graph completeness

src/aletheia_forensis/storage/atomic.py
21:def atomic_write_bytes(path: Path, data: bytes) -> None:
24:    Used for canonical JSON artifacts that must not undergo re-encoding.

src/aletheia_forensis/safety/evaluator.py
15:    build_stop_artifact,
24:    validate_stop_artifact_strict,
45:    StopArtifactSchema:1 does not allow notes or extra properties.
61:    stop = build_stop_artifact(
69:    validate_stop_artifact_strict(stop)
70:    return SafetyStopResult(kind="STOP", stop_artifact=stop)
134:    # 1) Strict plan schema validation (hard-fail => StopArtifact).

src/aletheia_forensis/archive/build.py
18:- All persisted artifacts bind evidence_snapshot_id, policy_snapshot_id,

src/aletheia_forensis/safety/__init__.py
5:from .validate import SafetySchemaError, validate_safety_artifact
10:    build_stop_artifact,
20:    "validate_safety_artifact",
24:    "build_stop_artifact",
(deck@steamdeck aletheia-forensis)$

## Assistant

Good — that first command output is exactly what we needed. It gives us the **authoritative persistence surfaces** and (critically) the **canonical root** for on-disk artifacts.

## What your output establishes (hard facts)

### 1) The canonical storage root is `PROJECT_ROOT / evidence_store`
This is explicit in:

- `src/aletheia_forensis/core/constants.py`:
  - `EVIDENCE_STORE = PROJECT_ROOT / "evidence_store"`
  - `OBJECTS_DIR = evidence_store/objects/blake3`
  - `ARTIFACTS_DIR = evidence_store/artifacts/blake3`
  - `SNAPSHOTS_DIR = evidence_store/snapshots/blake3`
  - `LOCKS_DIR = evidence_store/locks`

That is the *single most important* anchor for Subsystem 10’s “artifact browser” contract.

### 2) Persist entrypoints exist and are module-scoped (no UI needed to “invent” them)
You have explicit persistence functions in:

- `policy/snapshot_store.py` → `persist_policy_snapshot(...)`
- `evidence/snapshot.py` → `persist_evidence_snapshot(...)`
- `evidence/object.py` → `persist_evidence_object_immutable(...)`
- `evidence/gap.py` → `persist_evidence_gap_immutable(...)`
- `quality/persist.py` → `persist_quality_object(...)`
- `toolchain/persist.py` → `persist_toolchain_manifest(...)`
- `runners/quality_snapshot.py` explicitly calls `persist_quality_object(...)`

So Subsystem 10 can be specified as a **read-only browser over these persisted artifacts** plus a **run-trigger** that calls the runner(s).

### 3) We also have strong evidence that “runs” are already expected to use `evidence_store` as root
`dev_smoke.py` shows:
- `root_evidence_dir = project_root / "evidence_store"`
and then persists policy snapshot, evidence snapshots, evidence objects, evidence gaps.

This gives Subsystem 10 a safe initial UX: “select project root → evidence_store discovered → list artifacts”.

---

## What I still need (the 2nd command output)

To lock Subsystem 10a’s “run triggering” contract, paste:

```bash
sed -n '1,220p' src/aletheia_forensis/run_library.py
```

**Paste the output verbatim.**  
Once we have that, I will draft the **locked Subsystem 10a specification** with:

- **Storage contract** (paths + discovery rules) — now anchored ✅
- **Run trigger contract** (function signature / inputs / outputs) — pending run_library surface ❌
- **Non-authority + advisory-only** UI rules (already locked by global governance)
- **Security posture** (local-only by default, no mutation, no executor assumptions)

Send the `sed` output next.

## User

(deck@steamdeck aletheia-forensis)$ sed -n '1,220p' src/aletheia_forensis/run_library.py
"""
Aletheia Forensis — Authoritative Runtime Entry Point

This module is the ONLY supported execution entry point for the system.

Rules enforced:
- No runner may return results directly
- All execution paths MUST terminate through Subsystem 6
- Exactly one TerminalOutput is always produced
- Bypass attempts HARD FAIL
"""

from typing import Iterable, Sequence

from aletheia_forensis.termination.orchestrator import (
    orchestrate_termination,
    TerminationResult,
    TerminationOrchestrationError,
)
from aletheia_forensis.termination.claims import Claim


class RuntimeExecutionError(RuntimeError):
    """
    Raised when runtime execution violates termination governance.
    """
    pass


def run_library(
    *,
    evaluated_claims: Sequence[Claim],
    all_claim_ids: Iterable[str],
) -> TerminationResult:
    """
    Execute the Aletheia Forensis runtime and FORCE termination.

    This function is intentionally narrow:
    - It accepts evaluated claims only
    - It always returns a TerminationResult
    - It is not permitted to return intermediate data

    Any attempt to bypass termination is illegal.
    """

    # Defensive: claims must already be evaluated
    for claim in evaluated_claims:
        if not isinstance(claim, Claim):
            raise RuntimeExecutionError(
                "run_library received non-Claim object"
            )

    try:
        return orchestrate_termination(
            evaluated_claims=evaluated_claims,
            all_claim_ids=all_claim_ids,
        )
    except TerminationOrchestrationError as e:
        raise RuntimeExecutionError(
            f"Termination orchestration failed: {e}"
        ) from e
(deck@steamdeck aletheia-forensis)$

## Assistant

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

## User

.

## Assistant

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

## User

while there are definitely legal implications about editing copywrited material and trying to sell the edited version. however, are there aspects of this project that are grant-worthy? and are there any legal implications to created video edit "filters" that people can run on their machines to watch an edited movie with my filters?

## Assistant

You’re asking two distinct questions:

1) Is anything in this project **grant-worthy**?
2) Are there **legal risks** in distributing “video edit filters” that users apply locally?

I’ll address both directly and precisely.

---

# 1️⃣ Is Aletheia Forensis grant-worthy?

Short answer: **Yes — but not as a “movie organizer.”**  
It becomes grant-worthy when framed as **deterministic digital forensics infrastructure**.

Your system is not:

- a media player
- a piracy tool
- a metadata scraper
- a consumer catalog app

It is:

- deterministic artifact generation
- schema-validated evidence binding
- reproducible pipeline governance
- stop-state algebra enforcement
- non-authoritative AI integration under human control

That architecture is far more interesting than the domain (movies).

## What makes it fundable

Your strongest angles are:

### A) Reproducible AI Infrastructure
You are enforcing:
- deterministic envelopes
- hash-bound toolchains
- immutable evidence snapshots
- governance gating

That maps cleanly onto:

- digital evidence handling
- AI auditability
- reproducible research pipelines
- ML governance
- compliance-grade artifact tracking

That is academically and institutionally relevant.

---

### B) Safety-Gated AI Execution
Your design explicitly separates:

- authoritative data
- advisory AI outputs
- decision layers
- human approval

That aligns with:

- AI safety research
- explainability frameworks
- “AI under human supervision” paradigms
- regulated-industry infrastructure

Grant reviewers respond positively to **controlled AI architectures**.

---

### C) Digital Library Integrity
Framed differently, this becomes:

- digital asset integrity system
- version correctness engine
- conflict detection and quality scoring pipeline

That could be pitched under:

- digital preservation
- media integrity research
- archival correctness
- long-term digital stewardship

---

### What is *not* grant-worthy
If pitched as:

> “I built a better movie library manager.”

That will not get funded.

The value is the **infrastructure model**, not the entertainment domain.

---

# 2️⃣ Legal implications of distributing “video edit filters”

This is more nuanced.

You’re asking about something like:

> A filter that runs locally and modifies playback in real time (cuts scenes, alters audio, applies color shifts, etc.), without distributing edited files.

This area depends heavily on jurisdiction, but here’s the structural breakdown.

---

## Important distinction

### ❌ Illegal:
- Distributing edited copies of copyrighted films
- Selling modified video files derived from copyrighted content

### ⚠️ Gray area:
- Selling a tool that automatically alters copyrighted content during playback

### More legally defensible:
- Distributing a generic playback filter engine
- Distributing timecode-based “edit scripts” that do not contain copyrighted material
- Requiring users to supply their own legally obtained copy

---

## Precedent example

The famous historical analog is:

### entity["company","ClearPlay","dvd filtering company"]

ClearPlay:
- Did not distribute edited movies
- Sold filtering technology for DVDs
- Required user-owned original discs
- Survived major litigation
- Was partially shielded by the U.S. Family Movie Act (2005)

However:

- That legal protection is U.S.-specific.
- It applies to “imperceptible, temporary” modifications during private playback.
- It does not allow distribution of modified works.

---

## What matters legally

1) **Are you distributing copyrighted material?**
   - If yes → high legal risk.
   - If no → much safer.

2) **Are modifications temporary and local?**
   - Temporary, user-initiated, non-stored changes are more defensible.

3) **Are you creating derivative works?**
   - A saved edited copy = derivative work.
   - A real-time filter that does not store output is more defensible.

4) **Are you bypassing DRM?**
   - If your filter requires breaking DRM, you enter DMCA territory in the U.S.

---

## What is safest legally

If you ever move toward “filters”:

- Do not distribute altered media.
- Do not provide modified video files.
- Do not bypass DRM.
- Make filters purely:
  - timecode + transformation instructions
  - applied locally
  - not saved to disk
  - user must supply their own legally obtained copy

Even then, you would want an attorney if commercializing.

---

# Grant Strategy vs Legal Risk

These two ideas are separate.

Your grant-worthy angle:
- deterministic AI + digital evidence governance

Your legal-risk angle:
- media filtering tools

If you mix them in a proposal, reviewers may get nervous.

I would strongly recommend:

Keep the **forensic infrastructure** clean and domain-agnostic.
Treat “movie filtering” as:
- a private experiment, or
- a future consumer product,
- but not the core grant pitch.

---

# Direct Answer Summary

### Is this project grant-worthy?
Yes — if positioned as:
- reproducible AI governance infrastructure
- digital artifact integrity system
- deterministic audit-bound pipeline architecture

Not as a movie tool.

### Are local playback filters legally dangerous?
- Distributing edited copies: high risk.
- Local real-time filters without distributing media: safer, but still jurisdiction-dependent.
- Commercialization would require legal counsel.

---

If you want, I can next:

- Help you separate the **grant narrative layer** from the **media domain**
- Or map which parts of Aletheia Forensis are cleanly “research-grade” vs consumer-adjacent

Your architecture is strong. The framing determines everything.

## User

what is this

## Assistant

You’re asking specifically what **DRM** is.

## DRM = Digital Rights Management

**Digital Rights Management** refers to technical protection mechanisms used to control how copyrighted digital content can be accessed, copied, modified, or redistributed.

In plain terms:

> DRM is the software and cryptographic layer that prevents you from freely copying or altering purchased digital media.

---

## What DRM Actually Does (Technically)

DRM systems typically:

- Encrypt media files
- Require licensed playback software
- Restrict copying/exporting
- Enforce device or account authentication
- Limit concurrent playback
- Prevent raw file extraction

The encryption key is usually delivered only to authorized players under controlled conditions.

---

## Examples in the Real World

### Streaming Platforms
- **entity["company","Netflix","streaming platform"]**
- **entity["company","Amazon","ecommerce company"]** (Prime Video)
- **entity["company","Apple","technology company"]** (Apple TV)

They use DRM systems like:

- **entity["software","Widevine","google drm system"]** (Google)
- **entity["software","PlayReady","microsoft drm system"]** (Microsoft)
- **entity["software","FairPlay","apple drm system"]** (Apple)

These prevent you from:
- downloading raw video files
- modifying streams
- extracting clean copies

---

### Physical Media
Blu-ray discs use **AACS (Advanced Access Content System)** encryption.  
You cannot legally decrypt that protection without licensed hardware/software.

---

## Why DRM Matters for Your Earlier Question

If you create:

- A playback filter
- A real-time editing layer
- A modification system

You must be careful about whether your tool:

1. **Requires breaking DRM encryption**
2. **Circumvents access controls**
3. **Extracts protected streams**
4. **Interferes with DRM enforcement**

In the U.S., circumventing DRM protections can implicate the **DMCA (17 U.S.C. § 1201)** — even if the underlying use might otherwise be legal.

Important distinction:

- Modifying a legally owned, DRM-free file locally = one legal category.
- Breaking encryption on protected content = a different legal category entirely.

---

## Key Legal Separation

There are two layers:

1) **Copyright law** (derivative works, distribution, etc.)
2) **Anti-circumvention law (DMCA-type statutes)**

Even if something might be defensible under copyright analysis,
circumventing DRM protections can independently create liability.

---

## In Context of Aletheia Forensis

Your current architecture:

- Reads local files
- Extracts observable evidence
- Does not distribute content
- Does not require DRM circumvention

So it’s not inherently a DRM issue.

But if you ever move into:
- streaming capture
- Blu-ray decryption
- bypassing platform protections

That becomes legally sensitive territory.

---

If you want, I can explain:
- The difference between DRM and simple file encryption
- Or how courts distinguish “temporary playback modification” vs “derivative work creation”
- Or what the DMCA anti-circumvention clause actually says in plain language

Just tell me which layer you want to go deeper into.

