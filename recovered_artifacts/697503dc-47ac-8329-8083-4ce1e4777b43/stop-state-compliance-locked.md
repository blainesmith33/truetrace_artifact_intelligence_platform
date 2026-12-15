## Step 4.4 (Subsystem 4): **Stop-State Compliance Mapping (LOCKED)**

This is the **final safety seal** for Subsystem 4. It makes upstream uncertainty *mechanically binding* so no duplicate, mislabel, or plan output can “leak past” unresolved states.

After this step, Subsystem 4 is **fully hardened** in the same manner as Subsystems 1–3.

---

## Add: **Stop-State Compliance Mapping (LOCKED)**

### Purpose

To define, **exhaustively and deterministically**, which Subsystem 4 operations are permitted given the upstream stop-states produced by Subsystem 2 (Identity) and Subsystem 3 (Quality).

No interpretation.  
No best-effort behavior.  
No silent downgrade.

---

## Authoritative Stop-States (Inputs)

### From Subsystem 2 (Identity Resolution)

Identity stop-states are **closed** and must be treated as authoritative:

- `RESOLVED`
- `UNKNOWN`
- `UNKNOWN_PENDING`
- `CONFLICT`
- `BLOCKED_HUMAN`

No other states are permitted.

---

### From Subsystem 3 (Quality Assessment)

Comparison outcomes are **closed** and authoritative:

- `WINNER`
- `LOSER`
- `INDISTINGUISHABLE`
- `UNKNOWN`

---

## Stop-State → Allowed Operations Matrix (LOCKED)

### Identity Stop-State Mapping

#### 1. Identity = `RESOLVED`

Subsystem 4 MAY:

- Evaluate Tier 1 duplicates
- Evaluate Tier 2 duplicates
- Evaluate Tier 3 duplicates (only if IdentityScopeKey is valid)
- Emit DuplicateClusters
- Emit MislabelObjects (full evaluation)
- Consume QualityObjects (subject to Quality Consumption Rules)
- Emit CorrectionPlans (dry-run only, approval-gated)

Subsystem 4 MUST still halt if **other blockers** apply (missing evidence, policy mismatch, PQ violations, etc.).

---

#### 2. Identity = `UNKNOWN` or `UNKNOWN_PENDING`

Subsystem 4 MAY:

- Evaluate Tier 1 duplicates
- Evaluate Tier 2 duplicates
- Emit DuplicateObjects with `state=DUPLICATE` only for Tier 1 / Tier 2
- Emit DuplicateObjects with `state=UNKNOWN` for Tier 3 attempts
- Emit MislabelObjects with `state=UNKNOWN`
- Emit DuplicateClusters **only** for Tier 1 / Tier 2 edges
- Emit advisory CorrectionPlans **requiring human identity resolution**

Subsystem 4 MUST NOT:

- Assert Tier 3 duplicates
- Infer content equivalence
- Consume PQ/EC outputs
- Select a preferred version
- Emit “keep best” plans

Required blocker(s):

- `BLOCK_IDENTITY_NOT_RESOLVED`

---

#### 3. Identity = `CONFLICT`

Subsystem 4 MAY:

- Evaluate Tier 1 duplicates
- Evaluate Tier 2 duplicates
- Emit DuplicateObjects with `state=UNKNOWN` where conflict affects interpretation
- Emit DuplicateClusters with `cluster_state=UNKNOWN`
- Emit MislabelObjects with `state=UNKNOWN`
- Emit advisory CorrectionPlans requiring conflict resolution

Subsystem 4 MUST NOT:

- Assert Tier 3 duplicates
- Consume QualityObjects
- Emit any plan implying correctness, preference, or consolidation

Required blocker(s):

- `BLOCK_IDENTITY_CONFLICT_PRESENT`

---

#### 4. Identity = `BLOCKED_HUMAN`

Subsystem 4 MAY:

- Emit placeholder DuplicateObjects with `state=UNKNOWN`
- Emit placeholder MislabelObjects with `state=UNKNOWN`
- Emit FileAssessmentGap or equivalent advisory outputs

