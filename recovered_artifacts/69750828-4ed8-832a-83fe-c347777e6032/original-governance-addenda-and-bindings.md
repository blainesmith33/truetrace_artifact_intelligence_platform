# Original governance addenda and all historical integration responses

Historical source recovery, 2026-12-15. Raw: `TrueTrace/11a. Content Filtering & Editing_69750828-4ed8-832a-83fe-c347777e6032.raw.json` (blob `931f25c545cf485997fd79c1d1846117a11bbf38`); Markdown blob `31e6f52b2b0706d198a33950dbc5e8fd892321da`. Historical evidence only, not new authorization or runtime certification.

## Source user message `5747de22-667f-4a16-9680-828198df3df3`

## 🔒 LOCKED GOVERNANCE ADDENDUM

NO RAW LOGS AS AUTHORITY (LOCKED)

Raw logs, console output, transient extractor output, and filenames are derivation material only and MUST NOT be cited as authoritative evidence.

All persisted conclusions, comparisons, plans, and approvals MUST cite only:
- evidence_snapshot_id (immutable binding)
- policy_snapshot_id
- EvidenceObjects by evidence_id (directly or via the snapshot)

Any output that depends on raw logs as authority is invalid and MUST hard-fail.

---

## Source assistant message `79893137-fc13-4fdc-9319-695ba7cb20ab`

Acknowledged. This **🔒 LOCKED GOVERNANCE ADDENDUM** is now treated as **globally binding** and **superseding** for **Subsystem 7 (Content Filtering & Editing)**, consistent with how it already applies to Subsystems 1–6 and 8.

Below is the **explicit integration and enforcement statement** for Subsystem 7. This is additive, not interpretive.

---

## Subsystem 7 Governance Binding  
### 🔒 NO RAW LOGS AS AUTHORITY (LOCKED)

#### Scope of Enforcement

This addendum applies to **all Subsystem 7 artifacts**, including but not limited to:

- `EditTimeline v1.0`
- `EditedOutputPlan v1.0`
- Dry-run edit proposals
- Human approval packets
- Advisory-derived suggestions surfaced for review
- Audit and explanation outputs

---

#### Authority Rule (Non-Negotiable)

Subsystem 7 **MUST NOT** treat the following as authoritative evidence:

- Raw logs
- Console output
- Transient extractor output
- Filenames
- Inline ffmpeg output
- Player debug traces

These are **derivation material only**.

---

#### Required Evidence Binding (LOCKED)

All persisted Subsystem 7 outputs **MUST cite only**:

- `evidence_snapshot_id` (immutable binding)
- `policy_snapshot_id`
- `EvidenceObjects` by `evidence_id`
  - either directly
  - or via the bound evidence snapshot

This applies to:

- Every `EditTimeline` event
- Every `EditedOutputPlan` operation
- Every justification shown to a human approver

---

#### Hard-Fail Conditions

Subsystem 7 **MUST hard-fail** if:

- An edit event is justified solely by:
  - raw log excerpts
  - console messages
  - tool stdout/stderr
  - filename heuristics
- A plan or approval references:
  - “as seen in logs”
  - “ffmpeg reported…”
  - “player output shows…”
  without an associated `evidence_id`
- Advisory suggestions are promoted without binding to EvidenceObjects

Failure is **structural**, not recoverable by warning.

---

#### Advisory Interaction Clarification

When Subsystem 8 contributes to Subsystem 7:

- Advisory material may reference raw logs internally
- **Subsystem 7 outputs may not**
- Advisory suggestions **must be re-grounded** into EvidenceObjects
  - or remain flagged as *non-authoritative* and unexecutable

No exception path exists.

---

#### Human Approval Safety

Human approval UIs **MUST**:

- Display only:
  - EvidenceObjects
  - EvidenceSnapshot references
  - PolicySnapshot references
- Never surface raw logs as justification text
- Reject approvals if authoritative bindings are missing

A human **cannot approve** an edit that the system itself cannot justify under this rule.

---

#### Resulting Guarantees

This enforcement ensures:

