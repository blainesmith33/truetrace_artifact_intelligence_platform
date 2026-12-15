# Aletheia Forensis — Project Index (a)

Source: `TrueTrace/Aletheia Forensis a_ The Reel Forensics Engine – Project Index_69754787-22fc-832d-b396-4abcd6a4e247.md`
Source blob: `4b82099c28c9902c134f422a519765d3476cb09f`

Historical evidence; not current implementation authority. Line references are 1-based.

## Complete fenced payload — Assistant, lines 968–1017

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

## Complete fenced payload — Assistant, lines 1055–1061

```
failure_mode {
  code        // e.g. STREAM_UNREADABLE, HASH_MISMATCH, TIMEBASE_UNCERTAIN
  severity    // INFO | DEGRADED | FATAL
  description
}
```

## Complete fenced payload — Assistant, lines 1104–1157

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

## Complete fenced payload — Assistant, lines 1631–1633

```
(file_hash, extractor_binary_hash, config_hash, policy_snapshot_id)
```

## Complete fenced payload — Assistant, lines 1734–1736

```
Identity = Title + Release Year + Cut / Edition
```

## Complete fenced payload — Assistant, lines 1765–1796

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

## Complete fenced payload — Assistant, lines 1806–1824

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

## Complete fenced payload — Assistant, lines 2017–2046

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

## Complete fenced payload — Assistant, lines 2057–2059

```
Visual Quality > Audio Quality > Evidence Completeness
```

## Complete fenced payload — Assistant, lines 2277–2301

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

## Complete fenced payload — Assistant, lines 2381–2402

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

## Complete fenced payload — Assistant, lines 2565–2589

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

## Complete fenced payload — Assistant, lines 2620–2635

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

## Complete fenced payload — Assistant, lines 2804–2838

```
ArchiveEntry {
  schema_version              // "ArchiveEntry/1.0"
  archive_entry_id            // hash of canonical serialization

  identity_id                 // IdentityObject.identity_id
  canonical_identity {
    title
    release_year
    cut_descriptor_id
  }

  canonical_files[] {
    file_hash
    quality_id (if applicable)
    role                        // canonical | alternate | redundant
  }

  quality_summary {
    pq_value
    ec_score
    comparison_notes
  }

  traceability {
    identity_object_id
    quality_object_ids[]
    duplicate_object_ids[]
    supporting_evidence_ids[]
  }

  policy_snapshot_id
  created_utc
}
```

## Complete fenced payload — Assistant, lines 2844–2860

```
UnresolvedItemEntry {
  schema_version
  unresolved_id

  file_hash
  original_filename

  stop_state                  // UNKNOWN | UNKNOWN_PENDING | CONFLICT | BLOCKED_HUMAN | HALT_STRUCTURAL

  reason_summary               // human-readable explanation
  blocking_object_ids[]        // IdentityObject / EvidenceObject IDs

  policy_snapshot_id
  created_utc
}
```

## Complete fenced payload — Assistant, lines 2870–2872

```
Title (Year) [Cut]
```

## Complete fenced payload — Assistant, lines 2889–2891

```
Blade Runner (1982) [Final Cut] — 2160p HDR10 Atmos
```

## Complete fenced payload — Assistant, lines 2946–2950

```
ArchiveEntry → Identity → Evidence
ArchiveEntry → Quality → Evidence
ArchiveEntry → Dedupe → Evidence
```

## Complete fenced payload — Assistant, lines 3096–3119

```
EditTimeline {
  schema_version              // "EditTimeline/1.0"
  edit_timeline_id            // hash of canonical serialization

  identity_id
  file_hash

  events[] {
    start_ms
    end_ms
    action                     // skip | mute | blur
    reason
    confidence                 // 0.0 – 1.0
    source                      // manual | advisory | hybrid
    supporting_evidence_ids[]
  }

  profile_label                // e.g., "Family-Safe", "No Gore"

  policy_snapshot_id
  created_utc
}
```

## Complete fenced payload — Assistant, lines 3144–3168

```
EditedOutputPlan {
  schema_version
  plan_id

  source_file_hash
  identity_id

  proposed_operations[] {
    operation_type              // cut | mute | blur
    start_ms
    end_ms
    method                      // ffmpeg, filter graph, etc.
  }

  output_description
  reversibility_statement

  supporting_edit_timeline_id
  supporting_evidence_ids[]

  policy_snapshot_id
  created_utc
}
```

## Complete fenced payload — Assistant, lines 3354–3387

```
AdvisoryPacket {
  schema_version              // "AdvisoryPacket/1.0"
  advisory_id                 // hash of canonical serialization

  advisory_scope              // identity | quality | dedupe | archive | filtering | general

  question_context            // what the human/system asked

  retrieval_set_id            // cached retrieval snapshot (if any)

  hypotheses[] {
    hypothesis_text
    confidence_estimate        // 0.0 – 1.0 (advisory only)
    supporting_sources[] {
      source_id
      excerpt_hash
      citation
    }
    conflicts_with_authoritative // true | false
  }

  suggested_next_evidence[] {
    description
    rationale
    target_subsystem           // usually Subsystem 1
  }

  non_authoritative_disclaimer // REQUIRED, explicit

  policy_snapshot_id
  created_utc
}
```

