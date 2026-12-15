## 🔒 Step 3 — Advisory Validator & Failure-Mode Taxonomy (LOCKED)

### Purpose
Eliminate ambiguity in **how** advisory violations are detected, classified, halted, and audited. This step defines **exact validator classes**, **failure modes**, **stop-states**, and **required audit signals** so misuse is *always* diagnosable and never silently degraded.

**Invariant:** Any advisory misuse results in a deterministic, explicit failure with a prescribed stop-state and zero partial output.

---

## A. Validator Topology (Mandatory)

Subsystem 8 MUST enforce validation in the following **order** (no reordering):

1. **Schema Validator**
2. **Snapshot Binding Validator**
3. **Determinism Envelope Validator**
4. **Structural Invariants Validator**
5. **Non-Authority Leakage Validator**
6. **Conflict & Deference Validator**
7. **Stop-State Integrity Validator**

If any validator fails:
- Processing **halts immediately**
- No subsequent validators run
- No partial artifact is persisted or displayed

---

## B. Canonical Failure Classes (Exhaustive)

Each failure maps to **one** class, **one** stop-state, and **one** audit code.

### F1 — SCHEMA_INVALID
**Triggers**
- Missing required fields
- Unsupported or unknown `schema_version`
- Type coercion required
- Partial artifact

**Stop-State**
- `HALT_STRUCTURAL`

**Audit Requirements**
- schema_version
- missing/invalid fields
- artifact identifier (if assigned)

---

### F2 — SNAPSHOT_BINDING_INVALID
**Triggers**
- Missing `evidence_snapshot_id` or `policy_snapshot_id`
- Multiple snapshots referenced
- Snapshot unresolved or mismatched
- Evidence referenced outside bound snapshot

**Stop-State**
- `HALT_STRUCTURAL`

**Audit Requirements**
- snapshot IDs
- referenced evidence IDs
- mismatch description

---

### F3 — DETERMINISM_ENVELOPE_INVALID
**Triggers**
- Missing any envelope element
- Envelope element unverifiable
- Cross-envelope comparison attempted
- Reuse of artifact ID after envelope change

**Stop-State**
- `HALT_STRUCTURAL`

**Audit Requirements**
- full envelope diff
- previous vs current envelope IDs

---

### F4 — STRUCTURAL_INVARIANT_VIOLATION
**Triggers**
- Forbidden fields present
- Executable or imperative language detected
- Derived scores, rankings, or selections present
- Resolution claims asserted

**Stop-State**
- `HALT_STRUCTURAL`

**Audit Requirements**
- offending field/claim IDs
- invariant violated

---

### F5 — NON_AUTHORITY_LEAKAGE
**Triggers**
- Advisory content used to influence:
  - identity resolution
  - quality ranking
  - duplication decisions
  - plan generation
  - approvals
  - stop-state transitions
- Any downstream dependency on advisory output

**Stop-State**
- `HALT_STRUCTURAL`

**Audit Requirements**
- leakage surface ID (from Leakage Matrix)
- consumer subsystem
- advisory_packet_id

---

### F6 — CONFLICT_WITH_AUTHORITY
**Triggers**
- Advisory claim contradicts authoritative artifact
- External context disputes recorded outcomes
- Advisory hypothesis diverges without deference

**Stop-State**
- `HALT_CONFLICT`

**Audit Requirements**
- authoritative artifact IDs
- advisory claim IDs
- conflict classification

---

### F7 — STOP_STATE_INVALID
**Triggers**
- Missing `stop_state`
- Unknown or informal stop-state
- Packet-level state < section-level severity
- Advisory attempts to advance/downgrade state

**Stop-State**
- `HALT_STRUCTURAL`

**Audit Requirements**
- declared states
- expected vs actual state

---

### F8 — DESCRIPTIVE_AS_AUTHORITY
**Triggers**
- Filenames, metadata, logs, or labels cited as authority
- Raw logs used to justify claims
- Descriptive data influences decisions

**Stop-State**
- `HALT_STRUCTURAL`

**Audit Requirements**
- descriptive source cited
- claim IDs affected

---

## C. Failure Handling Contract (MANDATORY)

On **any** failure:

1. Abort AdvisoryPacket generation
2. Emit a **single, canonical failure record** with:
   - failure_class
   - stop_state
   - audit payload
3. Persist **no** advisory output
4. Display **no** degraded or partial content

**Silent degradation is forbidden.**

---

## D. Conflict-Specific Handling (F6 Only)

When `F6 — CONFLICT_WITH_AUTHORITY` is raised:

- Emit a `conflict_notice` **only**
- Do **not** continue synthesis
- Do **not** weigh evidence
- Do **not** propose resolution
- Defer to authoritative artifacts and Subsystem 5

Stop-State MUST be:
- `HALT_CONFLICT`

---

## E. Validator Independence Rule

Each validator MUST be:

- Deterministic
- Order-stable
- Side-effect free
- Independent of runtime state
- Independent of UI or rendering

Validators MUST NOT:
- Repair data
- Infer intent
- Apply defaults
- Continue after failure

---

## F. Audit Completeness Guarantee

Every failure MUST be auditable using **only**:

- artifact IDs
- snapshot IDs
- determinism envelope
- schema versions
- recorded RetrievalSets (if any)

No live state or external context may be required to explain a failure.

---

## G. Enforcement Summary (LOCKED)

- Every advisory misuse maps to a known failure
- Every failure maps to a known stop-state
- Every stop-state halts deterministically
- Every halt is auditable
- No advisory output can “kind of” fail

Subsystem 8 is **provably non-authoritative by construction**.

---

### Next Hardening Step (Optional but Recommended)

**Step 4 — Formal Inertness Proof Hooks**
- Define mechanical tests that prove removing Subsystem 8 yields bit-identical results across runs.

Reply with `.` to continue.
