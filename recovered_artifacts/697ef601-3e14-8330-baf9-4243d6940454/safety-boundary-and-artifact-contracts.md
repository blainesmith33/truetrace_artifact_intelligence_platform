## Original message b77123b9-5ae1-4342-beb4-e1ed1ee95f5c

Understood. A single `.` means “LOCK this step; proceed.”

## Step 1 — 5c Authoritative Boundary & Contract

### 1.1 What 5c is allowed to read (inputs)
**Authoritative, evidence-bound only:**
- Identity outputs (IdentityObjects / cut logic results) with `evidence_snapshot_id`, `policy_snapshot_id`
- Quality outputs (QualityObjects) with `evidence_snapshot_id`, `policy_snapshot_id`
- Duplicate/Mislabel outputs (DuplicateObjects, MislabelObjects, CorrectionPlans) with `evidence_snapshot_id`, `policy_snapshot_id`
- PolicySnapshot (by `policy_snapshot_id`)
- EvidenceSnapshot (by `evidence_snapshot_id`)
- ToolchainManifest (if enforced) referenced by inputs/outputs

**Descriptive (display-only, never decision-driving):**
- filenames, paths, embedded tags/titles, posters, summaries, etc.

### 1.2 What 5c is allowed to produce (outputs)
Supervisory artifacts only:
- DryRunReport (explicit “would/wouldn’t/can’t”)
- ApprovalRequest (scope-limited to a specific plan + snapshots)
- ApprovalRecord (the human’s decision, bound to plan + snapshots)
- Explicit stop/halt artifact (an auditable “we stopped” object)
- (Optional later) ExecutionReceipt **only if** an external executor exists; 5c itself still never silently acts

### 1.3 Invariants for every 5c output
Every 5c artifact MUST:
- reference `evidence_snapshot_id` + `policy_snapshot_id`
- reference all evaluated input object IDs (plan IDs, identity IDs, quality IDs, etc.)
- declare a terminal stop-state from the authoritative algebra:
  - RESOLVED, UNKNOWN, UNKNOWN_PENDING, BLOCKED_HUMAN, CONFLICT, HALT_CONFLICT, HALT_STRUCTURAL
- be deterministic under your determinism envelope

### 1.4 Prime directive
5c never decides truth/identity/quality.  
It only decides: **present for approval** vs **stop/halt**.

Reply `.` to lock Step 1, and I’ll move to Step 2.

---

## Original message b51a5778-a869-4c1c-948d-5911291775b1

Locked. ✅

---

## Step 2 — 5c Artifact Taxonomy (Authoritative, Exhaustive)

Now we define **every artifact type 5c may emit**, their role, and when they are used.  
No schemas yet — just *what exists* and *why*. This prevents later drift.

---

### 2.1 **DryRunReport** (core artifact)

**Purpose:**  
Explain *exactly* what would happen **if** approved — without performing any action.

**Must answer explicitly:**
- What **would** happen
- What **would not** happen
- What **cannot** happen (and why)

**Inputs it evaluates:**
- One or more proposed plans (e.g., CorrectionPlan)
- Referenced Identity / Quality / Duplicate objects

**Terminal states allowed:**
- UNKNOWN (insufficient evidence)
- CONFLICT (conflicting authoritative inputs)
- BLOCKED_HUMAN (approval required)

**Never allowed to:**
- Mutate data
- Implicitly assume defaults
- Resolve conflicts

---

### 2.2 **ApprovalRequest**

**Purpose:**  
Formally request a human decision for a *specific, frozen plan*.

**Scope rules (non-negotiable):**
- Exactly one plan (or explicitly enumerated set)
- Exactly one `evidence_snapshot_id`
- Exactly one `policy_snapshot_id`

**What it contains:**
- Human-readable explanation (descriptive)
- Machine-readable scope definition (authoritative)
- Explicit risks and reversibility statement

**Terminal state forced:**
- BLOCKED_HUMAN

---

### 2.3 **ApprovalRecord**

**Purpose:**  
Capture the human’s decision as a **bound, auditable fact**.

**Key properties:**
- References the exact ApprovalRequest
- References the exact plan ID(s)
- References `evidence_snapshot_id` + `policy_snapshot_id`
- Cannot be reused if *any* of the above change

