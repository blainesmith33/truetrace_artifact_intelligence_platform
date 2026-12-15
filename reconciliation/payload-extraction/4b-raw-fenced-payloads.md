# Raw JSON Fenced Payload Recovery — 4b

Source: `TrueTrace/4b. Duplicate & Mislabel Detection_697e876d-4aa0-8331-bfcc-5b5d3257f764.raw.json`; conversation ID: `697e876d-4aa0-8331-bfcc-5b5d3257f764`.

Visible user/assistant/tool message text only. Internal thoughts/reasoning message types excluded. Original raw export unchanged. Credential-like pattern matches are redacted in this derivative; a match is a review lead, not proof of an actual secret.

- Fenced payloads: 88
- Redactions: 0
- Payloads remain historical candidates, not verified current implementation.

## Payload 1

- Message: `15ac18ec-dc69-4fac-ac07-16a93ae08f16` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/dupe_mislabel/schemas/__init__.py

```

## Payload 2

- Message: `15ac18ec-dc69-4fac-ac07-16a93ae08f16` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/dupe_mislabel/schemas/__init__.py`, `src/aletheia_forensis/tests/test_dupe_mislabel_canonical.py`
- Redactions: 0

```python
from aletheia_forensis.dupe_mislabel.canonical import canonical_json_bytes


def test_canonical_json_bytes_is_deterministic_for_dict_key_order():
    a = {"b": 2, "a": 1, "c": {"y": 9, "x": 8}}
    b = {"c": {"x": 8, "y": 9}, "a": 1, "b": 2}

    ba = canonical_json_bytes(a)
    bb = canonical_json_bytes(b)

    assert ba == bb
    assert ba == b'{"a":1,"b":2,"c":{"x":8,"y":9}}'


def test_canonical_json_bytes_preserves_list_order():
    a = {"x": [1, 2, 3]}
    b = {"x": [3, 2, 1]}
    assert canonical_json_bytes(a) != canonical_json_bytes(b)


def test_canonical_json_bytes_rejects_nan():
    try:
        canonical_json_bytes({"x": float("nan")})
        raise AssertionError("expected canonicalization to reject NaN")
    except ValueError:
        pass

```

## Payload 3

- Message: `15ac18ec-dc69-4fac-ac07-16a93ae08f16` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_dupe_mislabel_ids.py`
- Redactions: 0

```python
from aletheia_forensis.dupe_mislabel.ids import blake3_id_from_obj


def test_blake3_id_from_obj_is_deterministic_for_equivalent_objects():
    a = {"b": 2, "a": 1, "c": {"y": 9, "x": 8}}
    b = {"c": {"x": 8, "y": 9}, "a": 1, "b": 2}

    ida = blake3_id_from_obj(a)
    idb = blake3_id_from_obj(b)

    assert ida == idb
    assert ida.startswith("blake3:")
    assert len(ida) == len("blake3:") + 64

```

## Payload 4

- Message: `15ac18ec-dc69-4fac-ac07-16a93ae08f16` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_dupe_mislabel_ids.py`, `src/aletheia_forensis/tests/test_dupe_mislabel_validate_strict.py`
- Redactions: 0

```python
from aletheia_forensis.dupe_mislabel.validate import (
    SchemaValidationError,
    SchemaVersionError,
    validate_artifact,
)


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def test_validate_artifact_rejects_missing_schema_version():
    try:
        validate_artifact({"x": 1})
        raise AssertionError("expected SchemaValidationError")
    except SchemaValidationError:
        pass


def test_validate_artifact_rejects_unknown_schema_version():
    try:
        validate_artifact({"schema_version": "NopeSchema:999"})
        raise AssertionError("expected SchemaVersionError")
    except SchemaVersionError:
        pass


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

    validate_artifact(obj)  # should not raise

```

## Payload 5

- Message: `15ac18ec-dc69-4fac-ac07-16a93ae08f16` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel

```

## Payload 6

- Message: `15ac18ec-dc69-4fac-ac07-16a93ae08f16` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q

```

## Payload 7

- Message: `1a418f1d-09c3-430e-ad08-5f3b16195bfc` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py
src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py

```

## Payload 8

- Message: `1a418f1d-09c3-430e-ad08-5f3b16195bfc` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py`, `src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py`
- Redactions: 0

```python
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
                    confidence=CONF_NONE,
                    stop_state=STOP_UNKNOWN,
                )
                cluster_id = blake3_id_from_obj(core)
                obj = dict(core)
                obj["duplicate_cluster_id"] = cluster_id
                obj["evaluation_timestamp_utc"] = _now_utc_iso()
                validate_artifact(obj)
                clusters.append(obj)
                continue

            # If both endpoints are in the same confirmed cluster, augment it (basis becomes MIXED)
            if ra is not None and rb is not None and ra == rb and ra in root_to_cluster_idx:
                idx = root_to_cluster_idx[ra]
                c = clusters[idx]
                # add supporting id deterministically
                s = set(c["supporting_duplicate_object_ids"])
                if doid not in s:
                    c["supporting_duplicate_object_ids"] = sorted(list(s | {doid}))
                if c["basis"] in (BASIS_T1, BASIS_T2):
                    c["basis"] = BASIS_MIXED
                # note: identity_scope remains None for base confirmed cluster
                # Recompute ID deterministically? NO: IDs must be deterministic from content.
                # Therefore we must rebuild the object deterministically.
                core = {k: v for k, v in c.items() if k not in ("duplicate_cluster_id", "evaluation_timestamp_utc")}
                new_id = blake3_id_from_obj(core)
                c["duplicate_cluster_id"] = new_id
                # keep timestamp updated to now (non-deterministic allowed by design)
                c["evaluation_timestamp_utc"] = _now_utc_iso()
                validate_artifact(c)
                continue

            # Bridging two different base groups => POSSIBLE cluster
            if ra is None or rb is None:
                continue
            if ra == rb:
                continue

            # Only bridge confirmed base clusters; if either side is singleton, still allowed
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
            cluster_id = blake3_id_from_obj(core)
            obj = dict(core)
            obj["duplicate_cluster_id"] = cluster_id
            obj["evaluation_timestamp_utc"] = _now_utc_iso()
            validate_artifact(obj)
            clusters.append(obj)

    # Conflict/contradiction detection:
    # If a cluster contains both endpoints of a NOT_DUPLICATE edge, cluster becomes UNKNOWN.
    # Deterministic: we mutate by rebuilding core and re-hashing.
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
        # keep supporting ids unchanged (they explain how we got here)

        new_id = blake3_id_from_obj(core)
        out = dict(core)
        out["duplicate_cluster_id"] = new_id
        out["evaluation_timestamp_utc"] = _now_utc_iso()
        validate_artifact(out)
        return out

    clusters = [_apply_conflict_rules(c) for c in clusters]

    # Final deterministic order
    clusters.sort(key=lambda x: x["duplicate_cluster_id"])
    return clusters

```

## Payload 9

- Message: `1a418f1d-09c3-430e-ad08-5f3b16195bfc` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py`
- Redactions: 0

```python
from aletheia_forensis.dupe_mislabel.duplicate_object import (
    TIER_1,
    TIER_2,
    TIER_3,
    Tier3Inputs,
    build_duplicate_object,
)
from aletheia_forensis.dupe_mislabel.duplicate_cluster import (
    ClusterBuildPolicy,
    build_duplicate_clusters,
)


def _fake_id(ch: str) -> str:
    hexch = format(ord(ch) % 16, "x")
    return "blake3:" + (hexch * 64)


def test_tier1_transitivity_creates_confirmed_cluster_of_three():
    p = _fake_id("p")
    e = _fake_id("e")
    t = _fake_id("t")
    f1, f2, f3 = _fake_id("1"), _fake_id("2"), _fake_id("3")

    ab = build_duplicate_object(
        policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
        file_a_id=f1, file_b_id=f2, tier=TIER_1,
        file_hash_a=_fake_id("h"), file_hash_b=_fake_id("h"),
    )
    bc = build_duplicate_object(
        policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
        file_a_id=f2, file_b_id=f3, tier=TIER_1,
        file_hash_a=_fake_id("x"), file_hash_b=_fake_id("x"),
    )

    clusters = build_duplicate_clusters(
        policy_snapshot_id=p,
        evidence_snapshot_id=e,
        toolchain_manifest_id=t,
        duplicate_objects=[ab, bc],
        policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
    )

    # One confirmed cluster of three
    confirmed = [c for c in clusters if c["cluster_state"] == "DUPLICATE_CLUSTER_CONFIRMED"]
    assert len(confirmed) == 1
    assert confirmed[0]["files"] == sorted([f1, f2, f3])
    assert confirmed[0]["basis"] == "TIER_1_ALL"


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
        video_stream_hash_a=_fake_id("v2"), video_stream_hash_b=_fake_id("v2"),
        audio_stream_hash_a=_fake_id("a2"), audio_stream_hash_b=_fake_id("a2"),
    )

    clusters = build_duplicate_clusters(
        policy_snapshot_id=p,
        evidence_snapshot_id=e,
        toolchain_manifest_id=t,
        duplicate_objects=[ab, bc],
        policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
    )

    confirmed = [c for c in clusters if c["cluster_state"] == "DUPLICATE_CLUSTER_CONFIRMED"]
    assert len(confirmed) == 1
    assert confirmed[0]["files"] == sorted([f1, f2, f3])
    assert confirmed[0]["basis"] == "TIER_2_ALL"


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
        video_stream_hash_a=_fake_id("v2"), video_stream_hash_b=_fake_id("v2"),
        audio_stream_hash_a=_fake_id("a2"), audio_stream_hash_b=_fake_id("a2"),
    )

    bridge = build_duplicate_object(
        policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
        file_a_id=f2, file_b_id=f3, tier=TIER_3,
        tier3=Tier3Inputs(
            identity_resolved_both=True,
            same_canonical_identity=True,
            no_authoritative_conflicts=True,
            runtime_within_tolerance=True,
            independent_signals_met=True,
        ),
        identity_stop_state_a="RESOLVED",
        identity_stop_state_b="RESOLVED",
        identity_object_id=_fake_id("i"),
        cut_descriptor_id=_fake_id("c"),
        policy_lineage_compatible=True,
    )

    clusters = build_duplicate_clusters(
        policy_snapshot_id=p,
        evidence_snapshot_id=e,
        toolchain_manifest_id=t,
        duplicate_objects=[c12, c34, bridge],
        policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
    )

    possible = [c for c in clusters if c["cluster_state"] == "DUPLICATE_CLUSTER_POSSIBLE"]
    assert len(possible) >= 1
    assert sorted([f1, f2, f3, f4]) in [c["files"] for c in possible]
    # The possible cluster must be Tier 3 supported
    for c in possible:
        if c["files"] == sorted([f1, f2, f3, f4]):
            assert c["basis"] == "TIER_3_SUPPORTED"
            break


