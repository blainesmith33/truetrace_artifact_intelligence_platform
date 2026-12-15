# Original safety, archive, editing and advisory hardening contracts

Historical source recovery, 2026-12-15. Raw: `TrueTrace/Aletheia Forensis a_ The Reel Forensics Engine – Project Index_69754787-22fc-832d-b396-4abcd6a4e247.raw.json` (blob `42416e647197c5f17635509ce4c0b38bc9ec2f6d`); Markdown blob `4b82099c28c9902c134f422a519765d3476cb09f`. Historical evidence only, not new authorization or runtime certification.

## Source assistant message `03e797a4-ca79-4c24-b326-ef6070d51ab3`

Proceeding to **Step 7**.

Below is the **LOCKED, forensic-grade hardening specification** for **Subsystem 5: Safety, Dry-Run & Human Approval System**. This subsystem is the *governor* of the entire project. Nothing else is allowed to mutate reality without passing through it.

---

# 🔒 STEP 7 — SUBSYSTEM 5: SAFETY, DRY-RUN & HUMAN APPROVAL SYSTEM  
**(AUTHORITATIVE – DO NOT MODIFY)**

## PURPOSE

Subsystem 5 enforces **absolute safety, determinism, reversibility, and human authority** across Aletheia Forensis.

It answers only:

> “What actions are proposed, based on what evidence, under which policy — and has a human explicitly approved them?”

This subsystem does **not** analyze media, resolve identity, assess quality, or detect duplicates.  
It governs how *conclusions* are allowed to become *actions*.

---

## CORE PRINCIPLES (NON-NEGOTIABLE)

1. **Read-only by default**
2. **No dry-run → no approval**
3. **No approval → no action**
4. **Approval is plan-specific**
5. **Any evidence or policy change invalidates approval**
6. **All actions must be reversible or abortable**
7. **Silence/refusal is preferable to being wrong**

---

## INPUTS (STRICT)

- CorrectionPlan v1.0 (from Subsystem 4, or future subsystems)
- IdentityObject v1.0
- QualityObject v1.0 (if plan depends on quality)
- DuplicateObject v1.0 (if applicable)
- EvidenceObject IDs referenced by the plan
- PolicySnapshot v1.0

If **any** input is in a HALT_* state, the plan is **rejected immediately**.

---

## OUTPUTS (STRICT)

- **ApprovedActionPlan v1.0** (still inert unless executed)
- **ApprovalRecord v1.0**
- **RejectionRecord v1.0**
- Deterministic audit logs

Subsystem 5 does **not** execute actions by default. Execution is optional and future-gated.

---

## ACTION LIFECYCLE (MANDATORY PIPELINE)

### 1️⃣ Analysis (Upstream Only)
- Subsystems 1–4 analyze and emit conclusions
- **No mutation allowed**

---

### 2️⃣ Proposal (Structured Plan)

Upstream subsystem proposes a **CorrectionPlan v1.0**:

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

Plans are **purely descriptive** and **non-executing**.

---

### 3️⃣ Dry-Run (Exact Simulation)

Subsystem 5 must:

- simulate *exactly* what would change
- list all affected paths/objects
- detect cascading effects
- verify reversibility
- verify no scope expansion

If simulation is incomplete or ambiguous → **plan rejected**.

---

### 4️⃣ Human Approval (Explicit & Ritualized)

Approval must be:

- intentional
- specific
- unambiguous
- recorded

#### APPROVALRECORD v1.0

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

**Rules:**
- Approval applies to **one plan only**
- Approval does **not** carry forward
- Approval is invalidated if:
  - any EvidenceObject changes
  - policy_snapshot_id changes
  - plan serialization changes

---

### 5️⃣ Execution (OPTIONAL / FUTURE)

Execution (if enabled in the future):

- must match dry-run exactly
- must re-validate approval
- must be abortable mid-operation
- must log every mutation

Execution is **never implicit**.

---

## REJECTION & FAILURE HANDLING

Subsystem 5 must emit a **RejectionRecord** when:

- plan lacks sufficient evidence
- plan depends on unresolved or conflicting identity
- reversibility is unclear
- approval is missing or ambiguous
- evidence or policy mismatch detected

Rejections are **final until new analysis occurs**.

---

## REVERSIBILITY RULES (STRICT)

An action is reversible if:

- original files remain intact, OR
- exact rollback steps are defined and validated

Irreversible actions require:
- explicit labeling
- heightened approval
- archival/backup alternatives

If reversibility cannot be guaranteed → **action forbidden**.

---

