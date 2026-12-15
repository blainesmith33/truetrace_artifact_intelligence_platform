# Historical source — safety-governance-patches.md

## 325174b7-0222-4116-bd09-466b7d136207

Subsystem 5 Patch (Safety, Dry-Run & Human Approval)
Add: Plan Hash + Evidence Snapshot Binding (Strict)

ApprovalRecord must bind:

plan_id + plan_hash

evidence_snapshot_ids[]

policy_snapshot_id

Add: Invalidation Rule

Any evidence object or policy snapshot change invalidates approval.

Add: RejectionRecord Requirement

If plan fails validation/dry-run/approval ⇒ must emit a structured rejection.

Add: Execution Is Optional/Future

Reinforce that this subsystem governs and does not necessarily execute.

---

## 1f96d6a5-2b72-4057-97bb-eb41de8de5d5

Understood. Below is a clean, “drop-in” patch section for **Subsystem 5 (Safety, Dry-Run & Human Approval)** that implements all four items as hard requirements, with forensic-grade traceability and deterministic invalidation semantics.

---

## Subsystem 5 Patch: Safety, Dry-Run & Human Approval

### Add: Plan Hash + Evidence Snapshot Binding (Strict)

**Rule (LOCKED):** No approval is valid unless it cryptographically binds *exactly* the plan being approved to the *exact* evidence and policy context used to generate it.

**ApprovalRecord MUST bind:**

- `plan_id` (stable identifier)
- `plan_hash` (content hash of the canonical Plan object)
- `evidence_snapshot_ids[]` (ordered, unique list)
- `policy_snapshot_id` (single authoritative policy version)

**Normative requirements:**

1. `plan_hash` MUST be computed over the **canonical, normalized, deterministic serialization** of the Plan object.
2. `evidence_snapshot_ids[]` MUST reference immutable snapshots (not mutable “latest” pointers).
3. `policy_snapshot_id` MUST reference the exact policy snapshot used for:
   - scoring, penalties, tie-breakers
   - gating rules (what actions are even allowed)
   - approval ritual requirements (heightened confirmations, etc.)
4. `ApprovalRecord` MUST be invalid if any referenced snapshot cannot be retrieved.

**Minimum required fields (LOCKED):**

- `approval_id` (unique)
- `plan_id`
- `plan_hash`
- `evidence_snapshot_ids[]`
- `policy_snapshot_id`
- `approved_by` (human identifier or local operator label)
- `approved_at` (timestamp)
- `approval_method` (typed phrase / UI action / hardware key / etc.)
- `approval_scope` (MUST be “this plan only”)
- `notes` (optional, but permitted)

---

### Add: Invalidation Rule

**Rule (LOCKED):** Approvals do not “carry forward.” They are valid only for the exact evidence and policy context they were generated under.

Approval MUST be treated as **INVALID** if any of the following change relative to what is bound in the `ApprovalRecord`:

- Any referenced **EvidenceObject** changes content, hash, extractor version, or is replaced
- Any referenced **Evidence Snapshot** is missing, altered, or reordered
- The **PolicySnapshot** changes (including penalties, thresholds, allowed actions, or schema)

**Operational semantics:**

- If invalidation triggers at any stage (validation, dry-run, or execution), the system MUST:
  1. halt the lifecycle immediately
  2. emit a structured `RejectionRecord` (see below)
  3. require a new approval for the newly-generated plan

**No exceptions.** Even “equivalent” evidence does not preserve approval unless it is byte-identical under the same snapshot IDs and hashes.

---

### Add: RejectionRecord Requirement

**Rule (LOCKED):** Any failure at validation, dry-run, or approval MUST emit a structured, reviewable rejection artifact. Silent halts are forbidden.

A `RejectionRecord` MUST be emitted when:

- plan validation fails
- dry-run fails or produces unexpected deltas
- approval is missing, ambiguous, expired, or invalidated
- conflicts exist in evidence or policy constraints block action
- reversibility cannot be guaranteed

**Minimum required fields (LOCKED):**

- `rejection_id` (unique)
- `stage` ∈ `{VALIDATION, DRY_RUN, APPROVAL, EXECUTION_GUARD}`
- `plan_id` (if available)
- `plan_hash` (if available)
- `evidence_snapshot_ids[]` (if available)
- `policy_snapshot_id` (if available)
- `reason_code` (enumerated, stable)
- `reason_human` (human-readable explanation)
- `blocking_constraints[]` (explicit list of violated rules)
- `evidence_refs[]` (IDs of evidence objects relevant to the rejection)
- `timestamp`

