# 4b original governance and source evidence

Source: TrueTrace/4b. Duplicate & Mislabel Detection_697e876d-4aa0-8331-bfcc-5b5d3257f764.raw.json. Historical claims only.

## a2dd1339-11ac-4776-8a44-800ee763c5ce

````text
🔒 SUBSYSTEM 4b — DUPLICATE & MISLABEL DETECTION (IMPLEMENTATION)

PROJECT: Aletheia Forensis
SYSTEM: Movie Library Quality Control & Archive System

CHAT ROLE
IMPLEMENTATION ONLY — DESIGN IS FROZEN

This chat is a direct hand-off from Subsystem 4 — Design / Specification (Chat 4).
All design decisions are final and authoritative.
This chat exists only to implement the locked design in code.

PROJECT CHARTER (AUTHORITATIVE)

PURPOSE

This project defines and enforces truth, quality, and correctness for a
personal movie library.

Its purpose is to:

determine what each video file actually contains,

detect and explain errors (mislabels, duplicates, inferior versions),

rank versions by objective playback quality,

produce trusted, reviewable outputs, including a complete movie archive
list (catalog) derived after truth and quality are established.

The system is designed to analyze, explain, and propose — never to silently act.

PRIMARY OBJECTIVES (PRIORITY ORDER)

Establish truth

Enforce correctness

Assess quality

Protect data

Produce trusted outputs

CORE PRINCIPLES (NON-NEGOTIABLE)

Determinism

Evidence over assumption

Safety by design

Human authority

When unsure, the system MUST stop.
Silence or refusal is always preferable to being wrong.

AUTHORITATIVE DESIGN SOURCE

Subsystem 4 — Design / Specification (Chat 4)
Status: COMPLETE and LOCKED

The following artifacts and rules are defined there and MUST be implemented exactly:

Artifacts (v1.0)

DuplicateObject

MislabelObject

DuplicateCluster

CorrectionPlan (dry-run only)

Core Concepts

Tier 1 / Tier 2 / Tier 3 duplicate logic

Requirements accounting (satisfied / missing / failed)

IdentityScopeKey derivation and gating

Deterministic clustering with explicit transitivity rules

Claimed vs resolved identity comparison for mislabels

Deterministic, approval-gated correction plans

IMPLEMENTATION CONSTRAINTS (ABSOLUTE)

❌ NO design changes

❌ NO reinterpretation or “clarification”

❌ NO heuristic invention

❌ NO best-effort or fallback logic

If a true design ambiguity or contradiction is discovered:

STOP implementation immediately

Return to Subsystem 4 Design (Chat 4)

Apply an explicit amendment

Resume implementation only after re-lock

GOVERNANCE REQUIREMENTS (MUST BE ENFORCED)

EvidenceObjects + EvidenceSnapshots are authoritative

PolicySnapshot binding is mandatory

ToolchainManifest binding is mandatory

Schema version enforcement is strict (unknown ⇒ hard-fail)

Stop-state algebra must be respected

Descriptive data (filenames, paths, metadata) is never authoritative

Advisory outputs are non-authoritative

Determinism envelope must be preserved

NON-GOALS (DO NOT IMPLEMENT)

Identity resolution (Subsystem 2)

Quality ranking (Subsystem 3)

Filesystem mutation

Media modification

Auto-correction

IMPLEMENTATION ORDER (RECOMMENDED)

Schema definitions + validators

Deterministic canonicalization + ID derivation

DuplicateObject logic (Tier 1 / 2 / 3)

IdentityScopeKey handling

MislabelObject logic

DuplicateCluster construction

CorrectionPlan generation (dry-run only)

Exhaustive negative tests

READY STATE

Subsystems 1, 2, 3 are complete and trusted

Subsystem 4 design is locked

This chat begins pure implementation

Proceed with code.

THIS IS SUBSYSTEM 4, CHAT 4b. please acknowledge you know what I'm saying
```

## 114a9f7f-5365-424d-92b3-8650c71c178d

````text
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
```

## f6d6f4ad-bbf7-4b1b-81d3-50dc278036cd

````text
def _load_schema(schema_version: str) -> LoadedSchema:
    if schema_version not in SCHEMA_FILES:
        raise SchemaVersionError(f"Unsupported schema_version: {schema_version}")

    fname = SCHEMA_FILES[schema_version]
    data = resources.files("aletheia_forensis.dupe_mislabel.schemas").joinpath(fname).read_text(encoding="utf-8")

    import json
    schema = json.loads(data)

    validator = jsonschema.Draft7Validator(schema)
    return LoadedSchema(schema_version=schema_version, schema=schema, validator=validator)
