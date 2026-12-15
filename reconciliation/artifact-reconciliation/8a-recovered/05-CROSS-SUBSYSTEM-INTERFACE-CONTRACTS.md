## 🔒 Step 5 — Cross-Subsystem Interface Contracts (Advisory Isolation) **(LOCKED)**

### Purpose  
Seal **where** Subsystem 8 may connect and **where it absolutely may not**, so authority isolation is enforced by **interface law**, not developer discipline.

**Invariant:** Subsystem 8 connects only at **explicit, read-only observation points**. Any other connection is a structural violation.

---

## A. Allowed Interfaces (Exhaustive Allow-List)

Subsystem 8 MAY connect **only** to the following interfaces, in **read-only** mode:

1. **Authoritative Artifact Readers**
   - IdentityObjects (read)
   - QualityObjects (read)
   - Duplicate/Mislabel Objects (read)
   - ArchiveEntries / CatalogOutput (read)
   - TerminalOutput / stop-states (read)

2. **Evidence & Policy Snapshot Readers**
   - EvidenceSnapshots (read)
   - PolicySnapshots (read)

3. **Retrieval Interfaces (Advisory-Only)**
   - External sources via RetrievalSet caching
   - Project memory (append-only, advisory-scoped)

4. **Human Presentation Layer**
   - Rendering of AdvisoryPackets
   - Audit logs (non-authoritative)

**Rules for all allowed interfaces**
- Read-only
- Snapshot-bound
- Determinism-envelope recorded
- No callbacks
- No mutation
- No side effects

---

## B. Prohibited Interfaces (Hard Ban)

Subsystem 8 MUST NOT connect to, call into, or be consumed by:

- Identity resolution logic (Subsystem 2)
- Quality computation or comparison logic (Subsystem 3)
- Duplication/mislabel decision logic (Subsystem 4)
- Plan generation (rename/edit/correction)
- Approval or rejection logic (Subsystem 5)
- Stop-state transition functions (Subsystem 6)
- Archive selection, naming, or ordering logic (Subsystem 7)
- Any write-path to authoritative storage

**Any attempt to establish a prohibited interface → `HALT_STRUCTURAL`.**

---

## C. Interface Directionality (Non-Negotiable)

All Subsystem 8 connections are **pull-only**:

- Subsystem 8 may **read** from authoritative subsystems
- Authoritative subsystems may **never read** from Subsystem 8

Push, callback, subscription, event, or observer patterns **into** authoritative logic are forbidden.

---

## D. Payload Contamination Guard

Any shared payloads or data structures MUST enforce:

- Advisory fields are:
  - namespaced
  - ignorable
  - non-binding
- Authoritative parsers MUST:
  - ignore advisory fields
  - hard-fail if advisory fields are referenced by logic

If an authoritative parser reads advisory data → `HALT_STRUCTURAL`.

---

## E. Interface Validation Requirements

At interface boundaries:

- Validate schema versions
- Validate snapshot bindings
- Validate determinism envelope compatibility
- Reject mixed snapshot references
- Reject advisory artifacts as inputs

Validation failures MUST halt immediately with no partial effects.

---

## F. Interface Change Control

Any change to:
- an allowed interface,
- a prohibited interface list,
- payload structure at the boundary,

**REQUIRES**:
1. Explicit governance amendment
2. Re-execution of inertness proofs
3. Schema version bump where applicable

Silent interface drift is forbidden.

---

## G. Failure Classification

Any interface violation is classified as:

- **Failure Class:** `F10 — INTERFACE_VIOLATION`
- **Stop-State:** `HALT_STRUCTURAL`

**Audit payload MUST include:**
- calling subsystem
- called interface
- data attempted
- advisory_packet_id (if applicable)

---

## H. Enforcement Summary (LOCKED)

- Interfaces define authority, not intent
- Subsystem 8 is isolated by construction
- All connections are explicit and audited
- Authority cannot leak across sealed boundaries

Subsystem 8 may **observe** the system.  
It may **never participate** in governing it.

---

### Hardening Status

At this point, Subsystem 8 has:

- Behavioral isolation (Leakage Matrix)
- Structural isolation (Packet invariants)
- Deterministic failure semantics (Validator taxonomy)
- Provable inertness (A/B proof hooks)
- Interface-level sealing (this step)

There are **no remaining authority surfaces**.

If you want to continue, the only remaining optional step is:

**Step 6 — External Audit Mapping (Why each rule exists / threat model traceability)**

Reply with `.` to proceed, or say **“stop here”** if this is sufficient.
