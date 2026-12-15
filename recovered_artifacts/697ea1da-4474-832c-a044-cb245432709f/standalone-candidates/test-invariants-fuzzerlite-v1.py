# Historical test artifact — src/aletheia_forensis/tests/test_dupe_mislabel_invariants_fuzzerlite.py

Conversation: 4c (697ea1da-4474-832c-a044-cb245432709f)
Raw JSON message ID: 7194d18a-171f-48a2-a4d1-d0b3e5af71a7
Payload ordinal: 32
Original path: src/aletheia_forensis/tests/test_dupe_mislabel_invariants_fuzzerlite.py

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
