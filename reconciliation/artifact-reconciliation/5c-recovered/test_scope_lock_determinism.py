from aletheia_forensis.safety.build import (
    build_dry_run_report,
    build_approval_request,
)


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def test_scope_lock_changes_when_would_happen_changes():
    dry1 = build_dry_run_report(
        evidence_snapshot_id=_fake_id("e"),
        policy_snapshot_id=_fake_id("p"),
        inputs={"plan_ids": [_fake_id("c")], "upstream_object_ids": [_fake_id("i")]},
        would_happen=[{"action": "rename", "target_ids": [_fake_id("f")], "reversible": True}],
        would_not_happen=["no delete"],
        cannot_happen=[],
        stop_state="BLOCKED_HUMAN",
        approval_request_allowed=True,
    )

    dry2 = build_dry_run_report(
        evidence_snapshot_id=_fake_id("e"),
        policy_snapshot_id=_fake_id("p"),
        inputs={"plan_ids": [_fake_id("c")], "upstream_object_ids": [_fake_id("i")]},
        would_happen=[{"action": "delete", "target_ids": [_fake_id("f")], "reversible": False}],
        would_not_happen=["no delete"],
        cannot_happen=[],
        stop_state="BLOCKED_HUMAN",
        approval_request_allowed=True,
    )

    ar1 = build_approval_request(
        evidence_snapshot_id=_fake_id("e"),
        policy_snapshot_id=_fake_id("p"),
        plan_ids=[_fake_id("c")],
        dry_run_report=dry1,
    )

    ar2 = build_approval_request(
        evidence_snapshot_id=_fake_id("e"),
        policy_snapshot_id=_fake_id("p"),
        plan_ids=[_fake_id("c")],
        dry_run_report=dry2,
    )

    assert ar1["scope_lock"]["actions_digest"] != ar2["scope_lock"]["actions_digest"]


def test_scope_lock_changes_when_non_actions_change():
    dry1 = build_dry_run_report(
        evidence_snapshot_id=_fake_id("e"),
        policy_snapshot_id=_fake_id("p"),
        inputs={"plan_ids": [_fake_id("c")], "upstream_object_ids": [_fake_id("i")]},
        would_happen=[{"action": "rename", "target_ids": [_fake_id("f")], "reversible": True}],
        would_not_happen=["no delete"],
        cannot_happen=[],
        stop_state="BLOCKED_HUMAN",
        approval_request_allowed=True,
    )

    dry2 = build_dry_run_report(
        evidence_snapshot_id=_fake_id("e"),
        policy_snapshot_id=_fake_id("p"),
        inputs={"plan_ids": [_fake_id("c")], "upstream_object_ids": [_fake_id("i")]},
        would_happen=[{"action": "rename", "target_ids": [_fake_id("f")], "reversible": True}],
        would_not_happen=["no delete", "no reencode"],
        cannot_happen=[],
        stop_state="BLOCKED_HUMAN",
        approval_request_allowed=True,
    )

    ar1 = build_approval_request(
        evidence_snapshot_id=_fake_id("e"),
        policy_snapshot_id=_fake_id("p"),
        plan_ids=[_fake_id("c")],
        dry_run_report=dry1,
    )

    ar2 = build_approval_request(
        evidence_snapshot_id=_fake_id("e"),
        policy_snapshot_id=_fake_id("p"),
        plan_ids=[_fake_id("c")],
        dry_run_report=dry2,
    )

    assert ar1["scope_lock"]["non_actions_digest"] != ar2["scope_lock"]["non_actions_digest"]