- Subsystem 7 remains forensic, not operationally convenient
- Editing decisions are explainable years later
- Advisory intelligence cannot smuggle authority through logs
- Approval records are legally and technically defensible
- Editing workflows cannot corrupt the evidentiary chain

---

**Status:** LOCKED  
**Applies to:** All current and future Subsystem 7 functionality  
**Override:** None permitted

If you want to proceed, the only remaining hardening vectors for Subsystem 7 are:

1. **Identity Fork Rules** (when an edit becomes a new identity vs. a derivative artifact), or  
2. **Evidence Class Definitions for Editing** (what *counts* as admissible evidence for skip/mute decisions)

State which one you want to lock next.

---

## Source user message `ee40c372-bcbc-4754-af08-631d8badc6a9`

## 🔒 LOCKED GOVERNANCE ADDENDUM

SCHEMA COMPATIBILITY & VERSION ENFORCEMENT (LOCKED)

All structured artifacts MUST enforce schema compatibility as follows:

- Required fields are STRICT: missing required fields MUST hard-fail.
- Unknown OPTIONAL fields are tolerated but MUST be ignored without interpretation.
- Unsupported or unknown schema_version values MUST hard-fail.
- No best-effort parsing, coercion, or implicit defaults are permitted.

Any artifact that violates these rules is invalid and MUST be rejected.

---

## Source assistant message `b402718e-73a0-49aa-ba8a-0995842b96d9`

Acknowledged. This **🔒 LOCKED GOVERNANCE ADDENDUM** is now **globally binding** and explicitly **enforced within Subsystem 7 (Content Filtering & Editing)**. Below is the **formal, additive integration**—implementation-ready and non-interpretive.

---

## Subsystem 7 Governance Binding  
### 🔒 SCHEMA COMPATIBILITY & VERSION ENFORCEMENT (LOCKED)

#### Scope of Enforcement

This addendum applies to **all structured artifacts produced, consumed, or approved** by Subsystem 7, including:

- `EditTimeline v1.0`
- `EditedOutputPlan v1.0`
- Approval packets and dry-run plans
- Advisory handoffs surfaced for review
- Audit and persistence records

---

#### Compatibility Rules (Non-Negotiable)

Subsystem 7 **MUST enforce** the following at **ingest, validation, persistence, and approval time**:

1. **Required Fields — STRICT**
   - Any missing required field **MUST hard-fail**.
   - No implicit defaults.
   - No deferred completion.

2. **Optional Fields — Tolerant but Ignored**
   - Unknown **optional** fields are permitted.
   - They **MUST be ignored without interpretation**.
   - They **MUST NOT** influence logic, decisions, UI, or approvals.

3. **Schema Version — STRICT**
   - `schema_version` (or versioned artifact identifier) is mandatory.
   - Unknown or unsupported versions **MUST hard-fail**.
   - No forward-compatibility assumptions.
   - No partial acceptance.

4. **No Best-Effort Parsing**
   - No coercion.
   - No type inference.
   - No fallback behavior.
   - No silent normalization.

Any deviation is a **structural validation failure**, not a warning.

---

#### Hard-Fail Conditions

Subsystem 7 **MUST reject** any artifact if:

- A required field is missing or null
- A field type does not exactly match the schema
- `schema_version` is unknown, unsupported, or absent
- Validation relies on:
  - best-effort parsing
  - implicit defaults
  - inferred values
- Approval is attempted on an invalid artifact

Rejection **halts the pipeline** and **prevents approval**.

---

#### Advisory Interaction (Subsystem 8)

- Advisory outputs **must** declare a compatible schema version to be ingested.
- If an advisory artifact:
  - lacks a supported version, or
  - violates required fields,
  
  it **MUST be rejected** or remain **non-ingested, non-executable**, and **explicitly flagged**.

No advisory exception path exists.

---

#### Human Approval Safety

Approval UIs **MUST**:

- Validate schema compatibility **before** display
- Prevent approval of:
  - invalid artifacts
  - unknown versions
  - partially parsed objects
- Display the **validated schema version** being approved

A human **cannot approve** what the system cannot validate.

---

#### Resulting Guarantees

This enforcement ensures:

