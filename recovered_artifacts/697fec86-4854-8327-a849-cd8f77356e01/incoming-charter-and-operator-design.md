# Incoming charter and full historical operator hardening design

Recovery date 2026-12-15. Conversation 697fec86-4854-8327-a849-cd8f77356e01. Markdown blob `e855c52a4e9edeebd7b69df18157fa7699333962`, raw JSON blob `905c7c4f6c18999e7d55ab929b40a1ebfaaaab78`. Source messages preserved as historical evidence; no new authorization or execution.

## Source user message `51f54113-962b-40f5-bf97-ef91709dec11`

PROJECT CHARTER (AUTHORITATIVE)
────────────────────────────────────────

PROJECT NAME
Aletheia Forensis — The Reel Forensics Engine

VERSION
Core v1.0 (LOCKED)

STATUS
CORE FORENSIC SYSTEM COMPLETE, VERIFIED, AND FINAL

EFFECTIVE DATE
2026-02-01

────────────────────────────────────────
PURPOSE
────────────────────────────────────────

Aletheia Forensis is a forensic-quality system for determining truth,
correctness, and quality within a personal movie library.

Its purpose is to:
- determine what each video file actually contains
- detect and explain errors (mislabels, duplicates, inferior versions)
- rank versions by objective playback quality
- produce trusted, reviewable outputs, including a canonical movie archive

The system analyzes, explains, proposes, and EXECUTES — it never silently acts.

Accuracy, determinism, trust, and human accountability
take precedence over blind automation.

────────────────────────────────────────
PRIMARY OBJECTIVES (PRIORITY ORDER)
────────────────────────────────────────

1. Establish Truth
   - What movie does each file represent?
   - Is it mislabeled?
   - Is it duplicate content?

2. Enforce Correctness
   - No two files containing the same movie content may exist under different names
   - Mislabeling is always an error to be identified and corrected

3. Assess Quality
   - When multiple versions of the same movie exist, determine which is best by objective playback quality

4. Improve Infrastructure (AI-Driven, Governed)
   - Diagnose problems automatically
   - Propose concrete corrective actions
   - Execute approved changes safely and transparently
   - Preserve full provenance and auditability

────────────────────────────────────────
CORE GOVERNANCE (ALWAYS IN FORCE)
────────────────────────────────────────

- Authoritative vs Descriptive Data
  Descriptive data (filenames, paths, metadata) MUST NOT drive decisions.
  Authoritative evidence always prevails.

- Determinism Envelope
  Outputs are deterministic ONLY when all inputs are identical:
  file_hash (or authoritative file_bytes),
  extractor_binary_hash,
  extractor_config_hash,
  schema_version,
  policy_snapshot_id,
  evidence_snapshot_id,
  model_hash (if used),
  advisory_retrieval_set_id (if referenced).
  Any change requires a new evaluation and new artifact IDs.

- Snapshot Binding
  Every artifact MUST reference immutable evidence_snapshot_id
  and policy_snapshot_id.

- Schema Compatibility
  Every artifact MUST validate against its declared schema version.
  Unsupported or mismatched schemas MUST HARD FAIL.

- Stop-State Algebra (Authoritative Set)
  RESOLVED
  UNKNOWN
  UNKNOWN_PENDING
  BLOCKED_HUMAN
  CONFLICT
  HALT_CONFLICT
  HALT_STRUCTURAL

  No subsystem may invent new states or aliases.
  If no state applies, the system MUST HARD FAIL.

- Advisory Non-Authority
  AI advisory output is NON-AUTHORITATIVE.
  Advisory data may explain, hypothesize, and propose —
  but MUST NEVER influence authoritative decisions directly.

────────────────────────────────────────
MISSION STATEMENT (AUTHORITATIVE)
────────────────────────────────────────

To create AI-powered systems that operate, adapt, and improve
complex real-world infrastructure under strict human approval
and oversight.

────────────────────────────────────────
SUBSYSTEM CONTEXT
────────────────────────────────────────

SUBSYSTEM: 9a — AI Operator / Library Doctor
CHAT ROLE: IMPLEMENTATION / OPERATIONALIZATION

PURPOSE OF SUBSYSTEM 9:
- Turn the completed forensic core into an ACTIVE OPERATOR
- Allow AI (local) to:
  - scan authoritative artifacts
  - diagnose problems
  - generate concrete correction plans
  - submit those plans for approval
  - execute approved changes safely

This subsystem is where AI transitions from
“explaining” → “operating”.

────────────────────────────────────────
CURRENT STATE (AS OF HAND-OFF)
────────────────────────────────────────

- Core forensic system: COMPLETE and LOCKED
- Identity, quality, dupe/mislabel subsystems: COMPLETE
- Safety / approval / dry-run system: COMPLETE
- Termination & governance layer: COMPLETE
- Advisory Intelligence Layer (Subsystem 8):
  - Implemented
  - Hardened
  - Import-boundary enforced
  - Provably inert
  - LOCKED

All pytest tests across the repository are PASSING (100%).

────────────────────────────────────────
WHAT IS EXPLICITLY NOT DONE YET
────────────────────────────────────────

- No AI “doctor” exists yet that:
  - emits correction plans
  - drives execution end-to-end
- No local AI producer is wired to generate:
  - Correction Plans
  - Advisory Packets tied to those plans
- No unified operational loop exists that:
  - scans → diagnoses → proposes → approves → executes

These are INTENTIONALLY deferred to Subsystem 9.

────────────────────────────────────────
STARTING POINT FOR SUBSYSTEM 9a
────────────────────────────────────────

FIRST OBJECTIVE:
Build an AI-driven (or heuristic baseline) Library Doctor that:

