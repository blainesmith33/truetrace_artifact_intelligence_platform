<!-- Historical source: conversation 69750828-4ed8-832a-83fe-c347777e6032, lines 476–527. Verbatim excerpt; not a new lock. -->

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
