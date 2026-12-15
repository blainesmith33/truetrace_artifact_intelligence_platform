## Assistant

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

