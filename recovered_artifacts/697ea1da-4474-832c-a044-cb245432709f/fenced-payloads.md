# Historical fenced payloads — 4c

Source: `TrueTrace/4c. Duplicate & Mislabel Detection_697ea1da-4474-832c-a044-cb245432709f.md`

Source blob: `f522a882ac30b5c37ed93f955386348dc872ed19`

Paired triple-backtick markers in source order; segmentation is mechanical and not certified. No claim of execution or correctness.

## Source lines 184–300 (python)

```python
import pytest

# Adjust these imports if your module names differ.
from aletheia_forensis.dupe_mislabel.duplicate_cluster import DuplicateCluster
from aletheia_forensis.dupe_mislabel.correction_plan import CorrectionPlan
from aletheia_forensis.dupe_mislabel.mislabel_object import MislabelObject

# If you have a shared error type, swap this in:
# from aletheia_forensis.core.errors import SchemaVersionError


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def _assert_hard_fail(exc: Exception):
    """
    Centralized “hard fail” matcher.

    If your code raises a specific exception class, replace this with
    `with pytest.raises(YourHardFailError): ...`
    """
    msg = str(exc).lower()
    # These substrings are intentionally broad, to reduce coupling.
    assert any(s in msg for s in [
        "hard-fail",
        "hard fail",
        "unsupported schema",
        "unknown schema",
        "schema_version",
        "toolchain_manifest",
        "policy_snapshot",
        "evidence_snapshot",
        "invariant",
        "governance",
        "forbidden",
    ]), f"Exception did not look like a governance hard-fail: {exc!r}"


def test_mislabel_object_unknown_schema_version_hard_fails():
    bad = {
        "schema_version": "MislabelObjectSchema:999",  # unknown
        "mislabel_object_id": _fake_id("m"),
        "policy_snapshot_id": _fake_id("p"),
        "toolchain_manifest_id": _fake_id("t"),
        "evidence_snapshot_id": _fake_id("e"),
        # minimal required structure (adjust if your constructor differs)
        "claimed_identity": {"title": "X"},
        "resolved_identity_view": {"stop_state": "UNKNOWN"},
        "requirements": {"satisfied": [], "missing": [], "failed": []},
    }

    with pytest.raises(Exception) as ei:
        MislabelObject.from_dict(bad)  # adjust if you use build()/validate()
    _assert_hard_fail(ei.value)


def test_duplicate_cluster_unknown_schema_version_hard_fails():
    bad = {
        "schema_version": "DuplicateClusterSchema:999",
        "duplicate_cluster_id": _fake_id("c"),
        "policy_snapshot_id": _fake_id("p"),
        "toolchain_manifest_id": _fake_id("t"),
        "evidence_snapshot_id": _fake_id("e"),
        "members": [],
        "stop_state": "UNKNOWN",
        "transitivity": {"rule": "locked"},
        "requirements": {"satisfied": [], "missing": [], "failed": []},
    }

    with pytest.raises(Exception) as ei:
        DuplicateCluster.from_dict(bad)
    _assert_hard_fail(ei.value)


def test_correction_plan_forbidden_non_dry_run_hard_fails():
    # If your CorrectionPlan builder requires a cluster input, change this test
    # to call that builder, and ensure it rejects non-dry-run ops.
    bad = {
        "schema_version": "CorrectionPlanSchema:1",
        "correction_plan_id": _fake_id("r"),
        "policy_snapshot_id": _fake_id("p"),
        "toolchain_manifest_id": _fake_id("t"),
        "evidence_snapshot_id": _fake_id("e"),
        "dry_run_only": False,  # forbidden
        "stop_state": "RESOLVED",
        "ops": [
            {"op": "DELETE", "target": "/some/path.mkv"},  # forbidden class of op
        ],
        "approvals": {"required": True, "satisfied": False},
    }

    with pytest.raises(Exception) as ei:
        CorrectionPlan.from_dict(bad)
    _assert_hard_fail(ei.value)


@pytest.mark.parametrize("field", ["policy_snapshot_id", "toolchain_manifest_id", "evidence_snapshot_id"])
def test_all_artifacts_require_bindings(field: str):
    # Representative artifact; repeat for others if desired.
    obj = {
        "schema_version": "MislabelObjectSchema:1",
        "mislabel_object_id": _fake_id("m"),
        "policy_snapshot_id": _fake_id("p"),
        "toolchain_manifest_id": _fake_id("t"),
        "evidence_snapshot_id": _fake_id("e"),
        "claimed_identity": {"title": "X"},
        "resolved_identity_view": {"stop_state": "UNKNOWN"},
        "requirements": {"satisfied": [], "missing": [], "failed": []},
    }
    obj.pop(field)

    with pytest.raises(Exception) as ei:
        MislabelObject.from_dict(obj)
    _assert_hard_fail(ei.value)
```

## Source lines 314–385 (python)

```python
import pytest

# Adjust imports.
from aletheia_forensis.dupe_mislabel.duplicate_cluster import DuplicateCluster
from aletheia_forensis.dupe_mislabel.correction_plan import CorrectionPlan


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64


def test_missing_requirements_cannot_resolve_cluster():
    """
    If requirements are missing/failed, outcome MUST be non-decisive.
    No forced RESOLVED.
    """
    # Minimal synthetic members; adjust to your expected member schema.
    members = [
        {"duplicate_object_id": _fake_id("a"), "identity_scope_key": "K", "tier": "TIER1"},
        {"duplicate_object_id": _fake_id("b"), "identity_scope_key": "K", "tier": "TIER1"},
    ]

    cluster = DuplicateCluster.build(
        policy_snapshot_id=_fake_id("p"),
        toolchain_manifest_id=_fake_id("t"),
        evidence_snapshot_id=_fake_id("e"),
        members=members,
        requirements={
            "satisfied": [],
            "missing": ["need_authoritative_identity_scope_key"],
            "failed": [],
        },
    )

    assert cluster.stop_state in {"UNKNOWN", "UNKNOWN_PENDING", "BLOCKED_HUMAN", "CONFLICT", "HALT_CONFLICT", "HALT_STRUCTURAL"}
    assert cluster.stop_state != "RESOLVED"


def test_correction_plan_blocks_when_approvals_required_and_not_satisfied():
    """
    Even if a plan can be *proposed*, it must remain approval-gated and dry-run.
    """
    cluster = {
        "schema_version": "DuplicateClusterSchema:1",
        "duplicate_cluster_id": _fake_id("c"),
        "policy_snapshot_id": _fake_id("p"),
        "toolchain_manifest_id": _fake_id("t"),
        "evidence_snapshot_id": _fake_id("e"),
        "members": [
            {"duplicate_object_id": _fake_id("a"), "identity_scope_key": "K", "tier": "TIER1"},
            {"duplicate_object_id": _fake_id("b"), "identity_scope_key": "K", "tier": "TIER1"},
        ],
        "stop_state": "RESOLVED",
        "requirements": {"satisfied": ["all_required"], "missing": [], "failed": []},
        "transitivity": {"rule": "locked"},
    }

    plan = CorrectionPlan.build_from_cluster(
        cluster=cluster,
        approvals={"required": True, "satisfied": False},
        dry_run_only=True,
    )

    # Stop-state algebra must be respected; typical choice here is BLOCKED_HUMAN.
    assert plan.stop_state in {"BLOCKED_HUMAN", "UNKNOWN_PENDING", "UNKNOWN"}
    assert plan.dry_run_only is True

    # Optional: ensure no destructive ops exist.
    for op in plan.ops:
        assert op.get("op") not in {"DELETE", "TRUNCATE", "OVERWRITE"}
```

## Source lines 399–470 (python)