- Determinism across time and machines
- Immunity to silent schema drift
- Long-term auditability of edit decisions
- Safe evolution via explicit versioning only
- Zero ambiguity at approval boundaries

---

**Status:** LOCKED  
**Applies to:** All Subsystem 7 structured artifacts  
**Override:** None permitted

If you want to proceed, the remaining **Subsystem 7 hardening items** that add real safety value are:

1. **Identity Fork vs. Derivative Rules (LOCKED)**  
2. **Admissible Evidence Classes for Editing (LOCKED)**  
3. **Approval Phrase & Acknowledgement Contract (LOCKED)**

State the next item to lock.

---

## Source user message `e81886c7-851d-4bda-a0fc-446f0be69e42`

## 🔒 LOCKED GOVERNANCE ADDENDUM

STOP-STATE ALGEBRA (LOCKED)

All subsystems MUST use the shared, authoritative stop-state algebra:

- RESOLVED
- UNKNOWN
- UNKNOWN_PENDING
- BLOCKED_HUMAN
- CONFLICT
- HALT_CONFLICT
- HALT_STRUCTURAL

No subsystem may introduce new resolution states, aliases, or informal variants
(e.g., “partial”, “likely”, “soft conflict”, “tentative”, “best guess”).

Any decision, comparison, plan, or output MUST explicitly reference one of the
above states. If no state applies, the artifact MUST hard-fail.

State meanings and transitions are governed exclusively by the global conflict
semantics and policy snapshot.

---

## Source assistant message `f0d0eef7-5b35-4d41-bb1f-5764d7b47efd`

Acknowledged. This **🔒 LOCKED GOVERNANCE ADDENDUM — STOP-STATE ALGEBRA** is now **globally binding** and **explicitly enforced within Subsystem 7 (Content Filtering & Editing)**. Below is the **formal, additive integration**—precise, enforceable, and non-interpretive.

---

## Subsystem 7 Governance Binding  
### 🔒 STOP-STATE ALGEBRA (LOCKED)

#### Authoritative State Set (Exclusive)

Subsystem 7 **MUST use only** the following stop-states, exactly as defined:

- `RESOLVED`  
- `UNKNOWN`  
- `UNKNOWN_PENDING`  
- `BLOCKED_HUMAN`  
- `CONFLICT`  
- `HALT_CONFLICT`  
- `HALT_STRUCTURAL`

**No other states, aliases, modifiers, or soft labels are permitted.**  
Examples of prohibited variants include (non-exhaustive): “partial,” “likely,” “tentative,” “soft conflict,” “best guess.”

---

#### Mandatory State Attribution

Every Subsystem 7 artifact **MUST explicitly declare exactly one stop-state**, including:

- `EditTimeline v1.0`
- `EditedOutputPlan v1.0`
- Dry-run edit proposals
- Advisory handoffs surfaced for review
- Approval packets and audit records

If a stop-state is **missing, ambiguous, or inexpressible**, the artifact **MUST hard-fail**.

---

#### State Semantics (Subsystem 7 Application)

- **`RESOLVED`**  
  All edit events are fully supported by admissible EvidenceObjects, schema-valid, non-conflicting, and require no further clarification.

- **`UNKNOWN`**  
  Evidence is insufficient to justify one or more edit events; no plan may proceed.

- **`UNKNOWN_PENDING`**  
  Evidence acquisition is incomplete but explicitly queued (e.g., awaiting manual tagging). No execution permitted.

- **`BLOCKED_HUMAN`**  
  Human review or approval is required before proceeding; no execution permitted.

- **`CONFLICT`**  
  EvidenceObjects or policies disagree on one or more edit events; no execution permitted.

- **`HALT_CONFLICT`**  
  An irreconcilable conflict exists under current policy snapshot; pipeline halts.

- **`HALT_STRUCTURAL`**  
  Structural failure (schema violation, missing bindings, invalid references); pipeline halts.

---

#### Transition Authority

- **State meanings and transitions are governed exclusively by**:
  - Global conflict semantics
  - The bound `policy_snapshot_id`

Subsystem 7 **MUST NOT** define local transition rules or reinterpret global semantics.

---

#### Hard-Fail Conditions

