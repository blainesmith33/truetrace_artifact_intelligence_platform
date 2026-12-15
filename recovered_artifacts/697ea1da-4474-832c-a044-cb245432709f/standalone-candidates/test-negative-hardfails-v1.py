# Historical test artifact — src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py

Conversation: 4c (697ea1da-4474-832c-a044-cb245432709f)
Raw JSON message ID: 516194e3-c168-4243-9a65-352e32926f75
Payload ordinal: 21
Original path: src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py

Historical test candidate; not executed in the current canonical repository.

import pytest

from aletheia_forensis.dupe_mislabel.duplicate_cluster import (
    build_duplicate_clusters,
    ClusterBuildPolicy,
    TIER_1,
    STATE_DUP,
)
from aletheia_forensis.dupe_mislabel.correction_plan import (
    build_correction_plan,
    PlanItemInput,
    CorrectionPlanError,
)
from aletheia_forensis.dupe_mislabel.validate import validate_artifact


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def test_validate_artifact_unknown_schema_version_hard_fails():
    bad = {
        "schema_version": "DuplicateClusterSchema:999",
        "policy_snapshot_id": _fake_id("p"),
        "evidence_snapshot_id": _fake_id("e"),
        "toolchain_manifest_id": _fake_id("t"),
        "identity_scope_key": None,
        "identity_scope_status": "SCOPE_VALID",
        "files": [_fake_id("a"), _fake_id("b")],
        "cluster_state": "DUPLICATE_CLUSTER_CONFIRMED",
        "basis": "TIER_1_ALL",
        "supporting_duplicate_object_ids": [],
        "missing_requirements": [],
        "failed_requirements": [],
        "blockers": [],
        "confidence": "HIGH",
        "stop_state": "RESOLVED",
        "duplicate_cluster_id": _fake_id("c"),
        "evaluation_timestamp_utc": "2026-01-01T00:00:00Z",
    }

    with pytest.raises(Exception):
        validate_artifact(bad)


def test_build_correction_plan_hard_fails_if_not_dry_run():
    pi = PlanItemInput(
        action_type="MARK_REDUNDANT",
        target_file_id=_fake_id("a"),
        evidence_ids=[_fake_id("e")],
    )

    with pytest.raises(CorrectionPlanError, match="dry_run_only"):
        build_correction_plan(
            policy_snapshot_id=_fake_id("p"),
            evidence_snapshot_ids=[_fake_id("e")],
            toolchain_manifest_id=_fake_id("t"),
            plan_items=[pi],
            reversibility_statement="DRY_RUN_ONLY_REVERSIBLE",
            dry_run_only=False,  # forbidden
            requires_subsystem5_approval=True,
        )


def test_build_correction_plan_hard_fails_if_approval_gate_disabled():
    pi = PlanItemInput(
        action_type="MARK_REDUNDANT",
        target_file_id=_fake_id("a"),
        evidence_ids=[_fake_id("e")],
    )

    with pytest.raises(CorrectionPlanError, match="requires_subsystem5_approval"):
        build_correction_plan(
            policy_snapshot_id=_fake_id("p"),
            evidence_snapshot_ids=[_fake_id("e")],
            toolchain_manifest_id=_fake_id("t"),
            plan_items=[pi],
            reversibility_statement="DRY_RUN_ONLY_REVERSIBLE",
            dry_run_only=True,
            requires_subsystem5_approval=False,  # forbidden
        )


def test_build_correction_plan_hard_fails_if_reversibility_statement_missing():
    pi = PlanItemInput(
        action_type="MARK_REDUNDANT",
        target_file_id=_fake_id("a"),
    )

    with pytest.raises(CorrectionPlanError, match="reversibility_statement"):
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
    # Forbidden action types are explicitly rejected.
    pi = PlanItemInput(
        action_type="DELETE",  # forbidden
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


def test_build_duplicate_clusters_ignores_invalid_edges_without_crashing():
    """
    build_duplicate_clusters is defensive: if an edge is missing file ids, it skips it.
    This test ensures it does not crash and simply returns no clusters.
    """
    duplicate_objects = [
        {"files": {"file_a_id": None, "file_b_id": _fake_id("b")}, "state": STATE_DUP, "tier": TIER_1},
        {"files": {"file_a_id": _fake_id("a")}, "state": STATE_DUP, "tier": TIER_1},
    ]

    clusters = build_duplicate_clusters(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=_fake_id("t"),
        duplicate_objects=duplicate_objects,
        policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
    )

    assert clusters == []
