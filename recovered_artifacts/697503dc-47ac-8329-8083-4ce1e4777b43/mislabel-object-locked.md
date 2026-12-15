## Step 4.1 (Subsystem 4): Add MislabelObject v1.0 Schema (LOCKED)

### Add: **LOCKED MislabelObject v1.0 Schema**

**Purpose:** A deterministic, auditable, machine-validated representation of a mislabel finding (or explicit non-finding), including satisfied/missing requirements, evidence bindings, and policy binding.

#### MislabelObject v1.0 (required fields)

- `mislabel_object_id`  
  - Deterministic ID derived from canonicalized object content (excluding this field), stable across runs with identical inputs.
- `policy_snapshot_id` (required)
- `evidence_snapshot_id` (required)  
  - Identifies the exact evidence set used (frozen snapshot token or equivalent).
- `evaluation_timestamp_utc` (required)
- `file_id` (required; exactly one)
- `claimed_identity` (required; structured; see below)
- `resolved_identity_ref` (required; reference to Subsystem 2 output)
  - `identity_object_id` (required)
  - `identity_stop_state` (required; enum: `RESOLVED|UNKNOWN|UNKNOWN_PENDING|BLOCKED_HUMAN|CONFLICT`)
  - `identity_scope_key` (required if and only if `identity_stop_state=RESOLVED`; otherwise null/absent)
- `state` (required; enum)
  - `MISLABEL`
  - `NOT_MISLABEL`
  - `UNKNOWN`
- `requirements` (required)
  - `satisfied` (required; list of requirement IDs)
  - `missing` (required; list of requirement IDs)
  - `failed` (required; list of requirement IDs)
- `evidence_ids` (required; list)
  - May be empty only if `state=UNKNOWN` and `missing` is non-empty.
- `confidence` (required; enum: `HIGH|MEDIUM|LOW|NONE`)
  - **Rule:** `state=UNKNOWN` implies `confidence=NONE`.
- `blockers` (required; list of blocker IDs; may be empty)
- `notes` (optional; strictly non-authoritative; must not introduce new claims)

---

### Add: **ClaimedIdentity v1.0 (LOCKED)**

`claimed_identity` MUST be a structured object, not a string:

- `claimed_title` (nullable string)
- `claimed_year` (nullable integer)
- `claimed_cut_descriptor` (nullable string or canonical cut token if available)
- `claim_source` (required; enum)
  - `FILENAME`
  - `PARENT_FOLDER`
  - `LIBRARY_PATH_RULE`
  - `SIDECAR_NFO`
  - `UNKNOWN`
- `parse_confidence` (required; enum: `HIGH|MEDIUM|LOW|NONE`)
- `evidence_ids` (required; list; must include at least one evidence ID unless `claim_source=UNKNOWN`)

**Hard rule:** Subsystem 4 MUST NOT infer or “correct” claimed identity values beyond what the claim source provides. If parsing is incomplete, fields remain null.

---

### Add: **Mislabel Requirements Registry (LOCKED, Policy-Driven IDs)**

Subsystem 4 MUST compute mislabel state strictly via requirement satisfaction, where thresholds/normalization rules are driven by `PolicySnapshot` (not embedded in code).

Minimum required requirement IDs:

- `REQ_RESOLVED_IDENTITY_AVAILABLE`  
  - Subsystem 2 output exists for this file.
- `REQ_RESOLVED_IDENTITY_STOP_STATE_RESOLVED`  
  - True only if stop-state is `RESOLVED`.
- `REQ_CLAIMED_IDENTITY_AVAILABLE`  
  - At least one of title/year/cut is present from claim source with evidence.
- `REQ_CLAIMED_PARSE_CONFIDENCE_HIGH`  
  - Claimed identity parse confidence is `HIGH` (per parser output).
- `REQ_CLAIMED_MATCHES_RESOLVED_EXACT`  
  - Exact match on all identity-defining fields (title/year/cut as defined by Subsystem 2 canonical form).