## Complete fenced payload — Assistant, lines 3667–3669

     ```
     (EvidenceObjects, PolicySnapshot) → StopState
     ```

## Complete fenced payload — Assistant, lines 3704–3706

     ```
     file_hash + extractor_binary_hash + config_hash + policy_snapshot_id
     ```

## Complete fenced payload — Assistant, lines 5791–5793

```
## 🔒 LOCKED GOVERNANCE RULES
```

## Complete fenced payload — Assistant, lines 5797–5808

```
NO RAW LOGS AS AUTHORITY (LOCKED)

Raw logs, console output, transient extractor output, and filenames are derivation material only and MUST NOT be cited as authoritative evidence.

All persisted conclusions, comparisons, plans, and approvals MUST cite only:
- evidence_snapshot_id (immutable binding)
- policy_snapshot_id
- EvidenceObjects by evidence_id (directly or via the snapshot)

Any output that depends on raw logs as authority is invalid and MUST hard-fail.
```

## Complete fenced payload — Assistant, lines 5904–5917

```
## 🔒 LOCKED GOVERNANCE ADDENDUM

NO RAW LOGS AS AUTHORITY (LOCKED)

Raw logs, console output, transient extractor output, and filenames are derivation material only and MUST NOT be cited as authoritative evidence.

All persisted conclusions, comparisons, plans, and approvals MUST cite only:
- evidence_snapshot_id (immutable binding)
- policy_snapshot_id
- EvidenceObjects by evidence_id (directly or via the snapshot)

Any output that depends on raw logs as authority is invalid and MUST hard-fail.
```

## Complete fenced payload — Assistant, lines 5949–5962

```
## 🔒 LOCKED GOVERNANCE ADDENDUM

SCHEMA COMPATIBILITY & VERSION ENFORCEMENT (LOCKED)

All structured artifacts MUST enforce schema compatibility as follows:

- Required fields are STRICT: missing required fields MUST hard-fail.
- Unknown OPTIONAL fields are tolerated but MUST be ignored without interpretation.
- Unsupported or unknown schema_version values MUST hard-fail.
- No best-effort parsing, coercion, or implicit defaults are permitted.

Any artifact that violates these rules is invalid and MUST be rejected.
```

## Complete fenced payload — Assistant, lines 6001–6024

```
## 🔒 LOCKED GOVERNANCE ADDENDUM

STOP-STATE ALGEBRA (LOCKED)

All subsystems MUST use the shared, authoritative stop-state algebra:

- RESOLVED
- UNKNOWN
- UNKNOWN_PENDING
- BLOCKED_HUMAN
- CONFLICT
- HALT_CONFLICT
- HALT_STRUCTURAL

No subsystem may introduce new resolution states, aliases, or informal variants
(e.g., “partial”, “likely”, “soft conflict”, “tentative”, “best guess”).

Any decision, comparison, plan, or output MUST explicitly reference one of the
above states. If no state applies, the artifact MUST hard-fail.

State meanings and transitions are governed exclusively by the global conflict
semantics and policy snapshot.
```

## Complete fenced payload — Assistant, lines 6063–6091

```
## 🔒 LOCKED GOVERNANCE ADDENDUM

EVIDENCE SNAPSHOT BINDING (LOCKED)

Any persisted artifact that represents a conclusion, comparison, plan,
approval, or catalog output MUST bind to an immutable evidence_snapshot_id.

This includes (non-exhaustive):
- IdentityObjects
- QualityObjects
- DuplicateObjects
- Correction / Naming / Edit Plans
- ApprovalRecords
- ArchiveEntries
- AdvisoryPackets (when referencing authoritative results)

Artifacts MUST reference evidence only by:
- evidence_snapshot_id
- evidence_id (directly or via the snapshot)

Artifacts MUST NOT:
- depend on “current state” evidence
- reinterpret or re-evaluate evidence at read time
- mix evidence from multiple snapshots

If evidence_snapshot_id is missing, mismatched, or unresolved, the artifact
is INVALID and MUST hard-fail.
```

## Complete fenced payload — Assistant, lines 6130–6151

```
## 🔒 LOCKED GOVERNANCE ADDENDUM

APPROVAL INVALIDATION ON CHANGE (LOCKED)

Any approval, consent, or authorization is valid ONLY for the exact
combination of:
- plan_id and plan_hash
- evidence_snapshot_id
- policy_snapshot_id

If ANY of the above changes, the approval is AUTOMATICALLY INVALIDATED.

Invalidation triggers include (non-exhaustive):
- evidence added, removed, or modified
- policy snapshot change
- plan regeneration or edit
- schema version change affecting the artifact

Approvals MUST NOT carry forward.
Any attempt to execute or rely on an invalidated approval MUST hard-fail.
```

## Complete fenced payload — Assistant, lines 6247–6268

```
## 🔒 LOCKED GOVERNANCE ADDENDUM

ADVISORY NON-AUTHORITY (LOCKED)

Advisory outputs (including RAG, external sources, heuristics, and
machine-learned suggestions) are ALWAYS non-authoritative.

Advisory outputs MUST NOT:
- establish truth
- resolve identity
- determine duplication
- rank quality
- override conflicts
- advance a stop-state
- justify an action without independent authoritative evidence

If advisory output conflicts with authoritative local evidence, the advisory
output MUST explicitly defer and mark the conflict.

Removing all advisory functionality MUST NOT change system behavior.
```

