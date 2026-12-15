# Traceability spine, EvidenceObject, PolicySnapshot and conflict algebra

Historical source recovery, 2026-12-15. Raw: `TrueTrace/Aletheia Forensis a_ The Reel Forensics Engine – Project Index_69754787-22fc-832d-b396-4abcd6a4e247.raw.json` (blob `42416e647197c5f17635509ce4c0b38bc9ec2f6d`); Markdown blob `4b82099c28c9902c134f422a519765d3476cb09f`. Historical evidence only, not new authorization or runtime certification.

## Source assistant message `c343b6f8-fe26-422f-a352-c0836490732d`

Understood. Based on the full, locked project text you provided, you are already operating with the correct “safety-first, deterministic, evidence-bound” philosophy. The remaining work is to formalize the **traceability spine** and then harden each subsystem against ambiguity, drift, and silent coupling.

Below is a forensic-grade traceability framework plus concrete improvements to make the project cleaner and more “AI Diagnostician–hardened.” At the end, I give a **step-by-step hardening sequence** that we will follow one subsystem at a time.

---

## 1) Forensic-grade traceability spine

Your system needs a single, universal principle:

> Every claim, decision, comparison, proposal, and approval must be traceable to immutable evidence objects and a versioned policy snapshot.

That implies a **three-layer audit graph**:

### A. Evidence Layer (immutable)
- **EvidenceObject**: immutable, deterministic, content-addressed
- Produced only by Subsystem 1
- References: file bytes (or stable file identity), extractor version, raw signal hash

### B. Assertion/Decision Layer (derived, reproducible)
- **AssertionObject**: “this file’s runtime is 01:53:12.040 ± 20ms”
- **DecisionObject**: “identity resolved as Title (Year) [Cut] with confidence X”
- Produced by Subsystems 2–4 and 6, each citing EvidenceObjects

### C. Action Governance Layer (inert unless approved)
- **PlanObject** (dry-run): “rename/move/mark redundant”
- **ApprovalRecord**: explicit human consent for a specific plan hash + evidence snapshot hash
- Produced/managed by Subsystem 5

This becomes a directed acyclic graph (DAG):

**File → EvidenceObjects → Assertions → Decisions → Plans → Approval → Execution (future/optional)**

If any upstream hash changes, everything downstream is invalidated deterministically.

---

## 2) What to add/clean up to reach “AI Diagnostician hardening”

You are very close. The key gaps are not conceptual; they are *formal*.

### Improvement 1: Freeze the cross-subsystem object contracts
You need a minimal set of canonical objects used everywhere, with strict schemas and hashing rules:

1) **EvidenceObject** (Subsystem 1 output)  
2) **IdentityObject** (Subsystem 2 output)  
3) **QualityObject** (Subsystem 3 output: PQ/EC)  
4) **DuplicateObject** (Subsystem 4 output: tier + evidence)  
5) **PlanObject** (Subsystem 5 output: dry-run plan)  
6) **ArchiveEntry** (Subsystem 6 output)  
7) **AdvisoryPacket** (Subsystem 8 output; must be clearly non-authoritative)

Each must include:
- `schema_version`
- `object_id` (content hash of canonical serialization)
- `inputs` (IDs of upstream objects)
- `policy_snapshot_id`
- `created_utc`
- `producer` (subsystem + extractor name + version)

This is how you prevent drift and “interpretation creep.”

---

### Improvement 2: Create a first-class Policy Snapshot artifact
Right now, thresholds/tolerances are implied. For forensic reproducibility, they must be explicit and versioned:

**PolicySnapshot**
- runtime tolerance rules
- fingerprint thresholds
- confidence mapping rules
- conflict semantics thresholds
- PQ binning thresholds
- EC penalty schedule
- “halt conditions” definition

Every derived object references `policy_snapshot_id`.  
If policy changes, outputs change—but *traceably and intentionally.*

---

### Improvement 3: Formalize conflict semantics as an algebra, not prose
You already say “conflicting evidence halts action.” Now freeze:

- **UNKNOWN**: missing evidence
- **AMBIGUOUS**: multiple plausible hypotheses, no dominance
- **CONFLICT**: mutually exclusive high-authority assertions both meet acceptance thresholds
- **INCONSISTENT**: lower-tier disagreement that lowers EC but does not halt identity (depending on policy)

Then define deterministic triggers like:

- Conflict exists when two Tier-A assertions in the same `mutual_exclusion_group` disagree and both have confidence ≥ X.
- Ambiguity exists when multiple hypotheses remain above Y and no hypothesis exceeds Z by margin M.

