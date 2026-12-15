## Assistant

Proceeding to **Step 6**.

Below is the **LOCKED, forensic-grade hardening specification** for **Subsystem 4: Duplicate & Mislabel Detection**. This subsystem is where correctness errors are identified, but never acted upon. Everything here is evidence-bound, tiered, and dry-run only.

---

# 🔒 STEP 6 — SUBSYSTEM 4: DUPLICATE & MISLABEL DETECTION  
**(AUTHORITATIVE – DO NOT MODIFY)**

## PURPOSE

Subsystem 4 detects **correctness errors** in the library:

- duplicate content under different names,
- redundant copies of the same movie identity,
- mislabeled files.

It answers only:

> “Which files represent the same content or are mislabeled, and what is the evidence?”

It **never executes changes**.

---

## INPUTS (STRICT)

- IdentityObject v1.0  
  - identity **may be RESOLVED or UNKNOWN**, but rules differ
- QualityObject v1.0 (optional, only when proposing “keep best” plans)
- EvidenceObjects v1.0
- PolicySnapshot v1.0

If IdentityObject is in **CONFLICT or HALT** state, duplicate detection is **forbidden**.

---

## OUTPUTS (STRICT)

- **DuplicateObject v1.0**
- **MislabelReport v1.0**
- **CorrectionPlan v1.0 (DRY-RUN ONLY)**

No filesystem operations. No renames. No deletions.

---

## DUPLICATEOBJECT v1.0 (CANONICAL OUTPUT)

```
DuplicateObject {
  schema_version              // "DuplicateObject/1.0"
  duplicate_id                // hash of canonical serialization

  duplicate_state             // DUPLICATE | NOT_DUPLICATE | UNKNOWN

  duplicate_tier               // TIER_1 | TIER_2 | TIER_3 | NONE

  involved_files[] {
    file_hash
    identity_id (if resolved)
  }

  supporting_evidence_ids[]   // EvidenceObject IDs

  confidence {
    score
    basis
  }

  policy_snapshot_id
  created_utc
}
```

---

## DUPLICATE TIERS (FROZEN ALGEBRA)

### 🔹 Tier 1 — Byte-Identical Duplicate (Highest Confidence)

**Requirements (ALL):**
- Full-file cryptographic hash identical

**Notes:**
- Container, metadata, filename irrelevant
- No ambiguity possible

Result:
- `duplicate_state = DUPLICATE`
- `duplicate_tier = TIER_1`

---

### 🔹 Tier 2 — Stream-Identical Duplicate

**Requirements (ALL):**
- Video stream hash identical
- Audio stream hash identical
- Runtime within policy tolerance

Container differences allowed.

Result:
- `duplicate_state = DUPLICATE`
- `duplicate_tier = TIER_2`

---

### 🔹 Tier 3 — Content-Equivalent Duplicate (Same Cut)

**Requirements (ALL):**
- IdentityObject.resolved_state = RESOLVED
- Identity (title/year/cut) identical
- Runtime within tolerance
- Strong agreement from ≥ N independent signals:
  - scene structure
  - frame count
  - perceptual fingerprints
- No conflicts present

If **any requirement fails**:
- Tier 3 is forbidden
- Result becomes UNKNOWN

Result:
- `duplicate_state = DUPLICATE`
- `duplicate_tier = TIER_3`

---

### 🔹 NONE / UNKNOWN

Used when:
- evidence is missing,
- identity unresolved,
- signals conflict,
- requirements not met.

The system **must not guess**.

---

## MISLABEL DETECTION (DESCRIPTIVE)

A file is **mislabeled** when:

- filename/folder identity conflicts with resolved IdentityObject, OR
- same content exists under a different movie name, OR
- declared title/year/cut contradicts authoritative evidence.

### MISLABELREPORT v1.0

```
MislabelReport {
  schema_version
  report_id

  file_hash

  claimed_identity            // from filename/folder
  resolved_identity           // from IdentityObject

  conflict_description
  supporting_evidence_ids[]

  confidence {
    score
    basis
  }

  policy_snapshot_id
  created_utc
}
```

Mislabels are:
- always errors,
- always explained,
- never auto-corrected.

---

## CORRECTION PLANS (DRY-RUN ONLY)

Subsystem 4 MAY propose **CorrectionPlan v1.0**, but only as a simulation.

### ALLOWED PLAN TYPES

- Rename plan (to match canonical naming)
- Consolidation plan (group duplicates)
- Redundancy marking (“keep best, mark others redundant”)

### PLAN CONSTRAINTS

- Must cite DuplicateObject + IdentityObject + QualityObject (if used)
- Must be reversible
- Must be non-destructive
- Must pass through Subsystem 5 for approval
- Any change in evidence or policy INVALIDATES the plan

---

## FORBIDDEN BEHAVIOR (NON-GOALS)

Subsystem 4 MUST NOT:
- force deduplication under uncertainty
- collapse different cuts
- operate when conflicts exist
- execute changes
- prefer quality without Subsystem 3 input

---

## STOP-STATE INTERACTION

- Identity CONFLICT ⇒ duplicate detection forbidden
- Identity UNKNOWN ⇒ Tier 3 forbidden
- Any HALT_* state ⇒ no DuplicateObject emitted

---

## AUDIT & TRACEABILITY REQUIREMENTS

Each DuplicateObject and MislabelReport must record:
- all EvidenceObject IDs used
- tier requirements evaluated
- failed requirements (if UNKNOWN)
- policy_snapshot_id

No silent classification.

---

## DEFINITION OF DONE (v1.0)

Subsystem 4 is locked when:

- Duplicate tiers are explicit and evidence-bound
- UNKNOWN is a first-class outcome
- Mislabels are always explainable
- All plans are dry-run only
- No dedupe can occur without full evidence

---

## NEXT STEP

**Step 7: Harden Subsystem 5 — Safety, Dry-Run & Human Approval System**

This will lock:
- action lifecycle
- approval ritual
- reversibility guarantees
- audit records
- invalidation rules

When ready, say:

**“Proceed to Step 7.”**

