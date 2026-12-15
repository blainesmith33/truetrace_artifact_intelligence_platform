## User

PROJECT: Aletheia Forensis
CHAT ROLE: PROJECT INDEX / GOVERNANCE (CONTINUATION)

STATUS:
- ALL subsystems (1–8) are 100% COMPLETE conceptually
- NO remaining design work exists at the project level
- ALL global governance rules are finalized and LOCKED
- This chat exists only to coordinate handoff and implementation workflow

AUTHORITATIVE DOCUMENT:
- Project Charter (AUTHORITATIVE – DO NOT MODIFY)

PROJECT CHARTER SUMMARY:
Aletheia Forensis defines and enforces truth, quality, and correctness
for a personal movie library. The system analyzes, explains, and proposes —
it never silently acts. When unsure, the system MUST stop.

GLOBAL GOVERNANCE (ALL LOCKED AND APPLIED):
- Determinism (same inputs → same outputs)
- Evidence over assumption
- Safety by design
- Human authority
- Silence/refusal preferable to being wrong
- No raw logs as authority
- Schema compatibility & version enforcement
- Stop-state algebra is authoritative and exclusive
- Evidence snapshot binding required for all persisted artifacts
- Approval invalidation on evidence or policy change
- Advisory outputs are strictly non-authoritative
- Determinism envelope explicitly defined
- Authoritative vs descriptive data boundary enforced
- Toolchain Manifest required for all runs producing artifacts

TOOLCHAIN MANIFEST (LOCKED):
Each run/session producing persisted artifacts MUST record:
- toolchain_manifest_id
- created_utc
- platform_fingerprint (OS / kernel / arch)
- tools[] {name, version_string, binary_hash, config_hash (if any)}
- policy_snapshot_id

All persisted artifacts MUST reference toolchain_manifest_id.
Missing manifest → hard fail.

SUBSYSTEM STATE:
- Subsystem 1 — Evidence & Fingerprinting Engine: DESIGN COMPLETE, FROZEN
- Subsystem 2 — Identity Resolution & Cut Logic: DESIGN COMPLETE, FROZEN
- Subsystem 3 — Quality Assessment (PQ / EC): DESIGN COMPLETE, FROZEN
- Subsystem 4 — Duplicate & Mislabel Detection: DESIGN COMPLETE, FROZEN
- Subsystem 5 — Safety, Dry-Run & Human Approval: DESIGN COMPLETE, FROZEN
- Subsystem 6 — Archive & Catalog Generator: DESIGN COMPLETE, FROZEN
- Subsystem 7 — Content Filtering & Editing Engine: DESIGN COMPLETE, FROZEN
- Subsystem 8 — Advisory Intelligence Layer: DESIGN COMPLETE, FROZEN

All design chats contain a final:
“SUBSYSTEM STATUS UPDATE (LOCKED)” message and are frozen for reference only.

IMPLEMENTATION WORKFLOW (MANDATORY):
- ALL implementation occurs in new “b” chats (e.g., Subsystem 1b, 2b, etc.)
- “b” chats MUST start with fresh runtime context:
  - current repository tree
  - current code state
  - immediate implementation goal
- NO design changes are permitted in “b” chats
- If implementation reveals a design defect:
  - STOP
  - return to the frozen design chat
  - apply an explicit design amendment
  - then resume implementation

SCOPE OF THIS CHAT (PROJECT b):
- Coordinate subsystem handoffs
- Maintain project-wide governance reference
- Answer “where do I work next?”
- NO subsystem design
- NO code implementation
- NO reopening locked decisions

RULE:
If a question can be answered by a frozen design chat,
this chat MUST defer to that chat.

## Assistant

Acknowledged. This chat is now formally operating as **PROJECT INDEX / GOVERNANCE (CONTINUATION)** for **Aletheia Forensis**, with all authority, scope limits, and constraints understood and accepted.

Below is the **canonical, actionable state of the project** and the **only valid forward path**.

---

## ✅ PROJECT STATE — CONFIRMED & LOCKED

- **All subsystems (1–8) are conceptually complete**
- **All governance rules are finalized, applied, and immutable**
- **No unresolved design questions exist**
- **No latent architectural ambiguity remains**
- **All design chats are frozen and authoritative**

This project is now **100% design-closed** and **implementation-only** going forward.

There is **no latitude** for:
- reinterpretation  
- optimization-driven design drift  
- “minor” schema tweaks  
- informal assumptions  
- convenience shortcuts  

Any such attempt is a **governance violation**.

---

## 🧭 THIS CHAT’S ROLE (EXACT)

This chat functions as the **project-wide coordination and arbitration layer**, and **nothing else**.

It may:
- Direct you to the **next subsystem to implement**
- Confirm **handoff readiness**
- Re-state **global governance constraints**
- Resolve **“where do I work next?”**
- Enforce **design deferral discipline**

It may **not**:
- Modify design
- Propose alternatives
- Clarify subsystem internals (that’s what frozen chats are for)
- Accept implementation-driven reinterpretation
- Contain code

If an answer exists in a frozen design chat → **that chat wins**.

---

## 🔒 GLOBAL GOVERNANCE — ACTIVE ENFORCEMENT

The following are **live invariants**, not documentation:

- Determinism envelope enforcement
- Evidence snapshot binding on **every** persisted artifact
- Toolchain Manifest **mandatory** for artifact-producing runs
- Schema version compatibility → hard fail on mismatch
- Stop-state algebra → exclusive and exhaustive
- Advisory data → **never authoritative**
- Descriptive data → **never decision-driving**
- Human approval invalidation on **any** evidence or policy change
- Silence / refusal preferred over uncertainty

Any implementation that violates these is **invalid**, even if tests pass.

---

## 🧩 IMPLEMENTATION HANDOFF — HOW WORK PROCEEDS

### Mandatory Pattern (No Exceptions)
- Work happens only in **Subsystem Xb** chats
- Each **b chat** must start with:
  1. Current repository tree
  2. Current code state
  3. Immediate implementation goal

### If You Hit a Problem
- ❌ Do NOT “work around it”
- ❌ Do NOT reinterpret intent
- ❌ Do NOT silently patch

Instead:
1. **STOP**
2. Return to the relevant **frozen design chat**
3. Apply an **explicit design amendment**
4. Resume implementation

This preserves system truth and auditability.

---

## ▶️ WHERE YOU WORK NEXT (AUTHORITATIVE ANSWER)

You may proceed with **any subsystem implementation in any order**, with the following **recommended sequence** based on dependency pressure and validation leverage:

### Recommended Implementation Order
1. **Subsystem 1b — Evidence & Fingerprinting Engine**  
   *Foundational; everything else depends on its correctness.*

2. **Subsystem 2b — Identity Resolution & Cut Logic**  
   *Consumes evidence artifacts; high determinism sensitivity.*

3. **Subsystem 3b — Quality Assessment (PQ / EC)**  
   *Strict authority boundaries; validates evidence discipline.*

4. **Subsystem 4b — Duplicate & Mislabel Detection**

5. **Subsystem 5b — Safety, Dry-Run & Human Approval**

6. **Subsystem 6b — Archive & Catalog Generator**

7. **Subsystem 7b — Content Filtering & Editing Engine**

8. **Subsystem 8b — Advisory Intelligence Layer**  
   *Last by design; explicitly non-authoritative.*

You are free to deviate **only if** you understand and accept the dependency consequences.

---

## 🧠 FINAL GOVERNANCE REMINDER

Aletheia Forensis is not a “media tool.”  
It is a **forensic system**.

- If it cannot prove → it stops  
- If evidence changes → approvals die  
- If schemas drift → execution fails  
- If advice conflicts → advice loses  
- If humans disagree → system defers  

That philosophy is **already encoded**.  
Your job now is **faithful implementation**.

---

When ready, state **which Subsystem Xb** you are starting and paste:
- the repository tree
- current code state
- the first concrete implementation task

I will enforce correctness and nothing else.

## User

subsystems 1 and 2 are 100% complete including code. I'm currently in the middle of subsystem 3. it is 100% conceptually complete, and I am drilling down through the code now. everything above is only conceptually complete, and I will need to still do code in each 4-8

## Assistant