This directly stabilizes:
- Identity UNKNOWN vs RESOLVED
- Tier-3 dedupe eligibility
- PQ monotonicity and EC penalties
- Safety halt logic

---

### Improvement 4: Introduce “ClaimType” and “Mutual Exclusion Groups”
To make conflict detection deterministic, every evidence-derived assertion should declare:
- `claim_type` (runtime_ms, framecount, video_stream_hash, etc.)
- `mex_group` (which claims cannot both be true)

Example:
- `claim_type=runtime_ms`, `mex_group=identity_runtime`
- `claim_type=cut_signature`, `mex_group=cut_variant_signature`

This avoids fuzzy “does this conflict?” logic.

---

### Improvement 5: Explicitly define determinism envelope
You already require determinism; now define its scope:

Determinism is guaranteed only when these are identical:
- file bytes (or stable evidence capture)
- extractor binaries + configs
- schema versions
- policy snapshot
- model hashes (perceptual fingerprints, advisory LLMs)
- advisory cache snapshot IDs (if used)

This prevents accidental “same run, different answer” situations.

---

### Improvement 6: Add a Workflow State Model (stop semantics)
Your HALT/PENDING/BLOCKED idea should become an explicit state machine used across subsystems:

- **RESOLVED**
- **UNKNOWN_PENDING** (collect more evidence)
- **BLOCKED_HUMAN** (requires declaration)
- **HALT_CONFLICT** (authoritative conflict)
- **HALT_STRUCTURAL** (undecidable by design)

This makes the system psychologically safe and operationally predictable.

---

### Improvement 7: Advisory layer must emit “AdvisoryPackets” only
Subsystem 8 should never output freeform “claims.” It should output a structured packet:

**AdvisoryPacket**
- `advisory_id`
- `question_context` (what it was asked to assist with)
- `retrieval_set_id` (cached sources)
- `hypotheses[]` each with confidence + citations
- `non_authoritative_disclaimer` (required field)
- `conflict_with_authoritative` boolean + links if applicable
- `suggested_next_evidence[]`

This keeps it from leaking authority.

---

## 3) Forensic traceability requirements by subsystem

### Subsystem 1: Evidence & Fingerprinting
Must produce immutable EvidenceObjects and record:
- extractor identity + version
- command-line/config digest
- raw output hash
- parsed fields hash
- failure modes (structured)
- determinism claim (can this extractor vary across platforms?)

### Subsystem 2: Identity Resolution
Must produce IdentityObjects with:
- hypotheses considered
- evidence references per hypothesis
- conflict/ambiguity state
- explicit “why not others”
- confidence mapping rule reference (from policy snapshot)

### Subsystem 3: PQ/EC
Must produce QualityObjects with:
- PQ signals used and their evidence IDs
- EC penalty breakdown (which gaps penalized how much)
- monotonicity rule enforcement (and what “cannot downgrade PQ” means mechanically)

### Subsystem 4: Dedupe/Mislabel
Must produce DuplicateObjects with:
- tier + required evidence checklist
- satisfied checklist lines (by EvidenceObject IDs)
- “unknown” state with missing checklist items explicitly listed

### Subsystem 5: Safety/Approval
Must produce PlanObjects and ApprovalRecords with:
- plan hash
- evidence snapshot hash list (all upstream object IDs)
- policy snapshot hash
- approval phrase / ritual data
- timestamp + actor identifier (human)
- invalidation rules (any upstream change voids approval)

### Subsystem 6: Archive/Catalog
Must produce ArchiveEntry objects with:
- resolved identity ID
- canonical file selection rationale (tie-breaking policy reference)
- links to quality + dedupe decisions
- unresolved list with state reason codes

### Subsystem 7: Filtering/Editing
Must be downstream-only and evidence-cited:
- EditTimeline objects must reference:
  - source of timestamps (manual/subtitle/ML)
  - confidence per event
  - plan hash + approval gating for permanent edits

### Subsystem 8: Advisory (RAG/LoRA)
Must be boxed in:
- cached retrieval sets with hashes
- reproducibility requirement (“same retrieval set → same output”)
- explicit non-authoritative labeling

---

## 4) Step-by-step hardening sequence we will follow

To avoid chaos, we harden in the only order that prevents rework:

### Step 1 (first): Freeze the universal contracts
Deliverables to lock:
- EvidenceObject schema
- PolicySnapshot schema
- Derived object schemas (IdentityObject, QualityObject, DuplicateObject, PlanObject, ArchiveEntry, AdvisoryPacket)
- Canonical serialization + hashing rules

