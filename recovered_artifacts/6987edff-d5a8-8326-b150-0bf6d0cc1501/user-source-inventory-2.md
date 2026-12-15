# Actual source and schema inventory, part 2

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9f. AI Operator _ Library Doctor_6987edff-d5a8-8326-b150-0bf6d0cc1501.raw.json` (blob `d778f0ae8f338e553075acd2a36af971ea54748f`); Markdown blob `2d97cc609027de25fa63279558e32ae89eb0c6b3`. Historical evidence only, not new authorization or runtime certification.

## Source user message `74d3d089-e4c0-4ce0-b642-344982822c69`

doesn't all fit 

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Sequence, Tuple

from .ids import blake3_id_from_obj
from .validate import validate_artifact


# ─────────────────────────────────────────────
# Locked enums (as strings)
# ─────────────────────────────────────────────

TIER_1 = "TIER_1_BYTE_IDENTICAL"
TIER_2 = "TIER_2_STREAM_IDENTICAL"
TIER_3 = "TIER_3_CONTENT_EQUIVALENT"

STATE_DUP = "DUPLICATE"
STATE_NOT = "NOT_DUPLICATE"
STATE_UNK = "UNKNOWN"

CONF_HIGH = "HIGH"
CONF_MED = "MEDIUM"
CONF_LOW = "LOW"
CONF_NONE = "NONE"

SCOPE_VALID = "SCOPE_VALID"
SCOPE_INV_ID = "SCOPE_INVALID_IDENTITY_NOT_RESOLVED"
SCOPE_INV_CUT = "SCOPE_INVALID_CUT_UNDEFINED"
SCOPE_INV_POL = "SCOPE_INVALID_POLICY_MISMATCH"

STOP_RESOLVED = "RESOLVED"
STOP_UNKNOWN = "UNKNOWN"


# ─────────────────────────────────────────────
# Requirement labels (design does not define strings; labels must be stable)
# ─────────────────────────────────────────────

REQ_T1_HASH_A = "REQ_TIER1_FILE_HASH_A_PRESENT"
REQ_T1_HASH_B = "REQ_TIER1_FILE_HASH_B_PRESENT"

REQ_T2_VHASH_A = "REQ_TIER2_VIDEO_HASH_A_PRESENT"
REQ_T2_VHASH_B = "REQ_TIER2_VIDEO_HASH_B_PRESENT"
REQ_T2_AHASH_A = "REQ_TIER2_AUDIO_HASH_A_PRESENT"
REQ_T2_AHASH_B = "REQ_TIER2_AUDIO_HASH_B_PRESENT"

REQ_T3_ID_RESOLVED = "REQ_TIER3_IDENTITY_RESOLVED_BOTH"
REQ_T3_SAME_CANON = "REQ_TIER3_SAME_CANONICAL_IDENTITY"
REQ_T3_NO_CONFLICT = "REQ_TIER3_NO_AUTHORITATIVE_CONFLICTS"
REQ_T3_RUNTIME_TOL = "REQ_TIER3_RUNTIME_WITHIN_TOLERANCE"
REQ_T3_SIGNALS = "REQ_TIER3_INDEPENDENT_SIGNALS_MET"


# ─────────────────────────────────────────────
# Tier 3 input contract (no heuristics; caller provides policy-evaluated booleans)
# ─────────────────────────────────────────────

@dataclass(frozen=True)
class Tier3Inputs:
    """
    Tier 3 requires ALL of:
      - identity stop-state = RESOLVED for both files
      - same canonical identity (title/year/cut)
      - no authoritative conflicts
      - runtime within policy-defined tolerance
      - N independent local signals (policy-defined), from distinct classes

    This builder does NOT invent those signals or policies.
    It only consumes already-evaluated booleans.
    """
    identity_resolved_both: bool
    same_canonical_identity: bool
    no_authoritative_conflicts: bool
    runtime_within_tolerance: bool
    independent_signals_met: bool


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _sorted_pair(a: str, b: str) -> Tuple[str, str]:
    return (a, b) if a <= b else (b, a)


def derive_identity_scope(
    *,
    identity_stop_state_a: str,
    identity_stop_state_b: str,
    identity_object_id: Optional[str],
    cut_descriptor_id: Optional[str],
    policy_lineage_compatible: bool,
) -> Tuple[Optional[str], str, List[str]]:
    """
    Implements the locked IdentityScopeKey validity rules.

    identity_scope_key = HASH(identity_object_id || cut_descriptor_id)

    Validity:
      - identity stop-state = RESOLVED (for the pair)
      - identity_object_id present
      - cut_descriptor_id present
      - policy lineage compatible

    If invalid:
      - Tier 3 forbidden (enforced in build)
      - quality consumption forbidden (later)
      - outputs MUST be UNKNOWN with blockers (enforced in Tier 3 path)
    """
    blockers: List[str] = []

    if not policy_lineage_compatible:
        return (None, SCOPE_INV_POL, ["BLOCKER_SCOPE_POLICY_MISMATCH"])

    if identity_stop_state_a != STOP_RESOLVED or identity_stop_state_b != STOP_RESOLVED:
        return (None, SCOPE_INV_ID, ["BLOCKER_SCOPE_IDENTITY_NOT_RESOLVED"])

    if not identity_object_id:
        return (None, SCOPE_INV_ID, ["BLOCKER_SCOPE_IDENTITY_OBJECT_ID_MISSING"])

    if not cut_descriptor_id:
        return (None, SCOPE_INV_CUT, ["BLOCKER_SCOPE_CUT_DESCRIPTOR_ID_MISSING"])

    scope_key = blake3_id_from_obj(
        {"identity_object_id": identity_object_id, "cut_descriptor_id": cut_descriptor_id}
    )
    return (scope_key, SCOPE_VALID, blockers)


def build_duplicate_object(
    *,
    policy_snapshot_id: str,
    evidence_snapshot_id: str,
    toolchain_manifest_id: str,
    file_a_id: str,
    file_b_id: str,
    tier: str,
    # Tier 1 evidence (authoritative)
    file_hash_a: Optional[str] = None,
    file_hash_b: Optional[str] = None,
    # Tier 2 evidence (authoritative)
    video_stream_hash_a: Optional[str] = None,
    video_stream_hash_b: Optional[str] = None,
    audio_stream_hash_a: Optional[str] = None,
    audio_stream_hash_b: Optional[str] = None,
    # Tier 3 gating + evaluated requirements
    tier3: Optional[Tier3Inputs] = None,
    identity_stop_state_a: str = STOP_UNKNOWN,
    identity_stop_state_b: str = STOP_UNKNOWN,
    identity_object_id: Optional[str] = None,
    cut_descriptor_id: Optional[str] = None,
    policy_lineage_compatible: bool = True,
    # Evidence linkage (authoritative IDs only)
    evidence_ids: Optional[Sequence[str]] = None,
) -> Dict[str, Any]:
    """
    Deterministic DuplicateObject builder.

    Locked rules enforced:
    - Any requirement not satisfied MUST appear in missing or failed.
    - failed[] ⇒ state=UNKNOWN (we do not implement any policy "difference-determiner" here)
    - state=UNKNOWN ⇒ confidence=NONE
    - Absence of evidence MUST NOT yield NOT_DUPLICATE.
    - Tier 3: missing/failed ⇒ UNKNOWN, never NOT_DUPLICATE.
    """
    if tier not in (TIER_1, TIER_2, TIER_3):
        raise ValueError(f"Unsupported tier: {tier}")

    satisfied: List[str] = []
    missing: List[str] = []
    failed: List[str] = []
    blockers: List[str] = []

    ev_ids = list(evidence_ids) if evidence_ids is not None else []

    fa, fb = _sorted_pair(file_a_id, file_b_id)

    # identity_scope is always present in schema
    # For Tier 1/2, scope is not used for gating; we still emit a consistent structure.
    identity_scope_key: Optional[str] = None
    identity_scope_status: str = SCOPE_VALID

    if tier == TIER_3:
        identity_scope_key, identity_scope_status, scope_blockers = derive_identity_scope(
            identity_stop_state_a=identity_stop_state_a,
            identity_stop_state_b=identity_stop_state_b,
            identity_object_id=identity_object_id,
            cut_descriptor_id=cut_descriptor_id,
            policy_lineage_compatible=policy_lineage_compatible,
        )
        blockers.extend(scope_blockers)

    # Decide per tier
    state = STATE_UNK

    if tier == TIER_1:
        if file_hash_a is None:
            missing.append(REQ_T1_HASH_A)
        else:
            satisfied.append(REQ_T1_HASH_A)

        if file_hash_b is None:
            missing.append(REQ_T1_HASH_B)
        else:
            satisfied.append(REQ_T1_HASH_B)

        if not missing and not failed:
            state = STATE_DUP if file_hash_a == file_hash_b else STATE_NOT

    elif tier == TIER_2:
        for val, req in [
            (video_stream_hash_a, REQ_T2_VHASH_A),
            (video_stream_hash_b, REQ_T2_VHASH_B),
            (audio_stream_hash_a, REQ_T2_AHASH_A),
            (audio_stream_hash_b, REQ_T2_AHASH_B),
        ]:
            if val is None:
                missing.append(req)
            else:
                satisfied.append(req)

        if not missing and not failed:
            same_video = (video_stream_hash_a == video_stream_hash_b)
            same_audio = (audio_stream_hash_a == audio_stream_hash_b)
            state = STATE_DUP if (same_video and same_audio) else STATE_NOT

    else:  # tier == TIER_3
        # Tier 3 is forbidden if scope invalid; must produce UNKNOWN with blockers.
        if identity_scope_status != SCOPE_VALID:
            missing.extend([REQ_T3_ID_RESOLVED, REQ_T3_SAME_CANON, REQ_T3_NO_CONFLICT, REQ_T3_RUNTIME_TOL, REQ_T3_SIGNALS])
            # state remains UNKNOWN
        else:
            if tier3 is None:
                missing.extend([REQ_T3_ID_RESOLVED, REQ_T3_SAME_CANON, REQ_T3_NO_CONFLICT, REQ_T3_RUNTIME_TOL, REQ_T3_SIGNALS])
            else:
                # Each Tier 3 requirement must be satisfied or missing/failed.
                # We do not have a "failed" notion for these booleans here; caller must map hard failures
                # to "failed" in a future extension. In this step, false => missing.
                if tier3.identity_resolved_both:
                    satisfied.append(REQ_T3_ID_RESOLVED)
                else:
                    missing.append(REQ_T3_ID_RESOLVED)

                if tier3.same_canonical_identity:
                    satisfied.append(REQ_T3_SAME_CANON)
                else:
                    missing.append(REQ_T3_SAME_CANON)

                if tier3.no_authoritative_conflicts:
                    satisfied.append(REQ_T3_NO_CONFLICT)
                else:
                    missing.append(REQ_T3_NO_CONFLICT)

                if tier3.runtime_within_tolerance:
                    satisfied.append(REQ_T3_RUNTIME_TOL)
                else:
                    missing.append(REQ_T3_RUNTIME_TOL)

=== dupe_mislabel/mislabel_object.py ===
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
=== dupe_mislabel/duplicate_cluster.py ===
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Dict, Iterable, List, Optional, Sequence, Set, Tuple

from .validate import validate_artifact
from .ids import blake3_id_from_obj

# Tier enums (must match DuplicateObject)
TIER_1 = "TIER_1_BYTE_IDENTICAL"
TIER_2 = "TIER_2_STREAM_IDENTICAL"
TIER_3 = "TIER_3_CONTENT_EQUIVALENT"

STATE_DUP = "DUPLICATE"
STATE_NOT = "NOT_DUPLICATE"
STATE_UNK = "UNKNOWN"

# Cluster enums (locked)
CLUSTER_CONFIRMED = "DUPLICATE_CLUSTER_CONFIRMED"
CLUSTER_POSSIBLE = "DUPLICATE_CLUSTER_POSSIBLE"
CLUSTER_UNKNOWN = "UNKNOWN"

BASIS_T1 = "TIER_1_ALL"
BASIS_T2 = "TIER_2_ALL"
BASIS_T3 = "TIER_3_SUPPORTED"
BASIS_MIXED = "MIXED"

# Identity scope status (must match schema)
SCOPE_VALID = "SCOPE_VALID"
SCOPE_INV_ID = "SCOPE_INVALID_IDENTITY_NOT_RESOLVED"
SCOPE_INV_CUT = "SCOPE_INVALID_CUT_UNDEFINED"
SCOPE_INV_POL = "SCOPE_INVALID_POLICY_MISMATCH"

STOP_RESOLVED = "RESOLVED"
STOP_UNKNOWN = "UNKNOWN"

CONF_HIGH = "HIGH"
CONF_MED = "MEDIUM"
CONF_NONE = "NONE"


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _sorted_pair(a: str, b: str) -> Tuple[str, str]:
    return (a, b) if a <= b else (b, a)


class _DSU:
    def __init__(self) -> None:
        self.parent: dict[str, str] = {}
        self.rank: dict[str, int] = {}

    def add(self, x: str) -> None:
        if x not in self.parent:
            self.parent[x] = x
            self.rank[x] = 0

    def find(self, x: str) -> str:
        self.add(x)
        p = self.parent[x]
        if p != x:
            self.parent[x] = self.find(p)
        return self.parent[x]

    def union(self, a: str, b: str) -> None:
        ra = self.find(a)
        rb = self.find(b)
        if ra == rb:
            return
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1

    def groups(self) -> dict[str, List[str]]:
        out: dict[str, List[str]] = {}
        for x in list(self.parent.keys()):
            r = self.find(x)
            out.setdefault(r, []).append(x)
        for k in out:
            out[k].sort()
        return out


@dataclass(frozen=True)
class ClusterBuildPolicy:
    """
    Policy inputs needed for locked behavior.
    - Tier 3 transitivity is forbidden unless explicitly allowed.
    """
    allow_tier3_transitivity: bool = False


def build_duplicate_clusters(
    *,
    policy_snapshot_id: str,
    evidence_snapshot_id: str,
    toolchain_manifest_id: str,
    duplicate_objects: Sequence[Dict[str, Any]],
    policy: ClusterBuildPolicy,
) -> List[Dict[str, Any]]:
    """
    Deterministically construct DuplicateClusters from DuplicateObject edges.

    Strategy:
    1) Build confirmed components using DUPLICATE edges from Tier 1 and Tier 2 (Tier 2+).
       - Tier 1 strictly transitive.
       - Tier 2 transitive when all edges are Tier 2+ (Tier 1 counts as Tier 2+).
    2) Handle Tier 3 edges:
       - If allow_tier3_transitivity: Tier 3 DUPLICATE edges also union components.
       - Else: Tier 3 edges can:
         a) augment an existing confirmed component if both endpoints are inside it (basis becomes MIXED)
         b) propose a POSSIBLE cluster bridging two confirmed components (basis=TIER_3_SUPPORTED)
         c) if identity scope invalid on the Tier 3 edge: emit UNKNOWN pair-cluster with blockers
    3) Conflicts/contradictions: any NOT_DUPLICATE (Tier 1/2/3) between members of a cluster ⇒ cluster UNKNOWN.

    Returns: list of DuplicateCluster objects (schema-valid), deterministic order by duplicate_cluster_id.
    """
    # Index objects we care about
    dup_edges: List[Dict[str, Any]] = []
    not_edges: List[Tuple[str, str, str]] = []  # (a, b, duplicate_object_id)

    all_files: Set[str] = set()

    for d in duplicate_objects:
        # minimal field expectations (schema already exists; but do not require caller validated)
        files = d.get("files", {})
        a = files.get("file_a_id")
        b = files.get("file_b_id")
        if not isinstance(a, str) or not isinstance(b, str):
            continue

        a, b = _sorted_pair(a, b)
        all_files.add(a)
        all_files.add(b)

        st = d.get("state")
        if st == STATE_DUP:
            dup_edges.append(d)
        elif st == STATE_NOT:
            doid = d.get("duplicate_object_id", "")
            not_edges.append((a, b, str(doid)))

    # Build DSU from Tier1/Tier2 DUPLICATE edges
    dsu = _DSU()
    for f in all_files:
        dsu.add(f)

    def tier_is_2plus(t: str) -> bool:
        return t in (TIER_1, TIER_2)

    def tier_is_3(t: str) -> bool:
        return t == TIER_3

    # Union Tier 1 and Tier 2 edges
    for e in dup_edges:
        tier = e.get("tier")
        if tier_is_2plus(tier):
            fa = e["files"]["file_a_id"]
            fb = e["files"]["file_b_id"]
            a, b = _sorted_pair(fa, fb)
            dsu.union(a, b)

    # Optionally union Tier 3 edges if policy allows transitivity
    if policy.allow_tier3_transitivity:
        for e in dup_edges:
            if tier_is_3(e.get("tier")):
                fa = e["files"]["file_a_id"]
                fb = e["files"]["file_b_id"]
                a, b = _sorted_pair(fa, fb)
                dsu.union(a, b)

    base_groups = dsu.groups()

    # Helper: map file -> base component root
    file_to_root: dict[str, str] = {}
    for root, members in base_groups.items():
        for m in members:
            file_to_root[m] = root

    # Collect supporting DUPLICATE edges per base group (for Tier 1/2 basis determination)
    base_support_ids: dict[str, List[str]] = {r: [] for r in base_groups.keys()}
    base_support_tiers: dict[str, Set[str]] = {r: set() for r in base_groups.keys()}

    for e in dup_edges:
        fa = e["files"]["file_a_id"]
        fb = e["files"]["file_b_id"]
        a, b = _sorted_pair(fa, fb)
        ra = file_to_root.get(a)
        rb = file_to_root.get(b)
        if ra is None or rb is None or ra != rb:
            continue
        doid = str(e.get("duplicate_object_id"))
        base_support_ids[ra].append(doid)
        base_support_tiers[ra].add(str(e.get("tier")))

    # Deterministic sort supporting ids
    for r in base_support_ids:
        base_support_ids[r] = sorted(set(base_support_ids[r]))

    clusters: List[Dict[str, Any]] = []

    def _basis_for_tiers(tiers: Set[str]) -> str:
        if tiers and tiers.issubset({TIER_1}):
            return BASIS_T1
        if tiers and tiers.issubset({TIER_1, TIER_2}):
            return BASIS_T2
        if tiers == {TIER_3}:
            return BASIS_T3
        return BASIS_MIXED

    def _cluster_core(
        *,
        identity_scope_key: Optional[str],
        identity_scope_status: str,
        files: List[str],
        cluster_state: str,
        basis: str,
        supporting_ids: List[str],
        missing_reqs: List[str],
        failed_reqs: List[str],
        blockers: List[str],
        confidence: str,
        stop_state: str,
        notes: Optional[str] = None,
    ) -> Dict[str, Any]:
        core: Dict[str, Any] = {
            "schema_version": "DuplicateClusterSchema:1",
            "policy_snapshot_id": policy_snapshot_id,
            "evidence_snapshot_id": evidence_snapshot_id,
            "toolchain_manifest_id": toolchain_manifest_id,
            "identity_scope_key": identity_scope_key,
            "identity_scope_status": identity_scope_status,
            "files": files,
            "cluster_state": cluster_state,
            "basis": basis,
            "supporting_duplicate_object_ids": supporting_ids,
            "missing_requirements": missing_reqs,
            "failed_requirements": failed_reqs,
            "blockers": blockers,
            "confidence": confidence,
            "stop_state": stop_state,
        }
        if notes is not None:
            core["notes"] = notes
        return core

    # Build confirmed clusters from base groups (size>=2)
    # identity_scope_key is nullable; for Tier 1/2 clusters it is not used here => set None
    for root, members in base_groups.items():
        if len(members) < 2:
            continue
        tiers = base_support_tiers[root]
        basis = _basis_for_tiers(tiers)
        core = _cluster_core(
            identity_scope_key=None,
            identity_scope_status=SCOPE_VALID,
            files=members,
            cluster_state=CLUSTER_CONFIRMED,
            basis=basis,
            supporting_ids=base_support_ids[root],
            missing_reqs=[],
            failed_reqs=[],
            blockers=[],
            confidence=CONF_HIGH,
            stop_state=STOP_RESOLVED,
        )
        cluster_id = blake3_id_from_obj(core)
        obj = dict(core)
        obj["duplicate_cluster_id"] = cluster_id
        obj["evaluation_timestamp_utc"] = _now_utc_iso()
        validate_artifact(obj)
        clusters.append(obj)

    # Index confirmed clusters by root for augmentation
    root_to_cluster_idx: dict[str, int] = {}
    for i, c in enumerate(clusters):
        if c["cluster_state"] != CLUSTER_CONFIRMED:
            continue
        # Use first file to find root
        f0 = c["files"][0]
        root_to_cluster_idx[file_to_root[f0]] = i

    # Process Tier 3 edges when transitivity is NOT allowed:
    # - augment confirmed clusters when endpoints already inside
    # - propose bridge clusters when endpoints in different confirmed clusters
    # - invalid scope => UNKNOWN pair-cluster
    if not policy.allow_tier3_transitivity:
        for e in dup_edges:
            if e.get("tier") != TIER_3:
                continue

            fa = e["files"]["file_a_id"]
            fb = e["files"]["file_b_id"]
            a, b = _sorted_pair(fa, fb)
            ra = file_to_root.get(a)
            rb = file_to_root.get(b)

            scope = e.get("identity_scope", {})
            scope_key = scope.get("identity_scope_key")
            scope_status = scope.get("identity_scope_status")

            doid = str(e.get("duplicate_object_id"))

            # Invalid scope => UNKNOWN pair-cluster with blockers
            if scope_status != SCOPE_VALID:
                core = _cluster_core(
                    identity_scope_key=None,
                    identity_scope_status=str(scope_status) if scope_status else SCOPE_INV_ID,
                    files=[a, b],
                    cluster_state=CLUSTER_UNKNOWN,
                    basis=BASIS_T3,
                    supporting_ids=[doid],
                    missing_reqs=[],
                    failed_reqs=[],
                    blockers=["BLOCKER_SCOPE_INVALID_FOR_TIER3"],
=== dupe_mislabel/validate.py ===
from __future__ import annotations

from dataclasses import dataclass
from importlib import resources
from typing import Any, Dict

import jsonschema


class SchemaVersionError(ValueError):
    pass


class SchemaValidationError(ValueError):
    pass


# Locked schema versions (v1.0)
SCHEMA_FILES: dict[str, str] = {
    "DuplicateObjectSchema:1": "duplicate_object.schema.json",
    "MislabelObjectSchema:1": "mislabel_object.schema.json",
    "DuplicateClusterSchema:1": "duplicate_cluster.schema.json",
    "CorrectionPlanSchema:1": "correction_plan.schema.json",
}


@dataclass(frozen=True)
class LoadedSchema:
    schema_version: str
    schema: Dict[str, Any]
    validator: jsonschema.Validator


def _load_schema(schema_version: str) -> LoadedSchema:
    if schema_version not in SCHEMA_FILES:
        raise SchemaVersionError(f"Unsupported schema_version: {schema_version}")

    fname = SCHEMA_FILES[schema_version]
    data = resources.files("aletheia_forensis.dupe_mislabel.schemas").joinpath(fname).read_text(encoding="utf-8")

    import json
    schema = json.loads(data)

    validator = jsonschema.Draft7Validator(schema)
    return LoadedSchema(schema_version=schema_version, schema=schema, validator=validator)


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
        raise SchemaValidationError(msg)

    # Locked additional enforcement: forbidden operations MUST hard-fail.
    if schema_version == "CorrectionPlanSchema:1":
        _validate_correction_plan_forbidden_ops(obj)


def _validate_correction_plan_forbidden_ops(plan: Dict[str, Any]) -> None:
    """
    Enforce "Forbidden: delete / overwrite / transcode/remux / metadata mutation
    Violations MUST hard-fail."
    """
    # Design defines allowed action_type enum; schema already constrains it.
    # This guard is here to hard-fail if additionalProperties or an altered enum
    # ever allows forbidden operations through.
    allowed = {"PROPOSE_RENAME", "PROPOSE_MOVE", "MARK_REDUNDANT", "GROUP_UNDER_CANONICAL"}
    for i, item in enumerate(plan.get("plan_items", [])):
        at = item.get("action_type")
        if at not in allowed:
            raise SchemaValidationError(f"CorrectionPlan forbidden action_type at plan_items[{i}]: {at!r}")

        # Optional: if future fields are introduced, we still do not allow "delete"/etc.
        # We hard-fail if any string field explicitly names forbidden operations.
        forbidden_tokens = ("delete", "overwrite", "transcode", "remux", "metadata_mutation")
        for k, v in item.items():
            if isinstance(v, str):
                lv = v.lower()
                if any(tok in lv for tok in forbidden_tokens):
                    raise SchemaValidationError(
                        f"CorrectionPlan forbidden operation token in plan_items[{i}].{k}"
                    )
=== correction_plan schema ===
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "$id": "CorrectionPlanSchema:1",
  "title": "CorrectionPlanSchema:1",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "plan_id",
    "plan_hash",
    "policy_snapshot_id",
    "evidence_snapshot_ids",
    "toolchain_manifest_id",
    "created_timestamp_utc",
    "dry_run_only",
    "requires_subsystem5_approval",
    "reversibility_statement",
    "plan_items",
    "stop_state"
  ],
  "properties": {
    "schema_version": { "const": "CorrectionPlanSchema:1" },

    "plan_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
    "plan_hash": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

    "policy_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

    "evidence_snapshot_ids": {
      "type": "array",
      "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
      "minItems": 1
    },

    "toolchain_manifest_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

    "created_timestamp_utc": { "type": "string", "format": "date-time" },

    "dry_run_only": { "const": true },
    "requires_subsystem5_approval": { "const": true },

    "reversibility_statement": { "type": "string", "minLength": 1 },

    "plan_items": {
      "type": "array",
      "minItems": 1,
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": [
          "item_id",
          "action_type",
          "target_file_id",
          "justification",
          "preconditions",
          "reversal_recipe",
          "collision_check"
        ],
        "properties": {
          "item_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

          "action_type": {
            "type": "string",
            "enum": ["PROPOSE_RENAME", "PROPOSE_MOVE", "MARK_REDUNDANT", "GROUP_UNDER_CANONICAL"]
          },

          "target_file_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

          "proposed_path": { "type": "string" },
          "proposed_name": { "type": "string" },

          "justification": {
            "type": "object",
            "additionalProperties": false,
            "required": ["duplicate_object_ids", "mislabel_object_ids", "evidence_ids"],
            "properties": {
              "duplicate_object_ids": {
                "type": "array",
                "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
              },
              "mislabel_object_ids": {
                "type": "array",
                "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
              },
              "evidence_ids": {
                "type": "array",
                "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
              }
            }
          },

          "preconditions": { "type": "array", "items": { "type": "string" } },

          "reversal_recipe": { "type": "string", "minLength": 1 },

          "collision_check": {
            "type": "object",
            "additionalProperties": false,
            "required": ["performed", "collision_detected", "details"],
            "properties": {
              "performed": { "type": "boolean" },
              "collision_detected": { "type": "boolean" },
              "details": { "type": "string" }
            }
          }
        },
        "allOf": [
          {
            "if": {
              "properties": { "action_type": { "const": "PROPOSE_RENAME" } },
              "required": ["action_type"]
            },
            "then": { "required": ["proposed_name"] }
          },
          {
            "if": {
              "properties": { "action_type": { "const": "PROPOSE_MOVE" } },
              "required": ["action_type"]
            },
            "then": { "required": ["proposed_path"] }
          }
        ]
      }
    },

    "stop_state": {
      "type": "string",
      "enum": [
        "RESOLVED",
        "UNKNOWN",
        "UNKNOWN_PENDING",
        "BLOCKED_HUMAN",
        "CONFLICT",
        "HALT_CONFLICT",
        "HALT_STRUCTURAL"
      ]
    }
  }
}
(deck@ExosSteamDeck aletheia-forensis)$ 

---

## Source user message `393657e8-6e8f-4041-8bff-65e8f9a3777a`

(deck@ExosSteamDeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis

echo "=== evidence object / file mapping ==="
rg -n "file_id|source_path|absolute_path|relative_path|media_path|path_on_disk|original_path" -S src/aletheia_forensis/evidence | head -n 200

echo "=== evidence schemas ==="
ls -la src/aletheia_forensis/evidence/schemas || true
find src/aletheia_forensis/evidence -maxdepth 3 -type f -name "*.json" -print

echo "=== evidence object definitions ==="
rg -n "class .*Evidence|dataclass.*Evidence|file_id" -S src/aletheia_forensis/evidence | head -n 200

echo "=== show evidence object module(s) that define file_id/path ==="
# pick the most likely file after the grep results; if unsure, paste these:
ls -la src/aletheia_forensis/evidence
=== evidence object / file mapping ===
src/aletheia_forensis/evidence/snapshot.py:84:    for file_id, byte_size in files:
src/aletheia_forensis/evidence/snapshot.py:85:        _validate_id(file_id, "file_id")
src/aletheia_forensis/evidence/snapshot.py:88:        out.append({"file_id": file_id, "byte_size": byte_size})
src/aletheia_forensis/evidence/snapshot.py:90:    out.sort(key=lambda x: x["file_id"])
src/aletheia_forensis/evidence/snapshot.py:106:        "files": [{"file_id":"blake3:<hex>","byte_size":int}...] (sorted by file_id)
src/aletheia_forensis/evidence/snapshot.py:202:                files=((f["file_id"], f["byte_size"]) for f in existing["files"]),
=== evidence schemas ===
ls: cannot access 'src/aletheia_forensis/evidence/schemas': No such file or directory
=== evidence object definitions ===
src/aletheia_forensis/evidence/gap.py:19:class EvidenceGap:
src/aletheia_forensis/evidence/snapshot.py:9:class EvidenceSnapshotError(RuntimeError):
src/aletheia_forensis/evidence/snapshot.py:14:class EvidenceSnapshotManifest:
src/aletheia_forensis/evidence/snapshot.py:84:    for file_id, byte_size in files:
src/aletheia_forensis/evidence/snapshot.py:85:        _validate_id(file_id, "file_id")
src/aletheia_forensis/evidence/snapshot.py:88:        out.append({"file_id": file_id, "byte_size": byte_size})
src/aletheia_forensis/evidence/snapshot.py:90:    out.sort(key=lambda x: x["file_id"])
src/aletheia_forensis/evidence/snapshot.py:106:        "files": [{"file_id":"blake3:<hex>","byte_size":int}...] (sorted by file_id)
src/aletheia_forensis/evidence/snapshot.py:202:                files=((f["file_id"], f["byte_size"]) for f in existing["files"]),
src/aletheia_forensis/evidence/object.py:20:class EvidenceObject:
=== show evidence object module(s) that define file_id/path ===
total 32
drwxr-xr-x  3 deck deck 4096 Jan 31 08:56 .
drwxr-xr-x 22 deck deck 4096 Feb  7 12:09 ..
-rw-r--r--  1 deck deck 2987 Jan 31 08:57 gap.py
-rw-r--r--  1 deck deck    0 Jan 31 08:15 __init__.py
-rw-r--r--  1 deck deck 4504 Jan 31 08:52 object.py
drwxr-xr-x  2 deck deck 4096 Jan 31 08:59 __pycache__
-rw-r--r--  1 deck deck 8055 Jan 31 08:22 snapshot.py
(deck@ExosSteamDeck aletheia-forensis)$ 

---

## Source user message `79241d1d-d488-4459-a69b-5ff409c1f787`

(deck@ExosSteamDeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis

echo "=== evidence/object.py ==="
sed -n '1,260p' src/aletheia_forensis/evidence/object.py

echo "=== evidence/snapshot.py (full) ==="
sed -n '1,340p' src/aletheia_forensis/evidence/snapshot.py
=== evidence/object.py ===
# src/aletheia_forensis/evidence/object.py

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Optional

from aletheia_forensis.ids.primitives import blake3_id as blake3_hex
from aletheia_forensis.schema.validate import validate_schema_strict
from aletheia_forensis.storage.atomic import atomic_write_bytes
from aletheia_forensis.storage.locks import file_lock
from aletheia_forensis.util.canonical_json import canonical_json_bytes

SCHEMA_VERSION = "1.0"
OBJECT_TYPE = "EvidenceObject"


@dataclass(frozen=True)
class EvidenceObject:
    schema_version: str
    object_type: str
    evidence_object_id: str

    evidence_snapshot_id: str
    policy_snapshot_id: str

    file_hash: str
    extractor_binary_hash: str
    extractor_config_hash: str

    file_size: Optional[int] = None

    def to_dict(self) -> Dict[str, Any]:
        d: Dict[str, Any] = {
            "schema_version": self.schema_version,
            "object_type": self.object_type,
            "evidence_object_id": self.evidence_object_id,
            "evidence_snapshot_id": self.evidence_snapshot_id,
            "policy_snapshot_id": self.policy_snapshot_id,
            "file_hash": self.file_hash,
            "extractor_binary_hash": self.extractor_binary_hash,
            "extractor_config_hash": self.extractor_config_hash,
        }
        if self.file_size is not None:
            d["file_size"] = self.file_size
        return d

    @staticmethod
    def _material_dict(
        *,
        evidence_snapshot_id: str,
        policy_snapshot_id: str,
        file_hash: str,
        extractor_binary_hash: str,
        extractor_config_hash: str,
        file_size: Optional[int],
    ) -> Dict[str, Any]:
        d: Dict[str, Any] = {
            "schema_version": SCHEMA_VERSION,
            "object_type": OBJECT_TYPE,
            "evidence_snapshot_id": evidence_snapshot_id,
            "policy_snapshot_id": policy_snapshot_id,
            "file_hash": file_hash,
            "extractor_binary_hash": extractor_binary_hash,
            "extractor_config_hash": extractor_config_hash,
        }
        if file_size is not None:
            d["file_size"] = file_size
        return d

    @classmethod
    def build(
        cls,
        *,
        evidence_snapshot_id: str,
        policy_snapshot_id: str,
        file_hash: str,
        extractor_binary_hash: str,
        extractor_config_hash: str,
        file_size: Optional[int] = None,
    ) -> "EvidenceObject":
        material = cls._material_dict(
            evidence_snapshot_id=evidence_snapshot_id,
            policy_snapshot_id=policy_snapshot_id,
            file_hash=file_hash,
            extractor_binary_hash=extractor_binary_hash,
            extractor_config_hash=extractor_config_hash,
            file_size=file_size,
        )

        evidence_object_id = blake3_hex(canonical_json_bytes(material))

        obj = cls(
            schema_version=SCHEMA_VERSION,
            object_type=OBJECT_TYPE,
            evidence_object_id=evidence_object_id,
            evidence_snapshot_id=evidence_snapshot_id,
            policy_snapshot_id=policy_snapshot_id,
            file_hash=file_hash,
            extractor_binary_hash=extractor_binary_hash,
            extractor_config_hash=extractor_config_hash,
            file_size=file_size,
        )

        validate_schema_strict("evidence_object", obj.to_dict())
        return obj


def _object_path(evidence_store_root: Path, evidence_object_id: str) -> Path:
    shard = evidence_object_id[:2]
    return (
        evidence_store_root
        / "objects"
        / "blake3"
        / shard
        / f"{evidence_object_id}.json"
    )


def persist_evidence_object_immutable(
    *,
    evidence_store_root: Path,
    obj: EvidenceObject,
) -> Path:
    path = _object_path(evidence_store_root, obj.evidence_object_id)
    path.parent.mkdir(parents=True, exist_ok=True)

    data = canonical_json_bytes(obj.to_dict())

    lock_path = path.with_suffix(path.suffix + ".lock")
    with file_lock(lock_path):
        if path.exists():
            existing = path.read_bytes()
            if existing != data:
                raise RuntimeError(
                    "IMMUTABILITY VIOLATION: EvidenceObject exists with different bytes "
                    f"(evidence_object_id={obj.evidence_object_id})"
                )
            return path

        atomic_write_bytes(path, data)
        return path
=== evidence/snapshot.py (full) ===
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Iterable, List, Tuple

from aletheia_forensis.util.canonical_json import canonical_json_bytes


class EvidenceSnapshotError(RuntimeError):
    pass


@dataclass(frozen=True)
class EvidenceSnapshotManifest:
    """
    This object is the ONLY thing that participates in evidence_snapshot_id derivation.
    (No timestamps, no file paths, no descriptive data.)
    """
    policy_snapshot_id: str
    extractors: List[dict]
    files: List[dict]

    def to_json_obj(self) -> dict:
        return {
            "schema_version": "EvidenceSnapshotManifest:1",
            "policy_snapshot_id": self.policy_snapshot_id,
            "extractors": self.extractors,
            "files": self.files,
        }


def _validate_id(s: Any, field: str) -> str:
    if not (isinstance(s, str) and s.startswith("blake3:")):
        raise EvidenceSnapshotError(f"{field} must be 'blake3:<hex>'")
    return s


def canonicalize_extractors(extractors: Iterable[dict]) -> List[dict]:
    out: List[dict] = []
    for e in extractors:
        if not isinstance(e, dict):
            raise EvidenceSnapshotError("Each extractor must be a JSON object (dict)")

        for k in (
            "schema_version",
            "extractor_name",
            "extractor_binary_hash",
            "extractor_binary_hash_method",
            "extractor_config_hash",
        ):
            if k not in e:
                raise EvidenceSnapshotError(f"Extractor missing required field: {k}")

        if e["schema_version"] != "ExtractorProvenanceSchema:1":
            raise EvidenceSnapshotError("Unsupported extractor provenance schema_version")

        if not isinstance(e["extractor_name"], str):
            raise EvidenceSnapshotError("extractor_name must be a string")

        _validate_id(e["extractor_binary_hash"], "extractor_binary_hash")
        _validate_id(e["extractor_config_hash"], "extractor_config_hash")

        method = e["extractor_binary_hash_method"]
        if method not in ("executable_bytes", "manifest_v1", "wheel_bytes"):
            raise EvidenceSnapshotError("extractor_binary_hash_method invalid")

        # Keep only canonical fields; no extras.
        out.append(
            {
                "schema_version": e["schema_version"],
                "extractor_name": e["extractor_name"],
                "extractor_binary_hash": e["extractor_binary_hash"],
                "extractor_binary_hash_method": method,
                "extractor_config_hash": e["extractor_config_hash"],
            }
        )

    out.sort(key=lambda x: x["extractor_name"])
    return out


def canonicalize_files(files: Iterable[Tuple[str, int]]) -> List[dict]:
    out: List[dict] = []
    for file_id, byte_size in files:
        _validate_id(file_id, "file_id")
        if not (isinstance(byte_size, int) and byte_size >= 0):
            raise EvidenceSnapshotError("byte_size must be a non-negative int")
        out.append({"file_id": file_id, "byte_size": byte_size})

    out.sort(key=lambda x: x["file_id"])
    return out


def build_evidence_snapshot_manifest(
    *,
    policy_snapshot_id: str,
    extractors: Iterable[dict],
    files: Iterable[Tuple[str, int]],
) -> dict:
    """
    LOCKED manifest schema (hashed):
      {
        "schema_version": "EvidenceSnapshotManifest:1",
        "policy_snapshot_id": "blake3:<hex>",
        "extractors": [ExtractorProvenanceSchema:1...],  (sorted by extractor_name)
        "files": [{"file_id":"blake3:<hex>","byte_size":int}...] (sorted by file_id)
      }
    """
    _validate_id(policy_snapshot_id, "policy_snapshot_id")

    manifest = EvidenceSnapshotManifest(
        policy_snapshot_id=policy_snapshot_id,
        extractors=canonicalize_extractors(extractors),
        files=canonicalize_files(files),
    )
    return manifest.to_json_obj()


def compute_evidence_snapshot_id(manifest_obj: dict) -> str:
    """
    LOCKED derivation:
      evidence_snapshot_id = blake3("EvidenceSnapshot:v1\\n" + canonical_json(manifest) + "\\n")
      as "blake3:<hex>"
    """
    if not isinstance(manifest_obj, dict):
        raise EvidenceSnapshotError("manifest_obj must be a dict")

    if manifest_obj.get("schema_version") != "EvidenceSnapshotManifest:1":
        raise EvidenceSnapshotError("Unsupported EvidenceSnapshotManifest schema_version")

    payload = b"EvidenceSnapshot:v1\n" + canonical_json_bytes(manifest_obj) + b"\n"

    import blake3 as _blake3
    return "blake3:" + _blake3.blake3(payload).hexdigest()

from pathlib import Path
import json
from datetime import datetime, timezone

from aletheia_forensis.storage.atomic import atomic_write_bytes
from aletheia_forensis.storage.locks import file_lock


def _utc_now_iso_no_subseconds() -> str:
    return (
        datetime.now(timezone.utc)
        .replace(microsecond=0)
        .isoformat()
        .replace("+00:00", "Z")
    )


def _id_to_filename(snapshot_id: str) -> str:
    return snapshot_id.replace(":", "_")


def evidence_snapshot_path(root_evidence_dir: Path, evidence_snapshot_id: str) -> Path:
    return (
        root_evidence_dir
        / "snapshots"
        / "blake3"
        / f"{_id_to_filename(evidence_snapshot_id)}.json"
    )


def persist_evidence_snapshot(
    *,
    root_evidence_dir: Path,
    policy_snapshot_id: str,
    extractors: Iterable[dict],
    files: Iterable[Tuple[str, int]],
) -> dict:
    """
    Subsystem 1 persistence rules:
    - evidence_snapshot_id derived ONLY from manifest
    - created_utc write-once
    - immutable + idempotent
    - stop_state is always RESOLVED here
    """
    manifest = build_evidence_snapshot_manifest(
        policy_snapshot_id=policy_snapshot_id,
        extractors=extractors,
        files=files,
    )
    evidence_snapshot_id = compute_evidence_snapshot_id(manifest)

    out_path = evidence_snapshot_path(root_evidence_dir, evidence_snapshot_id)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    lock_path = out_path.with_suffix(out_path.suffix + ".lock")
    with file_lock(lock_path):
        if out_path.exists():
            existing_bytes = out_path.read_bytes()
            try:
                existing = json.loads(existing_bytes.decode("utf-8"))
            except Exception as e:
                raise EvidenceSnapshotError("Existing snapshot is not valid JSON") from e

            rebuilt = build_evidence_snapshot_manifest(
                policy_snapshot_id=existing["policy_snapshot_id"],
                extractors=existing["extractors"],
                files=((f["file_id"], f["byte_size"]) for f in existing["files"]),
            )
            if compute_evidence_snapshot_id(rebuilt) != evidence_snapshot_id:
                raise EvidenceSnapshotError("Existing snapshot content does not match ID")

            canonical = canonical_json_bytes(
                {
                    "schema_version": "EvidenceSnapshotSchema:1",
                    "evidence_snapshot_id": evidence_snapshot_id,
                    "policy_snapshot_id": existing["policy_snapshot_id"],
                    "created_utc": existing["created_utc"],
                    "extractors": rebuilt["extractors"],
                    "files": rebuilt["files"],
                    "stop_state": "RESOLVED",
                }
            ) + b"\n"

            if existing_bytes != canonical:
                raise EvidenceSnapshotError("EvidenceSnapshot immutability violation")

            return existing

        created_utc = _utc_now_iso_no_subseconds()
        record = {
            "schema_version": "EvidenceSnapshotSchema:1",
            "evidence_snapshot_id": evidence_snapshot_id,
            "policy_snapshot_id": manifest["policy_snapshot_id"],
            "created_utc": created_utc,
            "extractors": manifest["extractors"],
            "files": manifest["files"],
            "stop_state": "RESOLVED",
        }
        atomic_write_bytes(out_path, canonical_json_bytes(record) + b"\n")
        return record
(deck@ExosSteamDeck aletheia-forensis)$ 

---

## Source user message `1715cae3-e5f4-498c-bd6b-739d2e0db404`

(deck@ExosSteamDeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis

echo "=== schema/validate.py ==="
sed -n '1,260p' src/aletheia_forensis/schema/validate.py

echo "=== schema package tree ==="
tree -a -L 4 src/aletheia_forensis/schema

echo "=== grep for validate_schema_strict registry keys ==="
rg -n "validate_schema_strict|_SCHEMAS|schema_key" -S src/aletheia_forensis/schema | head -n 200
=== schema/validate.py ===
from __future__ import annotations

import json
from functools import lru_cache
from typing import Any, Dict, Set, Tuple

import importlib.resources as pkg_resources
import jsonschema


class SchemaError(ValueError):
    pass


def require_fields(obj: dict, required: set[str], schema_version: str):
    missing = required - obj.keys()
    if missing:
        raise SchemaError(
            f"Schema {schema_version}: missing required fields: {sorted(missing)}"
        )


def reject_unknown_version(version: str, supported: set[str]):
    if version not in supported:
        raise SchemaError(
            f"Unsupported schema_version '{version}', supported={sorted(supported)}"
        )


# schema_key -> (package, filename)
_SCHEMA_FILES: Dict[str, Tuple[str, str]] = {
    # core schema store
    "evidence_object": ("aletheia_forensis.schema.schemas", "evidence_object.schema.json"),
    "evidence_gap": ("aletheia_forensis.schema.schemas", "evidence_gap.schema.json"),
    # operator schema store
    "operator_scope": ("aletheia_forensis.operator.schemas", "OperatorScopeSchema_1.json"),
    "doctor_report": ("aletheia_forensis.operator.schemas", "DoctorReportSchema_1.json"),
    "operator_run": ("aletheia_forensis.operator.schemas", "OperatorRunSchema_1.json"),
}

_SUPPORTED_VERSIONS: Dict[str, Set[str]] = {
    "evidence_object": {"1.0"},
    "evidence_gap": {"1.0"},
    "operator_scope": {"1.0"},
    "doctor_report": {"1.0"},
    "operator_run": {"1.0"},
}


@lru_cache(maxsize=None)
def _load_schema(schema_key: str) -> Dict[str, Any]:
    if schema_key not in _SCHEMA_FILES:
        raise SchemaError(f"Unknown schema key '{schema_key}'")

    package, filename = _SCHEMA_FILES[schema_key]

    try:
        data = pkg_resources.files(package).joinpath(filename).read_bytes()
    except FileNotFoundError as e:
        raise SchemaError(
            f"Schema file not found for '{schema_key}': {package}:{filename}"
        ) from e

    return json.loads(data.decode("utf-8"))


def validate_schema_strict(schema_key: str, obj: Dict[str, Any]) -> None:
    schema_version = obj.get("schema_version")
    if not isinstance(schema_version, str):
        raise SchemaError("Missing or non-string 'schema_version'")

    supported = _SUPPORTED_VERSIONS.get(schema_key)
    if supported is None:
        raise SchemaError(f"No supported versions configured for '{schema_key}'")
    reject_unknown_version(schema_version, supported)

    schema = _load_schema(schema_key)

    try:
        jsonschema.validate(instance=obj, schema=schema)
    except jsonschema.ValidationError as e:
        raise SchemaError(str(e)) from e
=== schema package tree ===
src/aletheia_forensis/schema
├── __pycache__
│   └── validate.cpython-313.pyc
├── schemas
│   ├── cut_descriptor.schema.json
│   ├── evidence_gap.schema.json
│   ├── evidence_object.schema.json
│   ├── identity_object.schema.json
│   ├── __init__.py
│   └── __pycache__
│       └── __init__.cpython-313.pyc
└── validate.py

4 directories, 8 files
=== grep for validate_schema_strict registry keys ===
src/aletheia_forensis/schema/validate.py:30:# schema_key -> (package, filename)
src/aletheia_forensis/schema/validate.py:51:def _load_schema(schema_key: str) -> Dict[str, Any]:
src/aletheia_forensis/schema/validate.py:52:    if schema_key not in _SCHEMA_FILES:
src/aletheia_forensis/schema/validate.py:53:        raise SchemaError(f"Unknown schema key '{schema_key}'")
src/aletheia_forensis/schema/validate.py:55:    package, filename = _SCHEMA_FILES[schema_key]
src/aletheia_forensis/schema/validate.py:61:            f"Schema file not found for '{schema_key}': {package}:{filename}"
src/aletheia_forensis/schema/validate.py:67:def validate_schema_strict(schema_key: str, obj: Dict[str, Any]) -> None:
src/aletheia_forensis/schema/validate.py:72:    supported = _SUPPORTED_VERSIONS.get(schema_key)
src/aletheia_forensis/schema/validate.py:74:        raise SchemaError(f"No supported versions configured for '{schema_key}'")
src/aletheia_forensis/schema/validate.py:77:    schema = _load_schema(schema_key)
(deck@ExosSteamDeck aletheia-forensis)$ 

---

## Source user message `4b693685-7314-4b11-8a08-4b4c2fa61f06`

(deck@ExosSteamDeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis

echo "=== schema/validate.py ==="
sed -n '1,260p' src/aletheia_forensis/schema/validate.py

echo "=== schema package tree ==="
tree -a -L 4 src/aletheia_forensis/schema

echo "=== grep for validate_schema_strict registry keys ==="
rg -n "validate_schema_strict|_SCHEMAS|schema_key" -S src/aletheia_forensis/schema | head -n 200
=== schema/validate.py ===
from __future__ import annotations

import json
from functools import lru_cache
from typing import Any, Dict, Set, Tuple

import importlib.resources as pkg_resources
import jsonschema


class SchemaError(ValueError):
    pass


def require_fields(obj: dict, required: set[str], schema_version: str):
    missing = required - obj.keys()
    if missing:
        raise SchemaError(
            f"Schema {schema_version}: missing required fields: {sorted(missing)}"
        )


def reject_unknown_version(version: str, supported: set[str]):
    if version not in supported:
        raise SchemaError(
            f"Unsupported schema_version '{version}', supported={sorted(supported)}"
        )


# schema_key -> (package, filename)
_SCHEMA_FILES: Dict[str, Tuple[str, str]] = {
    # core schema store
    "evidence_object": ("aletheia_forensis.schema.schemas", "evidence_object.schema.json"),
    "evidence_gap": ("aletheia_forensis.schema.schemas", "evidence_gap.schema.json"),
    # operator schema store
    "operator_scope": ("aletheia_forensis.operator.schemas", "OperatorScopeSchema_1.json"),
    "doctor_report": ("aletheia_forensis.operator.schemas", "DoctorReportSchema_1.json"),
    "operator_run": ("aletheia_forensis.operator.schemas", "OperatorRunSchema_1.json"),
}

_SUPPORTED_VERSIONS: Dict[str, Set[str]] = {
    "evidence_object": {"1.0"},
    "evidence_gap": {"1.0"},
    "operator_scope": {"1.0"},
    "doctor_report": {"1.0"},
    "operator_run": {"1.0"},
}


@lru_cache(maxsize=None)
def _load_schema(schema_key: str) -> Dict[str, Any]:
    if schema_key not in _SCHEMA_FILES:
        raise SchemaError(f"Unknown schema key '{schema_key}'")

    package, filename = _SCHEMA_FILES[schema_key]

    try:
        data = pkg_resources.files(package).joinpath(filename).read_bytes()
    except FileNotFoundError as e:
        raise SchemaError(
            f"Schema file not found for '{schema_key}': {package}:{filename}"
        ) from e

    return json.loads(data.decode("utf-8"))


def validate_schema_strict(schema_key: str, obj: Dict[str, Any]) -> None:
    schema_version = obj.get("schema_version")
    if not isinstance(schema_version, str):
        raise SchemaError("Missing or non-string 'schema_version'")

    supported = _SUPPORTED_VERSIONS.get(schema_key)
    if supported is None:
        raise SchemaError(f"No supported versions configured for '{schema_key}'")
    reject_unknown_version(schema_version, supported)

    schema = _load_schema(schema_key)

    try:
        jsonschema.validate(instance=obj, schema=schema)
    except jsonschema.ValidationError as e:
        raise SchemaError(str(e)) from e
=== schema package tree ===
src/aletheia_forensis/schema
├── __pycache__
│   └── validate.cpython-313.pyc
├── schemas
│   ├── cut_descriptor.schema.json
│   ├── evidence_gap.schema.json
│   ├── evidence_object.schema.json
│   ├── identity_object.schema.json
│   ├── __init__.py
│   └── __pycache__
│       └── __init__.cpython-313.pyc
└── validate.py

4 directories, 8 files
=== grep for validate_schema_strict registry keys ===
src/aletheia_forensis/schema/validate.py:30:# schema_key -> (package, filename)
src/aletheia_forensis/schema/validate.py:51:def _load_schema(schema_key: str) -> Dict[str, Any]:
src/aletheia_forensis/schema/validate.py:52:    if schema_key not in _SCHEMA_FILES:
src/aletheia_forensis/schema/validate.py:53:        raise SchemaError(f"Unknown schema key '{schema_key}'")
src/aletheia_forensis/schema/validate.py:55:    package, filename = _SCHEMA_FILES[schema_key]
src/aletheia_forensis/schema/validate.py:61:            f"Schema file not found for '{schema_key}': {package}:{filename}"
src/aletheia_forensis/schema/validate.py:67:def validate_schema_strict(schema_key: str, obj: Dict[str, Any]) -> None:
src/aletheia_forensis/schema/validate.py:72:    supported = _SUPPORTED_VERSIONS.get(schema_key)
src/aletheia_forensis/schema/validate.py:74:        raise SchemaError(f"No supported versions configured for '{schema_key}'")
src/aletheia_forensis/schema/validate.py:77:    schema = _load_schema(schema_key)
(deck@ExosSteamDeck aletheia-forensis)$ (deck@ExosSteamDeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis

echo "=== schema/validate.py ==="
sed -n '1,260p' src/aletheia_forensis/schema/validate.py

echo "=== schema package tree ==="
tree -a -L 4 src/aletheia_forensis/schema

echo "=== grep for validate_schema_strict registry keys ==="
rg -n "validate_schema_strict|_SCHEMAS|schema_key" -S src/aletheia_forensis/schema | head -n 200
=== schema/validate.py ===
from __future__ import annotations

import json
from functools import lru_cache
from typing import Any, Dict, Set, Tuple

import importlib.resources as pkg_resources
import jsonschema


class SchemaError(ValueError):
    pass


def require_fields(obj: dict, required: set[str], schema_version: str):
    missing = required - obj.keys()
    if missing:
        raise SchemaError(
            f"Schema {schema_version}: missing required fields: {sorted(missing)}"
        )


def reject_unknown_version(version: str, supported: set[str]):
    if version not in supported:
        raise SchemaError(
            f"Unsupported schema_version '{version}', supported={sorted(supported)}"
        )


# schema_key -> (package, filename)
_SCHEMA_FILES: Dict[str, Tuple[str, str]] = {
    # core schema store
    "evidence_object": ("aletheia_forensis.schema.schemas", "evidence_object.schema.json"),
    "evidence_gap": ("aletheia_forensis.schema.schemas", "evidence_gap.schema.json"),
    # operator schema store
    "operator_scope": ("aletheia_forensis.operator.schemas", "OperatorScopeSchema_1.json"),
    "doctor_report": ("aletheia_forensis.operator.schemas", "DoctorReportSchema_1.json"),
    "operator_run": ("aletheia_forensis.operator.schemas", "OperatorRunSchema_1.json"),
}

_SUPPORTED_VERSIONS: Dict[str, Set[str]] = {
    "evidence_object": {"1.0"},
    "evidence_gap": {"1.0"},
    "operator_scope": {"1.0"},
    "doctor_report": {"1.0"},
    "operator_run": {"1.0"},
}


@lru_cache(maxsize=None)
def _load_schema(schema_key: str) -> Dict[str, Any]:
(deck@ExosSteamDeck aletheia-forensis)$ :77:    schema = _load_schema(schema_key)ted versions configured for '{schem
bash: syntax error near unexpected token `$'
=== schema/validate.py ===
from __future__ import annotations