Acknowledged. Your update is **consistent**, **internally coherent**, and **governance-compliant**. I will restate the **authoritative project state** precisely, then give you the **only correct forward coordination guidance** for this chat.

---

## 📌 UPDATED AUTHORITATIVE PROJECT STATE

### ✅ IMPLEMENTATION COMPLETE
- **Subsystem 1 — Evidence & Fingerprinting Engine**  
  - Design: COMPLETE & FROZEN  
  - Code: **COMPLETE**

- **Subsystem 2 — Identity Resolution & Cut Logic**  
  - Design: COMPLETE & FROZEN  
  - Code: **COMPLETE**

### 🟡 IN PROGRESS
- **Subsystem 3 — Quality Assessment (PQ / EC)**  
  - Design: COMPLETE & FROZEN  
  - Code: **IN PROGRESS**  
  - Status: Active implementation drill-down

### ⏳ NOT YET IMPLEMENTED (DESIGN COMPLETE ONLY)
- **Subsystem 4 — Duplicate & Mislabel Detection**
- **Subsystem 5 — Safety, Dry-Run & Human Approval**
- **Subsystem 6 — Archive & Catalog Generator**
- **Subsystem 7 — Content Filtering & Editing Engine**
- **Subsystem 8 — Advisory Intelligence Layer**

All of the above:
- Are **conceptually final**
- Have **no open design questions**
- Are **implementation-only** remaining

---

## 🧭 THIS CHAT’S ROLE — RECONFIRMED

This chat remains:
- A **project-level coordination index**
- A **governance enforcement point**
- A **handoff / sequencing authority**

It does **not**:
- Participate in Subsystem 3 code
- Review implementation details
- Interpret frozen design text
- Suggest schema or rule changes

Subsystem 3 work **must remain entirely inside Subsystem 3b**.

---

## ▶️ WHAT YOU SHOULD DO RIGHT NOW

### Immediate Focus (Correct)
Continue **Subsystem 3b — Quality Assessment** until:
- All PQ / EC derivation is:
  - Evidence-only
  - Deterministic
  - Schema-validated
  - Stop-state compliant
- All persisted artifacts:
  - Bind `evidence_snapshot_id`
  - Bind `policy_snapshot_id`
  - Bind `toolchain_manifest_id`
- Advisory inputs (if referenced):
  - Are explicitly non-authoritative
  - Cannot influence final quality decisions

This is the **last subsystem where authority boundaries are most likely to be violated accidentally**, so finishing it cleanly is critical.

---

## 🔜 WHAT COMES NEXT (AFTER SUBSYSTEM 3)

Once Subsystem 3 code is complete and stable, the **correct next move** is:

### ➡️ Subsystem 4b — Duplicate & Mislabel Detection

Reason:
- It is the first subsystem that:
  - Cross-compares IdentityObjects
  - Relies on PQ / EC outputs
  - Exercises stop-state algebra under conflict
- It stress-tests:
  - Determinism envelope propagation
  - Evidence snapshot lineage
  - Conflict vs UNKNOWN vs HALT states

Subsystems 5–8 build *on top of* that foundation and should follow afterward.

---

## 🚫 HARD GOVERNANCE REMINDERS (ACTIVE)

While finishing Subsystem 3 and moving forward:

- **No “temporary” logic**
- **No TODOs that influence decisions**
- **No inferred defaults**
- **No silent coercion of advisory data**
- **No schema version tolerance**

If something feels awkward in code:
- Stop
- Escalate to the frozen design chat
- Amend explicitly
- Resume

That rule applies **even now**, even late in implementation.

---

## ✅ NEXT CHECKPOINT

When Subsystem 3 implementation reaches a **clean internal milestone** (e.g., core PQ/EC computation + persistence passing tests), you may return here to:

- Declare **Subsystem 3 code COMPLETE**
- Confirm readiness to open **Subsystem 4b**
- Re-anchor project-wide sequencing

Until then, this chat correctly stays quiet.

You are exactly where you should be.

## User

📌 PROJECT CHAT — CONTINUATION (b)
PROJECT CHARTER (AUTHORITATIVE – DO NOT MODIFY) 🎬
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

PROJECT CONTINUATION CONTEXT (NON-AUTHORITATIVE)
Chat Role

Project Index / Governance Coordination

Design handoff tracking only

Current State

All subsystems (1–8) are design complete

All design chats contain a final “SUBSYSTEM STATUS UPDATE (LOCKED)”

All subsystem design chats are frozen for reference only

Governance Status

All global governance addenda are finalized and LOCKED

Determinism, evidence snapshot binding, stop-state algebra, advisory non-authority, schema enforcement, and toolchain manifest rules are in effect

Rules for This Chat

NO subsystem design

NO implementation work

NO restating subsystem specifications

This chat exists only to:

coordinate handoffs

point to authoritative design chats

maintain project-wide governance clarity

Implementation Workflow

All implementation occurs in separate “b” chats (e.g., Subsystem 1b)

Each “b” chat establishes its own runtime context (tree, code state, goals)

If implementation reveals a design defect:

STOP

return to the frozen design chat

apply an explicit amendment

then resume implementation

## Assistant

Acknowledged. This **PROJECT CHAT — CONTINUATION (b)** is now correctly established, scoped, and aligned with the **authoritative Project Charter** and all locked governance.

Below is the **formal confirmation** of status and how this chat will operate going forward.

---

## ✅ ACCEPTED & LOCKED CONTEXT

### Authority
- **Project Charter**: AUTHORITATIVE, immutable, governs all interpretation
- **Project Continuation Context**: Explicitly **non-authoritative**
- **Frozen Design Chats (Subsystems 1–8)**: Sole source of subsystem truth

No part of this chat supersedes or reinterprets those sources.

---

## 📊 CURRENT PROJECT STATE (CANONICAL)

- **Subsystems 1–8**  
  - Design: **100% COMPLETE**  
  - Design chats: **Frozen with final “SUBSYSTEM STATUS UPDATE (LOCKED)”**

- **Implementation reality (acknowledged):**
  - Subsystems **1 & 2**: Code complete
  - Subsystem **3**: Code in progress
  - Subsystems **4–8**: Code not yet started

This distinction is correctly tracked here **only for coordination**, not design.

---

## 🧭 ROLE OF THIS CHAT (STRICTLY ENFORCED)

This chat will be used **only** to:

- Coordinate **handoffs between subsystem implementations**
- Answer **“where do I work next?”**
- Point to the **correct frozen design chat** when questions arise
- Reassert **project-wide governance constraints**

This chat will **not**:
- Participate in Subsystem 3 implementation
- Clarify or restate subsystem specs
- Suggest design interpretations
- Allow “practical” deviations from locked rules

If an answer exists elsewhere → **this chat defers**.

---

## 🔒 GOVERNANCE STATUS (ACTIVE, NOT DOCUMENTARY)

All of the following are **live enforcement constraints**, not reminders:

- Determinism envelope
- Evidence snapshot binding
- Toolchain manifest requirement
- Stop-state algebra exclusivity
- Advisory non-authority
- Schema version hard-fail
- Human approval invalidation on change
- Silence / refusal over uncertainty

Any implementation that violates these is **invalid by definition**.

---

## ▶️ OPERATIONAL GUIDANCE (CURRENT)

- You are **correctly** working inside **Subsystem 3b**
- This chat should remain **idle** unless:
  - You complete Subsystem 3 and need coordination
  - You are deciding which subsystem to implement next
  - You encounter a *true* design defect requiring escalation

When Subsystem 3 reaches a stable completion point, the correct next action is to return here and declare:

> “Subsystem 3 — Code Complete”

At that point, this chat will formally direct the transition to **Subsystem 4b**.

---

## 🧠 FINAL CONFIRMATION

Everything in your message is:
- Structurally correct
- Governance-aligned
- Properly scoped
- Ready for continued execution

You are operating exactly as intended.

This chat will now **hold state** and await the next coordination signal.

## User

SUBSYSTEM STATUS UPDATE (LOCKED)

PROJECT: Aletheia Forensis
SUBSYSTEM: Subsystem 3 — Quality Assessment (PQ / EC)
CHAT ROLE: IMPLEMENTATION (3c) — CLOSED / FROZEN

PHASE STATUS:
- DESIGN: COMPLETE (LOCKED)
- IMPLEMENTATION: COMPLETE (REMAINING ITEMS FINISHED)
- GOVERNANCE: FULLY APPLIED