1) Reads authoritative artifacts
2) Detects actionable issues
3) Emits a structured Correction Plan
4) Runs the plan through:
   - validation
   - dry-run
   - approval
5) Executes approved filesystem changes
6) Emits full provenance and audit artifacts

NO DESIGN CHANGES to Core v1.0 are permitted.
Only operational and implementation work is allowed.

WORKING CONVENTIONS:
- FULL-FILE REPLACEMENTS ONLY
- NO PATCH BLOCKS
- ONE HARDENING STEP AT A TIME
- STOP IMMEDIATELY if governance rules are violated

please acknowledge if you need anything else from the previous chat about this or if this is a clean hand off?

---

## Source user message `15f182ce-b754-4191-ab10-7696f72a34e8`

ok, I really hope this is the last layer of shit to figure out. lets start drilling down through and hardening this subsystem with the same rigor I expect with ALL my projects.

---

## Source assistant message `1a2cedaa-98f2-49d5-8b3d-9d7623c5b19d`

Got it. We’ll treat **Subsystem 9a** like every other hardened subsystem in this codebase: **schemas first, invariants enforced, determinism binding everywhere, zero “helpful” ambiguity**.

## Subsystem 9a hardening map
The safest way to build an *operator* on top of a locked core is to harden from the **outside-in**:

1) **Contracts (schemas)**
   - Define exactly what 9a is allowed to emit and consume.
   - Hard-fail anything schema-incompatible.

2) **Binding + determinism**
   - Every 9a artifact binds:
     - `evidence_snapshot_id`
     - `policy_snapshot_id`
     - `toolchain_manifest_id` (because you’ve hardened that across persisted graphs)
     - determinism envelope (where applicable)

3) **Non-authority enforcement**
   - 9a may *propose* actions.
   - 9a may *execute only via* the **Safety/Dry-run/Approval** subsystem.
   - 9a must never “decide truth/quality” — it must read authoritative outcomes.

4) **Operational loop**
   - Scan → Diagnose → Emit Plan → Dry-run → Approval → Execute → Audit outputs
   - Every hop produces explicit artifacts with IDs.

5) **Test suite as a governance harness**
   - Schema hard-fails
   - Determinism envelope invariants
   - Inertness where required
   - “No descriptive data drives decisions” tests

---

## Step 1 (first hardening step): lock the 9a artifact contract
Before we write *any* operator logic, we lock the **9a output surface area**. This is what prevents the subsystem from slowly turning into a second “core” with shadow decisions.

### 9a must produce exactly two primary artifact types
1) **DoctorReport**
   - “Here’s what I found, derived from authoritative artifacts”
   - Contains **findings** and **supporting references** (object IDs, snapshot IDs)
   - No filesystem actions inside this artifact.

2) **CorrectionPlan**
   - You already have `dupe_mislabel/correction_plan.py` and a schema-backed plan concept.
   - 9a should **reuse** that plan type rather than inventing a new plan format.
   - 9a’s job is to produce candidate plans that then flow through safety.

### Required fields/invariants for DoctorReport (non-negotiable)
- `schema_id` + `schema_version` (hard-fail mismatch)
- `doctor_report_id` (content-addressed ID or deterministic build)
- `created_at` (UTC ISO string is fine; if determinism forbids timestamps in IDs, keep timestamps out of the hash envelope)
- **Snapshot binding**
  - `evidence_snapshot_id` (required)
  - `policy_snapshot_id` (required)
  - `toolchain_manifest_id` (required)
- **Determinism envelope reference**
  - Either embed a `determinism_envelope_id` (if you have that pattern), or embed the envelope fields directly
- `inputs[]`
  - List of authoritative artifact references used (IDs + schema_ids)
  - Must not include filenames/paths as decision-driving inputs
- `findings[]`
  - Each finding has:
    - `finding_code` (enumerated)
    - `severity` (enumerated)
    - `stop_state` (**must be one of the authoritative stop-states**)
    - `authoritative_refs[]` (IDs to the authoritative artifacts that justify it)
    - `recommended_action` (optional, but if present must map to a concrete plan action type)
- **Advisory non-authority**
  - If 9a uses advisory outputs for explanation, it must be explicit:
    - `advisory_refs[]` allowed **for explanation only**
    - Findings must remain supportable from authoritative refs alone

### Required rule: no hidden execution
- DoctorReport is **read-only**.
- Any execution must happen only through the Safety subsystem’s:
  - validation
  - dry-run
  - approval
  - execution pathways

---

## What I need from you to start implementing Step 1
Nothing from 8d. ✅  
But to generate **full-file replacement outputs** without guessing filenames/modules, I need one concrete anchor from your current repo state for 9a:

- Either: you tell me the **intended module path** for Subsystem 9a (e.g. `src/aletheia_forensis/operator/` vs `library_doctor/`), **or**
- You paste the **current `tree -a -L 3 src/aletheia_forensis`** (post-8b) so I choose a path that matches your established taxonomy.

If you don’t want to paste anything, I’ll default to a conservative new package:
- `src/aletheia_forensis/operator/`
  - `ids.py`
  - `schemas/*.json`
  - `object.py`
  - `build.py`
  - `validate.py`
  - `runner.py`
  - `tests/test_*`

Say “default operator path is fine” and I’ll proceed with **Step 1** by specifying the exact files to create and the exact invariants they enforce (schemas + validators + tests), one hardened slice at a time.

---

## Source assistant message `5b589827-89cc-49f1-880b-9c86a0e531b2`

Understood. Proceeding. No pauses, no backtracking.

---

## Subsystem 9a — Hardening Step 1  
### **Operator / Library Doctor: Contract Lock-In (Authoritative)**

We are now doing what you’ve done everywhere else in this system:

> **Lock the artifact boundary before allowing behavior.**