```python
import pytest

# Adjust imports.
from aletheia_forensis.dupe_mislabel.duplicate_cluster import DuplicateCluster
from aletheia_forensis.dupe_mislabel.correction_plan import CorrectionPlan


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def test_pipeline_duplicatecluster_to_correctionplan_is_deterministic_and_dry_run():
    """
    Composition test: two objects → deterministic cluster → dry-run correction plan.
    """

    policy_snapshot_id = _fake_id("p")
    toolchain_manifest_id = _fake_id("t")
    evidence_snapshot_id = _fake_id("e")

    # These “members” should mirror the DuplicateObject output fields that
    # DuplicateCluster consumes. Adjust to your real shape.
    members = [
        {
            "duplicate_object_id": _fake_id("a"),
            "identity_scope_key": "SCOPE:movie:inception:2010",
            "tier": "TIER1",
            "stop_state": "RESOLVED",
            "requirements": {"satisfied": ["tier1"], "missing": [], "failed": []},
        },
        {
            "duplicate_object_id": _fake_id("b"),
            "identity_scope_key": "SCOPE:movie:inception:2010",
            "tier": "TIER1",
            "stop_state": "RESOLVED",
            "requirements": {"satisfied": ["tier1"], "missing": [], "failed": []},
        },
    ]

    cluster1 = DuplicateCluster.build(
        policy_snapshot_id=policy_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
        evidence_snapshot_id=evidence_snapshot_id,
        members=members,
    )
    cluster2 = DuplicateCluster.build(
        policy_snapshot_id=policy_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
        evidence_snapshot_id=evidence_snapshot_id,
        members=list(reversed(members)),  # order should not matter
    )

    # Deterministic cluster identity + stable membership ordering (or stable canonicalization).
    assert cluster1.duplicate_cluster_id == cluster2.duplicate_cluster_id
    assert cluster1.stop_state == cluster2.stop_state

    plan1 = CorrectionPlan.build_from_cluster(
        cluster=cluster1,
        approvals={"required": True, "satisfied": False},
        dry_run_only=True,
    )
    plan2 = CorrectionPlan.build_from_cluster(
        cluster=cluster2,
        approvals={"required": True, "satisfied": False},
        dry_run_only=True,
    )

    assert plan1.correction_plan_id == plan2.correction_plan_id
    assert plan1.dry_run_only is True
    assert plan1.stop_state in {"BLOCKED_HUMAN", "UNKNOWN_PENDING", "UNKNOWN"}
```

## Source lines 478–480 (bash)

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel
```

## Source lines 510–512 (python)

```python
return "blake3:" + (ch * 64)[:64
```

## Source lines 515–518 (python)

```python
def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]
```

## Source lines 584–586 (bash)

```bash
PYTHONPATH=src .venv/bin/python -c "import aletheia_forensis.dupe_mislabel.duplicate_cluster as m; print([n for n in dir(m) if 'Cluster' in n or 'cluster' in n])"
```

## Source lines 592–594 (bash)

```bash
PYTHONPATH=src .venv/bin/python -c "import aletheia_forensis.dupe_mislabel.correction_plan as m; print([n for n in dir(m) if 'Plan' in n or 'plan' in n])"
```

## Source lines 602–604 (python)

```python
from aletheia_forensis.dupe_mislabel.duplicate_cluster import DuplicateCluster
```

## Source lines 608–610 (python)

```python
from aletheia_forensis.dupe_mislabel.duplicate_cluster import DuplicateClusterObject as DuplicateCluster
```

## Source lines 616–618 (python)

```python
from aletheia_forensis.dupe_mislabel.duplicate_cluster import build_duplicate_cluster as build_cluster
```

## Source lines 630–633 (python)

```python
# Backwards/compat alias for external callers/tests
DuplicateCluster = DuplicateClusterObject
```

## Source lines 637–639 (python)

```python
__all__ = ["DuplicateCluster", "DuplicateClusterObject", ...]
```

## Source lines 679–682 (python)

```python
from aletheia_forensis.dupe_mislabel.duplicate_cluster import DuplicateCluster
from aletheia_forensis.dupe_mislabel.correction_plan import CorrectionPlan
```

## Source lines 686–689 (python)

```python
from aletheia_forensis.dupe_mislabel.duplicate_cluster import build_duplicate_clusters
from aletheia_forensis.dupe_mislabel.correction_plan import build_correction_plan
```

## Source lines 693–761 (python)

```python
def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def test_pipeline_duplicateclusters_to_correctionplan_is_deterministic_and_dry_run():
    policy_snapshot_id = _fake_id("p")
    toolchain_manifest_id = _fake_id("t")
    evidence_snapshot_id = _fake_id("e")

    # “items” here must match what your build_duplicate_clusters expects.
    # If it expects DuplicateObject dicts, this should mirror those fields.
    items = [
        {
            "duplicate_object_id": _fake_id("a"),
            "identity_scope_key": "SCOPE:movie:inception:2010",
            "tier": "TIER1",
            "stop_state": "RESOLVED",
            "requirements": {"satisfied": ["tier1"], "missing": [], "failed": []},
        },
        {
            "duplicate_object_id": _fake_id("b"),
            "identity_scope_key": "SCOPE:movie:inception:2010",
            "tier": "TIER1",
            "stop_state": "RESOLVED",
            "requirements": {"satisfied": ["tier1"], "missing": [], "failed": []},
        },
    ]

    clusters_1 = build_duplicate_clusters(
        policy_snapshot_id=policy_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
        evidence_snapshot_id=evidence_snapshot_id,
        items=items,
    )
    clusters_2 = build_duplicate_clusters(
        policy_snapshot_id=policy_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
        evidence_snapshot_id=evidence_snapshot_id,
        items=list(reversed(items)),
    )

    # Determinism expectations: same cluster IDs and same membership canonicalization
    assert [c["duplicate_cluster_id"] for c in clusters_1] == [c["duplicate_cluster_id"] for c in clusters_2]
    assert [c["stop_state"] for c in clusters_1] == [c["stop_state"] for c in clusters_2]

    # Build correction plans (dry-run; approvals not satisfied)
    plans_1 = [
        build_correction_plan(
            cluster=c,
            approvals={"required": True, "satisfied": False},
            dry_run_only=True,
        )
        for c in clusters_1
    ]
    plans_2 = [
        build_correction_plan(
            cluster=c,
            approvals={"required": True, "satisfied": False},
            dry_run_only=True,
        )
        for c in clusters_2
    ]

    assert [p["correction_plan_id"] for p in plans_1] == [p["correction_plan_id"] for p in plans_2]
    for p in plans_1:
        assert p["dry_run_only"] is True
        assert p["stop_state"] in {"BLOCKED_HUMAN", "UNKNOWN_PENDING", "UNKNOWN"}
```

## Source lines 771–775 (python)

```python
from aletheia_forensis.dupe_mislabel.duplicate_cluster import DuplicateCluster
from aletheia_forensis.dupe_mislabel.correction_plan import CorrectionPlan
from aletheia_forensis.dupe_mislabel.mislabel_object import MislabelObject
```

## Source lines 779–783 (python)

```python
from aletheia_forensis.dupe_mislabel.duplicate_cluster import build_duplicate_clusters
from aletheia_forensis.dupe_mislabel.correction_plan import build_correction_plan, CorrectionPlanError
from aletheia_forensis.dupe_mislabel.mislabel_object import MislabelObject
```

## Source lines 833–835 (text)

```text
src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py
```python

## Source lines 837–1446 (untyped)

```

Do that for the 5 files above and I’ll immediately produce the three corrected test files in full.

## User

duplicate_cluster.py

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

correction_plan.py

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

## Assistant

Got it. With **your actual exported API**, here are **full replacement files** for the three new tests, written to match:

- `build_duplicate_clusters(... duplicate_objects=..., policy=ClusterBuildPolicy(...))`
- `build_correction_plan(... plan_items=[PlanItemInput(...)], ...)`
- `validate_artifact(...)` for schema hard-fails

These should collect cleanly and then either pass or fail *for real reasons* (not import/API mismatch).

---

# ✅ REPLACEMENT 1 — `test_dupe_mislabel_negative_hardfails.py`

```python

## Source lines 1604–1615 (untyped)

```

---

# ✅ REPLACEMENT 2 — `test_dupe_mislabel_requirements_stop_states.py`

This one focuses on **the stop-state behavior your implementation actually enforces today**:

- Tier 3 invalid scope ⇒ **UNKNOWN**
- Contradiction via NOT_DUPLICATE edge inside a cluster ⇒ **UNKNOWN**

```python

## Source lines 1836–1985 (python)

```python
import pytest

from aletheia_forensis.dupe_mislabel.validate import validate_artifact
from aletheia_forensis.dupe_mislabel.duplicate_cluster import (
    build_duplicate_clusters,
    ClusterBuildPolicy,
    STATE_DUP,
    TIER_1,
)
from aletheia_forensis.dupe_mislabel.correction_plan import (
    build_correction_plan,
    PlanItemInput,
    CorrectionPlanError,
)


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def test_validate_artifact_unknown_schema_version_hard_fails_fast():
    """
    Governance: unsupported schema_version => hard fail.
    We intentionally provide only schema_version to ensure the dispatcher fails fast
    (before any per-schema required-field validation).
    """
    with pytest.raises(Exception):
        validate_artifact({"schema_version": "DuplicateClusterSchema:999"})

    with pytest.raises(Exception):
        validate_artifact({"schema_version": "CorrectionPlanSchema:999"})

    with pytest.raises(Exception):
        validate_artifact({"schema_version": "MislabelObjectSchema:999"})


def test_build_correction_plan_hard_fails_if_not_dry_run():
    pi = PlanItemInput(
        action_type="MARK_REDUNDANT",
        target_file_id=_fake_id("a"),
        evidence_ids=[_fake_id("e")],
    )

    with pytest.raises(CorrectionPlanError, match="dry_run_only must be true"):
        build_correction_plan(
            policy_snapshot_id=_fake_id("p"),
            evidence_snapshot_ids=[_fake_id("e")],
            toolchain_manifest_id=_fake_id("t"),
            plan_items=[pi],
            reversibility_statement="DRY_RUN_ONLY_REVERSIBLE",
            dry_run_only=False,  # forbidden by locked governance
            requires_subsystem5_approval=True,
        )


