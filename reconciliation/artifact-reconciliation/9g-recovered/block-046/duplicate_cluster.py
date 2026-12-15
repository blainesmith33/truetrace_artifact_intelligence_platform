from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Sequence, Set, Tuple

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

    """
    dup_edges: List[Dict[str, Any]] = []
    not_edges: List[Tuple[str, str, str]] = []
    all_files: Set[str] = set()

    for obj in duplicate_objects:
        validate_artifact(obj)

        files = obj.get("files") or {}
        fa = str(files.get("file_a_id") or "")
        fb = str(files.get("file_b_id") or "")
        if not fa or not fb:
            continue

        a, b = _sorted_pair(fa, fb)
        all_files.add(a)
        all_files.add(b)

        state = str(obj.get("state") or "")
        doid = str(obj.get("duplicate_object_id") or "")

        if state == STATE_DUP:
            dup_edges.append(obj)
        elif state == STATE_NOT:
            not_edges.append((a, b, doid))
        else:
            # UNKNOWN edges do not contribute connectivity; they can still be referenced downstream
            pass

    # DSU seeded with all files
    dsu = _DSU()
    for f in sorted(all_files):
        dsu.add(f)

    # Build base transitive components from Tier 1/2 DUPLICATE edges only
    for e in dup_edges:
        tier = str(e.get("tier") or "")
        if tier not in (TIER_1, TIER_2):
            continue
        files = e.get("files") or {}
        a, b = _sorted_pair(str(files.get("file_a_id")), str(files.get("file_b_id")))
        dsu.union(a, b)

    base_groups = dsu.groups()

    # file -> DSU root
    file_to_root: Dict[str, str] = {}
    for r, ms in base_groups.items():
        for f in ms:
            file_to_root[f] = r

    # For each base group: supporting ids and tiers used
    base_support_ids: Dict[str, List[str]] = {}
    base_support_tiers: Dict[str, List[str]] = {}
    for e in dup_edges:
        tier = str(e.get("tier") or "")
        if tier not in (TIER_1, TIER_2):
            continue
        files = e.get("files") or {}
        a, _b = _sorted_pair(str(files.get("file_a_id")), str(files.get("file_b_id")))
        r = file_to_root.get(a)
        if r is None:
            continue
        base_support_ids.setdefault(r, []).append(str(e.get("duplicate_object_id")))
        base_support_tiers.setdefault(r, []).append(tier)

    for r in list(base_support_ids.keys()):
        base_support_ids[r] = sorted(set(base_support_ids[r]))
    for r in list(base_support_tiers.keys()):
        base_support_tiers[r] = sorted(base_support_tiers[r])

    def _basis_for_tiers(tiers: Sequence[str]) -> str:
        s = set(tiers)
        if not s:
            return BASIS_T2
        if s == {TIER_1}:
            return BASIS_T1
        if s.issubset({TIER_1, TIER_2}):
            return BASIS_T2
        return BASIS_MIXED

    clusters: List[Dict[str, Any]] = []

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

    # 1) Confirmed clusters from base groups (size>=2)
    for root, members in base_groups.items():
        if len(members) < 2:
            continue
        tiers = base_support_tiers.get(root, [])
        basis = _basis_for_tiers(tiers)
        core = _cluster_core(
            identity_scope_key=None,
            identity_scope_status=SCOPE_VALID,
            files=members,
            cluster_state=CLUSTER_CONFIRMED,
            basis=basis,
            supporting_ids=base_support_ids.get(root, []),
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

    # Index confirmed clusters by DSU root
    root_to_cluster_idx: Dict[str, int] = {}
    for i, c in enumerate(clusters):
        if c.get("cluster_state") != CLUSTER_CONFIRMED:
            continue
        f0 = c["files"][0]
        root_to_cluster_idx[file_to_root[f0]] = i

    # Optional: Tier 3 transitivity allowed => union Tier 3 edges as well
    if policy.allow_tier3_transitivity:
        for e in dup_edges:
            if str(e.get("tier") or "") != TIER_3:
                continue
            files = e.get("files") or {}
            a, b = _sorted_pair(str(files.get("file_a_id")), str(files.get("file_b_id")))
            dsu.union(a, b)

        # Recompute groups if transitivity enabled
        groups = dsu.groups()
        clusters = []
        for root, members in groups.items():
            if len(members) < 2:
                continue
            supporting: Set[str] = set()
            tiers: List[str] = []
            for e in dup_edges:
                files = e.get("files") or {}
                a, b = _sorted_pair(str(files.get("file_a_id")), str(files.get("file_b_id")))
                if a in members and b in members and str(e.get("state") or "") == STATE_DUP:
                    supporting.add(str(e.get("duplicate_object_id")))
                    tiers.append(str(e.get("tier") or ""))
            basis = BASIS_MIXED if any(t == TIER_3 for t in tiers) else _basis_for_tiers(tiers)
            core = _cluster_core(
                identity_scope_key=None,
                identity_scope_status=SCOPE_VALID,
                files=sorted(members),
                cluster_state=CLUSTER_CONFIRMED,
                basis=basis,
                supporting_ids=sorted(supporting),
                missing_reqs=[],
                failed_reqs=[],
                blockers=[],
                confidence=CONF_HIGH,
                stop_state=STOP_RESOLVED,
            )
            cid = blake3_id_from_obj(core)
            obj = dict(core)
            obj["duplicate_cluster_id"] = cid
            obj["evaluation_timestamp_utc"] = _now_utc_iso()
            validate_artifact(obj)
            clusters.append(obj)
    else:
        # 2) Tier 3 edges without transitivity:
        #    - invalid scope -> UNKNOWN pair-cluster
        #    - augment confirmed cluster if both endpoints already inside
        #    - bridge confirmed groups -> POSSIBLE cluster
        for e in dup_edges:
            if str(e.get("tier") or "") != TIER_3:
                continue

            files = e.get("files") or {}
            fa = str(files.get("file_a_id") or "")
            fb = str(files.get("file_b_id") or "")
            if not fa or not fb:
                continue

            a, b = _sorted_pair(fa, fb)
            ra = file_to_root.get(a)
            rb = file_to_root.get(b)

            scope = e.get("identity_scope", {}) or {}
            scope_key = scope.get("identity_scope_key")
            scope_status = scope.get("identity_scope_status")
            doid = str(e.get("duplicate_object_id") or "")

            # Invalid scope => UNKNOWN pair cluster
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
                    confidence=CONF_NONE,
                    stop_state=STOP_UNKNOWN,
                )
                cid = blake3_id_from_obj(core)
                obj = dict(core)
                obj["duplicate_cluster_id"] = cid
                obj["evaluation_timestamp_utc"] = _now_utc_iso()
                validate_artifact(obj)
                clusters.append(obj)
                continue

            # Same confirmed cluster -> augment (basis becomes MIXED)
            if ra is not None and rb is not None and ra == rb and ra in root_to_cluster_idx:
                idx = root_to_cluster_idx[ra]
                c = clusters[idx]
                s = set(c["supporting_duplicate_object_ids"])
                if doid not in s:
                    c["supporting_duplicate_object_ids"] = sorted(list(s | {doid}))
                if c["basis"] in (BASIS_T1, BASIS_T2):
                    c["basis"] = BASIS_MIXED

                core = {k: v for k, v in c.items() if k not in ("duplicate_cluster_id", "evaluation_timestamp_utc")}
                new_id = blake3_id_from_obj(core)
                c["duplicate_cluster_id"] = new_id
                c["evaluation_timestamp_utc"] = _now_utc_iso()
                validate_artifact(c)
                continue

            # Bridge two different base groups -> POSSIBLE
            if ra is None or rb is None or ra == rb:
                continue

            left = base_groups.get(ra, [a])
            right = base_groups.get(rb, [b])
            merged_files = sorted(set(left) | set(right))

            supporting: Set[str] = set()
            supporting |= set(base_support_ids.get(ra, []))
            supporting |= set(base_support_ids.get(rb, []))
            supporting.add(doid)

            core = _cluster_core(
                identity_scope_key=str(scope_key) if scope_key is not None else None,
                identity_scope_status=SCOPE_VALID,
                files=merged_files,
                cluster_state=CLUSTER_POSSIBLE,
                basis=BASIS_T3,
                supporting_ids=sorted(supporting),
                missing_reqs=[],
                failed_reqs=[],
                blockers=[],
                confidence=CONF_MED,
                stop_state=STOP_RESOLVED,
                notes=None,
            )
            cid = blake3_id_from_obj(core)
            obj = dict(core)
            obj["duplicate_cluster_id"] = cid
            obj["evaluation_timestamp_utc"] = _now_utc_iso()
            validate_artifact(obj)
            clusters.append(obj)

    # 3) Conflict rule: NOT_DUPLICATE inside any cluster => cluster UNKNOWN
    not_pairs = {(a, b): doid for (a, b, doid) in not_edges}

    def _apply_conflict_rules(c: Dict[str, Any]) -> Dict[str, Any]:
        files = c["files"]
        file_set = set(files)
        conflict_support: List[str] = []
        for (a, b), doid in not_pairs.items():
            if a in file_set and b in file_set:
                conflict_support.append(doid)

        if not conflict_support:
            return c

        core = {k: v for k, v in c.items() if k not in ("duplicate_cluster_id", "evaluation_timestamp_utc")}
        core["cluster_state"] = CLUSTER_UNKNOWN
        core["confidence"] = CONF_NONE
        core["stop_state"] = STOP_UNKNOWN
        blockers = list(core.get("blockers", []))
        blockers.append("BLOCKER_CONTRADICTION_NOT_DUPLICATE_EDGE")
        core["blockers"] = sorted(set(blockers))

        new_id = blake3_id_from_obj(core)
        out = dict(core)
        out["duplicate_cluster_id"] = new_id
        out["evaluation_timestamp_utc"] = _now_utc_iso()
        validate_artifact(out)
        return out

    clusters = [_apply_conflict_rules(c) for c in clusters]

    clusters.sort(key=lambda x: x["duplicate_cluster_id"])
    return clusters


__all__ = [
    "ClusterBuildPolicy",
    "build_duplicate_clusters",
    # public enums/constants used by callers/tests
    "TIER_1",
    "TIER_2",
    "TIER_3",
    "STATE_DUP",
    "STATE_NOT",
    "STATE_UNK",
    "CLUSTER_CONFIRMED",
    "CLUSTER_POSSIBLE",
    "CLUSTER_UNKNOWN",
    "BASIS_T1",
    "BASIS_T2",
    "BASIS_T3",
    "BASIS_MIXED",
    "SCOPE_VALID",
    "SCOPE_INV_ID",
    "SCOPE_INV_CUT",
    "SCOPE_INV_POL",
    "STOP_RESOLVED",
    "STOP_UNKNOWN",
    "CONF_HIGH",
    "CONF_MED",
    "CONF_NONE",
]