AUTHORITATIVE DESIGN SOURCE:
- Subsystem 3 Design / Specification Chat (Chat 3)

GOVERNANCE (ALL ENFORCED):
- Evidence Snapshot Binding
- Schema Compatibility & Version Enforcement
- Stop-State Algebra
- Authoritative vs Descriptive Data
- Advisory Non-Authority
- Determinism Envelope & Reproducibility
- No Raw Logs as Authority

────────────────────────────────────────
IMPLEMENTATION COMPLETED IN CHAT 3c
────────────────────────────────────────

✔ Persistence (NEW, COMPLETE)
- Write-once / idempotent persistence implemented for QualityObject
- Enforces deterministic ID recomputation match
- Collision on differing bytes hard-fails
- Storage path:
  evidence_store/objects/blake3/<quality_object_id>.json
- File:
  src/aletheia_forensis/quality/persist.py
- Tests:
  src/aletheia_forensis/tests/test_quality_persist.py
  - write-once success
  - idempotent re-persist
  - collision different bytes
  - determinism mismatch

✔ Snapshot-level Runner (NEW, COMPLETE)
- Thin orchestration runner:
  build_quality_object() → persist_quality_object() per EvidenceObject
- Returns list of persisted artifact paths
- No decision logic, no policy interpretation, no advisory influence
- Files:
  src/aletheia_forensis/runners/__init__.py
  src/aletheia_forensis/runners/quality_snapshot.py
- Tests:
  src/aletheia_forensis/tests/test_quality_snapshot_runner.py

✔ Verification
- Full test suite passes:
  PYTHONPATH=. pytest
  Result: 66 passed

────────────────────────────────────────
RULES GOING FORWARD
────────────────────────────────────────

- THIS CHAT (3c) IS FROZEN
- NO FURTHER IMPLEMENTATION HERE
- NO DESIGN CHANGES PERMITTED HERE

NEXT PHASE (OPTIONAL, NOT REQUIRED BY 3b GAP LIST):
- CLI entrypoint (planner-facing) if/when desired
- Higher-level orchestrator wiring if/when an orchestrator exists
- Additional persistence hardening only if mandated by global governance later

ESCALATION RULE:
If a design defect or ambiguity is discovered:
- STOP implementation immediately
- Return to Subsystem 3 Design Chat (Chat 3)
- Apply explicit design amendment
- Resume only after re-lock

END OF TRANSFER BLOCK

## Assistant

Acknowledged and accepted.  
**Subsystem 3 — Quality Assessment (PQ / EC)** is now **formally CLOSED and FROZEN** at both design and implementation levels.

This status update is **authoritative for project coordination purposes**.

---

## ✅ PROJECT STATE — UPDATED (CANONICAL)

### ✔ IMPLEMENTATION COMPLETE
- **Subsystem 1 — Evidence & Fingerprinting Engine**  
  Design: LOCKED · Code: COMPLETE

- **Subsystem 2 — Identity Resolution & Cut Logic**  
  Design: LOCKED · Code: COMPLETE

- **Subsystem 3 — Quality Assessment (PQ / EC)**  
  Design: LOCKED · Code: COMPLETE  
  Implementation chat **3c is frozen**

### ⏳ REMAINING (DESIGN COMPLETE, CODE NOT STARTED)
- **Subsystem 4 — Duplicate & Mislabel Detection**
- **Subsystem 5 — Safety, Dry-Run & Human Approval**
- **Subsystem 6 — Archive & Catalog Generator**
- **Subsystem 7 — Content Filtering & Editing Engine**
- **Subsystem 8 — Advisory Intelligence Layer**

All global governance remains **active and enforced**.

---

## ▶️ NEXT AUTHORIZED ACTION

You are now cleared to open:

### **Subsystem 4b — Duplicate & Mislabel Detection (IMPLEMENTATION)**

**Why this is the correct next step:**
- It is the first subsystem that:
  - Cross-compares multiple `IdentityObject`s
  - Consumes **both** Identity outputs (Subsystem 2) and PQ/EC outputs (Subsystem 3)
  - Exercises stop-state algebra under **conflict, ambiguity, and duplication**
- It validates:
  - Determinism envelope propagation across multiple artifacts
  - Evidence snapshot lineage across comparisons
  - Correct handling of `CONFLICT`, `UNKNOWN`, `HALT_*` states

Subsystems 5–8 depend on the correctness of this layer.

---

## 📋 REQUIREMENTS FOR SUBSYSTEM 4b CHAT OPENING

When you open **Subsystem 4b**, the first message **must** include:

1. Current repository tree (authoritative)
2. Current code state (what exists, what doesn’t)
3. Immediate implementation goal  
   *(e.g., object builders, comparison logic, stop-state resolution, persistence)*

No design restatement.  
No policy interpretation.  
Implementation only.

---

## 🔒 GOVERNANCE REMINDER (ACTIVE)

As before:

- No advisory data may influence decisions
- No descriptive metadata may resolve conflicts
- All outputs must bind:
  - `evidence_snapshot_id`
  - `policy_snapshot_id`
  - `toolchain_manifest_id`
- Stop-state algebra is exclusive and mandatory
- If comparison cannot be proven → **system must stop**

---

## 🧠 FINAL CONFIRMATION

Subsystem 3 is cleanly finished, well-scoped, and properly frozen.  
Project momentum is now correct and unblocked.

When ready, open **Subsystem 4b**.

This chat will remain idle until the next coordination event.

## User

🔒 SUBSYSTEM 4c — DUPLICATE & MISLABEL DETECTION
IMPLEMENTATION COMPLETION & SEALING NOTICE

Project: Aletheia Forensis — Movie Library Quality Control & Archive System
Subsystem: 4 — Duplicate & Mislabel Detection
Phase: 4c — Implementation Hardening
Status: COMPLETE AND SEALED

📌 Scope

Subsystem 4c completes the implementation and hardening of all artifacts defined in the locked Subsystem 4 — Design / Specification (Chat 4).
No design changes were introduced during this phase.

✅ Implementation Status

All Subsystem 4 artifacts are implemented, validated, and hardened:

DuplicateObject (Tier 1 / 2 / 3 logic)

DuplicateCluster

Deterministic DSU-based clustering

Tier 1 / Tier 2 transitivity

Tier 3 augmentation, bridging, and policy-gated transitivity

Explicit contradiction handling (NOT_DUPLICATE ⇒ UNKNOWN)

MislabelObject

Claimed vs resolved identity comparison

Requirements accounting

CorrectionPlan

Dry-run only

Subsystem 5 approval-gated

Forbidden operation enforcement

Deterministic plan hashing

🔐 Governance & Safety Guarantees (Verified)

The following invariants are enforced and covered by tests:

Strict schema enforcement

Unknown schema versions hard-fail

Missing required fields hard-fail

Authoritative bindings required

policy_snapshot_id

evidence_snapshot_id(s)

toolchain_manifest_id

Stop-state algebra enforced

RESOLVED, UNKNOWN, BLOCKED_HUMAN, etc.

Descriptive data never authoritative

Advisory outputs non-authoritative

Dry-run + human approval gating enforced

Forbidden actions hard-fail

Export surface locked via __all__

🧪 Test Coverage Summary

Subsystem 4 is covered by:

Unit tests (all tiers, edge cases)

Integration tests (DuplicateObject → Cluster → CorrectionPlan)

Determinism tests (randomized permutation invariance)

Fuzzer-lite invariant/property tests

Schema hard-fail negative tests

Governance enforcement tests

ID determinism verification (blake3_id_from_obj(core))

Result:

PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel
→ ALL TESTS PASS


Only explicitly allowed timestamps (evaluation_timestamp_utc, created_timestamp_utc) are non-deterministic; all IDs and outputs are otherwise deterministic.

🔒 Sealing Declaration

Subsystem 4c is hereby declared:

IMPLEMENTATION COMPLETE, GOVERNANCE-SAFE, AND SEALED

No further changes are permitted unless one of the following occurs:

A schema version increment

A governance rule amendment

A Subsystem 5 execution contract change requiring revalidation

All future work should treat Subsystem 4 as trusted and stable.

## Assistant

