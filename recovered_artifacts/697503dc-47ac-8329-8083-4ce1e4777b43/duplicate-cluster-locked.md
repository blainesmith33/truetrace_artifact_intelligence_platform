## Step 4.3 (Subsystem 4): DuplicateCluster v1.0 + Transitivity Rules (LOCKED)

This step **eliminates order-dependence and pairwise drift** and makes duplicate reasoning *globally consistent*, *deterministic*, and *auditable*. After this, Subsystem 4 cannot “accidentally” imply conclusions by evaluation order.

---

## Add: **LOCKED DuplicateCluster v1.0 Schema**

### Purpose

A **DuplicateCluster** represents a *set* of files that are considered duplicate (or potentially duplicate) **as a group**, derived from one or more DuplicateObject edges, within a single identity scope when applicable.

It exists to:

- enforce transitivity rules,
- stabilize outputs across runs,
- support deterministic correction planning,
- expose uncertainty at the group level (not just pairwise).

---

### DuplicateCluster v1.0 (required fields)

- `duplicate_cluster_id`  
  - Deterministic hash derived from canonicalized cluster contents (excluding this field).
- `policy_snapshot_id` (required)
- `evaluation_timestamp_utc` (required)
- `identity_scope_key` (nullable; required **only** if Tier 3 evidence is used)
- `identity_scope_status` (required enum)
  - `SCOPE_VALID`
  - `SCOPE_INVALID_IDENTITY_NOT_RESOLVED`
  - `SCOPE_INVALID_CUT_UNDEFINED`
  - `SCOPE_INVALID_POLICY_MISMATCH`
- `files` (required; list)
  - Stable `file_id`s
  - Canonical-sorted
- `cluster_state` (required enum)
  - `DUPLICATE_CLUSTER_CONFIRMED`
  - `DUPLICATE_CLUSTER_POSSIBLE`
  - `UNKNOWN`
- `basis` (required enum)
  - `TIER_1_ALL`
  - `TIER_2_ALL`
  - `TIER_3_SUPPORTED`
  - `MIXED`
- `supporting_duplicate_object_ids` (required; list)
- `missing_requirements` (required; list)
- `failed_requirements` (required; list)
- `blockers` (required; list of blocker IDs)
- `confidence` (required enum: `HIGH|MEDIUM|LOW|NONE`)
  - **Rule:** `cluster_state=UNKNOWN` ⇒ `confidence=NONE`
- `notes` (optional; non-authoritative; no new claims)

---

## Cluster Formation Rules (LOCKED)

### Cluster Input Set

Clusters are formed **only** from existing `DuplicateObject` edges.

- No file may appear in a cluster unless at least one DuplicateObject references it.
- Clusters are recomputed deterministically from the full set of DuplicateObjects for the evaluation window.

---

## Transitivity Rules (LOCKED)

### Tier 1 — Byte-Identical (STRICTLY TRANSITIVE)

If:

- A ⇔ B is Tier 1 (`state=DUPLICATE`)
- B ⇔ C is Tier 1 (`state=DUPLICATE`)

Then:

- A, B, C MUST be placed in the same DuplicateCluster
- Cluster `basis = TIER_1_ALL`
- Cluster `cluster_state = DUPLICATE_CLUSTER_CONFIRMED`
- Any contradictory Tier 1 evidence (impossible in theory) ⇒ `cluster_state=UNKNOWN` + blocker `BLOCK_EVIDENCE_CONFLICT`

Tier 1 clusters **must be maximal** (no splitting allowed).

---

### Tier 2 — Stream-Identical (TRANSITIVE)

If all connecting edges between files in the cluster are Tier 2 or stronger:

- Cluster `basis = TIER_2_ALL`
- Cluster `cluster_state = DUPLICATE_CLUSTER_CONFIRMED`
- Container differences are irrelevant

If a Tier 1 edge exists, it upgrades the basis to `TIER_1_ALL`.

---

### Tier 3 — Content-Equivalent (CONDITIONALLY TRANSITIVE)

Tier 3 **is NOT automatically transitive**.

Tier 3 transitivity is allowed **only if ALL of the following are true**:

1. `identity_scope_status = SCOPE_VALID`
2. All files share the same `identity_scope_key`
3. All Tier 3 edges satisfy Tier 3 constraints independently
4. PolicySnapshot explicitly allows Tier 3 cluster transitive closure

If allowed:

- Cluster `basis = TIER_3_SUPPORTED`
- Cluster `cluster_state = DUPLICATE_CLUSTER_POSSIBLE`
- `confidence` must not exceed `MEDIUM` unless policy explicitly permits

If not allowed:

- Cluster `cluster_state = UNKNOWN`
- Add blocker `BLOCK_TIER3_TRANSITIVITY_NOT_ALLOWED`

---

## Mixed Evidence Handling (LOCKED)

If a cluster is supported by **mixed tiers**:

Examples:
- A⇔B = Tier 1
- B⇔C = Tier 3

Rules:

- Tier 1 / Tier 2 edges **anchor** membership
- Tier 3 edges **may include** additional members *only* if Tier 3 transitivity is allowed
- Otherwise:
  - C may form a separate cluster
  - Or be included with `cluster_state=UNKNOWN`

Cluster `basis = MIXED`

---

## Conflict and Failure Handling (LOCKED)

A DuplicateCluster MUST become `UNKNOWN` if:

- Any required Tier constraint fails at the cluster level
- IdentityScopeKey is invalid but Tier 3 evidence was attempted
- Evidence conflicts exist across edges
- PolicySnapshot disallows required transitivity
- Required evidence is missing for any edge critical to cluster formation

Corresponding blockers MUST be listed, including but not limited to:

- `BLOCK_IDENTITY_SCOPE_INVALID`
- `BLOCK_EVIDENCE_CONFLICT`
- `BLOCK_TIER3_TRANSITIVITY_NOT_ALLOWED`
- `BLOCK_MISSING_REQUIRED_EVIDENCE`

---

## Determinism Rules (LOCKED)

- Cluster membership MUST be computed via deterministic graph traversal over DuplicateObject edges.
- File order, evaluation order, or ingestion order MUST NOT affect cluster output.
- All lists must be canonical-sorted before hashing.
- `duplicate_cluster_id` MUST be computed from canonical JSON serialization.

---

## Relationship to Correction Plans (LOCKED)

CorrectionPlan generation MAY reference DuplicateCluster IDs, but:

- No plan item may imply “keep best” unless:
  - cluster_state ≠ `UNKNOWN`
  - quality preconditions (Step 3 rules) are satisfied
- If `cluster_state=UNKNOWN`, plans MUST require explicit human selection.

---

## Completeness Rule (LOCKED)

For any set of files connected by at least one DuplicateObject edge, Subsystem 4 MUST emit exactly one DuplicateCluster v1.0 object describing their group relationship.

No silent grouping. No implicit clusters.

---

### ✅ Step 4.3 Status

**DuplicateCluster v1.0 + Transitivity Rules are now fully locked.**

- Pairwise drift eliminated
- Transitivity explicitly controlled
- Cluster-level uncertainty first-class
- Deterministic across runs

---

### Next Step (4.4 – Final Structural Lock)

**Stop-State Compliance Mapping (LOCKED)**  
This is the final safety seal that ensures Subsystem 4 behaves correctly under every upstream failure or uncertainty mode.

Once that is complete, we will do a *final forensic sweep* — and if nothing remains, I will explicitly say so.