- `REQ_CLAIMED_CONTRADICTS_RESOLVED`  
  - Affirmative contradiction: claimed identity conflicts with resolved identity on at least one identity-defining field with policy-defined strictness rules.
- `REQ_NO_IDENTITY_CONFLICTS`  
  - The identity scope is free of conflicts/blocked states.

**Rule:** A requirement not listed in `satisfied` MUST appear in either `missing` or `failed`. No implicit assumptions.

---

### Add: **Mislabel Decision Matrix (LOCKED)**

Given a file:

1. If `REQ_RESOLVED_IDENTITY_AVAILABLE` is missing OR `identity_stop_state ∈ {UNKNOWN, UNKNOWN_PENDING, BLOCKED_HUMAN, CONFLICT}`  
   → `state=UNKNOWN`  
   → Add blocker `BLOCK_IDENTITY_NOT_RESOLVED` (or `BLOCK_IDENTITY_CONFLICT_PRESENT` as applicable)

2. Else if `REQ_CLAIMED_IDENTITY_AVAILABLE` is missing  
   → `state=UNKNOWN`  
   → Add blocker `BLOCK_CLAIMED_IDENTITY_MISSING`

3. Else if `REQ_CLAIMED_PARSE_CONFIDENCE_HIGH` is failed/missing  
   → `state=UNKNOWN`  
   → Add blocker `BLOCK_CLAIMED_IDENTITY_PARSE_LOW_CONFIDENCE`

4. Else if `REQ_CLAIMED_CONTRADICTS_RESOLVED` is satisfied  
   → `state=MISLABEL`  
   → `confidence=HIGH` (unless PolicySnapshot defines a lower bound in specific cases)

5. Else if `REQ_CLAIMED_MATCHES_RESOLVED_EXACT` is satisfied  
   → `state=NOT_MISLABEL`  
   → `confidence=HIGH`

6. Else  
   → `state=UNKNOWN`  
   → Add blocker `BLOCK_IDENTITY_COMPARISON_INCOMPLETE`

**Hard rule:** Subsystem 4 MUST NOT emit `MISLABEL` unless it has affirmative contradiction (`REQ_CLAIMED_CONTRADICTS_RESOLVED` satisfied) and identity is `RESOLVED`.

---

### Add: **Mislabel Blocker IDs (LOCKED)**

Subsystem 4 MUST use enumerated blocker IDs (not free text) when mislabel cannot be conclusively determined:

- `BLOCK_IDENTITY_NOT_RESOLVED`
- `BLOCK_IDENTITY_CONFLICT_PRESENT`
- `BLOCK_CLAIMED_IDENTITY_MISSING`
- `BLOCK_CLAIMED_IDENTITY_PARSE_LOW_CONFIDENCE`
- `BLOCK_IDENTITY_COMPARISON_INCOMPLETE`
- `BLOCK_POLICY_SNAPSHOT_MISSING` (if policy binding cannot be established)
- `BLOCK_EVIDENCE_SNAPSHOT_MISSING` (if evidence snapshot cannot be established)

---

### Add: **Determinism and Canonicalization Rules (LOCKED)**

- All lists (`satisfied`, `missing`, `failed`, `evidence_ids`, `blockers`) MUST be canonical-sorted prior to hashing and persistence.
- `mislabel_object_id` MUST be computed over canonical JSON serialization with stable key ordering.
- Subsystem 4 MUST NOT depend on path string variance; `file_id` is the stable key, and paths (if referenced) must be treated as evidence inputs, not identifiers.

---

### Add: **Completeness Rule for Mislabels (LOCKED)**

For every file processed by Subsystem 4, the subsystem MUST emit exactly one MislabelObject v1.0 (state may be `UNKNOWN`) unless a higher-level “file not processable” gap object is emitted with evidence-backed reasons.

No silent omission is allowed.

---

That completes **Step 4.1** (MislabelObject v1.0) as a locked, contract-grade addition to Subsystem 4. Next step is **4.2: IdentityScopeKey (LOCKED)** inside Subsystem 4, so Tier 3 and quality-gated decisions can be mechanically prevented from leaking across identities.