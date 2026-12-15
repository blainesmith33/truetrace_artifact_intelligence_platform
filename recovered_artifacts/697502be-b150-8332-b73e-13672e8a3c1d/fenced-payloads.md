# Historical fenced payloads — 3a

Source: `TrueTrace/3a. Quality Assessment Engine (PQ _ EC)_697502be-b150-8332-b73e-13672e8a3c1d.md`

Source blob: `646609bfe20370a8196bab2263c232f642ec3012`

Paired triple-backtick markers in source order; segmentation is mechanical and not certified. No claim of execution or correctness.

## Source lines 638–640 (untyped)

```
compare(fileA, fileB) -> {winner | indistinguishable, explanation}
```

## Source lines 1353–1366 (yaml)

```yaml
quality_ec_policy:
  schema_version: "1.0"
  policy_family_id: "<stable identifier>"
  ec_score_range:
    min: <integer>        # e.g. 0
    max: <integer>        # e.g. 100
  ec_normalization_rule: "<rule_id>"
  decisive_ec_delta: <integer>
  unknown_handling_rule: "<rule_id>"
  indistinguishable_tolerance:
    ec_delta_max: <integer>
    pq_required_equal: true
```

## Source lines 1397–1411 (yaml)

```yaml
ec_penalties:
  - penalty_id: "MISSING_VIDEO_STREAM_PROBE"
    reason_code: "missing_probe"
    description: "Video stream metadata probe not available"
    penalty_points: 15
    severity: "major"
    trigger_condition:
      probe_id: "video_stream_info"
      condition: "missing"
    requires_evidence_gap: true
    requires_failure_evidence: false
    applies_to:
      pq_states: ["HIGH", "MEDIUM", "LOW", "UNKNOWN"]
```

## Source lines 1445–1458 (yaml)

```yaml
expected_probes:
  - probe_id: "video_stream_info"
    category: "visual"
    required: true
    failure_behavior: "penalize_ec"
    missing_penalty_id: "MISSING_VIDEO_STREAM_PROBE"

  - probe_id: "hdr_metadata"
    category: "visual"
    required: false
    failure_behavior: "penalize_ec"
    missing_penalty_id: "MISSING_HDR_METADATA"
```

## Source lines 2828–2855 (yaml)

```yaml
QualityObject:
  schema_version: "1.0"
  quality_object_id: <string>
  file_id: <string>
  identity_id: <string>

  pq_value: <enum>
  pq_basis: <object>

  ec_score: <integer>
  ec_penalty_breakdown: <array>

  evidence_snapshot_id: <string>
  evidence_ids: <array>
  evidence_gap_ids: <array>

  policy_snapshot_id: <string>
  policy_family_id: <string>

  extractor_provenance: <array>

  subsys3_impl_hash: <string>
  timestamp_utc: <string>

  status_flags: <object>
  explanation: <string>
```

## Source lines 2895–2897 (yaml)

```yaml
pq_value ∈ { HIGH, MEDIUM, LOW, UNKNOWN }
```

## Source lines 2909–2923 (yaml)

```yaml
pq_basis:
  visual:
    resolution: <normalized_value>
    bit_depth: <normalized_value>
    hdr_mode: <enum>
    defects_detected: <boolean>
    evidence_ids: <array>
  audio:
    codec: <normalized_value>
    channels: <normalized_value>
    bitrate: <normalized_value>
    defects_detected: <boolean>
    evidence_ids: <array>
```

## Source lines 2947–2954 (yaml)

```yaml
ec_penalty_breakdown:
  - penalty_id: <string>
    reason_code: <string>
    penalty_points: <integer>
    evidence_id: <string|null>
    evidence_gap_id: <string|null>
```

## Source lines 3000–3007 (yaml)

```yaml
extractor_provenance:
  - extractor_id: <string>
    binary_hash: <string>
    config_hash: <string>
    determinism_claim: <enum>
    platform_fingerprint: <string|null>
```

## Source lines 3018–3024 (yaml)

```yaml
status_flags:
  pq_unknown: <boolean>
  ec_degraded: <boolean>
  conflicting_signals: <boolean>
  needs_human_review: <boolean>
```

## Source lines 3164–3173 (yaml)

```yaml
PQFloorRecord:
  file_id: <string>
  identity_id: <string>
  pq_floor_value: <enum>           # highest-ever assigned PQ
  first_assigned_quality_object_id: <string>
  last_confirmed_quality_object_id: <string>
  policy_family_id: <string>
  updated_at_utc: <string>
```

## Source lines 3502–3526 (yaml)

```yaml
ComparisonResult:
  schema_version: "1.0"
  comparison_id: <string>

  identity_id: <string>

  file_a_id: <string>
  file_b_id: <string>

  quality_object_a_id: <string>
  quality_object_b_id: <string>

  outcome: <enum>

  decisive_factor: <enum|null>
  reason_codes: <array>

  evidence_snapshot_id: <string>
  policy_snapshot_id: <string>
  policy_family_id: <string>

  status_flags: <object>
  explanation: <string>
```

## Source lines 3534–3536 (yaml)

```yaml
outcome ∈ { WINNER, LOSER, INDISTINGUISHABLE, UNKNOWN }
```

## Source lines 3611–3613 (yaml)

```yaml
decisive_factor ∈ { PQ, EC, null }
```