import json
from functools import lru_cache
from typing import Any, Dict, Set, Tuple

import importlib.resources as pkg_resources
import jsonschema


class SchemaError(ValueError):
    pass


def require_fields(obj: dict, required: set[str], schema_version: str):
    missing = required - obj.keys()
    if missing:
        raise SchemaError(
            f"Schema {schema_version}: missing required fields: {sorted(missing)}"
        )


def reject_unknown_version(version: str, supported: set[str]):
    if version not in supported:
        raise SchemaError(
            f"Unsupported schema_version '{version}', supported={sorted(supported)}"
        )


# schema_key -> (package, filename)
_SCHEMA_FILES: Dict[str, Tuple[str, str]] = {
    # core schema store
    "evidence_object": ("aletheia_forensis.schema.schemas", "evidence_object.schema.json"),
    "evidence_gap": ("aletheia_forensis.schema.schemas", "evidence_gap.schema.json"),
    # operator schema store
    "operator_scope": ("aletheia_forensis.operator.schemas", "OperatorScopeSchema_1.json"),
    "doctor_report": ("aletheia_forensis.operator.schemas", "DoctorReportSchema_1.json"),
    "operator_run": ("aletheia_forensis.operator.schemas", "OperatorRunSchema_1.json"),
}

_SUPPORTED_VERSIONS: Dict[str, Set[str]] = {
    "evidence_object": {"1.0"},
    "evidence_gap": {"1.0"},
    "operator_scope": {"1.0"},
    "doctor_report": {"1.0"},
    "operator_run": {"1.0"},
}