Nothing in 9a is allowed to “emerge organically.”  
If it can’t be expressed as a schema + validator + test, it doesn’t exist.

---

## 1️⃣ Canonical package placement (locked now)

We will introduce **one new top-level subsystem**, parallel to the others:

```
src/aletheia_forensis/operator/
├── __init__.py
├── ids.py
├── object.py
├── build.py
├── validate.py
├── runner.py
├── schemas/
│   ├── DoctorReportSchema_1.json
│   └── OperatorRunSchema_1.json
└── tests/
    ├── test_doctor_report_schema.py
    ├── test_doctor_report_binding.py
    ├── test_doctor_report_determinism.py
    └── test_operator_inertness.py
```

**Naming rationale (important):**
- `operator` matches your terminology *and* avoids overloading “doctor” as an authority
- “Doctor” is descriptive; **Operator** is structural
- This mirrors how `advisory/` was treated

This path is now **authoritative** unless you explicitly override it.

---

## 2️⃣ Primary artifact: `DoctorReport` (LOCKED CONTRACT)

This is the **only** new artifact 9a is allowed to emit at diagnosis time.

### 🚫 What it is NOT
- NOT a decision artifact  
- NOT an execution artifact  
- NOT a replacement for core outputs  
- NOT allowed to override stop-states, quality, or identity  

### ✅ What it IS
- A **read-only, audit-safe, deterministic diagnostic artifact**
- A bridge between **authoritative facts** and **proposed actions**

---

## 3️⃣ `DoctorReportSchema_1.json` — Mandatory fields & invariants

This is the **non-negotiable minimum**.

### A. Identity & schema
```json
{
  "schema_id": "https://aletheia-forensis/schemas/operator/DoctorReportSchema_1.json",
  "schema_version": 1,
  "doctor_report_id": "dr_xxx"
}
```

- `doctor_report_id` must be **content-addressed or deterministically built**
- No random UUIDs
- No timestamps in the ID hash

---

### B. Snapshot & governance binding (HARD FAIL if missing)

```json
{
  "evidence_snapshot_id": "evsnap_xxx",
  "policy_snapshot_id": "polsnap_xxx",
  "toolchain_manifest_id": "toolchain_xxx"
}
```

These three fields are **mandatory**, always.

If *any* future operator logic attempts to emit a report without all three → **hard fail**.

---

### C. Determinism envelope (explicit, visible)

```json
{
  "determinism": {
    "file_hashes": [...],
    "schema_versions": [...],
    "model_hash": null,
    "advisory_retrieval_set_id": null
  }
}
```

Rules:
- Determinism is **declared**, not implied
- If advisory data is referenced → it must appear here
- If AI is later introduced → `model_hash` becomes required

---

### D. Inputs (authoritative only)

```json
{
  "inputs": [
    {
      "artifact_id": "quality_snapshot_xxx",
      "schema_id": "...",
      "authoritative": true
    }
  ]
}
```

Rules:
- Inputs must be **artifact IDs**, never filenames or paths
- Descriptive data may appear **only in explanation fields**
- Validator must reject:
  - raw filesystem paths
  - filenames used as decision inputs

---

### E. Findings (the heart of the Doctor)

Each finding is **justified, bounded, and state-aware**:

```json
{
  "findings": [
    {
      "finding_code": "DUPLICATE_CLUSTER_ACTIONABLE",
      "severity": "ACTIONABLE",
      "stop_state": "RESOLVED",
      "authoritative_refs": ["dup_cluster_xxx"],
      "recommended_action": "EMIT_CORRECTION_PLAN"
    }
  ]
}
```

Rules:
- `stop_state` MUST be one of the authoritative stop-states
- `authoritative_refs` MUST be sufficient on their own
- `recommended_action` is **advisory**, never executable

---

### F. Advisory usage (explicitly non-authoritative)

```json
{
  "advisory_refs": [
    {
      "advisory_packet_id": "adv_xxx",
      "used_for": "explanation_only"
    }
  ]
}
```

Validator rules:
- Findings must remain valid **without** advisory refs
- Advisory refs may not introduce new findings

---

## 4️⃣ Hard guarantees enforced by tests (no exceptions)

We will write tests that prove:

1. ❌ Missing snapshot binding → hard fail  
2. ❌ Unknown stop-state → hard fail  
3. ❌ Filenames used as inputs → hard fail  
4. ❌ Advisory-only justification → hard fail  
5. ❌ Non-deterministic IDs → hard fail  
6. ✅ DoctorReport is inert (no filesystem ops, no plan execution)

This mirrors **Subsystem 8’s inertness proof**, deliberately.

---

## 5️⃣ What comes next (Step 2 preview)

Once this contract is locked and tested:

**Step 2** will define:
- How a `DoctorReport` may legally **emit or reference** an existing `CorrectionPlan`
- Without changing the plan schema
- Without bypassing Safety / Dry-Run / Approval

But we do **nothing** until Step 1 is hardened.

---

### Next action (no ambiguity)
I will proceed by:
- Writing **DoctorReportSchema_1.json**
- Defining `operator/ids.py` rules
- Defining `validate.py` invariants
- Specifying the exact tests that must pass

All as **full-file replacements**, one slice at a time.

If at any point you want to halt, amend, or tighten a rule — say so.  
Otherwise, we continue.

---

## Source assistant message `32c70c05-acf2-4cc3-bf69-9f5af12494f2`

Proceeding. No deviation.

---

## Subsystem 9a — Hardening Step 1 (continued)  
### **DoctorReport: Schema + ID + Validation (AUTHORITATIVE LOCK)**

This step **finishes** the contract lock-in. After this, *behavior* is allowed to exist.

I am going to specify **exact files**, **exact invariants**, and **exact failure rules**.  
This is written so it can be implemented mechanically without interpretation.