def test_build_correction_plan_hard_fails_if_approval_gate_disabled():
    pi = PlanItemInput(
        action_type="MARK_REDUNDANT",
        target_file_id=_fake_id("a"),
        evidence_ids=[_fake_id("e")],
    )

    with pytest.raises(CorrectionPlanError, match="requires_subsystem5_approval must be true"):
        build_correction_plan(
            policy_snapshot_id=_fake_id("p"),
            evidence_snapshot_ids=[_fake_id("e")],
            toolchain_manifest_id=_fake_id("t"),
            plan_items=[pi],
            reversibility_statement="DRY_RUN_ONLY_REVERSIBLE",
            dry_run_only=True,
            requires_subsystem5_approval=False,  # forbidden by locked governance
        )


def test_build_correction_plan_hard_fails_if_reversibility_statement_missing():
    pi = PlanItemInput(
        action_type="MARK_REDUNDANT",
        target_file_id=_fake_id("a"),
    )

    with pytest.raises(CorrectionPlanError, match="Missing reversibility_statement"):
        build_correction_plan(
            policy_snapshot_id=_fake_id("p"),
            evidence_snapshot_ids=[_fake_id("e")],
            toolchain_manifest_id=_fake_id("t"),
            plan_items=[pi],
            reversibility_statement="",  # missing
            dry_run_only=True,
            requires_subsystem5_approval=True,
        )


def test_build_correction_plan_hard_fails_on_forbidden_action_type():
    pi = PlanItemInput(
        action_type="DELETE",  # explicitly forbidden in correction_plan.py
        target_file_id=_fake_id("a"),
    )

    with pytest.raises(CorrectionPlanError, match="Forbidden action_type"):
        build_correction_plan(
            policy_snapshot_id=_fake_id("p"),
            evidence_snapshot_ids=[_fake_id("e")],
            toolchain_manifest_id=_fake_id("t"),
            plan_items=[pi],
            reversibility_statement="DRY_RUN_ONLY_REVERSIBLE",
            dry_run_only=True,
            requires_subsystem5_approval=True,
        )


def test_build_correction_plan_hard_fails_on_unsupported_action_type():
    pi = PlanItemInput(
        action_type="SOMETHING_NEW",  # not in allowed set
        target_file_id=_fake_id("a"),
    )

    with pytest.raises(CorrectionPlanError, match="Unsupported action_type"):
        build_correction_plan(
            policy_snapshot_id=_fake_id("p"),
            evidence_snapshot_ids=[_fake_id("e")],
            toolchain_manifest_id=_fake_id("t"),
            plan_items=[pi],
            reversibility_statement="DRY_RUN_ONLY_REVERSIBLE",
            dry_run_only=True,
            requires_subsystem5_approval=True,
        )


def test_build_duplicate_clusters_skips_edges_missing_file_ids_without_crashing():
    """
    duplicate_cluster.build_duplicate_clusters is intentionally defensive and
    ignores edges that don't contain valid file ids.
    """
    dup_objs = [
        {"files": {"file_a_id": None, "file_b_id": _fake_id("b")}, "state": STATE_DUP, "tier": TIER_1},
        {"files": {"file_a_id": _fake_id("a")}, "state": STATE_DUP, "tier": TIER_1},
        {"files": {"file_b_id": _fake_id("b")}, "state": STATE_DUP, "tier": TIER_1},
    ]

    clusters = build_duplicate_clusters(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=_fake_id("t"),
        duplicate_objects=dup_objs,
        policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
    )

    assert clusters == []
```

## Source lines 1994–1996 (bash)

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel
```

## Source lines 2043–2147 (python)

```python
import pytest

from aletheia_forensis.dupe_mislabel.duplicate_cluster import (
    build_duplicate_clusters,
    ClusterBuildPolicy,
    # tiers / states
    TIER_1,
    TIER_3,
    STATE_DUP,
    STATE_NOT,
    # scope statuses
    SCOPE_INV_ID,
    SCOPE_VALID,
    # expected outputs
    CLUSTER_UNKNOWN,
    STOP_UNKNOWN,
)


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def test_tier3_invalid_scope_emits_unknown_pair_cluster():
    """
    Locked behavior in duplicate_cluster.py:
    Tier 3 DUPLICATE edge with invalid identity_scope_status => UNKNOWN pair-cluster
    with BLOCKER_SCOPE_INVALID_FOR_TIER3 and stop_state UNKNOWN.
    """
    a = _fake_id("a")
    b = _fake_id("b")

    e3 = {
        "duplicate_object_id": _fake_id("d"),
        "tier": TIER_3,
        "state": STATE_DUP,
        "files": {"file_a_id": a, "file_b_id": b},
        "identity_scope": {
            "identity_scope_key": None,
            "identity_scope_status": SCOPE_INV_ID,
        },
    }

    clusters = build_duplicate_clusters(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=_fake_id("t"),
        duplicate_objects=[e3],
        policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
    )

    assert len(clusters) == 1
    c = clusters[0]
    assert c["cluster_state"] == CLUSTER_UNKNOWN
    assert c["stop_state"] == STOP_UNKNOWN
    assert c["files"] == sorted([a, b])
    assert "BLOCKER_SCOPE_INVALID_FOR_TIER3" in c["blockers"]


def test_contradiction_not_duplicate_edge_inside_cluster_forces_unknown():
    """
    Locked behavior in duplicate_cluster.py:
    If a cluster contains both endpoints of any NOT_DUPLICATE edge,
    the cluster is forced to UNKNOWN with blocker BLOCKER_CONTRADICTION_NOT_DUPLICATE_EDGE.
    """
    a = _fake_id("a")
    b = _fake_id("b")
    c = _fake_id("c")

    e_ab = {
        "duplicate_object_id": _fake_id("1"),
        "tier": TIER_1,
        "state": STATE_DUP,
        "files": {"file_a_id": a, "file_b_id": b},
    }
    e_bc = {
        "duplicate_object_id": _fake_id("2"),
        "tier": TIER_1,
        "state": STATE_DUP,
        "files": {"file_a_id": b, "file_b_id": c},
    }
    e_ac_not = {
        "duplicate_object_id": _fake_id("3"),
        "tier": TIER_1,
        "state": STATE_NOT,
        "files": {"file_a_id": a, "file_b_id": c},
    }

    clusters = build_duplicate_clusters(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=_fake_id("t"),
        duplicate_objects=[e_ab, e_bc, e_ac_not],
        policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
    )

    # There should be exactly one cluster containing a,b,c; it must be UNKNOWN.
    assert len(clusters) == 1
    cl = clusters[0]
    assert cl["files"] == sorted([a, b, c])
    assert cl["cluster_state"] == CLUSTER_UNKNOWN
    assert cl["stop_state"] == STOP_UNKNOWN
    assert "BLOCKER_CONTRADICTION_NOT_DUPLICATE_EDGE" in cl["blockers"]
```

## Source lines 2157–2264 (python)