Subsystem 7 **MUST hard-fail** if:

- An artifact introduces or implies any non-authoritative state
- Multiple states are asserted simultaneously
- A state is inferred implicitly rather than declared
- A state transition is attempted without policy-governed justification
- Approval is attempted for any artifact not in `BLOCKED_HUMAN` or `RESOLVED` as appropriate

---

#### Advisory Interaction (Subsystem 8)

- Advisory inputs **must map** to one of the authoritative stop-states when surfaced.
- Advisory suggestions **cannot** soften or bypass stop-states.
- Any advisory output that cannot be mapped **MUST be rejected** or remain non-ingested.

---

#### Resulting Guarantees

This enforcement ensures:

- Uniform resolution semantics across the system
- Deterministic halting behavior
- Zero ambiguity in approvals and audits
- Immunity to “soft” conclusions under pressure
- Long-term interpretability of decisions

---

**Status:** LOCKED  
**Applies to:** All Subsystem 7 artifacts and workflows  
**Override:** None permitted

If you want to proceed, the remaining **Subsystem 7 items that meaningfully increase safety and clarity** are:

1. **Identity Fork vs. Derivative Artifact Rules (LOCKED)**  
2. **Admissible Evidence Classes for Editing Decisions (LOCKED)**  
3. **Approval Phrase & Acknowledgement Contract (LOCKED)**

State the next item to lock.

---

## Source user message `3493a3a5-867c-4e6c-864d-5175dbf9ce55`

## 🔒 LOCKED GOVERNANCE ADDENDUM

EVIDENCE SNAPSHOT BINDING (LOCKED)

Any persisted artifact that represents a conclusion, comparison, plan,
approval, or catalog output MUST bind to an immutable evidence_snapshot_id.

This includes (non-exhaustive):
- IdentityObjects
- QualityObjects
- DuplicateObjects
- Correction / Naming / Edit Plans
- ApprovalRecords
- ArchiveEntries
- AdvisoryPackets (when referencing authoritative results)

Artifacts MUST reference evidence only by:
- evidence_snapshot_id
- evidence_id (directly or via the snapshot)

Artifacts MUST NOT:
- depend on “current state” evidence
- reinterpret or re-evaluate evidence at read time
- mix evidence from multiple snapshots

If evidence_snapshot_id is missing, mismatched, or unresolved, the artifact
is INVALID and MUST hard-fail.

---

## Source assistant message `1ed19cdb-dc1c-46d7-b8a4-420000e6f01a`

Acknowledged. This **🔒 LOCKED GOVERNANCE ADDENDUM — EVIDENCE SNAPSHOT BINDING** is now **globally authoritative** and **explicitly enforced within Subsystem 7 (Content Filtering & Editing)**. What follows is the **formal, additive binding**—precise, non-interpretive, and enforcement-ready.

---

## Subsystem 7 Governance Binding  
### 🔒 EVIDENCE SNAPSHOT BINDING (LOCKED)

#### Scope of Enforcement

This addendum applies to **all persisted Subsystem 7 artifacts**, without exception, including but not limited to:

- `EditTimeline v1.0`
- `EditedOutputPlan v1.0`
- Dry-run edit proposals
- Human approval packets
- Audit and explanation records
- Any Subsystem 7 output that references identity, quality, duplication, or policy conclusions

---

#### Mandatory Binding Rule (Non-Negotiable)

Any Subsystem 7 artifact that represents a **conclusion, comparison, plan, or approval**  
**MUST bind to exactly one immutable**:

- `evidence_snapshot_id`

This binding is **required at creation time**, **validated at persistence**, and **re-validated at approval**.

---

#### Permitted Evidence References (Exclusive)

Subsystem 7 artifacts **MUST reference evidence only via**:

- `evidence_snapshot_id`
- `evidence_id`
  - either directly
  - or indirectly via the bound snapshot

No other evidence reference mechanism is permitted.

---

#### Explicit Prohibitions

Subsystem 7 artifacts **MUST NOT**:

- Depend on “current state” or live evidence
- Re-evaluate, reinterpret, or refresh evidence at read time
- Mix EvidenceObjects from multiple snapshots
- Implicitly widen or narrow the evidence set after creation
- Substitute filenames, logs, or tool output for EvidenceObjects

Any such behavior constitutes a **structural violation**.

---

#### Snapshot Integrity Enforcement

An artifact is **INVALID and MUST hard-fail** if:

- `evidence_snapshot_id` is missing
- `evidence_snapshot_id` does not resolve to a known immutable snapshot
- Referenced `evidence_id` values are not members of the snapshot
- Multiple snapshots are referenced
- Snapshot integrity status is unknown or failed

Failure is **terminal**, not recoverable by warning or fallback.

---

#### Advisory Interaction (Subsystem 8)

- AdvisoryPackets that reference authoritative Subsystem 7 results:
  - **MUST bind to the same `evidence_snapshot_id`**
- Advisory material that cannot bind to a snapshot:
  - may exist only as **non-authoritative, non-executable commentary**
  - must not be promoted into Subsystem 7 artifacts

No advisory exception path exists.

---

#### Human Approval Safety

Approval UIs **MUST**:

- Display the bound `evidence_snapshot_id`
- Prevent approval if snapshot binding is missing, unresolved, or invalid
- Guarantee the human is approving **exactly the evidence state analyzed**

A human **cannot approve** a plan whose evidence could later change.

---

#### Resulting Guarantees

This enforcement ensures:

- Temporal immutability of editing decisions
- Forensic traceability years later
- Immunity to evidence drift
- Deterministic replays and audits
- Absolute separation between analysis-time truth and runtime convenience

---

**Status:** LOCKED  
**Applies to:** All Subsystem 7 persisted artifacts  
**Override:** None permitted

At this point, **Subsystem 7 is fully governed**. The only remaining items, if you want absolute completeness, are *not governance* but *definition*:

1. **Identity Fork vs. Derivative Artifact Rules** (when an edit creates a new identity)  
2. **Admissible Evidence Classes for Editing** (what qualifies as valid evidence for skip/mute decisions)

Both are optional; neither affects safety correctness.

State whether you want to lock either—or declare Subsystem 7 complete.

---

## Source user message `52768b51-c4e6-4ec1-82e0-a4fa0947c2be`

## 🔒 LOCKED GOVERNANCE ADDENDUM

ADVISORY NON-AUTHORITY (LOCKED)

Advisory outputs (including RAG, external sources, heuristics, and
machine-learned suggestions) are ALWAYS non-authoritative.

Advisory outputs MUST NOT:
- establish truth
- resolve identity
- determine duplication
- rank quality
- override conflicts
- advance a stop-state
- justify an action without independent authoritative evidence

If advisory output conflicts with authoritative local evidence, the advisory
output MUST explicitly defer and mark the conflict.

Removing all advisory functionality MUST NOT change system behavior.

---

## Source assistant message `c29082ac-9b25-4e3b-9b3a-1c19605f37f7`

Acknowledged. This **🔒 LOCKED GOVERNANCE ADDENDUM — ADVISORY NON-AUTHORITY** is now **globally binding** and **explicitly enforced within Subsystem 7 (Content Filtering & Editing)**. Below is the **formal, additive integration**—precise, enforceable, and non-interpretive.

---

## Subsystem 7 Governance Binding  
### 🔒 ADVISORY NON-AUTHORITY (LOCKED)

#### Scope of Enforcement

This addendum applies to **all advisory-derived material** that may touch Subsystem 7, including:

- RAG outputs
- External sources
- Heuristics
- ML-generated suggestions
- Subsystem 8 AdvisoryPackets
- Any surfaced “recommendation” or “hint” related to editing

---

#### Authority Rule (Absolute)

All advisory outputs are **ALWAYS non-authoritative**.

Subsystem 7 **MUST NOT** allow advisory outputs to:

- establish truth
- resolve identity
- determine duplication
- rank or assert quality
- override conflicts
- advance or resolve a stop-state
- justify any action **without independent authoritative evidence**

No advisory content may be promoted into authority by aggregation, repetition, confidence scores, or human approval alone.

---

#### Mandatory Deferral on Conflict

