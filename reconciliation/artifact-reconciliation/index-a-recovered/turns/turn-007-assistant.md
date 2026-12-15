## Assistant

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

