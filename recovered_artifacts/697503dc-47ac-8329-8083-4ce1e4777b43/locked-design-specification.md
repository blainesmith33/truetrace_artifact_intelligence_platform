SUBSYSTEM 4 — DUPLICATE & MISLABEL DETECTION
DESIGN / SPECIFICATION (LOCKED, FROZEN)

PROJECT: Aletheia Forensis
ROLE: DESIGN / SPECIFICATION
STATUS: DESIGN COMPLETE
GOVERNANCE: FULLY APPLIED

This text is the authoritative Subsystem 4 design.
No implementation occurs here.
No design changes are permitted unless explicitly amended.

────────────────────────────────────────
PURPOSE & AUTHORITY
────────────────────────────────────────

Subsystem 4 enforces correctness in the movie library by:
- detecting duplicate content
- detecting mislabeled files
- proposing non-destructive correction plans (dry-run only)

Subsystem 4:
- DOES NOT resolve identity
- DOES NOT rank or assess quality
- DOES NOT execute filesystem changes

Subsystem 4 consumes:
- EvidenceObjects / EvidenceSnapshots (Subsystem 1)
- IdentityObjects + stop-states (Subsystem 2)
- QualityObjects (Subsystem 3, constrained use only)
- PolicySnapshot
- ToolchainManifest

All outputs bind to:
- evidence_snapshot_id
- policy_snapshot_id
- toolchain_manifest_id

Raw logs, filenames, metadata, and advisory output are non-authoritative.

────────────────────────────────────────
DUPLICATEOBJECT v1.0 (LOCKED)
────────────────────────────────────────

Purpose:
Represents a pairwise duplicate determination (or explicit UNKNOWN)
between exactly two files.

Schema:
- schema_version: DuplicateObjectSchema:1
- duplicate_object_id (deterministic hash)
- policy_snapshot_id
- evidence_snapshot_id
- toolchain_manifest_id
- evaluation_timestamp_utc
- files:
  - file_a_id
  - file_b_id
- tier (enum):
  - TIER_1_BYTE_IDENTICAL
  - TIER_2_STREAM_IDENTICAL
  - TIER_3_CONTENT_EQUIVALENT
- state (enum):
  - DUPLICATE
  - NOT_DUPLICATE
  - UNKNOWN
- requirements:
  - satisfied[]
  - missing[]
  - failed[]
- evidence_ids[]
- identity_scope:
  - identity_scope_key (nullable)
  - identity_scope_status:
    - SCOPE_VALID
    - SCOPE_INVALID_IDENTITY_NOT_RESOLVED
    - SCOPE_INVALID_CUT_UNDEFINED
    - SCOPE_INVALID_POLICY_MISMATCH
- blockers[]
- confidence (enum):
  - HIGH
  - MEDIUM
  - LOW
  - NONE
- notes (optional, non-authoritative)

Rules:
- Any requirement not satisfied MUST appear in missing or failed.
- failed[] ⇒ state=UNKNOWN unless policy defines a difference-determiner.
- state=UNKNOWN ⇒ confidence=NONE.
- Absence of evidence MUST NOT yield NOT_DUPLICATE.

Duplicate Tiers:
- Tier 1: Full-file cryptographic hash match.
- Tier 2: Video stream hash AND audio stream hash match.
- Tier 3: Content-equivalent same-cut match (see Tier 3 constraints).

────────────────────────────────────────
TIER 3 CONSTRAINTS (LOCKED)
────────────────────────────────────────

Tier 3 requires ALL of:
- identity stop-state = RESOLVED for both files
- same canonical identity (title/year/cut)
- no authoritative conflicts
- runtime within policy-defined tolerance
- N independent local signals (policy-defined)

Independent signals:
- must be from distinct signal classes
- each class counts at most once

If any Tier 3 requirement is missing or failed:
- state MUST be UNKNOWN (never NOT_DUPLICATE)

────────────────────────────────────────
MISLABELOBJECT v1.0 (LOCKED)
────────────────────────────────────────

Purpose:
Represents whether a file is mislabeled by comparing claimed
(descriptive) identity against resolved (authoritative) identity.

Schema:
- schema_version: MislabelObjectSchema:1
- mislabel_object_id
- policy_snapshot_id
- evidence_snapshot_id
- toolchain_manifest_id
- evaluation_timestamp_utc
- file_id
- claimed_identity:
  - claimed_title
  - claimed_year
  - claimed_cut_descriptor
  - claim_source:
    - FILENAME
    - PARENT_FOLDER
    - LIBRARY_PATH_RULE
    - SIDECAR_NFO
    - UNKNOWN
  - parse_confidence:
    - HIGH
    - MEDIUM
    - LOW
    - NONE
  - evidence_ids[]