## Complete fenced payload — Assistant, lines 6307–6328

```
## 🔒 LOCKED GOVERNANCE ADDENDUM

DETERMINISM ENVELOPE & REPRODUCIBILITY (LOCKED)

System outputs are guaranteed deterministic ONLY when all of the following
inputs are identical:

- file bytes (or authoritative file_hash)
- extractor binaries and configs (by binary_hash + config_hash)
- schema versions for all referenced artifacts
- policy_snapshot_id
- evidence_snapshot_id
- model hashes (if any ML components are used)
- advisory retrieval_set_id (if advisory output is referenced)

Any change to any element of this envelope constitutes a NEW evaluation and
MUST produce new artifact IDs.

Artifacts MUST record all elements of the determinism envelope they depend on.
Results produced outside a matching envelope MUST NOT be compared as equivalent.
```

## Complete fenced payload — Assistant, lines 6368–6397

```
## 🔒 LOCKED GOVERNANCE ADDENDUM

AUTHORITATIVE VS DESCRIPTIVE DATA (LOCKED)

The system distinguishes data by authority class:

AUTHORITATIVE:
- EvidenceObjects and EvidenceSnapshots
- Derived objects bound to evidence (IdentityObject, QualityObject,
  DuplicateObject, ArchiveEntry, Plans, Approvals)
- PolicySnapshot

DESCRIPTIVE (NON-AUTHORITATIVE):
- Filenames, folder names, paths
- Embedded media metadata (tags, titles, comments)
- Human-readable labels and summaries
- Advisory text or explanations

DESCRIPTIVE data MUST NOT:
- influence decisions or comparisons
- resolve ambiguity
- override conflicts
- advance a stop-state
- justify an action

If descriptive data conflicts with authoritative data, authoritative data
ALWAYS prevails. Descriptive data may be recorded only for explanation or
display.
```

## Complete fenced payload — Assistant, lines 6441–6460

```
## 🔒 LOCKED GOVERNANCE ADDENDUM

TOOLCHAIN MANIFEST (LOCKED)

Each run/session that produces persisted artifacts MUST record a ToolchainManifest
that captures the exact versions/hashes of all executables and configs used.

Minimum required fields:
- toolchain_manifest_id (hash of canonical serialization)
- created_utc
- platform_fingerprint (os, kernel/build, cpu arch)
- tools[]: {name, version_string, binary_hash, config_hash (if any)}
- policy_snapshot_id

All persisted artifacts produced in a run MUST reference the corresponding
toolchain_manifest_id.

If a ToolchainManifest is missing, artifacts are invalid and MUST hard-fail.
```

## Complete fenced payload — Assistant, lines 6792–6807

```
SUBSYSTEM STATUS UPDATE (LOCKED)

Subsystem: Evidence & Fingerprinting Engine
Phase: DESIGN COMPLETE
Design Status:
- Scope fully defined
- Governance rules applied
- All open questions resolved
- No further conceptual changes permitted

Next Phase:
- Implementation will proceed in a new chat: “Subsystem 1b — Implementation”

This chat is frozen for reference only.
```

## Complete fenced payload — Assistant, lines 6833–6864

```
PROJECT: Aletheia Forensis

SUBSYSTEM: Evidence & Fingerprinting Engine
CHAT: Subsystem 1b — Implementation

PHASE:
- Design is COMPLETE and LOCKED
- This chat is for IMPLEMENTATION ONLY

AUTHORITATIVE REFERENCES:
1. Project Charter (verbatim)
2. Global Governance Addenda (Steps 1–8, locked)
3. Subsystem 1 Design Spec (final state of Subsystem 1 chat)

SCOPE OF THIS CHAT:
- Code implementation only
- No design changes
- No new concepts
- No governance discussion
- No speculative refactoring

OUT OF SCOPE:
- Altering evidence definitions
- Revisiting authority rules
- Introducing new evidence types
- Changing stop-state semantics

RULE:
If implementation reveals a design defect, STOP and return to the original
Subsystem 1 design chat to amend the spec explicitly before proceeding.
```

## Complete fenced payload — Assistant, lines 6956–6976

```
SUBSYSTEM STATUS UPDATE (LOCKED)

Subsystem: <Subsystem Name>
Phase: DESIGN COMPLETE

Design Status:
- Conceptual design is complete and locked
- Global governance addenda (Steps 1–8) applied
- No open questions or unresolved ambiguities
- This chat is frozen for reference only

Next Phase:
- All implementation work will occur in a new chat:
  "<Subsystem X>b — Implementation"

RULE:
No further design changes are permitted in this chat.
Any required changes must be made via an explicit design amendment
before implementation proceeds.
```

## Complete fenced payload — Assistant, lines 7058–7101