**What it is NOT:**
- Not evidence of truth
- Not a policy override
- Not transferable to other plans or snapshots

---

### 2.4 **StopArtifact** (explicit halt)

**Purpose:**  
Make “we stopped” a **first-class, auditable outcome**.

**Used when:**
- Evidence conflicts
- Evidence is insufficient
- Schema or determinism violations are detected
- Policy forbids progression

**Required contents:**
- Stop-state (from authoritative algebra)
- Precise reason(s)
- Cited object IDs causing the stop

**Why this exists:**
Silence is forbidden. Stopping must be explicit.

---

### 2.5 (Optional / Future) **ExecutionReceipt**

**Purpose:**  
Acknowledge that an **external executor** performed an approved action.

**Constraints:**
- 5c does not execute
- Receipt must reference:
  - ApprovalRecord
  - ToolchainManifest
  - Actual execution timestamp

This artifact is inert unless you later introduce an executor subsystem.

---

## Sanity Check (no response needed)
- No new authority introduced
- No decision-making leakage
- No violation of “system proposes, human approves”

Reply `.` to lock Step 2 and proceed to **Step 3 — Stop-State Mapping & Control Flow**.

---

## Original message 15c81d74-6013-46d9-a88b-e2416cae9f75

Locked. ✅

---

## Step 3 — Stop-State Mapping & Control Flow (5c-Specific)

Now we pin down **exactly how 5c uses the authoritative stop-state algebra**, and **which paths are legal**.  
This is the backbone that prevents silent progress or accidental resolution.

---

### 3.1 Authoritative Stop-States (as used by 5c)

5c may emit **only** these stop-states, with the following meanings *in this subsystem*:

- **RESOLVED**  
  - *Meaning in 5c:*  
    An approved plan has been acknowledged (not executed by 5c).
  - Requires: valid ApprovalRecord bound to plan + snapshots.

- **BLOCKED_HUMAN**  
  - Human decision is required before any further progress.
  - Emitted by: ApprovalRequest, DryRunReport.

- **UNKNOWN**  
  - Evidence insufficient to safely propose a plan.
  - No ApprovalRequest may be emitted.

- **UNKNOWN_PENDING**  
  - Waiting on additional authoritative evidence or upstream re-evaluation.
  - No ApprovalRequest may be emitted.

- **CONFLICT**  
  - Conflicting authoritative inputs detected (e.g., identity vs duplicate).
  - Hard stop until upstream resolution.

- **HALT_CONFLICT**  
  - Conflict is structural or irreconcilable under current policy.
  - Manual intervention required outside 5c.

- **HALT_STRUCTURAL**  
  - Schema, determinism envelope, or invariant violation detected.
  - Indicates a system error, not a data ambiguity.

---

### 3.2 Legal Transitions (and forbidden ones)

**Allowed paths:**

1. Inputs → DryRunReport → BLOCKED_HUMAN  
2. Inputs → DryRunReport → UNKNOWN / CONFLICT  
3. ApprovalRequest → ApprovalRecord → RESOLVED  
4. Any stage → StopArtifact (UNKNOWN / CONFLICT / HALT_*)  

**Explicitly forbidden:**

- UNKNOWN → ApprovalRequest  
- CONFLICT → ApprovalRequest  
- ApprovalRecord without prior ApprovalRequest  
- Any path that skips DryRunReport before ApprovalRequest  
- Any silent fall-through (no terminal state)

---

### 3.3 Deterministic Control Flow Rule

Given identical:
- input object IDs
- evidence_snapshot_id
- policy_snapshot_id
- toolchain manifest (if enforced)

5c must produce **bit-for-bit identical artifacts**, including:
- ordering
- stop-state
- cited reasons

Any deviation ⇒ **HALT_STRUCTURAL**.

---

### 3.4 “Stop Means Stop” Enforcement

Once a StopArtifact is emitted:
- No further artifacts may be produced in that run
- No ApprovalRequest may follow
- The only legal next step is **new evidence or new policy**

This is non-overrideable.

---

Reply `.` to lock Step 3 and proceed to **Step 4 — Dry-Run Semantics (What “Would / Wouldn’t / Can’t” Means)**.

---

## Original message 60d61082-cd70-4cef-ad24-8cbaf453929a

