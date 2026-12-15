## Assistant

Proceeding to **Step 2**.

What follows is a **LOCKED, forensic-grade specification** for **Conflict Semantics & Stop-State Algebra**. This is the second structural pillar of Aletheia Forensis. Once this is frozen, downstream subsystems can be hardened without reinterpretation or drift.

This spec is written to be **mechanical**, not interpretive.

---

# 🔒 STEP 2 — CONFLICT SEMANTICS & STOP-STATE ALGEBRA  
**(AUTHORITATIVE – DO NOT MODIFY)**

## PURPOSE

This specification defines:

- what constitutes **insufficient evidence** vs **ambiguity** vs **conflict**  
- when the system must **halt**, **pause**, or **defer to a human**
- how these states propagate across subsystems
- how conflict semantics remain deterministic, auditable, and policy-driven

No subsystem may invent its own interpretation of “conflict,” “uncertain,” or “stop.”

---

## CORE PRINCIPLE (NON-NEGOTIABLE)

> **The system must never resolve mutually exclusive authoritative claims.**  
> When such a situation is detected, the system must stop.

Stopping is a *correct outcome*, not a failure.

---

## DEFINITIONS (FORMAL)

### 1. Evidence Sufficiency States

These describe the **availability and coverage** of evidence.

#### **INSUFFICIENT**
- Required EvidenceObjects do not exist
- Extraction failed
- Probes were not run
- Evidence is missing by design or circumstance

Effect:
- Lowers Evidence Completeness (EC)
- May prevent identity, dedupe, or quality resolution
- Does NOT imply contradiction

---

### 2. Hypothesis Relationship States

These describe **how multiple plausible interpretations relate**.

#### **AMBIGUOUS**
- Two or more hypotheses remain viable
- No hypothesis exceeds acceptance threshold
- No mutually exclusive authoritative claims exist

Effect:
- Identity = UNKNOWN
- Tier-3 dedupe forbidden
- Archive lists item as unresolved
- System may suggest “next evidence to collect”

---

### 3. Conflict States (CRITICAL)

#### **AUTHORITATIVE CONFLICT**
A conflict exists when **ALL** of the following are true:

1. Two or more EvidenceObjects:
   - share the same `claim_type`
   - share the same `mutual_exclusion_group`
2. Their asserted values are **mutually exclusive**
3. Each EvidenceObject meets:
   - `authority_tier ≥ PolicySnapshot.conflict_semantics.min_authority_tier`
   - `confidence.score ≥ PolicySnapshot.conflict_semantics.min_confidence`

This is a **hard stop condition**.

Effect:
- Identity = CONFLICT
- Quality = UNDEFINED
- Dedupe = FORBIDDEN
- Plans = BLOCKED
- Archive = UNRESOLVED (CONFLICT)
- Advisory layer may annotate but never resolve

---

## STOP-STATE ALGEBRA (GLOBAL)

Every file, identity group, or plan must exist in exactly **one** stop-state at a time.

### **STOP STATES**

#### **RESOLVED**
- One hypothesis exceeds acceptance threshold
- No conflicts detected
- Downstream processing allowed

---

#### **PENDING**
- Resolution is blocked only by missing evidence
- Additional local evidence could resolve the state

Examples:
- Runtime not yet measured
- Scene signature extractor not run

Effect:
- No downstream actions
- Advisory may suggest evidence to collect
- Human may choose to collect or ignore

---

#### **BLOCKED_HUMAN**
- Resolution is possible only via explicit human declaration
- Evidence cannot distinguish hypotheses by design

Examples:
- Two officially released cuts with identical runtime and structure
- Known ambiguous releases where only intent distinguishes

Effect:
- System refuses to decide
- Human declaration must be explicit, recorded, and labeled as authoritative override

---

#### **HALT_CONFLICT**
- Authoritative conflict detected (see definition above)

Effect:
- Absolute stop
- No human override allowed
- No “best guess”
- Conflict must be resolved externally (e.g., file replacement)

---

#### **HALT_STRUCTURAL**
- The problem is undecidable within system design
- No amount of evidence would allow resolution

Examples:
- Corrupted files lacking recoverable structure
- Partial captures without identity anchors

Effect:
- Permanent stop
- Item remains unresolved indefinitely

---

## PROPAGATION RULES (DETERMINISTIC)

### Evidence → Identity
- Conflict at Evidence level ⇒ Identity = CONFLICT
- Ambiguity ⇒ Identity = UNKNOWN
- Insufficient evidence ⇒ Identity = UNKNOWN_PENDING

### Identity → Quality
- Identity not RESOLVED ⇒ Quality assessment forbidden
- Conflict ⇒ Quality UNDEFINED

### Identity + Quality → Dedupe
- Tier-3 dedupe requires:
  - Identity = RESOLVED
  - No conflicts
- Any conflict ⇒ dedupe classification = UNKNOWN

### Any → Safety / Plans
- Any HALT_* state ⇒ no plan may be proposed
- Any PENDING or BLOCKED_HUMAN ⇒ plan forbidden until resolved

---

## CONFLICT VS AMBIGUITY (EXPLICIT DISTINCTION)

| Situation | State |
|---------|------|
Two runtimes differ by 20 ms, within tolerance | No conflict |
Two runtimes differ by minutes, both high confidence | **CONFLICT** |
Perceptual fingerprint disagrees with hash | Insufficient / Ambiguous |
Two different framecounts, Tier-A evidence | **CONFLICT** |
Online metadata disagrees with local evidence | Ignored (no conflict) |

Only **local authoritative evidence** can trigger conflict.

---

## HUMAN AUTHORITY LIMITS

Humans may:
- choose not to act
- provide missing evidence
- declare intent when evidence cannot decide (BLOCKED_HUMAN)

Humans may **NOT**:
- override an AUTHORITATIVE CONFLICT
- approve a plan derived from conflicting evidence
- coerce resolution where the system is halted

This preserves system integrity.

---

## AUDIT & TRACEABILITY REQUIREMENTS

Every stop-state must be recorded with:

- triggering EvidenceObject IDs
- policy_snapshot_id
- rule path taken (which condition fired)
- timestamp

No silent halts.  
No silent continuations.

---

## WHY THIS IS NOW HARDENED

With Step 1 + Step 2 locked:

- Conflict is no longer subjective
- Stopping is deterministic
- Human authority is respected but bounded
- Advisory intelligence cannot leak authority
- Downstream subsystems cannot “work around” uncertainty

This matches the **AI Diagnostician** safety posture exactly.

---

## NEXT STEP

**Step 3: Harden Subsystem 1 — Evidence & Fingerprinting Engine**

This will lock:
- extractor inventory
- determinism guarantees per extractor
- platform variance rules
- failure-mode completeness
- cache & reuse semantics

When ready, say:

**“Proceed to Step 3.”**