- resolved_identity_ref:
  - identity_object_id
  - identity_stop_state
  - identity_scope_key (if RESOLVED)
- state:
  - MISLABEL
  - NOT_MISLABEL
  - UNKNOWN
- requirements:
  - satisfied[]
  - missing[]
  - failed[]
- evidence_ids[]
- blockers[]
- confidence
- notes (optional)

Rules:
- identity_stop_state != RESOLVED ⇒ state=UNKNOWN
- parse_confidence != HIGH ⇒ state=UNKNOWN
- affirmative contradiction ⇒ MISLABEL
- exact match ⇒ NOT_MISLABEL
- otherwise ⇒ UNKNOWN
- MISLABEL MUST NOT be emitted without affirmative contradiction.

────────────────────────────────────────
IDENTITYSCOPEKEY (LOCKED)
────────────────────────────────────────

Definition:
identity_scope_key = HASH(identity_object_id || cut_descriptor_id)

Used to gate:
- Tier 3 duplicate classification
- quality consumption for keep-selection
- Tier 3-supported clustering

Validity:
- identity stop-state = RESOLVED
- identity_object_id present
- cut_descriptor_id present
- policy lineage compatible

If invalid:
- Tier 3 forbidden
- quality consumption forbidden
- outputs MUST be UNKNOWN with blockers

────────────────────────────────────────
DUPLICATECLUSTER v1.0 (LOCKED)
────────────────────────────────────────

Purpose:
Represents group-level duplicate structure derived deterministically
from DuplicateObject edges.

Schema:
- schema_version: DuplicateClusterSchema:1
- duplicate_cluster_id
- policy_snapshot_id
- evidence_snapshot_id
- toolchain_manifest_id
- evaluation_timestamp_utc
- identity_scope_key (nullable)
- identity_scope_status
- files[]
- cluster_state:
  - DUPLICATE_CLUSTER_CONFIRMED
  - DUPLICATE_CLUSTER_POSSIBLE
  - UNKNOWN
- basis:
  - TIER_1_ALL
  - TIER_2_ALL
  - TIER_3_SUPPORTED
  - MIXED
- supporting_duplicate_object_ids[]
- missing_requirements[]
- failed_requirements[]
- blockers[]
- confidence
- notes

Rules:
- Construct clusters deterministically from all DuplicateObjects.
- Tier 1 is strictly transitive.
- Tier 2 is transitive when all edges are Tier 2+.
- Tier 3 is NOT transitive unless policy explicitly allows.
- Conflicts or contradictions ⇒ cluster_state=UNKNOWN.

────────────────────────────────────────
CORRECTIONPLAN v1.0 (LOCKED, DRY-RUN ONLY)
────────────────────────────────────────

Purpose:
Proposes reversible, non-destructive corrections.

Schema:
- schema_version: CorrectionPlanSchema:1
- plan_id
- plan_hash
- policy_snapshot_id
- evidence_snapshot_ids[]
- toolchain_manifest_id
- created_timestamp_utc
- dry_run_only (must be true)
- requires_subsystem5_approval (must be true)
- reversibility_statement
- plan_items[]:
  - item_id
  - action_type:
    - PROPOSE_RENAME
    - PROPOSE_MOVE
    - MARK_REDUNDANT
    - GROUP_UNDER_CANONICAL
  - target_file_id
  - proposed_path / proposed_name
  - justification:
    - duplicate_object_ids[]
    - mislabel_object_ids[]
    - evidence_ids[]
  - preconditions[]
  - reversal_recipe
  - collision_check

Forbidden:
- delete
- overwrite
- transcode/remux
- metadata mutation

Violations MUST hard-fail.

────────────────────────────────────────
QUALITY CONSUMPTION RULES (LOCKED)
────────────────────────────────────────

Subsystem 4 may use Subsystem 3 outputs ONLY:
- within valid IdentityScopeKey
- to support redundancy planning

Rules:
- PQ/EC MUST NOT be used as identity evidence.
- UNKNOWN or INDISTINGUISHABLE block automation.
- policy_family_id must match.
- PQ_MONOTONICITY_VIOLATION blocks keep-selection.

────────────────────────────────────────
STOP-STATE COMPLIANCE (LOCKED)
────────────────────────────────────────

All outputs MUST declare exactly one stop-state from:
- RESOLVED
- UNKNOWN
- UNKNOWN_PENDING
- BLOCKED_HUMAN
- CONFLICT
- HALT_CONFLICT
- HALT_STRUCTURAL

Forbidden operations MUST emit UNKNOWN with blockers.
Silence is forbidden.

END OF SUBSYSTEM 4 DESIGN / SPECIFICATION