def test_contradiction_not_duplicate_edge_forces_unknown_cluster():
    p = _fake_id("p")
    e = _fake_id("e")
    t = _fake_id("t")
    f1, f2, f3 = _fake_id("1"), _fake_id("2"), _fake_id("3")

    ab = build_duplicate_object(
        policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
        file_a_id=f1, file_b_id=f2, tier=TIER_1,
        file_hash_a=_fake_id("h"), file_hash_b=_fake_id("h"),
    )
    bc = build_duplicate_object(
        policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
        file_a_id=f2, file_b_id=f3, tier=TIER_1,
        file_hash_a=_fake_id("x"), file_hash_b=_fake_id("x"),
    )
    # Contradiction edge inside same cluster
    ac_not = build_duplicate_object(
        policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
        file_a_id=f1, file_b_id=f3, tier=TIER_1,
        file_hash_a=_fake_id("1"), file_hash_b=_fake_id("2"),
    )
    assert ac_not["state"] == "NOT_DUPLICATE"

    clusters = build_duplicate_clusters(
        policy_snapshot_id=p,
        evidence_snapshot_id=e,
        toolchain_manifest_id=t,
        duplicate_objects=[ab, bc, ac_not],
        policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
    )

    # Confirmed cluster should become UNKNOWN due to contradiction
    unknowns = [c for c in clusters if c["files"] == sorted([f1, f2, f3])]
    assert len(unknowns) >= 1
    assert unknowns[0]["cluster_state"] == "UNKNOWN"
    assert unknowns[0]["stop_state"] == "UNKNOWN"
    assert unknowns[0]["confidence"] == "NONE"

```

## Payload 10

- Message: `1a418f1d-09c3-430e-ad08-5f3b16195bfc` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel_duplicate_cluster
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel

```

## Payload 11

- Message: `328afb56-e5c5-41b5-80b7-1e8d8d9d830f` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `ids.py`, `identity_scope.py`, `mislabel_object.py`
- Redactions: 0

```text
src/aletheia_forensis/__init__.py
src/aletheia_forensis/dupe_mislabel/__init__.py
src/aletheia_forensis/dupe_mislabel/schemas/__init__.py

```

## Payload 12

- Message: `328afb56-e5c5-41b5-80b7-1e8d8d9d830f` (assistant, channel final)
- Language: `json`
- Nearby path hints: `src/aletheia_forensis/__init__.py`, `src/aletheia_forensis/dupe_mislabel/__init__.py`, `src/aletheia_forensis/dupe_mislabel/schemas/__init__.py`, `.vscode/settings.json`
- Redactions: 0

```json
{
  "python.defaultInterpreterPath": "${workspaceFolder}/.venv/bin/python",
  "python.analysis.extraPaths": ["${workspaceFolder}/src"]
}

```

## Payload 13

- Message: `328afb56-e5c5-41b5-80b7-1e8d8d9d830f` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `.vscode/settings.json`
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel_mislabel_object

```

## Payload 14

- Message: `328afb56-e5c5-41b5-80b7-1e8d8d9d830f` (assistant, channel final)
- Language: `py`
- Nearby path hints: `identity_scope.py`
- Redactions: 0

```py
from typing import List, Optional, Tuple

```

## Payload 15

- Message: `328afb56-e5c5-41b5-80b7-1e8d8d9d830f` (assistant, channel final)
- Language: `py`
- Nearby path hints: `identity_scope.py`
- Redactions: 0

```py
from typing import List, Optional

```

## Payload 16

- Message: `3476d07a-5727-4ae9-92a3-7b95797150f6` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/dupe_mislabel/schemas/__init__.py`
- Redactions: 0

```python
"""
Subsystem 4 schema package (required for importlib.resources).
"""

```

## Payload 17

- Message: `3476d07a-5727-4ae9-92a3-7b95797150f6` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/dupe_mislabel/schemas/__init__.py`, `__init__.py`
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel

```

## Payload 18

- Message: `4014fdb6-835f-4d34-859d-99801078d844` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `identity_scope.py`
- Redactions: 0

```text
src/aletheia_forensis/dupe_mislabel/
  identity_scope.py
  mislabel_object.py
src/aletheia_forensis/tests/
  test_dupe_mislabel_mislabel_object.py

```

## Payload 19

- Message: `4014fdb6-835f-4d34-859d-99801078d844` (assistant, channel final)
- Language: `python`
- Nearby path hints: `identity_scope.py`, `mislabel_object.py`, `test_dupe_mislabel_mislabel_object.py`, `src/aletheia_forensis/dupe_mislabel/identity_scope.py`
- Redactions: 0

```python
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

## Payload 20

- Message: `4014fdb6-835f-4d34-859d-99801078d844` (assistant, channel final)
- Language: `python`
- Nearby path hints: `duplicate_object.py`, `src/aletheia_forensis/dupe_mislabel/mislabel_object.py`
- Redactions: 0

```python
from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Sequence

from .ids import blake3_id_from_obj
from .identity_scope import derive_identity_scope_key
from .validate import validate_artifact

STOP_RESOLVED = "RESOLVED"

STATE_MISLABEL = "MISLABEL"
STATE_NOT = "NOT_MISLABEL"
STATE_UNK = "UNKNOWN"

CONF_NONE = "NONE"
CONF_HIGH = "HIGH"