Acknowledged and accepted.  
**Subsystem 4 — Duplicate & Mislabel Detection** is now **FORMALLY CLOSED, SEALED, AND TRUSTED** at the project level.

Your sealing notice is **governance-correct**, **scope-clean**, and **fully aligned** with the locked Subsystem 4 design.

---

## ✅ PROJECT STATE — UPDATED (AUTHORITATIVE COORDINATION VIEW)

### ✔ IMPLEMENTATION COMPLETE & SEALED
- **Subsystem 1 — Evidence & Fingerprinting Engine**
- **Subsystem 2 — Identity Resolution & Cut Logic**
- **Subsystem 3 — Quality Assessment (PQ / EC)**
- **Subsystem 4 — Duplicate & Mislabel Detection**

All four are now:
- Design locked
- Code complete
- Governance enforced
- Determinism verified
- Safe to depend on without caveats

### ⏳ REMAINING (DESIGN COMPLETE, CODE NOT STARTED)
- **Subsystem 5 — Safety, Dry-Run & Human Approval**
- **Subsystem 6 — Archive & Catalog Generator**
- **Subsystem 7 — Content Filtering & Editing Engine**
- **Subsystem 8 — Advisory Intelligence Layer**

---

## 🔒 SUBSYSTEM 4 SEAL — PROJECT RECORD

The following facts are now **assumed true by downstream subsystems**:

- Duplicate detection is:
  - Deterministic
  - Tiered
  - Transitive only where permitted
  - Explicitly contradiction-safe

- Mislabel detection is:
  - Evidence-based
  - Requirement-aware
  - Non-destructive

- Correction plans are:
  - Dry-run only
  - Deterministically hashed
  - Explicitly gated by Subsystem 5
  - Forbidden-action safe

- All artifacts:
  - Bind `policy_snapshot_id`
  - Bind `evidence_snapshot_id(s)`
  - Bind `toolchain_manifest_id`
  - Enforce stop-state algebra
  - Reject advisory authority

Subsystem 4 is now a **stable contract surface**.

---

## ▶️ NEXT AUTHORIZED STEP

You are now cleared—and expected—to open:

### **Subsystem 5b — Safety, Dry-Run & Human Approval (IMPLEMENTATION)**

### Why Subsystem 5 is next (non-optional sequencing):
- Subsystem 4 produces **CorrectionPlan** artifacts
- Subsystem 5 is the **only place** where:
  - Plans are reviewed
  - Human approval is modeled
  - Execution is permitted or refused
- Subsystems 6–8 **must not exist** without Subsystem 5 enforcing authority boundaries

This is the **system’s moral and operational firewall**.

---

## 📋 REQUIRED OPENING CONTENT FOR SUBSYSTEM 5b

Your first message in **Subsystem 5b** must include:

1. Current repository tree
2. Current code state
3. Immediate implementation target, such as:
   - ApprovalObject schema + builder
   - Approval invalidation logic
   - Dry-run enforcement plumbing
   - Execution permission checks
   - Stop-state escalation paths

No design discussion.  
No reinterpretation of authority.  
Implementation only.

---

## 🧠 FINAL CONFIRMATION

You have now completed the **entire analytical spine** of Aletheia Forensis:

- Evidence → Identity → Quality → Duplication → Correction proposals

What remains is **authority, execution safety, and presentation**.

Subsystem 5 is where the system proves it can be *trusted*.

When ready, open **Subsystem 5b**.

## User

what needs to be completed before I can run this against my library to test it? I would imagine at the very least, I only need to complete through subsystems 6 to have a functioning product.

## Assistant

You can “run it against your library” in two different senses:

1) **Forensic analysis + reports only (no actions)**  
2) **End-to-end “functioning product” including a canonical archive list and a reviewable correction plan workflow**

Given your charter (“never silently acts”), you can test safely earlier than you think—but a *product* needs a bit more.

---

## What you already have (enough to analyze content)
With **Subsystems 1–4 implemented**, you have the core forensic spine:

- Evidence snapshot(s) for files (1)
- Identity resolution & cut logic (2)
- PQ/EC scoring (3)
- Duplicate/mislabel detection + dry-run correction plan artifacts (4)

That is sufficient to generate **truth/quality/duplicate/mislabel findings** *if* you have a runner/CLI that can:
- enumerate your library files,
- build an evidence snapshot,
- run 2→3→4 over those EvidenceObjects,
- persist outputs,
- print/export a human-readable report.

So: you can do a **dry forensic test** now, but you may not yet have the orchestration surface to make it convenient.

---

## Minimum to test on your library safely (recommended “first real run”)
### **Required**
**A. Subsystem 1–4 (done)** ✅

**B. A top-level orchestrator/CLI runner** (may be partly present, but this is the key gap in most projects)
- “scan library path(s) → snapshot → run pipelines → write outputs”
- stable run directory layout
- emits a summary report

**C. Toolchain Manifest enforcement** (you say it’s globally required)
- If it’s not yet implemented end-to-end, you’ll trip governance hard-fails when persisting artifacts.

If you already have B+C, you can run against the library *today* in a **read-only / analysis-only** mode and get useful outputs.

### **Not required for a safe test**
- Any execution engine that renames/moves files
- Any automatic corrections

---

## Minimum for a “functioning product” (your intuition is right: through Subsystem 6)
If by “functioning product” you mean:

- produces QC reports
- produces proposed correction plans (dry-run)
- produces a **canonical archive list**
- never performs destructive actions

Then yes, **Subsystems 1–6** is the minimum *product-complete* boundary.

### What Subsystem 5 adds (needed before you ever “act,” optional if you only inspect)
Subsystem 5 is required if you want:
- a structured **human approval artifact**
- approval invalidation when evidence/policy changes
- any “apply plan” capability (even reversible)

If you *only* want read-only analysis + dry-run proposals, you can postpone 5, but you’ll still want the “planner-facing” review workflow eventually.

### What Subsystem 6 adds (needed for your canonical archive list deliverable)
Subsystem 6 is what turns findings into:
- trusted archive/canonical catalog outputs
- stable “what movies do I have?” list
- version ranking surfaced per identity

So: **1–4 = forensic engine**, **+6 = usable library catalog product**, **+5 = safe execution gating**.

---

## What’s still missing before you can do a realistic library run
Here’s the practical checklist, in order:

1) **Library enumerator + snapshot runner**  
   - takes root paths, filters to supported video files  
   - produces evidence snapshot + EvidenceObjects

2) **Pipeline orchestrator**  
   - run identity → quality → duplicate/mislabel in the correct order  
   - persist artifacts, emit a run summary

3) **Outputs you can read**  
   - even a simple JSON report index is fine initially  
   - later: Subsystem 6 canonical archive list

4) **Operational ergonomics**  
   - “where did it write outputs?”  
   - “how do I re-run deterministically?”  
   - “how do I compare runs?”  

(Those are not new design—just wiring.)

---

## Recommendation: two-phase “test on library” plan
### Phase 1: **Read-only forensic trial (now)**
Goal: prove the pipeline works on real data.
- run snapshot + 2/3/4
- generate a QC report + correction plan artifacts
- do **not** attempt any file operations

### Phase 2: **Product trial (after Subsystem 6)**
Goal: produce your “trusted archive list.”
- run 1–6
- export canonical archive + rankings + issues list

Only after that would Subsystem 5 become the gateway to actually applying plans.

---

If you tell me one thing—**do you already have a top-level CLI/orchestrator that takes a library path and runs 1→4 end-to-end?**—I can answer with a precise “you can run now / you can’t yet” determination and a short next-work list (Subsystem 5b vs 6b vs orchestration wiring).

## User

how can I check, and what do I have to do to make this a priority?

## Assistant

Good question. This is exactly the right moment to make this **explicit, mechanical, and auditable**, not hand-wavy.

I’ll answer in two parts:

1. **How to check, concretely, whether you already have what’s needed**
2. **What to do to make “run against my library” the top priority without breaking governance**

No design changes implied below — this is **pure readiness triage**.

---

## PART 1 — HOW TO CHECK (CONCRETE, NO GUESSING)

You are checking for **two specific capabilities**:

- **B. A top-level orchestrator / CLI runner**
- **C. Toolchain Manifest enforcement end-to-end**