```python
from aletheia_forensis.dupe_mislabel.duplicate_cluster import (
    build_duplicate_clusters,
    ClusterBuildPolicy,
    TIER_1,
    STATE_DUP,
)
from aletheia_forensis.dupe_mislabel.correction_plan import (
    build_correction_plan,
    PlanItemInput,
    ACTION_MARK_REDUNDANT,
)


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def test_integration_clusters_then_correction_plan_deterministic_under_reordering():
    """
    Integration-level composition:

    Duplicate edges -> build_duplicate_clusters (deterministic IDs + ordering)
    -> build_correction_plan (dry-run only; deterministic plan_hash when content same)

    Note: correction_plan's created_timestamp_utc is non-deterministic, but
    plan_hash/plan_id must be deterministic because it's computed from a timestamp-free core.
    """
    policy_snapshot_id = _fake_id("p")
    toolchain_manifest_id = _fake_id("t")
    evidence_snapshot_id = _fake_id("e")

    a = _fake_id("a")
    b = _fake_id("b")

    # Two edges are enough to create a confirmed cluster (size>=2).
    # Here we give one DUPLICATE edge; DSU will group (a,b) and cluster builder emits it.
    dup_edge = {
        "duplicate_object_id": _fake_id("d"),
        "tier": TIER_1,
        "state": STATE_DUP,
        "files": {"file_a_id": a, "file_b_id": b},
    }

    clusters_1 = build_duplicate_clusters(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
        duplicate_objects=[dup_edge],
        policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
    )
    clusters_2 = build_duplicate_clusters(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
        duplicate_objects=[dict(dup_edge, files={"file_a_id": b, "file_b_id": a})],  # swapped
        policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
    )

    assert len(clusters_1) == 1
    assert len(clusters_2) == 1

    c1 = clusters_1[0]
    c2 = clusters_2[0]

    # Deterministic cluster identity irrespective of endpoint order.
    assert c1["duplicate_cluster_id"] == c2["duplicate_cluster_id"]
    assert c1["files"] == c2["files"]

    # Build a correction plan with stable inputs (PlanItemInput gets hashed deterministically).
    # We include evidence_snapshot_ids and toolchain_manifest_id bindings, as required.
    plan_items = [
        PlanItemInput(
            action_type=ACTION_MARK_REDUNDANT,
            target_file_id=b,
            duplicate_object_ids=[dup_edge["duplicate_object_id"]],
            evidence_ids=[evidence_snapshot_id],
        )
    ]

    plan_1 = build_correction_plan(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_ids=[evidence_snapshot_id],
        toolchain_manifest_id=toolchain_manifest_id,
        plan_items=plan_items,
        reversibility_statement="DRY_RUN_ONLY_REVERSIBLE",
        dry_run_only=True,
        requires_subsystem5_approval=True,
    )
    plan_2 = build_correction_plan(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_ids=[evidence_snapshot_id],
        toolchain_manifest_id=toolchain_manifest_id,
        plan_items=plan_items,
        reversibility_statement="DRY_RUN_ONLY_REVERSIBLE",
        dry_run_only=True,
        requires_subsystem5_approval=True,
    )

    # plan_id == plan_hash, and both must be deterministic from timestamp-free content
    assert plan_1["plan_id"] == plan_1["plan_hash"]
    assert plan_2["plan_id"] == plan_2["plan_hash"]
    assert plan_1["plan_hash"] == plan_2["plan_hash"]

    # Hard invariant from correction_plan: dry-run only + approval gate always true
    assert plan_1["dry_run_only"] is True
    assert plan_1["requires_subsystem5_approval"] is True
```

## Source lines 2270–2272 (bash)

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel
```

## Source lines 2497–2594 (python)

```python
from aletheia_forensis.dupe_mislabel.duplicate_cluster import (
    build_duplicate_clusters,
    ClusterBuildPolicy,
    TIER_1,
    TIER_3,
    STATE_DUP,
    STATE_NOT,
    SCOPE_INV_ID,
    CLUSTER_UNKNOWN,
    STOP_UNKNOWN,
)


_HEX = "0123456789abcdef"


def _fake_id(seed: str) -> str:
    """
    Schemas require ^blake3:[0-9a-f]{64}$.
    We deterministically map arbitrary seed strings onto hex-only ids.
    """
    # Make a stable nibble from the seed (works even if seed is non-hex)
    idx = sum(ord(c) for c in seed) % 16
    ch = _HEX[idx]
    return "blake3:" + (ch * 64)


def test_tier3_invalid_scope_emits_unknown_pair_cluster():
    a = _fake_id("a")
    b = _fake_id("b")

    e3 = {
        "duplicate_object_id": _fake_id("d"),
        "tier": TIER_3,
        "state": STATE_DUP,
        "files": {"file_a_id": a, "file_b_id": b},
        "identity_scope": {
            "identity_scope_key": None,
            "identity_scope_status": SCOPE_INV_ID,
        },
    }

    clusters = build_duplicate_clusters(
        policy_snapshot_id=_fake_id("policy"),
        evidence_snapshot_id=_fake_id("evidence"),
        toolchain_manifest_id=_fake_id("toolchain"),
        duplicate_objects=[e3],
        policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
    )

    assert len(clusters) == 1
    c = clusters[0]
    assert c["cluster_state"] == CLUSTER_UNKNOWN
    assert c["stop_state"] == STOP_UNKNOWN
    assert c["files"] == sorted([a, b])
    assert "BLOCKER_SCOPE_INVALID_FOR_TIER3" in c["blockers"]


def test_contradiction_not_duplicate_edge_inside_cluster_forces_unknown():
    a = _fake_id("a")
    b = _fake_id("b")
    c = _fake_id("c")

    e_ab = {
        "duplicate_object_id": _fake_id("1"),
        "tier": TIER_1,
        "state": STATE_DUP,
        "files": {"file_a_id": a, "file_b_id": b},
    }
    e_bc = {
        "duplicate_object_id": _fake_id("2"),
        "tier": TIER_1,
        "state": STATE_DUP,
        "files": {"file_a_id": b, "file_b_id": c},
    }
    e_ac_not = {
        "duplicate_object_id": _fake_id("3"),
        "tier": TIER_1,
        "state": STATE_NOT,
        "files": {"file_a_id": a, "file_b_id": c},
    }

    clusters = build_duplicate_clusters(
        policy_snapshot_id=_fake_id("policy"),
        evidence_snapshot_id=_fake_id("evidence"),
        toolchain_manifest_id=_fake_id("toolchain"),
        duplicate_objects=[e_ab, e_bc, e_ac_not],
        policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
    )

    assert len(clusters) == 1
    cl = clusters[0]
    assert cl["files"] == sorted([a, b, c])
    assert cl["cluster_state"] == CLUSTER_UNKNOWN
    assert cl["stop_state"] == STOP_UNKNOWN
    assert "BLOCKER_CONTRADICTION_NOT_DUPLICATE_EDGE" in cl["blockers"]
```

## Source lines 2600–2702 (python)

```python
from aletheia_forensis.dupe_mislabel.duplicate_cluster import (
    build_duplicate_clusters,
    ClusterBuildPolicy,
    TIER_1,
    STATE_DUP,
)
from aletheia_forensis.dupe_mislabel.correction_plan import (
    build_correction_plan,
    PlanItemInput,
    ACTION_MARK_REDUNDANT,
)


_HEX = "0123456789abcdef"


def _fake_id(seed: str) -> str:
    """
    Schemas require ^blake3:[0-9a-f]{64}$.
    Deterministically map arbitrary seed strings onto hex-only ids.
    """
    idx = sum(ord(c) for c in seed) % 16
    ch = _HEX[idx]
    return "blake3:" + (ch * 64)


def test_integration_clusters_then_correction_plan_deterministic_under_reordering():
    policy_snapshot_id = _fake_id("policy")
    toolchain_manifest_id = _fake_id("toolchain")
    evidence_snapshot_id = _fake_id("evidence")

    a = _fake_id("a")
    b = _fake_id("b")

    dup_edge = {
        "duplicate_object_id": _fake_id("d"),
        "tier": TIER_1,
        "state": STATE_DUP,
        "files": {"file_a_id": a, "file_b_id": b},
    }

    clusters_1 = build_duplicate_clusters(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
        duplicate_objects=[dup_edge],
        policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
    )
    clusters_2 = build_duplicate_clusters(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
        duplicate_objects=[{**dup_edge, "files": {"file_a_id": b, "file_b_id": a}}],
        policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
    )

    assert len(clusters_1) == 1
    assert len(clusters_2) == 1

    c1 = clusters_1[0]
    c2 = clusters_2[0]

    # Deterministic cluster identity irrespective of endpoint order.
    assert c1["duplicate_cluster_id"] == c2["duplicate_cluster_id"]
    assert c1["files"] == c2["files"]

    plan_items = [
        PlanItemInput(
            action_type=ACTION_MARK_REDUNDANT,
            target_file_id=b,
            duplicate_object_ids=[dup_edge["duplicate_object_id"]],
            evidence_ids=[evidence_snapshot_id],
        )
    ]

    plan_1 = build_correction_plan(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_ids=[evidence_snapshot_id],
        toolchain_manifest_id=toolchain_manifest_id,
        plan_items=plan_items,
        reversibility_statement="DRY_RUN_ONLY_REVERSIBLE",
        dry_run_only=True,
        requires_subsystem5_approval=True,
    )
    plan_2 = build_correction_plan(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_ids=[evidence_snapshot_id],
        toolchain_manifest_id=toolchain_manifest_id,
        plan_items=plan_items,
        reversibility_statement="DRY_RUN_ONLY_REVERSIBLE",
        dry_run_only=True,
        requires_subsystem5_approval=True,
    )

    # plan_id == plan_hash, both deterministic from timestamp-free canonical core
    assert plan_1["plan_id"] == plan_1["plan_hash"]
    assert plan_2["plan_id"] == plan_2["plan_hash"]
    assert plan_1["plan_hash"] == plan_2["plan_hash"]

    assert plan_1["dry_run_only"] is True
    assert plan_1["requires_subsystem5_approval"] is True
```

## Source lines 2708–2710 (bash)

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel
```

## Source lines 2778–3001 (python)