This is the “spine.”

### Step 2: Lock conflict semantics and stop-state machine
Deliverables:
- conflict algebra (UNKNOWN/AMBIGUOUS/CONFLICT/etc.)
- thresholds as policy
- state transitions and “halt” behavior

### Step 3: Harden Subsystem 1 (Evidence) completely
Because everything else consumes it.

### Step 4: Harden Subsystem 2 (Identity)
### Step 5: Harden Subsystem 3 (PQ/EC)
### Step 6: Harden Subsystem 4 (Dedupe/Mislabel)
### Step 7: Harden Subsystem 5 (Safety/Approval)
### Step 8: Harden Subsystem 6 (Archive/Catalog)
### Step 9: Harden Subsystem 7 (Filtering/Editing) as downstream
### Step 10: Harden Subsystem 8 (Advisory) with strict non-authority controls

---

## 5) What I recommend we do next (starting now)

We should begin **Step 1** and lock the contract spine. Concretely, the next thing to produce is:

1) **EvidenceObject schema v1.0** (fields, types, required/optional, failure encoding)  
2) **Canonical serialization and hashing spec** (how `evidence_id` is computed)  
3) **PolicySnapshot schema v1.0** (thresholds, tolerances, confidence mapping)  

If you want, I will draft those schemas in a copy/paste-ready “LOCKED SPEC” format (human-readable plus JSON Schema-style structure). Then we will freeze them and only then move to subsystem-specific drill-down.

Say the word and I’ll produce **EvidenceObject v1.0 + PolicySnapshot v1.0** as the first hardened artifacts.

---

## Source assistant message `022ebc69-2504-4162-aba7-e853c21c19d4`

Excellent — we are now at the correct layer to **lock the spine** of the system.

Below are **forensic-grade, copy/paste–ready, LOCKED SPECIFICATIONS** for:

- **EvidenceObject v1.0**  
- **PolicySnapshot v1.0**

These are written to be:
- deterministic
- cross-subsystem safe
- audit-grade
- compatible with the *AI Diagnostician* safety philosophy
- suitable as the **authoritative contracts** every other chat must obey

Nothing downstream should be hardened until these are frozen.

---

# 🔒 EVIDENCEOBJECT v1.0 (AUTHORITATIVE CONTRACT)

## PURPOSE

The EvidenceObject is the **sole authoritative carrier of factual signals** extracted from media files.

All identity, quality, duplication, safety, archive, and advisory logic MUST reference EvidenceObjects.
No subsystem may invent facts outside this contract.

EvidenceObjects are:

- immutable
- deterministic
- content-addressed
- cacheable
- audit-safe

---

## EVIDENCE AUTHORITY MODEL

Each EvidenceObject declares its **authority class**, which is used by conflict semantics:

- **Tier A** — Direct local measurement  
  (hashes, runtime, frame count, stream data, structural signatures)
- **Tier B** — Derived local inference  
  (perceptual fingerprints, scene-change vectors)
- **Tier C** — Advisory / external  
  (online metadata; only allowed via Subsystem 8, never authoritative)

Only Tier A and Tier B are valid inside EvidenceObject v1.0.

---

## CANONICAL OBJECT STRUCTURE

```
EvidenceObject {
  schema_version            // fixed: "EvidenceObject/1.0"

  evidence_id               // stable content hash of canonical serialization

  authority_tier            // ENUM: A | B

  evidence_type             // ENUM (see below)

  claim_type                // canonical claim asserted (runtime_ms, framecount, etc.)

  mutual_exclusion_group    // string identifier for conflict detection

  source_file_identity {
    file_hash               // cryptographic hash of full file (e.g., BLAKE3)
    file_size_bytes
  }

  extractor {
    name
    version
    binary_hash
    config_hash
    determinism_claim       // ENUM: deterministic | platform_sensitive | heuristic
  }

  raw_signal {
    raw_signal_hash         // hash of unparsed extractor output
    raw_signal_locator      // pointer/path if retained
  }

  parsed_assertion {
    value                   // typed value (number, string, struct)
    units                   // if applicable
    uncertainty             // numeric or bounded (e.g., ± ms)
  }

  confidence {
    score                   // 0.0 – 1.0
    basis                   // rule-based explanation
  }

  failure_modes[]           // structured, empty if none

  created_utc               // ISO 8601

  policy_snapshot_id        // hash of PolicySnapshot used at extraction time
}
```

---

## ALLOWED `evidence_type` VALUES (v1.0)

