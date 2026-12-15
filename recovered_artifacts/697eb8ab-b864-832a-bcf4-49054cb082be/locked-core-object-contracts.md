## Original message 814c94aa-a31e-4bae-80a0-c5984bb2f840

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

---

## Original message 5bc8f03d-9414-466a-888a-631206655ae5

FIRST IMPLEMENTATION TASK (LOCKED):

Define the core data model for Subsystem 5.

This includes implementing schemas, required fields, and invariants for:

1. Plan
2. ApprovalRecord
3. RejectionRecord

Scope of this task:
- Define required fields only (no optional behavior yet)
- Enforce evidence_snapshot_id binding
- Enforce policy_snapshot_id binding
- Enforce schema_version handling
- Enforce stop-state attachment
- Define deterministic plan_hash semantics (inputs only, not hashing code yet)
- Define rejection reasons as structured, machine-readable outcomes

Out of scope for this task:
- Dry-run execution logic
- Filesystem modeling
- Human UI or interaction flow
- Execution or mutation logic

Completion criteria:
- A Plan can be validated or rejected deterministically
- An ApprovalRecord can only reference a valid Plan
- A RejectionRecord is mandatory on any failure path
- No action can proceed without these structures

---

## Original message 92a03174-c6ec-461e-8fa3-5562be2cbe35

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

---

## Original message 1301a439-1b75-43bd-9d8d-66b3ecfebc48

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

---

## Original message 7051ef24-0e35-4082-bf11-d899022940b6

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