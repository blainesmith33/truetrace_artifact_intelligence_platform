## STEP 7 — Failure Taxonomy, Halt Semantics, and Propagation (LOCKED)

This step locks **how Subsystem 3 fails**, **when it must stop**, **what is allowed to continue**, and **how failures propagate** to downstream subsystems. After this, there is no ambiguity about “can we keep going?”

---

### 7.1 Failure Objects Are First-Class Evidence (LOCKED)

All Subsystem 3 failures MUST be emitted as **Failure Evidence Objects**.  
Failures are **not logs**, **not warnings**, and **not return codes**.

Each Failure Evidence Object MUST include:

- `failure_id` (deterministic)
- `failure_type` (enumerated, see taxonomy below)
- `severity` (`HARD_STOP` | `SOFT_STOP`)
- `file_id`
- `identity_id`
- `evidence_snapshot_id`
- `policy_snapshot_id`
- `policy_family_id`
- evidence IDs / gap IDs involved
- extractor provenance involved
- deterministic input closure hash
- timestamp_utc
- human-readable explanation (derived, not speculative)

If any of the above fields are missing → schema validation failure.

---

### 7.2 Failure Severity Classes (LOCKED)

#### HARD_STOP
A **HARD_STOP** means:

- Subsystem 3 MUST:
  - stop PQ/EC computation
  - stop comparison
  - refuse persistence of QualityObjects / ComparisonResults
- Downstream subsystems MUST:
  - block automation
  - require explicit human acknowledgement of the failure object IDs

#### SOFT_STOP
A **SOFT_STOP** means:

- Subsystem 3 MAY:
  - continue computing EC
  - produce PQ = UNKNOWN
  - emit ComparisonResult = UNKNOWN
- Downstream subsystems MUST:
  - treat the scope as unresolved
  - block destructive or corrective actions by default

---

### 7.3 Failure Taxonomy (LOCKED)

Subsystem 3 MUST implement **at minimum** the following failure types.

#### Determinism & Integrity (HARD_STOP)
- `SUBSYS3_NONDETERMINISTIC_INPUT`
- `SUBSYS3_CACHE_KEY_INCOMPLETE`
- `SUBSYS3_EVIDENCE_SNAPSHOT_INTEGRITY_UNKNOWN`
- `SUBSYS3_SCHEMA_VALIDATION_FAILED`

#### Policy & Configuration (HARD_STOP)
- `PQ_POLICY_INCONSISTENT`
- `EC_POLICY_INCONSISTENT`
- `SUBSYS3_CROSS_POLICY_COMPARISON_FORBIDDEN`
- `SUBSYS3_INVALID_COMPARISON_SCOPE`

#### Monotonicity (HARD_STOP)
- `PQ_MONOTONICITY_VIOLATION`

#### Evidence Coverage (SOFT_STOP unless policy elevates)
- `SUBSYS3_MISSING_REQUIRED_PROBE_DECLARATION`
- `PROBE_UNREADABLE_STREAM`
- `QUALITY_SIGNALS_CONFLICTING`

#### Halt-Recommended Gaps (POLICY-DRIVEN)
- `SUBSYS3_HALT_RECOMMENDED_GAP_BLOCK`
  - Severity MUST be derived from PolicySnapshot
  - Default recommendation: HARD_STOP

---

### 7.4 Halt Semantics Matrix (LOCKED)

| Condition | PQ | EC | Comparison | Persistence | Severity |
|---------|----|----|------------|-------------|----------|
| Monotonicity violation | ❌ | ❌ | ❌ | ❌ | HARD_STOP |
| Policy inconsistency | ❌ | ❌ | ❌ | ❌ | HARD_STOP |
| Snapshot integrity unknown | ❌ | ❌ | ❌ | ❌ | HARD_STOP |
| Required probe missing (gap exists) | UNKNOWN | ✔️ | UNKNOWN | ✔️* | SOFT_STOP |
| Conflicting signals | UNKNOWN* | ✔️ | UNKNOWN | ✔️* | SOFT_STOP |
| Halt-recommended gap (policy halt) | ❌ | ❌ | ❌ | ❌ | HARD_STOP |

\* Only if policy explicitly allows continuation.

---

### 7.5 Failure Propagation Rules (LOCKED)

Subsystem 3 MUST propagate failures as follows:

#### To Subsystem 4 (Duplicate / Mislabel)
- Any HARD_STOP failure:
  - Subsystem 4 MUST NOT generate proposals
- Any SOFT_STOP failure:
  - Subsystem 4 MAY detect duplicates
  - MUST NOT resolve or recommend actions

#### To Subsystem 5 (Safety & Approval)
- Any HARD_STOP failure:
  - MUST block all plans for that identity scope
  - MUST require explicit human acknowledgement of failure IDs
- Any SOFT_STOP failure:
  - MUST mark scope as unresolved
  - destructive actions blocked by default

#### To Subsystem 6 (Catalog)
- HARD_STOP:
  - item listed as “blocked — analysis failed”
- SOFT_STOP:
  - item listed as “unresolved — insufficient evidence”

---

### 7.6 Failure Visibility Guarantee (LOCKED)

Failures MUST be:

- persisted
- queryable
- visible in reports
- referenced by downstream objects (by ID)

No failure may be:
- swallowed
- downgraded silently
- replaced by “UNKNOWN” without a Failure Evidence Object

---

### 7.7 No Silent Recovery Rule (LOCKED)

Subsystem 3 MUST NOT:

- retry automatically with relaxed rules
- “best effort” around failures
- suppress failures for batch completion

Recovery requires:
- new evidence
- new policy
- or explicit human override (recorded outside Subsystem 3)

---

## Done with Step 7

Subsystem 3 now has:

- a complete failure taxonomy
- explicit halt semantics
- deterministic propagation rules
- audit-visible failures
- no silent recovery paths

---

## STEP 8 (next)
Lock **lifecycle rules and persistence constraints**, including:
- when QualityObjects may be persisted
- immutability rules
- supersession vs replacement
- historical validity guarantees

Reply with “.” to proceed to Step 8.