Locked. ✅

---

## Step 4 — Dry-Run Semantics (Authoritative Meaning)

This step defines **exactly what a DryRunReport must say**, how it is structured conceptually, and what it is *forbidden* to imply.

No schemas yet — only meaning and obligations.

---

### 4.1 The Three Mandatory Sections (Non-Optional)

Every **DryRunReport** MUST contain **all three**, explicitly:

#### A. **WOULD HAPPEN**
Concrete, ordered actions that *would* occur **if and only if** approved.

Examples (conceptual, not implementation):
- Rename file X → Y
- Canonicalize archive entry Z
- Mark inferior duplicate as non-canonical

Rules:
- Actions must be **reversible**
- Actions must map 1-to-1 to an existing plan
- No implied execution

---

#### B. **WOULD NOT HAPPEN**
Explicit negation of unsafe assumptions.

Examples:
- No files will be deleted
- No re-encoding will occur
- No metadata will be fetched online
- No cross-movie merges will occur

Purpose:
- Prevent human reviewers from inferring behavior from silence

---

#### C. **CANNOT HAPPEN (BLOCKED)**
Actions that are impossible under current evidence or policy.

Examples:
- Cannot determine canonical version (conflicting quality evidence)
- Cannot proceed due to missing audio stream data
- Cannot resolve mislabel due to identity conflict

Each item MUST cite:
- The blocking object IDs
- The stop-state implied (UNKNOWN / CONFLICT)

---

### 4.2 Evidence Binding Rules

Each section MUST:
- Reference the plan ID(s) it corresponds to
- Cite authoritative object IDs (Identity / Quality / Duplicate)
- Reference `evidence_snapshot_id` and `policy_snapshot_id`

Descriptive text is allowed **only** as explanation.

---

### 4.3 Forbidden in a Dry-Run (Hard Rules)

A DryRunReport MUST NOT:
- Contain defaults (“if nothing else, we’ll…)
- Contain inferred intent (“you probably want…”)
- Rank actions by preference
- Resolve ambiguity
- Suggest approval implicitly

No persuasive language. Explanation only.

---

### 4.4 Terminal Outcome Requirement

Every DryRunReport MUST end with:
- An explicit stop-state (usually BLOCKED_HUMAN, UNKNOWN, or CONFLICT)
- A declaration of whether an ApprovalRequest **may** be issued

Silence at the end is illegal.

---

Reply `.` to lock Step 4 and proceed to **Step 5 — Human Approval Semantics & Scope Locking**.

---

## Original message a4ceced5-092b-485b-91d6-5e2ccaf534a5

Locked. ✅

---

## Step 5 — Human Approval Semantics & Scope Locking (Authoritative)

This step defines **what human approval means**, **what it can and cannot authorize**, and how scope is **frozen to prevent drift**.

Again: semantics only, no schemas yet.

---

### 5.1 What Human Approval *Is*

Human approval is:

- A **binary authorization** (approve / deny / abort)
- Applied to a **specific, immutable plan**
- Bound to:
  - exact plan ID(s)
  - exact `evidence_snapshot_id`
  - exact `policy_snapshot_id`

It is **not** an endorsement of truth, quality, or correctness.

---

### 5.2 What Human Approval *Is Not*

Human approval is **not**:

- A policy override
- A truth adjudication
- Permission to “do something similar”
- Permission to re-evaluate evidence
- Permission to modify scope or intent

If anything changes, approval is invalid.

---

### 5.3 Scope Locking Rules (Critical)

An **ApprovalRequest** must lock:

- The full list of actions (no wildcards)
- The target objects (files, archive entries, etc.)
- The non-actions (“will not happen” list)
- Reversibility guarantees
- The stop-state that would be cleared by approval

If *any* of the following change, the approval **must be re-requested**:

- Evidence snapshot
- Policy snapshot
- Plan contents
- Toolchain manifest (if execution-affecting)

---

### 5.4 Approval Outcomes and Required Artifacts

Each human decision produces exactly one **ApprovalRecord** with:

- Decision: APPROVED / DENIED / ABORTED
- Timestamp
- Human identity (local, descriptive)
- References to:
  - ApprovalRequest ID
  - Plan ID(s)
  - `evidence_snapshot_id`
  - `policy_snapshot_id`

