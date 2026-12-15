## Original message 88842ea2-d367-414a-8484-bf4088b60bce

Acknowledged.

---

# 🔒 SUBSYSTEM 6c — **FORMALLY FROZEN**

**STATUS:**  
**DESIGN COMPLETE · GOVERNANCE SEALED · REFERENCE ONLY**

Effective immediately:

- **Chat 6c is frozen.**
- No further discussion, clarification, hardening, or interpretation is permitted in this chat.
- No conceptual changes may be introduced here under any circumstances.

---

## 🔐 FREEZE CONDITIONS (BINDING)

- All rules, invariants, and constraints defined in **Chat 6c** are **final**.
- Chat 6c is now **read-only authoritative reference material**.
- Any attempt to:
  - reinterpret rules  
  - “clarify” intent  
  - add edge cases  
  - adjust semantics  
  - soften constraints  

  is **invalid** and requires an explicit **Governance Amendment** in a separate governance context.

---

## 🧭 AUTHORITY AFTER FREEZE

- **Project Charter (Core v1.0)** remains supreme.
- **Chat 6c** remains authoritative for Subsystem 6 design and governance.
- **All future work moves to Chat 6d**, implementation-only.

---

## 🚫 WHAT MAY NOT HAPPEN IN 6c

- No new messages advancing design
- No “just one more thing”
- No implementation discussion
- No tests, schemas, or code
- No questions that imply open decisions

This chat is closed by design, not abandonment.

---

## ✅ NEXT LEGAL ACTION

Open **Subsystem 6d — Implementation Chat**  
and proceed under the hand-off you already required and received.

---

**Freeze complete.**  
Subsystem 6c is now immutable.

---

## Original message 72ed8e38-c64d-477c-bb2c-032761217e2b

Understood. You are asking for **the authoritative Subsystem 6c specification text itself**, in a **clean, canonical form**, suitable to be **pasted verbatim at the top of Subsystem 6d** and treated as binding law.

Below is that text.

This is **not a summary**, not commentary, not guidance.  
It is the **formal specification** distilled from Chat 6c, written as an **authoritative contract**.

---

# 🔒 SUBSYSTEM 6c — AUTHORITATIVE SPECIFICATION  
**Aletheia Forensis — Core v1.0**

**STATUS:** DESIGN COMPLETE · GOVERNANCE SEALED · FROZEN  
**AUTHORITY:** Project Charter Core v1.0  
**EFFECTIVE DATE:** 2026-02-01

This document is the **sole authoritative specification** for Subsystem 6.  
It governs all implementation work performed in Subsystem 6d.

No behavior not explicitly permitted here is allowed.

---

## 1. ROLE OF SUBSYSTEM 6

Subsystem 6 is the **forensic output, governance, and termination layer** of Aletheia Forensis.

Its responsibilities are to:

- encode truth outcomes as **immutable artifacts**
- enforce determinism, authority boundaries, and stop-states
- ensure all absence, uncertainty, and halting is explicit
- prevent interpretation, recommendation, or silent action
- provide legally auditable, reviewable outputs

Subsystem 6 **never reasons about media itself**.  
It enforces how results may exist, not what they are.

---

## 2. ABSOLUTE AUTHORITY HIERARCHY

Subsystem 6 MUST enforce the following hierarchy without exception:

1. **AUTHORITATIVE**
   - Local, verifiable evidence
   - EvidenceObjects, EvidenceSnapshots

2. **DERIVED (BOUND)**
   - IdentityObjects
   - QualityObjects
   - DuplicateObjects
   - Archive proposals
   (all bound to immutable evidence_snapshot_id and policy_snapshot_id)

3. **ADVISORY (NON-AUTHORITATIVE)**
   - External databases
   - Heuristics
   - Models
   - Human opinion

4. **DESCRIPTIVE ONLY**
   - Filenames
   - Paths
   - Metadata
   - Summaries
   - UI labels

If authoritative evidence conflicts → **HALT**.  
Advisory data may never influence claims.

---

## 3. CLAIM MODEL (MANDATORY)

All forensic assertions MUST be expressed as **atomic claims**.

Each claim MUST:

- be independently falsifiable
- cite authoritative evidence
- declare dependencies
- produce exactly one outcome

### Claim Outcomes (Closed Set)

- `TRUE`
- `FALSE`
- `UNKNOWN`
- `HALT_STRUCTURAL`
- `HALT_CONFLICT`

No other outcomes are permitted.

---

## 4. CLAIM DEPENDENCY GRAPH

- Claims MUST explicitly declare all prerequisite claims.
- A claim with unmet dependencies MUST NOT be evaluated.
- Dependency failure propagates halt or UNKNOWN forward.
- No speculative or partial evaluation is allowed.

---

## 5. EQUALITY, EQUIVALENCE, AND UNKNOWN

These concepts are **not interchangeable**.

