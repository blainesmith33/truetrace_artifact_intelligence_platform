## Assistant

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

