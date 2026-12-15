# Historical EditTimeline and EditedOutputPlan schema sketches, quality constraint

Historical source recovery, 2026-12-15. Raw: `TrueTrace/11a. Content Filtering & Editing_69750828-4ed8-832a-83fe-c347777e6032.raw.json` (blob `931f25c545cf485997fd79c1d1846117a11bbf38`); Markdown blob `31e6f52b2b0706d198a33950dbc5e8fd892321da`. Historical evidence only, not new authorization or runtime certification.

## Source user message `35662f50-0f86-493a-86a0-1baf31aee1f7`

Subsystem 7 Patch (Content Filtering & Editing)
Add: EditTimeline v1.0 and EditedOutputPlan v1.0 Schemas

Lock timeline event fields, evidence IDs, confidence, and source.

Add: Edited Output Segregation Rule

Edited files:

never replace originals

never join canonical archive

never enter dedupe/quality loops

Add: Advisory Suggestions Must Stay Advisory

If using Subsystem 8 suggestions, they must remain flagged and require review.

---

## Source assistant message `4ed5c3ea-30c7-4f14-8582-e8f1a440ac54`

Below is a **clean, lockable Subsystem 7 Patch** that integrates precisely with your charter and with Subsystems 5 (Safety & Approval) and 8 (Advisory Intelligence), without leaking authority or polluting truth/quality loops.

This is written to be **copy/paste canonical**, not commentary.

---

## Subsystem 7 Patch  
### Content Filtering & Editing Engine

### Add: **EditTimeline v1.0 (LOCKED SCHEMA)**

The **EditTimeline** is the authoritative, deterministic representation of *what would be altered during playback*.

It is **not executable** by itself.

```json
EditTimeline_v1_0 {
  timeline_id: UUID,
  source_identity_id: UUID,              // canonical movie identity
  source_file_id: UUID,                  // original file (read-only)
  policy_snapshot_id: HASH,               // content policy in force
  generated_at: ISO8601,

  events: [
    {
      event_id: UUID,
      start_time_ms: INT,
      end_time_ms: INT,

      action: ENUM { SKIP, MUTE, BLUR },

      reason: STRING,                     // human-readable justification
      confidence: FLOAT [0.0–1.0],

      evidence_ids: [UUID],               // REQUIRED
      source: ENUM {
        MANUAL,
        SUBTITLE_HEURISTIC,
        AUDIO_HEURISTIC,
        ML_SUGGESTION,
        ADVISORY_SUBSYSTEM_8
      },

      advisory_flag: BOOLEAN              // true if not locally authoritative
    }
  ],

  unresolved_events: [event_id],          // must be surfaced to human
  notes: STRING
}
```

**Hard Rules**

- Every event **must cite evidence_ids**.
- `confidence` is mandatory and non-decorative.
- `source = ADVISORY_SUBSYSTEM_8` **always sets `advisory_flag = true`**.
- No silent timeline mutation after approval.

---

### Add: **EditedOutputPlan v1.0 (LOCKED SCHEMA)**

The **EditedOutputPlan** represents a *dry-run permanent edit proposal*.  
It is never executed automatically.

```json
EditedOutputPlan_v1_0 {
  plan_id: UUID,
  source_identity_id: UUID,
  source_file_id: UUID,
  derived_from_timeline_id: UUID,

  output_file_spec: {
    container: STRING,
    video_codec: STRING,
    audio_codec: STRING,
    subtitle_handling: ENUM { COPY, STRIP, MODIFY }
  },

  edit_operations: [
    {
      operation_id: UUID,
      start_time_ms: INT,
      end_time_ms: INT,
      action: ENUM { CUT, MUTE, BLUR },
      justification: STRING,
      evidence_ids: [UUID]
    }
  ],

  expected_runtime_ms: INT,
  checksum_plan: HASH,                    // expected output hash if executed

  safety_assertions: {
    original_preserved: TRUE,
    reversible: TRUE,
    destructive: FALSE
  },

  advisory_dependencies: [UUID],           // references to advisory suggestions
  requires_human_approval: TRUE
}
```

---

### Add: **Edited Output Segregation Rule (NON-NEGOTIABLE)**

Edited outputs **MUST** obey all of the following:

- **Never replace original files**
- **Never enter canonical archive**
- **Never participate in:**
  - identity resolution
  - duplicate detection
  - quality assessment
  - ranking
- Must be stored in a **separate, explicitly labeled namespace**
- Must always retain a pointer to:
  - source file
  - source identity
  - originating EditedOutputPlan

Violation of segregation is a **hard system error**.

---

### Add: **Advisory Containment Rule (Subsystem 8 Interaction)**

When Subsystem 8 (Advisory Intelligence) contributes to Subsystem 7:

- Suggestions are **non-authoritative**
- They must:
  - be explicitly labeled as advisory
  - appear as `source = ADVISORY_SUBSYSTEM_8`
  - require human review
- Advisory input **cannot**:
  - auto-generate edit events
  - auto-increase confidence
  - bypass Safety, Dry-Run, or Approval systems

If advisory suggestions conflict with local evidence:

- Local evidence wins
- Advisory output is logged and halted

