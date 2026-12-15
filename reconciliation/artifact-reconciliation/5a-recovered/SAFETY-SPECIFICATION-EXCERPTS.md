# 5a — Historical safety specification excerpts

Source: `TrueTrace/5a. Safety, Dry-Run & Human Approval System_697504c5-a578-8330-a1fc-e2a5e2e65436.md`. Line numbers refer to the fetched Markdown export, one-based. Excerpts retain historical wording; boundaries may include surrounding prose or partial fences. Not a new normative specification.

## Source lines 501–591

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

---

## Source lines 677–831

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


---

## Source lines 870–981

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


---

## Source lines 1007–1091

## 🔒 LOCKED GOVERNANCE ADDENDUM  
### NO RAW LOGS AS AUTHORITY (LOCKED)

This addendum is **normative** and overrides any permissive interpretation elsewhere.

---

### 1) Prohibition (LOCKED)

**Raw logs, console output, transient extractor output, filenames, paths, UI views, and ad-hoc excerpts are NOT authoritative.**  
They are **derivation material only** and MUST NOT be cited as evidence.

This includes (non-exhaustive):

- stdout / stderr from tools or extractors  
- temporary files or intermediate artifacts  
- filenames, directory names, tags, or UI selections  
- screenshots or copied text from consoles  
- “what was visible at the time”  

---

### 2) Mandatory Citation Set (LOCKED)

**All persisted artifacts**—including conclusions, comparisons, plans, approvals, rejections, acknowledgements, and audits—**MUST cite only**:

- `evidence_snapshot_id` (immutable binding)
- `policy_snapshot_id`
- `EvidenceObject` references by `evidence_id`  
  - either directly, or
  - indirectly via the bound `EvidenceSnapshot`

No other references are permitted as authority.

---

### 3) Validation & Hard-Fail Rule (LOCKED)

Any output, record, or workflow step that **depends on raw logs as authority** is **INVALID** and MUST **hard-fail**.

**Enforcement requirements:**

- Subsystem 5 MUST reject at **VALIDATION** if any authoritative field references:
  - raw logs,
  - console excerpts,
  - filenames/paths,
  - transient outputs,
  - or non-snapshot evidence pointers.
- Emit a deterministic `RejectionRecord` with:
  - `reason_code = RAW_LOG_AS_AUTHORITY_FORBIDDEN`
  - `stage = VALIDATION`
  - `blocking_constraints[] = ["AUTHORITATIVE_EVIDENCE_MUST_BE_SNAPSHOT_BOUND"]`

No approval may override this failure.

---

### 4) Execution-Time Recheck (LOCKED)

Immediately prior to any optional execution, Subsystem 5 MUST re-verify that:

- all authoritative references resolve exclusively to
  - `evidence_snapshot_id`,
  - `policy_snapshot_id`,
  - `evidence_id`s within the snapshot.

If any authoritative dependency resolves to raw logs or transient material, approval is **invalidated** and execution is **blocked**.

---

### 5) Audit Sufficiency Guarantee (LOCKED)

Audit records MUST be sufficient for a third party to reconstruct **exactly** what was decided and approved **without** access to raw logs.

If reconstruction would require “seeing the logs,” the artifact is invalid.

---

### 6) Safety Rationale (Normative)

This rule exists to prevent:

- approvals based on ephemeral state,
- selective log visibility,
- post-hoc reinterpretation,

---

## Source lines 1118–1211

## 🔒 LOCKED GOVERNANCE ADDENDUM  
### SCHEMA COMPATIBILITY & VERSION ENFORCEMENT (LOCKED)

This addendum is **normative** and applies to **all structured artifacts** across Aletheia Forensis, including but not limited to: EvidenceObjects, EvidenceSnapshots, QualityObjects, IdentityObjects, Plans, ApprovalRecords, RejectionRecords, AcknowledgementRecords, and Audit Records.

---

### 1) Strict Schema Compliance (LOCKED)

**Rule (LOCKED):** All structured artifacts MUST be validated against their declared schema **before** use, persistence, approval, or execution.

Validation requirements:

- **Required fields are STRICT**
  - Any missing required field ⇒ **hard-fail**.
- **Unknown OPTIONAL fields are tolerated**
  - They MUST be ignored **without interpretation**.
  - They MUST NOT affect behavior, decisions, scoring, or gating.
- **Unsupported or unknown `schema_version` values**
  - ⇒ **hard-fail**.
- **No best-effort parsing**
  - No coercion (e.g., string → number)
  - No implicit defaults
  - No inferred fields
  - No silent normalization

If validation does not pass **exactly**, the artifact is invalid.

---

### 2) Version Enforcement (LOCKED)

**Rule (LOCKED):** Schema versioning is authoritative and non-negotiable.

- Every structured artifact MUST declare:
  - `schema_name`
  - `schema_version`