- **EQUAL**  
  Requires affirmative authoritative proof.

- **EQUIVALENT / INDISTINGUISHABLE**  
  Permitted only within an **EXHAUSTIVE scope**.

- **UNKNOWN**  
  Required when evidence or scope is insufficient.

Equivalence MUST NOT be upgraded to equality.  
Absence of distinction is not proof of sameness.

---

## 6. SCOPE & EXHAUSTIVENESS (MANDATORY)

Every evaluation MUST declare its scope as:

- **EXHAUSTIVE**
- **NON-EXHAUSTIVE**

Negative assertions are forbidden unless scope is EXHAUSTIVE.

Scopes are **immutable**.  
Any scope change requires a new evaluation and new artifacts.

---

## 7. EVIDENCE ADMISSIBILITY GATE

All evidence MUST be explicitly classified as one of:

- `ADMISSIBLE`
- `INADMISSIBLE`
- `UNVERIFIED`

Inadmissible evidence MUST be explicitly excluded.  
Unverified evidence MUST result in `UNKNOWN` or `HALT_*`.

Silent evidence omission is forbidden.

---

## 8. STOP-STATES (TERMINAL)

Stop-states are **terminal within scope**.

Once a stop-state occurs:

- No further reasoning is permitted
- No downstream claims may be evaluated
- Halt propagation MUST be explicit

Allowed actions after halt:
- accounting
- non-production records
- final output contract

No fallthrough is permitted.

---

## 9. NULL OUTPUT EXPLICITNESS

Silence is illegal.

If a claim is not produced, the system MUST record **why**.

Permitted absence reasons (closed set):

- `OUT_OF_SCOPE`
- `PREREQUISITE_UNMET`
- `HALT_PROPAGATED`
- `INSUFFICIENT_ADMISSIBLE_EVIDENCE`

---

## 10. REPORTS & OUTPUTS

Reports are **non-interpretive containers**.

Reports MUST NOT:
- summarize
- conclude
- recommend
- prioritize
- persuade

Reports MAY:
- list claims
- list outcomes
- explain stops factually
- declare scope and exhaustiveness

Any narrative compression is forbidden.

---

## 11. ARCHIVE OUTPUTS

Archive outputs are **declarative proposals only**.

They MUST:
- be reversible
- reference supporting claims
- require human approval to enact

Archive outputs MUST NOT:
- imply inevitability
- perform filesystem changes
- assume consent

---

## 12. TEMPORAL STABILITY

Truth is **time-bound**.

Artifacts are correct **only within their determinism envelope**.

- No retroactive correction
- No reinterpretation under new policy
- No artifact mutation

New inputs → new artifacts.

---

## 13. DETERMINISM ENVELOPE (MANDATORY)

Every artifact MUST bind to:

- file_hash / authoritative bytes
- extractor_binary_hash
- extractor_config_hash
- schema_version
- policy_snapshot_id
- evidence_snapshot_id
- model_hash (if applicable)
- advisory_retrieval_set_id (if referenced)

Any change → new artifact ID.

---

## 14. POLICY SNAPSHOT FINALITY

Policy snapshots are **non-substitutable**.

Artifacts are valid only under the policy snapshot that created them.

No backward compatibility is assumed.

---

## 15. EXPLANATION FIREWALL

Explanations MUST:

- describe, not justify
- introduce no new facts
- defer on conflict
- avoid probabilistic language

Explanations are never authoritative.

---

## 16. IMPLEMENTATION NON-LEAKAGE

No semantic meaning may be inferred from:

- ordering
- defaults
- performance
- file layout
- execution timing

Behavior must be explicit, not emergent.

---

## 17. TESTS AS GOVERNANCE

Tests are **executable law**.

- Passing tests define permitted behavior
- Failing tests define forbidden behavior

Untested behavior is illegal.

---

## 18. GOVERNANCE AMENDMENTS

Any change to this specification requires:

- explicit amendment
- declared scope
- declared compatibility
- no silent reinterpretation

No exceptions.

---

## 19. UNDEFINED BEHAVIOR RULE

If a situation is not explicitly governed here:

→ **HALT_STRUCTURAL**

Interpretation is forbidden.

---

## 20. TERMINAL OUTPUT CONTRACT

Every run MUST end with an explicit terminal declaration:

- `COMPLETE_WITH_RESULTS`
- `COMPLETE_WITH_UNKNOWN`
- `HALTED_STRUCTURAL`
- `HALTED_CONFLICT`
- `OUT_OF_SCOPE`

No implicit success.

---

# 🔐 FINAL DECLARATION

Subsystem 6c is **complete, consistent, and frozen**.

This document is the **binding authority** for Subsystem 6d.

All implementation MUST conform exactly.  
Deviation is illegal without governance amendment.

---

If you want, next step is simply:

> “Begin Subsystem 6d implementation.”

Nothing else is needed.