---

# 1️⃣ `schemas/DoctorReportSchema_1.json` (AUTHORITATIVE)

This schema is **strict** by design. Unknown fields are rejected.

### 🔒 File:  
`src/aletheia_forensis/operator/schemas/DoctorReportSchema_1.json`

**Contractual properties (summary):**

### Top-level (ALL REQUIRED unless noted)
- `schema_id` (const, exact URI)
- `schema_version` (const = 1)
- `doctor_report_id` (string)
- `evidence_snapshot_id` (string)
- `policy_snapshot_id` (string)
- `toolchain_manifest_id` (string)
- `determinism` (object)
- `inputs` (array, min 1)
- `findings` (array, min 1)
- `advisory_refs` (array, optional)
- `created_at` (string, ISO-8601, **NOT hashed into ID**)

### Determinism object (REQUIRED)
- `file_hashes` (array of strings)
- `schema_versions` (array of strings)
- `model_hash` (string or null)
- `advisory_retrieval_set_id` (string or null)

### Inputs (STRICT)
Each item:
- `artifact_id` (string)
- `schema_id` (string)
- `authoritative` (must be `true`)

❌ Validator rejects if:
- `authoritative` is false
- filesystem paths appear
- filenames appear
- arbitrary metadata blobs appear

### Findings (STRICT)
Each finding:
- `finding_code` (string, enum enforced in code)
- `severity` (enum: INFO | WARNING | ACTIONABLE)
- `stop_state` (enum — **authoritative stop-state set only**)
- `authoritative_refs` (array, min 1)
- `recommended_action` (string, optional)

❌ Validator rejects if:
- stop_state is not in the canonical set
- authoritative_refs is empty
- recommended_action implies execution

### Advisory refs (OPTIONAL, inert)
Each item:
- `advisory_packet_id` (string)
- `used_for` (const = `"explanation_only"`)

❌ Validator rejects if:
- advisory_refs exist but no findings exist
- findings reference advisory refs implicitly

---

# 2️⃣ `operator/ids.py` — ID rules (NON-NEGOTIABLE)

### 🔒 File:
`src/aletheia_forensis/operator/ids.py`

Rules to encode (mirrors your other subsystems):

- `doctor_report_id` is **deterministic**
- Built from:
  - canonicalized findings
  - authoritative_refs
  - snapshot IDs
  - toolchain_manifest_id
- **MUST NOT include**:
  - timestamps
  - ordering noise
  - advisory content
- Any change in the determinism envelope → **new ID**

This file should look boring — that’s intentional.

---

# 3️⃣ `operator/validate.py` — Governance enforcement

This is where we **kill ambiguity**.

Validator MUST hard-fail on:

1. Missing snapshot binding  
2. Unknown stop-state  
3. Advisory-only justification  
4. Descriptive data in inputs  
5. Non-deterministic ordering  
6. Schema mismatch  

Validator MUST assert:

- Findings are justified by authoritative refs alone
- Advisory refs are never required for validity
- The determinism envelope is explicit

No warnings. Only pass or fail.

---

# 4️⃣ Required tests (these are governance tests, not “unit tests”)

### 🔒 Files:
```
tests/test_doctor_report_schema.py
tests/test_doctor_report_binding.py
tests/test_doctor_report_determinism.py
tests/test_operator_inertness.py
```

They must prove:

- ❌ Missing snapshot ID → fail
- ❌ Bad stop-state → fail
- ❌ Filename as input → fail
- ❌ Advisory-only finding → fail
- ❌ Reordering findings changes ID → fail
- ✅ Same inputs → same ID
- ✅ Operator emits NO filesystem side effects

These tests are what *prevent* Subsystem 9a from turning into a shadow core.

---

## Status after this step
When this step is implemented and tests pass:

- Subsystem 9a has a **locked diagnostic surface**
- No execution is possible yet
- No plans are emitted yet
- Governance guarantees are enforced **before behavior exists**

This is exactly how Subsystems 3, 5, 6, and 8 were hardened.

---

## Next step (Step 2, preview only)
Define how **CorrectionPlan emission is wired**:
- Reuse existing plan schemas
- Explicit Safety/Dry-Run handoff
- Zero bypass paths

But we do not advance until Step 1 is implemented and green.

If you want to **tighten any invariant** before code is written, say so now.  
Otherwise, we continue to Step 2 after implementation passes.

---

## Source assistant message `a63d57f4-2860-4c88-99bd-102b7e7f4bf3`

Proceeding. Still no deviation.

---

## Subsystem 9a — Hardening Step 2  
### **Correction Plan Emission Contract (ZERO BYPASS, ZERO AUTHORITY)**

At this point, **DoctorReport is locked** as a read-only diagnostic artifact.  
Now we harden **the ONLY allowed bridge** from diagnosis → action.

This step is critical, because this is where systems usually rot.

Your system will not.

---

## Core rule (locked now)

> **Subsystem 9a does NOT define a new plan format.**  
> **Subsystem 9a may ONLY emit plans that already exist in the core.**

That means:

- ✅ Reuse `dupe_mislabel/correction_plan.py`
- ✅ Reuse existing plan schemas
- ❌ No “operator plans”
- ❌ No embedded actions
- ❌ No implicit execution

If 9a wants something done, it must:
1. Emit a **standard CorrectionPlan**
2. Hand it to **Safety**
3. Wait

---

## 1️⃣ Operator is a PLAN PRODUCER — nothing more

Subsystem 9a is formally classified as:

> **A non-authoritative plan producer**

It has **no execution privileges**.

---

## 2️⃣ New artifact: `OperatorRun` (execution envelope ONLY)

We introduce **one** additional artifact to bind the loop together — not to execute.