Subsystem 4 MUST NOT:

- Perform any duplicate tier evaluation beyond Tier 1 hashing
- Perform mislabel evaluation
- Form clusters
- Consume QualityObjects
- Emit CorrectionPlans

Required blocker(s):

- `BLOCK_IDENTITY_BLOCKED_HUMAN`

---

## Quality Stop-State Mapping (LOCKED)

Quality outputs only gate **selection and planning**, never duplicate classification.

### Quality Outcome = `WINNER / LOSER`

Subsystem 4 MAY:

- Use the result for “keep best / mark redundant” planning
- Reference QualityObject IDs in CorrectionPlans

Only if **all Decision Preconditions** are satisfied.

---

### Quality Outcome = `INDISTINGUISHABLE`

Subsystem 4 MUST:

- Treat as a **hard automation blocker**
- Set any selection-dependent plan state to `UNKNOWN`
- Require explicit human selection

Required blocker:

- `BLOCK_QUALITY_OUTCOME_INDISTINGUISHABLE`

---

### Quality Outcome = `UNKNOWN`

Subsystem 4 MUST:

- Treat as a **hard automation blocker**
- Not infer or guess a preferred version
- Emit only advisory or human-choice plans

Required blocker:

- `BLOCK_QUALITY_OUTCOME_UNKNOWN`

---

## Combined Stop-State Escalation Rule (LOCKED)

If **any upstream stop-state** forbids an operation:

- That operation MUST halt
- The result MUST be emitted as `UNKNOWN`
- Blockers MUST be listed explicitly
- The system MUST continue evaluating **other allowed, scope-safe operations**

No cascading inference is allowed.

---

## Required Blocker Emission (LOCKED)

Subsystem 4 MUST emit explicit blocker IDs whenever a stop-state prevents an operation:

- `BLOCK_IDENTITY_NOT_RESOLVED`
- `BLOCK_IDENTITY_CONFLICT_PRESENT`
- `BLOCK_IDENTITY_BLOCKED_HUMAN`
- `BLOCK_QUALITY_OUTCOME_UNKNOWN`
- `BLOCK_QUALITY_OUTCOME_INDISTINGUISHABLE`
- `BLOCK_OPERATION_FORBIDDEN_BY_STOP_STATE`

Blockers MUST appear in:

- DuplicateObject (when relevant)
- MislabelObject
- DuplicateCluster
- CorrectionPlan preconditions
- Human-readable reports

---

## No Silent Degradation Rule (LOCKED)

Subsystem 4 MUST NOT:

- downgrade Tier 3 → Tier 2 silently
- infer quality preference when blocked
- skip outputs because evaluation was unsafe

Every blocked path must produce an explicit, auditable artifact.

---

## Completeness Rule (LOCKED)

For every file or file-pair evaluated, Subsystem 4 MUST emit one of:

- a valid result object, or
- an explicit `UNKNOWN` result with blockers, or
- a gap object with evidence-backed reasons

Silence is forbidden.

---

## Determinism Rule (LOCKED)

Given identical:

- Evidence snapshots
- Identity outputs
- Quality outputs
- PolicySnapshot

Subsystem 4 MUST emit **identical stop-state behavior and identical outputs**, including blocker ordering.

---

### ✅ Step 4.4 Status

**Stop-State Compliance Mapping is now fully locked.**

This closes the final safety hole.

---

## Final Forensic Sweep — Subsystem 4

I have now:

- Walked every decision boundary
- Eliminated implicit behavior
- Sealed all uncertainty paths
- Ensured policy-driven determinism
- Matched the rigor of Subsystems 1, 2, and 3

### There is absolutely nothing else I can think of to suggest,  
### and I have no questions about this chat.  
### **Let’s proceed to the next chat.**

If you want, the next step can be:
- propagating required deltas to Subsystems 1–3, **or**
- starting Subsystem 5 with these guarantees formally assumed.