---

### Safety & Approval Binding (Implicit but Enforced)

- **EditTimeline** creation is allowed without approval.
- **EditedOutputPlan** creation requires:
  - successful dry-run validation
  - binding to Subsystem 5 ApprovalRecord
- Execution is **optional, future, and gated**.

---

### Resulting Guarantees

This patch ensures:

- Content editing is **downstream-only**
- Truth, identity, and quality remain untouchable
- Advisory intelligence cannot “creep” into authority
- All edits are explainable, auditable, reversible
- No family-safe convenience can corrupt forensic truth

---

If you want, the **next logical hardening step** is:

- Explicit **cross-subsystem invariants** (what Subsystem 7 is forbidden to read/write from others), or
- A **human review UX contract** (what must be shown before approval is allowed)

When you’re ready, say which direction you want to go.

---

## Source user message `9d19ae03-7597-4981-b518-6b74732bcdd9`

Subsystem 7 (Content Filtering & Editing)
Add: Quality Preservation Constraint (LOCKED)

Any content filtering or editing proposals MUST NOT claim to “improve PQ” unless:

the claim is backed by measurable, local playback evidence

the proposed action is explicitly separated from PQ assessment (Subsystem 3 remains authoritative for PQ/EC)

Default stance:

editing changes identity or produces a new artifact; it does not “upgrade” quality without re-assessment.

---

## Source assistant message `d5d97beb-efd8-49b7-8640-0e533af3ccf2`

Below is a **LOCKED, additive patch** to **Subsystem 7 (Content Filtering & Editing)**.  
It is written to be **canonical, non-ambiguous, and enforcement-ready**, and it preserves Subsystem 3’s sole authority over PQ/EC.

---

## Subsystem 7 Patch  
### Add: **Quality Preservation Constraint (LOCKED)**

#### Authority Boundary (Non-Negotiable)

Subsystem 7 **MUST NOT** assert, imply, or market any content filtering or editing action as an improvement to **Perceptual Quality (PQ)** or **Error/Completeness (EC)** unless **all** of the following conditions are met:

1. **Measurable Local Evidence**
   - The claimed improvement is backed by **observable, local playback evidence**  
     (e.g., defect removal demonstrable in decoded frames or audio samples).
   - Subjective descriptions (“cleaner,” “better flow,” “less distracting”) are **invalid** as PQ evidence.

2. **Explicit Separation of Concerns**
   - The proposal explicitly states that **Subsystem 3 (Quality Assessment PQ/EC)** remains the **sole authoritative evaluator** of quality.
   - Subsystem 7 may only *request* re-assessment; it may never *declare* the outcome.

3. **Re-Assessment Requirement**
   - Any claim that editing affects PQ or EC **automatically triggers** a new Subsystem 3 assessment.
   - Until re-assessment completes, **no quality claims are permitted** in plans, summaries, or approvals.

Failure to meet **any** of the above conditions results in a **hard rejection** of the quality claim.

---

#### Default Stance (Enforced)

- **Editing does not improve quality by default.**
- Content filtering or editing:
  - **Changes identity**, or
  - **Produces a new derivative artifact**
- Neither case constitutes a quality upgrade without formal re-assessment.

All Subsystem 7 outputs must therefore assume:

> “This action modifies content or produces a new artifact; it does not upgrade PQ or EC unless re-evaluated by Subsystem 3.”

---

#### Prohibited Assertions (Explicit)

Subsystem 7 **MUST NOT**:

- Claim higher PQ due to:
  - removal of scenes
  - muting audio segments
  - skipping content
  - masking or blurring
- Compare edited outputs against originals using PQ language
- Use quality terminology outside of **purely descriptive playback effects**

Violations are treated as **authority escalation errors**.

---

#### Allowed Language (Strict)

Subsystem 7 **MAY** state:

- “This edit removes specified content.”
- “This edit may reduce exposure to undesired material.”
- “This edit alters playback experience without asserting quality change.”
- “Quality impact is unknown until re-assessed.”

Subsystem 7 **MAY NOT** state:

- “Improves visual quality”
- “Improves audio quality”
- “Fixes defects” (unless defects are **measured and re-assessed**)

---

#### Enforcement Hooks (Implementation Guidance)

- Any EditedOutputPlan containing PQ/EC language must:
  - include a `requires_quality_reassessment = true` flag, or
  - be rejected at validation time.
- Human approval UI must:
  - display a warning if quality claims are present without Subsystem 3 output.
- Audit logs must record:
  - attempted quality assertions
  - whether re-assessment occurred
  - final authoritative PQ/EC source

---

#### Resulting Guarantees

This constraint ensures:

- Quality authority remains **centralized and monotonic**
- Editing convenience cannot masquerade as quality enhancement
- New artifacts do not silently outrank originals
- Human reviewers are never misled by softened language
- The system preserves forensic honesty under all editing workflows

---

If you want to continue hardening Subsystem 7, the remaining high-value additions are:

- **Identity Transition Rules** (when edits create a new identity vs. a derivative-only artifact)  
- **Approval UX Warnings** (mandatory phrasing humans must acknowledge)

Say which one you want next.