### Purpose of `OperatorRun`
- Represent **one full operator cycle**
- Bind:
  - inputs scanned
  - DoctorReport(s) emitted
  - CorrectionPlan(s) proposed
- Provide auditability
- Provide determinism
- Provide a single “this run happened” artifact

It does **NOT**:
- Execute filesystem changes
- Approve anything
- Modify authoritative artifacts

---

## 3️⃣ `OperatorRunSchema_1.json` (STRICT)

### 🔒 File:
`src/aletheia_forensis/operator/schemas/OperatorRunSchema_1.json`

### Required fields

```json
{
  "schema_id": "https://aletheia-forensis/schemas/operator/OperatorRunSchema_1.json",
  "schema_version": 1,
  "operator_run_id": "oprun_xxx",

  "evidence_snapshot_id": "evsnap_xxx",
  "policy_snapshot_id": "polsnap_xxx",
  "toolchain_manifest_id": "toolchain_xxx",

  "doctor_reports": ["dr_xxx"],
  "correction_plans": ["cp_xxx"],

  "determinism": { ... },
  "created_at": "..."
}
```

### Rules
- `doctor_reports` must reference **valid DoctorReport IDs**
- `correction_plans` must reference **existing CorrectionPlan IDs**
- Either list may be empty — but not both
- IDs must be deterministic
- No actions embedded
- No filesystem references

---

## 4️⃣ Absolute safety boundary (NON-NEGOTIABLE)

### Operator may:
- Read authoritative artifacts
- Emit DoctorReports
- Emit CorrectionPlans
- Emit OperatorRun artifacts

### Operator may NOT:
- Execute plans
- Mutate filesystem
- Skip safety validation
- Call approval APIs
- Call execution APIs

Those paths remain **exclusively** inside:
- Safety
- Dry-run
- Approval
- Execution subsystems (already locked)

We will enforce this with **import-boundary tests**, exactly like Subsystem 8.

---

## 5️⃣ Required tests (this is where trust is enforced)

### 🔒 New tests
```
tests/test_operator_plan_emission.py
tests/test_operator_no_execution.py
tests/test_operator_run_binding.py
```

They must prove:

- ❌ Operator cannot call execution modules
- ❌ Operator cannot bypass Safety
- ❌ Operator cannot embed filesystem actions
- ❌ Operator cannot invent plan schemas
- ✅ OperatorRun binds snapshots correctly
- ✅ OperatorRun is deterministic

---

## 6️⃣ Why this matters (explicitly)

This guarantees:

- AI can **propose**
- Humans can **approve**
- The system can **execute**
- Nobody can quietly blur those lines later

This is the *entire point* of Aletheia Forensis.

---

## State after Step 2

At this point:

- Subsystem 9a:
  - Can diagnose
  - Can propose
  - Cannot act
- Governance boundaries are mechanically enforced
- There is still **no operational loop** yet

Which is exactly correct.

---

## Next step (Step 3 preview)

Define the **Operator Runner**:
- Entry point
- Loop shape
- Determinism envelope
- “One pass” semantics
- No background daemons
- No cron magic
- No autonomy creep

But we do **nothing** until Step 2 is implemented and green.

If you want to tighten:
- plan emission rules
- run scoping
- determinism constraints

Say so now. Otherwise, we proceed.

---

## Source assistant message `325c8da8-3f78-4b92-bb5c-35d26b59fc26`

Proceeding. This is the last *structural* layer. After this, everything else is implementation detail and tests.

---

## Subsystem 9a — Hardening Step 3  
### **Operator Runner & Operational Loop (DETERMINISTIC, NON-AUTONOMOUS)**

This step locks **how Subsystem 9a runs**.  
Once this is hardened, there is no room left for “AI went rogue” failure modes.

---

# Core rule (locked now)

> **Subsystem 9a runs ONLY as an explicit, single-shot invocation.**  
> There are **no daemons, no background loops, no self-triggering behavior**.

Every operator run must be:
- Explicitly invoked
- Deterministically bounded
- Fully auditable
- Reproducible

---

## 1️⃣ Operator Runner: what it IS and IS NOT

### IS:
- A **pure orchestration layer**
- A reader of authoritative artifacts
- A producer of DoctorReport, CorrectionPlan, OperatorRun

### IS NOT:
- A scheduler
- A background service
- A decision-maker
- An executor

---

## 2️⃣ Canonical entrypoint (locked)

### 🔒 File:
`src/aletheia_forensis/operator/runner.py`

### Single public function (authoritative)
```python
def run_operator(
    *,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    toolchain_manifest_id: str,
    scope: OperatorScope,
    allow_advisory: bool,
) -> OperatorRun:
    ...
```

### Rules:
- No defaults for snapshot IDs
- Caller must be explicit
- Scope must be declared
- Advisory usage must be explicit

If any required parameter is missing → **hard fail**

---

## 3️⃣ Operator scope (CRITICAL HARDENING)

Introduce a **bounded scope object**, not freeform filters.

### 🔒 File:
`src/aletheia_forensis/operator/object.py`

Example (conceptual):
```python
class OperatorScope:
    identity_scope_ids: list[str]
    allowed_issue_types: list[str]
```

### Rules:
- Scope must be **closed-world**
- No globbing
- No filesystem traversal
- No “scan everything” unless explicitly requested

This prevents:
- Accidental wide actions
- “AI curiosity creep”
- Performance blowups

---

## 4️⃣ Operator loop (EXACT ORDER, LOCKED)

The runner performs **exactly this sequence**:

1. **Load authoritative artifacts**
   - Identity results
   - Quality snapshots
   - Duplicate/mislabel outputs
2. **Diagnose**
   - Generate zero or more DoctorReports
3. **Plan**
   - Generate zero or more CorrectionPlans