```

## 3cb55d5a-817b-42df-943d-7546307ebf73

````text
(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel
......F                                                                                                      [100%]
===================================================== FAILURES =====================================================
__________________________ test_validate_artifact_accepts_minimal_duplicate_object_shape ___________________________

    def test_validate_artifact_accepts_minimal_duplicate_object_shape():
        obj = {
            "schema_version": "DuplicateObjectSchema:1",
            "duplicate_object_id": _fake_id("a"),
            "policy_snapshot_id": _fake_id("p"),
            "evidence_snapshot_id": _fake_id("e"),
            "toolchain_manifest_id": _fake_id("t"),
            "evaluation_timestamp_utc": "2026-01-31T00:00:00Z",
            "files": {"file_a_id": _fake_id("1"), "file_b_id": _fake_id("2")},
            "tier": "TIER_1_BYTE_IDENTICAL",
            "state": "UNKNOWN",
            "requirements": {"satisfied": [], "missing": [], "failed": []},
            "evidence_ids": [],
            "identity_scope": {"identity_scope_key": None, "identity_scope_status": "SCOPE_VALID"},
            "blockers": [],
            "confidence": "NONE",
            "stop_state": "UNKNOWN",
        }
    
>       validate_artifact(obj)  # should not raise
        ^^^^^^^^^^^^^^^^^^^^^^

src/aletheia_forensis/tests/test_dupe_mislabel_validate_strict.py:47: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

obj = {'blockers': [], 'confidence': 'NONE', 'duplicate_object_id': 'blake3:aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'evaluation_timestamp_utc': '2026-01-31T00:00:00Z', ...}

    def validate_artifact(obj: Dict[str, Any]) -> None:
        """
        Strict schema enforcement:
        - unknown schema_version => hard-fail
        - jsonschema validation errors => hard-fail
        """
        if "schema_version" not in obj:
            raise SchemaValidationError("Missing required field: schema_version")
    
        schema_version = obj["schema_version"]
        if not isinstance(schema_version, str):
            raise SchemaValidationError("schema_version must be a string")
    
        loaded = _load_schema(schema_version)
    
        errors = sorted(loaded.validator.iter_errors(obj), key=lambda e: e.path)
        if errors:
            msg = "; ".join([f"{'/'.join([str(p) for p in e.path]) or '<root>'}: {e.message}" for e in errors])
>           raise SchemaValidationError(msg)
E           aletheia_forensis.dupe_mislabel.validate.SchemaValidationError: policy_snapshot_id: 'blake3:pppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppp' does not match '^blake3:[0-9a-f]{64}$'; toolchain_manifest_id: 'blake3:tttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttt' does not match '^blake3:[0-9a-f]{64}$'

src/aletheia_forensis/dupe_mislabel/validate.py:66: SchemaValidationError
============================================= short test summary info ==============================================
FAILED src/aletheia_forensis/tests/test_dupe_mislabel_validate_strict.py::test_validate_artifact_accepts_minimal_duplicate_object_shape - aletheia_forensis.dupe_mislabel.validate.SchemaValidationError: policy_snapshot_id: 'blake3:ppppppppppppppppppp...
(1)(deck@steamdeck aletheia-forensis)$ 
```

## 941c6e33-15d6-4615-b148-fe3d6e53282a

