# Raw JSON Fenced Payload Recovery — 5a

Source: `TrueTrace/5a. Safety, Dry-Run & Human Approval System_697504c5-a578-8330-a1fc-e2a5e2e65436.raw.json`; conversation ID: `697504c5-a578-8330-a1fc-e2a5e2e65436`.

Visible user/assistant/tool message text only. Internal thoughts/reasoning message types excluded. Original raw export unchanged. Credential-like pattern matches are redacted in this derivative; a match is a review lead, not proof of an actual secret.

- Fenced payloads: 32
- Redactions: 0
- Payloads remain historical candidates, not verified current implementation.

## Payload 1

- Message: `113fa8f5-17be-4021-bf61-ada0add170b0` (assistant, channel none)
- Language: `json`
- Nearby path hints: none
- Redactions: 0

```json
   {
       "type": "object",
       "properties": {
           "file_hash": {"type": "string"},
           "extractor_binary_hash": {"type": "string"},
           "extractor_config_hash": {"type": "string"},
           "schema_version": {"type": "string"},
           "policy_snapshot_id": {"type": "string"},
           "evidence_snapshot_id": {"type": "string"},
           "model_hash": {"type": "string"},
           "advisory_retrieval_set_id": {"type": "string"}
       },
       "required": ["file_hash", "extractor_binary_hash", "extractor_config_hash", "schema_version", "policy_snapshot_id", "evidence_snapshot_id"]
   }
   
```

## Payload 2

- Message: `1d5c9d67-c634-4622-9fc7-8bb5f65b9853` (assistant, channel none)
- Language: `python`
- Nearby path hints: none
- Redactions: 0

```python
def create_plan(evidence_data, advisory_data=None):
    """
    Creates a plan based on evidence data. Advisory data must not influence the plan.
    """
    # Ensure authoritative evidence is provided
    if not evidence_data or not validate_authoritative_data(evidence_data):
        raise ValueError("Plan must be based on authoritative evidence only")

    # Check if advisory data is provided
    if advisory_data:
        # Log advisory data for audit purposes but DO NOT use it for decisions
        log_advisory_data(advisory_data)

        # Explicitly defer advisory data from decision-making
        advisory_data = defer_advisory_data(advisory_data)

    # Create the plan based on authoritative evidence only
    plan = {
        "evidence_snapshot_id": evidence_data["evidence_snapshot_id"],
        "policy_snapshot_id": evidence_data["policy_snapshot_id"],
        "evidence_ids": evidence_data["evidence_ids"],
        # other necessary plan details
    }

    # Return the final plan based on authoritative data
    return plan

def validate_authoritative_data(evidence_data):
    """
    Validate that the evidence data is authoritative.
    """
    return evidence_data.get("evidence_snapshot_id") is not None and evidence_data.get("policy_snapshot_id") is not None

```

## Payload 3

- Message: `1d5c9d67-c634-4622-9fc7-8bb5f65b9853` (assistant, channel none)
- Language: `python`
- Nearby path hints: none
- Redactions: 0

```python
def log_advisory_data(advisory_data):
    """
    Log advisory data for audit purposes, but do not use it in decision-making.
    """
    print("Logging advisory data for audit:", advisory_data)

def defer_advisory_data(advisory_data):
    """
    Defer advisory data by marking it as non-authoritative. Do not allow it to influence decisions.
    """
    return {"status": "deferred", "reason": "Advisory data cannot influence decision"}

```

## Payload 4

- Message: `1d5c9d67-c634-4622-9fc7-8bb5f65b9853` (assistant, channel none)
- Language: `python`
- Nearby path hints: none
- Redactions: 0

```python
def approve_plan(plan, advisory_data=None):
    """
    Approve a plan only if it is based on authoritative evidence.
    Advisory data must not influence the decision.
    """
    if not plan or not validate_plan(plan):
        raise ValueError("Plan is missing required fields or is not valid")

    if advisory_data:
        # Log and defer advisory data to ensure it's not used in decision-making
        log_advisory_data(advisory_data)
        advisory_data = defer_advisory_data(advisory_data)

    # Check that the plan is based on authoritative evidence
    if not validate_authoritative_data(plan):
        raise ValueError("Plan must be based on authoritative evidence only")

    # If the plan is valid, approve it
    print("Plan approved:", plan)
    return plan

```

