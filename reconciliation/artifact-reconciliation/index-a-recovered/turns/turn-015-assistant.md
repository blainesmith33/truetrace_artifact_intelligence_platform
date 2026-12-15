## Assistant

Proceeding to **Step 4**.

What follows is the **LOCKED, forensic-grade hardening specification** for **Subsystem 2: Identity Resolution & Cut Logic**. This freezes how identities are inferred, how cuts/editions are modeled, how confidence is assigned, and—critically—how ambiguity and conflict are handled without drift.

This subsystem is now treated as a **pure reasoning layer** over EvidenceObjects and PolicySnapshots.

---

# 🔒 STEP 4 — SUBSYSTEM 2: IDENTITY RESOLUTION & CUT LOGIC  
**(AUTHORITATIVE – DO NOT MODIFY)**

## PURPOSE

Subsystem 2 determines **what movie identity a file represents**, strictly within the bounds of authoritative evidence.

It answers only:

> “What identity does this file represent, and how confident are we?”

Identity is defined as:

```
Identity = Title + Release Year + Cut / Edition
```

Different cuts are **always different identities**.

---

## INPUTS (STRICT)

- EvidenceObjects v1.0 (Tier A and Tier B only)
- PolicySnapshot v1.0
- Optional AdvisoryPackets (explicitly non-authoritative)

No metadata may override local evidence.

---

## OUTPUTS (STRICT)

- **IdentityObject v1.0**
- Explicit ambiguity listings
- Explicit conflict listings
- Mislabel descriptions (descriptive only)

No renames. No actions. No quality judgments.

---

## IDENTITYOBJECT v1.0 (CANONICAL OUTPUT)

```
IdentityObject {
  schema_version              // "IdentityObject/1.0"
  identity_id                 // hash of canonical serialization

  resolved_state              // RESOLVED | UNKNOWN | UNKNOWN_PENDING | CONFLICT | BLOCKED_HUMAN

  identity {
    title
    release_year
    cut_descriptor_id         // reference to CutDescriptor
  }

  confidence {
    score                      // 0.0 – 1.0
    basis                      // rule-based explanation
  }

  supporting_evidence_ids[]   // EvidenceObject IDs

  rejected_hypotheses[] {
    identity_candidate
    rejection_reason
    evidence_ids[]
  }

  stop_state                  // mirrors resolved_state (from Step 2 algebra)

  policy_snapshot_id
  created_utc
}
```

---

## CUT / EDITION ONTOLOGY (v1.0 — FROZEN)

Cut descriptors are **formal objects**, not strings.

### CutDescriptor v1.0

```
CutDescriptor {
  cut_descriptor_id           // stable hash

  base_release                // theatrical_release | home_video | broadcast

  modification_type           // theatrical | extended | director_cut | censored | tv_cut | restored | alternate_edit | fan_edit

  authority_level              // studio | broadcaster | third_party | unknown

  delta_runtime_ms             // signed integer (relative to base)

  delta_segments[] {           // optional
    start_ms
    end_ms
    description
  }
}
```

### Cut Ontology Rules

- Structural differences (frames added/removed/reordered) ⇒ new cut
- Logos, mastering, grading, grain management ⇒ NOT a new cut
- Restoration or remastering NEVER creates a new identity unless structure changes
- Fan edits are always separate identities
- Unknown cut details are allowed but lower confidence

---

## IDENTITY INFERENCE PIPELINE (DETERMINISTIC)

### Step 1: Hypothesis Generation
Generate candidate identities using:
- runtime
- frame count
- structural signatures
- scene-change signatures

Each hypothesis must cite EvidenceObjects.

---

### Step 2: Cut Differentiation
Use:
- runtime deltas
- segment mismatches
- structural fingerprints

If structural differences exist:
- candidates are different cuts
- never collapse

---

### Step 3: Confidence Assignment
Confidence is assigned strictly via policy rules:

- Coverage of required evidence
- Absence of conflicts
- Strength and agreement of Tier A signals
- Tier B signals may increase confidence but never resolve conflicts

---

### Step 4: Stop-State Evaluation
Apply Step 2 (Conflict Semantics):

- Authoritative conflict ⇒ `resolved_state = CONFLICT`
- Multiple viable hypotheses ⇒ `resolved_state = UNKNOWN`
- Missing required evidence ⇒ `resolved_state = UNKNOWN_PENDING`
- Evidence insufficient by design ⇒ `resolved_state = BLOCKED_HUMAN`
- One dominant hypothesis ⇒ `resolved_state = RESOLVED`

---

## CONFLICT & AMBIGUITY HANDLING

### Conflict (Hard Stop)
- Conflicting Tier A evidence on:
  - runtime
  - frame count
  - structural signature
- Results in `CONFLICT`
- No human override permitted

### Ambiguity
- No conflicts
- Multiple hypotheses remain
- Confidence below acceptance threshold

Result:
- Identity remains UNKNOWN
- Advisory may suggest next evidence

---

## MISLABEL DETECTION (DESCRIPTIVE ONLY)

A file is flagged as mislabeled when:
- filename/folder claims conflict with resolved identity
- same content appears under a different name

Mislabels:
- are always errors
- are reported descriptively
- never cause automatic renaming

---

## NON-GOALS (ENFORCED)

Subsystem 2 MUST NOT:
- assess quality
- rank versions
- deduplicate
- rename files
- override conflicts
- guess under uncertainty

---

## AUDIT & TRACEABILITY REQUIREMENTS

Every IdentityObject must record:
- all supporting EvidenceObject IDs
- rejected hypotheses and reasons
- policy snapshot used
- stop-state trigger path

No silent resolutions.

---

## DEFINITION OF DONE (v1.0)

Subsystem 2 is locked when:

- IdentityObject schema is frozen
- Cut ontology is explicit and enforced
- Ambiguity and conflict states are first-class
- Identity outputs are deterministic and reproducible
- Downstream subsystems can trust identity objects as authoritative inputs

---

## NEXT STEP

**Step 5: Harden Subsystem 3 — Quality Assessment Engine (PQ / EC)**

This will lock:
- PQ signal weighting
- EC penalty algebra
- monotonicity guarantees
- comparison rules
- indistinguishable outcomes

When ready, say:

**“Proceed to Step 5.”**