````text
(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel_duplicate_object
......                                                                                                       [100%]
(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel
.............                                                                                                [100%]
(deck@steamdeck aletheia-forensis)$ 
```

## 96e7a911-ece1-4588-ad7f-246c5869f917

````text
from __future__ import annotations

from typing import Any

import blake3

from .canonical import canonical_json_bytes


def blake3_id_from_bytes(data: bytes) -> str:
    """
    Compute a blake3 content ID from raw bytes.
    """
    h = blake3.blake3(data).hexdigest()
    return f"blake3:{h}"


def blake3_id_from_obj(obj: Any) -> str:
    """
    Compute a blake3 content ID from a canonicalized object.
    """
    data = canonical_json_bytes(obj)
    return blake3_id_from_bytes(data)
```

## 90ddaf3b-1eb4-424c-994c-64836d7e9ccb

````text
from __future__ import annotations

from dataclasses import dataclass
from typing import List, Optional, Tuple

from .ids import blake3_id_from_obj

STOP_RESOLVED = "RESOLVED"

SCOPE_VALID = "SCOPE_VALID"
SCOPE_INV_ID = "SCOPE_INVALID_IDENTITY_NOT_RESOLVED"
SCOPE_INV_CUT = "SCOPE_INVALID_CUT_UNDEFINED"
SCOPE_INV_POL = "SCOPE_INVALID_POLICY_MISMATCH"


@dataclass(frozen=True)
class IdentityScopeResult:
    identity_scope_key: Optional[str]
    identity_scope_status: str
    blockers: List[str]


def derive_identity_scope_key(
    *,
    identity_stop_state_a: str,
    identity_stop_state_b: str,
    identity_object_id: Optional[str],
    cut_descriptor_id: Optional[str],
    policy_lineage_compatible: bool,
) -> IdentityScopeResult:
    """
    LOCKED (Subsystem 4 Design):

    identity_scope_key = HASH(identity_object_id || cut_descriptor_id)

    Validity:
      - identity stop-state = RESOLVED for both
      - identity_object_id present
      - cut_descriptor_id present
      - policy lineage compatible

    If invalid:
      - Tier 3 forbidden
      - quality consumption forbidden
      - outputs MUST be UNKNOWN with blockers
    """
    if not policy_lineage_compatible:
        return IdentityScopeResult(
            identity_scope_key=None,
            identity_scope_status=SCOPE_INV_POL,
            blockers=["BLOCKER_SCOPE_POLICY_MISMATCH"],
        )

    if identity_stop_state_a != STOP_RESOLVED or identity_stop_state_b != STOP_RESOLVED:
        return IdentityScopeResult(
            identity_scope_key=None,
            identity_scope_status=SCOPE_INV_ID,
            blockers=["BLOCKER_SCOPE_IDENTITY_NOT_RESOLVED"],
        )

    if not identity_object_id:
        return IdentityScopeResult(
            identity_scope_key=None,
            identity_scope_status=SCOPE_INV_ID,
            blockers=["BLOCKER_SCOPE_IDENTITY_OBJECT_ID_MISSING"],
        )

    if not cut_descriptor_id:
        return IdentityScopeResult(
            identity_scope_key=None,
            identity_scope_status=SCOPE_INV_CUT,
            blockers=["BLOCKER_SCOPE_CUT_DESCRIPTOR_ID_MISSING"],
        )

    scope_key = blake3_id_from_obj(
        {"identity_object_id": identity_object_id, "cut_descriptor_id": cut_descriptor_id}
    )
    return IdentityScopeResult(
        identity_scope_key=scope_key,
        identity_scope_status=SCOPE_VALID,
        blockers=[],
    )
```

## 0734024a-2c26-4795-96f4-8504f93d7027

````text
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Sequence

from .identity_scope import derive_identity_scope_key
from .ids import blake3_id_from_obj
from .validate import validate_artifact

STOP_RESOLVED = "RESOLVED"

STATE_MISLABEL = "MISLABEL"
STATE_NOT = "NOT_MISLABEL"
STATE_UNK = "UNKNOWN"

CONF_HIGH = "HIGH"
CONF_NONE = "NONE"

STOP_STATE_RESOLVED = "RESOLVED"
STOP_STATE_UNKNOWN = "UNKNOWN"

# Stable requirement labels (design allows strings; must be deterministic)
REQ_IDENTITY_RESOLVED = "REQ_IDENTITY_STOP_STATE_RESOLVED"
REQ_PARSE_CONF_HIGH = "REQ_PARSE_CONFIDENCE_HIGH"
REQ_RESOLVED_FIELDS_PRESENT = "REQ_RESOLVED_FIELDS_PRESENT"
REQ_COMPARISON_DETERMINATE = "REQ_COMPARISON_DETERMINATE"


@dataclass(frozen=True)
class ResolvedIdentityView:
    """
    Minimal resolved identity view for Mislabel comparison.
    This is authoritative input derived from the referenced IdentityObject.
    """
    resolved_title: Optional[str]
    resolved_year: Optional[int]
    resolved_cut_descriptor: Optional[str]
    cut_descriptor_id: Optional[str]


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _affirmative_contradiction(
    *,
    claimed_title: Optional[str],
    claimed_year: Optional[int],
    claimed_cut_descriptor: Optional[str],
    resolved: ResolvedIdentityView,
) -> bool:
    """
    Affirmative contradiction exists if any claimed (non-null) field differs from
    corresponding resolved field (authoritative).
    """
    if claimed_title is not None and resolved.resolved_title is not None:
        if claimed_title != resolved.resolved_title:
            return True

    if claimed_year is not None and resolved.resolved_year is not None:
        if claimed_year != resolved.resolved_year:
            return True

    # Cut descriptor is optional; only compare when both are non-null
    if claimed_cut_descriptor is not None and resolved.resolved_cut_descriptor is not None:
        if claimed_cut_descriptor != resolved.resolved_cut_descriptor:
            return True

    return False


def _exact_match(
    *,
    claimed_title: Optional[str],
    claimed_year: Optional[int],
    claimed_cut_descriptor: Optional[str],
    resolved: ResolvedIdentityView,
) -> bool:
    """
    Exact match requires all three claimed fields to be present and equal.
    If any claimed field is null, we do NOT treat it as an exact match.
    """
    if claimed_title is None or claimed_year is None or claimed_cut_descriptor is None:
        return False
    if resolved.resolved_title is None or resolved.resolved_year is None or resolved.resolved_cut_descriptor is None:
        return False

    return (
        claimed_title == resolved.resolved_title
        and claimed_year == resolved.resolved_year
        and claimed_cut_descriptor == resolved.resolved_cut_descriptor
    )


def build_mislabel_object(
    *,
    policy_snapshot_id: str,
    evidence_snapshot_id: str,
    toolchain_manifest_id: str,
    file_id: str,
    # claimed identity (descriptive; used only for comparison + display)
    claimed_title: Optional[str],
    claimed_year: Optional[int],
    claimed_cut_descriptor: Optional[str],
    claim_source: str,
    parse_confidence: str,
    claimed_evidence_ids: Optional[Sequence[str]] = None,
    # resolved identity ref (authoritative)
    identity_object_id: Optional[str],
    identity_stop_state: str,
    resolved: Optional[ResolvedIdentityView],
    # policy lineage gate (for identity_scope_key derivation when RESOLVED)
    policy_lineage_compatible: bool,
    # artifact-level evidence link
    evidence_ids: Optional[Sequence[str]] = None,
    notes: Optional[str] = None,
) -> Dict[str, Any]:
    """
    LOCKED rules enforced:

    - identity_stop_state != RESOLVED ⇒ state=UNKNOWN
    - parse_confidence != HIGH ⇒ state=UNKNOWN
    - affirmative contradiction ⇒ MISLABEL
    - exact match ⇒ NOT_MISLABEL
    - otherwise ⇒ UNKNOWN
    - MISLABEL MUST NOT be emitted without affirmative contradiction.
    """
    satisfied: List[str] = []
    missing: List[str] = []
    failed: List[str] = []
    blockers: List[str] = []

    ev_ids = list(evidence_ids) if evidence_ids is not None else []
    claimed_ev_ids = list(claimed_evidence_ids) if claimed_evidence_ids is not None else []

    # Always include resolved_identity_ref.identity_scope_key field (nullable).
    identity_scope_key: Optional[str] = None

    # Gate 1: identity resolved
    if identity_stop_state != STOP_RESOLVED:
        missing.append(REQ_IDENTITY_RESOLVED)
        blockers.append("BLOCKER_IDENTITY_NOT_RESOLVED")
        state = STATE_UNK
    else:
        satisfied.append(REQ_IDENTITY_RESOLVED)

        # Derive scope key (design: only meaningful if RESOLVED)
        scope = derive_identity_scope_key(
            identity_stop_state_a=STOP_RESOLVED,
            identity_stop_state_b=STOP_RESOLVED,
            identity_object_id=identity_object_id,
            cut_descriptor_id=(resolved.cut_descriptor_id if resolved is not None else None),
            policy_lineage_compatible=policy_lineage_compatible,
        )
        identity_scope_key = scope.identity_scope_key
        blockers.extend(scope.blockers)

        # Gate 2: parse confidence high
        if parse_confidence != "HIGH":
            missing.append(REQ_PARSE_CONF_HIGH)
            blockers.append("BLOCKER_PARSE_CONFIDENCE_NOT_HIGH")
            state = STATE_UNK
        else:
            satisfied.append(REQ_PARSE_CONF_HIGH)

            # Gate 3: resolved fields present (required to compare)
            if (
                resolved is None
                or resolved.resolved_title is None
                or resolved.resolved_year is None
                or resolved.resolved_cut_descriptor is None
            ):
                missing.append(REQ_RESOLVED_FIELDS_PRESENT)
                blockers.append("BLOCKER_RESOLVED_FIELDS_MISSING")
                state = STATE_UNK
            else:
                satisfied.append(REQ_RESOLVED_FIELDS_PRESENT)

                # Decide via locked comparison rules
                exact = _exact_match(
                    claimed_title=claimed_title,
                    claimed_year=claimed_year,
                    claimed_cut_descriptor=claimed_cut_descriptor,
                    resolved=resolved,
                )
                contrad = _affirmative_contradiction(
                    claimed_title=claimed_title,
                    claimed_year=claimed_year,
                    claimed_cut_descriptor=claimed_cut_descriptor,
                    resolved=resolved,
                )

                # MISLABEL must only be emitted on affirmative contradiction
                if contrad:
                    satisfied.append(REQ_COMPARISON_DETERMINATE)
                    state = STATE_MISLABEL
                elif exact:
                    satisfied.append(REQ_COMPARISON_DETERMINATE)
                    state = STATE_NOT
                else:
                    # Not exact match, not affirmative contradiction => UNKNOWN
                    missing.append(REQ_COMPARISON_DETERMINATE)
                    state = STATE_UNK

    # Locked rule: state=UNKNOWN ⇒ confidence=NONE
    confidence = CONF_NONE if state == STATE_UNK else CONF_HIGH
    stop_state = STOP_STATE_UNKNOWN if state == STATE_UNK else STOP_STATE_RESOLVED

    core_for_id: Dict[str, Any] = {
        "schema_version": "MislabelObjectSchema:1",
        "policy_snapshot_id": policy_snapshot_id,
        "evidence_snapshot_id": evidence_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "file_id": file_id,
        "claimed_identity": {
            "claimed_title": claimed_title,
            "claimed_year": claimed_year,
            "claimed_cut_descriptor": claimed_cut_descriptor,
            "claim_source": claim_source,
            "parse_confidence": parse_confidence,
            "evidence_ids": claimed_ev_ids,
        },
        "resolved_identity_ref": {
            "identity_object_id": identity_object_id,
            "identity_stop_state": identity_stop_state,
            "identity_scope_key": identity_scope_key,
        },
        "state": state,
        "requirements": {"satisfied": satisfied, "missing": missing, "failed": failed},
        "evidence_ids": ev_ids,
        "blockers": blockers,
        "confidence": confidence,
        "stop_state": stop_state,
    }

    if notes is not None:
        core_for_id["notes"] = notes

    mislabel_object_id = blake3_id_from_obj(core_for_id)

    obj: Dict[str, Any] = dict(core_for_id)
    obj["mislabel_object_id"] = mislabel_object_id
    obj["evaluation_timestamp_utc"] = _now_utc_iso()

    validate_artifact(obj)
    return obj
```

## 6cee118e-3d34-4197-bf04-c003e39fc9ca

````text
(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel_duplicate_cluster
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel
.FF.                                                                                                         [100%]
===================================================== FAILURES =====================================================
____________________________ test_tier2_transitivity_creates_confirmed_cluster_of_three ____________________________

    def test_tier2_transitivity_creates_confirmed_cluster_of_three():
        p = _fake_id("p")
        e = _fake_id("e")
        t = _fake_id("t")
        f1, f2, f3 = _fake_id("1"), _fake_id("2"), _fake_id("3")
    
        ab = build_duplicate_object(
            policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
            file_a_id=f1, file_b_id=f2, tier=TIER_2,
            video_stream_hash_a=_fake_id("v"), video_stream_hash_b=_fake_id("v"),
            audio_stream_hash_a=_fake_id("a"), audio_stream_hash_b=_fake_id("a"),
        )
        bc = build_duplicate_object(
            policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
            file_a_id=f2, file_b_id=f3, tier=TIER_2,
>           video_stream_hash_a=_fake_id("v2"), video_stream_hash_b=_fake_id("v2"),
                                ^^^^^^^^^^^^^^
            audio_stream_hash_a=_fake_id("a2"), audio_stream_hash_b=_fake_id("a2"),
        )

src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py:66: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

ch = 'v2'

    def _fake_id(ch: str) -> str:
>       hexch = format(ord(ch) % 16, "x")
                       ^^^^^^^
E       TypeError: ord() expected a character, but string of length 2 found

src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py:15: TypeError
______________________ test_tier3_bridge_creates_possible_cluster_when_transitivity_disabled _______________________

    def test_tier3_bridge_creates_possible_cluster_when_transitivity_disabled():
        p = _fake_id("p")
        e = _fake_id("e")
        t = _fake_id("t")
    
        # Two confirmed Tier2 clusters: (1,2) and (3,4), bridged by Tier3 (2,3)
        f1, f2, f3, f4 = _fake_id("1"), _fake_id("2"), _fake_id("3"), _fake_id("4")
    
        c12 = build_duplicate_object(
            policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
            file_a_id=f1, file_b_id=f2, tier=TIER_2,
            video_stream_hash_a=_fake_id("v"), video_stream_hash_b=_fake_id("v"),
            audio_stream_hash_a=_fake_id("a"), audio_stream_hash_b=_fake_id("a"),
        )
        c34 = build_duplicate_object(
            policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
            file_a_id=f3, file_b_id=f4, tier=TIER_2,
>           video_stream_hash_a=_fake_id("v2"), video_stream_hash_b=_fake_id("v2"),
                                ^^^^^^^^^^^^^^
            audio_stream_hash_a=_fake_id("a2"), audio_stream_hash_b=_fake_id("a2"),
        )

src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py:101: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

ch = 'v2'

    def _fake_id(ch: str) -> str:
>       hexch = format(ord(ch) % 16, "x")
                       ^^^^^^^
E       TypeError: ord() expected a character, but string of length 2 found

src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py:15: TypeError
============================================= short test summary info ==============================================
FAILED src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py::test_tier2_transitivity_creates_confirmed_cluster_of_three - TypeError: ord() expected a character, but string of length 2 found
FAILED src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py::test_tier3_bridge_creates_possible_cluster_when_transitivity_disabled - TypeError: ord() expected a character, but string of length 2 found
....FF...........                                                                                            [100%]
===================================================== FAILURES =====================================================
____________________________ test_tier2_transitivity_creates_confirmed_cluster_of_three ____________________________

    def test_tier2_transitivity_creates_confirmed_cluster_of_three():
        p = _fake_id("p")
        e = _fake_id("e")
        t = _fake_id("t")
        f1, f2, f3 = _fake_id("1"), _fake_id("2"), _fake_id("3")
    
        ab = build_duplicate_object(
            policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
            file_a_id=f1, file_b_id=f2, tier=TIER_2,
            video_stream_hash_a=_fake_id("v"), video_stream_hash_b=_fake_id("v"),
            audio_stream_hash_a=_fake_id("a"), audio_stream_hash_b=_fake_id("a"),
        )
        bc = build_duplicate_object(
            policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
            file_a_id=f2, file_b_id=f3, tier=TIER_2,
>           video_stream_hash_a=_fake_id("v2"), video_stream_hash_b=_fake_id("v2"),
                                ^^^^^^^^^^^^^^
            audio_stream_hash_a=_fake_id("a2"), audio_stream_hash_b=_fake_id("a2"),
        )

src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py:66: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

ch = 'v2'

    def _fake_id(ch: str) -> str:
>       hexch = format(ord(ch) % 16, "x")
                       ^^^^^^^
E       TypeError: ord() expected a character, but string of length 2 found

src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py:15: TypeError
______________________ test_tier3_bridge_creates_possible_cluster_when_transitivity_disabled _______________________

    def test_tier3_bridge_creates_possible_cluster_when_transitivity_disabled():
        p = _fake_id("p")
        e = _fake_id("e")
        t = _fake_id("t")
    
        # Two confirmed Tier2 clusters: (1,2) and (3,4), bridged by Tier3 (2,3)
        f1, f2, f3, f4 = _fake_id("1"), _fake_id("2"), _fake_id("3"), _fake_id("4")
    
        c12 = build_duplicate_object(
            policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
            file_a_id=f1, file_b_id=f2, tier=TIER_2,
            video_stream_hash_a=_fake_id("v"), video_stream_hash_b=_fake_id("v"),
            audio_stream_hash_a=_fake_id("a"), audio_stream_hash_b=_fake_id("a"),
        )
        c34 = build_duplicate_object(
            policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
            file_a_id=f3, file_b_id=f4, tier=TIER_2,
>           video_stream_hash_a=_fake_id("v2"), video_stream_hash_b=_fake_id("v2"),
                                ^^^^^^^^^^^^^^
            audio_stream_hash_a=_fake_id("a2"), audio_stream_hash_b=_fake_id("a2"),
        )

src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py:101: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

ch = 'v2'

    def _fake_id(ch: str) -> str:
>       hexch = format(ord(ch) % 16, "x")
                       ^^^^^^^
E       TypeError: ord() expected a character, but string of length 2 found

src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py:15: TypeError
============================================= short test summary info ==============================================
FAILED src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py::test_tier2_transitivity_creates_confirmed_cluster_of_three - TypeError: ord() expected a character, but string of length 2 found
FAILED src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py::test_tier3_bridge_creates_possible_cluster_when_transitivity_disabled - TypeError: ord() expected a character, but string of length 2 found
(1)(deck@steamdeck aletheia-forensis)$ 

I just did the files and tests... I don't care if it is lying.
```

## ca1eab95-f416-47d3-b8c6-4093cae22ea0

````text
(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel_correction_plan
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel
..F                                                                                                          [100%]
===================================================== FAILURES =====================================================
_________________________________ test_plan_hash_is_deterministic_and_items_sorted _________________________________

    def test_plan_hash_is_deterministic_and_items_sorted():
        p = _fake_id("p")
        e1 = _fake_id("e1")
        e2 = _fake_id("e2")
        t = _fake_id("t")
    
        items = [
            PlanItemInput(
                action_type="MARK_REDUNDANT",
                target_file_id=_fake_id("fileB"),
                duplicate_object_ids=[_fake_id("d2"), _fake_id("d1")],
            ),
            PlanItemInput(
                action_type="PROPOSE_RENAME",
                target_file_id=_fake_id("fileA"),
                proposed_name="Movie (2001) [Theatrical].mkv",
                mislabel_object_ids=[_fake_id("m1")],
            ),
        ]
    
>       a = build_correction_plan(
            policy_snapshot_id=p,
            evidence_snapshot_ids=[e2, e1],  # intentionally unsorted
            toolchain_manifest_id=t,
            plan_items=items,
            reversibility_statement="All actions are reversible by restoring prior names/paths.",
        )

src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py:83: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/dupe_mislabel/correction_plan.py:150: in build_correction_plan
    validate_artifact(obj)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

obj = {'created_timestamp_utc': '2026-02-01T00:38:08Z', 'dry_run_only': True, 'evidence_snapshot_ids': ['blake3:666666666666...77777777777777777777777'], 'plan_hash': 'blake3:4eb995a66721c66048a838be37e7db13592b01f60a5590bdb09746de273b765d', ...}

    def validate_artifact(obj: Dict[str, Any]) -> None:
        """
        Strict schema enforcement:
        - unknown schema_version => hard-fail
        - jsonschema validation errors => hard-fail
        """
        if "schema_version" not in obj:
            raise SchemaValidationError("Missing required field: schema_version")
    
        schema_version = obj["schema_version"]
        if not isinstance(schema_version, str):
            raise SchemaValidationError("schema_version must be a string")
    
        loaded = _load_schema(schema_version)
    
        errors = sorted(loaded.validator.iter_errors(obj), key=lambda e: e.path)
        if errors:
            msg = "; ".join([f"{'/'.join([str(p) for p in e.path]) or '<root>'}: {e.message}" for e in errors])
>           raise SchemaValidationError(msg)
E           aletheia_forensis.dupe_mislabel.validate.SchemaValidationError: <root>: 'stop_state' is a required property; plan_items/0/collision_check: 'MUST_CHECK_NO_EXISTING_TARGET_COLLISION' is not of type 'object'; plan_items/0/proposed_path: None is not of type 'string'; plan_items/1/collision_check: 'MUST_CHECK_NO_EXISTING_TARGET_COLLISION' is not of type 'object'; plan_items/1/proposed_name: None is not of type 'string'; plan_items/1/proposed_path: None is not of type 'string'

src/aletheia_forensis/dupe_mislabel/validate.py:66: SchemaValidationError
============================================= short test summary info ==============================================
FAILED src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py::test_plan_hash_is_deterministic_and_items_sorted - aletheia_forensis.dupe_mislabel.validate.SchemaValidationError: <root>: 'stop_state' is a required property; pl...
.....F..............                                                                                         [100%]
===================================================== FAILURES =====================================================
_________________________________ test_plan_hash_is_deterministic_and_items_sorted _________________________________

    def test_plan_hash_is_deterministic_and_items_sorted():
        p = _fake_id("p")
        e1 = _fake_id("e1")
        e2 = _fake_id("e2")
        t = _fake_id("t")
    
        items = [
            PlanItemInput(
                action_type="MARK_REDUNDANT",
                target_file_id=_fake_id("fileB"),
                duplicate_object_ids=[_fake_id("d2"), _fake_id("d1")],
            ),
            PlanItemInput(
                action_type="PROPOSE_RENAME",
                target_file_id=_fake_id("fileA"),
                proposed_name="Movie (2001) [Theatrical].mkv",
                mislabel_object_ids=[_fake_id("m1")],
            ),
        ]
    
>       a = build_correction_plan(
            policy_snapshot_id=p,
            evidence_snapshot_ids=[e2, e1],  # intentionally unsorted
            toolchain_manifest_id=t,
            plan_items=items,
            reversibility_statement="All actions are reversible by restoring prior names/paths.",
        )

src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py:83: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/dupe_mislabel/correction_plan.py:150: in build_correction_plan
    validate_artifact(obj)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

obj = {'created_timestamp_utc': '2026-02-01T00:38:09Z', 'dry_run_only': True, 'evidence_snapshot_ids': ['blake3:666666666666...77777777777777777777777'], 'plan_hash': 'blake3:4eb995a66721c66048a838be37e7db13592b01f60a5590bdb09746de273b765d', ...}

    def validate_artifact(obj: Dict[str, Any]) -> None:
        """
        Strict schema enforcement:
        - unknown schema_version => hard-fail
        - jsonschema validation errors => hard-fail
        """
        if "schema_version" not in obj:
            raise SchemaValidationError("Missing required field: schema_version")
    
        schema_version = obj["schema_version"]
        if not isinstance(schema_version, str):
            raise SchemaValidationError("schema_version must be a string")
    
        loaded = _load_schema(schema_version)
    
        errors = sorted(loaded.validator.iter_errors(obj), key=lambda e: e.path)
        if errors:
            msg = "; ".join([f"{'/'.join([str(p) for p in e.path]) or '<root>'}: {e.message}" for e in errors])
>           raise SchemaValidationError(msg)
E           aletheia_forensis.dupe_mislabel.validate.SchemaValidationError: <root>: 'stop_state' is a required property; plan_items/0/collision_check: 'MUST_CHECK_NO_EXISTING_TARGET_COLLISION' is not of type 'object'; plan_items/0/proposed_path: None is not of type 'string'; plan_items/1/collision_check: 'MUST_CHECK_NO_EXISTING_TARGET_COLLISION' is not of type 'object'; plan_items/1/proposed_name: None is not of type 'string'; plan_items/1/proposed_path: None is not of type 'string'

src/aletheia_forensis/dupe_mislabel/validate.py:66: SchemaValidationError
============================================= short test summary info ==============================================
FAILED src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py::test_plan_hash_is_deterministic_and_items_sorted - aletheia_forensis.dupe_mislabel.validate.SchemaValidationError: <root>: 'stop_state' is a required property; pl...
(1)(deck@steamdeck aletheia-forensis)$ 
```

## 809f6f46-e931-44cb-b9ec-b8c158c89ba7

````text
(1)(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel_correction_plan 
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel
..F                                                                                                          [100%]
===================================================== FAILURES =====================================================
_________________________________ test_plan_hash_is_deterministic_and_items_sorted _________________________________

    def test_plan_hash_is_deterministic_and_items_sorted():
        p = _fake_id("p")
        e1 = _fake_id("e1")
        e2 = _fake_id("e2")
        t = _fake_id("t")
    
        items = [
            PlanItemInput(
                action_type="MARK_REDUNDANT",
                target_file_id=_fake_id("fileB"),
                duplicate_object_ids=[_fake_id("d2"), _fake_id("d1")],
            ),
            PlanItemInput(
                action_type="PROPOSE_RENAME",
                target_file_id=_fake_id("fileA"),
                proposed_name="Movie (2001) [Theatrical].mkv",
                mislabel_object_ids=[_fake_id("m1")],
            ),
        ]
    
>       a = build_correction_plan(
            policy_snapshot_id=p,
            evidence_snapshot_ids=[e2, e1],  # intentionally unsorted
            toolchain_manifest_id=t,
            plan_items=items,
            reversibility_statement="All actions are reversible by restoring prior names/paths.",
        )

src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py:83: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/dupe_mislabel/correction_plan.py:132: in build_correction_plan
    validate_artifact(obj)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

obj = {'created_timestamp_utc': '2026-02-01T00:41:17Z', 'dry_run_only': True, 'evidence_snapshot_ids': ['blake3:666666666666...77777777777777777777777'], 'plan_hash': 'blake3:697eea043d7437a89650fe2b414da67c542abea09cb5962a8aeb886c8c0deaef', ...}

    def validate_artifact(obj: Dict[str, Any]) -> None:
        """
        Strict schema enforcement:
        - unknown schema_version => hard-fail
        - jsonschema validation errors => hard-fail
        """
        if "schema_version" not in obj:
            raise SchemaValidationError("Missing required field: schema_version")
    
        schema_version = obj["schema_version"]
        if not isinstance(schema_version, str):
            raise SchemaValidationError("schema_version must be a string")
    
        loaded = _load_schema(schema_version)
    
        errors = sorted(loaded.validator.iter_errors(obj), key=lambda e: e.path)
        if errors:
            msg = "; ".join([f"{'/'.join([str(p) for p in e.path]) or '<root>'}: {e.message}" for e in errors])
>           raise SchemaValidationError(msg)
E           aletheia_forensis.dupe_mislabel.validate.SchemaValidationError: plan_items/0/collision_check: Additional properties are not allowed ('type' was unexpected); plan_items/0/collision_check: 'performed' is a required property; plan_items/0/collision_check: 'collision_detected' is a required property; plan_items/0/collision_check: 'details' is a required property; plan_items/0/reversal_recipe: {'type': 'RESTORE_PREVIOUS_PATH_AND_NAME'} is not of type 'string'; plan_items/1/collision_check: Additional properties are not allowed ('type' was unexpected); plan_items/1/collision_check: 'performed' is a required property; plan_items/1/collision_check: 'collision_detected' is a required property; plan_items/1/collision_check: 'details' is a required property; plan_items/1/reversal_recipe: {'type': 'RESTORE_PREVIOUS_PATH_AND_NAME'} is not of type 'string'

src/aletheia_forensis/dupe_mislabel/validate.py:66: SchemaValidationError
============================================= short test summary info ==============================================
FAILED src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py::test_plan_hash_is_deterministic_and_items_sorted - aletheia_forensis.dupe_mislabel.validate.SchemaValidationError: plan_items/0/collision_check: Additional proper...
.....F..............                                                                                         [100%]
===================================================== FAILURES =====================================================
_________________________________ test_plan_hash_is_deterministic_and_items_sorted _________________________________

    def test_plan_hash_is_deterministic_and_items_sorted():
        p = _fake_id("p")
        e1 = _fake_id("e1")
        e2 = _fake_id("e2")
        t = _fake_id("t")
    
        items = [
            PlanItemInput(
                action_type="MARK_REDUNDANT",
                target_file_id=_fake_id("fileB"),
                duplicate_object_ids=[_fake_id("d2"), _fake_id("d1")],
            ),
            PlanItemInput(
                action_type="PROPOSE_RENAME",
                target_file_id=_fake_id("fileA"),
                proposed_name="Movie (2001) [Theatrical].mkv",
                mislabel_object_ids=[_fake_id("m1")],
            ),
        ]
    
>       a = build_correction_plan(
            policy_snapshot_id=p,
            evidence_snapshot_ids=[e2, e1],  # intentionally unsorted
            toolchain_manifest_id=t,
            plan_items=items,
            reversibility_statement="All actions are reversible by restoring prior names/paths.",
        )

src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py:83: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/dupe_mislabel/correction_plan.py:132: in build_correction_plan
    validate_artifact(obj)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

obj = {'created_timestamp_utc': '2026-02-01T00:41:18Z', 'dry_run_only': True, 'evidence_snapshot_ids': ['blake3:666666666666...77777777777777777777777'], 'plan_hash': 'blake3:697eea043d7437a89650fe2b414da67c542abea09cb5962a8aeb886c8c0deaef', ...}

    def validate_artifact(obj: Dict[str, Any]) -> None:
        """
        Strict schema enforcement:
        - unknown schema_version => hard-fail
        - jsonschema validation errors => hard-fail
        """
        if "schema_version" not in obj:
            raise SchemaValidationError("Missing required field: schema_version")
    
        schema_version = obj["schema_version"]
        if not isinstance(schema_version, str):
            raise SchemaValidationError("schema_version must be a string")
    
        loaded = _load_schema(schema_version)
    
        errors = sorted(loaded.validator.iter_errors(obj), key=lambda e: e.path)
        if errors:
            msg = "; ".join([f"{'/'.join([str(p) for p in e.path]) or '<root>'}: {e.message}" for e in errors])
>           raise SchemaValidationError(msg)
E           aletheia_forensis.dupe_mislabel.validate.SchemaValidationError: plan_items/0/collision_check: Additional properties are not allowed ('type' was unexpected); plan_items/0/collision_check: 'performed' is a required property; plan_items/0/collision_check: 'collision_detected' is a required property; plan_items/0/collision_check: 'details' is a required property; plan_items/0/reversal_recipe: {'type': 'RESTORE_PREVIOUS_PATH_AND_NAME'} is not of type 'string'; plan_items/1/collision_check: Additional properties are not allowed ('type' was unexpected); plan_items/1/collision_check: 'performed' is a required property; plan_items/1/collision_check: 'collision_detected' is a required property; plan_items/1/collision_check: 'details' is a required property; plan_items/1/reversal_recipe: {'type': 'RESTORE_PREVIOUS_PATH_AND_NAME'} is not of type 'string'

src/aletheia_forensis/dupe_mislabel/validate.py:66: SchemaValidationError
============================================= short test summary info ==============================================
FAILED src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py::test_plan_hash_is_deterministic_and_items_sorted - aletheia_forensis.dupe_mislabel.validate.SchemaValidationError: plan_items/0/collision_check: Additional proper...
(1)(deck@steamdeck aletheia-forensis)$ 
```

## 892f08a7-3f2b-46b6-ace1-0a429f834a17

````text
(1)(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel_correction_plan 
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel
...                                                                                                          [100%]
....................                                                                                         [100%]
(deck@steamdeck aletheia-forensis)$ 
```