## AUDIT & FORENSIC TRACEABILITY

Every proposal, approval, rejection, and (future) execution must record:

- plan_id + plan_hash
- all referenced object IDs
- policy_snapshot_id
- stop-state at time of decision
- timestamps
- human actor identifiers

Audit logs must be:
- append-only
- deterministic
- human-readable

No silent actions.  
No silent failures.

---

## FORBIDDEN BEHAVIOR (NON-GOALS)

Subsystem 5 MUST NOT:

- infer correctness
- “auto-approve”
- batch-approve without review
- allow implicit consent
- allow approvals to survive evidence changes
- permit destructive actions without explicit consent

---

## DEFINITION OF DONE (v1.0)

Subsystem 5 is locked when:

- No action can occur without dry-run + approval
- Reversibility is enforced by design
- Approvals are strictly bounded
- Evidence or policy drift invalidates approval
- Audit trail is complete and deterministic

---

## NEXT STEP

**Step 8: Harden Subsystem 6 — Archive & Catalog Generator**

This will lock:
- canonical archive object model
- naming determinism
- unresolved item handling
- evidence traceability in outputs

When ready, say:

**“Proceed to Step 8.”**

At this point, your project has reached **full safety parity** with the AI Diagnostician philosophy.

---

## Source assistant message `90db069e-2af3-44c4-a660-3702cd926ff3`

Proceeding to **Step 8**.

Below is the **LOCKED, forensic-grade hardening specification** for **Subsystem 6: Archive & Catalog Generator**. This subsystem produces the *final authoritative human-facing outputs* while preserving full traceability back to evidence and decisions. It is intentionally downstream-only and non-analytical.

---

# 🔒 STEP 8 — SUBSYSTEM 6: ARCHIVE & CATALOG GENERATOR  
**(AUTHORITATIVE – DO NOT MODIFY)**

## PURPOSE

Subsystem 6 produces the **canonical movie archive and catalog outputs** after truth, correctness, and quality have been established.

It answers only:

> “Given everything we know, what is the authoritative archive, and how should it be presented to humans?”

This subsystem **does not analyze media**, **does not decide identity**, **does not assess quality**, and **does not approve or execute actions**.

---

## INPUTS (STRICT)

- IdentityObject v1.0  
- QualityObject v1.0 (when available)  
- DuplicateObject v1.0 (when available)  
- EvidenceObject IDs (for traceability only)  
- PolicySnapshot v1.0  

If IdentityObject is not in `RESOLVED` state, the item is **excluded from the canonical archive** and routed to the unresolved list.

---

## OUTPUTS (STRICT)

- **ArchiveEntry v1.0** (one per resolved identity)
- **UnresolvedItemEntry v1.0**
- **NamingProposal v1.0 (DRY-RUN ONLY)**
- Human-consumable catalog exports (read-only representations)

No renames. No filesystem actions.

---

## ARCHIVEENTRY v1.0 (CANONICAL OUTPUT)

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

---

## UNRESOLVEDITEMENTRY v1.0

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

Unresolved items are **first-class outputs**, not errors.

---

## NAMING CONVENTION (FROZEN)

### AUTHORITATIVE CANONICAL FORMAT

```
Title (Year) [Cut]
```

Examples:
- `Blade Runner (1982) [Theatrical]`
- `Blade Runner (1982) [Final Cut]`
- `Aliens (1986) [Special Edition]`

### OPTIONAL DESCRIPTORS (NON-AUTHORITATIVE)

May be appended for human readability only:

- resolution
- HDR flag
- audio layout
- source notes

Example:
```
Blade Runner (1982) [Final Cut] — 2160p HDR10 Atmos
```

**These descriptors MUST NEVER be used as evidence or decision inputs.**

---

## FORBIDDEN NAMING ELEMENTS

The following must **never** appear in canonical names:

- release group tags
- codec names
- bitrate claims
- subjective qualifiers (“best”, “ultimate”, “remastered”)
- metadata-only assertions

---

## NAMING DETERMINISM RULES

- Same identity ⇒ same canonical name
- Naming output must be reproducible
- Any naming change requires:
  - new NamingProposal v1.0
  - dry-run
  - explicit approval via Subsystem 5

---

## SELECTION OF CANONICAL FILES

When multiple files share the same resolved identity:

1. Prefer file with highest PQ
2. If PQ tied, prefer higher EC
3. If still tied:
   - mark as INDISTINGUISHABLE
   - multiple canonical files allowed
4. Redundant files are marked, not deleted

No file is ever silently excluded.