```python
from aletheia_forensis.dupe_mislabel.duplicate_cluster import (
    build_duplicate_clusters,
    ClusterBuildPolicy,
    # edge tiers/states
    TIER_1,
    TIER_3,
    STATE_DUP,
    # cluster states/basis/conf/stop
    CLUSTER_CONFIRMED,
    CLUSTER_POSSIBLE,
    BASIS_MIXED,
    BASIS_T3,
    CONF_MED,
    STOP_RESOLVED,
    SCOPE_VALID,
)


_HEX = "0123456789abcdef"


def _fake_id(seed: str) -> str:
    # Must satisfy ^blake3:[0-9a-f]{64}$
    idx = sum(ord(c) for c in seed) % 16
    ch = _HEX[idx]
    return "blake3:" + (ch * 64)


def _edge(dup_id: str, tier: str, a: str, b: str, *, scope_key=None, scope_status=None):
    e = {
        "duplicate_object_id": dup_id,
        "tier": tier,
        "state": STATE_DUP,
        "files": {"file_a_id": a, "file_b_id": b},
    }
    if tier == TIER_3:
        e["identity_scope"] = {
            "identity_scope_key": scope_key,
            "identity_scope_status": scope_status,
        }
    return e


def test_tier3_augmentation_inside_confirmed_cluster_changes_basis_to_mixed_and_rehashes():
    """
    Locked behavior (allow_tier3_transitivity=False):
    - Build confirmed cluster via Tier1 edges.
    - Add Tier3 edge whose endpoints are already inside that cluster.
    - Cluster is augmented: supporting ids add Tier3 id, basis becomes MIXED (if was T1/T2),
      and duplicate_cluster_id is recomputed deterministically from new content.
    """
    policy_snapshot_id = _fake_id("policy")
    evidence_snapshot_id = _fake_id("evidence")
    toolchain_manifest_id = _fake_id("toolchain")

    a = _fake_id("a")
    b = _fake_id("b")
    c = _fake_id("c")

    # Base confirmed component (a-b-c)
    e_ab = _edge(_fake_id("ab"), TIER_1, a, b)
    e_bc = _edge(_fake_id("bc"), TIER_1, b, c)

    # Tier3 edge inside same component (a-c), valid scope
    e_ac_t3 = _edge(
        _fake_id("ac_t3"),
        TIER_3,
        a,
        c,
        scope_key="SCOPE:movie:test:2000",
        scope_status=SCOPE_VALID,
    )

    # Without the Tier3 edge:
    clusters_base = build_duplicate_clusters(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
        duplicate_objects=[e_ab, e_bc],
        policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
    )
    assert len(clusters_base) == 1
    base = clusters_base[0]
    assert base["cluster_state"] == CLUSTER_CONFIRMED
    base_id = base["duplicate_cluster_id"]
    base_support = list(base["supporting_duplicate_object_ids"])
    base_basis = base["basis"]

    # With the Tier3 augmentation:
    clusters_aug = build_duplicate_clusters(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
        duplicate_objects=[e_ab, e_bc, e_ac_t3],
        policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
    )
    assert len(clusters_aug) == 1
    aug = clusters_aug[0]
    assert aug["cluster_state"] == CLUSTER_CONFIRMED
    assert aug["files"] == base["files"]  # same membership
    assert _fake_id("ac_t3") in aug["supporting_duplicate_object_ids"]

    # basis becomes MIXED if it was T1/T2; if already MIXED, remains MIXED.
    assert aug["basis"] in {base_basis, BASIS_MIXED}
    assert aug["basis"] == BASIS_MIXED

    # Critical: content changed => id must change deterministically
    assert aug["duplicate_cluster_id"] != base_id

    # Support ids are deterministic sorted unique
    assert aug["supporting_duplicate_object_ids"] == sorted(set(base_support + [_fake_id("ac_t3")]))


def test_tier3_bridge_emits_possible_cluster_with_scope_key_and_support_union():
    """
    Locked behavior (allow_tier3_transitivity=False):
    - Two separate confirmed base components via Tier1 edges: (a,b) and (c,d)
    - Tier3 DUPLICATE edge between b and c with valid scope:
      emits a POSSIBLE bridge cluster with:
        - basis=TIER_3_SUPPORTED
        - confidence=MEDIUM
        - stop_state=RESOLVED
        - identity_scope_key populated from Tier3 edge
        - files = union of both components (a,b,c,d)
        - supporting ids includes base supports from both + the Tier3 edge id
    """
    policy_snapshot_id = _fake_id("policy")
    evidence_snapshot_id = _fake_id("evidence")
    toolchain_manifest_id = _fake_id("toolchain")

    a = _fake_id("a")
    b = _fake_id("b")
    c = _fake_id("c")
    d = _fake_id("d")

    e_ab = _edge(_fake_id("ab"), TIER_1, a, b)
    e_cd = _edge(_fake_id("cd"), TIER_1, c, d)

    bridge_scope_key = "SCOPE:movie:bridge:1999"
    e_bc_t3 = _edge(
        _fake_id("bc_t3"),
        TIER_3,
        b,
        c,
        scope_key=bridge_scope_key,
        scope_status=SCOPE_VALID,
    )

    clusters = build_duplicate_clusters(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
        duplicate_objects=[e_ab, e_cd, e_bc_t3],
        policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
    )

    # Expect: two confirmed clusters + one possible bridge cluster
    # Confirmed clusters exist because each component size >=2.
    # Bridge cluster exists because ra != rb and valid scope.
    assert len(clusters) == 3

    confirmed = [c for c in clusters if c["cluster_state"] == CLUSTER_CONFIRMED]
    possible = [c for c in clusters if c["cluster_state"] == CLUSTER_POSSIBLE]
    assert len(confirmed) == 2
    assert len(possible) == 1

    p = possible[0]
    assert p["basis"] == BASIS_T3
    assert p["confidence"] == CONF_MED
    assert p["stop_state"] == STOP_RESOLVED
    assert p["identity_scope_key"] == bridge_scope_key
    assert p["files"] == sorted([a, b, c, d])

    # Supporting ids union rule: base supports from both sides + the tier3 id
    # For these simple components each base support set is just the single Tier1 edge id.
    expected_support = sorted({_fake_id("ab"), _fake_id("cd"), _fake_id("bc_t3")})
    assert p["supporting_duplicate_object_ids"] == expected_support


def test_tier3_transitivity_policy_unions_components_instead_of_bridge_cluster():
    """
    Locked behavior (allow_tier3_transitivity=True):
    Tier3 edges are unioned into DSU; thus all files become one confirmed base cluster
    and there is no separate POSSIBLE bridge cluster.
    """
    policy_snapshot_id = _fake_id("policy")
    evidence_snapshot_id = _fake_id("evidence")
    toolchain_manifest_id = _fake_id("toolchain")

    a = _fake_id("a")
    b = _fake_id("b")
    c = _fake_id("c")
    d = _fake_id("d")

    e_ab = _edge(_fake_id("ab"), TIER_1, a, b)
    e_cd = _edge(_fake_id("cd"), TIER_1, c, d)

    e_bc_t3 = _edge(
        _fake_id("bc_t3"),
        TIER_3,
        b,
        c,
        scope_key="SCOPE:movie:bridge:1999",
        scope_status=SCOPE_VALID,
    )

    clusters = build_duplicate_clusters(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
        duplicate_objects=[e_ab, e_cd, e_bc_t3],
        policy=ClusterBuildPolicy(allow_tier3_transitivity=True),
    )

    # With transitivity allowed, DSU unions via Tier3 => one confirmed cluster for a,b,c,d.
    assert len(clusters) == 1
    cl = clusters[0]
    assert cl["cluster_state"] == CLUSTER_CONFIRMED
    assert cl["files"] == sorted([a, b, c, d])

    # And it must not be a POSSIBLE cluster.
    assert cl["cluster_state"] != CLUSTER_POSSIBLE
```

## Source lines 3007–3009 (bash)

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel
```

## Source lines 3057–3061 (bash)

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
mv src/aletheia_forensis/tests/test_dupe_mislabel_tier3_hardening.py.py \
   src/aletheia_forensis/tests/test_dupe_mislabel_tier3_hardening.py
```

## Source lines 3067–3069 (bash)

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel
```

## Source lines 3170–3172 (python)

```python
bridge_scope_key = "SCOPE:movie:bridge:1999"
```

## Source lines 3175–3177 (python)

```python
bridge_scope_key = _fake_id("scope_bridge_1999")
```

## Source lines 3181–3183 (python)

```python
assert p["identity_scope_key"] == bridge_scope_key
```

## Source lines 3189–3364 (python)

```python
from aletheia_forensis.dupe_mislabel.duplicate_cluster import (
    build_duplicate_clusters,
    ClusterBuildPolicy,
    TIER_1,
    TIER_3,
    STATE_DUP,
    CLUSTER_CONFIRMED,
    CLUSTER_POSSIBLE,
    BASIS_MIXED,
    BASIS_T3,
    CONF_MED,
    STOP_RESOLVED,
    SCOPE_VALID,
)

_HEX = "0123456789abcdef"


