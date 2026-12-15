## 🔒 AdvisoryPacket Structural Invariants (LOCKED)

### Purpose
This section **structurally hardens** Subsystem 8 outputs so that advisory content **cannot carry authority**, regardless of intent, wording, or downstream misuse. These invariants are **mechanical** and **validator-enforceable**.

**Invariant:** An AdvisoryPacket must be *safe to drop on the floor*. Its presence or absence MUST NOT change system behavior.

---

## A. Non-Authority Structural Invariants (Absolute)

An **AdvisoryPacket v1.0** MUST satisfy **all** of the following:

1. **No Executable Intent**
   - MUST NOT contain verbs or constructs implying action, execution, correction, approval, selection, enforcement, or prioritization.
   - Imperative grammar is forbidden.

2. **No Resolution Claims**
   - MUST NOT assert identity, duplication, quality outcomes, or correctness.
   - MUST NOT collapse multiple hypotheses into a single outcome.

3. **No Derived Scores or Rankings**
   - MUST NOT include PQ/EC values, rankings, winner selection, or comparative scoring.
   - Confidence values are permitted **only** as uncertainty disclosure, never as comparators.

4. **No Implicit Authority Language**
   - Forbidden terms include (non-exhaustive): “final”, “correct”, “should”, “must”, “best”, “winner”.
   - Any conclusion must reference an **already-existing authoritative artifact**; otherwise it is invalid.

5. **Externally Ignorable**
   - The packet MUST be removable without affecting:
     - decisions
     - stop-states
     - plans
     - approvals
     - catalog outputs

Violation of any item above → **artifact invalid → HALT_STRUCTURAL**.

---

## B. Mandatory Packet Fields (Exact)

An AdvisoryPacket MUST contain **exactly** the following authority-relevant fields:

- `advisory_packet_id`
- `schema_version`
- `created_timestamp`
- `advisory_banner`  
  - MUST equal: **“NON-AUTHORITATIVE – FOR HUMAN REVIEW ONLY”**
- `stop_state` (from authoritative algebra only)
- `evidence_snapshot_id` (single, immutable)
- `policy_snapshot_id` (single, immutable)
- `determinism_envelope`
- `retrieval_set_ids[]` (may be empty; never inferred)
- `advisory_sections[]`

### Explicitly Forbidden Fields
Any field named or semantically equivalent to:
- `decision`
- `resolution`
- `selection`
- `winner`
- `action`
- `plan`
- `approval`
- `ranking`

Presence of a forbidden field → **HALT_STRUCTURAL**.

### Unknown OPTIONAL Fields
- Permitted
- MUST be ignored
- MUST NOT influence behavior
- MUST NOT be interpreted

---

## C. AdvisorySection Invariants

Each `advisory_section` MUST:

- Declare:
  - `section_type` ∈ {external_context, hypothesis, explanation, conflict_notice, historical_reference}
  - `local_stop_state` ∈ authoritative stop-state algebra
- Contain **only** classified claims:
  - `FACT`
  - `INFERENCE`
  - `HYPOTHESIS`
  - `EXTERNAL`
  - `CONFLICT`
- MUST NOT mix classifications within a single claim
- MUST include uncertainty notes for all claims where classification ≠ `FACT`

If a valid `local_stop_state` cannot be assigned → **HALT_STRUCTURAL**.

---

## D. Claim-Level Invariants (Critical)

Each claim MUST:

- Reference **only**:
  - `evidence_snapshot_id`
  - `evidence_id` (directly or via snapshot)
  - authoritative artifact IDs
  - `retrieval_set_id` (for advisory context only)
- MUST NOT reference:
  - raw logs
  - console output
  - filenames, paths, tags
  - live or “current state” data
- MUST NOT introduce new entities not already present upstream
- MUST NOT assert causality beyond what authoritative artifacts already state
- MUST be removable without changing any system outcome

Any claim violation → packet invalid → **HALT_STRUCTURAL**.

---

## E. Stop-State Integrity

- Packet-level `stop_state` MUST be **≥** the most severe `local_stop_state`.
- AdvisoryPackets MUST NOT:
  - advance a stop-state
  - downgrade a stop-state
  - reinterpret a stop-state
- On advisory/authoritative disagreement:
  - emit `conflict_notice`
  - transition to `HALT_CONFLICT`
  - halt synthesis and defer

---

## F. Determinism & Snapshot Binding

Every AdvisoryPacket MUST record the **complete determinism envelope** it depends on, including:

- authoritative file hash / bytes (as applicable)
- extractor binary & config hashes
- schema versions (all referenced artifacts)
- `policy_snapshot_id`
- `evidence_snapshot_id`
- model hashes (if any)
- `retrieval_set_ids[]` (if any)

Any envelope change → **new artifact ID required**.  
Cross-envelope comparison → **forbidden**.

---

## G. “Drop-on-the-Floor” Test (Formal Invariant)

> **Removing an AdvisoryPacket at any point in the pipeline MUST produce bit-identical authoritative outputs.**

If removal changes:
- decisions
- stop-states
- plans
- approvals
- archive/catalog outputs

→ **Governance breach → HALT_STRUCTURAL**.

---

## H. Enforcement Summary (LOCKED)

- AdvisoryPacket structure itself prevents authority leakage.
- Validators enforce invariants **before persistence or display**.
- No best-effort parsing, coercion, or defaults are permitted.
- Partial or degraded packets MUST NOT exist.

Subsystem 8 may **inform humans**.  
It may **never govern the system**.

---

If you’re ready, the **next hardening step** would be:

**Step 3 — Validator & Failure-Mode Taxonomy**  
(define exact failure classes, messages, and stop-states so advisory misuse is always diagnosable and auditable)

Reply with `.` to continue.