- The consuming subsystem MUST:
  - explicitly support that exact `schema_version`, or
  - reject the artifact.

**Forward-compatibility is NOT assumed.**  
A newer schema version is **not** acceptable unless explicitly supported.

---

### 3) Cross-Subsystem Compatibility (LOCKED)

**Rule (LOCKED):** Subsystems MUST NOT attempt to “adapt” or reinterpret artifacts from other subsystems.

- If an upstream artifact’s schema is unsupported:
  - downstream subsystems MUST reject it
  - MUST NOT attempt field mapping or partial consumption
- Compatibility bridges (if any) MUST be explicit, versioned, and audited as first-class transformations.

---

### 4) Enforcement & Failure Semantics (LOCKED)

Any artifact violating schema compatibility rules MUST be rejected with a deterministic failure.

Subsystems MUST emit a `RejectionRecord` (or equivalent failure artifact) containing:

- `reason_code = SCHEMA_VALIDATION_FAILED`
- `schema_name`
- `schema_version`
- `validation_errors[]` (machine-readable)
- `stage` at which validation failed
- `timestamp`

No approval, acknowledgement, or execution may override this failure.

---

### 5) Execution-Time Revalidation (LOCKED)

Immediately prior to any optional execution step, Subsystem 5 MUST re-validate:

- all bound artifacts
- against their declared schema and version
- using the same strict rules

If any artifact fails revalidation:
- approval is invalidated
- execution is blocked
- a deterministic rejection is emitted

---

### 6) Safety Rationale (Normative)

This rule exists to prevent:

- silent schema drift

---

## Source lines 1250–1391

## 🔒 LOCKED GOVERNANCE ADDENDUM  
### STOP-STATE ALGEBRA (LOCKED)

This addendum defines the **single, authoritative resolution-state system** for Aletheia Forensis. It is **normative** and binding across all subsystems, artifacts, and lifecycle stages.

---

## 1) Authoritative Stop-State Set (LOCKED)

All subsystems MUST use **only** the following stop-states:

- `RESOLVED`
- `UNKNOWN`
- `UNKNOWN_PENDING`
- `BLOCKED_HUMAN`
- `CONFLICT`
- `HALT_CONFLICT`
- `HALT_STRUCTURAL`

No other states are permitted.

**Explicitly forbidden:**
- New states
- Aliases
- Synonyms
- Informal variants  
  (e.g., “partial,” “likely,” “tentative,” “best guess,” “soft conflict,” “mostly resolved”)

If a concept cannot be expressed using the above set, the artifact is **invalid**.

---

## 2) Mandatory State Declaration (LOCKED)

**Rule (LOCKED):**  
Every decision-bearing artifact MUST explicitly declare exactly one stop-state.

This includes, at minimum:

- conclusions
- comparisons
- identity resolutions
- quality assessments
- plans
- approvals
- rejections
- advisory outputs
- catalog entries

If no stop-state applies or can be determined, the artifact MUST **hard-fail** and be rejected.

---

## 3) State Semantics (Authoritative)

The meanings of states are governed **exclusively** by global conflict semantics and the active `policy_snapshot_id`.

At a minimum:

- **`RESOLVED`**  
  Deterministic conclusion reached with no unresolved conflicts under policy rules.

- **`UNKNOWN`**  
  Evidence insufficient to resolve; no pending probes or required actions identified.

- **`UNKNOWN_PENDING`**  
  Evidence insufficient, but additional probes or evidence collection steps are defined and admissible.

- **`BLOCKED_HUMAN`**  
  Resolution requires explicit human judgment or authorization; system cannot proceed autonomously.

- **`CONFLICT`**  
  Mutually exclusive authoritative evidence exists and has not been resolved.

- **`HALT_CONFLICT`**  
  Conflict exists and policy mandates a hard stop; no automated or advisory progression allowed.

- **`HALT_STRUCTURAL`**  
  Structural integrity failure (schema violation, determinism breach, monotonicity violation, integrity failure, forbidden input, etc.) requiring halt independent of evidence content.

No subsystem may redefine, soften, or reinterpret these meanings.

---

## 4) Transition Governance (LOCKED)

**Rule (LOCKED):**  
Valid transitions between stop-states are governed **only** by:

- global conflict semantics
- the active `policy_snapshot_id`

Subsystems MUST NOT:

- invent local transition rules
- downgrade halt states
- auto-promote uncertainty to resolution
- bypass `HALT_*` states

Any attempted transition not explicitly allowed by policy MUST result in `HALT_STRUCTURAL`.

---

## 5) Cross-Subsystem Consistency (LOCKED)

When artifacts propagate across subsystem boundaries:

- The declared stop-state MUST be preserved verbatim, or
- escalated to a stricter state (never relaxed)

Relaxation of a stop-state (e.g., `CONFLICT → RESOLVED`) is only permitted through:
- new evidence snapshots, and
- policy-governed re-evaluation