## Payload 5

- Message: `26f4dd9f-2c2c-45c3-9574-f774c2452c40` (assistant, channel none)
- Language: `json`
- Nearby path hints: none
- Redactions: 0

```json
   {
       "type": "object",
       "properties": {
           "file_hash": {"type": "string"},
           "extractor_binary_hash": {"type": "string"},
           "extractor_config_hash": {"type": "string"},
           "schema_version": {"type": "string"},
           "policy_snapshot_id": {"type": "string"},
           "evidence_snapshot_id": {"type": "string"},
           "model_hash": {"type": "string"},
           "advisory_retrieval_set_id": {"type": "string"}
       },
       "required": ["file_hash", "extractor_binary_hash", "extractor_config_hash", "schema_version", "policy_snapshot_id", "evidence_snapshot_id"]
   }
   
```

## Payload 6

- Message: `432f24d9-f1a2-45d5-9b1c-b35f1a65d336` (assistant, channel none)
- Language: `json`
- Nearby path hints: none
- Redactions: 0

```json
   {
       "type": "object",
       "properties": {
           "schema_name": {"type": "string"},
           "schema_version": {"type": "string"},
           "data": {"type": "object"}
       },
       "required": ["schema_name", "schema_version", "data"]
   }
   
```

## Payload 7

- Message: `5eb1143e-968f-40da-82d3-26ec4b786c07` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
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

## Payload 8

- Message: `60757b44-46ba-4999-a047-2247a329b304` (assistant, channel none)
- Language: `json`
- Nearby path hints: none
- Redactions: 0

```json
{
    "type": "object",
    "properties": {
        "evidence_snapshot_id": {"type": "string"},
        "evidence_ids": {"type": "array", "items": {"type": "string"}},
        "schema_version": {"type": "string"},
        "policy_snapshot_id": {"type": "string"}
    },
    "required": ["evidence_snapshot_id", "evidence_ids", "schema_version", "policy_snapshot_id"]
}

```

## Payload 9

- Message: `8b62774e-1db2-4ff3-935f-f3f3a2c6dcc7` (assistant, channel none)
- Language: `json`
- Nearby path hints: none
- Redactions: 0

```json
   {
       "RESOLVED": "Resolved",
       "UNKNOWN": "Unknown",
       "UNKNOWN_PENDING": "Unknown Pending",
       "BLOCKED_HUMAN": "Blocked by Human",
       "CONFLICT": "Conflict",
       "HALT_CONFLICT": "Halt due to Conflict",
       "HALT_STRUCTURAL": "Halt due to Structural Failure"
   }
   
```

## Payload 10

- Message: `8d7001ad-7c6c-4c6b-9463-7de30b8460c9` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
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

## Payload 11

- Message: `8d7001ad-7c6c-4c6b-9463-7de30b8460c9` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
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

## Payload 12

- Message: `9b08dad2-f0ae-4487-a9bb-197db312a1c6` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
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

## Payload 13

- Message: `9d95ff66-70e5-464a-8cdf-3bd64b1ba0a4` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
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

## Payload 14

- Message: `a78285be-810d-4609-a105-288d9f0e77de` (assistant, channel none)
- Language: `json`
- Nearby path hints: none
- Redactions: 0

```json
   {
       "type": "object",
       "properties": {
           "evidence_snapshot_id": {"type": "string"},
           "evidence_ids": {
               "type": "array",
               "items": {"type": "string"}
           },
           "schema_version": {"type": "string"},
           "policy_snapshot_id": {"type": "string"}
       },
       "required": ["evidence_snapshot_id", "evidence_ids", "schema_version", "policy_snapshot_id"]
   }
   
```

## Payload 15

- Message: `a821a76c-bdad-4782-b4e9-47344e5f4de8` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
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

## Payload 16

- Message: `aee56357-6b49-4958-a07c-60794d9bb6a2` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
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