```
SUBSYSTEM STATUS UPDATE (LOCKED)

PROJECT: Aletheia Forensis
SUBSYSTEM: Subsystem 1 — Evidence & Fingerprinting Engine
CHAT ROLE: DESIGN / SPECIFICATION

PHASE STATUS:
- DESIGN COMPLETE
- CONCEPTUAL SCOPE LOCKED
- GOVERNANCE APPLIED

DESIGN CONFIRMATIONS:
- EvidenceObject v1.0 contract defined and authoritative
- Evidence snapshot binding enforced (no raw logs as authority)
- Determinism envelope defined and required
- Schema compatibility rules enforced (strict required fields, tolerant unknowns)
- Stop-state algebra acknowledged and enforced where applicable
- Toolchain Manifest requirement acknowledged
- Cross-platform determinism considered (Windows / Linux / SteamOS)
- No open conceptual questions remain for this subsystem

AUTHORITATIVE REFERENCES:
- Project Charter (AUTHORITATIVE – DO NOT MODIFY)
- Global Governance Addenda (Steps 1–8, LOCKED)
- Toolchain Manifest (LOCKED)
- Subsystem 1 design decisions contained in this chat

RULES GOING FORWARD:
- This chat is FROZEN for reference only
- NO implementation work will occur here
- NO design changes are permitted in this chat

NEXT PHASE:
- All implementation work will occur in a new chat:
  “Subsystem 1b — Evidence & Fingerprinting Engine (Implementation)”

ESCALATION RULE:
If implementation reveals a design defect, ambiguity, or missing requirement:
- STOP implementation
- Return to this chat
- Apply an explicit design amendment
- Only then resume implementation in Chat 1b
```

## Complete fenced payload — Assistant, lines 7229–7281

```
SUBSYSTEM STATUS UPDATE (LOCKED)

PROJECT: Aletheia Forensis
SUBSYSTEM: Subsystem 2 — Identity Resolution & Cut Logic
CHAT ROLE: DESIGN / SPECIFICATION

PHASE STATUS:
- DESIGN COMPLETE
- CONCEPTUAL SCOPE LOCKED
- GOVERNANCE APPLIED

DESIGN CONFIRMATIONS:
- IdentityObject schema defined and authoritative
- Identity resolution is strictly evidence-driven
- Title / Year / Cut define identity; different cuts are separate identities
- CutDescriptor is a formal object, not free text
- Restoration / mastering differences do NOT create new identity
  unless structural content changes
- Fan edits are always separate identities
- Local evidence dominates; advisory data is non-authoritative
- Mislabel detection is descriptive and non-destructive
- Rejected identity hypotheses are explicitly recorded with evidence
- Stop-state algebra enforced:
  RESOLVED / UNKNOWN / UNKNOWN_PENDING / BLOCKED_HUMAN / CONFLICT
- Evidence snapshot binding enforced (no raw logs as authority)
- Schema compatibility rules enforced
- Determinism envelope acknowledged
- Toolchain Manifest requirement acknowledged
- No open conceptual questions remain for this subsystem

AUTHORITATIVE REFERENCES:
- Project Charter (AUTHORITATIVE – DO NOT MODIFY)
- Global Governance Addenda (Steps 1–8, LOCKED)
- Toolchain Manifest (LOCKED)
- Subsystem 2 design decisions contained in this chat

RULES GOING FORWARD:
- This chat is FROZEN for reference only
- NO implementation work will occur here
- NO design changes are permitted in this chat

NEXT PHASE:
- All implementation work will occur in a new chat:
  “Subsystem 2b — Identity Resolution & Cut Logic (Implementation)”

ESCALATION RULE:
If implementation reveals a design defect, ambiguity, or missing requirement:
- STOP implementation
- Return to this chat
- Apply an explicit design amendment
- Only then resume implementation in Chat 2b
```

## Complete fenced payload — Assistant, lines 7324–7359

```
SUBSYSTEM STATUS UPDATE (AUTHORITATIVE)

PROJECT: Aletheia Forensis
SUBSYSTEM: Subsystem 3 — Quality Assessment (PQ / EC)
CHAT ROLE: DESIGN / SPECIFICATION (IN PROGRESS)

CURRENT STATUS:
- Core intent and scope are defined
- Global governance rules (Steps 1–8) are applied
- Quality principles (objective playback quality, Visual > Audio > EC) are locked
- Stop-state algebra, determinism envelope, and evidence snapshot binding apply

WHAT IS COMPLETE:
- Definition of Playback Quality (PQ) as an objective, monotonic measure
- Definition of Evidence Completeness (EC) as a penalty-based confidence measure
- Separation of identity, quality, and duplicate logic
- Non-authoritative metadata explicitly excluded from quality decisions
- Advisory outputs explicitly excluded from affecting PQ / EC

WHAT IS NOT YET COMPLETE:
- Formal enumeration of PQ signal inputs (visual/audio evidence types)
- Exact EC penalty rubric (policy-driven, not hardcoded)
- Deterministic PQ comparison rules (tie, indistinguishable, unknown handling)
- Explicit mapping of quality outcomes to stop-states
- Final QualityObject schema details (fields + invariants)

IMPORTANT NOTE:
This subsystem is NOT design-frozen.
Open design work MUST be completed here before implementation begins.

NEXT STEP:
- Continue design hardening in this chat
- Once design is complete, this chat will be frozen and a new
  implementation chat (“Subsystem 3b”) will be created
```

## Complete fenced payload — Assistant, lines 7376–7410