**Determinism requirement:**
Given the same plan, evidence snapshots, and policy snapshot, the system MUST produce the same `reason_code` and the same `blocking_constraints[]` ordering.

---

### Add: Execution Is Optional/Future

**Rule (LOCKED):** Subsystem 5 is a **governor**, not an actor.

It MUST:

- enforce lifecycle gates (analysis → proposal → dry-run → approval → optional execution)
- refuse progression when constraints are unmet
- record approvals and rejections deterministically

It does **not** inherently imply the system will execute filesystem changes.

**Execution may be:**
- absent (human executes manually using the plan)
- implemented later (separate executor subsystem), but still fully governed by Subsystem 5

**Non-negotiable boundary:**
If execution exists, it MUST NOT be reachable except through Subsystem 5’s validated, dry-run, explicitly approved pathway.

---

## Additional hardening suggestions for Subsystem 5 (high value)

1. **Canonical serialization spec (LOCKED):** define the exact serialization format used to compute `plan_hash` (field order, float formatting, stable sorting rules, etc.).
2. **Approval “ritual” schema:** require typed confirmation containing:
   - `plan_hash` prefix (e.g., first 12 chars)
   - explicit verb (“APPROVE RENAME PLAN …”)
   This prevents approving the wrong plan in a UI.
3. **Two-phase execution guard:** even after approval, executor must re-verify:
   - evidence snapshot hashes still match
   - policy snapshot matches
   - target filesystem paths still exist and are unchanged (optional but recommended)

---

If you want the strictest possible version, the next patch I would add is:

**“Plan Deterministic Normal Form (PDNF)”** — the locked canonicalization rules for plan hashing, plus a test harness that proves two independently generated plans hash identically when semantically identical.

Say “add PDNF” and I’ll write it in the same locked, drop-in format.

---

## d52b0b28-3026-4ef3-b28d-d048a43d08a6

Subsystem 5 (Safety, Dry-Run & Human Approval)
Add: Quality-Related Guardrails (LOCKED)

Subsystem 5 MUST enforce that no destructive plan is eligible unless:

comparisons used policy_snapshot_id explicitly recorded

all referenced QualityObjects include:

evidence_ids, evidence_gap_ids

extractor hashes

deterministic closure hash (or equivalent provenance)

comparison outcome is one of:

WINNER/LOSER (safe to proceed if human approves)

INDISTINGUISHABLE/UNKNOWN (must be escalated; default block)

Add: Hard Error Escalation (LOCKED)

If Subsystem 3 emits:

PQ_MONOTONICITY_VIOLATION

SUBSYS3_FORBIDDEN_INPUT

SUBSYS3_NONDETERMINISTIC_INPUT

EC_POLICY_INCONSISTENT

Then Subsystem 5 MUST:

block any plan affecting that identity scope

require explicit human acknowledgement of the failure object IDs before proceeding

This keeps monotonicity violations from being “worked around.”

---

## acbfcb07-1e97-4204-ae19-7a40dc0619e4

## Subsystem 5 Patch: Quality-Related Guardrails (LOCKED)

### Purpose
Subsystem 5 MUST treat Quality assessment artifacts as **execution-critical prerequisites** for any plan whose justification depends on “better/worse,” “keep/replace,” “dedupe by quality,” or any quality-based tie-break.

This patch makes quality provenance and outcome semantics enforceable gates, not advisory context.

---

## 1) Eligibility Gate for Destructive Plans (LOCKED)

**Rule (LOCKED):** No plan containing any destructive action is eligible to proceed to approval unless all quality-related prerequisites are satisfied.

**Definition: destructive action**
Any plan step that results in irreversible loss of user data *or* increased risk of loss, including (at minimum):

- delete / purge / truncate
- overwrite
- lossy transcode / downmix
- “replace existing best” by deleting or moving to quarantine without guaranteed reversal
- any compound operation where rollback is not guaranteed to restore original bytes

(Non-destructive actions like “rename,” “move within same filesystem,” or “tag” are only exempt if reversibility is proven and recorded; see existing reversibility rules.)

---

## 2) Required Quality Provenance for Any Quality-Based Decision (LOCKED)

**Rule (LOCKED):** If a plan step is justified by a quality comparison (explicitly or implicitly), Subsystem 5 MUST verify that the comparisons were performed under an explicitly recorded `policy_snapshot_id`.

**Requirement:**
- The comparison set used to justify the plan MUST include `policy_snapshot_id` and Subsystem 5 MUST confirm it equals the plan’s bound `policy_snapshot_id`.