STOP_STATE_RESOLVED = "RESOLVED"
STOP_STATE_UNKNOWN = "UNKNOWN"


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def build_mislabel_object(
    *,
    policy_snapshot_id: str,
    evidence_snapshot_id: str,
    toolchain_manifest_id: str,
    file_id: str,
    # claimed identity (descriptive; but used only for comparison + display)
    claimed_title: Optional[str],
    claimed_year: Optional[int],
    claimed_cut_descriptor: Optional[str],
    claim_source: str,
    parse_confidence: str,
    claimed_evidence_ids: Optional[Sequence[str]] = None,
    # resolved identity ref (authoritative)
    identity_object_id: Optional[str],
    identity_stop_state: str,
    # identity scope components (only meaningful if RESOLVED)
    cut_descriptor_id: Optional[str],
    policy_lineage_compatible: bool,
    # artifact-level evidence link
    evidence_ids: Optional[Sequence[str]] = None,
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

    identity_scope_key = None
    if identity_stop_state == STOP_RESOLVED:
        scope = derive_identity_scope_key(
            identity_stop_state_a=STOP_RESOLVED,
            identity_stop_state_b=STOP_RESOLVED,
            identity_object_id=identity_object_id,
            cut_descriptor_id=cut_descriptor_id,
            policy_lineage_compatible=policy_lineage_compatible,
        )
        identity_scope_key = scope.identity_scope_key
        # Note: MislabelObject schema wants identity_scope_key if RESOLVED (nullable allowed),
        # but the design text says "(if RESOLVED)" meaning present; null is allowed by schema.

    # Gating rules
    if identity_stop_state != STOP_RESOLVED:
        blockers.append("BLOCKER_IDENTITY_NOT_RESOLVED")
        state = STATE_UNK
    elif parse_confidence != "HIGH":
        blockers.append("BLOCKER_PARSE_CONFIDENCE_NOT_HIGH")
        state = STATE_UNK
    else:
        # Comparison: we cannot infer; we only use explicit equality/contradiction.
        # "Exact match" means all non-null claimed fields match corresponding resolved fields.
        # But we do NOT have resolved title/year/cut values here; the authoritative identity
        # is referenced by identity_object_id. Therefore, comparison must be performed by
        # the caller who has those resolved values.

        # To obey the locked spec without invention, we require caller-provided comparison result.
        raise ValueError(
            "MislabelObject builder requires caller-provided comparison result "
            "(exact_match / affirmative_contradiction) per locked design; "
            "do not infer from references here."
        )

    confidence = CONF_NONE if state == STATE_UNK else CONF_HIGH
    stop_state = STOP_STATE_UNKNOWN if state == STATE_UNK else STOP_STATE_RESOLVED

    core_for_id = {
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

    mislabel_object_id = blake3_id_from_obj(core_for_id)

    obj: Dict[str, Any] = dict(core_for_id)
    obj["mislabel_object_id"] = mislabel_object_id
    obj["evaluation_timestamp_utc"] = _now_utc_iso()

    validate_artifact(obj)
    return obj

```

## Payload 21

- Message: `44e3abba-bc90-4954-bda1-54db726270cf` (assistant, channel final)
- Language: `python`
- Nearby path hints: `mislabel_object.py`, `src/aletheia_forensis/dupe_mislabel/mislabel_object.py`
- Redactions: 0

```python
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

## Payload 22

- Message: `44e3abba-bc90-4954-bda1-54db726270cf` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_dupe_mislabel_mislabel_object.py`
- Redactions: 0

```python
from aletheia_forensis.dupe_mislabel.mislabel_object import (
    ResolvedIdentityView,
    build_mislabel_object,
)

STOP_RESOLVED = "RESOLVED"


def _fake_id(ch: str) -> str:
    hexch = format(ord(ch) % 16, "x")
    return "blake3:" + (hexch * 64)


def test_unresolved_identity_forces_unknown():
    obj = build_mislabel_object(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=_fake_id("t"),
        file_id=_fake_id("f"),
        claimed_title="Movie",
        claimed_year=2001,
        claimed_cut_descriptor="Theatrical",
        claim_source="FILENAME",
        parse_confidence="HIGH",
        identity_object_id=_fake_id("i"),
        identity_stop_state="UNKNOWN",
        resolved=None,
        policy_lineage_compatible=True,
    )
    assert obj["state"] == "UNKNOWN"
    assert obj["confidence"] == "NONE"
    assert obj["stop_state"] == "UNKNOWN"


def test_parse_confidence_not_high_forces_unknown():
    obj = build_mislabel_object(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=_fake_id("t"),
        file_id=_fake_id("f"),
        claimed_title="Movie",
        claimed_year=2001,
        claimed_cut_descriptor="Theatrical",
        claim_source="FILENAME",
        parse_confidence="MEDIUM",
        identity_object_id=_fake_id("i"),
        identity_stop_state=STOP_RESOLVED,
        resolved=ResolvedIdentityView(
            resolved_title="Movie",
            resolved_year=2001,
            resolved_cut_descriptor="Theatrical",
            cut_descriptor_id=_fake_id("c"),
        ),
        policy_lineage_compatible=True,
    )
    assert obj["state"] == "UNKNOWN"
    assert obj["confidence"] == "NONE"
    assert obj["stop_state"] == "UNKNOWN"


def test_exact_match_yields_not_mislabel():
    obj = build_mislabel_object(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=_fake_id("t"),
        file_id=_fake_id("f"),
        claimed_title="Movie",
        claimed_year=2001,
        claimed_cut_descriptor="Theatrical",
        claim_source="FILENAME",
        parse_confidence="HIGH",
        identity_object_id=_fake_id("i"),
        identity_stop_state=STOP_RESOLVED,
        resolved=ResolvedIdentityView(
            resolved_title="Movie",
            resolved_year=2001,
            resolved_cut_descriptor="Theatrical",
            cut_descriptor_id=_fake_id("c"),
        ),
        policy_lineage_compatible=True,
    )
    assert obj["state"] == "NOT_MISLABEL"
    assert obj["confidence"] == "HIGH"
    assert obj["stop_state"] == "RESOLVED"


def test_affirmative_contradiction_yields_mislabel():
    obj = build_mislabel_object(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=_fake_id("t"),
        file_id=_fake_id("f"),
        claimed_title="Wrong Movie",
        claimed_year=2001,
        claimed_cut_descriptor="Theatrical",
        claim_source="FILENAME",
        parse_confidence="HIGH",
        identity_object_id=_fake_id("i"),
        identity_stop_state=STOP_RESOLVED,
        resolved=ResolvedIdentityView(
            resolved_title="Movie",
            resolved_year=2001,
            resolved_cut_descriptor="Theatrical",
            cut_descriptor_id=_fake_id("c"),
        ),
        policy_lineage_compatible=True,
    )
    assert obj["state"] == "MISLABEL"
    assert obj["confidence"] == "HIGH"
    assert obj["stop_state"] == "RESOLVED"


def test_not_exact_and_not_contradiction_yields_unknown():
    # Claimed values are incomplete: not exact match; also no affirmative contradiction.
    obj = build_mislabel_object(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=_fake_id("t"),
        file_id=_fake_id("f"),
        claimed_title="Movie",
        claimed_year=None,  # incomplete
        claimed_cut_descriptor=None,  # incomplete
        claim_source="FILENAME",
        parse_confidence="HIGH",
        identity_object_id=_fake_id("i"),
        identity_stop_state=STOP_RESOLVED,
        resolved=ResolvedIdentityView(
            resolved_title="Movie",
            resolved_year=2001,
            resolved_cut_descriptor="Theatrical",
            cut_descriptor_id=_fake_id("c"),
        ),
        policy_lineage_compatible=True,
    )
    assert obj["state"] == "UNKNOWN"
    assert obj["confidence"] == "NONE"
    assert obj["stop_state"] == "UNKNOWN"

```

## Payload 23

- Message: `44e3abba-bc90-4954-bda1-54db726270cf` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel_mislabel_object

```

## Payload 24

- Message: `44e3abba-bc90-4954-bda1-54db726270cf` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel

```

## Payload 25

- Message: `45bc164c-5082-481d-b616-64eca3b235f8` (assistant, channel final)
- Language: `python`
- Nearby path hints: `identity_scope.py`, `src/aletheia_forensis/dupe_mislabel/identity_scope.py`
- Redactions: 0

```python
from __future__ import annotations

from dataclasses import dataclass
from typing import List, Optional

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

## Payload 26

- Message: `5a1f0881-0d59-4167-8ef3-116d205ca820` (assistant, channel final)
- Language: `py`
- Nearby path hints: `identity_scope.py`
- Redactions: 0

```py
  from typing import List, Optional, Tuple
  
```

## Payload 27

- Message: `5a1f0881-0d59-4167-8ef3-116d205ca820` (assistant, channel final)
- Language: `py`
- Nearby path hints: `identity_scope.py`
- Redactions: 0

```py
  from typing import List, Optional
  
```

## Payload 28

- Message: `5aef0088-9956-43a6-929b-bab185c372b5` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/dupe_mislabel/correction_plan.py`
- Redactions: 0

```python
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Sequence

from .ids import blake3_id_from_obj
from .validate import validate_artifact


ACTION_PROPOSE_RENAME = "PROPOSE_RENAME"
ACTION_PROPOSE_MOVE = "PROPOSE_MOVE"
ACTION_MARK_REDUNDANT = "MARK_REDUNDANT"
ACTION_GROUP_UNDER_CANONICAL = "GROUP_UNDER_CANONICAL"

_ALLOWED_ACTIONS = {
    ACTION_PROPOSE_RENAME,
    ACTION_PROPOSE_MOVE,
    ACTION_MARK_REDUNDANT,
    ACTION_GROUP_UNDER_CANONICAL,
}

_FORBIDDEN_ACTIONS = {
    "DELETE",
    "OVERWRITE",
    "TRANSCODE",
    "REMUX",
    "MUTATE_METADATA",
}

STOP_STATE_RESOLVED = "RESOLVED"


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


@dataclass(frozen=True)
class PlanItemInput:
    action_type: str
    target_file_id: str
    proposed_path: Optional[str] = None
    proposed_name: Optional[str] = None
    duplicate_object_ids: Optional[Sequence[str]] = None
    mislabel_object_ids: Optional[Sequence[str]] = None
    evidence_ids: Optional[Sequence[str]] = None
    preconditions: Optional[Sequence[str]] = None

    # Schema wants reversal_recipe as a string
    reversal_recipe: str = "REVERSE_BY_RESTORING_PREVIOUS_PATH_AND_NAME"


class CorrectionPlanError(ValueError):
    pass


def build_correction_plan(
    *,
    policy_snapshot_id: str,
    evidence_snapshot_ids: Sequence[str],
    toolchain_manifest_id: str,
    plan_items: Sequence[PlanItemInput],
    reversibility_statement: str,
    dry_run_only: bool = True,
    requires_subsystem5_approval: bool = True,
) -> Dict[str, Any]:
    """
    LOCKED enforcement:
    - dry_run_only MUST be true (hard-fail if false)
    - requires_subsystem5_approval MUST be true (hard-fail if false)
    - Forbidden operations MUST hard-fail
    - Deterministic plan_hash from canonical content
    """

    if dry_run_only is not True:
        raise CorrectionPlanError("Violation: dry_run_only must be true")
    if requires_subsystem5_approval is not True:
        raise CorrectionPlanError("Violation: requires_subsystem5_approval must be true")
    if not reversibility_statement:
        raise CorrectionPlanError("Missing reversibility_statement")

    built_items: List[Dict[str, Any]] = []

    for pi in plan_items:
        if pi.action_type in _FORBIDDEN_ACTIONS:
            raise CorrectionPlanError(f"Forbidden action_type: {pi.action_type}")
        if pi.action_type not in _ALLOWED_ACTIONS:
            raise CorrectionPlanError(f"Unsupported action_type: {pi.action_type}")

        if pi.action_type in (ACTION_PROPOSE_RENAME, ACTION_PROPOSE_MOVE):
            if (pi.proposed_path is None) and (pi.proposed_name is None):
                raise CorrectionPlanError(
                    f"{pi.action_type} requires proposed_path and/or proposed_name"
                )

        item_core: Dict[str, Any] = {
            "action_type": pi.action_type,
            "target_file_id": pi.target_file_id,
            "justification": {
                "duplicate_object_ids": sorted(set(pi.duplicate_object_ids or [])),
                "mislabel_object_ids": sorted(set(pi.mislabel_object_ids or [])),
                "evidence_ids": sorted(set(pi.evidence_ids or [])),
            },
            "preconditions": list(pi.preconditions or []),

            # Schema requires reversal_recipe as a string
            "reversal_recipe": pi.reversal_recipe,

            # Schema requires collision_check object with performed/collision_detected/details
            # For this subsystem: we DO NOT touch filesystem, so checks are "not performed".
            "collision_check": {
                "performed": False,
                "collision_detected": False,
                "details": "NOT_PERFORMED_DRY_RUN_ONLY",
            },
        }

        # Omit optional fields entirely when not present (schema does not allow null)
        if pi.proposed_path is not None:
            item_core["proposed_path"] = pi.proposed_path
        if pi.proposed_name is not None:
            item_core["proposed_name"] = pi.proposed_name

        item_id = blake3_id_from_obj(item_core)
        item = dict(item_core)
        item["item_id"] = item_id
        built_items.append(item)

    built_items.sort(key=lambda x: x["item_id"])

    core_for_hash: Dict[str, Any] = {
        "schema_version": "CorrectionPlanSchema:1",
        "policy_snapshot_id": policy_snapshot_id,
        "evidence_snapshot_ids": sorted(set(evidence_snapshot_ids)),
        "toolchain_manifest_id": toolchain_manifest_id,
        "created_timestamp_utc": _now_utc_iso(),
        "dry_run_only": True,
        "requires_subsystem5_approval": True,
        "reversibility_statement": reversibility_statement,
        "plan_items": built_items,
        "stop_state": STOP_STATE_RESOLVED,
    }

    # Deterministic IDs from canonical core (minus timestamp — but timestamp is inside core now).
    # We must keep determinism: therefore plan_hash must NOT depend on created_timestamp_utc.
    # We compute the hash from a timestamp-free canonical object.
    core_for_hash_id = dict(core_for_hash)
    core_for_hash_id.pop("created_timestamp_utc", None)

    plan_hash = blake3_id_from_obj(core_for_hash_id)

    obj = dict(core_for_hash)
    obj["plan_hash"] = plan_hash
    obj["plan_id"] = plan_hash

    validate_artifact(obj)
    return obj

```

## Payload 29

- Message: `5aef0088-9956-43a6-929b-bab185c372b5` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel_correction_plan
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel

```

## Payload 30

- Message: `5e5bcaa3-82a3-486f-b56a-518a2808090c` (assistant, channel final)
- Language: `py`
- Nearby path hints: `validate.py`
- Redactions: 0

```py
schema = jsonschema.Draft7Validator.META_SCHEMA and __import__("json").loads(data)

```

## Payload 31

- Message: `5e5bcaa3-82a3-486f-b56a-518a2808090c` (assistant, channel final)
- Language: `py`
- Nearby path hints: `validate.py`
- Redactions: 0

```py
import json
schema = json.loads(data)

```

## Payload 32

- Message: `5e5bcaa3-82a3-486f-b56a-518a2808090c` (assistant, channel final)
- Language: `python`
- Nearby path hints: `validate.py`, `src/aletheia_forensis/tests/test_dupe_mislabel_canonical.py`
- Redactions: 0

```python
from aletheia_forensis.dupe_mislabel.canonical import canonical_json_bytes


def test_canonical_json_bytes_is_deterministic_for_dict_key_order():
    a = {"b": 2, "a": 1, "c": {"y": 9, "x": 8}}
    b = {"c": {"x": 8, "y": 9}, "a": 1, "b": 2}

    ba = canonical_json_bytes(a)
    bb = canonical_json_bytes(b)

    assert ba == bb
    # Canonical JSON has no spaces and sorted keys
    assert ba == b'{"a":1,"b":2,"c":{"x":8,"y":9}}'


def test_canonical_json_bytes_preserves_list_order():
    a = {"x": [1, 2, 3]}
    b = {"x": [3, 2, 1]}
    assert canonical_json_bytes(a) != canonical_json_bytes(b)


def test_canonical_json_bytes_rejects_nan():
    # json.dumps(... allow_nan=False) should raise ValueError
    try:
        canonical_json_bytes({"x": float("nan")})
        raise AssertionError("expected canonicalization to reject NaN")
    except ValueError:
        pass

```

## Payload 33

- Message: `5e5bcaa3-82a3-486f-b56a-518a2808090c` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_dupe_mislabel_ids.py`
- Redactions: 0

```python
from aletheia_forensis.dupe_mislabel.ids import blake3_id_from_obj


def test_blake3_id_from_obj_is_deterministic_for_equivalent_objects():
    a = {"b": 2, "a": 1, "c": {"y": 9, "x": 8}}
    b = {"c": {"x": 8, "y": 9}, "a": 1, "b": 2}

    ida = blake3_id_from_obj(a)
    idb = blake3_id_from_obj(b)

    assert ida == idb
    assert ida.startswith("blake3:")
    assert len(ida) == len("blake3:") + 64

```

## Payload 34

- Message: `5e5bcaa3-82a3-486f-b56a-518a2808090c` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_dupe_mislabel_validate_strict.py`
- Redactions: 0

```python
from aletheia_forensis.dupe_mislabel.validate import (
    SchemaValidationError,
    SchemaVersionError,
    validate_artifact,
)


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def test_validate_artifact_rejects_missing_schema_version():
    try:
        validate_artifact({"x": 1})
        raise AssertionError("expected SchemaValidationError")
    except SchemaValidationError:
        pass


def test_validate_artifact_rejects_unknown_schema_version():
    try:
        validate_artifact({"schema_version": "NopeSchema:999"})
        raise AssertionError("expected SchemaVersionError")
    except SchemaVersionError:
        pass


def test_validate_artifact_accepts_minimal_duplicate_object_shape():
    # This is not a “real” DuplicateObject; it's just enough fields to pass schema.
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

    validate_artifact(obj)  # should not raise

```

## Payload 35

- Message: `5e5bcaa3-82a3-486f-b56a-518a2808090c` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q

```

## Payload 36

- Message: `5e5bcaa3-82a3-486f-b56a-518a2808090c` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel

```

## Payload 37

- Message: `5e5bcaa3-82a3-486f-b56a-518a2808090c` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `__init__.py`
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q
PYTHONPATH=src .venv/bin/python -m pytest -q

```

## Payload 38

- Message: `7a091d3d-9de7-4f20-b838-d11bc0203526` (assistant, channel final)
- Language: `json`
- Nearby path hints: none
- Redactions: 0

```json
"stop_state": "RESOLVED"

```

## Payload 39

- Message: `7a091d3d-9de7-4f20-b838-d11bc0203526` (assistant, channel final)
- Language: `json`
- Nearby path hints: none
- Redactions: 0

```json
"collision_check": { ... }   // object

```

## Payload 40

- Message: `7a091d3d-9de7-4f20-b838-d11bc0203526` (assistant, channel final)
- Language: `json`
- Nearby path hints: none
- Redactions: 0

```json
"collision_check": "MUST_CHECK_NO_EXISTING_TARGET_COLLISION"  // string ❌

```

## Payload 41

- Message: `7a091d3d-9de7-4f20-b838-d11bc0203526` (assistant, channel final)
- Language: `json`
- Nearby path hints: none
- Redactions: 0

```json
"proposed_path": string (optional)
"proposed_name": string (optional)

```

## Payload 42

- Message: `7a091d3d-9de7-4f20-b838-d11bc0203526` (assistant, channel final)
- Language: `json`
- Nearby path hints: none
- Redactions: 0

```json
"proposed_path": null   ❌
"proposed_name": null   ❌

```

## Payload 43

- Message: `7a091d3d-9de7-4f20-b838-d11bc0203526` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/dupe_mislabel/correction_plan.py

```

## Payload 44

- Message: `7a091d3d-9de7-4f20-b838-d11bc0203526` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/dupe_mislabel/correction_plan.py`
- Redactions: 0

```python
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Sequence

from .ids import blake3_id_from_obj
from .validate import validate_artifact


ACTION_PROPOSE_RENAME = "PROPOSE_RENAME"
ACTION_PROPOSE_MOVE = "PROPOSE_MOVE"
ACTION_MARK_REDUNDANT = "MARK_REDUNDANT"
ACTION_GROUP_UNDER_CANONICAL = "GROUP_UNDER_CANONICAL"

_ALLOWED_ACTIONS = {
    ACTION_PROPOSE_RENAME,
    ACTION_PROPOSE_MOVE,
    ACTION_MARK_REDUNDANT,
    ACTION_GROUP_UNDER_CANONICAL,
}

_FORBIDDEN_ACTIONS = {
    "DELETE",
    "OVERWRITE",
    "TRANSCODE",
    "REMUX",
    "MUTATE_METADATA",
}

STOP_STATE_RESOLVED = "RESOLVED"


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


@dataclass(frozen=True)
class PlanItemInput:
    action_type: str
    target_file_id: str
    proposed_path: Optional[str] = None
    proposed_name: Optional[str] = None
    duplicate_object_ids: Optional[Sequence[str]] = None
    mislabel_object_ids: Optional[Sequence[str]] = None
    evidence_ids: Optional[Sequence[str]] = None
    preconditions: Optional[Sequence[str]] = None


class CorrectionPlanError(ValueError):
    pass


def build_correction_plan(
    *,
    policy_snapshot_id: str,
    evidence_snapshot_ids: Sequence[str],
    toolchain_manifest_id: str,
    plan_items: Sequence[PlanItemInput],
    reversibility_statement: str,
    dry_run_only: bool = True,
    requires_subsystem5_approval: bool = True,
) -> Dict[str, Any]:

    if dry_run_only is not True:
        raise CorrectionPlanError("dry_run_only must be true")

    if requires_subsystem5_approval is not True:
        raise CorrectionPlanError("requires_subsystem5_approval must be true")

    if not reversibility_statement:
        raise CorrectionPlanError("Missing reversibility_statement")

    built_items: List[Dict[str, Any]] = []

    for pi in plan_items:
        if pi.action_type in _FORBIDDEN_ACTIONS:
            raise CorrectionPlanError(f"Forbidden action_type: {pi.action_type}")

        if pi.action_type not in _ALLOWED_ACTIONS:
            raise CorrectionPlanError(f"Unsupported action_type: {pi.action_type}")

        item_core: Dict[str, Any] = {
            "action_type": pi.action_type,
            "target_file_id": pi.target_file_id,
            "justification": {
                "duplicate_object_ids": sorted(set(pi.duplicate_object_ids or [])),
                "mislabel_object_ids": sorted(set(pi.mislabel_object_ids or [])),
                "evidence_ids": sorted(set(pi.evidence_ids or [])),
            },
            "preconditions": list(pi.preconditions or []),
            "reversal_recipe": {
                "type": "RESTORE_PREVIOUS_PATH_AND_NAME"
            },
            "collision_check": {
                "type": "NO_EXISTING_TARGET"
            },
        }

        # Omit optional fields unless present
        if pi.proposed_path is not None:
            item_core["proposed_path"] = pi.proposed_path
        if pi.proposed_name is not None:
            item_core["proposed_name"] = pi.proposed_name

        item_id = blake3_id_from_obj(item_core)
        item = dict(item_core)
        item["item_id"] = item_id
        built_items.append(item)

    built_items.sort(key=lambda x: x["item_id"])

    core_for_hash: Dict[str, Any] = {
        "schema_version": "CorrectionPlanSchema:1",
        "policy_snapshot_id": policy_snapshot_id,
        "evidence_snapshot_ids": sorted(set(evidence_snapshot_ids)),
        "toolchain_manifest_id": toolchain_manifest_id,
        "dry_run_only": True,
        "requires_subsystem5_approval": True,
        "reversibility_statement": reversibility_statement,
        "plan_items": built_items,
        "stop_state": STOP_STATE_RESOLVED,
    }

    plan_hash = blake3_id_from_obj(core_for_hash)

    obj = dict(core_for_hash)
    obj["plan_hash"] = plan_hash
    obj["plan_id"] = plan_hash
    obj["created_timestamp_utc"] = _now_utc_iso()

    validate_artifact(obj)
    return obj

```

## Payload 45

- Message: `7a091d3d-9de7-4f20-b838-d11bc0203526` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel_correction_plan
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel

```

## Payload 46

- Message: `7fee7c1a-7e10-44c4-9861-a95f0a9b1aa8` (assistant, channel final)
- Language: `py`
- Nearby path hints: none
- Redactions: 0

```py
hexch = format(ord(ch) % 16, "x")

```

## Payload 47

- Message: `7fee7c1a-7e10-44c4-9861-a95f0a9b1aa8` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py`
- Redactions: 0

```python
from aletheia_forensis.dupe_mislabel.duplicate_object import (
    TIER_1,
    TIER_2,
    TIER_3,
    Tier3Inputs,
    build_duplicate_object,
)
from aletheia_forensis.dupe_mislabel.duplicate_cluster import (
    ClusterBuildPolicy,
    build_duplicate_clusters,
)


def _fake_id(s: str) -> str:
    # Deterministically map ANY string to a valid hex nibble (0-9a-f).
    # Using sum of codepoints keeps it stable and avoids ord() length issues.
    total = sum(ord(c) for c in s) % 16
    hexch = format(total, "x")
    return "blake3:" + (hexch * 64)


def test_tier1_transitivity_creates_confirmed_cluster_of_three():
    p = _fake_id("p")
    e = _fake_id("e")
    t = _fake_id("t")
    f1, f2, f3 = _fake_id("1"), _fake_id("2"), _fake_id("3")

    ab = build_duplicate_object(
        policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
        file_a_id=f1, file_b_id=f2, tier=TIER_1,
        file_hash_a=_fake_id("h"), file_hash_b=_fake_id("h"),
    )
    bc = build_duplicate_object(
        policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
        file_a_id=f2, file_b_id=f3, tier=TIER_1,
        file_hash_a=_fake_id("x"), file_hash_b=_fake_id("x"),
    )

    clusters = build_duplicate_clusters(
        policy_snapshot_id=p,
        evidence_snapshot_id=e,
        toolchain_manifest_id=t,
        duplicate_objects=[ab, bc],
        policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
    )

    confirmed = [c for c in clusters if c["cluster_state"] == "DUPLICATE_CLUSTER_CONFIRMED"]
    assert len(confirmed) == 1
    assert confirmed[0]["files"] == sorted([f1, f2, f3])
    assert confirmed[0]["basis"] == "TIER_1_ALL"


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
        video_stream_hash_a=_fake_id("v2"), video_stream_hash_b=_fake_id("v2"),
        audio_stream_hash_a=_fake_id("a2"), audio_stream_hash_b=_fake_id("a2"),
    )

    clusters = build_duplicate_clusters(
        policy_snapshot_id=p,
        evidence_snapshot_id=e,
        toolchain_manifest_id=t,
        duplicate_objects=[ab, bc],
        policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
    )

    confirmed = [c for c in clusters if c["cluster_state"] == "DUPLICATE_CLUSTER_CONFIRMED"]
    assert len(confirmed) == 1
    assert confirmed[0]["files"] == sorted([f1, f2, f3])
    assert confirmed[0]["basis"] == "TIER_2_ALL"


def test_tier3_bridge_creates_possible_cluster_when_transitivity_disabled():
    p = _fake_id("p")
    e = _fake_id("e")
    t = _fake_id("t")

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
        video_stream_hash_a=_fake_id("v2"), video_stream_hash_b=_fake_id("v2"),
        audio_stream_hash_a=_fake_id("a2"), audio_stream_hash_b=_fake_id("a2"),
    )

    bridge = build_duplicate_object(
        policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
        file_a_id=f2, file_b_id=f3, tier=TIER_3,
        tier3=Tier3Inputs(
            identity_resolved_both=True,
            same_canonical_identity=True,
            no_authoritative_conflicts=True,
            runtime_within_tolerance=True,
            independent_signals_met=True,
        ),
        identity_stop_state_a="RESOLVED",
        identity_stop_state_b="RESOLVED",
        identity_object_id=_fake_id("i"),
        cut_descriptor_id=_fake_id("c"),
        policy_lineage_compatible=True,
    )

    clusters = build_duplicate_clusters(
        policy_snapshot_id=p,
        evidence_snapshot_id=e,
        toolchain_manifest_id=t,
        duplicate_objects=[c12, c34, bridge],
        policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
    )

    possible = [c for c in clusters if c["cluster_state"] == "DUPLICATE_CLUSTER_POSSIBLE"]
    assert len(possible) >= 1

    target_files = sorted([f1, f2, f3, f4])
    hit = [c for c in possible if c["files"] == target_files]
    assert hit, "expected a POSSIBLE bridge cluster over (1,2,3,4)"
    assert hit[0]["basis"] == "TIER_3_SUPPORTED"


