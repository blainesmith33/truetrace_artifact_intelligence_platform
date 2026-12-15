## Assistant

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