If mismatch: **hard block** with `RejectionRecord.reason_code = POLICY_SNAPSHOT_MISMATCH`.

---

## 3) QualityObject Completeness Gate (LOCKED)

**Rule (LOCKED):** For every identity scope affected by the plan, **all referenced QualityObjects** MUST meet the minimum provenance fields below. If any is missing, the plan is **ineligible**.

Each referenced `QualityObject` MUST include:

- `evidence_ids[]` (positive supporting evidence)
- `evidence_gap_ids[]` (explicit missing/failed probes or unresolved gaps)
- `extractor_hashes` (at minimum: `extractor.binary_hash`, `extractor.config_hash`; platform fingerprint if declared platform-sensitive)
- `deterministic_closure_hash` (or equivalent): a single hash that commits to the full closure of:
  - evidence objects used
  - extractor versions/configs
  - normalization rules
  - policy snapshot
  - deterministic serialization rules for the quality computation inputs

**Enforcement:**
- Subsystem 5 MUST validate that `deterministic_closure_hash` is present and that all referenced evidence IDs resolve to immutable evidence objects within the bound evidence snapshot set.
- If `evidence_gap_ids[]` is non-empty, Subsystem 5 MUST treat it as a **negative decision signal** and require the comparison outcome rules below to authorize any destructive plan (i.e., you cannot “paper over” gaps).

---

## 4) Comparison Outcome Gating (LOCKED)

**Rule (LOCKED):** Subsystem 5 MUST gate destructive plans based on the comparison outcome semantics produced by Subsystem 3.

Permitted outcomes for proceeding to **human approval**:

- `WINNER` / `LOSER`
  - A destructive plan MAY be eligible only if it is consistent with a `WINNER/LOSER` relationship and all provenance gates pass.

Outcomes that MUST escalate and default-block:

- `INDISTINGUISHABLE`
- `UNKNOWN`

**Default action:**
If any quality-based decision relies on `INDISTINGUISHABLE` or `UNKNOWN`, Subsystem 5 MUST:

- mark the plan **ineligible**
- emit a `RejectionRecord` with:
  - `reason_code = QUALITY_OUTCOME_NOT_ACTIONABLE`
  - `stage = VALIDATION` (or `APPROVAL` if discovered late)
  - `blocking_constraints[]` including:
    - `DEFAULT_BLOCK_ON_INDISITINGUISHABLE_OR_UNKNOWN`
  - `evidence_refs[]` including all relevant QualityObject IDs and comparison IDs

**Escalation path:**
The only allowed path forward is an explicit “human escalation” workflow (separate plan class) that results in either:
- additional evidence collection plan, or
- explicit non-destructive quarantine plan, or
- explicit manual adjudication (recorded) that changes nothing automatically.

---

# Subsystem 5 Patch: Hard Error Escalation (LOCKED)

## 5) Subsystem 3 Hard-Error Propagation (LOCKED)

**Rule (LOCKED):** Certain Subsystem 3 errors are *structural integrity failures* of the quality pipeline. Subsystem 5 MUST prevent downstream plans from using affected quality outputs as justification.

If Subsystem 3 emits any of the following (as an error object, failure object, or hard-error state):

- `PQ_MONOTONICITY_VIOLATION`
- `SUBSYS3_FORBIDDEN_INPUT`
- `SUBSYS3_NONDETERMINISTIC_INPUT`
- `EC_POLICY_INCONSISTENT`

Then Subsystem 5 MUST:

1. **Block** any plan affecting that **identity scope**.
   - “Identity scope” includes all files/versions/candidates participating in the comparison set or inheriting quality state from it.
2. Emit a `RejectionRecord` with:
   - `reason_code = SUBSYS3_HARD_ERROR_BLOCK`
   - `blocking_constraints[]` including the exact emitted error codes
   - `evidence_refs[]` listing the failure object IDs and any impacted QualityObject IDs
3. Require **explicit human acknowledgement** before any further plan affecting that scope is eligible.

---

## 6) Explicit Human Acknowledgement Requirement (LOCKED)

**Rule (LOCKED):** Acknowledgement is not approval. It is a recorded admission that the operator has seen the hard-error artifacts.

To proceed (with any plan touching that scope, destructive or not), Subsystem 5 MUST require an `AcknowledgementRecord` that binds:

- `ack_id`
- `policy_snapshot_id`
- `evidence_snapshot_ids[]`
- `scope_id` (identity scope identifier)
- `failure_object_ids[]` (MUST include all hard-error object IDs)
- `ack_by`
- `ack_at`
- `ack_method` (typed phrase / UI / key)
- `ack_statement` (must include the failure codes; cannot be blank)

