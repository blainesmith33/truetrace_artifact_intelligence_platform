# Historical test artifact — src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py

Conversation: 4c (697ea1da-4474-832c-a044-cb245432709f)
Raw JSON message ID: f1652cfe-ed1f-4e43-a3e6-fc2c2771b8a6
Payload ordinal: 56
Original path: src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py

Historical test candidate; not executed in the current canonical repository.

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
