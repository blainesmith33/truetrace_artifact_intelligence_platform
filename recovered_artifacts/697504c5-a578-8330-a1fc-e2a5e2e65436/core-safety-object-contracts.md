# Historical source — core-safety-object-contracts.md

## a821a76c-bdad-4782-b4e9-47344e5f4de8

Good. From here on, I drive.

We are now executing **5b Task 1**: *core data model (Plan / ApprovalRecord / RejectionRecord)*.

## Step 1 — Lock the Plan object (conceptual spec → implementable contract)

You are going to paste **one block** into **5b** that defines the **Plan** contract: required fields, invariants, and hard-fail rules.

### Paste this into 5b (verbatim)

```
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

### What I need from you (one-line)
After you paste that into **5b**, reply:

**`Plan block pasted.`**

Then I will give you **Step 2**: **ApprovalRecord** (with the strict binding and invalidation semantics), again as a single paste block.

---

## cca335e8-1bd4-4170-bc3c-3b318c5cdb08

Good.

## Step 2 — Lock the ApprovalRecord object

Now we define the **only** thing that can authorize eligibility to execute: the **ApprovalRecord**, with strict binding to **plan_hash + evidence_snapshot_id + policy_snapshot_id**, and explicit invalidation rules.

### Paste this into 5b (verbatim)

```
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

Reply **`ApprovalRecord block pasted.`** and I’ll give you **Step 3**: **RejectionRecord** (mandatory structured failure output).

---

## 8d7001ad-7c6c-4c6b-9463-7de30b8460c9

Good.

## Step 3 — Lock the RejectionRecord object

This is the mandatory “no silent failure” mechanism. Any failure in plan validation, dry-run, approval validation, or gating must produce a structured rejection.

### Paste this into 5b (verbatim)

```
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
2) give you the **copy/paste drop-in for 5c** (Dry-Run Engine & Safety Gates).