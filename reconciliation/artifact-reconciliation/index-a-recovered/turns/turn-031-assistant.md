## Assistant

Understood. We will treat what we just completed (contracts + conflict algebra + hardened subsystems + implementation roadmap) as **a change-set** that must be **propagated back into each subsystem chat** so every chat is internally complete, consistent, and “forensic-grade.”

Below is a **Subsystem-by-Subsystem Patch Plan**: what to add (copy/paste blocks), what to rename, and what to explicitly reference so there is no drift. This is written so you can drop the additions into each subsystem chat as a “LOCKED ADDENDUM” section.

---

# Global Additions Required in Every Subsystem Chat

Add the following section near the top of **each** subsystem chat (after the Project Charter you paste at the start of each subsystem chat):

## 🔒 GLOBAL LOCKED REFERENCES (Cross-Subsystem)
This subsystem MUST comply with the following authoritative global specifications:

1) **EvidenceObject v1.0** (immutable evidence contract)  
2) **PolicySnapshot v1.0** (versioned thresholds / semantics contract)  
3) **Conflict Semantics & Stop-State Algebra v1.0** (UNKNOWN / AMBIGUOUS / CONFLICT / HALT rules)  
4) **Canonical Serialization & Hashing Rule** (sorted keys, canonical JSON, stable hashing)

All outputs produced by this subsystem MUST:
- validate against their schema version,
- include `policy_snapshot_id`,
- include upstream object IDs,
- be reproducible given identical inputs.

Any mismatch ⇒ **hard stop**.

---

# Subsystem 1 Patch (Evidence & Fingerprinting Engine)

### Add: Extractor Interface Requirements
Add a “LOCKED Extractor Contract” section:

- `extractor.binary_hash`
- `extractor.config_hash`
- `extractor.determinism_claim` ∈ {deterministic, platform_sensitive, heuristic}
- platform fingerprint required when platform_sensitive
- failure evidence objects mandatory; no silent None
- evidence gap objects mandatory for missing probes

### Add: Evidence Cache Key
Add deterministic caching key:

`(file_hash, extractor_binary_hash, config_hash, policy_snapshot_id)`

### Add: Mutual Exclusion Group Rules
Every EvidenceObject must populate:
- `claim_type`
- `mutual_exclusion_group`

This enables conflict detection.

---

# Subsystem 2 Patch (Identity Resolution & Cut Logic)

### Add: IdentityObject v1.0 Schema
Add a “LOCKED IdentityObject v1.0” section (structure + required fields).

### Add: CutDescriptor v1.0
Add the “CutDescriptor Registry” rules:
- cut is a formal object, not a string
- restoration/mastering ≠ new identity unless structure changes
- fan edits always separate identity

### Add: Stop-State Compliance
Explicitly list that Identity states must map to stop-state algebra:
- RESOLVED / UNKNOWN / UNKNOWN_PENDING / BLOCKED_HUMAN / CONFLICT

No other states allowed.

### Add: Rejected Hypotheses Logging
Must include explicit rejected hypotheses list with reasons + evidence IDs.

---

# Subsystem 3 Patch (Quality Assessment PQ/EC)

### Add: QualityObject v1.0 Schema
Include required fields: `pq_value`, `ec_score`, penalty breakdown, evidence IDs, policy_snapshot_id.

### Add: Monotonicity Enforcement Mechanic
Lock:
- PQ cannot downgrade once assigned
- downgrade attempt = hard error (not “just record it”)

### Add: EC Penalty Table Driven by PolicySnapshot
EC penalties are not embedded in code; they come from PolicySnapshot.

### Add: Comparison Outcomes
Require explicit outcomes:
- WINNER
- LOSER
- INDISTINGUISHABLE
- UNKNOWN (if evidence insufficient)

---

# Subsystem 4 Patch (Duplicate & Mislabel Detection)

### Add: DuplicateObject v1.0 Schema
Require:
- tier
- state DUPLICATE/NOT_DUPLICATE/UNKNOWN
- satisfied and missing requirements list
- evidence IDs
- policy_snapshot_id

### Add: Tier 3 Constraints Explicitly
Tier 3 requires:
- identity resolved
- no conflicts
- runtime tolerance met
- N independent signals (policy-defined)

### Add: CorrectionPlan Object
Correction plans must be structured and dry-run only; all plan objects must include:
- plan hash
- evidence snapshot IDs
- policy_snapshot_id
- reversibility statement

---

# Subsystem 5 Patch (Safety, Dry-Run & Human Approval)

### Add: Plan Hash + Evidence Snapshot Binding (Strict)
ApprovalRecord must bind:
- plan_id + plan_hash
- evidence_snapshot_ids[]
- policy_snapshot_id

### Add: Invalidation Rule
Any evidence object or policy snapshot change invalidates approval.

### Add: RejectionRecord Requirement
If plan fails validation/dry-run/approval ⇒ must emit a structured rejection.

### Add: Execution Is Optional/Future
Reinforce that this subsystem **governs** and does not necessarily execute.

---

# Subsystem 6 Patch (Archive & Catalog Generator)

### Add: ArchiveEntry v1.0 Schema
Must include:
- identity_id
- canonical files + roles
- quality summary
- traceability block (IDs of identity/quality/dedupe/evidence objects)
- policy_snapshot_id

### Add: UnresolvedItemEntry v1.0 Schema
Must list unresolved files with:
- stop_state reason codes
- blocking object IDs

### Add: NamingProposal Must Go Through Safety
Renames/moves require:
- NamingProposal dry-run plan
- Subsystem 5 approval

---

# Subsystem 7 Patch (Content Filtering & Editing)

### Add: EditTimeline v1.0 and EditedOutputPlan v1.0 Schemas
Lock timeline event fields, evidence IDs, confidence, and source.

### Add: Edited Output Segregation Rule
Edited files:
- never replace originals
- never join canonical archive
- never enter dedupe/quality loops

### Add: Advisory Suggestions Must Stay Advisory
If using Subsystem 8 suggestions, they must remain flagged and require review.

---

# Subsystem 8 Patch (Advisory Intelligence Layer)

### Add: AdvisoryPacket v1.0 Schema (Only allowed output)
No free-form claims; everything is packaged and explicitly non-authoritative.

### Add: RetrievalSet Caching Requirements
Record:
- sources
- excerpt hashes
- retrieval timestamp
- retrieval_set_id

### Add: Conflict Annotation Rule
If advisory hypothesis conflicts with authoritative evidence:
- must mark conflict
- must defer/stop
- must never recommend action

---

## What I Recommend We Do Next (One at a Time)

To keep this step-by-step and truly hardened:

### Next: Start with Subsystem 1
Because everything depends on EvidenceObjects and extractor behavior.

In the next message, I will provide a **single copy/paste “LOCKED ADDENDUM” block for Subsystem 1** that includes exactly the missing language (no commentary), ready to paste under that chat.

If you want to proceed in-order, respond with:

**“Give me the Subsystem 1 addendum block.”**

(If you prefer a different subsystem first, tell me the number.)