def _fake_id(seed: str) -> str:
    idx = sum(ord(c) for c in seed) % 16
    ch = _HEX[idx]
    return "blake3:" + (ch * 64)


def _edge(dup_id: str, tier: str, a: str, b: str, *, scope_key=None, scope_status=None):
    e = {
        "duplicate_object_id": dup_id,
        "tier": tier,
        "state": STATE_DUP,
        "files": {"file_a_id": a, "file_b_id": b},
    }
    if tier == TIER_3:
        e["identity_scope"] = {
            "identity_scope_key": scope_key,
            "identity_scope_status": scope_status,
        }
    return e


def test_tier3_augmentation_inside_confirmed_cluster_changes_basis_to_mixed_and_rehashes():
    policy_snapshot_id = _fake_id("policy")
    evidence_snapshot_id = _fake_id("evidence")
    toolchain_manifest_id = _fake_id("toolchain")

    a = _fake_id("a")
    b = _fake_id("b")
    c = _fake_id("c")

    e_ab = _edge(_fake_id("ab"), TIER_1, a, b)
    e_bc = _edge(_fake_id("bc"), TIER_1, b, c)

    e_ac_t3 = _edge(
        _fake_id("ac_t3"),
        TIER_3,
        a,
        c,
        scope_key=_fake_id("scope_aug"),
        scope_status=SCOPE_VALID,
    )

    clusters_base = build_duplicate_clusters(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
        duplicate_objects=[e_ab, e_bc],
        policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
    )
    assert len(clusters_base) == 1
    base = clusters_base[0]
    assert base["cluster_state"] == CLUSTER_CONFIRMED
    base_id = base["duplicate_cluster_id"]
    base_support = list(base["supporting_duplicate_object_ids"])

    clusters_aug = build_duplicate_clusters(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
        duplicate_objects=[e_ab, e_bc, e_ac_t3],
        policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
    )
    assert len(clusters_aug) == 1
    aug = clusters_aug[0]
    assert aug["cluster_state"] == CLUSTER_CONFIRMED
    assert aug["files"] == base["files"]
    assert _fake_id("ac_t3") in aug["supporting_duplicate_object_ids"]

    assert aug["basis"] == BASIS_MIXED
    assert aug["duplicate_cluster_id"] != base_id
    assert aug["supporting_duplicate_object_ids"] == sorted(set(base_support + [_fake_id("ac_t3")]))


def test_tier3_bridge_emits_possible_cluster_with_scope_key_and_support_union():
    policy_snapshot_id = _fake_id("policy")
    evidence_snapshot_id = _fake_id("evidence")
    toolchain_manifest_id = _fake_id("toolchain")

    a = _fake_id("a")
    b = _fake_id("b")
    c = _fake_id("c")
    d = _fake_id("d")

    e_ab = _edge(_fake_id("ab"), TIER_1, a, b)
    e_cd = _edge(_fake_id("cd"), TIER_1, c, d)

    bridge_scope_key = _fake_id("scope_bridge_1999")
    e_bc_t3 = _edge(
        _fake_id("bc_t3"),
        TIER_3,
        b,
        c,
        scope_key=bridge_scope_key,
        scope_status=SCOPE_VALID,
    )

    clusters = build_duplicate_clusters(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
        duplicate_objects=[e_ab, e_cd, e_bc_t3],
        policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
    )

    assert len(clusters) == 3

    confirmed = [c for c in clusters if c["cluster_state"] == CLUSTER_CONFIRMED]
    possible = [c for c in clusters if c["cluster_state"] == CLUSTER_POSSIBLE]
    assert len(confirmed) == 2
    assert len(possible) == 1

    p = possible[0]
    assert p["basis"] == BASIS_T3
    assert p["confidence"] == CONF_MED
    assert p["stop_state"] == STOP_RESOLVED
    assert p["identity_scope_key"] == bridge_scope_key
    assert p["files"] == sorted([a, b, c, d])

    expected_support = sorted({_fake_id("ab"), _fake_id("cd"), _fake_id("bc_t3")})
    assert p["supporting_duplicate_object_ids"] == expected_support


def test_tier3_transitivity_policy_unions_components_instead_of_bridge_cluster():
    policy_snapshot_id = _fake_id("policy")
    evidence_snapshot_id = _fake_id("evidence")
    toolchain_manifest_id = _fake_id("toolchain")

    a = _fake_id("a")
    b = _fake_id("b")
    c = _fake_id("c")
    d = _fake_id("d")

    e_ab = _edge(_fake_id("ab"), TIER_1, a, b)
    e_cd = _edge(_fake_id("cd"), TIER_1, c, d)

    e_bc_t3 = _edge(
        _fake_id("bc_t3"),
        TIER_3,
        b,
        c,
        scope_key=_fake_id("scope_bridge_1999"),
        scope_status=SCOPE_VALID,
    )

    clusters = build_duplicate_clusters(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
        duplicate_objects=[e_ab, e_cd, e_bc_t3],
        policy=ClusterBuildPolicy(allow_tier3_transitivity=True),
    )

    assert len(clusters) == 1
    cl = clusters[0]
    assert cl["cluster_state"] == CLUSTER_CONFIRMED
    assert cl["files"] == sorted([a, b, c, d])
```

## Source lines 3368–3370 (bash)

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel
```

## Source lines 3394–3588 (python)

```python
import random
from copy import deepcopy

from aletheia_forensis.dupe_mislabel.duplicate_cluster import (
    build_duplicate_clusters,
    ClusterBuildPolicy,
    # tiers/states/scope
    TIER_1,
    TIER_2,
    TIER_3,
    STATE_DUP,
    STATE_NOT,
    SCOPE_VALID,
    SCOPE_INV_ID,
)


_HEX = "0123456789abcdef"


def _fake_id(seed: str) -> str:
    # Must satisfy ^blake3:[0-9a-f]{64}$
    idx = sum(ord(c) for c in seed) % 16
    ch = _HEX[idx]
    return "blake3:" + (ch * 64)


def _edge(
    dup_id: str,
    tier: str,
    state: str,
    a: str,
    b: str,
    *,
    scope_key=None,
    scope_status=None,
):
    e = {
        "duplicate_object_id": dup_id,
        "tier": tier,
        "state": state,
        "files": {"file_a_id": a, "file_b_id": b},
    }
    if tier == TIER_3:
        e["identity_scope"] = {
            "identity_scope_key": scope_key,
            "identity_scope_status": scope_status,
        }
    return e


def _canonicalize_clusters(clusters):
    """
    Allowed nondeterminism:
    - evaluation_timestamp_utc is "now" and may differ run-to-run

    Everything else must be deterministic under a fixed input multiset.
    """
    canon = []
    for c in clusters:
        cc = dict(c)
        cc.pop("evaluation_timestamp_utc", None)
        canon.append(cc)
    # Output is already sorted by duplicate_cluster_id in implementation,
    # but we sort anyway to lock determinism under future changes.
    canon.sort(key=lambda x: x["duplicate_cluster_id"])
    return canon


def test_build_duplicate_clusters_deterministic_under_random_permutations():
    policy_snapshot_id = _fake_id("policy")
    evidence_snapshot_id = _fake_id("evidence")
    toolchain_manifest_id = _fake_id("toolchain")

    # Files
    a = _fake_id("a")
    b = _fake_id("b")
    c = _fake_id("c")
    d = _fake_id("d")
    e = _fake_id("e")

    # We intentionally include:
    # - Tier1 confirmed component (a-b-c)
    # - Tier2 edge that unions into that component (c-d) (still 2+)
    # - Tier3 invalid-scope edge (d-e) => UNKNOWN pair-cluster
    # - Tier3 valid-scope bridge across components (b-e) => POSSIBLE bridge cluster (when transitivity disabled)
    # - NOT_DUPLICATE contradiction inside a confirmed component (a-c) => forces UNKNOWN cluster
    edges = [
        _edge(_fake_id("ab"), TIER_1, STATE_DUP, a, b),
        _edge(_fake_id("bc"), TIER_1, STATE_DUP, b, c),
        _edge(_fake_id("cd_t2"), TIER_2, STATE_DUP, c, d),

        _edge(
            _fake_id("de_t3_bad"),
            TIER_3,
            STATE_DUP,
            d,
            e,
            scope_key=None,
            scope_status=SCOPE_INV_ID,
        ),

        _edge(
            _fake_id("be_t3_ok"),
            TIER_3,
            STATE_DUP,
            b,
            e,
            scope_key=_fake_id("scope_bridge"),
            scope_status=SCOPE_VALID,
        ),

        _edge(_fake_id("ac_not"), TIER_1, STATE_NOT, a, c),
    ]

    policy = ClusterBuildPolicy(allow_tier3_transitivity=False)

    # Baseline
    baseline = build_duplicate_clusters(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
        duplicate_objects=edges,
        policy=policy,
    )
    baseline_canon = _canonicalize_clusters(baseline)

    # Many random permutations — should match exactly (minus timestamp)
    rng = random.Random(1337)
    for _ in range(50):
        perm = deepcopy(edges)
        rng.shuffle(perm)

        out = build_duplicate_clusters(
            policy_snapshot_id=policy_snapshot_id,
            evidence_snapshot_id=evidence_snapshot_id,
            toolchain_manifest_id=toolchain_manifest_id,
            duplicate_objects=perm,
            policy=policy,
        )
        assert _canonicalize_clusters(out) == baseline_canon


def test_build_duplicate_clusters_deterministic_under_random_permutations_with_tier3_transitivity_enabled():
    policy_snapshot_id = _fake_id("policy")
    evidence_snapshot_id = _fake_id("evidence")
    toolchain_manifest_id = _fake_id("toolchain")

    a = _fake_id("a")
    b = _fake_id("b")
    c = _fake_id("c")
    d = _fake_id("d")

    # When Tier3 transitivity is enabled, Tier3 DUP edges union DSU.
    # We include a Tier3 edge that would otherwise produce a POSSIBLE bridge.
    edges = [
        _edge(_fake_id("ab"), TIER_1, STATE_DUP, a, b),
        _edge(_fake_id("cd"), TIER_1, STATE_DUP, c, d),
        _edge(
            _fake_id("bc_t3_ok"),
            TIER_3,
            STATE_DUP,
            b,
            c,
            scope_key=_fake_id("scope_bridge"),
            scope_status=SCOPE_VALID,
        ),
    ]

    policy = ClusterBuildPolicy(allow_tier3_transitivity=True)

    baseline = build_duplicate_clusters(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
        duplicate_objects=edges,
        policy=policy,
    )
    baseline_canon = _canonicalize_clusters(baseline)

    rng = random.Random(4242)
    for _ in range(50):
        perm = deepcopy(edges)
        rng.shuffle(perm)

        out = build_duplicate_clusters(
            policy_snapshot_id=policy_snapshot_id,
            evidence_snapshot_id=evidence_snapshot_id,
            toolchain_manifest_id=toolchain_manifest_id,
            duplicate_objects=perm,
            policy=policy,
        )
        assert _canonicalize_clusters(out) == baseline_canon
```

