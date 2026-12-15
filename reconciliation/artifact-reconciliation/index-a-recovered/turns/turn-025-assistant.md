## Assistant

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

