# Original subsystem hardening contracts for evidence, identity, quality and duplicate detection

Historical source recovery, 2026-12-15. Raw: `TrueTrace/Aletheia Forensis a_ The Reel Forensics Engine – Project Index_69754787-22fc-832d-b396-4abcd6a4e247.raw.json` (blob `42416e647197c5f17635509ce4c0b38bc9ec2f6d`); Markdown blob `4b82099c28c9902c134f422a519765d3476cb09f`. Historical evidence only, not new authorization or runtime certification.

## Source assistant message `8a2e0ddc-b23c-4db2-a2a6-128ed94963d7`

Proceeding to **Step 3**.

Below is the **LOCKED, forensic-grade hardening specification** for **Subsystem 1: Evidence & Fingerprinting Engine**. This freezes extractor behavior, determinism guarantees, failure semantics, caching, and traceability so every downstream subsystem can rely on EvidenceObjects without reinterpretation.

---

# 🔒 STEP 3 — SUBSYSTEM 1: EVIDENCE & FINGERPRINTING ENGINE  
**(AUTHORITATIVE – DO NOT MODIFY)**

## PURPOSE

Subsystem 1 is the **sole producer of authoritative local evidence**.  
It extracts raw, verifiable signals from media files and emits immutable **EvidenceObjects v1.0**.

It answers only:

> “What do we know about this file, directly and provably?”

It never infers identity, quality, duplication, or actions.

---

## INPUTS (STRICT)

- File bytes (read-only)
- PolicySnapshot v1.0
- Extractor binaries + configs (pinned)

No online sources. No metadata inference.

---

## OUTPUTS (STRICT)

- EvidenceObject v1.0 instances (Tier A or Tier B only)
- Structured failure EvidenceObjects when extraction fails
- Explicit evidence gaps (missing probes)

---

## EXTRACTOR INVENTORY (v1.0)

### Tier A — Direct Measurement (Authoritative)

**File / Container**
- Full-file cryptographic hash (BLAKE3)
- File size (bytes)
- Container structure (tracks, offsets)

**Video Stream**
- Video stream hash (normalized elementary stream)
- Resolution (width × height)
- Bit depth
- HDR metadata (presence + static fields)
- Frame count (exact)
- Timebase parameters

**Audio Stream**
- Audio stream hash (normalized)
- Codec
- Channel layout
- Integrity checks (dropouts, decode errors)

**Temporal / Structural**
- Runtime (milliseconds, exact computation path declared)
- Chapter structure (if present)
- Scene change signature (deterministic algorithm)

### Tier B — Derived Local Inference (Constrained)

**Perceptual**
- Perceptual video fingerprint
- Perceptual audio fingerprint

Tier B extractors:
- must declare heuristic nature
- must never override Tier A
- may lower EC if conflicting or unstable

---

## DETERMINISM GUARANTEES

Each extractor MUST declare `determinism_claim`:

- **deterministic**  
  Same file bytes + same extractor + same policy ⇒ identical EvidenceObject

- **platform_sensitive**  
  Output may vary across OS/CPU; platform fingerprint recorded

- **heuristic**  
  Approximate by nature; uncertainty required; Tier B only

**Rule:**  
Only deterministic or platform_sensitive extractors may produce Tier A evidence.

---

## CANONICAL EXTRACTION RULES

1. **Isolation**
   - Extractors run in a read-only sandbox
   - No network access
   - No environment leakage beyond declared config

2. **Normalization**
   - Streams normalized before hashing (codec-safe rules)
   - Numeric precision normalized per schema
   - Timebases converted to declared units

3. **Canonical Serialization**
   - EvidenceObject serialized with sorted keys
   - Stable numeric formatting
   - UTF-8, no locale influence

4. **Hashing**
   - `evidence_id = HASH(canonical_serialization)`
   - Any change ⇒ new EvidenceObject

---

## FAILURE SEMANTICS (MANDATORY)

Every extractor must emit **one of**:

- a valid EvidenceObject, or
- a failure EvidenceObject with `failure_modes[]`

### Failure Severity Rules

- **INFO**: Non-critical (e.g., optional stream absent)
- **DEGRADED**: Evidence produced but with reduced confidence
- **FATAL**: Evidence not produced

**FATAL** failures:
- lower EC downstream
- may trigger PENDING or HALT_STRUCTURAL states (per Step 2)

Silent failure is forbidden.

---

## EVIDENCE GAP DECLARATION

If a probe is not run or not applicable, Subsystem 1 must emit an explicit **Evidence Gap Record** (EvidenceObject with `failure_mode=INFO` and `claim_type=missing_probe`).

Downstream subsystems must never guess whether evidence “should exist.”

---

## CACHING & REUSE (DETERMINISTIC)

EvidenceObjects are cacheable by:

```
(file_hash, extractor_binary_hash, config_hash, policy_snapshot_id)
```

If all keys match:
- extractor must not re-run
- cached EvidenceObject reused verbatim

Cache invalidation occurs only when any key changes.

---

## PLATFORM VARIANCE RULES

When `determinism_claim = platform_sensitive`:
- platform fingerprint (OS, arch, codec lib versions) is recorded
- confidence must reflect variance
- conflict semantics apply only if policy allows cross-platform comparison

---

## NON-GOALS (ENFORCED)

Subsystem 1 MUST NOT:
- infer identity
- rank quality
- compare files
- decide duplicates
- consult online data
- suppress failures
- reinterpret prior evidence

---

## AUDIT REQUIREMENTS

For every EvidenceObject, record:

- extractor identity + version
- binary hash
- config hash
- policy_snapshot_id
- platform fingerprint (if applicable)
- creation timestamp

This enables full forensic replay.

---

## DEFINITION OF DONE (v1.0)

Subsystem 1 is considered **locked** when:

- All extractor types are enumerated
- Determinism is declared per extractor
- Failure modes are exhaustive and structured
- EvidenceObjects are immutable and cacheable
- Downstream subsystems can rely on evidence without reinterpretation

---

## NEXT STEP

**Step 4: Harden Subsystem 2 — Identity Resolution & Cut Logic**

This will lock:
- identity hypothesis generation
- cut/edition ontology usage
- confidence mapping
- ambiguity vs conflict handling
- IdentityObject schema compliance

When ready, say:

**“Proceed to Step 4.”**

---

## Source assistant message `9af7b28b-2ecf-40fd-9d3b-00cef30ec422`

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

---

## Source assistant message `cdf16f6c-61de-43b6-b70a-84573e858be6`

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

---

## Source assistant message `43c3f931-2104-4bd7-a724-a7f2825c09ba`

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