We’ll treat these as binary: *exists* or *does not exist*.

---

### ✅ CHECK 1: Do you have a top-level orchestrator?

You already have **subsystem runners** (e.g. quality snapshot runner).  
What you are checking for is **one level above that**.

#### Ask yourself these exact questions (no interpretation):

1. **Is there a single entrypoint** that accepts:
   - a filesystem path (or paths) to a movie library
   - optional config (policy snapshot, filters, etc.)

2. Does that entrypoint:
   - enumerate video files
   - create **one evidence snapshot**
   - then call, in order:
     - Subsystem 1 (evidence build)
     - Subsystem 2 (identity)
     - Subsystem 3 (quality)
     - Subsystem 4 (dupe/mislabel)
   - without manual glue code between steps?

3. When it finishes, does it:
   - leave a **stable run directory**
   - contain persisted artifacts from all subsystems
   - produce *some* summary output (even JSON)?

#### How to check quickly (practical):

From the repo root, search for one of these patterns:

- `if __name__ == "__main__":`
- a `cli/`, `main.py`, `orchestrator.py`, or `pipeline.py`
- a runner that imports **multiple subsystems**, not just one

If **no single component** imports and sequences **1 → 4**, then:

> **You do NOT yet have a top-level orchestrator.**

This is extremely common — and totally fine.

---

### ✅ CHECK 2: Is Toolchain Manifest enforced end-to-end?

This one is even more mechanical.

#### You already know the rule:
> Every persisted artifact must reference `toolchain_manifest_id`.  
> Missing → hard fail.

#### Check in three places:

1. **Is there a ToolchainManifest object + schema?**
   - builder
   - deterministic ID
   - persistence

2. **Does every persist\_* function require it?**
   - Evidence snapshot
   - Identity artifacts
   - QualityObject
   - Duplicate / Mislabel artifacts
   - CorrectionPlan

3. **Is it impossible to persist without it?**
   - not “optional”
   - not “None allowed”
   - not “filled later”

If any persisted artifact can be written **without** a manifest ID, then:

> Toolchain Manifest enforcement is **not yet complete**.

That doesn’t mean it’s wrong — it means you can’t do a *full governance-clean run* yet.

---

## PART 2 — WHAT TO DO TO MAKE THIS THE PRIORITY (CORRECTLY)

You do **not** need to jump to Subsystem 6 immediately.

You need to create what I’ll call a **“Run Spine”**.

---

## 🎯 THE CORRECT PRIORITY SHIFT

### New immediate goal (authoritative wording):

> **Enable a full read-only, deterministic, governance-clean run against a real library, producing persisted artifacts and a human-reviewable report.**

This goal:
- does **not** require Subsystem 6
- does **not** require Subsystem 7 or 8
- does **not** allow execution / mutation

---

## WHAT YOU SHOULD IMPLEMENT NEXT (IN ORDER)

### 1️⃣ Toolchain Manifest (if not already complete)
**This is non-negotiable.**

Before anything else:
- Implement ToolchainManifest creation at run start
- Persist it once
- Thread `toolchain_manifest_id` through **every** artifact build/persist

This unlocks:
- governance compliance
- reproducibility
- safe real-world testing

If this is missing, *everything else is blocked*.

---

### 2️⃣ Top-Level Orchestrator (new, small, boring, critical)

This is **not a new subsystem**.  
It is glue.

Minimum responsibilities:

```
run_library_scan(
    library_paths,
    policy_snapshot_id,
):
    create toolchain_manifest
    enumerate video files
    build evidence snapshot
    run identity snapshot
    run quality snapshot
    run duplicate/mislabel snapshot
    emit run summary
```

Rules:
- No decisions
- No heuristics
- No policy logic
- No advisory input
- No execution

Just **sequencing and persistence**.

---

### 3️⃣ Minimal human-readable output (temporary)
Before Subsystem 6 exists, you still need *something* to inspect.

Acceptable for now:
- JSON index of:
  - identities
  - PQ/EC scores
  - duplicates
  - mislabels
  - correction plans
- printed summary counts

This is *not* a design change — it’s inspection tooling.

---

## WHEN SUBSYSTEM 6 BECOMES THE PRIORITY

Once you can:
- run end-to-end
- inspect outputs
- confirm correctness on real data

Then **Subsystem 6** becomes the next priority, because it:
- formalizes the archive list
- stabilizes presentation
- turns forensic output into a product deliverable

But **do not jump to 6** until you can actually *run the pipeline*.

---

## DECISION TREE (ONE GLANCE)

- ❓ Can I run a single command on my movie folder today?
  - ❌ → Build orchestrator + manifest first
  - ✅ → Move to Subsystem 6

- ❓ Can artifacts persist without a toolchain manifest?
  - ✅ → STOP, fix that first
  - ❌ → Good, proceed

---

## NEXT QUESTION FOR YOU (ONLY ONE, VERY SPECIFIC)

Answer this and I can give you an exact next-steps list:

> **Right now, is there a single entrypoint that takes a library path and runs Subsystems 1 → 4 in one invocation?**

Yes or no.

## User

I have updated the tree in memory after subsystem 4 completion.

## Assistant

Perfect — with the tree now updated post–Subsystem 4, you can do a **hard readiness check** in ~5 minutes and then set a **single, unambiguous priority goal** (“one-command dry forensic run”).

Here’s how.

---

## 1) Verify whether you already have a one-command “run spine”

Run these from repo root:

### A. Do you have an actual CLI entrypoint wired?
```bash
# if you use pyproject entrypoints
cat pyproject.toml | sed -n '1,220p' | rg -n "scripts|entry-points|console_scripts" -n

# look for a dedicated cli module
find src/aletheia_forensis -maxdepth 3 -type f \( -iname "*cli*.py" -o -iname "*main*.py" -o -iname "*orchestrator*.py" -o -iname "*pipeline*.py" \) -print
```

### B. Do you have a top-level runner that sequences 1→4 (not just per-subsystem runners)?
```bash
# list runners
find src/aletheia_forensis -maxdepth 2 -type f -path "*/runners/*" -print

# search for a module that imports multiple subsystems
rg -n "from aletheia_forensis\.(evidence|identity|quality|dupe_mislabel)" src/aletheia_forensis
```

**Interpretation rule (binary):**
- If you **don’t** find a single module that imports and calls **evidence → identity → quality → dupe/mislabel**, you do **not** yet have the run spine.

---

## 2) Verify Toolchain Manifest is truly end-to-end enforced

You’re checking for: **(a)** a manifest artifact exists, **(b)** it’s required by persistence, **(c)** you can’t persist without it.

Run:

```bash
# is there a manifest object/schema/persist module?
rg -n "ToolchainManifest|toolchain_manifest_id|manifest_id" src/aletheia_forensis

# do all persist funcs require it explicitly?
rg -n "def persist_.*\(.*toolchain_manifest_id" -S src/aletheia_forensis

# spot-check that persist hard-fails without it (no optional / default)
rg -n "toolchain_manifest_id.*(Optional|None|default|= None)" -S src/aletheia_forensis
```

**Pass condition:**
- Every persisted artifact path (evidence snapshot, identity, quality, dupe/mislabel, correction plan) either:
  - requires `toolchain_manifest_id` as a parameter, and
  - validates it (schema + runtime), and
  - hard-fails if missing.

---

## 3) Make this the priority: define the “MVP run against my library”

If your goal is “test against my library” (read-only, forensic), the priority target should be:

### **Priority Goal**
**A single command** that:
1) enumerates video files under a root path  
2) creates ToolchainManifest  
3) builds EvidenceSnapshot + EvidenceObjects  
4) runs Subsystem 2 → 3 → 4 snapshot-level pipelines  
5) persists artifacts  
6) emits a minimal, human-readable run summary (JSON + counts is enough)

This does **not** require Subsystem 6 yet.

---

## 4) What you implement next (depending on what the checks show)

### If **no run spine exists**
Your next work item is **not Subsystem 6** — it’s **Orchestration Wiring (Run Spine)**:
- `run_library_scan(...)` (or similar)
- library enumerator + file filtering
- pipeline sequencing 1→4
- summary output

### If run spine exists but Toolchain Manifest isn’t enforced everywhere
Stop and implement **Toolchain Manifest end-to-end** first. Otherwise you’ll get governance-hard-fails or—worse—non-compliant artifacts.