def test_contradiction_not_duplicate_edge_forces_unknown_cluster():
    p = _fake_id("p")
    e = _fake_id("e")
    t = _fake_id("t")
    f1, f2, f3 = _fake_id("1"), _fake_id("2"), _fake_id("3")

    ab = build_duplicate_object(
        policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
        file_a_id=f1, file_b_id=f2, tier=TIER_1,
        file_hash_a=_fake_id("h"), file_hash_b=_fake_id("h"),
    )
    bc = build_duplicate_object(
        policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
        file_a_id=f2, file_b_id=f3, tier=TIER_1,
        file_hash_a=_fake_id("x"), file_hash_b=_fake_id("x"),
    )
    ac_not = build_duplicate_object(
        policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
        file_a_id=f1, file_b_id=f3, tier=TIER_1,
        file_hash_a=_fake_id("1"), file_hash_b=_fake_id("2"),
    )
    assert ac_not["state"] == "NOT_DUPLICATE"

    clusters = build_duplicate_clusters(
        policy_snapshot_id=p,
        evidence_snapshot_id=e,
        toolchain_manifest_id=t,
        duplicate_objects=[ab, bc, ac_not],
        policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
    )

    hit = [c for c in clusters if c["files"] == sorted([f1, f2, f3])]
    assert hit, "expected a cluster for (1,2,3)"
    assert hit[0]["cluster_state"] == "UNKNOWN"
    assert hit[0]["stop_state"] == "UNKNOWN"
    assert hit[0]["confidence"] == "NONE"