---

## 6) Enforcement & Failure Semantics (LOCKED)

Any artifact that:

- omits a stop-state,
- declares more than one stop-state,
- uses a non-authoritative state, or
- implies resolution without declaring `RESOLVED`

is **INVALID** and MUST be rejected.

Subsystems MUST emit a deterministic rejection with:
- `reason_code = INVALID_STOP_STATE`
- offending artifact ID(s)
- declared or missing state
- active `policy_snapshot_id`

No approval, acknowledgement, or execution may override this failure.

---

## 7) Safety Rationale (Normative)

This rule exists to prevent:

- semantic drift between subsystems

---

## Source lines 1435–1549

## 🔒 LOCKED GOVERNANCE ADDENDUM  
### EVIDENCE SNAPSHOT BINDING (LOCKED)

This addendum defines **mandatory, immutable evidence anchoring** for all authoritative artifacts in Aletheia Forensis. It is **normative** and supersedes any permissive interpretation elsewhere.

---

## 1) Mandatory Snapshot Binding (LOCKED)

**Rule (LOCKED):**  
Any persisted artifact that represents a **conclusion, comparison, plan, approval, or catalog output** MUST bind to **exactly one immutable `evidence_snapshot_id`**.

This requirement applies to (non-exhaustive):

- `IdentityObject`
- `QualityObject`
- `DuplicateObject`
- Correction / Naming / Edit Plans
- `ApprovalRecord`
- `ArchiveEntry`
- `AdvisoryPacket` (when referencing authoritative results)

If an artifact cannot bind to a single snapshot, it MUST be split into multiple artifacts, each with its own snapshot binding.

---

## 2) Allowed Evidence References (LOCKED)

Artifacts MAY reference evidence **only** via:

- `evidence_snapshot_id` (primary, required), and
- `evidence_id` values that are members of that snapshot
  - either listed directly, or
  - indirectly via the snapshot’s canonical evidence list

**Forbidden as authority:**

- “current” or “latest” evidence
- runtime reevaluation
- implicit or inferred evidence
- UI-visible state
- mixed-snapshot evidence sets

---

## 3) Snapshot Integrity & Resolution (LOCKED)

**Rule (LOCKED):**  
The referenced `evidence_snapshot_id` MUST:

- resolve to an immutable snapshot record
- pass all integrity checks defined by Subsystem 1
- contain all referenced `evidence_id`s

If any of the above fail, the artifact is **INVALID**.

Subsystems MUST hard-fail with a deterministic rejection:
- `reason_code = EVIDENCE_SNAPSHOT_INVALID`
- include `evidence_snapshot_id`
- include missing or invalid `evidence_id`s (if applicable)

No approval or acknowledgement may override this failure.

---

## 4) No Read-Time Reinterpretation (LOCKED)

**Rule (LOCKED):**  
Artifacts MUST NOT reinterpret, recompute, or re-evaluate evidence at read time.

All interpretation MUST occur **before persistence**, and the resulting artifact MUST:

- commit to the snapshot as evaluated, and
- remain semantically frozen thereafter

Any subsystem that attempts read-time reevaluation MUST halt with `HALT_STRUCTURAL`.

---

## 5) No Mixed-Snapshot Artifacts (LOCKED)

**Rule (LOCKED):**  
Artifacts MUST NOT mix evidence from multiple snapshots.

If multiple snapshots are required (e.g., longitudinal comparison, re-analysis over time):

- each snapshot MUST produce its own artifact, and
- any cross-snapshot reasoning MUST be represented as a higher-order artifact that references the underlying snapshot-bound artifacts, not their raw evidence.

---

## 6) Execution-Time Reverification (LOCKED)

Immediately prior to any optional execution:

- Subsystem 5 MUST re-verify that:
  - the artifact’s `evidence_snapshot_id` resolves,
  - integrity checks pass,
  - all referenced `evidence_id`s belong to the snapshot.

Failure at execution time:
- invalidates approval,
- blocks execution,
- emits a deterministic rejection.

---

## 7) Safety Rationale (Normative)

This rule exists to ensure that:

- approvals are reproducible,
- conclusions are auditable,
- evidence cannot silently drift,
- and no action is taken on an evolving or ambiguous evidence base.

---

## Source lines 1583–1689

## 🔒 LOCKED GOVERNANCE ADDENDUM  
### ADVISORY NON-AUTHORITY (LOCKED)

This addendum defines the **absolute non-authoritative status** of all advisory intelligence within Aletheia Forensis. It is **normative**, system-wide, and non-negotiable.

---

## 1) Advisory Outputs Are Always Non-Authoritative (LOCKED)

**Rule (LOCKED):**  
All advisory outputs—including but not limited to RAG retrievals, external databases, online sources, heuristics, model-generated suggestions, and statistical or ML-derived hints—are **ALWAYS non-authoritative**.

