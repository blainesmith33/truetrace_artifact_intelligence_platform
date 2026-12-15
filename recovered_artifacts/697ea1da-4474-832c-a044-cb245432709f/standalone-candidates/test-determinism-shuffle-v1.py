# Historical test artifact — src/aletheia_forensis/tests/test_dupe_mislabel_determinism_shuffle.py

Conversation: 4c (697ea1da-4474-832c-a044-cb245432709f)
Raw JSON message ID: 2fe04972-052d-48e1-b8c3-83f1d298b001
Payload ordinal: 11
Original path: src/aletheia_forensis/tests/test_dupe_mislabel_determinism_shuffle.py

Historical test candidate; not executed in the current canonical repository.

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
