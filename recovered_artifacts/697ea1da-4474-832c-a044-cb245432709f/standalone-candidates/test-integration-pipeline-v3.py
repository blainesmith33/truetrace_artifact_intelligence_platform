# Historical test artifact — src/aletheia_forensis/tests/test_dupe_mislabel_integration_pipeline.py

Conversation: 4c (697ea1da-4474-832c-a044-cb245432709f)
Raw JSON message ID: d953c7cf-cfcf-41cf-a923-84f1d9176453
Payload ordinal: 46
Original path: src/aletheia_forensis/tests/test_dupe_mislabel_integration_pipeline.py

Historical test candidate; not executed in the current canonical repository.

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
