# Historical standalone artifact — src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py

Conversation: 4b (697e876d-4aa0-8331-bfcc-5b5d3257f764)
Raw JSON message ID: f26eb822-52e6-4dea-9ca2-b6085ffceb91
Payload ordinal: 75
Original path: src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py

Historical versioned candidate. Not current canonical implementation and not executed here.

from aletheia_forensis.dupe_mislabel.correction_plan import (
    PlanItemInput,
    CorrectionPlanError,
    build_correction_plan,
)


def _fake_id(s: str) -> str:
    total = sum(ord(c) for c in s) % 16
    hexch = format(total, "x")
    return "blake3:" + (hexch * 64)


def test_plan_must_be_dry_run_only_and_require_approval():
    try:
        build_correction_plan(
            policy_snapshot_id=_fake_id("p"),
            evidence_snapshot_ids=[_fake_id("e")],
            toolchain_manifest_id=_fake_id("t"),
            plan_items=[],
            reversibility_statement="All actions are reversible by restoring prior names/paths.",
            dry_run_only=False,
            requires_subsystem5_approval=True,
        )
        raise AssertionError("expected CorrectionPlanError")
    except CorrectionPlanError:
        pass

    try:
        build_correction_plan(
            policy_snapshot_id=_fake_id("p"),
            evidence_snapshot_ids=[_fake_id("e")],
            toolchain_manifest_id=_fake_id("t"),
            plan_items=[],
            reversibility_statement="All actions are reversible by restoring prior names/paths.",
            dry_run_only=True,
            requires_subsystem5_approval=False,
        )
        raise AssertionError("expected CorrectionPlanError")
    except CorrectionPlanError:
        pass


def test_forbidden_action_hard_fails():
    try:
        build_correction_plan(
            policy_snapshot_id=_fake_id("p"),
            evidence_snapshot_ids=[_fake_id("e")],
            toolchain_manifest_id=_fake_id("t"),
            plan_items=[
                PlanItemInput(
                    action_type="DELETE",
                    target_file_id=_fake_id("f"),
                )
            ],
            reversibility_statement="All actions are reversible by restoring prior names/paths.",
        )
        raise AssertionError("expected CorrectionPlanError")
    except CorrectionPlanError:
        pass


def test_plan_hash_is_deterministic_and_items_sorted():
    p = _fake_id("p")
    e1 = _fake_id("e1")
    e2 = _fake_id("e2")
    t = _fake_id("t")

    items = [
        PlanItemInput(
            action_type="MARK_REDUNDANT",
            target_file_id=_fake_id("fileB"),
            duplicate_object_ids=[_fake_id("d2"), _fake_id("d1")],
        ),
        PlanItemInput(
            action_type="PROPOSE_RENAME",
            target_file_id=_fake_id("fileA"),
            proposed_name="Movie (2001) [Theatrical].mkv",
            mislabel_object_ids=[_fake_id("m1")],
        ),
    ]

    a = build_correction_plan(
        policy_snapshot_id=p,
        evidence_snapshot_ids=[e2, e1],  # intentionally unsorted
        toolchain_manifest_id=t,
        plan_items=items,
        reversibility_statement="All actions are reversible by restoring prior names/paths.",
    )
    b = build_correction_plan(
        policy_snapshot_id=p,
        evidence_snapshot_ids=[e1, e2],
        toolchain_manifest_id=t,
        plan_items=list(reversed(items)),  # reversed order
        reversibility_statement="All actions are reversible by restoring prior names/paths.",
    )

    assert a["plan_hash"] == b["plan_hash"]
    assert a["plan_id"] == b["plan_id"]
    assert a["dry_run_only"] is True
    assert a["requires_subsystem5_approval"] is True

    # Items must be ordered by item_id deterministically
    item_ids = [it["item_id"] for it in a["plan_items"]]
    assert item_ids == sorted(item_ids)