They exist solely to **inform a human or suggest next steps**, never to decide.

---

## 2) Explicit Prohibitions (LOCKED)

Advisory outputs MUST NOT, directly or indirectly:

- establish or modify **truth**
- resolve or alter **identity**
- determine or override **duplication**
- rank, score, or select **quality**
- override or soften **conflicts**
- advance or downgrade a **stop-state**
- justify, authorize, or unblock **any action**
- serve as the sole or primary basis for a plan, approval, or execution

Any artifact attempting to do so is **INVALID**.

---

## 3) Mandatory Deferral on Conflict (LOCKED)

**Rule (LOCKED):**  
If advisory output conflicts with **any authoritative local evidence or conclusion**, the advisory output MUST:

- explicitly mark the conflict,
- defer to the authoritative artifact,
- and halt advisory progression for that scope.

Silence, implicit override, or “best guess” behavior is forbidden.

---

## 4) Structural Independence Requirement (LOCKED)

**Rule (LOCKED):**  
Removing all advisory functionality MUST NOT change system behavior.

This includes:

- conclusions
- stop-states
- plans
- approvals
- executions (if present)
- catalog outputs

Advisory systems MUST be **structurally orthogonal** to all authoritative pipelines.

If disabling advisory changes an outcome, the design is invalid.

---

## 5) Advisory Output Constraints (LOCKED)

When advisory output is produced, it MUST:

- be clearly labeled as **NON-AUTHORITATIVE**
- reference authoritative artifacts **only by ID** (never reinterpret them)
- refrain from introducing new facts or claims
- propose only:
  - additional evidence collection,
  - alternative hypotheses (explicitly untrusted),
  - or human review prompts

---

## 6) Enforcement & Failure Semantics (LOCKED)

Any advisory artifact that:

- implies authority,
- advances a stop-state,
- influences eligibility of a plan,
- or bypasses evidence binding

MUST be rejected with:

- `reason_code = ADVISORY_AUTHORITY_VIOLATION`
- offending artifact ID(s)
- active `policy_snapshot_id`

No approval or acknowledgement may override this failure.

---

## 7) Safety Rationale (Normative)

This rule exists to ensure:

- the system remains grounded in verifiable local evidence,
- external data cannot silently corrupt truth,
- heuristics do not masquerade as facts,
- and human trust is preserved.

---

## Source lines 1723–1851

## 🔒 LOCKED GOVERNANCE ADDENDUM  
### DETERMINISM ENVELOPE & REPRODUCIBILITY (LOCKED)

This addendum defines the **only conditions under which determinism is guaranteed** in Aletheia Forensis. It is **normative**, system-wide, and non-negotiable.

---

## 1) Determinism Envelope (LOCKED)

**Rule (LOCKED):**  
System outputs are guaranteed deterministic **only if all elements of the determinism envelope are identical**.

The determinism envelope consists of:

- **File content**
  - file bytes **or**
  - authoritative `file_hash` (as defined by policy)
- **Extractor identity**
  - `extractor.binary_hash`
  - `extractor.config_hash`
- **Schema versions**
  - exact `schema_name + schema_version` for **all referenced artifacts**
- **Policy**
  - `policy_snapshot_id`
- **Evidence**
  - `evidence_snapshot_id`
- **Models (if applicable)**
  - model binary / weight hash
  - inference configuration hash (e.g., temperature, decoding rules)
- **Advisory context (if referenced)**
  - `retrieval_set_id`

No other inputs are permitted to influence authoritative outputs.

---

## 2) New Evaluation Boundary (LOCKED)

**Rule (LOCKED):**  
Any change to **any single element** of the determinism envelope constitutes a **NEW evaluation**.

Consequences:

- New artifact IDs MUST be generated.
- Prior artifacts MUST NOT be treated as equivalent, comparable, or substitutable.
- Cached results MUST NOT be reused outside an identical envelope.

There are no “compatible,” “close enough,” or “effectively the same” envelopes.

---

## 3) Mandatory Envelope Recording (LOCKED)

**Rule (LOCKED):**  
All persisted artifacts that represent conclusions, comparisons, plans, approvals, or catalog outputs MUST explicitly record the determinism envelope elements they depend on.

At a minimum, each artifact MUST record:

- `policy_snapshot_id`
- `evidence_snapshot_id`
- referenced extractor `binary_hash + config_hash`
- referenced schema versions
- model hashes (if used)
- `retrieval_set_id` (if advisory output is referenced, even non-authoritatively)

If an artifact omits any applicable envelope element, it is **INVALID**.

---

## 4) Prohibition on Cross-Envelope Equivalence (LOCKED)

**Rule (LOCKED):**  
Artifacts produced under different determinism envelopes MUST NOT:

- be compared as equivalent,
- be merged,
- be ranked against each other,
- be used interchangeably,
- or justify actions based on assumed equivalence.

