<!-- Historical source: conversation 69750828-4ed8-832a-83fe-c347777e6032, lines 528–573. Verbatim excerpt; not a new lock. -->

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