---

## TRACEABILITY REQUIREMENTS (FORENSIC-GRADE)

Every ArchiveEntry must provide a **complete audit chain**:

- IdentityObject ID
- QualityObject IDs
- DuplicateObject IDs
- EvidenceObject IDs
- PolicySnapshot ID

A human reviewer must be able to traverse:
```
ArchiveEntry → Identity → Evidence
ArchiveEntry → Quality → Evidence
ArchiveEntry → Dedupe → Evidence
```

Without ambiguity.

---

## FORBIDDEN BEHAVIOR (NON-GOALS)

Subsystem 6 MUST NOT:

- guess names
- hide unresolved items
- auto-rename files
- use naming as evidence
- suppress ambiguity for cleanliness

---

## DEFINITION OF DONE (v1.0)

Subsystem 6 is locked when:

- Canonical archive can be generated deterministically
- Unresolved items are explicitly listed
- Naming conventions are frozen and reproducible
- Every entry is fully traceable to evidence
- Outputs are trusted references, not guesses

---

## WHAT REMAINS

At this point, the **core project loop is fully hardened**:

1. Evidence extraction (Subsystem 1)  
2. Identity resolution (Subsystem 2)  
3. Quality assessment (Subsystem 3)  
4. Duplicate detection (Subsystem 4)  
5. Safety & approval (Subsystem 5)  
6. Archive & catalog (Subsystem 6)

Remaining optional/future hardening steps:

- **Subsystem 7: Content Filtering & Editing** (downstream-only)
- **Subsystem 8: Advisory Intelligence Layer (RAG / LoRA)** (strictly non-authoritative)

If you want to continue linearly, the next step is:

**Step 9: Harden Subsystem 7 — Content Filtering & Editing Engine**

Say **“Proceed to Step 9.”**

---

## Source assistant message `c05e6b87-8be3-4205-bff2-fc02a104db25`

Proceeding to **Step 9**.

Below is the **LOCKED, forensic-grade hardening specification** for **Subsystem 7: Content Filtering & Editing Engine**. This subsystem is strictly downstream, safety-gated, and incapable of contaminating truth, identity, or quality.

---

# 🔒 STEP 9 — SUBSYSTEM 7: CONTENT FILTERING & EDITING ENGINE  
**(AUTHORITATIVE – DO NOT MODIFY)**

## PURPOSE

Subsystem 7 enables **optional, human-directed content filtering and editing** for viewing profiles while preserving the integrity of originals and upstream conclusions.

It answers only:

> “What edits are proposed, where do they apply, why, and how safely can they be enacted?”

This subsystem **never alters** identity resolution, quality assessment, duplication logic, or archival truth.

---

## POSITION IN PIPELINE (STRICT)

Subsystem 7 operates **only after**:

- IdentityObject is `RESOLVED`
- QualityObject exists (recommended, not mandatory)
- Safety subsystem (Subsystem 5) approves any execution

It is **downstream-only** and **non-authoritative**.

---

## MODES OF OPERATION

### Mode A — Non-Destructive Playback Filtering (Preferred)

Applies edits at playback time without altering files.

Allowed actions:
- skip time ranges
- mute time ranges
- blur/mask time ranges

Implementation examples:
- EDL files
- player scripting hooks
- filter pipelines

No file mutation occurs.

---

### Mode B — Permanent Edited Outputs (Optional, Gated)

Creates **new output files** derived from originals.

Rules:
- Originals are never overwritten
- A full dry-run plan is mandatory
- Explicit human approval required
- Output files are new identities marked as *Edited Variants*

---

## INPUTS (STRICT)

- IdentityObject v1.0 (`RESOLVED` only)
- EvidenceObjects v1.0 (timestamps, runtime, structure)
- PolicySnapshot v1.0
- Optional AdvisoryPackets (tag suggestions only)

If Identity is not RESOLVED → Subsystem 7 MUST NOT operate.

---

## OUTPUTS (STRICT)

- **EditTimeline v1.0** (authoritative for playback filtering)
- **EditedOutputPlan v1.0** (dry-run only)
- Optional Edited Media Files (only after approval)

No implicit execution.

---

## EDITTIMELINE v1.0 (CANONICAL)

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

EditTimelines are:
- deterministic
- reversible
- composable
- evidence-cited

---

## EDIT SOURCE AUTHORITY HIERARCHY

1. **Manual tagging** (highest authority)
2. **Semi-automatic tagging** (subtitles, cue words)
3. **ML-assisted tagging** (future, advisory only)

