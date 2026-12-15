# Historical test artifact — src/aletheia_forensis/tests/test_dupe_mislabel_tier3_hardening.py

Conversation: 4c (697ea1da-4474-832c-a044-cb245432709f)
Raw JSON message ID: 4c137324-32bc-49d8-b033-5f08f0382641
Payload ordinal: 19
Original path: src/aletheia_forensis/tests/test_dupe_mislabel_tier3_hardening.py

Historical test candidate; not executed in the current canonical repository.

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
