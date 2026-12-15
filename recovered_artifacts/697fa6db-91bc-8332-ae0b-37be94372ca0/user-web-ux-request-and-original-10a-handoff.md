# User introduces subsystem 10 and original handoff

Historical source recovery, 2026-12-15. Raw: `TrueTrace/Aletheia Forensis d_ The Reel Forensics Engine – Project Index_697fa6db-91bc-8332-ae0b-37be94372ca0.raw.json` (blob `03f598ed8994894de3a531d2b7e97daf8bfe9cff`); Markdown blob `f4dd97efb0ecb8457d8e2ee8e9fc963dab4068c6`. Historical evidence only, not new authorization or runtime certification.

## Source user message `549ccc33-b738-42e9-8ce9-b78cd4a837ed`

ok, I have an important question. at one point in a different account, you had told me about a web ux that my projects could benefit from to give me a nice ui to interact with while using this. and it works with my local ai? do we need to address that in the ai planning stages?

---

## Source assistant message `1a576119-af34-4f44-9207-d74a8b44380a`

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

---

## Source user message `29ff44ec-c5be-48de-9233-bd5aa1bac34b`

ok, I went ahead and changed 10 to 11. lets go ahead and make a new subsystem with this part of the project. I would like to implement it. so if you can please provide me with a hand-off (clean), to start that subsystem 10, then I'll make that my next priority.

---

## Source assistant message `3c90fa58-333d-4b52-b33f-cf1854bdff47`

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

---

## Source user message `92844cd5-639f-4be5-b43f-a13639d37017`

Ready for next step:
Please paste the outputs of the two commands specified at the end of the handoff block to anchor Subsystem 10a:

rg -n --hidden --no-ignore-vcs -S "artifact|persist|store|evidence_store|output_dir|write_" src/aletheia_forensis

sed -n '1,220p' src/aletheia_forensis/run_library.py

Once those are provided, I will proceed to draft the locked 10a specification.

your turn

---

## Source assistant message `5bcc00ae-d58a-4152-942f-0d4da385a041`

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

---

## Source user message `f8474a19-4887-401a-959e-035f5cbba760`

that was a fumble of a hand-off then. why didn't you ask me for this shit to add, instead of this shit mess to clean up?

---

## Source assistant message `bd74a510-944f-4975-a7bf-ffc2e9d461a7`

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
