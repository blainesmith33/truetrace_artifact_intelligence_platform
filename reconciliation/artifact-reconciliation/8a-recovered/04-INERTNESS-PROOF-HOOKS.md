## 🔒 Step 4 — Formal Inertness Proof Hooks (LOCKED)

### Purpose  
Convert the *Advisory Non-Authority* principle into **provable, testable invariants**. This step defines **mechanical proof hooks** that demonstrate—beyond policy—that **removing Subsystem 8 produces bit-identical authoritative outcomes**.

**Invariant:** Subsystem 8 is *functionally inert*. Its presence or absence MUST NOT affect authoritative artifacts, decisions, stop-states, plans, approvals, or catalogs.

---

## A. Inertness Definition (Formal)

Subsystem 8 is **inert** iff, for a fixed determinism envelope:

> For any run **R**, the authoritative outputs with Subsystem 8 enabled (**R+8**) are **bit-identical** to the authoritative outputs with Subsystem 8 disabled (**R−8**).

Authoritative outputs include (non-exhaustive):
- IdentityObjects
- QualityObjects
- Duplicate/Mislabel Objects
- Plans (rename/edit/correction)
- ApprovalRecords / RejectionRecords
- ArchiveEntries / CatalogOutput
- TerminalOutput and stop-states

---

## B. Required Proof Hooks (Mechanical)

### B1) Drop-on-the-Floor Switch
Subsystem 8 MUST expose a hard disable switch (design-level requirement) that:
- Prevents creation, persistence, rendering, and consumption of AdvisoryPackets
- Leaves all other subsystems unchanged

**Proof obligation:** With the switch OFF, authoritative outputs MUST be bit-identical.

---

### B2) Deterministic A/B Harness
Define a test harness that executes two runs under the **same determinism envelope**:
- **Run A:** Subsystem 8 enabled
- **Run B:** Subsystem 8 disabled

**Required assertions:**
- All authoritative artifact IDs identical
- All artifact contents identical (byte-for-byte)
- All stop-states identical
- All plans and approvals identical

Any delta → **HALT_STRUCTURAL** (governance breach).

---

### B3) Advisory Consumption Guard
All consumers of data in authoritative subsystems MUST:
- Reject AdvisoryPackets as inputs
- Ignore advisory fields if present in shared payloads
- Fail fast if advisory data is referenced in decision paths

**Proof obligation:** Instrumented checks demonstrate zero advisory reads in authoritative code paths.

---

### B4) Stop-State Immunity Check
Introduce a guard asserting:
- No stop-state transition function can read advisory data
- No advisory presence can alter state severity or progression

**Proof obligation:** Trace-based verification shows stop-state transitions are independent of Subsystem 8.

---

### B5) Approval Supremacy Check (Subsystem 5)
Approval workflows MUST:
- Ignore advisory content for all decisions
- Fail if advisory data is cited as justification

**Proof obligation:** Approval outcomes are invariant across A/B runs.

---

## C. Inertness Failure Classification

Any failure of inertness MUST be classified as:

**Failure Class:** `F9 — INERTNESS_VIOLATION`  
**Stop-State:** `HALT_STRUCTURAL`

**Audit payload MUST include:**
- determinism envelope
- diff of authoritative outputs
- consumer path where advisory influence occurred
- advisory_packet_id (if any)

No mitigation or recovery is permitted.

---

## D. Prohibited Mitigations

Subsystem 8 inertness MUST NOT be “fixed” by:
- Conditional logic (“ignore advisory unless…”)
- Weighting or discounting advisory influence
- Heuristics or thresholds
- UI-only disclaimers

Only **structural isolation** is acceptable.

---

## E. Continuous Enforcement

Inertness proofs MUST be:
- Executed in CI
- Executed after any schema change
- Executed after any validator change
- Executed after any cross-subsystem interface change

Skipping inertness proofs is a governance violation.

---

## F. Enforcement Summary (LOCKED)

- Inertness is **provable**, not asserted
- Proofs are **mechanical**, not interpretive
- Any advisory influence is a **structural defect**
- Defects halt the system immediately

Subsystem 8 may enhance **understanding**.  
It must never alter **outcomes**.

---

### Next Hardening Step (Optional, Final)

**Step 5 — Cross-Subsystem Interface Contracts (Advisory Isolation)**
- Lock the exact interfaces where Subsystem 8 is *allowed* to connect—and nowhere else.

Reply with `.` to continue.
