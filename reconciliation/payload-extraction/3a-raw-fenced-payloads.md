# Raw JSON Fenced Payload Recovery — 3a

Source: `TrueTrace/3a. Quality Assessment Engine (PQ _ EC)_697502be-b150-8332-b73e-13672e8a3c1d.raw.json`; conversation ID: `697502be-b150-8332-b73e-13672e8a3c1d`.

Visible user/assistant/tool message text only. Internal thoughts/reasoning message types excluded. Original raw export unchanged. Credential-like pattern matches are redacted in this derivative; a match is a review lead, not proof of an actual secret.

- Fenced payloads: 21
- Redactions: 0
- Payloads remain historical candidates, not verified current implementation.

## Payload 1

- Message: `3b6f6dac-b951-4424-a766-e609dd08c776` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
compare(fileA, fileB) -> {winner | indistinguishable, explanation}

```

## Payload 2

- Message: `51dff34d-6356-4405-b5db-86594a394ad9` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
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

## Payload 3

- Message: `6ebb9a12-da5e-4c54-9f98-0e01e1c48aab` (assistant, channel final)
- Language: `yaml`
- Nearby path hints: none
- Redactions: 0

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

## Payload 4

- Message: `8886df82-d5b3-4683-bf9e-d966553b4cd7` (assistant, channel final)
- Language: `yaml`
- Nearby path hints: none
- Redactions: 0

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

## Payload 5

- Message: `8886df82-d5b3-4683-bf9e-d966553b4cd7` (assistant, channel final)
- Language: `yaml`
- Nearby path hints: none
- Redactions: 0

```yaml
pq_value ∈ { HIGH, MEDIUM, LOW, UNKNOWN }

```

## Payload 6

- Message: `8886df82-d5b3-4683-bf9e-d966553b4cd7` (assistant, channel final)
- Language: `yaml`
- Nearby path hints: none
- Redactions: 0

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

## Payload 7

- Message: `8886df82-d5b3-4683-bf9e-d966553b4cd7` (assistant, channel final)
- Language: `yaml`
- Nearby path hints: none
- Redactions: 0

```yaml
ec_penalty_breakdown:
  - penalty_id: <string>
    reason_code: <string>
    penalty_points: <integer>
    evidence_id: <string|null>
    evidence_gap_id: <string|null>

```

## Payload 8

- Message: `8886df82-d5b3-4683-bf9e-d966553b4cd7` (assistant, channel final)
- Language: `yaml`
- Nearby path hints: none
- Redactions: 0

```yaml
extractor_provenance:
  - extractor_id: <string>
    binary_hash: <string>
    config_hash: <string>
    determinism_claim: <enum>
    platform_fingerprint: <string|null>

```

## Payload 9

- Message: `8886df82-d5b3-4683-bf9e-d966553b4cd7` (assistant, channel final)
- Language: `yaml`
- Nearby path hints: none
- Redactions: 0

```yaml
status_flags:
  pq_unknown: <boolean>
  ec_degraded: <boolean>
  conflicting_signals: <boolean>
  needs_human_review: <boolean>

```

## Payload 10

- Message: `b2889de9-8937-420b-b7bd-c8226a42e5aa` (assistant, channel final)
- Language: `yaml`
- Nearby path hints: none
- Redactions: 0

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

## Payload 11

- Message: `b2889de9-8937-420b-b7bd-c8226a42e5aa` (assistant, channel final)
- Language: `yaml`
- Nearby path hints: none
- Redactions: 0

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

## Payload 12

- Message: `b2889de9-8937-420b-b7bd-c8226a42e5aa` (assistant, channel final)
- Language: `yaml`
- Nearby path hints: none
- Redactions: 0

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

## Payload 13

- Message: `dfa25c82-c391-48ce-b53e-00b911f00bdf` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `test_quality_object_schema.py`, `test_quality_object_invariants.py`, `test_quality_object_build.py`, `test_quality_comparison_outcomes.py`
- Redactions: 0

```bash
tree -a -L 5 src/aletheia_forensis

```

## Payload 14

- Message: `e02e6b9e-fd3b-4d82-88c5-7ce9ac9f35a4` (assistant, channel final)
- Language: `yaml`
- Nearby path hints: none
- Redactions: 0

```yaml
SupersessionLink:
  supersession_id: <string>
  superseded_quality_object_id: <string>
  new_quality_object_id: <string>
  reason: <enum>  # NEW_EVIDENCE | POLICY_CHANGE | IMPLEMENTATION_CHANGE
  timestamp_utc: <string>

```

## Payload 15

- Message: `f2c3c63e-7cfa-4f75-8abe-e04d220479c0` (assistant, channel final)
- Language: `yaml`
- Nearby path hints: none
- Redactions: 0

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

## Payload 16

- Message: `f2c3c63e-7cfa-4f75-8abe-e04d220479c0` (assistant, channel final)
- Language: `yaml`
- Nearby path hints: none
- Redactions: 0

```yaml
outcome ∈ { WINNER, LOSER, INDISTINGUISHABLE, UNKNOWN }

```

## Payload 17

- Message: `f2c3c63e-7cfa-4f75-8abe-e04d220479c0` (assistant, channel final)
- Language: `yaml`
- Nearby path hints: none
- Redactions: 0

```yaml
decisive_factor ∈ { PQ, EC, null }

```

## Payload 18

- Message: `f2c3c63e-7cfa-4f75-8abe-e04d220479c0` (assistant, channel final)
- Language: `yaml`
- Nearby path hints: none
- Redactions: 0

```yaml
status_flags:
  needs_human_review: <boolean>
  blocked_by_policy: <boolean>
  pq_unknown_involved: <boolean>

```

## Payload 19

- Message: `fc9339be-dbb9-4461-98d4-a00a2c598b6a` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
Compare A and B (same identity only):

1. If PQ(A) > PQ(B) → A wins
2. Else if PQ equal or incomparable → compare EC
3. If EC(A) > EC(B) → A wins
4. Else → INDISTINGUISHABLE

```

## Payload 20

- Message: `fc9339be-dbb9-4461-98d4-a00a2c598b6a` (assistant, channel final)
- Language: `json`
- Nearby path hints: none
- Redactions: 0

```json
QualityAssessment {
  identity_id: UUID,
  playback_quality: {
    level: "HIGH" | "MEDIUM" | "LOW" | "UNKNOWN",
    signals: [QualitySignal],
    confidence: float?   // optional later
  },
  evidence_completeness: {
    level: "HIGH" | "MEDIUM" | "LOW",
    missing_probes: [ProbeID],
    conflicts: [ConflictID]
  },
  defects: [Defect],
  explanation: EvidenceGraphRef[]
}

```

## Payload 21

- Message: `fc9339be-dbb9-4461-98d4-a00a2c598b6a` (assistant, channel final)
- Language: `python`
- Nearby path hints: none
- Redactions: 0

```python
def compare(a: QA, b: QA) -> Result:
    if a.PQ > b.PQ: return A_WINS
    if b.PQ > a.PQ: return B_WINS
    if a.EC > b.EC: return A_WINS
    if b.EC > a.EC: return B_WINS
    return INDISTINGUISHABLE

```