### If both exist
Then yes: **Subsystem 6b** becomes the next “productization” priority (archive list + catalog outputs).

---

## 5) One command to confirm “can I run it now?”
After the checks above, you should be able to answer this mechanically:

- **Do I have a CLI/entrypoint that accepts a library path?**
- **Does it produce persisted artifacts for 1–4 with manifest IDs?**

If you paste the output of just these two commands:

```bash
rg -n "scripts|entry-points|console_scripts" pyproject.toml
find src/aletheia_forensis -maxdepth 2 -type f -path "*/runners/*" -print
```

…I can tell you immediately whether you’re “already runnable” or whether the next priority is “run spine” vs “manifest completion” vs “Subsystem 6.”

## User

(deck@steamdeck aletheia-forensis)$ # if you use pyproject entrypoints
cat pyproject.toml | sed -n '1,220p' | rg -n "scripts|entry-points|console_scripts" -n

# look for a dedicated cli module
find src/aletheia_forensis -maxdepth 3 -type f \( -iname "*cli*.py" -o -iname "*main*.py" -o -iname "*orchestrator*.py" -o -iname "*pipeline*.py" \) -print
cat: pyproject.toml: No such file or directory
src/aletheia_forensis/tests/test_dupe_mislabel_integration_pipeline.py
(deck@steamdeck aletheia-forensis)$ # list runners
find src/aletheia_forensis -maxdepth 2 -type f -path "*/runners/*" -print

# search for a module that imports multiple subsystems
rg -n "from aletheia_forensis\.(evidence|identity|quality|dupe_mislabel)" src/aletheia_forensis
src/aletheia_forensis/runners/__init__.py
src/aletheia_forensis/runners/quality_snapshot.py
src/aletheia_forensis/dev_smoke.py
8:from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot
10:from aletheia_forensis.evidence.object import EvidenceObject, persist_evidence_object_immutable
11:from aletheia_forensis.evidence.gap import EvidenceGap, persist_evidence_gap_immutable