Lower-authority sources:
- must declare uncertainty
- must never auto-execute
- must be reviewable event-by-event

---

## EDITEDOUTPUTPLAN v1.0 (DRY-RUN ONLY)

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

Execution requires Subsystem 5 approval.

---

## SAFETY RULES (NON-NEGOTIABLE)

- No destructive overwrite of originals
- No edits without a dry-run plan
- No permanent outputs without explicit approval
- Any ambiguous or low-confidence edit must be flagged
- All edits must be explainable with timestamps

---

## IDENTITY & QUALITY INTEGRITY

- Edited outputs:
  - inherit base identity
  - are labeled as *Edited Variant*
  - never replace originals
- Edited outputs do NOT participate in:
  - deduplication
  - quality ranking
  - canonical archive selection

They exist solely for viewing convenience.

---

## STOP-STATE INTERACTION

- Identity CONFLICT / UNKNOWN ⇒ Subsystem 7 forbidden
- Evidence gaps ⇒ EditTimeline may be PARTIAL and flagged
- Advisory-only suggestions ⇒ confidence < 1.0 and human review required

---

## AUDIT & TRACEABILITY REQUIREMENTS

Every EditTimeline and EditedOutputPlan must record:

- IdentityObject ID
- EvidenceObject IDs
- AdvisoryPacket IDs (if used)
- PolicySnapshot ID
- Human approvals (if executed)

No silent edits.

---

## FORBIDDEN BEHAVIOR (NON-GOALS)

Subsystem 7 MUST NOT:

- infer identity
- assess quality
- deduce duplicates
- auto-generate edits without review
- execute edits without approval
- contaminate upstream truth

---

## DEFINITION OF DONE (v1.0)

Subsystem 7 is locked when:

- Edits are representable as deterministic timelines
- Playback filtering works without mutation
- Permanent edits are gated and reversible
- Edited outputs are clearly segregated
- No upstream subsystem is affected

---

## FINAL STEP

**Step 10: Harden Subsystem 8 — Advisory Intelligence Layer (RAG / LoRA)**

This will formally box intelligence assistance so it can *help* without ever *deciding*.

Say **“Proceed to Step 10.”**

---

## Source assistant message `657976d8-f085-4707-a521-47e3d54efd24`

Proceeding to **Step 10**.

Below is the **LOCKED, forensic-grade hardening specification** for **Subsystem 8: Advisory Intelligence Layer (RAG / LoRA)**. This subsystem is explicitly boxed so it can *assist cognition* without ever contaminating truth, authority, or determinism. It is intentionally weaker than every other subsystem.

---

# 🔒 STEP 10 — SUBSYSTEM 8: ADVISORY INTELLIGENCE LAYER (RAG / LoRA)  
**(AUTHORITATIVE – DO NOT MODIFY)**

## PURPOSE

Subsystem 8 provides **non-authoritative cognitive assistance** to humans reviewing Aletheia Forensis outputs.

It exists to:

- retrieve relevant supporting information (RAG),
- recall prior project artifacts, reports, and decisions,
- suggest hypotheses or alternative explanations,
- suggest next evidence to collect,
- draft human-readable explanations **derived strictly from authoritative upstream outputs**.

It answers only:

> “What information or hypotheses *might* help a human reviewer understand or investigate further?”

It **never answers what is true**.

---

## ABSOLUTE AUTHORITY BOUNDARY (NON-NEGOTIABLE)

Subsystem 8 is **STRICTLY ADVISORY**.

It MUST NEVER:

- establish truth,
- override local evidence,
- decide identity, duplication, or quality,
- rank versions,
- resolve ambiguity or conflict,
- execute actions,
- produce outputs that downstream subsystems can treat as authoritative,
- bypass Subsystem 5 (Safety & Human Approval).

If Subsystem 8 is removed entirely, **all other subsystems must still function identically**.

---

## POSITION IN SYSTEM ARCHITECTURE

Subsystem 8 operates:

- **after** authoritative analysis, or
- **alongside** it for human review,

but **never upstream** of:

- Evidence extraction (Subsystem 1)
- Identity resolution (Subsystem 2)
- Quality assessment (Subsystem 3)
- Duplicate detection (Subsystem 4)
- Safety & approval (Subsystem 5)
- Archive generation (Subsystem 6)

It cannot block, force, or advance the pipeline.

---

## INPUTS (STRICT)

- IdentityObject v1.0 (any state)
- QualityObject v1.0 (if available)
- DuplicateObject v1.0 (if available)
- EvidenceObject IDs (read-only references)
- ArchiveEntry / UnresolvedItemEntry
- PolicySnapshot v1.0
- Cached Advisory Retrieval Sets (if reused)