Any attempt to do so MUST result in a hard failure with:
- `reason_code = DETERMINISM_ENVELOPE_MISMATCH`

---

## 5) Reproducibility Requirement (LOCKED)

**Rule (LOCKED):**  
A third party MUST be able to reproduce an artifact’s result **exactly** by re-running the system with the recorded determinism envelope.

If reproduction requires:
- undocumented defaults,
- hidden state,
- “same machine” assumptions,
- or unavailable binaries,

then the original artifact is **non-reproducible** and MUST be treated as invalid.

---

## 6) Enforcement & Failure Semantics (LOCKED)

Subsystems MUST enforce determinism envelope validation at:

- artifact creation
- artifact consumption
- approval validation
- execution-time guards

Failure at any stage MUST:

- invalidate downstream artifacts,
- block plans and execution,
- emit a deterministic rejection with:
  - `reason_code = DETERMINISM_ENVELOPE_VIOLATION`
  - mismatched or missing envelope elements
  - active `policy_snapshot_id`

No approval or acknowledgement may override this failure.

---

## 7) Safety Rationale (Normative)

This rule exists to prevent:

- silent nondeterminism,
- cache poisoning,
- accidental reuse of incompatible results,

---

## Source lines 2117–2145

## 🔒 GOVERNANCE ADDENDUM — ADVISORY OUTPUT NON-AUTHORITY (FROM SUBSYSTEM 5)

Advisory outputs produced by this subsystem are ALWAYS non-authoritative.

This includes (non-exhaustive):
- RAG outputs
- External sources
- Heuristics
- Model-generated suggestions
- Confidence scores or rankings

Advisory outputs MUST NOT:
- justify any action
- trigger or influence approval workflows
- override safety checks
- advance a stop-state
- be used as the basis for plans, edits, or corrections

All plans, approvals, and executions are governed exclusively by
Subsystem 5 (Safety, Dry-Run & Human Approval) and must be based on
authoritative evidence only.

Advisory outputs may be displayed or logged for explanation purposes
but must explicitly defer to authoritative evidence and safety rules.

Removing this subsystem entirely MUST NOT change system behavior.
```

---

---

## Source lines 2188–2217

## 🔒 GOVERNANCE ADDENDUM — SAFETY-COMPATIBLE QUALITY OUTPUTS (FROM SUBSYSTEM 5)

All QualityObjects produced by this subsystem MUST be safe for direct
consumption by Subsystem 5 (Safety, Dry-Run & Human Approval).

Accordingly:

- Quality outcomes MUST be derived solely from authoritative evidence
  (EvidenceObjects bound to an immutable evidence_snapshot_id).

- Advisory data (heuristics, external sources, model suggestions) MUST NOT:
  - influence quality rankings
  - break ties
  - resolve ambiguity
  - justify superiority or inferiority

- Any ambiguity, insufficiency, or conflict in evidence MUST result in
  a non-decisive outcome (e.g. INDISTINGUISHABLE or UNKNOWN),
  never a forced winner.

QualityObjects MUST explicitly declare:
- evidence_ids and evidence_snapshot_id
- policy_snapshot_id
- whether the comparison outcome is SAFE_FOR_ACTION or REQUIRES_ESCALATION

Subsystem 5 may only approve actions when consuming QualityObjects that
are unambiguous, authoritative, and escalation-free.
```

---

---

## Source lines 2259–2289

## 🔒 GOVERNANCE ADDENDUM — SAFETY-COMPATIBLE IDENTITY OUTPUTS (FROM SUBSYSTEM 5)

All IdentityObjects produced by this subsystem MUST be safe for direct
consumption by Subsystem 5 (Safety, Dry-Run & Human Approval).

Accordingly:

- Identity conclusions MUST be derived solely from authoritative evidence
  bound to an immutable evidence_snapshot_id.

- Descriptive metadata, filenames, embedded tags, or advisory sources
  MUST NOT:
  - establish identity
  - resolve ambiguity
  - justify a cut or edition
  - override conflicting evidence

- If identity, year, cut, or edition cannot be conclusively resolved,
  the outcome MUST be explicitly non-decisive (UNKNOWN, CONFLICT, or
  BLOCKED_HUMAN), never inferred.

IdentityObjects MUST explicitly declare:
- evidence_ids and evidence_snapshot_id
- policy_snapshot_id
- whether the identity is RESOLVED or NOT SAFE FOR ACTION

Subsystem 5 MUST treat any non-resolved identity state as a hard block
for planning, approval, or execution.
```

---

---

## Source lines 2488–2573

# 📌 COPY / PASTE — START OF **5b. Safety, Dry-Run & Human Approval System (Implementation)**

```
PROJECT: Aletheia Forensis
SUBSYSTEM: Subsystem 5b — Safety, Dry-Run & Human Approval System
CHAT ROLE: IMPLEMENTATION