```

## Payload 48

- Message: `7fee7c1a-7e10-44c4-9861-a95f0a9b1aa8` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel_duplicate_cluster
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel

```

## Payload 49

- Message: `8140c556-3291-45ce-abb6-3e0c67db0dd8` (assistant, channel final)
- Language: `python`
- Nearby path hints: none
- Redactions: 0

```python
from .ids import blake3_id_from_obj
from .identity_scope import derive_identity_scope_key
from .validate import validate_artifact

```

## Payload 50

- Message: `afbcafeb-7457-4503-8702-d93035dbbcb5` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/dupe_mislabel/
├── canonical.py
├── ids.py

```

## Payload 51

- Message: `afbcafeb-7457-4503-8702-d93035dbbcb5` (assistant, channel final)
- Language: `python`
- Nearby path hints: `canonical.py`, `ids.py`, `src/aletheia_forensis/dupe_mislabel/canonical.py`
- Redactions: 0

```python
from __future__ import annotations

import json
from typing import Any


class CanonicalizationError(ValueError):
    pass


def canonical_json_bytes(obj: Any) -> bytes:
    """
    Deterministically serialize an object to canonical JSON bytes.

    Rules:
    - dict keys sorted
    - no insignificant whitespace
    - UTF-8 encoding
    - list order preserved
    - no NaN / Infinity allowed
    """
    try:
        text = json.dumps(
            obj,
            sort_keys=True,
            separators=(",", ":"),
            ensure_ascii=False,
            allow_nan=False,
        )
    except (TypeError, ValueError) as e:
        raise CanonicalizationError(f"Object not canonicalizable: {e}") from e

    return text.encode("utf-8")

```

## Payload 52

- Message: `afbcafeb-7457-4503-8702-d93035dbbcb5` (assistant, channel final)
- Language: `python`
- Nearby path hints: `ids.py`, `src/aletheia_forensis/dupe_mislabel/ids.py`
- Redactions: 0

```python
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

## Payload 53

- Message: `bfdd2b4e-8a63-4404-b12f-ab0ff264b045` (assistant, channel final)
- Language: `json`
- Nearby path hints: `.vscode/settings.json`
- Redactions: 0

```json
{
  "python.defaultInterpreterPath": "${workspaceFolder}/.venv/bin/python",
  "python.analysis.extraPaths": ["${workspaceFolder}/src"]
}

```

## Payload 54

- Message: `bfdd2b4e-8a63-4404-b12f-ab0ff264b045` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `.vscode/settings.json`
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -c "from aletheia_forensis.dupe_mislabel.mislabel_object import build_mislabel_object; print('IMPORT_OK')"

```

## Payload 55

- Message: `bfdd2b4e-8a63-4404-b12f-ab0ff264b045` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
cat .vscode/settings.json

```

## Payload 56

- Message: `c9556696-8968-4398-9000-0a484a7fcc56` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/dupe_mislabel/
src/aletheia_forensis/dupe_mislabel/schemas/

```

## Payload 57

- Message: `c9556696-8968-4398-9000-0a484a7fcc56` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/dupe_mislabel/__init__.py`
- Redactions: 0

```python
"""
Subsystem 4 — Duplicate & Mislabel Detection (implementation)

Design is locked. This package implements schema + validation first.
"""

```

## Payload 58