## Payload 17

- Message: `b77b77bd-dd43-422b-8fac-431fcfa508c4` (assistant, channel none)
- Language: `json`
- Nearby path hints: none
- Redactions: 0

```json
   {
       "type": "object",
       "properties": {
           "is_advisory": {"type": "boolean", "default": true},
           "advisory_text": {"type": "string"},
           "source": {"type": "string"}
       }
   }
   
```

## Payload 18

- Message: `bfcc3ff5-119e-4e2a-bcfb-7773a2e0a5f4` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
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

```

## Payload 19

- Message: `c7c47574-4a67-4415-8563-2fd7bf7bf12c` (assistant, channel none)
- Language: `plaintext`
- Nearby path hints: none
- Redactions: 0

```plaintext
   All artifacts (EvidenceObjects, IdentityObjects, QualityObjects, etc.) must bind to an immutable `evidence_snapshot_id`. This ensures that each decision or conclusion is reproducible and traceable.
   
```

## Payload 20

- Message: `c7c47574-4a67-4415-8563-2fd7bf7bf12c` (assistant, channel none)
- Language: `plaintext`
- Nearby path hints: none
- Redactions: 0

```plaintext
   Advisory outputs (RAG, external sources, heuristics) are non-authoritative. They must never influence decision-making, comparisons, or stop-state transitions. If conflicts arise, the advisory output must defer to the authoritative evidence.
   
```

## Payload 21

- Message: `c7c47574-4a67-4415-8563-2fd7bf7bf12c` (assistant, channel none)
- Language: `plaintext`
- Nearby path hints: none
- Redactions: 0

```plaintext
   Artifacts must reference schema versions. Any schema version mismatch should result in a rejection and hard fail. Artifacts that do not match expected versions must not be processed.
   
```

## Payload 22

- Message: `c7c47574-4a67-4415-8563-2fd7bf7bf12c` (assistant, channel none)
- Language: `plaintext`
- Nearby path hints: none
- Redactions: 0

```plaintext
   Ensure all decisions and comparisons use the predefined stop-states. If `CONFLICT` is detected, the state must defer until resolved. No arbitrary stop-states should be introduced.
   
```

## Payload 23

- Message: `c7c47574-4a67-4415-8563-2fd7bf7bf12c` (assistant, channel none)
- Language: `plaintext`
- Nearby path hints: none
- Redactions: 0

```plaintext
   Every artifact should log its `evidence_snapshot_id`, `schema_version`, and `stop-state`. Any artifact that fails validation must log the specific validation error and **reason**.
   
```

## Payload 24

- Message: `c7c47574-4a67-4415-8563-2fd7bf7bf12c` (assistant, channel none)
- Language: `plaintext`
- Nearby path hints: none
- Redactions: 0

```plaintext
   Log every state change for artifacts. If an artifact transitions from `UNKNOWN` to `RESOLVED`, capture the reason and store it for audit.
   
```

## Payload 25

- Message: `c7c47574-4a67-4415-8563-2fd7bf7bf12c` (assistant, channel none)
- Language: `plaintext`
- Nearby path hints: none
- Redactions: 0

```plaintext
   Write unit tests to verify that advisory data does not influence decision-making. Ensure that if advisory data conflicts with authoritative evidence, it is deferred appropriately.
   
```

## Payload 26

- Message: `c7c47574-4a67-4415-8563-2fd7bf7bf12c` (assistant, channel none)
- Language: `plaintext`
- Nearby path hints: none
- Redactions: 0

```plaintext
   Create integration tests that simulate artifacts going through the entire process. Verify that artifacts are validated against schema versions, and that any changes to the determinism envelope result in a new artifact ID.
   
```

## Payload 27

- Message: `c7c47574-4a67-4415-8563-2fd7bf7bf12c` (assistant, channel none)
- Language: `plaintext`
- Nearby path hints: none
- Redactions: 0

```plaintext
   Test conflict handling between advisory data and authoritative evidence. Verify that `HALT_CONFLICT` stops execution and prompts human intervention if necessary.
   