@lru_cache(maxsize=None)
def _load_schema(schema_key: str) -> Dict[str, Any]:
    if schema_key not in _SCHEMA_FILES:
        raise SchemaError(f"Unknown schema key '{schema_key}'")

    package, filename = _SCHEMA_FILES[schema_key]

    try:
        data = pkg_resources.files(package).joinpath(filename).read_bytes()
    except FileNotFoundError as e:
        raise SchemaError(
            f"Schema file not found for '{schema_key}': {package}:{filename}"
        ) from e

    return json.loads(data.decode("utf-8"))


def validate_schema_strict(schema_key: str, obj: Dict[str, Any]) -> None:
    schema_version = obj.get("schema_version")
    if not isinstance(schema_version, str):
        raise SchemaError("Missing or non-string 'schema_version'")

    supported = _SUPPORTED_VERSIONS.get(schema_key)
    if supported is None:
        raise SchemaError(f"No supported versions configured for '{schema_key}'")
    reject_unknown_version(schema_version, supported)

    schema = _load_schema(schema_key)

    try:
        jsonschema.validate(instance=obj, schema=schema)
    except jsonschema.ValidationError as e:
        raise SchemaError(str(e)) from e
=== schema package tree ===
src/aletheia_forensis/schema
├── __pycache__
│   └── validate.cpython-313.pyc
├── schemas
│   ├── cut_descriptor.schema.json
│   ├── evidence_gap.schema.json
│   ├── evidence_object.schema.json
│   ├── identity_object.schema.json
│   ├── __init__.py
│   └── __pycache__
│       └── __init__.cpython-313.pyc
└── validate.py

