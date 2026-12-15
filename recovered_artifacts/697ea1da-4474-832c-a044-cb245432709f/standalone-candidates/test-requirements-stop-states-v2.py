# Historical test artifact — src/aletheia_forensis/tests/test_dupe_mislabel_requirements_stop_states.py

Conversation: 4c (697ea1da-4474-832c-a044-cb245432709f)
Raw JSON message ID: d953c7cf-cfcf-41cf-a923-84f1d9176453
Payload ordinal: 45
Original path: src/aletheia_forensis/tests/test_dupe_mislabel_requirements_stop_states.py

Historical test candidate; not executed in the current canonical repository.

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