```

## Payload 28

- Message: `cca335e8-1bd4-4170-bc3c-3b318c5cdb08` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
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

## Payload 29

- Message: `d03ea453-9d38-40d0-bb44-f64e4dfa8533` (assistant, channel none)
- Language: `json`
- Nearby path hints: none
- Redactions: 0

```json
       {
           "type": "object",
           "properties": {
               "is_advisory": {"type": "boolean", "default": true},
               "advisory_text": {"type": "string"},
               "source": {"type": "string"}
           },
           "required": ["is_advisory", "advisory_text", "source"]
       }
       
```

## Payload 30

- Message: `e0d2e16d-6980-42cb-a04a-1dfac6cf03cf` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
PROJECT CHARTER (AUTHORITATIVE)

PROJECT NAME:
Aletheia Forensis

PURPOSE:
Aletheia Forensis is a forensic-quality system for determining truth,
correctness, and quality within a personal movie library.

Its purpose is to:
- determine what each video file actually contains
- detect and explain errors (mislabels, duplicates, inferior versions)
- rank versions by objective playback quality
- produce trusted, reviewable outputs, including a complete movie archive

The system analyzes, explains, and proposes — it never silently acts.

PRIMARY OBJECTIVES (PRIORITY ORDER):

1. Establish Truth
   - What movie does each file represent?
   - Is it mislabeled?
   - Is it duplicate content?

2. Enforce Correctness
   - No two files containing the same movie content may exist under different names
   - Mislabeling is always an error to be identified and corrected

3. Assess Quality
   - When multiple versions of the same movie exist, determine which is objectively better
   - Inferiority must be explainable and evidence-based, not subjective

4. Protect Data
   - Read-only by default
   - No destructive actions without explicit human approval
   - All actions must be reversible or safely abortable

5. Produce Trusted Outputs
   - Quality control reports
   - Duplicate and mislabel reports
   - Proposed correction plans (dry-run only)
   - A canonical movie archive list derived from verified truth and quality

NON-GOALS:

This project is NOT:
- a downloader
- a scraper-first metadata system
- a Jellyfin or Plex replacement
- an auto-fixing black box
- a system that guesses when evidence is insufficient

Accuracy and trust take precedence over automation.

CORE PRINCIPLES (NON-NEGOTIABLE):

- Determinism  
  Same inputs + same evidence + same policy → same outputs

- Evidence Over Assumption  
  Every claim must cite authoritative evidence
  If evidence conflicts or is insufficient, the system must say “UNKNOWN”

- Safety by Design  
  Plans before actions
  No silent execution
  No cascading destructive operations

- Human Authority  
  The system proposes
  A human approves
  Nothing irreversible happens automatically

TRUTH & EVIDENCE HIERARCHY:

Authoritative (highest):
- Local, verifiable evidence
  - Media fingerprints and hashes
  - Runtime and stream structure
  - Codec, resolution, layout
  - Observable playback properties

Derived local inference:
- IdentityObjects
- QualityObjects
- DuplicateObjects
(bound to immutable evidence snapshots)

Advisory (non-authoritative):
- Online sources
- External databases
- Heuristics and model suggestions

Descriptive only (never authoritative):
- Filenames
- Folder names
- Embedded media metadata
- Titles, tags, posters, summaries

If authoritative evidence conflicts, the system MUST halt.

QUALITY PHILOSOPHY (AUTHORITATIVE):

Quality is the faithfulness, integrity, and technical excellence of the
audiovisual presentation.

Quality is strictly objective.

Priority order (LOCKED):
1. Visual quality
2. Audio quality
3. Evidence completeness

Ambiguity is a negative quality signal.
Missing evidence counts against a file.
Metadata may clarify ties but must never override observable playback quality.

FINAL CONSTRAINT:

When unsure, the system must stop.
Silence or refusal is always preferable to being wrong.

```

## Payload 31

- Message: `e229ad8b-4b2b-4646-9690-e5cf280b0bad` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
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

## Payload 32

- Message: `e229ad8b-4b2b-4646-9690-e5cf280b0bad` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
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