Subsystem 8 **never consumes raw files directly**.

---

## OUTPUTS (STRICT)

- **AdvisoryPacket v1.0** (the only allowed output type)

No free-text conclusions.  
No implicit recommendations.  
No unstructured claims.

---

## ADVISORYPACKET v1.0 (CANONICAL OUTPUT)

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

Every AdvisoryPacket must be safe to ignore.

---

## RAG (RETRIEVAL-AUGMENTED GENERATION) RULES

### ALLOWED USES

RAG may be used for:

- descriptive catalog enrichment (cast, crew, synopsis, genres),
- advisory disambiguation support (similar titles, same-year collisions),
- listing known cuts / editions (non-binding),
- recalling prior QC decisions or user notes,
- explaining *why* the system stopped or flagged ambiguity.

### FORBIDDEN USES

RAG MUST NOT be used for:

- deciding identity,
- confirming or denying duplicates,
- ranking quality,
- resolving conflicts,
- filling evidence gaps silently.

Online information is **never authoritative**.

---

## RETRIEVAL CACHING & REPRODUCIBILITY

All RAG retrievals must be:

- cached,
- content-addressed,
- timestamped,
- reproducible.

Each retrieval set must record:
- source identifiers,
- retrieval time,
- excerpt hashes,
- relevance rationale.

If the retrieval set changes, the AdvisoryPacket must change.

---

## LoRA / FINE-TUNING (OPTIONAL, FUTURE)

### PERMITTED GOALS

LoRA or fine-tuning may be used **only** to improve:

- quality of explanations,
- consistency of report phrasing,
- robustness of subtitle/ASR tagging (for Subsystem 7 suggestions),
- recall of prior project artifacts.

### STRICT PROHIBITIONS

LoRA MUST NOT be used to:

- decide identity,
- classify duplicates,
- score quality,
- guess facts,
- replace deterministic logic.

### TRAINING DATA POLICY

- Only explicitly approved data may be used
- Training datasets must be versioned
- Model weights must be hash-pinned
- Advisory outputs must record model hash

---

## CONFLICT HANDLING (MANDATORY)

If an AdvisoryPacket hypothesis conflicts with authoritative evidence:

- `conflicts_with_authoritative = true`
- the conflict must be explicitly labeled
- advisory output must defer and stop

Advisory intelligence is **never allowed to “push through” conflict**.

---

## SAFETY & INERTNESS GUARANTEES

- AdvisoryPackets are inert by default
- No downstream subsystem may depend on them
- Subsystem 5 approval is required for *any* action influenced by advisory output
- Removing Subsystem 8 must not change system behavior

---

## AUDIT & TRACEABILITY REQUIREMENTS

Every AdvisoryPacket must record:

- referenced IdentityObject / QualityObject IDs
- retrieval_set_id (if applicable)
- policy_snapshot_id
- model hash (if ML-generated)
- explicit non-authoritative disclaimer

Humans must always be able to distinguish:
**what the system knows** vs **what it suggests**.

---

## FORBIDDEN BEHAVIOR (NON-GOALS)

Subsystem 8 MUST NOT:

- silently enrich data,
- silently resolve ambiguity,
- suppress conflicts,
- emit conclusions without citations,
- behave differently across runs with same inputs,
- become required for correctness.

---

## DEFINITION OF DONE (v1.0)

Subsystem 8 is locked when:

- All outputs are AdvisoryPackets
- RAG is cached and reproducible
- LoRA (if used) is boxed and auditable
- Conflicts are always deferred
- Removing the subsystem changes nothing upstream

---

# ✅ PROJECT STATUS

At this point:

- All **8 subsystems** are formally hardened
- Cross-subsystem contracts are frozen
- Conflict semantics are deterministic
- Safety and human authority are absolute
- Advisory intelligence is boxed and inert
- The system meets **forensic-grade traceability** standards
- The design is fully aligned with **AI Diagnostician–level safety and rigor**

---

## NEXT PHASE (WHEN YOU’RE READY)

The next logical phase is **implementation mapping**, not design:

- what code modules map to each subsystem,
- what schemas live where,
- what order to implement extractors,
- what minimal “walking skeleton” looks like.

If you want, the next step can be:

**“Produce an implementation roadmap aligned to this hardened spec.”**

Or, if you prefer, we can **re-audit the entire design for gaps or contradictions** before implementation.

You are now in the “build, not debate” phase.