## Source lines 3594–3596 (bash)

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel
```

## Source lines 3647–3852 (python)

```python
import random
from copy import deepcopy

from aletheia_forensis.dupe_mislabel.duplicate_cluster import (
    build_duplicate_clusters,
    ClusterBuildPolicy,
    # tiers/states/scope
    TIER_1,
    TIER_2,
    TIER_3,
    STATE_DUP,
    STATE_NOT,
    SCOPE_VALID,
    SCOPE_INV_ID,
    # outputs
    CLUSTER_UNKNOWN,
    STOP_UNKNOWN,
    BASIS_T3,
)
from aletheia_forensis.dupe_mislabel.ids import blake3_id_from_obj


_HEX = "0123456789abcdef"


def _fake_id(seed: str) -> str:
    idx = sum(ord(c) for c in seed) % 16
    ch = _HEX[idx]
    return "blake3:" + (ch * 64)


def _edge(dup_id: str, tier: str, state: str, a: str, b: str, *, scope_key=None, scope_status=None):
    e = {
        "duplicate_object_id": dup_id,
        "tier": tier,
        "state": state,
        "files": {"file_a_id": a, "file_b_id": b},
    }
    if tier == TIER_3:
        e["identity_scope"] = {"identity_scope_key": scope_key, "identity_scope_status": scope_status}
    return e


def _canonical_core_for_cluster_id(cluster_obj: dict) -> dict:
    # Your implementation hashes “core” = everything except duplicate_cluster_id and evaluation_timestamp_utc
    core = {k: v for k, v in cluster_obj.items() if k not in ("duplicate_cluster_id", "evaluation_timestamp_utc")}
    return core


def test_cluster_list_sorted_by_duplicate_cluster_id():
    policy_snapshot_id = _fake_id("policy")
    evidence_snapshot_id = _fake_id("evidence")
    toolchain_manifest_id = _fake_id("toolchain")

    a, b, c = _fake_id("a"), _fake_id("b"), _fake_id("c")

    edges = [
        _edge(_fake_id("ab"), TIER_1, STATE_DUP, a, b),
        _edge(_fake_id("bc"), TIER_1, STATE_DUP, b, c),
        _edge(_fake_id("ac_not"), TIER_1, STATE_NOT, a, c),
    ]

    clusters = build_duplicate_clusters(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
        duplicate_objects=edges,
        policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
    )
    ids = [c["duplicate_cluster_id"] for c in clusters]
    assert ids == sorted(ids)


def test_duplicate_cluster_id_matches_blake3_of_core():
    policy_snapshot_id = _fake_id("policy")
    evidence_snapshot_id = _fake_id("evidence")
    toolchain_manifest_id = _fake_id("toolchain")

    a, b, c, d = _fake_id("a"), _fake_id("b"), _fake_id("c"), _fake_id("d")

    edges = [
        _edge(_fake_id("ab"), TIER_1, STATE_DUP, a, b),
        _edge(_fake_id("cd"), TIER_2, STATE_DUP, c, d),
        _edge(_fake_id("bc_t3_ok"), TIER_3, STATE_DUP, b, c, scope_key=_fake_id("scope"), scope_status=SCOPE_VALID),
    ]

    clusters = build_duplicate_clusters(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
        duplicate_objects=edges,
        policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
    )

    for cl in clusters:
        core = _canonical_core_for_cluster_id(cl)
        assert blake3_id_from_obj(core) == cl["duplicate_cluster_id"]


def test_supporting_ids_are_sorted_unique_for_all_clusters():
    policy_snapshot_id = _fake_id("policy")
    evidence_snapshot_id = _fake_id("evidence")
    toolchain_manifest_id = _fake_id("toolchain")

    a, b, c = _fake_id("a"), _fake_id("b"), _fake_id("c")

    edges = [
        _edge(_fake_id("ab"), TIER_1, STATE_DUP, a, b),
        _edge(_fake_id("ab_dup"), TIER_1, STATE_DUP, a, b),  # duplicate support scenario
        _edge(_fake_id("bc"), TIER_2, STATE_DUP, b, c),
    ]

    clusters = build_duplicate_clusters(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
        duplicate_objects=edges,
        policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
    )

    for cl in clusters:
        sids = cl["supporting_duplicate_object_ids"]
        assert sids == sorted(set(sids))


def test_fuzzerlite_random_small_graphs_invariants_hold():
    """
    Randomized small graphs (bounded) to catch edge-order / set-handling regressions.
    We do NOT assert exact cluster composition, only invariants.
    """
    rng = random.Random(2026)

    policy_snapshot_id = _fake_id("policy")
    evidence_snapshot_id = _fake_id("evidence")
    toolchain_manifest_id = _fake_id("toolchain")

    files = [_fake_id(f"f{i}") for i in range(6)]

    for trial in range(60):
        edges = []

        # Randomly generate 8 edges
        for j in range(8):
            a, b = rng.sample(files, 2)
            tier = rng.choice([TIER_1, TIER_2, TIER_3])
            state = rng.choice([STATE_DUP, STATE_NOT])

            dup_id = _fake_id(f"t{trial}_e{j}")

            if tier == TIER_3:
                # 1/3 invalid scope
                if rng.random() < 0.33:
                    scope_key = None
                    scope_status = SCOPE_INV_ID
                else:
                    scope_key = _fake_id(f"scope_{trial}_{j}")
                    scope_status = SCOPE_VALID
                edges.append(_edge(dup_id, tier, state, a, b, scope_key=scope_key, scope_status=scope_status))
            else:
                edges.append(_edge(dup_id, tier, state, a, b))

        # Shuffle input to try to provoke ordering issues
        perm = deepcopy(edges)
        rng.shuffle(perm)

        clusters = build_duplicate_clusters(
            policy_snapshot_id=policy_snapshot_id,
            evidence_snapshot_id=evidence_snapshot_id,
            toolchain_manifest_id=toolchain_manifest_id,
            duplicate_objects=perm,
            policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
        )

        # Invariant 1: sorted by id
        ids = [c["duplicate_cluster_id"] for c in clusters]
        assert ids == sorted(ids)

        for cl in clusters:
            # Invariant 2: ID matches hash of core
            core = _canonical_core_for_cluster_id(cl)
            assert blake3_id_from_obj(core) == cl["duplicate_cluster_id"]

            # Invariant 3: supporting ids sorted unique
            sids = cl["supporting_duplicate_object_ids"]
            assert sids == sorted(set(sids))

        # Invariant 4: any tier3 invalid-scope DUP edge produces an UNKNOWN pair cluster somewhere
        invalid_t3_pairs = set()
        for e in edges:
            if e["tier"] == TIER_3 and e["state"] == STATE_DUP:
                scope = e.get("identity_scope") or {}
                if scope.get("identity_scope_status") != SCOPE_VALID:
                    fa = e["files"]["file_a_id"]
                    fb = e["files"]["file_b_id"]
                    invalid_t3_pairs.add(tuple(sorted([fa, fb])))

        if invalid_t3_pairs:
            found = set()
            for cl in clusters:
                if cl["cluster_state"] == CLUSTER_UNKNOWN and cl["stop_state"] == STOP_UNKNOWN and cl["basis"] == BASIS_T3:
                    if len(cl["files"]) == 2 and "BLOCKER_SCOPE_INVALID_FOR_TIER3" in cl["blockers"]:
                        found.add(tuple(sorted(cl["files"])))
            # We don't require 1:1 mapping if graph creates overlaps; but at least one must be represented.
            assert found.intersection(invalid_t3_pairs)