**Enforcement:**
- Without this record, Subsystem 5 MUST reject any plan affecting that scope at `stage = VALIDATION` with `reason_code = ACK_REQUIRED_FOR_HARD_ERROR_SCOPE`.

**Safety rationale (normative):**
This prevents “working around” monotonicity or determinism violations by simply ignoring Subsystem 3’s failure states.

---

## 7) Deterministic Scope Mapping (LOCKED)

**Rule (LOCKED):** Subsystem 5 MUST be able to deterministically compute which identity scopes are impacted by a Subsystem 3 hard error.

Minimum mapping requirement:
- Each Subsystem 3 failure object MUST declare:
  - `scope_id` (identity scope)
  - `quality_object_ids[]` impacted
  - `comparison_ids[]` impacted (if applicable)

If missing: Subsystem 5 MUST treat as **global-quality integrity failure** and block all destructive plans until the mapping is repaired (fail-safe).

---

## Implementation Notes You Should Also Lock In (recommended)

To make the above enforceable without ambiguity, add one of these two locked conventions to Subsystem 3 and Subsystem 5 jointly:

1. **Scope ID Canon**
   - A stable, deterministic `scope_id` derived from IdentityObject ID(s) and CutDescriptor(s), not filenames.

2. **Quality Dependency Declaration**
   - Each Plan must declare `quality_dependencies[]` listing the QualityObject IDs and comparison IDs it relies on, so Subsystem 5 can validate coverage.

---

If you want, the next patch I would add (high value) is:

**“Non-Destructive Safe Harbor Plan Class”** — a formally allowed plan type for `UNKNOWN/INDISTINGUISHABLE` cases that only proposes reversible quarantine/tagging and evidence collection, never deletion. This keeps workflow moving without violating your default-block rule.

---

## 5a622242-a125-4af9-8768-9b380c309280

Subsystem 5 (Safety / Dry-Run / Human Approval)

Subsystem 1 introduced the canonical binding objects that approvals must reference:

Any ApprovalRecord affecting files MUST bind to:

evidence_snapshot_id

policy_snapshot_id

and the exact evidence_ids[] (or snapshot reference)

If evidence conflicts exist in snapshot: block plans by default

If integrity checks fail: block plans

This prevents someone from approving an action based on “whatever logs were visible at the time.”

---

## 2982570d-3832-457b-a51a-24f25fb047f0

## Subsystem 5 Patch: Canonical Evidence Binding for Approvals (LOCKED)

### Background
Subsystem 1 defines the authoritative, immutable binding primitives (`EvidenceSnapshot`, `EvidenceObject`, `PolicySnapshot`). Subsystem 5 MUST treat these as the only admissible foundation for approvals and action eligibility.

This patch prevents approvals based on transient UI/log visibility rather than a reproducible evidence set.

---

## 1) ApprovalRecord Evidence Binding Requirements (LOCKED)

**Rule (LOCKED):** Any `ApprovalRecord` that affects files (directly or indirectly) MUST bind to canonical evidence, not runtime logs, operator recollection, or non-canonical excerpts.

For any plan that touches files, the `ApprovalRecord` MUST include:

- `evidence_snapshot_id` (or `evidence_snapshot_ids[]` if the plan spans multiple immutable scopes)
- `policy_snapshot_id`
- Either:
  - `evidence_ids[]` (canonical-sorted), **or**
  - an explicit reference to the snapshot record that contains the canonical evidence set

**Normative constraints:**

1. `evidence_snapshot_id` MUST resolve to an immutable snapshot record produced by Subsystem 1.
2. If `evidence_ids[]` is provided, it MUST be:
   - canonically sorted
   - a subset of the evidence IDs contained in the referenced `EvidenceSnapshot`
3. If the plan spans multiple evidence snapshots, Subsystem 5 MUST bind them all and treat the plan as invalid if any snapshot is missing or fails integrity.

**Forbidden:** Approvals that bind only to:
- file paths
- filenames
- UI selections
- raw logs / excerpts
- “latest evidence”
- timestamps without snapshot IDs

If encountered: **hard reject**.

---

## 2) Default Block on Evidence Conflicts (LOCKED)

**Rule (LOCKED):** If the bound `EvidenceSnapshot` contains unresolved conflicts, Subsystem 5 MUST block plans by default.