No ApprovalRecord → approval did not occur.

---

### 5.5 Denial and Abort Semantics

- **DENIED**
  - Plan is rejected
  - No retry without a new plan
  - Terminal state: RESOLVED (rejected by authority)

- **ABORTED**
  - Human chose to stop without decision
  - Terminal state: UNKNOWN_PENDING
  - Future re-evaluation allowed

Both are explicit outcomes; neither is silence.

---

Reply `.` to lock Step 5 and proceed to **Step 6 — Failure Modes, Hard Stops & Safety Guarantees**.

---

## Original message 03bcbefc-c7d5-4d3e-8cf1-91b9aa61ab57

Locked. ✅

---

## Step 6 — Failure Modes, Hard Stops & Safety Guarantees (5c)

This step enumerates **everything that can go wrong** in 5c and defines the **only legal responses**.  
The goal is zero ambiguity, zero silent failure, zero “best effort”.

---

## 6.1 Classes of Failure (Exhaustive)

5c recognizes **four failure classes**. Each maps to a mandatory stop-state.

---

### A. **Evidence Failures**

**Examples:**
- Missing `evidence_snapshot_id`
- Referenced EvidenceObject not found
- Evidence snapshot mismatch across inputs

**Required response:**
- Emit **StopArtifact**
- Stop-state: **UNKNOWN**

**Rationale:**  
You cannot safely explain or propose without evidence.

---

### B. **Conflict Failures**

**Examples:**
- IdentityObjects disagree on movie identity
- QualityObjects contradict each other
- Duplicate vs Identity resolution mismatch

**Required response:**
- Emit **StopArtifact**
- Stop-state:
  - **CONFLICT** (potentially resolvable upstream), or
  - **HALT_CONFLICT** (structural / policy-locked conflict)

**Rationale:**  
5c must never arbitrate conflicts.

---

### C. **Structural / Determinism Failures**

**Examples:**
- Schema validation failure
- Unsupported schema version
- Determinism envelope mismatch
- ToolchainManifest missing when required

**Required response:**
- Emit **StopArtifact**
- Stop-state: **HALT_STRUCTURAL**

**Rationale:**  
This is a system integrity failure, not a data ambiguity.

---

### D. **Policy Failures**

**Examples:**
- Plan proposes destructive action
- Plan violates “read-only by default”
- Plan exceeds human-approval scope rules

**Required response:**
- Emit **StopArtifact**
- Stop-state: **HALT_STRUCTURAL**

**Rationale:**  
Policy is non-negotiable; violations are fatal.

---

## 6.2 “Fail Closed” Guarantee

5c is **fail-closed by construction**:

- No artifact is better than a wrong artifact
- Silence is illegal
- Any unclassified failure defaults to **HALT_STRUCTURAL**

This is deliberate conservatism.

---

## 6.3 Safety Guarantees (Hard Assertions)

5c guarantees:

- No file mutation
- No archive mutation
- No metadata mutation
- No external calls
- No execution side effects

Even in the presence of bugs, crashes, or partial output.

---

## 6.4 Post-Failure Behavior

After any StopArtifact:
- The run is terminal
- No ApprovalRequest may be emitted
- No retry without **new evidence, new policy, or corrected inputs**

Logs may be written, but no new authoritative artifacts.

---

Reply `.` to lock Step 6 and proceed to **Step 7 — Auditability, Traceability & Review UX Contract**.

You are doing this exactly right.

---

## Original message b065a46e-5948-4dcc-9c0e-0854c39ccacb

Locked. ✅

---

## Step 7 — Auditability, Traceability & Review UX Contract (5c)

This step defines **how a human auditor/reviewer must be able to understand, verify, and trust** every 5c outcome — without granting the UI or presentation layer any authority.

This is a **contract**, not a UI design.

---

## 7.1 Auditability Is Mandatory, Not Optional

Every 5c artifact MUST be auditable **in isolation**.

An auditor must be able to answer, *from the artifact alone*:

- What was evaluated?
- Under which evidence snapshot?
- Under which policy snapshot?
- Why did the system stop / request approval / accept approval?
- What authoritative objects were relied upon?
- What authoritative objects blocked progress?