**File / Container**
- `file_hash`
- `container_structure`

**Video Stream**
- `video_stream_hash`
- `resolution`
- `bit_depth`
- `hdr_metadata`
- `frame_count`

**Audio Stream**
- `audio_stream_hash`
- `channel_layout`
- `audio_codec`
- `audio_integrity`

**Temporal / Structural**
- `runtime_ms`
- `chapter_structure`
- `scene_change_signature`

**Perceptual (Tier B only)**
- `perceptual_video_fingerprint`
- `perceptual_audio_fingerprint`

---

## FAILURE MODES (STRUCTURED)

Failure modes must be explicit and machine-readable:

```
failure_mode {
  code        // e.g. STREAM_UNREADABLE, HASH_MISMATCH, TIMEBASE_UNCERTAIN
  severity    // INFO | DEGRADED | FATAL
  description
}
```

Any **FATAL** failure automatically lowers Evidence Completeness (EC) downstream.

---

## CANONICAL HASHING RULE (NON-NEGOTIABLE)

- EvidenceObject MUST be serialized using:
  - sorted keys
  - canonical JSON encoding
  - normalized numeric precision
- `evidence_id = HASH(canonical_serialization)`
- Any change to:
  - extractor version
  - policy snapshot
  - parsing rules  
  ⇒ produces a **new evidence_id**

---

## HARD CONSTRAINTS

- EvidenceObjects are **append-only**
- Never modified, only superseded
- No downstream subsystem may alter or reinterpret raw assertions
- All conflicts are detected via:
  `claim_type + mutual_exclusion_group`

---

# 🔒 POLICYSNAPSHOT v1.0 (AUTHORITATIVE CONTRACT)

## PURPOSE

PolicySnapshot freezes **all thresholds, tolerances, and decision semantics** that affect determinism.

Every derived object MUST reference the PolicySnapshot under which it was produced.

---

## CANONICAL OBJECT STRUCTURE

```
PolicySnapshot {
  schema_version            // fixed: "PolicySnapshot/1.0"

  policy_snapshot_id        // stable hash of canonical serialization

  created_utc

  runtime_tolerances {
    identity_ms
    duplicate_ms
  }

  fingerprint_thresholds {
    perceptual_match_min
    perceptual_conflict_min
  }

  confidence_thresholds {
    identity_accept
    identity_ambiguous
    conflict_trigger
  }

  conflict_semantics {
    min_authority_tier       // A or B
    min_confidence           // numeric threshold
    requires_mutual_exclusion_group_match (true)
  }

  quality_rules {
    pq_bins                  // High / Medium / Low thresholds
    pq_monotonic             // true
    ec_penalty_missing_evidence
    ec_penalty_conflict
  }

  duplicate_rules {
    tier3_requires_identity_resolved (true)
    tier3_required_signal_count
  }

  halt_conditions {
    on_authoritative_conflict (true)
    on_policy_mismatch (true)
    on_evidence_gap_unresolvable (true)
  }

  advisory_rules {
    advisory_never_authoritative (true)
    advisory_conflict_behavior (record_and_defer)
  }
}
```

---

## CANONICAL HASHING RULE

- Same canonical serialization rules as EvidenceObject
- `policy_snapshot_id = HASH(canonical_serialization)`
- Any threshold change ⇒ **new policy snapshot**

---

## HARD CONSTRAINTS

- No derived object may mix PolicySnapshots
- Any upstream policy change:
  - invalidates identity, quality, dedupe, and plans
  - requires re-analysis
- Human approvals are bound to:
  `plan_hash + policy_snapshot_id + evidence_ids[]`

---

# 🔐 WHY THIS IS NOW FORENSIC-GRADE

With just these two artifacts:

- Every claim is traceable
- Every decision is reproducible
- Every halt is explainable
- Every approval is bounded
- Drift is impossible without explicit version change

This aligns **exactly** with the *AI Diagnostician* safety posture:
> “Silence/refusal is preferable to being wrong.”

---

## NEXT STEP (RECOMMENDED)

If you approve these contracts, the next hardening step is **Conflict Semantics & Stop-State Algebra** (Step 2), which will formally define:

- UNKNOWN vs AMBIGUOUS vs CONFLICT
- HALT vs PENDING vs BLOCKED
- how EvidenceObjects trigger each state deterministically

Once that is locked, Subsystem 1 can be fully hardened without rework.

Say **“Proceed to Step 2”** when ready.

---

## Source assistant message `42636a70-49dd-4bf6-aa90-c91eba5a218e`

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