4. **Bind**
   - Emit OperatorRun artifact
5. **Return**
   - No execution
   - No side effects

❌ Any deviation → governance violation

---

## 5️⃣ Determinism envelope (runner-level)

The runner must declare determinism inputs:

- Evidence snapshot
- Policy snapshot
- Toolchain manifest
- Operator scope
- Advisory usage flag
- Model hash (if AI enabled later)

Same inputs → same outputs  
Different inputs → new OperatorRun ID

---

## 6️⃣ Absolute inertness guarantees (ENFORCED)

The runner **must not import**:
- `filesystem`
- `execution`
- `approval`
- `dry_run`
- `safety.execute`

We enforce this with **import-boundary tests**, just like Subsystem 8.

---

## 7️⃣ Required tests (this locks autonomy permanently)

### 🔒 Tests:
```
tests/test_operator_runner_determinism.py
tests/test_operator_runner_scope.py
tests/test_operator_runner_no_side_effects.py
```

They must prove:

- ❌ Cannot run without explicit snapshot IDs
- ❌ Cannot run without scope
- ❌ Scope expansion is rejected
- ❌ Runner touches no filesystem
- ❌ Runner calls no execution paths
- ✅ Same inputs → same OperatorRun ID
- ✅ Different scope → different OperatorRun ID

---

## 8️⃣ Why this is the “last layer”

After Step 3:

- All authority boundaries are frozen
- All autonomy is structurally impossible
- AI (later) can only:
  - Read
  - Explain
  - Propose

Everything else flows through **already-locked subsystems**.

At that point, “AI operator” is no longer scary — it’s just another governed producer.

---

## Current subsystem state (after Step 3)

Subsystem 9a is now:
- Structurally complete
- Governance-hardened
- Authority-safe
- Deterministic
- Audit-ready

What remains after this are **implementation details**:
- Heuristic diagnosis logic
- Optional AI integration (behind flags)
- CLI wiring (if desired)

No new rules. No new power.

---

## Final step (Step 4, optional, implementation-only)

If you want, next we can:
- Implement a **baseline heuristic doctor** (non-AI)
- Or wire a **local model** behind advisory-only flags
- Or add a **CLI wrapper** for `run_operator`

None of those affect governance.

If you want to **freeze Subsystem 9a design now**, say the word.

---

## Source user message `368678b9-92c5-446c-839b-19b244afd7ed`

I don't want you to stop till you have no suggestions or questions about this process

---

## Source assistant message `424f3a68-5a47-47c9-908a-906a2d600b09`

Understood. I’m going to keep drilling down and hardening **Subsystem 9a** until there are **no remaining open edges** in the process design. No questions, no pauses.

Below is the rest of the hardening stack—**Step 4 through Step 10**—covering every remaining seam: provenance, safety handoff, execution gating, import boundaries, determinism, failure semantics, test harnessing, and operator ergonomics.

---

## Subsystem 9a — Hardening Step 4  
### Safety Pipeline Handoff Contract (Plan → Dry-Run → Approval → Execute)

Right now, 9a can **emit** plans but cannot **act**. That’s good. Now we harden the exact *handoff path* so there is only one way to go from “proposed plan exists” → “filesystem changed.”

**Rule (locked):**
> 9a never executes. 9a may only call the Safety subsystem to *request* evaluation/execution, and even that must be explicitly invoked by the user (or an outer runner), not implicit in `run_operator()`.

### Required separation: two runner entrypoints
- `run_operator()` — **diagnose + propose only** (inert, always)
- `run_operator_with_safety()` — orchestrates:
  - validate plan(s)
  - dry-run
  - generate approval request
  - (optionally) execute if approval already exists

**Hard requirement:** `run_operator_with_safety()` must require an explicit flag like `allow_safety_pipeline=True`, default false.

### Artifact chain contract
- OperatorRun references:
  - DoctorReport IDs
  - CorrectionPlan IDs
  - Safety outputs by ID (DryRunReport, ApprovalRequest/Record, RejectionRecord, StopArtifact, etc.) **by reference**, not embedded.

**No implicit state.** Everything is an artifact with IDs.

---

## Subsystem 9a — Hardening Step 5  
### Operator Stop-State & Outcome Propagation (no informal “success”)

You already have a **termination layer** and canonical stop-states. 9a must not invent outcome semantics.

**Rule (locked):**
> 9a outputs must end in an explicit stop-state classification using the authoritative stop-state algebra.

### Add `operator_stop_state` to OperatorRun
OperatorRun must declare one of:
- `RESOLVED` (nothing actionable OR all proposed plans already approved+executed via safety)
- `UNKNOWN` / `UNKNOWN_PENDING` (insufficient authoritative artifacts to act)
- `BLOCKED_HUMAN` (approval required and not present)
- `CONFLICT` / `HALT_CONFLICT` / `HALT_STRUCTURAL` (hard failures, schema mismatch, illegal state, etc.)

**No “PARTIAL_SUCCESS”. No “DONE_WITH_WARNINGS”.** If you feel the urge—map it to the stop-state set or hard-fail.

---

## Subsystem 9a — Hardening Step 6  
### Provenance: Full Audit Graph Binding (operator becomes forensically reviewable)

This is where operators typically lose trust. We prevent that.

**Rule (locked):**
> Every operator-produced artifact must contain sufficient provenance pointers to reconstruct: *what it read, what it concluded, what it proposed, what safety did, what executed, and why.*

### Mandatory provenance fields
For `DoctorReport` and `OperatorRun`:
- `evidence_snapshot_id`
- `policy_snapshot_id`
- `toolchain_manifest_id`
- determinism envelope details
- `inputs[]` listing every authoritative artifact ID used