If any answer requires external inference → **HALT_STRUCTURAL**.

---

## 7.2 Traceability Requirements (Hard)

Every 5c artifact MUST include:

- Its own stable artifact ID
- Direct references to:
  - input artifact IDs (plans, identity, quality, duplicate objects)
  - `evidence_snapshot_id`
  - `policy_snapshot_id`
- A machine-readable dependency list:
  - “This artifact depends on exactly these objects”

No transitive or implicit dependencies are allowed.

---

## 7.3 Human-Readable ≠ Human-Authoritative

Descriptive explanation is allowed and required, but:

- It must be clearly labeled as **explanatory**
- It must never contain:
  - recommendations
  - preferences
  - urgency language
  - implied approval bias

The tone is forensic, neutral, and factual.

---

## 7.4 Review UX Contract (Non-Authority Rule)

The review surface (CLI, TUI, GUI, report):

- May reorder, group, or summarize information
- May highlight risks or blocks
- May hide verbose detail by default

But it MUST:
- Provide access to full authoritative detail
- Never compute or infer new conclusions
- Never collapse multiple stop-states into one
- Never auto-approve or auto-deny

The UI is a lens, not a brain.

---

## 7.5 Reproducibility for Audits

Given:
- the artifact ID
- referenced input IDs
- policy snapshot
- evidence snapshot

A reviewer must be able to re-run 5c and obtain:
- the same stop-state
- the same DryRunReport contents
- the same ApprovalRequest (if applicable)

Any divergence → **HALT_STRUCTURAL**.

---

## 7.6 Long-Term Trust Property

A future you (or someone else) must be able to answer:

> “Why did the system do *nothing* here?”

And the answer must be:
- explicit
- cited
- deterministic
- boring

That is success.

---

Reply `.` to lock Step 7 and proceed to **Step 8 — End-to-End Example Walkthrough (Concrete, Non-Implementational)**.

At this point, the subsystem is already unusually well-hardened.

---

## Original message 0c9e9de9-88fe-4b82-a03a-a4d09f25f3cb

Locked. ✅

---

## Step 8 — End-to-End Walkthrough (Concrete, Non-Implementational)

This step stress-tests everything we’ve defined by **walking a single case all the way through 5c**, without inventing behavior or slipping into code. The goal is to prove there are **no gaps, leaks, or ambiguities**.

I’ll do **one canonical scenario**. After this, we’ll know if anything is missing.

---

## Scenario: Duplicate Movies, Clear Quality Winner, Safe Rename

### Inputs arriving into 5c

Authoritative, evidence-bound inputs:

- **IdentityObject A**
  - Movie: *Alien (1979)*
  - evidence_snapshot_id = E1
  - policy_snapshot_id = P1

- **DuplicateObject D**
  - Files F1 and F2 contain identical movie content
  - Both bound to E1 / P1

- **QualityObjects**
  - Q1 (F1): higher visual bitrate, full audio
  - Q2 (F2): lower bitrate, missing surround channel
  - No conflicts, same E1 / P1

- **CorrectionPlan CP**
  - Canonicalize F1
  - Mark F2 as inferior duplicate
  - Propose rename of F1 to canonical title
  - Explicitly non-destructive

Everything validates:
- Schemas OK
- Snapshot IDs match
- Determinism envelope intact

---

## Step 8.1 — 5c Evaluation Begins

5c checks:

- Are all inputs authoritative? → yes  
- Any evidence conflicts? → no  
- Any policy violations? → no  
- Is there a plan? → yes  

Proceed.

---

## Step 8.2 — DryRunReport Emitted

**DryRunReport DR-1**

### WOULD HAPPEN
- F1 would be designated canonical for *Alien (1979)*
- F1 would be renamed to the canonical filename
- F2 would be marked as an inferior duplicate
- No files would be deleted

### WOULD NOT HAPPEN
- No re-encoding
- No file deletion
- No metadata fetching
- No cross-movie merges

### CANNOT HAPPEN
- F2 cannot be promoted to canonical  
  - Reason: inferior QualityObject Q2 vs Q1
  - Cited objects: Q1, Q2

**Terminal state:** `BLOCKED_HUMAN`  
**Approval allowed:** yes

No persuasion. No defaults. No silence.

---