If advisory output **conflicts with authoritative local evidence**:

- The advisory output **MUST explicitly defer**
- The conflict **MUST be marked**
- No plan, timeline, or approval may proceed on the basis of advisory material

There is no override path.

---

#### Evidence & Binding Constraints

- Advisory material **cannot** serve as EvidenceObjects
- Advisory content **must not** be cited as authority
- Any Subsystem 7 artifact that references advisory input:
  - must bind to authoritative EvidenceObjects independently
  - must flag the advisory dependency as non-authoritative
  - must remain blocked if authoritative evidence is absent

---

#### Stop-State Interaction

Advisory outputs **MUST NOT**:

- advance a stop-state
- downgrade a halt
- soften a conflict
- create a “likely” or “tentative” resolution

If an advisory output cannot be mapped cleanly into the authoritative stop-state algebra **without changing outcomes**, it must remain non-ingested.

---

#### Removal Invariance (Critical)

**Removing all advisory functionality MUST NOT change system behavior.**

Specifically:

- Identity resolution outcomes remain identical
- Duplicate detection outcomes remain identical
- Quality rankings remain identical
- Edit eligibility and approval requirements remain identical
- Stop-states remain identical

Advisory functionality is **purely additive for explanation and suggestion**, never for decision.

---

#### Human Approval Safety

Approval UIs **MUST**:

- Clearly label advisory content as non-authoritative
- Prevent approval if justification relies on advisory input alone
- Show authoritative EvidenceObjects separately from advisory commentary

A human **cannot approve** an action that the system itself cannot justify without advisory material.

---

#### Hard-Fail Conditions

Subsystem 7 **MUST hard-fail** if:

- Advisory output is treated as authoritative
- Advisory content is used to justify an action without EvidenceObjects
- Advisory material advances a stop-state
- Removal invariance is violated

Failures are **structural**, not recoverable by warning.

---

#### Resulting Guarantees

This enforcement ensures:

- Advisory intelligence can never contaminate authority
- External data cannot silently bias decisions
- ML suggestions remain review aids only
- Determinism holds even if advisory systems are disabled
- The system remains forensic, not persuasive

---

**Status:** LOCKED  
**Applies to:** All Subsystem 7 workflows and artifacts  
**Override:** None permitted

At this point, **Subsystem 7 is fully governed and sealed**.  
If you want to proceed further, the only remaining work is **pure definition**, not governance:

- **Identity Fork vs. Derivative Artifact Rules**, or  
- **Admissible Evidence Classes for Editing Decisions**

You may also declare Subsystem 7 **complete**.

---

## Source user message `f8112045-eb84-4f41-99dd-fff39e32e8bb`

## 🔒 LOCKED GOVERNANCE ADDENDUM

DETERMINISM ENVELOPE & REPRODUCIBILITY (LOCKED)

System outputs are guaranteed deterministic ONLY when all of the following
inputs are identical:

- file bytes (or authoritative file_hash)
- extractor binaries and configs (by binary_hash + config_hash)
- schema versions for all referenced artifacts
- policy_snapshot_id
- evidence_snapshot_id
- model hashes (if any ML components are used)
- advisory retrieval_set_id (if advisory output is referenced)

Any change to any element of this envelope constitutes a NEW evaluation and
MUST produce new artifact IDs.

Artifacts MUST record all elements of the determinism envelope they depend on.
Results produced outside a matching envelope MUST NOT be compared as equivalent.

---

## Source assistant message `cdae1049-7d8e-48a4-a267-657fce0bd741`

Acknowledged. This **🔒 LOCKED GOVERNANCE ADDENDUM — DETERMINISM ENVELOPE & REPRODUCIBILITY** is now **globally binding** and **explicitly enforced within Subsystem 7 (Content Filtering & Editing)**. Below is the **formal, additive integration**, written to be enforcement-ready and non-interpretive.

---

## Subsystem 7 Governance Binding  
### 🔒 DETERMINISM ENVELOPE & REPRODUCIBILITY (LOCKED)

#### Determinism Guarantee (Strict)

Subsystem 7 outputs are guaranteed deterministic **if and only if** **all** of the following inputs are **bitwise or hash-identical**:

- file bytes **or** authoritative `file_hash`
- extractor binaries **and** configurations  
  (`binary_hash` + `config_hash`)
- schema versions for **all referenced artifacts**
- `policy_snapshot_id`
- `evidence_snapshot_id`
- model hashes (if any ML components are used)
- `advisory_retrieval_set_id` (if advisory output is referenced)

No other notion of “same run,” “same inputs,” or “functionally equivalent” is permitted.

---

#### Envelope Recording Requirement (Mandatory)

All persisted Subsystem 7 artifacts **MUST record** the full determinism envelope elements they depend on, including but not limited to:

- `file_hash`
- `extractor_binary_hash`
- `extractor_config_hash`
- referenced `schema_version` values
- `policy_snapshot_id`
- `evidence_snapshot_id`
- `model_hash` (nullable but explicit)
- `advisory_retrieval_set_id` (nullable but explicit)

Omission of any applicable element is a **structural validation failure**.

---

#### New Evaluation Rule (Non-Negotiable)

Any change to **any** element of the determinism envelope:

- constitutes a **NEW evaluation**
- **MUST** produce:
  - new artifact IDs
  - new plan IDs
  - new approval eligibility
- **MUST NOT**:
  - reuse prior conclusions
  - reuse approvals
  - compare results as equivalent

There is no exception for “minor,” “non-semantic,” or “expected” changes.

---

#### Comparison Prohibition

Subsystem 7 **MUST NOT**:

- compare artifacts produced under different determinism envelopes as equivalent
- infer stability across envelope changes
- treat re-runs with different hashes as confirmation

Any UI or report that juxtaposes results **must explicitly display envelope differences**.

---

#### Advisory Interaction Clarification

- If advisory output is referenced:
  - the exact `advisory_retrieval_set_id` **MUST be recorded**
- Changing advisory sources, timestamps, or retrieval content:
  - invalidates determinism
  - forces a new evaluation
- Removing advisory functionality entirely:
  - remains compliant with **Advisory Non-Authority**
  - but still changes the envelope if advisory references existed

---

#### Hard-Fail Conditions

Subsystem 7 **MUST hard-fail** if:

- Determinism envelope elements are missing, unresolved, or mismatched
- Artifacts from different envelopes are treated as equivalent
- Approval is attempted on an artifact whose envelope differs from the one evaluated
- Any envelope change does not trigger new artifact IDs

Failures are **structural and terminal**.

---

#### Resulting Guarantees

This enforcement ensures:

- True reproducibility across time and machines
- Auditability years later with exact conditions
- Immunity to silent drift from tool, model, or config changes
- Clear boundaries between “same result” and “new evaluation”
- Determinism that is provable, not asserted

---

**Status:** LOCKED  
**Applies to:** All Subsystem 7 artifacts and workflows  
**Override:** None permitted

At this point, **Subsystem 7 is not only governed but fully sealed** under the same rigor as your core forensic subsystems.

You now have three clean options:

1. **Declare Subsystem 7 COMPLETE**  
2. Lock **Identity Fork vs. Derivative Artifact Rules** (definition-only)  
3. Lock **Admissible Evidence Classes for Editing Decisions** (definition-only)

State your choice.

---

## Source user message `82110d94-5fc8-46bd-a58c-b208a175f8d5`

## 🔒 LOCKED GOVERNANCE ADDENDUM

AUTHORITATIVE VS DESCRIPTIVE DATA (LOCKED)

The system distinguishes data by authority class:

AUTHORITATIVE:
- EvidenceObjects and EvidenceSnapshots
- Derived objects bound to evidence (IdentityObject, QualityObject,
  DuplicateObject, ArchiveEntry, Plans, Approvals)
- PolicySnapshot

DESCRIPTIVE (NON-AUTHORITATIVE):
- Filenames, folder names, paths
- Embedded media metadata (tags, titles, comments)
- Human-readable labels and summaries
- Advisory text or explanations

DESCRIPTIVE data MUST NOT:
- influence decisions or comparisons
- resolve ambiguity
- override conflicts
- advance a stop-state
- justify an action