AUTHORITATIVE DESIGN REFERENCE:
- Subsystem 5a — Safety, Dry-Run & Human Approval System (DESIGN / SPECIFICATION)
  → This chat is frozen and authoritative for all design intent.
  → No design interpretation or modification is permitted here.

PROJECT CHARTER (AUTHORITATIVE):

Aletheia Forensis is a forensic-quality system for determining truth,
correctness, and quality within a personal movie library.

Core principles:
- Evidence over assumption
- Determinism and reproducibility
- Safety by design
- Human authority over all destructive actions
- Advisory data is always non-authoritative

The system analyzes, explains, and proposes — it never silently acts.

SUBSYSTEM PURPOSE (IMPLEMENTATION):

Subsystem 5 enforces absolute safety, reversibility, and human authority
over all actions.

It governs:
- Plan validation
- Dry-run simulation
- Human approval gating
- Execution eligibility (future)

It does NOT:
- Analyze media
- Decide identity or quality
- Override authoritative subsystems

IMPLEMENTATION SCOPE (LOCKED):

This chat implements the design specified in Subsystem 5a, including:

- Plan objects and validation
- ApprovalRecord and RejectionRecord handling
- Evidence snapshot binding enforcement
- Policy snapshot binding enforcement
- Deterministic plan hashing
- Dry-run enforcement
- Human approval gating
- Hard blocking on conflicts, ambiguity, or integrity failure

GLOBAL GOVERNANCE (IN EFFECT):

All locked governance addenda apply, including:
- Evidence Snapshot Binding
- Advisory Non-Authority
- Schema Compatibility & Version Enforcement
- Stop-State Algebra
- Determinism Envelope
- Authoritative vs Descriptive Data
- Safety-Compatible Outputs from upstream subsystems

ESCALATION RULE (MANDATORY):

If implementation reveals:
- a contradiction
- an ambiguity
- an unimplementable constraint

Then:
1. STOP implementation immediately
2. Return to Subsystem 5a
3. Apply an explicit design amendment
4. Resume implementation only after re-lock

NO DESIGN WORK is permitted in this chat.

FIRST IMPLEMENTATION TASK:
(leave blank — to be defined explicitly before coding begins)
```

---

---

## Source lines 2788–2865

## SUBSYSTEM 5 — CORE OBJECT: Plan (LOCKED FOR IMPLEMENTATION)

A Plan is the ONLY object eligible for approval. No ApprovalRecord may exist
without a valid Plan.

A Plan MUST be a fully-specified, deterministic, dry-run-eligible description
of proposed changes.

### REQUIRED FIELDS (STRICT)

- schema_version
- plan_id                 (stable identifier; must match plan_hash semantics)
- plan_hash               (hash of canonical serialization of the Plan payload)
- created_utc
- stop_state              (MUST be one of the global stop-state algebra)
- evidence_snapshot_id
- policy_snapshot_id

- identity_scope_id       (the identity scope this plan affects)
- referenced_artifacts:   (authoritative inputs the plan depends on)
    - identity_object_ids[]
    - quality_object_ids[]         (if quality used)
    - duplicate_object_ids[]       (if dup/mislabel used)
    - other_authoritative_ids[]    (extensible, but must be authoritative)

- actions[]               (ordered, explicit operations; no implicit effects)
  Each action MUST declare:
    - action_type          (e.g., rename, move, tag, delete, etc.)
    - target_evidence_ids[] (files affected, by evidence_id only)
    - reversible           (boolean)
    - rollback_plan        (required if reversible=true)
    - irreversible_flag    (required true if reversible=false)
    - preconditions[]      (machine-checkable)
    - postconditions[]     (machine-verifiable)
    - dry_run_projection   (exact expected diff summary)

### INVARIANTS (HARD FAIL)

1. Authoritative-only inputs:
   - Plan MUST NOT cite filenames, paths, embedded metadata, raw logs, or advisory
     outputs as decision authority.
   - Plan MAY include descriptive fields for display, but they must be explicitly
     marked non-authoritative and ignored by validation.

2. Evidence binding:
   - All target files MUST be referenced by evidence_id and bound to the single
     evidence_snapshot_id in the plan.
   - Mixing evidence from multiple snapshots is invalid.

3. Policy binding:
   - Plan MUST bind to policy_snapshot_id and must not rely on “current policy”.

4. Stop-state gating:
   - stop_state MUST be one of: RESOLVED, UNKNOWN, UNKNOWN_PENDING,
     BLOCKED_HUMAN, CONFLICT, HALT_CONFLICT, HALT_STRUCTURAL.
   - If stop_state is not RESOLVED, the Plan is NOT eligible for approval or
     execution (it may exist only as an escalatory artifact).

5. Determinism envelope declaration:
   - Plan MUST record all determinism envelope elements it depends on, including:
     extractor hashes and schema versions of referenced authoritative artifacts.
   - Any missing determinism inputs => reject.

6. Completeness:
   - actions[] must be non-empty.
   - Each action must declare reversibility and rollback semantics.
   - Any unspecified effect => reject.

### OUTPUT RULE

If Plan validation fails for any reason, Subsystem 5 MUST emit a structured
RejectionRecord (no silent failure, no raw-log authority).

### NOTE

Execution is optional/future. Plan defines intent + dry-run projection only.
```


