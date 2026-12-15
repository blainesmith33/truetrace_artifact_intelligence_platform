## Assistant

Proceeding to **Step 7**.

Below is the **LOCKED, forensic-grade hardening specification** for **Subsystem 5: Safety, Dry-Run & Human Approval System**. This subsystem is the *governor* of the entire project. Nothing else is allowed to mutate reality without passing through it.

---

# 🔒 STEP 7 — SUBSYSTEM 5: SAFETY, DRY-RUN & HUMAN APPROVAL SYSTEM  
**(AUTHORITATIVE – DO NOT MODIFY)**

## PURPOSE

Subsystem 5 enforces **absolute safety, determinism, reversibility, and human authority** across Aletheia Forensis.

It answers only:

> “What actions are proposed, based on what evidence, under which policy — and has a human explicitly approved them?”

This subsystem does **not** analyze media, resolve identity, assess quality, or detect duplicates.  
It governs how *conclusions* are allowed to become *actions*.

---

## CORE PRINCIPLES (NON-NEGOTIABLE)

1. **Read-only by default**
2. **No dry-run → no approval**
3. **No approval → no action**
4. **Approval is plan-specific**
5. **Any evidence or policy change invalidates approval**
6. **All actions must be reversible or abortable**
7. **Silence/refusal is preferable to being wrong**

---

## INPUTS (STRICT)

- CorrectionPlan v1.0 (from Subsystem 4, or future subsystems)
- IdentityObject v1.0
- QualityObject v1.0 (if plan depends on quality)
- DuplicateObject v1.0 (if applicable)
- EvidenceObject IDs referenced by the plan
- PolicySnapshot v1.0

If **any** input is in a HALT_* state, the plan is **rejected immediately**.

---

## OUTPUTS (STRICT)

- **ApprovedActionPlan v1.0** (still inert unless executed)
- **ApprovalRecord v1.0**
- **RejectionRecord v1.0**
- Deterministic audit logs

Subsystem 5 does **not** execute actions by default. Execution is optional and future-gated.

---

## ACTION LIFECYCLE (MANDATORY PIPELINE)

### 1️⃣ Analysis (Upstream Only)
- Subsystems 1–4 analyze and emit conclusions
- **No mutation allowed**

---

### 2️⃣ Proposal (Structured Plan)

Upstream subsystem proposes a **CorrectionPlan v1.0**:

```
CorrectionPlan {
  schema_version             // "CorrectionPlan/1.0"
  plan_id                    // hash of canonical serialization

  plan_type                  // rename | consolidate | mark_redundant | future

  description                // human-readable summary

  proposed_operations[] {
    operation_type           // rename | move | tag | future
    target
    before
    after
  }

  supporting_object_ids[]    // IdentityObject, DuplicateObject, QualityObject
  supporting_evidence_ids[]  // EvidenceObject IDs

  reversibility_statement    // explicit, required

  policy_snapshot_id
  created_utc
}
```

Plans are **purely descriptive** and **non-executing**.

---

### 3️⃣ Dry-Run (Exact Simulation)

Subsystem 5 must:

- simulate *exactly* what would change
- list all affected paths/objects
- detect cascading effects
- verify reversibility
- verify no scope expansion

If simulation is incomplete or ambiguous → **plan rejected**.

---

### 4️⃣ Human Approval (Explicit & Ritualized)

Approval must be:

- intentional
- specific
- unambiguous
- recorded

#### APPROVALRECORD v1.0

```
ApprovalRecord {
  schema_version
  approval_id

  plan_id
  plan_hash

  evidence_snapshot_ids[]    // exact EvidenceObject IDs at approval time
  policy_snapshot_id

  approver_identifier        // human-provided label
  approval_phrase            // explicit confirmation text
  approval_timestamp_utc
}
```

**Rules:**
- Approval applies to **one plan only**
- Approval does **not** carry forward
- Approval is invalidated if:
  - any EvidenceObject changes
  - policy_snapshot_id changes
  - plan serialization changes

---

### 5️⃣ Execution (OPTIONAL / FUTURE)

Execution (if enabled in the future):

- must match dry-run exactly
- must re-validate approval
- must be abortable mid-operation
- must log every mutation

Execution is **never implicit**.

---

## REJECTION & FAILURE HANDLING

Subsystem 5 must emit a **RejectionRecord** when:

- plan lacks sufficient evidence
- plan depends on unresolved or conflicting identity
- reversibility is unclear
- approval is missing or ambiguous
- evidence or policy mismatch detected

Rejections are **final until new analysis occurs**.

---

## REVERSIBILITY RULES (STRICT)

An action is reversible if:

- original files remain intact, OR
- exact rollback steps are defined and validated

Irreversible actions require:
- explicit labeling
- heightened approval
- archival/backup alternatives

If reversibility cannot be guaranteed → **action forbidden**.

---

## AUDIT & FORENSIC TRACEABILITY

Every proposal, approval, rejection, and (future) execution must record:

- plan_id + plan_hash
- all referenced object IDs
- policy_snapshot_id
- stop-state at time of decision
- timestamps
- human actor identifiers

Audit logs must be:
- append-only
- deterministic
- human-readable

No silent actions.  
No silent failures.

---

## FORBIDDEN BEHAVIOR (NON-GOALS)

Subsystem 5 MUST NOT:

- infer correctness
- “auto-approve”
- batch-approve without review
- allow implicit consent
- allow approvals to survive evidence changes
- permit destructive actions without explicit consent

---

## DEFINITION OF DONE (v1.0)

Subsystem 5 is locked when:

- No action can occur without dry-run + approval
- Reversibility is enforced by design
- Approvals are strictly bounded
- Evidence or policy drift invalidates approval
- Audit trail is complete and deterministic

---

## NEXT STEP

**Step 8: Harden Subsystem 6 — Archive & Catalog Generator**

This will lock:
- canonical archive object model
- naming determinism
- unresolved item handling
- evidence traceability in outputs

When ready, say:

**“Proceed to Step 8.”**

At this point, your project has reached **full safety parity** with the AI Diagnostician philosophy.