```

## Source lines 3858–3860 (bash)

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel
```

## Source lines 3919–3932 (python)

```python
__all__ = [
    "ClusterBuildPolicy",
    "build_duplicate_clusters",
    # public enums/constants used by callers/tests
    "TIER_1", "TIER_2", "TIER_3",
    "STATE_DUP", "STATE_NOT", "STATE_UNK",
    "CLUSTER_CONFIRMED", "CLUSTER_POSSIBLE", "CLUSTER_UNKNOWN",
    "BASIS_T1", "BASIS_T2", "BASIS_T3", "BASIS_MIXED",
    "SCOPE_VALID", "SCOPE_INV_ID", "SCOPE_INV_CUT", "SCOPE_INV_POL",
    "STOP_RESOLVED", "STOP_UNKNOWN",
    "CONF_HIGH", "CONF_MED", "CONF_NONE",
]
```

## Source lines 3937–3947 (python)

```python
__all__ = [
    "PlanItemInput",
    "CorrectionPlanError",
    "build_correction_plan",
    "ACTION_PROPOSE_RENAME",
    "ACTION_PROPOSE_MOVE",
    "ACTION_MARK_REDUNDANT",
    "ACTION_GROUP_UNDER_CANONICAL",
]
```

## Source lines 3960–3997 (python)

```python
import pytest

from aletheia_forensis.dupe_mislabel.validate import validate_artifact


def test_duplicate_cluster_missing_required_fields_hard_fails():
    # Minimal but missing required fields beyond schema_version
    with pytest.raises(Exception):
        validate_artifact({"schema_version": "DuplicateClusterSchema:1"})

    # Missing stop_state should fail
    obj = {
        "schema_version": "DuplicateClusterSchema:1",
        "policy_snapshot_id": "blake3:" + ("0" * 64),
        "evidence_snapshot_id": "blake3:" + ("1" * 64),
        "toolchain_manifest_id": "blake3:" + ("2" * 64),
        "identity_scope_key": None,
        "identity_scope_status": "SCOPE_VALID",
        "files": ["blake3:" + ("a" * 64), "blake3:" + ("b" * 64)],
        "cluster_state": "DUPLICATE_CLUSTER_CONFIRMED",
        "basis": "TIER_1_ALL",
        "supporting_duplicate_object_ids": [],
        "missing_requirements": [],
        "failed_requirements": [],
        "blockers": [],
        "confidence": "HIGH",
        "duplicate_cluster_id": "blake3:" + ("3" * 64),
        "evaluation_timestamp_utc": "2026-01-01T00:00:00Z",
    }
    with pytest.raises(Exception):
        validate_artifact(obj)


def test_correction_plan_missing_required_fields_hard_fails():
    with pytest.raises(Exception):
        validate_artifact({"schema_version": "CorrectionPlanSchema:1"})
```

## Source lines 4014–4016 (python)

```python
assert all(c["files"] != sorted([a,b,c,d]) for c in confirmed)
```

## Source lines 4027–4030 (python)

```python
for cl in clusters:
    assert len(cl["files"]) >= 2
```

## Source lines 4046–4103 (python)

```python
from aletheia_forensis.dupe_mislabel.correction_plan import (
    build_correction_plan,
    PlanItemInput,
    ACTION_PROPOSE_MOVE,
    ACTION_MARK_REDUNDANT,
)
from aletheia_forensis.dupe_mislabel.ids import blake3_id_from_obj


_HEX = "0123456789abcdef"


def _fake_id(seed: str) -> str:
    idx = sum(ord(c) for c in seed) % 16
    ch = _HEX[idx]
    return "blake3:" + (ch * 64)


def test_plan_item_ids_deterministic_and_sorted():
    policy_snapshot_id = _fake_id("policy")
    toolchain_manifest_id = _fake_id("toolchain")
    e1 = _fake_id("e1")
    e2 = _fake_id("e2")

    items = [
        PlanItemInput(
            action_type=ACTION_MARK_REDUNDANT,
            target_file_id=_fake_id("b"),
            evidence_ids=[e2, e1],  # intentionally unsorted
        ),
        PlanItemInput(
            action_type=ACTION_PROPOSE_MOVE,
            target_file_id=_fake_id("a"),
            proposed_path="movies/whatever.mkv",
            evidence_ids=[e1],
        ),
    ]

    plan = build_correction_plan(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_ids=[e2, e1],  # intentionally unsorted
        toolchain_manifest_id=toolchain_manifest_id,
        plan_items=items,
        reversibility_statement="DRY_RUN_ONLY_REVERSIBLE",
        dry_run_only=True,
        requires_subsystem5_approval=True,
    )

    plan_items = plan["plan_items"]
    ids = [pi["item_id"] for pi in plan_items]
    assert ids == sorted(ids)

    for pi in plan_items:
        core = dict(pi)
        core.pop("item_id", None)
        assert blake3_id_from_obj(core) == pi["item_id"]
```

## Source lines 4147–4149 (bash)

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel
```

## Source lines 4158–4161 (bash)

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q \
  src/aletheia_forensis/tests/test_dupe_mislabel_schema_required_fields.py
```

## Source lines 4164–4167 (bash)

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q \
  src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan_invariants.py
```

## Source lines 4170–4173 (bash)

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q \
  src/aletheia_forensis/tests/test_dupe_mislabel_tier3_hardening.py
```

## Source lines 4176–4179 (bash)

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q \
  src/aletheia_forensis/tests/test_dupe_mislabel_determinism_shuffle.py
```

## Source lines 4182–4185 (bash)

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q \
  src/aletheia_forensis/tests/test_dupe_mislabel_invariants_fuzzerlite.py
```

## Source lines 4192–4200 (bash)

```bash
PYTHONPATH=src .venv/bin/python - <<'PY'
from aletheia_forensis.dupe_mislabel import duplicate_cluster as dc
from aletheia_forensis.dupe_mislabel import correction_plan as cp

print("duplicate_cluster exports:", sorted(getattr(dc, "__all__", [])))
print("correction_plan exports:", sorted(getattr(cp, "__all__", [])))
PY
```

## Source lines 4207–4209 (bash)

```bash
PYTHONPATH=src .venv/bin/python -m pytest -x -vv -k dupe_mislabel
```

## Source lines 4305–4311 (python)

```python
def test_dupe_mislabel_import_smoke():
    import aletheia_forensis.dupe_mislabel.duplicate_cluster as dc
    import aletheia_forensis.dupe_mislabel.correction_plan as cp
    assert callable(dc.build_duplicate_clusters)
    assert callable(cp.build_correction_plan)
```

## Source lines 4336–4349 (bash)

```bash
PYTHONPATH=src .venv/bin/python - <<'PY'
import aletheia_forensis.dupe_mislabel.duplicate_cluster as dc
import aletheia_forensis.dupe_mislabel.correction_plan as cp

print("duplicate_cluster has __all__:", hasattr(dc, "__all__"))
if hasattr(dc, "__all__"):
    print("duplicate_cluster __all__ size:", len(dc.__all__))

print("correction_plan has __all__:", hasattr(cp, "__all__"))
if hasattr(cp, "__all__"):
    print("correction_plan __all__ size:", len(cp.__all__))
PY
```

## Source lines 4354–4356 (bash)

```bash
grep -R --line-number "__all__" src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py src/aletheia_forensis/dupe_mislabel/correction_plan.py
```

## Source lines 4534–4537 (untyped)

```
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel
→ ALL TESTS PASS
```

## Source lines 4583–4585 (bash)

```bash
tree -a -L 5 src/aletheia_forensis/dupe_mislabel
```

## Source lines 4588–4590 (bash)

```bash
tree -a -L 2 src/aletheia_forensis/tests | grep dupe_mislabel
```

## Source lines 4594–4598 (bash)

```bash
tree -a -L 5 src/aletheia_forensis/dupe_mislabel
echo
tree -a -L 2 src/aletheia_forensis/tests | grep dupe_mislabel
```