```
PROJECT: Aletheia Forensis

SUBSYSTEM: Subsystem 3 — Quality Assessment (PQ / EC)
CHAT: Subsystem 3b — Implementation

PHASE:
- DESIGN COMPLETE AND LOCKED
- THIS CHAT IS FOR IMPLEMENTATION ONLY

AUTHORITATIVE REFERENCES:
1. Project Charter (verbatim)
2. Global Governance Addenda (Steps 1–8, LOCKED)
3. Toolchain Manifest (LOCKED)
4. Subsystem 3 Design Spec (final state of Subsystem 3 design chat)

SCOPE OF THIS CHAT:
- Implement Quality Assessment logic as specified
- Implement PQ and EC calculation
- Implement deterministic comparison outcomes
- Implement QualityObject persistence and validation

OUT OF SCOPE:
- Changing quality definitions
- Introducing new quality signals
- Modifying PQ / EC semantics
- Using advisory or metadata-driven signals

RULE:
If implementation reveals a design defect, ambiguity, or missing requirement:
- STOP implementation immediately
- Return to the Subsystem 3 design chat
- Apply an explicit design amendment
- Only then resume work here
```

## Complete fenced payload — Assistant, lines 7459–7511

```
SUBSYSTEM STATUS UPDATE (LOCKED)

PROJECT: Aletheia Forensis
SUBSYSTEM: Subsystem 3 — Quality Assessment (Playback Quality / Evidence Completeness)
CHAT ROLE: DESIGN / SPECIFICATION

PHASE STATUS:
- DESIGN COMPLETE
- CONCEPTUAL SCOPE LOCKED
- GOVERNANCE APPLIED

DESIGN CONFIRMATIONS:
- Quality assessment is strictly downstream of identity resolution
- Quality is objective, explainable, and evidence-based
- Playback Quality (PQ) is monotonic and never downgraded
- Evidence Completeness (EC) is penalty-based and may change as evidence changes
- Visual quality dominates audio quality; metadata is non-authoritative
- Advisory outputs do NOT influence PQ or EC
- Deterministic comparison rules are defined, including:
  - Higher PQ wins
  - EC breaks ties
  - INDISTINGUISHABLE is a valid outcome
- QualityObject schema and invariants are defined
- Stop-state algebra is enforced where applicable
- Evidence snapshot binding enforced (no raw logs as authority)
- Schema compatibility rules enforced
- Determinism envelope acknowledged
- Toolchain Manifest requirement acknowledged
- No open conceptual questions remain for this subsystem

AUTHORITATIVE REFERENCES:
- Project Charter (AUTHORITATIVE – DO NOT MODIFY)
- Global Governance Addenda (Steps 1–8, LOCKED)
- Toolchain Manifest (LOCKED)
- Subsystem 3 design decisions contained in this chat

RULES GOING FORWARD:
- This chat is FROZEN for reference only
- NO implementation work will occur here
- NO design changes are permitted in this chat

NEXT PHASE:
- All implementation work will occur in a new chat:
  “Subsystem 3b — Quality Assessment (PQ / EC) (Implementation)”

ESCALATION RULE:
If implementation reveals a design defect, ambiguity, or missing requirement:
- STOP implementation
- Return to this chat
- Apply an explicit design amendment
- Only then resume implementation in Chat 3b
```

## Complete fenced payload — Assistant, lines 7520–7554

```
PROJECT: Aletheia Forensis

SUBSYSTEM: Subsystem 3 — Quality Assessment (Playback Quality / Evidence Completeness)
CHAT: Subsystem 3b — Implementation

PHASE:
- DESIGN COMPLETE AND LOCKED
- THIS CHAT IS FOR IMPLEMENTATION ONLY

AUTHORITATIVE REFERENCES:
1. Project Charter (verbatim)
2. Global Governance Addenda (Steps 1–8, LOCKED)
3. Toolchain Manifest (LOCKED)
4. Subsystem 3 Design Spec (final state of Subsystem 3 design chat)

SCOPE OF THIS CHAT:
- Implement PQ and EC computation logic
- Implement QualityObject creation and validation
- Implement deterministic comparison outcomes
- Implement persistence and schema enforcement

OUT OF SCOPE:
- Changing quality definitions
- Introducing new quality signals
- Modifying PQ / EC semantics
- Using metadata or advisory data as quality inputs

RULE:
If implementation reveals a design defect, ambiguity, or missing requirement:
- STOP implementation immediately
- Return to the Subsystem 3 design chat
- Apply an explicit design amendment
- Only then resume work here
```

## Complete fenced payload — Assistant, lines 7639–7695