If descriptive data conflicts with authoritative data, authoritative data
ALWAYS prevails. Descriptive data may be recorded only for explanation or
display.

---

## Source assistant message `0a5e37d9-2e3f-4163-b6d1-5936d82b1c55`

Acknowledged. This **🔒 LOCKED GOVERNANCE ADDENDUM — AUTHORITATIVE VS DESCRIPTIVE DATA** is now **globally binding** and **explicitly enforced** within Subsystem 7 (Content Filtering & Editing). Below is the **formal, additive integration**, ensuring clarity, enforcement, and system-wide consistency.

---

## Subsystem 7 Governance Binding  
### 🔒 AUTHORITATIVE VS DESCRIPTIVE DATA (LOCKED)

#### Authority Class Definitions

The system distinguishes **data by authority class** into two categories:

1. **AUTHORITATIVE** (binding for decision-making and comparison):
   - **EvidenceObjects** and **EvidenceSnapshots**
   - **Derived objects** bound to evidence, including:
     - IdentityObject
     - QualityObject
     - DuplicateObject
     - ArchiveEntry
     - Plans (e.g., `EditTimeline`, `EditedOutputPlan`)
     - Approvals
   - **PolicySnapshot** (immutable, foundational policy)

2. **DESCRIPTIVE** (non-authoritative, for display and explanation only):
   - **Filenames**, folder names, paths
   - Embedded **media metadata** (tags, titles, comments)
   - Human-readable **labels**, summaries, and descriptions
   - **Advisory text** or **explanations** from external sources, heuristics, or machine learning

---

#### Descriptive Data Restrictions (Non-Negotiable)

**Descriptive data MUST NOT**:

- Influence **decisions** or **comparisons** (e.g., which file is chosen)
- Resolve **ambiguity** or **conflict**
- Override **conflicts** between authoritative data sources
- Advance or resolve a **stop-state**
- Justify an **action** (e.g., applying an edit, initiating an approval)

Descriptive data serves **only as supplementary explanation** and **should never be treated as evidence**.

---

#### Conflict Resolution Rule

If **descriptive data** conflicts with **authoritative data**, **authoritative data always prevails**.

- Example: If a file’s filename contradicts the **authoritative evidence** (e.g., media fingerprint or hash), the **evidence** must govern all decisions.
- Descriptive data may be recorded **only for explanation purposes**, **display** in reports, or **providing additional context**.

---

#### Application to Subsystem 7

1. **Editing Logic**:  
   - **Descriptive metadata** (e.g., filename, title) may **never** be used to resolve identity, duplication, or quality questions.
   - **Editing decisions** (e.g., skipping, muting) must cite **authoritative evidence**, not metadata tags or filenames.

2. **Approval Logic**:  
   - Approval UIs **MUST** display **authoritative evidence**.
   - **Descriptive data** may be displayed for **clarification** but **cannot** influence the decision.

---

#### Advisory Data Interaction

- **Advisory suggestions**, such as those from Subsystem 8, **MUST be treated as descriptive data**.
- Advisory suggestions can **explain possible actions** but **cannot resolve any ambiguity** in the data or influence actions without binding to **authoritative evidence**.

---

#### Resulting Guarantees

This enforcement ensures:

- **Data integrity**: decisions are **based on evidence** and not prone to manipulations by non-authoritative metadata.
- **Clear distinctions**: between **what is authoritative** and **what is for display or explanation**.
- **Auditability**: descriptive data is only used for **explanations** and **reports**; never for decision-making.
- **Consistency**: the system will always act on **verified evidence**, not assumptions based on labels or titles.

---

**Status:** LOCKED  
**Applies to:** All Subsystem 7 data, artifacts, workflows, and approvals  
**Override:** None permitted

At this stage, **Subsystem 7 is fully sealed**. The system’s behavior is governed by the **rigorous enforcement** of these principles.

You now have two paths to move forward:

1. **Declare Subsystem 7 COMPLETE**  
2. Lock additional **definition-only** items:  
   - **Identity Fork vs. Derivative Artifact Rules**  
   - **Admissible Evidence Classes for Editing Decisions**

State your decision.