- Message: `c9556696-8968-4398-9000-0a484a7fcc56` (assistant, channel final)
- Language: `json`
- Nearby path hints: `src/aletheia_forensis/dupe_mislabel/__init__.py`, `src/aletheia_forensis/dupe_mislabel/schemas/duplicate_object.schema.json`
- Redactions: 0

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "$id": "DuplicateObjectSchema:1",
  "title": "DuplicateObjectSchema:1",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "duplicate_object_id",
    "policy_snapshot_id",
    "evidence_snapshot_id",
    "toolchain_manifest_id",
    "evaluation_timestamp_utc",
    "files",
    "tier",
    "state",
    "requirements",
    "evidence_ids",
    "identity_scope",
    "blockers",
    "confidence",
    "stop_state"
  ],
  "properties": {
    "schema_version": { "const": "DuplicateObjectSchema:1" },

    "duplicate_object_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
    "policy_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
    "evidence_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
    "toolchain_manifest_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

    "evaluation_timestamp_utc": { "type": "string", "format": "date-time" },

    "files": {
      "type": "object",
      "additionalProperties": false,
      "required": ["file_a_id", "file_b_id"],
      "properties": {
        "file_a_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
        "file_b_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
      }
    },

    "tier": {
      "type": "string",
      "enum": [
        "TIER_1_BYTE_IDENTICAL",
        "TIER_2_STREAM_IDENTICAL",
        "TIER_3_CONTENT_EQUIVALENT"
      ]
    },

    "state": { "type": "string", "enum": ["DUPLICATE", "NOT_DUPLICATE", "UNKNOWN"] },

    "requirements": {
      "type": "object",
      "additionalProperties": false,
      "required": ["satisfied", "missing", "failed"],
      "properties": {
        "satisfied": { "type": "array", "items": { "type": "string" } },
        "missing": { "type": "array", "items": { "type": "string" } },
        "failed": { "type": "array", "items": { "type": "string" } }
      }
    },

    "evidence_ids": {
      "type": "array",
      "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
    },

    "identity_scope": {
      "type": "object",
      "additionalProperties": false,
      "required": ["identity_scope_key", "identity_scope_status"],
      "properties": {
        "identity_scope_key": { "type": ["string", "null"], "pattern": "^blake3:[0-9a-f]{64}$" },
        "identity_scope_status": {
          "type": "string",
          "enum": [
            "SCOPE_VALID",
            "SCOPE_INVALID_IDENTITY_NOT_RESOLVED",
            "SCOPE_INVALID_CUT_UNDEFINED",
            "SCOPE_INVALID_POLICY_MISMATCH"
          ]
        }
      }
    },

    "blockers": { "type": "array", "items": { "type": "string" } },

    "confidence": { "type": "string", "enum": ["HIGH", "MEDIUM", "LOW", "NONE"] },

    "notes": { "type": "string" },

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

```

## Payload 59

- Message: `c9556696-8968-4398-9000-0a484a7fcc56` (assistant, channel final)
- Language: `json`
- Nearby path hints: `src/aletheia_forensis/dupe_mislabel/schemas/mislabel_object.schema.json`
- Redactions: 0

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "$id": "MislabelObjectSchema:1",
  "title": "MislabelObjectSchema:1",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "mislabel_object_id",
    "policy_snapshot_id",
    "evidence_snapshot_id",
    "toolchain_manifest_id",
    "evaluation_timestamp_utc",
    "file_id",
    "claimed_identity",
    "resolved_identity_ref",
    "state",
    "requirements",
    "evidence_ids",
    "blockers",
    "confidence",
    "stop_state"
  ],
  "properties": {
    "schema_version": { "const": "MislabelObjectSchema:1" },

    "mislabel_object_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
    "policy_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
    "evidence_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
    "toolchain_manifest_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

    "evaluation_timestamp_utc": { "type": "string", "format": "date-time" },

    "file_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

    "claimed_identity": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "claimed_title",
        "claimed_year",
        "claimed_cut_descriptor",
        "claim_source",
        "parse_confidence",
        "evidence_ids"
      ],
      "properties": {
        "claimed_title": { "type": ["string", "null"] },
        "claimed_year": { "type": ["integer", "null"], "minimum": 1800, "maximum": 3000 },
        "claimed_cut_descriptor": { "type": ["string", "null"] },
        "claim_source": {
          "type": "string",
          "enum": ["FILENAME", "PARENT_FOLDER", "LIBRARY_PATH_RULE", "SIDECAR_NFO", "UNKNOWN"]
        },
        "parse_confidence": { "type": "string", "enum": ["HIGH", "MEDIUM", "LOW", "NONE"] },
        "evidence_ids": {
          "type": "array",
          "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
        }
      }
    },

    "resolved_identity_ref": {
      "type": "object",
      "additionalProperties": false,
      "required": ["identity_object_id", "identity_stop_state", "identity_scope_key"],
      "properties": {
        "identity_object_id": { "type": ["string", "null"], "pattern": "^blake3:[0-9a-f]{64}$" },
        "identity_stop_state": {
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
        },
        "identity_scope_key": { "type": ["string", "null"], "pattern": "^blake3:[0-9a-f]{64}$" }
      }
    },

    "state": { "type": "string", "enum": ["MISLABEL", "NOT_MISLABEL", "UNKNOWN"] },

    "requirements": {
      "type": "object",
      "additionalProperties": false,
      "required": ["satisfied", "missing", "failed"],
      "properties": {
        "satisfied": { "type": "array", "items": { "type": "string" } },
        "missing": { "type": "array", "items": { "type": "string" } },
        "failed": { "type": "array", "items": { "type": "string" } }
      }
    },

    "evidence_ids": {
      "type": "array",
      "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
    },

    "blockers": { "type": "array", "items": { "type": "string" } },

    "confidence": { "type": "string", "enum": ["HIGH", "MEDIUM", "LOW", "NONE"] },

    "notes": { "type": "string" },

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

```

## Payload 60

- Message: `c9556696-8968-4398-9000-0a484a7fcc56` (assistant, channel final)
- Language: `json`
- Nearby path hints: `src/aletheia_forensis/dupe_mislabel/schemas/duplicate_cluster.schema.json`
- Redactions: 0

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "$id": "DuplicateClusterSchema:1",
  "title": "DuplicateClusterSchema:1",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "duplicate_cluster_id",
    "policy_snapshot_id",
    "evidence_snapshot_id",
    "toolchain_manifest_id",
    "evaluation_timestamp_utc",
    "identity_scope_key",
    "identity_scope_status",
    "files",
    "cluster_state",
    "basis",
    "supporting_duplicate_object_ids",
    "missing_requirements",
    "failed_requirements",
    "blockers",
    "confidence",
    "stop_state"
  ],
  "properties": {
    "schema_version": { "const": "DuplicateClusterSchema:1" },

    "duplicate_cluster_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
    "policy_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
    "evidence_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
    "toolchain_manifest_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

    "evaluation_timestamp_utc": { "type": "string", "format": "date-time" },

    "identity_scope_key": { "type": ["string", "null"], "pattern": "^blake3:[0-9a-f]{64}$" },
    "identity_scope_status": {
      "type": "string",
      "enum": [
        "SCOPE_VALID",
        "SCOPE_INVALID_IDENTITY_NOT_RESOLVED",
        "SCOPE_INVALID_CUT_UNDEFINED",
        "SCOPE_INVALID_POLICY_MISMATCH"
      ]
    },

    "files": {
      "type": "array",
      "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
    },

    "cluster_state": {
      "type": "string",
      "enum": ["DUPLICATE_CLUSTER_CONFIRMED", "DUPLICATE_CLUSTER_POSSIBLE", "UNKNOWN"]
    },

    "basis": {
      "type": "string",
      "enum": ["TIER_1_ALL", "TIER_2_ALL", "TIER_3_SUPPORTED", "MIXED"]
    },

    "supporting_duplicate_object_ids": {
      "type": "array",
      "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
    },

    "missing_requirements": { "type": "array", "items": { "type": "string" } },
    "failed_requirements": { "type": "array", "items": { "type": "string" } },

    "blockers": { "type": "array", "items": { "type": "string" } },

    "confidence": { "type": "string", "enum": ["HIGH", "MEDIUM", "LOW", "NONE"] },

    "notes": { "type": "string" },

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

```

## Payload 61

- Message: `c9556696-8968-4398-9000-0a484a7fcc56` (assistant, channel final)
- Language: `json`
- Nearby path hints: `src/aletheia_forensis/dupe_mislabel/schemas/correction_plan.schema.json`
- Redactions: 0

```json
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

```

## Payload 62

- Message: `c9556696-8968-4398-9000-0a484a7fcc56` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/dupe_mislabel/validate.py`
- Redactions: 0

```python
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

    schema = jsonschema.Draft7Validator.META_SCHEMA and __import__("json").loads(data)  # type: ignore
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

```

## Payload 63

- Message: `caa47c1e-5cf9-402e-98f6-a013fb2eb59b` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/dupe_mislabel/
  duplicate_object.py
src/aletheia_forensis/tests/
  test_dupe_mislabel_duplicate_object.py

```

## Payload 64

- Message: `caa47c1e-5cf9-402e-98f6-a013fb2eb59b` (assistant, channel final)
- Language: `python`
- Nearby path hints: `duplicate_object.py`, `test_dupe_mislabel_duplicate_object.py`, `src/aletheia_forensis/dupe_mislabel/duplicate_object.py`
- Redactions: 0

```python
from __future__ import annotations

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

                if tier3.independent_signals_met:
                    satisfied.append(REQ_T3_SIGNALS)
                else:
                    missing.append(REQ_T3_SIGNALS)

                # Tier 3: if any requirement missing/failed -> UNKNOWN (never NOT_DUPLICATE)
                if not missing and not failed:
                    state = STATE_DUP

    # Locked rule: failed[] => UNKNOWN (we do not implement any policy exception here)
    if failed:
        state = STATE_UNK

    # Locked rule: absence of evidence MUST NOT yield NOT_DUPLICATE
    # This is already enforced: state becomes NOT_DUPLICATE only when requirements are satisfied.

    # Locked rule: state=UNKNOWN => confidence=NONE
    confidence = CONF_NONE if state == STATE_UNK else CONF_HIGH

    # Stop-state compliance (locked list exists; mapping is deterministic here)
    stop_state = STOP_UNKNOWN if state == STATE_UNK else STOP_RESOLVED

    # Build artifact core (exclude timestamp from ID material to preserve determinism)
    core_for_id = {
        "schema_version": "DuplicateObjectSchema:1",
        "policy_snapshot_id": policy_snapshot_id,
        "evidence_snapshot_id": evidence_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "files": {"file_a_id": fa, "file_b_id": fb},
        "tier": tier,
        "state": state,
        "requirements": {"satisfied": satisfied, "missing": missing, "failed": failed},
        "evidence_ids": ev_ids,
        "identity_scope": {"identity_scope_key": identity_scope_key, "identity_scope_status": identity_scope_status},
        "blockers": blockers,
        "confidence": confidence,
        "stop_state": stop_state,
    }

    duplicate_object_id = blake3_id_from_obj(core_for_id)

    obj: Dict[str, Any] = dict(core_for_id)
    obj["duplicate_object_id"] = duplicate_object_id
    obj["evaluation_timestamp_utc"] = _now_utc_iso()

    # Schema validate
    validate_artifact(obj)
    return obj

```

## Payload 65

- Message: `caa47c1e-5cf9-402e-98f6-a013fb2eb59b` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_object.py`
- Redactions: 0

```python
from aletheia_forensis.dupe_mislabel.duplicate_object import (
    TIER_1,
    TIER_2,
    TIER_3,
    STATE_DUP,
    STATE_NOT,
    STATE_UNK,
    STOP_RESOLVED,
    STOP_UNKNOWN,
    Tier3Inputs,
    build_duplicate_object,
)


def _fake_id(ch: str) -> str:
    hexch = format(ord(ch) % 16, "x")
    return "blake3:" + (hexch * 64)


def test_tier1_duplicate_when_hashes_equal():
    obj = build_duplicate_object(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=_fake_id("t"),
        file_a_id=_fake_id("1"),
        file_b_id=_fake_id("2"),
        tier=TIER_1,
        file_hash_a=_fake_id("h"),
        file_hash_b=_fake_id("h"),
        evidence_ids=[_fake_id("x")],
    )
    assert obj["state"] == STATE_DUP
    assert obj["stop_state"] == STOP_RESOLVED


def test_tier1_not_duplicate_when_hashes_differ_and_present():
    obj = build_duplicate_object(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=_fake_id("t"),
        file_a_id=_fake_id("1"),
        file_b_id=_fake_id("2"),
        tier=TIER_1,
        file_hash_a=_fake_id("a"),
        file_hash_b=_fake_id("b"),
    )
    assert obj["state"] == STATE_NOT
    assert obj["stop_state"] == STOP_RESOLVED


def test_tier1_unknown_when_missing_evidence_never_yields_not_duplicate():
    obj = build_duplicate_object(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=_fake_id("t"),
        file_a_id=_fake_id("1"),
        file_b_id=_fake_id("2"),
        tier=TIER_1,
        file_hash_a=None,
        file_hash_b=_fake_id("h"),
    )
    assert obj["state"] == STATE_UNK
    assert obj["confidence"] == "NONE"
    assert obj["stop_state"] == STOP_UNKNOWN


def test_tier2_duplicate_when_both_stream_hashes_match():
    obj = build_duplicate_object(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=_fake_id("t"),
        file_a_id=_fake_id("1"),
        file_b_id=_fake_id("2"),
        tier=TIER_2,
        video_stream_hash_a=_fake_id("v"),
        video_stream_hash_b=_fake_id("v"),
        audio_stream_hash_a=_fake_id("a"),
        audio_stream_hash_b=_fake_id("a"),
    )
    assert obj["state"] == STATE_DUP
    assert obj["stop_state"] == STOP_RESOLVED


def test_tier2_not_duplicate_when_any_stream_hash_differs_and_all_present():
    obj = build_duplicate_object(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=_fake_id("t"),
        file_a_id=_fake_id("1"),
        file_b_id=_fake_id("2"),
        tier=TIER_2,
        video_stream_hash_a=_fake_id("v"),
        video_stream_hash_b=_fake_id("x"),
        audio_stream_hash_a=_fake_id("a"),
        audio_stream_hash_b=_fake_id("a"),
    )
    assert obj["state"] == STATE_NOT
    assert obj["stop_state"] == STOP_RESOLVED


def test_tier3_never_returns_not_duplicate_and_requires_all_requirements():
    obj = build_duplicate_object(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=_fake_id("t"),
        file_a_id=_fake_id("1"),
        file_b_id=_fake_id("2"),
        tier=TIER_3,
        tier3=Tier3Inputs(
            identity_resolved_both=True,
            same_canonical_identity=False,  # missing => UNKNOWN
            no_authoritative_conflicts=True,
            runtime_within_tolerance=True,
            independent_signals_met=True,
        ),
        identity_stop_state_a="RESOLVED",
        identity_stop_state_b="RESOLVED",
        identity_object_id=_fake_id("i"),
        cut_descriptor_id=_fake_id("c"),
        policy_lineage_compatible=True,
    )
    assert obj["state"] == STATE_UNK
    assert obj["stop_state"] == STOP_UNKNOWN
    assert obj["confidence"] == "NONE"

```

## Payload 66

- Message: `caa47c1e-5cf9-402e-98f6-a013fb2eb59b` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel_duplicate_object

```

## Payload 67

- Message: `caa47c1e-5cf9-402e-98f6-a013fb2eb59b` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel

```

## Payload 68

- Message: `d0ed48a9-9a82-4b90-b4ff-3a8c3c044a62` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/tests/test_dupe_mislabel_validate_strict.py

```

## Payload 69

- Message: `d0ed48a9-9a82-4b90-b4ff-3a8c3c044a62` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_dupe_mislabel_validate_strict.py`
- Redactions: 0

```python
from aletheia_forensis.dupe_mislabel.validate import (
    SchemaValidationError,
    SchemaVersionError,
    validate_artifact,
)


def _fake_id(ch: str) -> str:
    """
    Deterministically map any character to a valid hex nibble (0-9a-f)
    and produce a schema-valid blake3 ID.
    """
    hexch = format(ord(ch) % 16, "x")  # guarantees 0-9a-f
    return "blake3:" + (hexch * 64)


def test_validate_artifact_rejects_missing_schema_version():
    try:
        validate_artifact({"x": 1})
        raise AssertionError("expected SchemaValidationError")
    except SchemaValidationError:
        pass


def test_validate_artifact_rejects_unknown_schema_version():
    try:
        validate_artifact({"schema_version": "NopeSchema:999"})
        raise AssertionError("expected SchemaVersionError")
    except SchemaVersionError:
        pass


def test_validate_artifact_accepts_minimal_duplicate_object_shape():
    # Minimal schema-valid DuplicateObject
    obj = {
        "schema_version": "DuplicateObjectSchema:1",
        "duplicate_object_id": _fake_id("a"),
        "policy_snapshot_id": _fake_id("p"),
        "evidence_snapshot_id": _fake_id("e"),
        "toolchain_manifest_id": _fake_id("t"),
        "evaluation_timestamp_utc": "2026-01-31T00:00:00Z",
        "files": {
            "file_a_id": _fake_id("1"),
            "file_b_id": _fake_id("2"),
        },
        "tier": "TIER_1_BYTE_IDENTICAL",
        "state": "UNKNOWN",
        "requirements": {
            "satisfied": [],
            "missing": [],
            "failed": [],
        },
        "evidence_ids": [],
        "identity_scope": {
            "identity_scope_key": None,
            "identity_scope_status": "SCOPE_VALID",
        },
        "blockers": [],
        "confidence": "NONE",
        "stop_state": "UNKNOWN",
    }

    validate_artifact(obj)  # MUST NOT raise

```

## Payload 70

- Message: `d0ed48a9-9a82-4b90-b4ff-3a8c3c044a62` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel

```

## Payload 71

- Message: `d0ed48a9-9a82-4b90-b4ff-3a8c3c044a62` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
......

```

## Payload 72

- Message: `f26eb822-52e6-4dea-9ca2-b6085ffceb91` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/dupe_mislabel/correction_plan.py

```

## Payload 73

- Message: `f26eb822-52e6-4dea-9ca2-b6085ffceb91` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `src/aletheia_forensis/dupe_mislabel/correction_plan.py`
- Redactions: 0

```text
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py

```

## Payload 74

- Message: `f26eb822-52e6-4dea-9ca2-b6085ffceb91` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/dupe_mislabel/correction_plan.py`, `src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py`
- Redactions: 0

```python
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Sequence

from .ids import blake3_id_from_obj
from .validate import validate_artifact


# Locked action types (CorrectionPlanSchema:1)
ACTION_PROPOSE_RENAME = "PROPOSE_RENAME"
ACTION_PROPOSE_MOVE = "PROPOSE_MOVE"
ACTION_MARK_REDUNDANT = "MARK_REDUNDANT"
ACTION_GROUP_UNDER_CANONICAL = "GROUP_UNDER_CANONICAL"

_ALLOWED_ACTIONS = {
    ACTION_PROPOSE_RENAME,
    ACTION_PROPOSE_MOVE,
    ACTION_MARK_REDUNDANT,
    ACTION_GROUP_UNDER_CANONICAL,
}

# Forbidden operations (must hard-fail)
_FORBIDDEN_ACTIONS = {
    "DELETE",
    "OVERWRITE",
    "TRANSCODE",
    "REMUX",
    "MUTATE_METADATA",
}


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


@dataclass(frozen=True)
class PlanItemInput:
    """
    Minimal, schema-aligned input for a correction plan item.
    All fields here are descriptive proposals only.

    justification lists must be authoritative IDs only (no filenames).
    """
    action_type: str
    target_file_id: str
    proposed_path: Optional[str] = None
    proposed_name: Optional[str] = None
    duplicate_object_ids: Optional[Sequence[str]] = None
    mislabel_object_ids: Optional[Sequence[str]] = None
    evidence_ids: Optional[Sequence[str]] = None
    preconditions: Optional[Sequence[str]] = None
    reversal_recipe: str = "REVERSE_BY_RESTORING_PREVIOUS_PATH_AND_NAME"
    collision_check: str = "MUST_CHECK_NO_EXISTING_TARGET_COLLISION"


class CorrectionPlanError(ValueError):
    pass


def build_correction_plan(
    *,
    policy_snapshot_id: str,
    evidence_snapshot_ids: Sequence[str],
    toolchain_manifest_id: str,
    plan_items: Sequence[PlanItemInput],
    reversibility_statement: str,
    # Locked flags (must be true)
    dry_run_only: bool = True,
    requires_subsystem5_approval: bool = True,
) -> Dict[str, Any]:
    """
    LOCKED (Subsystem 4 Design):

    - dry_run_only MUST be true (hard-fail if false)
    - requires_subsystem5_approval MUST be true (hard-fail if false)
    - Forbidden operations MUST hard-fail (delete/overwrite/transcode/remux/metadata mutation)
    - Plan hash must be deterministic from canonical content
    """
    if dry_run_only is not True:
        raise CorrectionPlanError("Violation: dry_run_only must be true (dry-run only).")
    if requires_subsystem5_approval is not True:
        raise CorrectionPlanError("Violation: requires_subsystem5_approval must be true.")

    if not reversibility_statement or not isinstance(reversibility_statement, str):
        raise CorrectionPlanError("Missing required reversibility_statement.")

    # Deterministic ordering
    ev_snap_ids = sorted(set(evidence_snapshot_ids))

    built_items: List[Dict[str, Any]] = []
    for pi in plan_items:
        if pi.action_type in _FORBIDDEN_ACTIONS:
            raise CorrectionPlanError(f"Forbidden action_type: {pi.action_type}")
        if pi.action_type not in _ALLOWED_ACTIONS:
            raise CorrectionPlanError(f"Unsupported action_type: {pi.action_type}")

        if pi.action_type in (ACTION_PROPOSE_RENAME, ACTION_PROPOSE_MOVE):
            # at least one of proposed_path/proposed_name should be present
            if (pi.proposed_path is None) and (pi.proposed_name is None):
                raise CorrectionPlanError(
                    f"{pi.action_type} requires proposed_path and/or proposed_name."
                )

        item_core: Dict[str, Any] = {
            "action_type": pi.action_type,
            "target_file_id": pi.target_file_id,
            "proposed_path": pi.proposed_path,
            "proposed_name": pi.proposed_name,
            "justification": {
                "duplicate_object_ids": sorted(set(pi.duplicate_object_ids or [])),
                "mislabel_object_ids": sorted(set(pi.mislabel_object_ids or [])),
                "evidence_ids": sorted(set(pi.evidence_ids or [])),
            },
            "preconditions": list(pi.preconditions or []),
            "reversal_recipe": pi.reversal_recipe,
            "collision_check": pi.collision_check,
        }

        # Deterministic item_id from canonical content
        item_id = blake3_id_from_obj(item_core)
        item = dict(item_core)
        item["item_id"] = item_id
        built_items.append(item)

    # Deterministic item ordering by item_id
    built_items.sort(key=lambda x: x["item_id"])

    core_for_hash: Dict[str, Any] = {
        "schema_version": "CorrectionPlanSchema:1",
        "policy_snapshot_id": policy_snapshot_id,
        "evidence_snapshot_ids": ev_snap_ids,
        "toolchain_manifest_id": toolchain_manifest_id,
        "dry_run_only": True,
        "requires_subsystem5_approval": True,
        "reversibility_statement": reversibility_statement,
        "plan_items": built_items,
    }

    plan_hash = blake3_id_from_obj(core_for_hash)
    # Deterministic plan_id (content-addressed)
    plan_id = plan_hash

    obj: Dict[str, Any] = dict(core_for_hash)
    obj["plan_hash"] = plan_hash
    obj["plan_id"] = plan_id
    obj["created_timestamp_utc"] = _now_utc_iso()

    validate_artifact(obj)
    return obj

```

## Payload 75

- Message: `f26eb822-52e6-4dea-9ca2-b6085ffceb91` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py`
- Redactions: 0

```python
from aletheia_forensis.dupe_mislabel.correction_plan import (
    PlanItemInput,
    CorrectionPlanError,
    build_correction_plan,
)


def _fake_id(s: str) -> str:
    total = sum(ord(c) for c in s) % 16
    hexch = format(total, "x")
    return "blake3:" + (hexch * 64)


def test_plan_must_be_dry_run_only_and_require_approval():
    try:
        build_correction_plan(
            policy_snapshot_id=_fake_id("p"),
            evidence_snapshot_ids=[_fake_id("e")],
            toolchain_manifest_id=_fake_id("t"),
            plan_items=[],
            reversibility_statement="All actions are reversible by restoring prior names/paths.",
            dry_run_only=False,
            requires_subsystem5_approval=True,
        )
        raise AssertionError("expected CorrectionPlanError")
    except CorrectionPlanError:
        pass

    try:
        build_correction_plan(
            policy_snapshot_id=_fake_id("p"),
            evidence_snapshot_ids=[_fake_id("e")],
            toolchain_manifest_id=_fake_id("t"),
            plan_items=[],
            reversibility_statement="All actions are reversible by restoring prior names/paths.",
            dry_run_only=True,
            requires_subsystem5_approval=False,
        )
        raise AssertionError("expected CorrectionPlanError")
    except CorrectionPlanError:
        pass


def test_forbidden_action_hard_fails():
    try:
        build_correction_plan(
            policy_snapshot_id=_fake_id("p"),
            evidence_snapshot_ids=[_fake_id("e")],
            toolchain_manifest_id=_fake_id("t"),
            plan_items=[
                PlanItemInput(
                    action_type="DELETE",
                    target_file_id=_fake_id("f"),
                )
            ],
            reversibility_statement="All actions are reversible by restoring prior names/paths.",
        )
        raise AssertionError("expected CorrectionPlanError")
    except CorrectionPlanError:
        pass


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

    a = build_correction_plan(
        policy_snapshot_id=p,
        evidence_snapshot_ids=[e2, e1],  # intentionally unsorted
        toolchain_manifest_id=t,
        plan_items=items,
        reversibility_statement="All actions are reversible by restoring prior names/paths.",
    )
    b = build_correction_plan(
        policy_snapshot_id=p,
        evidence_snapshot_ids=[e1, e2],
        toolchain_manifest_id=t,
        plan_items=list(reversed(items)),  # reversed order
        reversibility_statement="All actions are reversible by restoring prior names/paths.",
    )

    assert a["plan_hash"] == b["plan_hash"]
    assert a["plan_id"] == b["plan_id"]
    assert a["dry_run_only"] is True
    assert a["requires_subsystem5_approval"] is True

    # Items must be ordered by item_id deterministically
    item_ids = [it["item_id"] for it in a["plan_items"]]
    assert item_ids == sorted(item_ids)

```

## Payload 76

- Message: `f26eb822-52e6-4dea-9ca2-b6085ffceb91` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel_correction_plan
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel

```

## Payload 77

- Message: `f4c4673f-be21-4162-b5b2-0f02636d1738` (assistant, channel final)
- Language: `text`
- Nearby path hints: none
- Redactions: 0

```text
🔒 SUBSYSTEM 4c — DUPLICATE & MISLABEL DETECTION (IMPLEMENTATION CONTINUATION)

PROJECT: Aletheia Forensis
SYSTEM: Movie Library Quality Control & Archive System

CHAT ROLE
IMPLEMENTATION ONLY — DESIGN IS FROZEN

This chat is a direct continuation of Subsystem 4 implementation.
Design authority remains Subsystem 4 — Design / Specification (Chat 4), COMPLETE and LOCKED.
No design changes are permitted in this chat unless explicitly amended in Chat 4 and re-locked.

────────────────────────────────────────
PROJECT CHARTER (AUTHORITATIVE)
────────────────────────────────────────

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

────────────────────────────────────────
AUTHORITATIVE DESIGN SOURCE
────────────────────────────────────────

Subsystem 4 — Design / Specification (Chat 4)
Status: COMPLETE and LOCKED

Artifacts (v1.0) defined there and implemented here:
- DuplicateObject
- MislabelObject
- DuplicateCluster
- CorrectionPlan (dry-run only)

Core Concepts enforced:
- Tier 1 / Tier 2 / Tier 3 duplicate logic
- Requirements accounting (satisfied / missing / failed)
- IdentityScopeKey derivation and gating
- Deterministic clustering with explicit transitivity rules
- Claimed vs resolved identity comparison for mislabels
- Deterministic, approval-gated correction plans

────────────────────────────────────────
GOVERNANCE REQUIREMENTS (MUST BE ENFORCED)
────────────────────────────────────────

- EvidenceObjects + EvidenceSnapshots are authoritative
- PolicySnapshot binding is mandatory
- ToolchainManifest binding is mandatory
- Schema version enforcement is strict (unknown ⇒ hard-fail)
- Stop-state algebra must be respected:
  RESOLVED, UNKNOWN, UNKNOWN_PENDING, BLOCKED_HUMAN, CONFLICT,
  HALT_CONFLICT, HALT_STRUCTURAL
- Descriptive data (filenames, paths, metadata) is never authoritative
- Advisory outputs are non-authoritative
- Determinism envelope must be preserved

────────────────────────────────────────
IMPLEMENTATION STATUS (AS OF START OF 4c)
────────────────────────────────────────

Subsystem 4b implementation completed these steps and tests are GREEN:

Step 4 — MislabelObject (minimal resolved identity view; strict rules)
- src/aletheia_forensis/dupe_mislabel/mislabel_object.py
- src/aletheia_forensis/tests/test_dupe_mislabel_mislabel_object.py

Step 5 — DuplicateCluster deterministic construction (locked transitivity + conflicts)
- src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py
- src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py

Step 6 — CorrectionPlan builder (dry-run only; approval-gated; schema-accurate)
- src/aletheia_forensis/dupe_mislabel/correction_plan.py
- src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py

Schema/resource packaging prerequisite fixed:
- src/aletheia_forensis/dupe_mislabel/schemas/__init__.py (required for importlib.resources)

Verification command (authoritative):
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel

────────────────────────────────────────
READY STATE FOR 4c
────────────────────────────────────────

Subsystems 1, 2, 3 are complete and trusted.
Subsystem 4 design is locked.
Subsystem 4b implementation is passing tests.
Subsystem 4c should proceed with remaining implementation tasks ONLY.

Recommended remaining tasks for 4c:
- Add exhaustive negative tests (schema hard-fails, forbidden ops hard-fails, missing requirements => UNKNOWN)
- Add integration-level tests that compose:
  DuplicateObject → DuplicateCluster → CorrectionPlan (dry-run only)
- Ensure all new artifacts bind:
  policy_snapshot_id, evidence_snapshot_id(s), toolchain_manifest_id
- Ensure stop_state algebra is emitted for each output and validated.

Proceed with Subsystem 4c implementation.

```

## Payload 78

- Message: `f7c93e0b-b7af-48c3-9a81-d21e5c8766a4` (assistant, channel final)
- Language: `python`
- Nearby path hints: `test_dupe_mislabel_validate_strict.py`
- Redactions: 0

```python
def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]

```

## Payload 79

- Message: `f7c93e0b-b7af-48c3-9a81-d21e5c8766a4` (assistant, channel final)
- Language: `python`
- Nearby path hints: `test_dupe_mislabel_validate_strict.py`
- Redactions: 0

```python
def _fake_id(ch: str) -> str:
    # Map any input to a valid hex nibble deterministically.
    hexch = format(ord(ch) % 16, "x")  # 0-9a-f
    return "blake3:" + (hexch * 64)

```

## Payload 80

- Message: `f7c93e0b-b7af-48c3-9a81-d21e5c8766a4` (assistant, channel final)
- Language: `python`
- Nearby path hints: `test_dupe_mislabel_validate_strict.py`
- Redactions: 0

```python
"policy_snapshot_id": _fake_id("a"),
"toolchain_manifest_id": _fake_id("b"),

```

## Payload 81

- Message: `f7c93e0b-b7af-48c3-9a81-d21e5c8766a4` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel

```

## Payload 82

- Message: `fc7b4226-c40e-4ab5-a791-ebb89485ce5e` (assistant, channel final)
- Language: `py`
- Nearby path hints: none
- Redactions: 0

```py
from .identity_scope import derive_identity_scope_key
from .ids import blake3_id_from_obj

```

## Payload 83

- Message: `fc7b4226-c40e-4ab5-a791-ebb89485ce5e` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/dupe_mislabel/__init__.py
src/aletheia_forensis/dupe_mislabel/identity_scope.py
src/aletheia_forensis/dupe_mislabel/ids.py

```

## Payload 84

- Message: `fc7b4226-c40e-4ab5-a791-ebb89485ce5e` (assistant, channel final)
- Language: `py`
- Nearby path hints: `src/aletheia_forensis/dupe_mislabel/__init__.py`, `src/aletheia_forensis/dupe_mislabel/identity_scope.py`, `src/aletheia_forensis/dupe_mislabel/ids.py`, `identity_scope.py`
- Redactions: 0

```py
def derive_identity_scope_key(...):
    ...

```

## Payload 85

- Message: `fc7b4226-c40e-4ab5-a791-ebb89485ce5e` (assistant, channel final)
- Language: `py`
- Nearby path hints: `ids.py`, `src/aletheia_forensis/dupe_mislabel/ids.py`
- Redactions: 0

```py
def blake3_id_from_obj(obj: Any) -> str:
    ...

```

## Payload 86

- Message: `fc7b4226-c40e-4ab5-a791-ebb89485ce5e` (assistant, channel final)
- Language: `python`
- Nearby path hints: `ids.py`, `src/aletheia_forensis/dupe_mislabel/ids.py`
- Redactions: 0

```python
from __future__ import annotations

from typing import Any

import blake3

from .canonical import canonical_json_bytes


def blake3_id_from_bytes(data: bytes) -> str:
    h = blake3.blake3(data).hexdigest()
    return f"blake3:{h}"


def blake3_id_from_obj(obj: Any) -> str:
    data = canonical_json_bytes(obj)
    return blake3_id_from_bytes(data)

```

## Payload 87

- Message: `fc7b4226-c40e-4ab5-a791-ebb89485ce5e` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/dupe_mislabel/ids.py`, `src/aletheia_forensis/dupe_mislabel/identity_scope.py`
- Redactions: 0

```python
from __future__ import annotations

from dataclasses import dataclass
from typing import List, Optional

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

## Payload 88

- Message: `fc7b4226-c40e-4ab5-a791-ebb89485ce5e` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel_mislabel_object

```