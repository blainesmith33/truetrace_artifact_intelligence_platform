# Historical standalone artifact — src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py

Conversation: 4b (697e876d-4aa0-8331-bfcc-5b5d3257f764)
Raw JSON message ID: 1a418f1d-09c3-430e-ad08-5f3b16195bfc
Payload ordinal: 9
Original path: src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py

Historical versioned candidate. Not current canonical implementation and not executed here.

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