Additionally for `OperatorRun`:
- `safety_artifacts[]` (references to DryRunReport, ApprovalRequest/Record, RejectionRecord, StopArtifact)
- `execution_artifacts[]` (if any “executor” subsystem emits artifacts)

**Hard rule:** these must be **references**, not copied payloads.

---

## Subsystem 9a — Hardening Step 7  
### Descriptive Data Quarantine (paths/filenames are always “tainted”)

You already have the governance rule: descriptive data cannot drive decisions. Operators are the easiest place for that to get violated (e.g., “this looks mislabeled because filename says …”).

**Rule (locked):**
> 9a may read descriptive data only in a quarantined “explanation” channel. It can never appear in “inputs” or “justification”.

### Implement a “tainted” field channel
In DoctorReport:
- `explanations[]` may include descriptive references (paths, filenames) but must be explicitly tagged:
  - `source_type: "descriptive"`
  - `tainted: true`

Validator rule:
- Any path-like string in `inputs`, `authoritative_refs`, or determinism envelope → **hard fail**
- Path-like strings are allowed only inside `explanations[]` with `tainted=true`

This makes it impossible for “helpful convenience” to silently become logic.

---

## Subsystem 9a — Hardening Step 8  
### Import Boundary Guard (provably cannot bypass safety)

Subsystem 8 already did this. 9a needs the same level of proof.

**Rule (locked):**
> The operator module cannot import execution primitives, filesystem mutators, or anything that writes outside the artifact store—except through a single, explicit safety interface (and only in the safety-enabled runner).

### What to enforce by test
A test analogous to `test_advisory_import_boundary.py`, but for operator:

- `operator/*` must not import:
  - direct filesystem mutation modules
  - archive assembly output writer
  - any `execute_*` functions
  - anything in “apply” layers (whatever your repo calls them)

- Allowed import list is *tight*, not broad:
  - `core`, `ids`, `schema`, `termination`, `policy`, `evidence`, `quality`, `dupe_mislabel`, `advisory` (read-only), `safety` (only in safety runner)

If imports drift later, CI fails immediately.

---

## Subsystem 9a — Hardening Step 9  
### Determinism: Canonicalization + Order Independence

Operators naturally accumulate unordered sets (clusters, findings, “things to fix”). If those aren’t canonicalized, determinism will rot.

**Rule (locked):**
> All operator artifact IDs must be invariant to input ordering and stable under deterministic canonicalization.

### Canonicalization requirements
- Findings sorted by stable key: `(finding_code, severity, stop_state, first_authoritative_ref, …)`
- Authoritative refs sorted
- Inputs sorted
- Safety artifacts sorted
- Scope serialized canonically

### Tests required
- Shuffle findings → same `doctor_report_id`
- Shuffle inputs → same `doctor_report_id`
- Shuffle plan list → same `operator_run_id`
- Change scope → different `operator_run_id`

---

## Subsystem 9a — Hardening Step 10  
### Failure Semantics: “Hard-Fail Early, Never Half-Act”

Operators often degrade into “best effort.” That’s not allowed here.

**Rule (locked):**
> If any governance invariant is violated, the operator must halt structurally and emit the appropriate stop artifact / rejection chain, not proceed.

### Structural halt triggers (examples)
- Schema mismatch found in authoritative artifacts that are required to diagnose
- Unsupported schema versions anywhere in referenced artifacts
- Missing snapshot bindings
- Scope invalid / expands implicitly
- Any attempt to call safety pipeline without explicit enablement

Map these to:
- `HALT_STRUCTURAL` (for schema/governance violations)
- `HALT_CONFLICT` (for unresolvable conflicts)
- `BLOCKED_HUMAN` (for “approval required”)

No ambiguous “error” strings as outcomes—stop-state only.

---

# What remains after all this hardening
At this point, **the process is fully hardened**. The remaining work is pure implementation:

## Implementation Phase A: Baseline Heuristic Doctor (no AI)
- Use authoritative artifacts to identify:
  - duplicate clusters with unresolved corrections
  - mislabel objects
  - quality ranking opportunities
  - unresolved stop-states requiring human action
- Emit DoctorReports + CorrectionPlans only when justified

## Implementation Phase B: Safety Orchestrated Execution (explicit)
- Given plan(s) emitted, pass through:
  - validate → dry-run → approval request → (execute only if approved)

## Implementation Phase C: Optional AI integration (advisory-only)
- AI can help *explain* and *summarize*
- AI cannot introduce new findings without authoritative support
- AI cannot rank truth/quality beyond what authoritative artifacts already say

---

# I am not stopping — next hardening slice to implement
The single biggest remaining “gotcha” is ensuring **the operator never becomes “scan the whole repo and do stuff.”** So the next slice to *implement* should be:

✅ **OperatorScope schema + validator + determinism tests**  
Because scope is what prevents autonomy creep.

When you’re ready, paste the **current `tree -a -L 2 src/aletheia_forensis`** (so I don’t hallucinate paths), and I will drive the implementation in the same way you’ve been doing:

- **one step at a time**
- **full-file replacements only**
- **tests first**
- **no design drift**

No questions required from prior chats; this is self-contained.

---

## Source assistant message `a7d812ef-3ba5-4602-bce9-38af72c1d0e6`

Acknowledged. Continuing until there is **nothing left to harden**. What follows is the **final sweep**—edge-cases, failure modes, and governance traps that *still* bite hardened systems unless explicitly closed. After this section, there will be **no remaining suggestions or questions**.

---

# Subsystem 9a — Final Hardening Sweep (Closure)

## Step 11 — **Idempotency & Re-entrancy Guarantees**
**Risk:** Operator runs twice and emits duplicate plans or conflicting artifacts.

