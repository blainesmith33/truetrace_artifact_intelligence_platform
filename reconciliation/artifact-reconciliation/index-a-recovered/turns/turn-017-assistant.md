## Assistant

Proceeding to **Step 5**.

Below is the **LOCKED, forensic-grade hardening specification** for **Subsystem 3: Quality Assessment Engine (PQ / EC)**. This specification freezes the meaning of quality, how it is measured, how uncertainty is penalized, and how comparisons are made—without allowing drift, subjectivity, or hidden heuristics.

---

# 🔒 STEP 5 — SUBSYSTEM 3: QUALITY ASSESSMENT ENGINE (PQ / EC)  
**(AUTHORITATIVE – DO NOT MODIFY)**

## PURPOSE

Subsystem 3 determines **objective playback quality** for files that share the **same resolved identity**.

It answers only:

> “Given the same movie identity, which version is objectively better to play, and why?”

Quality is **not** identity, **not** preference, and **not** metadata-driven.

---

## INPUTS (STRICT)

- IdentityObject v1.0  
  - `resolved_state` MUST be `RESOLVED`
- EvidenceObjects v1.0 (Tier A and Tier B)
- PolicySnapshot v1.0

If identity is not RESOLVED, quality assessment is **forbidden**.

---

## OUTPUTS (STRICT)

- **QualityObject v1.0**
- Explicit comparison results
- Explicit “UNKNOWN” or “INDISTINGUISHABLE” outcomes

No renames. No dedupe decisions. No actions.

---

## QUALITYOBJECT v1.0 (CANONICAL OUTPUT)

```
QualityObject {
  schema_version              // "QualityObject/1.0"
  quality_id                  // hash of canonical serialization

  identity_id                 // IdentityObject.identity_id
  file_reference              // source file hash

  playback_quality {
    pq_value                  // ENUM: HIGH | MEDIUM | LOW | UNKNOWN
    pq_basis                  // rule-based explanation
  }

  evidence_completeness {
    ec_score                  // 0.0 – 1.0
    ec_penalties[] {
      reason
      penalty_value
      evidence_ids[]
    }
  }

  supporting_evidence_ids[]   // EvidenceObject IDs

  comparison_notes            // optional, structured

  policy_snapshot_id
  created_utc
}
```

---

## CORE CONCEPTS (FROZEN)

### 1. Playback Quality (PQ)

PQ measures **objective audiovisual fidelity**.

#### Dominance Rule (NON-NEGOTIABLE)
```
Visual Quality > Audio Quality > Evidence Completeness
```

PQ reflects **how good the file plays**, not how complete the evidence is.

#### PQ STATES
- **HIGH**
- **MEDIUM**
- **LOW**
- **UNKNOWN** (insufficient evidence)

PQ is **ordinal**, not numeric.

---

### 2. Evidence Completeness (EC)

EC measures **trustworthiness and coverage of evidence**, not playback fidelity.

EC penalizes:
- missing probes
- unreadable streams
- conflicting signals
- heuristic-only evidence reliance
- platform-sensitive variance

EC does **not** directly change PQ, but it is used as a tie-breaker.

---

## PQ SIGNALS (AUTHORITATIVE)

### Visual (Primary)

Tier A signals:
- Resolution
- Frame integrity (no drops/corruption)
- Bit depth
- HDR presence and correctness
- Absence of decode errors

Tier B signals (supporting only):
- Perceptual sharpness
- Blocking artifacts
- Noise patterns

### Audio (Secondary)

Tier A signals:
- Codec fidelity
- Channel layout
- Integrity (dropouts, sync)

Tier B signals:
- Perceptual clarity
- Noise floor (heuristic)

---

## PQ ASSIGNMENT RULES (DETERMINISTIC)

- PQ is assigned using **policy-defined bins**
- PQ MAY be upgraded with stronger evidence
- PQ MUST NOT be downgraded once assigned  
  (**PQ monotonicity**)

If conflicting PQ signals exist:
- PQ = UNKNOWN
- EC penalty applied
- No forced decision

---

## EC PENALTY ALGEBRA (EXPLICIT)

EC starts at **1.0** and is reduced by penalties:

Examples (policy-defined values):
- Missing required evidence: −X
- DEGRADED extractor output: −Y
- Platform-sensitive extractor: −Z
- Tier B–only signal: −W
- Evidence conflict: −∞ (forces UNKNOWN / HALT)

EC is clamped to [0.0, 1.0].

---

## COMPARISON RULES (FROZEN)

When comparing **two files of the same identity**:

1. If PQ differs decisively:
   - Higher PQ wins

2. If PQ is equal or UNKNOWN:
   - Higher EC wins

3. If PQ and EC are equal:
   - Result = **INDISTINGUISHABLE**
   - Human review required or non-quality policy applied

No forced total ordering.

---

## PROHIBITED BEHAVIOR (NON-GOALS)

Subsystem 3 MUST NOT:
- infer identity
- override identity conflicts
- use metadata as quality proxy
- guess quality under uncertainty
- collapse indistinguishable files
- prefer newer encodes by assumption

---

## CONFLICT & STOP-STATE INTERACTION

- Identity CONFLICT ⇒ Quality UNDEFINED
- Evidence CONFLICT ⇒ PQ UNKNOWN + EC penalty
- Any HALT_* state ⇒ no quality object emitted

---

## AUDIT & TRACEABILITY REQUIREMENTS

Each QualityObject must record:
- EvidenceObject IDs used
- EC penalty breakdown
- PolicySnapshot ID
- PQ assignment path

No silent scoring.

---

## DEFINITION OF DONE (v1.0)

Subsystem 3 is locked when:

- PQ and EC are formally defined
- Monotonicity is enforced
- Comparison rules are deterministic
- Unknown and indistinguishable outcomes are first-class
- Quality outputs are fully explainable and reproducible

---

## NEXT STEP

**Step 6: Harden Subsystem 4 — Duplicate & Mislabel Detection**

This will lock:
- duplicate tier algebra
- evidence requirements per tier
- UNKNOWN vs DUPLICATE boundaries
- dry-run correction plan constraints

When ready, say:

**“Proceed to Step 6.”**