---

## Source lines 2890–2975

## SUBSYSTEM 5 — CORE OBJECT: ApprovalRecord (LOCKED FOR IMPLEMENTATION)

An ApprovalRecord is the ONLY permissible expression of human approval.
No approval exists unless it is recorded as an ApprovalRecord.

Approval is:
- plan-specific
- snapshot-specific
- non-transferable
- invalidated by any evidence/policy change

### REQUIRED FIELDS (STRICT)

- schema_version
- approval_id
- created_utc

- plan_id
- plan_hash

- evidence_snapshot_id
- policy_snapshot_id
- evidence_ids[]          (explicit binding to exact targets, or explicit snapshot
                           reference + target list; must not be implicit)

- approver_identity       (human identifier, as provided)
- approval_intent         (explicit, plan-specific acknowledgement)

- approval_scope:
    - identity_scope_id
    - action_ids[]         (which actions within the Plan are approved)

- validity:
    - valid               (boolean)
    - invalidation_reasons[] (empty if valid)

### INVARIANTS (HARD FAIL)

1. Plan binding:
   - ApprovalRecord MUST reference BOTH plan_id AND plan_hash.
   - If plan_hash differs from the referenced Plan’s computed hash => invalid.

2. Snapshot binding:
   - ApprovalRecord MUST bind to evidence_snapshot_id and policy_snapshot_id.
   - If either snapshot differs from the Plan => invalid.

3. Exact target binding:
   - ApprovalRecord MUST bind to the exact evidence_ids[] affected.
   - If targets differ from Plan targets => invalid.

4. No carry-forward:
   - ApprovalRecord MUST NOT approve any future plan, even for same identity_scope.
   - Approval is single-use for the specified Plan hash only.

5. Advisory non-authority:
   - ApprovalRecord MUST NOT cite advisory outputs, raw logs, filenames, or
     descriptive metadata as authority for approval validity.

### INVALIDATION RULE (LOCKED)

Any change to ANY of the following INVALIDATES the approval:

- any referenced evidence object content or integrity outcome
- evidence_snapshot_id
- policy_snapshot_id
- any referenced authoritative artifact (IdentityObject / QualityObject /
  DuplicateObject etc.) such that its determinism envelope differs
- the Plan itself (plan_hash mismatch)

Invalidation MUST be represented explicitly as:
- valid=false
- invalidation_reasons[] populated
and MUST block execution eligibility.

### OUTPUT RULE

If approval cannot be validated, Subsystem 5 MUST emit a structured
RejectionRecord (not raw logs).

### NOTE

Subsystem 5 governs eligibility. Execution is optional/future and MUST still
revalidate approval + snapshots at execution time.
```

---

---

## Source lines 2994–3114

## SUBSYSTEM 5 — CORE OBJECT: RejectionRecord (LOCKED FOR IMPLEMENTATION)

A RejectionRecord is REQUIRED whenever Subsystem 5 blocks a plan or approval.
There are no silent failures and no raw-log authority.

### REQUIRED FIELDS (STRICT)

- schema_version
- rejection_id
- created_utc

- rejection_stage         (one of: PLAN_VALIDATION, DRY_RUN, APPROVAL_VALIDATION,
                           EXECUTION_ELIGIBILITY)
- stop_state              (MUST be one of global stop-state algebra; typically
                           BLOCKED_HUMAN, HALT_CONFLICT, or HALT_STRUCTURAL)

- plan_id (nullable only if failure occurs before Plan exists)
- plan_hash (nullable only if failure occurs before hash exists)

- evidence_snapshot_id (nullable only if not yet determined)
- policy_snapshot_id   (nullable only if not yet determined)

- identity_scope_id (if applicable)

- failure_codes[]        (machine-readable; stable identifiers)
- failure_summary        (human-readable; non-authoritative narrative)
- authoritative_refs:
    - evidence_ids[]              (if applicable)
    - evidence_gap_ids[]          (if applicable)
    - identity_object_ids[]
    - quality_object_ids[]
    - duplicate_object_ids[]
    - other_authoritative_ids[]

- determinism_envelope_refs:
    - schema_versions[]
    - extractor_hashes[]
    - model_hashes[] (if any)
    - advisory_retrieval_set_id (if referenced; note: advisory remains non-authoritative)

### INVARIANTS (HARD FAIL)

1. Must be structured:
   - failure_codes[] must be non-empty.
   - rejection_stage must be present and valid.

2. No raw logs as authority:
   - rejection MUST NOT cite raw logs, console output, filenames, or paths as
     authoritative proof.
   - It MAY include a descriptive note for operator context, but authoritative_refs
     must point only to EvidenceObjects / snapshots / derived authoritative artifacts.

3. Stop-state compliance:
   - stop_state MUST be one of the global stop-states.
   - If no state applies => hard fail.

4. Determinism awareness:
   - If determinism envelope elements are missing, that itself must be a failure_code
     and must yield HALT_STRUCTURAL.

### REQUIRED EMISSION POINTS

Subsystem 5 MUST emit a RejectionRecord whenever ANY of the following occur:

- Plan schema/version invalid
- missing evidence_snapshot_id or policy_snapshot_id
- evidence conflict exists in snapshot (default block)
- integrity checks fail (default block)
- dry-run cannot fully simulate exact effects
- approval missing, ambiguous, or invalid
- approval invalidated by evidence/policy/artifact changes
- upstream hard error escalation conditions apply

No mutation is permitted on any rejection path.
```