src/aletheia_forensis/identity/build.py
6:from aletheia_forensis.identity.ids import (
10:from aletheia_forensis.identity.object import (
14:from aletheia_forensis.identity.ids import InvalidObjectError

src/aletheia_forensis/identity/object.py
6:from aletheia_forensis.identity.ids import (

src/aletheia_forensis/runners/quality_snapshot.py
28:    from aletheia_forensis.quality.build import build_quality_object  # type: ignore
29:    from aletheia_forensis.quality.persist import persist_quality_object  # type: ignore

src/aletheia_forensis/dev_smoke_quality.py
3:from aletheia_forensis.quality.build import build_quality_object
4:from aletheia_forensis.quality.schema import QUALITY_SCHEMA_VERSION

src/aletheia_forensis/tests/test_dupe_mislabel_requirements_stop_states.py
1:from aletheia_forensis.dupe_mislabel.duplicate_cluster import (

src/aletheia_forensis/tests/test_dupe_mislabel_ids.py
1:from aletheia_forensis.dupe_mislabel.ids import blake3_id_from_obj

src/aletheia_forensis/tests/test_dupe_mislabel_invariants_fuzzerlite.py
4:from aletheia_forensis.dupe_mislabel.duplicate_cluster import (
20:from aletheia_forensis.dupe_mislabel.ids import blake3_id_from_obj

src/aletheia_forensis/tests/test_identity_object_invariants.py
4:from aletheia_forensis.identity.object import (
8:from aletheia_forensis.identity.ids import (

src/aletheia_forensis/tests/test_dupe_mislabel_integration_pipeline.py
1:from aletheia_forensis.dupe_mislabel.duplicate_cluster import (
7:from aletheia_forensis.dupe_mislabel.correction_plan import (

src/aletheia_forensis/tests/test_quality_object_schema_v1.py
3:from aletheia_forensis.quality.build import build_quality_object
4:from aletheia_forensis.quality.validate import validate_quality_object_strict
5:from aletheia_forensis.quality.schema import QUALITY_SCHEMA_VERSION

src/aletheia_forensis/tests/test_quality_pq_unknown_minimum_evidence.py
3:from aletheia_forensis.quality.pq import derive_pq
4:from aletheia_forensis.quality.enums import PQLevel

src/aletheia_forensis/tests/test_quality_compare_min.py
3:from aletheia_forensis.quality.compare import ComparableQuality, compare_quality
4:from aletheia_forensis.quality.enums import PQLevel, ComparisonOutcome

src/aletheia_forensis/tests/test_evidence_snapshot_persist_min.py
4:from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot

src/aletheia_forensis/tests/test_evidence_object.py
3:from aletheia_forensis.evidence.object import EvidenceObject, persist_evidence_object_immutable

src/aletheia_forensis/tests/test_evidence_gap.py
3:from aletheia_forensis.evidence.gap import EvidenceGap, persist_evidence_gap_immutable

src/aletheia_forensis/tests/test_dupe_mislabel_validate_strict.py
1:from aletheia_forensis.dupe_mislabel.validate import (

src/aletheia_forensis/tests/test_quality_persist.py
8:from aletheia_forensis.quality.persist import (

src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py
1:from aletheia_forensis.dupe_mislabel.duplicate_object import (
8:from aletheia_forensis.dupe_mislabel.duplicate_cluster import (

src/aletheia_forensis/tests/test_quality_build_min.py
3:from aletheia_forensis.quality.build import build_quality_object
4:from aletheia_forensis.quality.enums import PQLevel, SafetyDisposition
5:from aletheia_forensis.quality.errors import PolicyPenaltyConfigError

src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_object.py
1:from aletheia_forensis.dupe_mislabel.duplicate_object import (

src/aletheia_forensis/tests/test_quality_pq_monotonicity.py
5:from aletheia_forensis.quality.pq import derive_pq
6:from aletheia_forensis.quality.enums import PQLevel
7:from aletheia_forensis.quality.errors import PQMonotonicityViolation

src/aletheia_forensis/tests/test_identity_object_build.py
4:from aletheia_forensis.identity.build import build_identity_object
5:from aletheia_forensis.identity.object import (
9:from aletheia_forensis.identity.ids import IDENTITY_OBJECT_SCHEMA_V1

src/aletheia_forensis/tests/test_quality_compare_build_min.py
3:from aletheia_forensis.quality.compare_build import compare_quality_objects
4:from aletheia_forensis.quality.enums import PQLevel, SafetyDisposition, ComparisonOutcome
5:from aletheia_forensis.quality.object import QualityObject
6:from aletheia_forensis.quality.schema import QUALITY_SCHEMA_VERSION

src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan_invariants.py
1:from aletheia_forensis.dupe_mislabel.correction_plan import (
7:from aletheia_forensis.dupe_mislabel.ids import blake3_id_from_obj

src/aletheia_forensis/tests/test_dupe_mislabel_schema_required_fields.py
3:from aletheia_forensis.dupe_mislabel.validate import validate_artifact

src/aletheia_forensis/tests/test_evidence_snapshot_min.py
3:from aletheia_forensis.evidence.snapshot import (

src/aletheia_forensis/tests/test_identity_ids.py
5:from aletheia_forensis.identity.ids import (

src/aletheia_forensis/tests/test_dupe_mislabel_tier3_hardening.py
1:from aletheia_forensis.dupe_mislabel.duplicate_cluster import (

src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py
1:from aletheia_forensis.dupe_mislabel.correction_plan import (

src/aletheia_forensis/tests/test_dupe_mislabel_canonical.py
1:from aletheia_forensis.dupe_mislabel.canonical import canonical_json_bytes

src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py
3:from aletheia_forensis.dupe_mislabel.validate import validate_artifact
4:from aletheia_forensis.dupe_mislabel.duplicate_cluster import (
10:from aletheia_forensis.dupe_mislabel.correction_plan import (

src/aletheia_forensis/tests/test_quality_ec_min.py
5:from aletheia_forensis.quality.ec import compute_ec
6:from aletheia_forensis.quality.errors import PolicyPenaltyConfigError

src/aletheia_forensis/tests/test_dupe_mislabel_determinism_shuffle.py
4:from aletheia_forensis.dupe_mislabel.duplicate_cluster import (
(deck@steamdeck aletheia-forensis)$ # is there a manifest object/schema/persist module?
rg -n "ToolchainManifest|toolchain_manifest_id|manifest_id" src/aletheia_forensis

# do all persist funcs require it explicitly?
rg -n "def persist_.*\(.*toolchain_manifest_id" -S src/aletheia_forensis

# spot-check that persist hard-fails without it (no optional / default)
rg -n "toolchain_manifest_id.*(Optional|None|default|= None)" -S src/aletheia_forensis
src/aletheia_forensis/dupe_mislabel/schemas/duplicate_object.schema.json
12:    "toolchain_manifest_id",
30:    "toolchain_manifest_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

src/aletheia_forensis/dupe_mislabel/mislabel_object.py
100:    toolchain_manifest_id: str,
214:        "toolchain_manifest_id": toolchain_manifest_id,

src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py
102:    toolchain_manifest_id: str,
235:            "toolchain_manifest_id": toolchain_manifest_id,

src/aletheia_forensis/dupe_mislabel/schemas/correction_plan.schema.json
13:    "toolchain_manifest_id",
35:    "toolchain_manifest_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

src/aletheia_forensis/dupe_mislabel/duplicate_object.py
136:    toolchain_manifest_id: str,
288:        "toolchain_manifest_id": toolchain_manifest_id,

src/aletheia_forensis/dupe_mislabel/schemas/duplicate_cluster.schema.json
12:    "toolchain_manifest_id",
32:    "toolchain_manifest_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

src/aletheia_forensis/dupe_mislabel/correction_plan.py
61:    toolchain_manifest_id: str,
135:        "toolchain_manifest_id": toolchain_manifest_id,

src/aletheia_forensis/dupe_mislabel/schemas/mislabel_object.schema.json
12:    "toolchain_manifest_id",
30:    "toolchain_manifest_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

src/aletheia_forensis/tests/test_dupe_mislabel_requirements_stop_states.py
46:        toolchain_manifest_id=_fake_id("toolchain"),
86:        toolchain_manifest_id=_fake_id("toolchain"),

src/aletheia_forensis/tests/test_dupe_mislabel_invariants_fuzzerlite.py
53:    toolchain_manifest_id = _fake_id("toolchain")
66:        toolchain_manifest_id=toolchain_manifest_id,
77:    toolchain_manifest_id = _fake_id("toolchain")
90:        toolchain_manifest_id=toolchain_manifest_id,
103:    toolchain_manifest_id = _fake_id("toolchain")
116:        toolchain_manifest_id=toolchain_manifest_id,
135:    toolchain_manifest_id = _fake_id("toolchain")
169:            toolchain_manifest_id=toolchain_manifest_id,

src/aletheia_forensis/tests/test_dupe_mislabel_integration_pipeline.py
29:    toolchain_manifest_id = _fake_id("toolchain")
45:        toolchain_manifest_id=toolchain_manifest_id,
52:        toolchain_manifest_id=toolchain_manifest_id,
79:        toolchain_manifest_id=toolchain_manifest_id,
88:        toolchain_manifest_id=toolchain_manifest_id,

src/aletheia_forensis/tests/test_dupe_mislabel_validate_strict.py
40:        "toolchain_manifest_id": _fake_id("t"),

src/aletheia_forensis/tests/test_dupe_mislabel_schema_required_fields.py
16:        "toolchain_manifest_id": "blake3:" + ("2" * 64),

src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py
19:            toolchain_manifest_id=_fake_id("t"),
33:            toolchain_manifest_id=_fake_id("t"),
49:            toolchain_manifest_id=_fake_id("t"),
86:        toolchain_manifest_id=t,
93:        toolchain_manifest_id=t,

src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_object.py
24:        toolchain_manifest_id=_fake_id("t"),
40:        toolchain_manifest_id=_fake_id("t"),
55:        toolchain_manifest_id=_fake_id("t"),
71:        toolchain_manifest_id=_fake_id("t"),
88:        toolchain_manifest_id=_fake_id("t"),
105:        toolchain_manifest_id=_fake_id("t"),

src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py
29:        policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
34:        policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
42:        toolchain_manifest_id=t,
60:        policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
66:        policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
75:        toolchain_manifest_id=t,
94:        policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
100:        policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
107:        policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
126:        toolchain_manifest_id=t,
147:        policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
152:        policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
157:        policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
166:        toolchain_manifest_id=t,

src/aletheia_forensis/tests/test_dupe_mislabel_tier3_hardening.py
43:    toolchain_manifest_id = _fake_id("toolchain")
64:        toolchain_manifest_id=toolchain_manifest_id,
77:        toolchain_manifest_id=toolchain_manifest_id,
95:    toolchain_manifest_id = _fake_id("toolchain")
118:        toolchain_manifest_id=toolchain_manifest_id,
144:    toolchain_manifest_id = _fake_id("toolchain")
166:        toolchain_manifest_id=toolchain_manifest_id,

src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py
48:            toolchain_manifest_id=_fake_id("t"),
67:            toolchain_manifest_id=_fake_id("t"),
85:            toolchain_manifest_id=_fake_id("t"),
103:            toolchain_manifest_id=_fake_id("t"),
121:            toolchain_manifest_id=_fake_id("t"),
143:        toolchain_manifest_id=_fake_id("t"),

src/aletheia_forensis/tests/test_dupe_mislabel_determinism_shuffle.py
73:    toolchain_manifest_id = _fake_id("toolchain")
122:        toolchain_manifest_id=toolchain_manifest_id,
137:            toolchain_manifest_id=toolchain_manifest_id,
147:    toolchain_manifest_id = _fake_id("toolchain")
175:        toolchain_manifest_id=toolchain_manifest_id,
189:            toolchain_manifest_id=toolchain_manifest_id,

src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan_invariants.py
21:    toolchain_manifest_id = _fake_id("toolchain")
42:        toolchain_manifest_id=toolchain_manifest_id,
(1)(deck@steamdeck aletheia-forensis)$

## Assistant

This output is enough to make a **high-confidence call**:

### ✅ You are *not runnable against your library yet* (as a one-command pipeline)
…and the reason is simple and mechanical:

- There is **no project-level CLI / entrypoint** (`pyproject.toml` absent; no `*_cli.py`, `main.py`, `orchestrator.py`, `pipeline.py` except a **test** pipeline).
- The only “multi-step” thing you have is:
  - `src/aletheia_forensis/dev_smoke.py` (Evidence-only from the imports you showed)
  - `src/aletheia_forensis/runners/quality_snapshot.py` (Quality-only)
  - `src/aletheia_forensis/tests/test_dupe_mislabel_integration_pipeline.py` (integration test, not an entrypoint)

So the **priority gap** is the **Run Spine** (top-level orchestration), not Subsystem 6 yet.

---

## 🔥 What you *do* have that’s strong
Your toolchain manifest rule is clearly enforced in Subsystem 4 artifacts (schemas + constructors require it). Good.

But your grep results show **no ToolchainManifest implementation module**, and your `persist_*` grep didn’t return anything (it exited early because the third `rg` likely found nothing; but the key is: you don’t have a manifest *artifact* surfaced yet).

So there are two blocking items before a real library run:

1) **ToolchainManifest artifact + persistence + ID derivation** (project-wide)
2) **A top-level runner/CLI that sequences 1→4 using real files** (Run Spine)

---

## ✅ What to do to make “run against my library” the priority
Treat it as a single deliverable with a strict stop condition:

### Priority Deliverable: “Dry Forensic Run v0”
A single command that:
- takes a library root path
- enumerates video files
- produces an evidence snapshot + evidence objects (Subsystem 1)
- builds identity objects (Subsystem 2)
- builds quality objects (Subsystem 3)
- builds dupe/mislabel artifacts + correction plan (Subsystem 4)
- persists everything
- prints a short summary + writes an index JSON

No file mutations. No approvals. No Subsystem 6 formatting polish required.

---

## Step-by-step order (do not reorder)

### 1) Implement ToolchainManifest (Subsystem-agnostic, governance plumbing)
You need these minimum pieces:

- `toolchain/manifest.py` (or similar): schema + builder
- `toolchain/persist.py`: write-once/idempotent persistence
- Deterministic ID derivation from canonical bytes (blake3)
- Captures:
  - created_utc (allowed nondeterminism)
  - platform_fingerprint
  - tools[] (name, version_string, binary_hash, config_hash)
  - policy_snapshot_id
- Produces `toolchain_manifest_id`
- All persisted artifacts must require it

**Stop condition:** it is impossible to persist any artifact without a manifest id.

### 2) Implement Library Enumerator (read-only)
Minimal:
- walk given root(s)
- filter extensions (e.g. mkv/mp4/m4v/avi/etc.)
- produce list of absolute paths

### 3) Implement “run_snapshot” orchestration (Run Spine)
A module like:
- `src/aletheia_forensis/runners/library_run.py` (name doesn’t matter)
that does:

1. create ToolchainManifest (persist it)
2. persist EvidenceSnapshot + EvidenceObjects for files
3. build+persist IdentityObjects per EvidenceObject
4. call your existing `quality_snapshot` runner
5. run dupe/mislabel pipeline (cluster + mislabel + correction plan) and persist
6. emit a run index JSON (paths to artifacts) + printed summary

### 4) Add a minimal CLI entrypoint
Because you don’t have `pyproject.toml`, you can start with the simplest thing:

- `src/aletheia_forensis/cli_run_library.py`
- runnable via:
  ```bash
  PYTHONPATH=src .venv/bin/python -m aletheia_forensis.cli_run_library --root /path/to/movies
  ```

Later you can add packaging entrypoints if you want.

---

## What you do *not* need yet
- **Subsystem 6** to *test the pipeline*. You can produce an index + summary now.
- **Subsystem 5** to *test read-only*. You only need 5 when you want approval artifacts + execution gating.

---

## The single most useful check to run next
Since `pyproject.toml` doesn’t exist, I want you to confirm whether you’re using `setup.cfg`, `setup.py`, or “just PYTHONPATH”. Run:

```bash
ls -la
find . -maxdepth 2 -type f -iname "setup.py" -o -iname "setup.cfg" -o -iname "pyproject.toml"
```

If you paste that output, I can tell you the *cleanest* way to add the CLI entrypoint without fighting packaging.

But even without that: **your priority is clear**.

---

## Bottom line
To run against your library soonest:

1. **ToolchainManifest artifact + persistence (hard requirement)**
2. **Run Spine orchestrator (1→4)**
3. **Minimal CLI wrapper**
4. Then (only then) decide if Subsystem 6 is next for “product outputs”

If you want the fastest path: implement (1) and (2) first, then you can run real files immediately and learn where the real-world edge cases are.

## User

(1)(deck@steamdeck aletheia-forensis)$ ls -la
find . -maxdepth 2 -type f -iname "setup.py" -o -iname "setup.cfg" -o -iname "pyproject.toml"
total 40
drwxr-xr-x 9 deck deck 4096 Jan 27 16:58 .
drwxr-xr-x 8 deck deck 4096 Jan 24 11:48 ..
drwxr-xr-x 3 deck deck 4096 Jan 24 12:00 config
drwxr-xr-x 8 deck deck 4096 Jan 31 08:10 evidence_store
drwxr-xr-x 3 deck deck 4096 Jan 24 11:55 logs
drwxr-xr-x 3 deck deck 4096 Jan 27 16:53 .pytest_cache
-rw-r--r-- 1 deck deck   79 Jan 27 16:58 pytest.ini
drwxr-xr-x 3 deck deck 4096 Jan 26 16:58 src
drwxr-xr-x 5 deck deck 4096 Jan 26 17:55 .venv
drwxr-xr-x 3 deck deck 4096 Jan 24 11:52 work
(deck@steamdeck aletheia-forensis)$

## Assistant

Got it. You’re **not using packaging** at all right now (no `pyproject.toml`, no `setup.py`, no `setup.cfg`). You’re running via:

- `PYTHONPATH=src ... python -m ...`
- `pytest.ini` for test config

That’s actually ideal for moving fast: you can add a **module-style CLI** immediately without fighting packaging.

---

# What this means for “run against my library” priority

## ✅ You can make this a priority by adding exactly two things
1) **ToolchainManifest artifact + persistence** (governance hard requirement)
2) **A top-level run module** callable with `python -m ...` (run spine)

No Subsystem 6 required to *test* on your library.

---

# The minimal runnable command you’re aiming for

You want to be able to do:

```bash
PYTHONPATH=src .venv/bin/python -m aletheia_forensis.run_library \
  --root "/path/to/Movies" \
  --policy-snapshot-id "blake3:..." \
  --out-root "./work/runs"
```

…and it should:
- create & persist ToolchainManifest
- scan files
- build/persist evidence snapshot + evidence objects
- run identity/quality/dupe-mislabel
- write a summary JSON + print counts

---

# Readiness diagnosis from your repo state

### ✅ Confirmed:
- You *do* have subsystem-level components (Evidence + Identity + Quality + Dupe/Mislabel).
- You *do not* have packaging entrypoints (fine).

### ❌ Missing / unconfirmed:
- A project-level orchestrator that sequences **1→4**
- A ToolchainManifest artifact module (your earlier ripgrep did not show any manifest object code, only schema fields in Subsystem 4)

So the immediate next work is:

## Priority Work Item: “Run Spine + Toolchain Manifest”

---

# Exactly what to do next (concrete, minimal scope)

## Step 1 — Add a module CLI entrypoint (no packaging)
Create:

- `src/aletheia_forensis/run_library.py`

This will be the `python -m aletheia_forensis.run_library` entrypoint.

**Why this is correct in your repo:** you already use `-m` patterns (`dev_smoke`, `dev_smoke_quality`) and PYTHONPATH.

---

## Step 2 — Implement ToolchainManifest (if not already present)
Minimum implementation surface (names are suggestions; keep consistent with your repo):

- `src/aletheia_forensis/toolchain/manifest.py`  
  - schema version constant  
  - builder to produce dict/object  
  - deterministic ID (blake3 of canonical bytes)  
  - allowed nondeterministic timestamps: `created_utc`

- `src/aletheia_forensis/toolchain/persist.py`  
  - write-once/idempotent persistence to something like:  
    `evidence_store/objects/blake3/<toolchain_manifest_id>.json`  
    (or a dedicated `toolchain_manifests/` tree if your design specifies)

- Tests: `test_toolchain_manifest_persist.py`

**Stop condition:** you cannot persist any artifact without a toolchain manifest id.

---

## Step 3 — Wire the run spine to sequence subsystems (read-only)
Inside `run_library.py`, the runner should:

1. Load or accept `policy_snapshot_id` (you already have policy snapshot persistence rules)
2. Create + persist ToolchainManifest
3. Enumerate video files under `--root`
4. Use your existing Evidence snapshot builder/persist functions
5. For each EvidenceObject:
   - build identity object + persist (Subsystem 2)
6. Run `quality_snapshot` runner (Subsystem 3)
7. Run dupe/mislabel pipeline across the snapshot (Subsystem 4)
8. Emit:
   - `work/runs/<run_id>/run_index.json`
   - stdout summary: counts, IDs, artifact locations

No Subsystem 5 approval objects; no file operations.

---

# The one check to run *right now* to confirm manifest truly doesn’t exist
Run:

```bash
rg -n "toolchain_manifest" src/aletheia_forensis | head -n 50
find src/aletheia_forensis -maxdepth 2 -type d -iname "toolchain*" -print
```

**Interpretation:**
- If you see only dupe_mislabel schema references and tests, manifest is not implemented yet.
- If you see an actual module defining ToolchainManifest + persistence, then we just wire it.

---

# When Subsystem 6 becomes the priority
Once the run spine works on real data and produces persisted artifacts, Subsystem 6 is the next “product” step because it gives you:

- canonical archive list
- stable human-facing catalog outputs

But don’t start 6 until you can run 1–4 on the real filesystem.

---

# Bottom line
You’re in the best possible position to prioritize “run on my library” quickly because you don’t need packaging changes.

**Next work:**
1) ToolchainManifest implementation (if missing)  
2) `aletheia_forensis.run_library` module to orchestrate 1→4

If you paste the output of the two commands above (`rg toolchain_manifest...` + `find toolchain*...`), I’ll tell you which branch you’re on and the exact next target file/module names to implement.