```
SUBSYSTEM STATUS UPDATE (LOCKED)

PROJECT: Aletheia Forensis
SUBSYSTEM: Subsystem 4 — Duplicate & Mislabel Detection
CHAT ROLE: DESIGN / SPECIFICATION

PHASE STATUS:
- DESIGN COMPLETE
- CONCEPTUAL SCOPE LOCKED
- GOVERNANCE APPLIED

DESIGN CONFIRMATIONS:
- Duplicate detection is correctness enforcement, not quality ranking
- Identity resolution is a strict prerequisite for duplicate classification
- Duplicate tiers are defined and evidence-gated:
  - Tier 1: Byte-identical
  - Tier 2: Stream-identical
  - Tier 3: Content-equivalent (same cut, strong evidence)
- Tier 3 classification requires:
  - RESOLVED identity
  - No authoritative conflicts
  - Multiple independent local signals
- UNKNOWN is a first-class outcome when evidence is insufficient
- Mislabel detection is descriptive and non-destructive
- Filenames and folder names are non-authoritative
- Correction plans are deterministic, dry-run only, and approval-gated
- No filesystem mutations occur in this subsystem
- Stop-state algebra is enforced
- Evidence snapshot binding enforced (no raw logs as authority)
- Schema compatibility rules enforced
- Determinism envelope acknowledged
- Toolchain Manifest requirement acknowledged
- No open conceptual questions remain for this subsystem

AUTHORITATIVE REFERENCES:
- Project Charter (AUTHORITATIVE – DO NOT MODIFY)
- Global Governance Addenda (Steps 1–8, LOCKED)
- Toolchain Manifest (LOCKED)
- Subsystem 4 design decisions contained in this chat

RULES GOING FORWARD:
- This chat is FROZEN for reference only
- NO implementation work will occur here
- NO design changes are permitted in this chat

NEXT PHASE:
- All implementation work will occur in a new chat:
  “Subsystem 4b — Duplicate & Mislabel Detection (Implementation)”

ESCALATION RULE:
If implementation reveals a design defect, ambiguity, or missing requirement:
- STOP implementation
- Return to this chat
- Apply an explicit design amendment
- Only then resume implementation in Chat 4b
```

## Complete fenced payload — Assistant, lines 7704–7740

```
PROJECT: Aletheia Forensis

SUBSYSTEM: Subsystem 4 — Duplicate & Mislabel Detection
CHAT: Subsystem 4b — Implementation

PHASE:
- DESIGN COMPLETE AND LOCKED
- THIS CHAT IS FOR IMPLEMENTATION ONLY

AUTHORITATIVE REFERENCES:
1. Project Charter (verbatim)
2. Global Governance Addenda (Steps 1–8, LOCKED)
3. Toolchain Manifest (LOCKED)
4. Subsystem 4 Design Spec (final state of Subsystem 4 design chat)

SCOPE OF THIS CHAT:
- Implement duplicate tier classification logic
- Implement mislabel detection (descriptive only)
- Implement DuplicateObject creation and validation
- Implement dry-run correction plan generation
- Integrate with Safety & Approval subsystem

OUT OF SCOPE:
- Identity resolution
- Quality assessment or ranking
- Filesystem mutation
- Approval execution
- Advisory-driven decisions

RULE:
If implementation reveals a design defect, ambiguity, or missing requirement:
- STOP implementation immediately
- Return to the Subsystem 4 design chat
- Apply an explicit design amendment
- Only then resume work here
```

## Complete fenced payload — Assistant, lines 7979–8013

```
SUBSYSTEM STATUS UPDATE (LOCKED)

PROJECT: Aletheia Forensis
SUBSYSTEM: <SUBSYSTEM NAME>
CHAT ROLE: DESIGN / SPECIFICATION

PHASE STATUS:
- DESIGN COMPLETE
- CONCEPTUAL SCOPE LOCKED
- GOVERNANCE APPLIED

DESIGN STATE:
- All conceptual decisions for this subsystem are complete
- All applicable global governance addenda are in effect
- No open design questions remain in this chat
- This chat now serves as a frozen design reference

RULES GOING FORWARD:
- This chat is FROZEN for reference only
- NO implementation work will occur here
- NO further design changes are permitted in this chat

NEXT PHASE:
- Implementation will occur in a separate chat (“<SUBSYSTEM>b”)
- The implementation chat will establish its own runtime context
  (filesystem state, codebase state, execution goals)

ESCALATION RULE:
If implementation reveals a design defect or ambiguity:
- STOP implementation
- Return to this design chat
- Apply an explicit design amendment
- Only then resume implementation
```

## Complete fenced payload — Assistant, lines 8078–8080

```
SUBSYSTEM: <SUBSYSTEM NAME>
```

## Complete fenced payload — Assistant, lines 8095–8097

```
SUBSYSTEM: Subsystem 4 — Duplicate & Mislabel Detection
```

## Complete fenced payload — Assistant, lines 8100–8102

```
SUBSYSTEM: Subsystem 5 — Safety, Dry-Run & Human Approval System
```

## Complete fenced payload — Assistant, lines 8105–8107

```
SUBSYSTEM: Subsystem 6 — Archive & Catalog Generator
```

## Complete fenced payload — Assistant, lines 8110–8112

```
SUBSYSTEM: Subsystem 7 — Content Filtering & Editing Engine
```

## Complete fenced payload — Assistant, lines 8115–8117

```
SUBSYSTEM: Subsystem 8 — Advisory Intelligence Layer
```

## Complete fenced payload — Assistant, lines 8173–8207