---

## Step 4 — Declare 5b complete criteria

This is the last step in 5b: define what “done” means for this chat so we can move to 5c without drift.

### Paste this into 5b (verbatim)

```
## SUBSYSTEM 5b COMPLETION CRITERIA (LOCKED)

Chat 5b is complete when:

- Plan, ApprovalRecord, and RejectionRecord schemas exist and validate strictly
  under Schema Compatibility & Version Enforcement.

- Plan validation can deterministically accept or reject a Plan WITHOUT any
  filesystem mutation, producing a RejectionRecord on failure.

- Approval validation can deterministically accept or reject an ApprovalRecord
  by binding to plan_id+plan_hash and evidence_snapshot_id+policy_snapshot_id,
  producing a RejectionRecord on failure.

- All objects enforce:
  - Evidence Snapshot Binding
  - Policy Snapshot Binding
  - Stop-State Algebra
  - Authoritative vs Descriptive Data
  - No Raw Logs as Authority
  - Determinism Envelope recording

Out of scope for 5b:
- Dry-run simulation engine
- Filesystem diff projection implementation
- Execution mechanics

Those begin in 5c.
```

---

Reply **`RejectionRecord + completion criteria pasted.`**

After that, I will (in a single message):
1) tell you **5b is closed**, and  

---

## Source lines 3178–3199

## 🔧 DESIGN AMENDMENT (LOCKED) — SUBSYSTEM 5 ACTION IDENTIFIERS

Problem:
ApprovalRecord must be able to approve specific actions within a Plan
without ambiguity.

Amendment (LOCKED):
Every action entry in Plan.actions[] MUST include a required field:

- action_id (string)

Constraints:
- action_id MUST be unique within the Plan.
- action_id MUST be stable under canonical serialization (no implicit indices).
- ApprovalRecord.action_ids[] MUST reference these action_id values.
- If any referenced action_id does not exist in the Plan, approval validation
  MUST hard-fail and emit a RejectionRecord.

Rationale:
This prevents index-based ambiguity and guarantees plan-scoped action selection.
```


---

## Source lines 3207–3237

## 🔧 DESIGN AMENDMENT (LOCKED) — PLAN HASH VALIDATION MODES

Problem:
Subsystem 5 must bind approvals to plan_hash, but implementation may occur
before hashing is available everywhere.

Amendment (LOCKED):
Subsystem 5 validation SHALL support two explicit modes:

MODE A — HASH-ENFORCED (default):
- Plan.plan_hash MUST equal hash(canonical_plan_payload).
- ApprovalRecord.plan_hash MUST equal Plan.plan_hash.
- Any mismatch => hard-fail + RejectionRecord.

MODE B — HASH-DEFERRED (implementation bootstrap only):
- Plan.plan_hash MUST be present as a placeholder field, but Plan validation
  does not recompute the hash.
- ApprovalRecord.plan_hash MUST exactly match Plan.plan_hash.
- This mode MAY be used only until plan hashing implementation is completed,
  after which MODE A becomes mandatory.

In both modes:
- plan_hash is REQUIRED
- approvals remain plan-specific and snapshot-bound
- any evidence/policy/artifact change invalidates approval

Rationale:
Allows early implementation without guessing “computed hash” behavior while
preserving strict binding semantics.
```


## 5a understanding-first recovery — 2026-12-15

Five governing archives preserved under `recovered_artifacts/697504c5-a578-8330-a1fc-e2a5e2e65436/`: original charter/safety specification, governance patches, locked status and 5b handoff, core Plan/ApprovalRecord/RejectionRecord contracts, and per-action approval/hash-mode amendment history. Safety separates analysis, proposal, dry-run, explicit human approval and optional execution; approval is plan-specific and invalidated by changed evidence. Amendment adoption and implementation remain to be established from later conversations. No new requirements or runtime certification. Next: 5b.