**Definition: evidence conflict (minimum)**
Any condition in Subsystem 1’s snapshot metadata indicating:
- mutually exclusive authoritative claims remain unresolved
- conflicting probe outputs for the same claim under the same policy snapshot
- cross-evidence contradictions marked as `CONFLICT` / `MUTUAL_EXCLUSION` / equivalent

**Enforcement:**
- Subsystem 5 MUST refuse to progress beyond validation for any plan whose scope references a snapshot with conflicts, unless the plan is explicitly a **non-destructive conflict-resolution plan** (evidence collection, tagging, quarantine with rollback).
- For destructive plans: conflicts are a **hard block**.

`RejectionRecord` MUST include:
- `reason_code = EVIDENCE_CONFLICT_BLOCK`
- `evidence_snapshot_id(s)`
- conflict object IDs (or conflict descriptors) as `evidence_refs[]`
- `blocking_constraints[]` containing `DEFAULT_BLOCK_ON_CONFLICTING_EVIDENCE`

---

## 3) Default Block on Integrity Failure (LOCKED)

**Rule (LOCKED):** If Subsystem 1 integrity checks are failed or unknown for any bound snapshot, Subsystem 5 MUST block plans.

Integrity checks include (at minimum):
- evidence object hash verification
- snapshot closure verification (the snapshot deterministically commits to the evidence set + extractor/config/policy bindings)
- store accessibility / read consistency checks if specified by Subsystem 1

**Enforcement:**
- If integrity status is `FAILED` or `UNKNOWN`: **hard block**.
- Subsystem 5 MUST emit a `RejectionRecord` with:
  - `reason_code = EVIDENCE_INTEGRITY_BLOCK`
  - `stage = VALIDATION` (or `EXECUTION_GUARD` if discovered later)
  - `evidence_snapshot_id(s)` and relevant integrity failure object IDs

No approval may override integrity failure. The only allowed next step is an evidence repair/verification workflow.

---

## 4) Execution-Time Re-Verification Gate (LOCKED)

**Rule (LOCKED):** Even after approval, immediately before any optional execution step, Subsystem 5 MUST re-verify:

- `plan_hash` matches the approved `plan_hash`
- `policy_snapshot_id` matches the approved one
- `evidence_snapshot_id(s)` resolve and pass integrity checks
- if `evidence_ids[]` are bound, they still resolve and match the snapshot’s canonical set membership

If any mismatch: **invalidate approval and block** with a deterministic `RejectionRecord`:
- `reason_code = APPROVAL_INVALIDATED_BY_CONTEXT_CHANGE`
- include the mismatching fields and IDs

---

## 5) Deterministic Audit Implication (LOCKED)

**Rule (LOCKED):** Subsystem 5 audit records MUST be sufficient for a third party to reproduce what was approved without relying on “what was visible in logs at the time.”

Therefore:

- Any human-facing approval UI or command output MUST display:
  - `plan_hash` (at least a prefix)
  - `evidence_snapshot_id(s)`
  - `policy_snapshot_id`
- The `ApprovalRecord` MUST store the full binding values, not just display them.

---

## Resulting Safety Guarantee

With this patch, it becomes impossible to approve a plan on the basis of ephemeral logs, UI state, or “whatever evidence was around.” Approval is only valid when anchored to immutable evidence snapshots and the exact policy context that produced the plan.

If you want to tighten this one notch further, the next locked addition would be:

**“Snapshot Conflict Taxonomy + Allowed Conflict-Resolution Plan Types”** — formally enumerating which plan classes are allowed when conflicts exist (e.g., *probe expansion only*, *reversible quarantine*, *human adjudication record creation*), and prohibiting everything else.

---

## 0826de5e-3d11-44b8-873d-dd9df16d7e59

Fix 3: Advisory Non-Authority Enforcement in Subsystem 5 (Safety, Dry-Run & Human Approval)

Problem: Subsystem 5 needs to ensure that advisory data does not justify or override safety checks or human approval decisions. Plans and approvals must always be based on authoritative evidence (e.g., quality assessments, identity resolution, etc.).

Fix: In Subsystem 5 (Safety, Dry-Run & Human Approval), we need to make sure that:

Plans for any action (e.g., renaming, editing) are based solely on authoritative evidence (like IdentityObjects, QualityObjects, etc.).

Advisory outputs (e.g., external data, RAG suggestions) should never drive the approval process.

Action: Modify the approval logic to ensure that:

Any safety checks or human approval workflows are based on authoritative evidence.

Any advisory suggestions (e.g., RAG) must explicitly defer and never influence the approval or decision-making process.