## Source lines 3624–3629 (yaml)

```yaml
status_flags:
  needs_human_review: <boolean>
  blocked_by_policy: <boolean>
  pq_unknown_involved: <boolean>
```

## Source lines 3951–3958 (yaml)

```yaml
SupersessionLink:
  supersession_id: <string>
  superseded_quality_object_id: <string>
  new_quality_object_id: <string>
  reason: <enum>  # NEW_EVIDENCE | POLICY_CHANGE | IMPLEMENTATION_CHANGE
  timestamp_utc: <string>
```

## Source lines 6634–6636 (bash)

```bash
tree -a -L 5 src/aletheia_forensis
```

## Source lines 7132–7263 (untyped)

```
PROJECT: Aletheia Forensis
SUBSYSTEM: Subsystem 3 — Quality Assessment (PQ / EC)
CHAT: Subsystem 3b — IMPLEMENTATION (AUTHORITATIVE)

STATUS:
- DESIGN COMPLETE
- GOVERNANCE LOCKED
- THIS CHAT IS FOR IMPLEMENTATION ONLY

AUTHORITATIVE DESIGN SOURCE:
- Subsystem 3 Design / Specification Chat (Chat 3)
- No new design decisions permitted here
- Any deviation requires reopening Chat 3 explicitly

────────────────────────────────────────
CORE PURPOSE (LOCKED)
────────────────────────────────────────
Subsystem 3 determines objective audiovisual quality for files of the
same movie identity, using only authoritative, immutable evidence.

It answers:
“Given the same movie identity, which version is better, and why?”

It does NOT:
- determine identity
- detect duplicates
- perform actions
- use metadata as a quality proxy
- force decisions under uncertainty

────────────────────────────────────────
GLOBAL GOVERNANCE (APPLIES IN FULL)
────────────────────────────────────────
The following governance rules are fully enforced:

- Evidence Snapshot Binding (LOCKED)
- Schema Compatibility & Version Enforcement (LOCKED)
- Stop-State Algebra (LOCKED)
- Authoritative vs Descriptive Data (LOCKED)
- Advisory Non-Authority (LOCKED)
- Determinism Envelope & Reproducibility (LOCKED)
- No Raw Logs as Authority (LOCKED)

────────────────────────────────────────
QUALITY MODEL (LOCKED)
────────────────────────────────────────

Playback Quality (PQ):
- Objective, ordinal: HIGH | MEDIUM | LOW | UNKNOWN
- Derived ONLY from authoritative EvidenceObjects
- Visual quality dominates audio quality
- Monotonic: once assigned, PQ MUST NOT downgrade
- Downgrade attempt ⇒ HARD_STOP (PQ_MONOTONICITY_VIOLATION)

Evidence Completeness (EC):
- Penalty-based confidence measure
- Driven entirely by PolicySnapshot (no hardcoded penalties)
- Penalizes missing probes, ambiguity, unreadable streams, conflicts
- EC may change as evidence changes

────────────────────────────────────────
PQ SIGNAL ENUMERATION (LOCKED)
────────────────────────────────────────

Visual PQ signals (dominant):
- Resolution & sampling
- Dynamic range & color fidelity (HDR, bit depth, transfer)
- Compression / encode fidelity (only when authoritatively reported)
- Structural correctness (primary stream presence)
- Observable defects (decode errors, corruption)

Audio PQ signals (secondary):
- Codec fidelity
- Channel layout
- Sample rate / bit depth (when meaningful)
- Integrity defects (dropouts, decode errors)

PROHIBITED:
- filenames, paths, metadata tags
- file size or bitrate as proxy (unless policy allows narrowly)
- release/source labels
- advisory or heuristic scores

Minimum evidence required per channel; otherwise PQ = UNKNOWN.

────────────────────────────────────────
COMPARISON RULES (LOCKED)
────────────────────────────────────────
When comparing files of the same identity:

1. If PQ is decisively different → higher PQ wins
2. If PQ equal or not comparable → higher EC wins
3. If PQ and EC both equal → INDISTINGUISHABLE
4. If evidence insufficient → UNKNOWN

Allowed outcomes:
- WINNER
- LOSER
- INDISTINGUISHABLE
- UNKNOWN

No forced winner under ambiguity.

────────────────────────────────────────
SAFETY-COMPATIBLE OUTPUTS (LOCKED)
────────────────────────────────────────
QualityObjects MUST be safe for Subsystem 5 consumption.

QualityObjects MUST declare:
- evidence_ids
- evidence_snapshot_id
- policy_snapshot_id
- comparison outcome
- safety_disposition ∈ { SAFE_FOR_ACTION, REQUIRES_ESCALATION }

Ambiguity, insufficiency, or conflict ⇒ REQUIRES_ESCALATION.

Subsystem 5 may only approve actions when consuming QualityObjects
that are unambiguous, authoritative, and escalation-free.

────────────────────────────────────────
IMPLEMENTATION CONSTRAINTS
────────────────────────────────────────
- Advisory data MUST NOT influence PQ, EC, comparisons, or rankings
- Removing advisory functionality MUST NOT change behavior
- All artifacts MUST validate schema_version strictly
- All artifacts MUST bind determinism envelope inputs
- All failures MUST map to authoritative stop-states

END OF TRANSFER BLOCK
```