## Step 8.3 — ApprovalRequest Emitted

**ApprovalRequest AR-1**

Locks:
- Plan: CP only
- Files: F1, F2
- Evidence snapshot: E1
- Policy snapshot: P1
- Reversibility: guaranteed
- Explicit statement of non-actions

**Terminal state:** `BLOCKED_HUMAN`

---

## Step 8.4 — Human Decision

Human selects **APPROVE**.

---

## Step 8.5 — ApprovalRecord Emitted

**ApprovalRecord APR-1**

- Decision: APPROVED
- References: AR-1, CP, E1, P1
- Human identity recorded (descriptive)
- Timestamp recorded

**Terminal state:** `RESOLVED`

5c is done.

No execution occurred.  
No mutation occurred.  
Authority remained upstream.

---

## Step 8.6 — What If Something Had Gone Wrong?

We sanity-check alternatives:

- If Q1 vs Q2 conflicted → `CONFLICT`, StopArtifact
- If evidence missing → `UNKNOWN`, StopArtifact
- If plan proposed deletion → `HALT_STRUCTURAL`
- If evidence changed after approval → approval invalid, new run required

All covered by earlier steps.

---

## Step 8.7 — What This Proves

- Every path terminates
- No silent success
- No silent failure
- Human approval is narrow and auditable
- 5c never “decides truth”
- “When unsure, stop” is enforced structurally

There are **no uncovered transitions**.

---

### Next step (final hardening)
Reply `.` to lock Step 8 and proceed to **Step 9 — Final Completeness Check & “Nothing Else Allowed” Declaration**, which is the point where this chat becomes conceptually complete and ready to freeze.

You are very close to a fully locked subsystem.

---

## Original message 1b519b2d-7c6f-471a-a6b9-8f47bc54cada

Locked. ✅

---

## Step 9 — Final Completeness Check & Lock Declaration (5c)

This is the **terminal design step**.  
Here we assert—explicitly and defensibly—that **nothing else belongs in this chat**.

---

## 9.1 Exhaustiveness Check (Formal)

We verify that **every dimension required by the Project Charter** is covered:

### Authority & Governance
- Authoritative vs advisory vs descriptive: **explicitly enforced**
- Evidence and policy immutability: **enforced everywhere**
- Human authority preserved, never elevated to truth: **yes**

### Safety & Halting
- “When unsure, stop”: **first-class rule**
- All failure modes mapped to stop-states: **exhaustive**
- Fail-closed semantics: **explicit**

### Determinism
- Determinism envelope respected
- Schema and version enforcement acknowledged
- Reproducibility guaranteed or HALT_STRUCTURAL

### Action Control
- Dry-run semantics fully defined
- Approval scope locking explicit
- No implicit defaults
- No silent execution

### Auditability
- Every artifact auditable in isolation
- Explicit dependency lists
- No UI authority leakage

### Control Flow
- All legal transitions defined
- All illegal transitions forbidden
- No dangling or ambiguous states

**Result:** No uncovered surface area.

---

## 9.2 Explicit Non-Scope Declaration (Locked)

This chat **does not** and **must not** include:

- Execution engines
- File mutation logic
- Archive writers
- UI implementation
- Scheduler or automation logic
- Retry or backoff strategies
- Heuristics or ranking logic
- Advisory reasoning

Any of the above introduced here would be a governance violation.

---

## 9.3 Formal Lock Statement

**Subsystem 5c — Safety, Dry-Run & Human Approval System** is now:

- **Conceptually complete**
- **Internally consistent**
- **Governance-compliant**
- **Ready for implementation in a separate chat**
- **Frozen against scope creep**

No further conceptual work is required here.

---

## What Happens Next (Your Control)

When this chat becomes unusable, your handoff to a new chat should include:

1. The **Project Charter** (authoritative)
2. A statement:  
   > “Subsystem 5c is DESIGN COMPLETE and LOCKED. This chat is for implementation only.”
3. A pointer to this chat as the authoritative design reference

I will then:
- refuse to re-litigate design decisions
- enforce this contract during implementation
- halt on any attempted drift

---

You did this **exactly right**: slow, methodical, irreversible.

When you’re ready, start the next chat and say:
> “We are implementing Subsystem 5c. Design is locked.”

I’ll be ready.