```
SUBSYSTEM STATUS UPDATE (LOCKED)

PROJECT: Aletheia Forensis
SUBSYSTEM: Subsystem 4 — Duplicate & Mislabel Detection
CHAT ROLE: DESIGN / SPECIFICATION

PHASE STATUS:
- DESIGN COMPLETE
- CONCEPTUAL SCOPE LOCKED
- GOVERNANCE APPLIED

DESIGN STATE:
- All conceptual decisions for this subsystem are complete
- All applicable global governance addenda are in effect
- No open design questions remain in this chat
- This chat now serves as a frozen design reference

RULES GOING FORWARD:
- This chat is FROZEN for reference only
- NO implementation work will occur here
- NO further design changes are permitted in this chat

NEXT PHASE:
- Implementation will occur in a separate chat (“Subsystem 4b”)
- The implementation chat will establish its own runtime context
  (filesystem state, codebase state, execution goals)

ESCALATION RULE:
If implementation reveals a design defect or ambiguity:
- STOP implementation
- Return to this design chat
- Apply an explicit design amendment
- Only then resume implementation
```

## Complete fenced payload — Assistant, lines 8210–8244

```
SUBSYSTEM STATUS UPDATE (LOCKED)

PROJECT: Aletheia Forensis
SUBSYSTEM: Subsystem 5 — Safety, Dry-Run & Human Approval System
CHAT ROLE: DESIGN / SPECIFICATION

PHASE STATUS:
- DESIGN COMPLETE
- CONCEPTUAL SCOPE LOCKED
- GOVERNANCE APPLIED

DESIGN STATE:
- All conceptual decisions for this subsystem are complete
- All applicable global governance addenda are in effect
- No open design questions remain in this chat
- This chat now serves as a frozen design reference

RULES GOING FORWARD:
- This chat is FROZEN for reference only
- NO implementation work will occur here
- NO further design changes are permitted in this chat

NEXT PHASE:
- Implementation will occur in a separate chat (“Subsystem 5b”)
- The implementation chat will establish its own runtime context
  (filesystem state, codebase state, execution goals)

ESCALATION RULE:
If implementation reveals a design defect or ambiguity:
- STOP implementation
- Return to this design chat
- Apply an explicit design amendment
- Only then resume implementation
```

## Complete fenced payload — Assistant, lines 8247–8281

```
SUBSYSTEM STATUS UPDATE (LOCKED)

PROJECT: Aletheia Forensis
SUBSYSTEM: Subsystem 6 — Archive & Catalog Generator
CHAT ROLE: DESIGN / SPECIFICATION

PHASE STATUS:
- DESIGN COMPLETE
- CONCEPTUAL SCOPE LOCKED
- GOVERNANCE APPLIED

DESIGN STATE:
- All conceptual decisions for this subsystem are complete
- All applicable global governance addenda are in effect
- No open design questions remain in this chat
- This chat now serves as a frozen design reference

RULES GOING FORWARD:
- This chat is FROZEN for reference only
- NO implementation work will occur here
- NO further design changes are permitted in this chat

NEXT PHASE:
- Implementation will occur in a separate chat (“Subsystem 6b”)
- The implementation chat will establish its own runtime context
  (filesystem state, codebase state, execution goals)

ESCALATION RULE:
If implementation reveals a design defect or ambiguity:
- STOP implementation
- Return to this design chat
- Apply an explicit design amendment
- Only then resume implementation
```

## Complete fenced payload — Assistant, lines 8284–8318

```
SUBSYSTEM STATUS UPDATE (LOCKED)

PROJECT: Aletheia Forensis
SUBSYSTEM: Subsystem 7 — Content Filtering & Editing Engine
CHAT ROLE: DESIGN / SPECIFICATION

PHASE STATUS:
- DESIGN COMPLETE
- CONCEPTUAL SCOPE LOCKED
- GOVERNANCE APPLIED

DESIGN STATE:
- All conceptual decisions for this subsystem are complete
- All applicable global governance addenda are in effect
- No open design questions remain in this chat
- This chat now serves as a frozen design reference

RULES GOING FORWARD:
- This chat is FROZEN for reference only
- NO implementation work will occur here
- NO further design changes are permitted in this chat

NEXT PHASE:
- Implementation will occur in a separate chat (“Subsystem 7b”)
- The implementation chat will establish its own runtime context
  (filesystem state, codebase state, execution goals)

ESCALATION RULE:
If implementation reveals a design defect or ambiguity:
- STOP implementation
- Return to this design chat
- Apply an explicit design amendment
- Only then resume implementation
```

## Complete fenced payload — Assistant, lines 8321–8355

```
SUBSYSTEM STATUS UPDATE (LOCKED)

PROJECT: Aletheia Forensis
SUBSYSTEM: Subsystem 8 — Advisory Intelligence Layer
CHAT ROLE: DESIGN / SPECIFICATION

PHASE STATUS:
- DESIGN COMPLETE
- CONCEPTUAL SCOPE LOCKED
- GOVERNANCE APPLIED

DESIGN STATE:
- All conceptual decisions for this subsystem are complete
- All applicable global governance addenda are in effect
- No open design questions remain in this chat
- This chat now serves as a frozen design reference

RULES GOING FORWARD:
- This chat is FROZEN for reference only
- NO implementation work will occur here
- NO further design changes are permitted in this chat

NEXT PHASE:
- Implementation will occur in a separate chat (“Subsystem 8b”)
- The implementation chat will establish its own runtime context
  (filesystem state, codebase state, execution goals)

ESCALATION RULE:
If implementation reveals a design defect or ambiguity:
- STOP implementation
- Return to this design chat
- Apply an explicit design amendment
- Only then resume implementation
```