4 directories, 8 files
=== grep for validate_schema_strict registry keys ===
src/aletheia_forensis/schema/validate.py:30:# schema_key -> (package, filename)
src/aletheia_forensis/schema/validate.py:51:def _load_schema(schema_key: str) -> Dict[str, Any]:
src/aletheia_forensis/schema/validate.py:52:    if schema_key not in _SCHEMA_FILES:
src/aletheia_forensis/schema/validate.py:53:        raise SchemaError(f"Unknown schema key '{schema_key}'")
src/aletheia_forensis/schema/validate.py:55:    package, filename = _SCHEMA_FILES[schema_key]
src/aletheia_forensis/schema/validate.py:61:            f"Schema file not found for '{schema_key}': {package}:{filename}"
src/aletheia_forensis/schema/validate.py:67:def validate_schema_strict(schema_key: str, obj: Dict[str, Any]) -> None:
src/aletheia_forensis/schema/validate.py:72:    supported = _SUPPORTED_VERSIONS.get(schema_key)
src/aletheia_forensis/schema/validate.py:74:        raise SchemaError(f"No supported versions configured for '{schema_key}'")
src/aletheia_forensis/schema/validate.py:77:    schema = _load_schema(schema_key)
bash: ===: command not found
bash: from: command not found
bash: import: command not found
bash: from: command not found
bash: from: command not found
bash: import: command not found
bash: import: command not found
bash: syntax error near unexpected token `('
bash: pass: command not found
bash: syntax error near unexpected token `('
bash: syntax error near unexpected token `('
bash: syntax error near unexpected token `('
bash: fSchema {schema_version}: missing required fields: {sorted(missing)}: command not found
bash: syntax error near unexpected token `)'
bash: syntax error near unexpected token `('
bash: syntax error near unexpected token `('
bash: fUnsupported schema_version '{version}', supported={sorted(supported)}: command not found
bash: syntax error near unexpected token `)'
bash: _SCHEMA_FILES:: command not found
bash: syntax error near unexpected token `"aletheia_forensis.schema.schemas",'
bash: syntax error near unexpected token `"aletheia_forensis.schema.schemas",'
bash: syntax error near unexpected token `"aletheia_forensis.operator.schemas",'
bash: syntax error near unexpected token `"aletheia_forensis.operator.schemas",'
bash: syntax error near unexpected token `"aletheia_forensis.operator.schemas",'
bash: syntax error near unexpected token `}'
bash: _SUPPORTED_VERSIONS:: command not found
bash: evidence_object:: command not found
bash: evidence_gap:: command not found
bash: operator_scope:: command not found
bash: doctor_report:: command not found
bash: operator_run:: command not found
bash: syntax error near unexpected token `}'
bash: syntax error near unexpected token `maxsize=None'
bash: syntax error near unexpected token `('
bash: syntax error near unexpected token `('
bash: package,: command not found
bash: try:: command not found
bash: syntax error near unexpected token `('
bash: except: command not found
bash: syntax error near unexpected token `('
bash: fSchema file not found for '{schema_key}': {package}:{filename}: command not found
bash: syntax error near unexpected token `)'
bash: syntax error near unexpected token `('
bash: syntax error near unexpected token `('
bash: syntax error near unexpected token `('
bash: syntax error near unexpected token `('
bash: syntax error near unexpected token `('
bash: syntax error near unexpected token `('
bash: syntax error near unexpected token `('
bash: syntax error near unexpected token `schema_version,'
bash: syntax error near unexpected token `('
bash: try:: command not found
bash: syntax error near unexpected token `instance=obj,'
bash: except: command not found
bash: syntax error near unexpected token `('
bash: ===: command not found
bash: src/aletheia_forensis/schema: Is a directory
bash: ├──: command not found
bash: │  : command not found
bash: ├──: command not found
bash: │  : command not found
bash: │  : command not found
bash: │  : command not found
bash: │  : command not found
bash: │  : command not found
bash: │  : command not found
bash: │  : command not found
bash: └──: command not found
bash: 4: command not found
bash: ===: command not found
bash: syntax error near unexpected token `('
bash: syntax error near unexpected token `('
bash: src/aletheia_forensis/schema/validate.py:52:: No such file or directory
bash: syntax error near unexpected token `('
bash: src/aletheia_forensis/schema/validate.py:55:: No such file or directory
bash: src/aletheia_forensis/schema/validate.py:61:: No such file or directory
bash: syntax error near unexpected token `('
bash: syntax error near unexpected token `('
bash: syntax error near unexpected token `('
bash: syntax error near unexpected token `('
bash: syntax error near unexpected token `$'
(2)(deck@ExosSteamDeck aletheia-forensis)$ 
