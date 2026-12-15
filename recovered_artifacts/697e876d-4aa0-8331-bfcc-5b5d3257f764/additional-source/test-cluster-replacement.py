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