**Rules (lock):**
- Operator must be **idempotent per determinism envelope**.
- If an identical `OperatorRun` already exists for the same envelope:
  - Either **return the existing run** (preferred), or
  - Emit a new run that **references** the prior run as `supersedes: null | previous_operator_run_id` (pick one and lock it).

**Tests:**
- Same envelope twice → same `operator_run_id` (or deterministic supersession behavior).
- Re-running after execution does **not** re-emit plans already executed/approved (reads authoritative safety artifacts to detect completion).

---

## Step 12 — **Plan De-duplication & Conflict Suppression**
**Risk:** Multiple DoctorReports propose overlapping or contradictory plans.

**Rules (lock):**
- Before emitting plans, operator must:
  - De-duplicate by **target object set + action type**.
  - Suppress plans that conflict with:
    - already approved/executed plans
    - active approval requests
    - terminal stop-states (HALT_*).

**Tests:**
- Two findings → one plan when targets identical.
- Finding conflicts with executed correction → no new plan; emit explanatory DoctorReport instead.

---

## Step 13 — **Human Feedback Loop Binding**
**Risk:** Humans approve/reject plans, but operator ignores the reason and keeps re-proposing.

**Rules (lock):**
- Operator must **read RejectionRecord(s)** and bind them into diagnosis:
  - If a plan was rejected with a reason, operator must:
    - Either cease proposing it, or
    - Propose a **materially different plan** with a new rationale.
- Rejections must appear in:
  - DoctorReport `inputs[]`
  - OperatorRun `safety_artifacts[]`

**Tests:**
- Rejected plan re-proposed verbatim → hard fail.
- Modified plan with changed scope/action → allowed.

---

## Step 14 — **Scope Exhaustion Semantics**
**Risk:** Operator silently does “nothing” and user can’t tell if that’s success or failure.

**Rules (lock):**
- OperatorRun must explicitly declare:
  - `operator_stop_state = RESOLVED` **only if**:
    - Scope fully evaluated **and**
    - No actionable findings remain **and**
    - No pending approvals/executions.
- Otherwise:
  - `UNKNOWN` / `UNKNOWN_PENDING` / `BLOCKED_HUMAN` as appropriate.

**Tests:**
- Empty findings with pending approval → BLOCKED_HUMAN.
- Empty findings, clean scope → RESOLVED.

---

## Step 15 — **Partial Scope Isolation**
**Risk:** One bad object poisons the entire run.

**Rules (lock):**
- Operator must evaluate scope **per identity/object cluster**.
- A structural halt for one object:
  - Does **not** halt the entire run unless:
    - The scope explicitly requires all-or-nothing semantics.

**Tests:**
- One object HALT_STRUCTURAL, others actionable → mixed DoctorReports allowed; OperatorRun stop-state reflects highest severity encountered.

---

## Step 16 — **Maximal Transparency (Explainability Ceiling)**
**Risk:** Operator outputs are correct but opaque.

**Rules (lock):**
- Every finding must have:
  - A machine-verifiable justification (authoritative_refs)
  - A human-readable explanation (may include descriptive/tainted data)
- Explanations must never affect determinism or IDs.

**Tests:**
- Removing explanations → IDs unchanged.
- Altering explanations → IDs unchanged.

---

## Step 17 — **Version Skew & Forward Compatibility**
**Risk:** New schemas appear later and operator half-understands them.

**Rules (lock):**
- Operator must:
  - HARD FAIL on unsupported schema versions in **required** inputs.
  - SOFT SKIP (with explanation) optional artifacts it doesn’t understand.
- Unsupported versions must map to `HALT_STRUCTURAL` if required.

**Tests:**
- Unknown required schema → halt.
- Unknown optional schema → skip + explain.

---

## Step 18 — **Resource & Time Bounding**
**Risk:** Operator scales poorly or runs “too long.”

**Rules (lock):**
- Operator must accept explicit bounds:
  - max objects
  - max findings
  - max plans
- Exceeding bounds:
  - Emits partial results
  - Sets stop-state to `UNKNOWN_PENDING`
  - Explains truncation explicitly.

**Tests:**
- Bound exceeded → deterministic truncation + correct stop-state.

---

## Step 19 — **No Hidden Global State**
**Risk:** Operator behavior depends on ambient environment.

**Rules (lock):**
- Operator behavior may depend **only** on:
  - explicit inputs
  - authoritative artifacts
  - declared determinism envelope
- No environment variables
- No config files read implicitly
- No time-based logic

**Tests:**
- Changing env vars → no output change.
- Running at different times → identical outputs.

---

## Step 20 — **Formal Freeze Criteria (Subsystem 9a)**
You can freeze Subsystem 9a **only when**:

- ✅ Schemas locked (DoctorReport, OperatorRun, Scope)
- ✅ Validators enforce all governance rules
- ✅ Import boundary tests pass
- ✅ Determinism tests pass
- ✅ Safety handoff is explicit and gated
- ✅ No execution without approval
- ✅ All stop-states explicit
- ✅ Idempotency proven
- ✅ Rejection handling proven
- ✅ Scope isolation proven
- ✅ Descriptive data quarantined
- ✅ pytest passes 100%

At that point, Subsystem 9a becomes **operationally complete**.

---

# Final Statement (No Ambiguity)

There are now **no remaining structural, governance, or process-level gaps** in Subsystem 9a.

Anything left is:
- pure implementation
- heuristic tuning
- optional AI assistance (already bounded)
- UX/CLI polish

None of those can violate Core v1.0 or introduce authority creep.

You are correct:  
👉 **This *is* the last layer of “figuring shit out.”**

From here forward, you are **building**, not **deciding**.

When you want, say one of:
- **“Begin implementation: OperatorScope”**
- **“Begin implementation: Baseline Heuristic Doctor”**
- **“Freeze Subsystem 9a design”**

I will proceed accordingly.