## Complete fenced payload — Assistant, lines 8382–8464

```
PROJECT: Aletheia Forensis
CHAT ROLE: PROJECT INDEX / GOVERNANCE (CONTINUATION)

STATUS:
- ALL subsystems (1–8) are 100% COMPLETE conceptually
- NO remaining design work exists at the project level
- ALL global governance rules are finalized and LOCKED
- This chat exists only to coordinate handoff and implementation workflow

AUTHORITATIVE DOCUMENT:
- Project Charter (AUTHORITATIVE – DO NOT MODIFY)

PROJECT CHARTER SUMMARY:
Aletheia Forensis defines and enforces truth, quality, and correctness
for a personal movie library. The system analyzes, explains, and proposes —
it never silently acts. When unsure, the system MUST stop.

GLOBAL GOVERNANCE (ALL LOCKED AND APPLIED):
- Determinism (same inputs → same outputs)
- Evidence over assumption
- Safety by design
- Human authority
- Silence/refusal preferable to being wrong
- No raw logs as authority
- Schema compatibility & version enforcement
- Stop-state algebra is authoritative and exclusive
- Evidence snapshot binding required for all persisted artifacts
- Approval invalidation on evidence or policy change
- Advisory outputs are strictly non-authoritative
- Determinism envelope explicitly defined
- Authoritative vs descriptive data boundary enforced
- Toolchain Manifest required for all runs producing artifacts

TOOLCHAIN MANIFEST (LOCKED):
Each run/session producing persisted artifacts MUST record:
- toolchain_manifest_id
- created_utc
- platform_fingerprint (OS / kernel / arch)
- tools[] {name, version_string, binary_hash, config_hash (if any)}
- policy_snapshot_id

All persisted artifacts MUST reference toolchain_manifest_id.
Missing manifest → hard fail.

SUBSYSTEM STATE:
- Subsystem 1 — Evidence & Fingerprinting Engine: DESIGN COMPLETE, FROZEN
- Subsystem 2 — Identity Resolution & Cut Logic: DESIGN COMPLETE, FROZEN
- Subsystem 3 — Quality Assessment (PQ / EC): DESIGN COMPLETE, FROZEN
- Subsystem 4 — Duplicate & Mislabel Detection: DESIGN COMPLETE, FROZEN
- Subsystem 5 — Safety, Dry-Run & Human Approval: DESIGN COMPLETE, FROZEN
- Subsystem 6 — Archive & Catalog Generator: DESIGN COMPLETE, FROZEN
- Subsystem 7 — Content Filtering & Editing Engine: DESIGN COMPLETE, FROZEN
- Subsystem 8 — Advisory Intelligence Layer: DESIGN COMPLETE, FROZEN

All design chats contain a final:
“SUBSYSTEM STATUS UPDATE (LOCKED)” message and are frozen for reference only.

IMPLEMENTATION WORKFLOW (MANDATORY):
- ALL implementation occurs in new “b” chats (e.g., Subsystem 1b, 2b, etc.)
- “b” chats MUST start with fresh runtime context:
  - current repository tree
  - current code state
  - immediate implementation goal
- NO design changes are permitted in “b” chats
- If implementation reveals a design defect:
  - STOP
  - return to the frozen design chat
  - apply an explicit design amendment
  - then resume implementation

SCOPE OF THIS CHAT (PROJECT b):
- Coordinate subsystem handoffs
- Maintain project-wide governance reference
- Answer “where do I work next?”
- NO subsystem design
- NO code implementation
- NO reopening locked decisions

RULE:
If a question can be answered by a frozen design chat,
this chat MUST defer to that chat.
```

## Complete fenced payload — Assistant, lines 8876–8878

```bash
tree -a -L 5 /home/deck/ai-computer-diagnostician/aletheia-forensis/
```

## Complete fenced payload — Assistant, lines 8885–8889

```bash
sudo pacman -S tree        # SteamOS / Arch
# or
sudo apt install tree     # Debian/Ubuntu
```

## Complete fenced payload — Assistant, lines 8925–8932

```
SESSION STATUS: UNSTABLE — FROZEN

This chat encountered context instability during final full-file replacement.
Design is complete.
Implementation state must be reconstructed in 9o from the repository.
No further work will occur in this chat.
```

## Complete fenced payload — Assistant, lines 9104–9106

```
Ctrl + Shift + R
```

## Complete fenced payload — Assistant, lines 9118–9120

   ```
   F12
   ```

## Complete fenced payload — Assistant, lines 9249–9276

```
PROJECT: Aletheia Forensis

SUBSYSTEM: 9 — <exact subsystem name>

PHASE: IMPLEMENTATION CONTINUATION (RECOVERY)

CONTEXT:
- Subsystem design is complete and locked.
- Previous chat (9n) became UI-unstable.
- We are resuming implementation from disk state only.

REPOSITORY TREE:
<paste output of tree command>

FILE CURRENT STATE:
<paste full file from disk>

GOAL:
Add structured logging to full media_library ingestion pipeline.
Logging must:
- Be deterministic
- Not affect functional output
- Respect governance rules
- Be safe for large directories

Proceed with analysis and modification plan.
```