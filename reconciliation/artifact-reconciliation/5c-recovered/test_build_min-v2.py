from aletheia_forensis.safety.build import (
    build_dry_run_report,
    build_approval_request,
    build_approval_record,
    build_stop_artifact,
)


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def test_build_dry_run_report_min():
    r = build_dry_run_report(
        evidence_snapshot_id=_fake_id("e"),
        policy_snapshot_id=_fake_id("p"),
        inputs={
            "plan_ids": [_fake_id("c")],
            "upstream_object_ids": [_fake_id("i")],
        },
        would_happen=[
            {"action": "rename", "target_ids": [_fake_id("f")], "reversible": True}
        ],
        would_not_happen=["no delete"],
        cannot_happen=[],
        stop_state="BLOCKED_HUMAN",
        approval_request_allowed=True,
    )
    assert r["artifact_id"].startswith("blake3:")


def test_build_approval_request_min():
    dry = build_dry_run_report(
        evidence_snapshot_id=_fake_id("e"),
        policy_snapshot_id=_fake_id("p"),
        inputs={
            "plan_ids": [_fake_id("c")],
            "upstream_object_ids": [_fake_id("i")],
        },
        would_happen=[
            {"action": "rename", "target_ids": [_fake_id("f")], "reversible": True}
        ],
        would_not_happen=["no delete"],
        cannot_happen=[],
        stop_state="BLOCKED_HUMAN",
        approval_request_allowed=True,
    )

    r = build_approval_request(
        evidence_snapshot_id=_fake_id("e"),
        policy_snapshot_id=_fake_id("p"),
        plan_ids=[_fake_id("c")],
        dry_run_report=dry,
    )

    assert r["stop_state"] == "BLOCKED_HUMAN"
    assert "scope_lock" in r
    assert "actions_digest" in r["scope_lock"]
    assert "non_actions_digest" in r["scope_lock"]


def test_build_approval_record_min():
    r = build_approval_record(
        evidence_snapshot_id=_fake_id("e"),
        policy_snapshot_id=_fake_id("p"),
        approval_request_id=_fake_id("a"),
        plan_ids=[_fake_id("c")],
        decision="APPROVED",
        human_identity="blAine",
        stop_state="RESOLVED",
    )
    assert r["decision"] == "APPROVED"


def test_build_stop_artifact_min():
    r = build_stop_artifact(
        evidence_snapshot_id=_fake_id("e"),
        policy_snapshot_id=_fake_id("p"),
        stop_state="HALT_STRUCTURAL",
        reasons=["schema failure"],
        blocking_object_ids=[],
    )
    assert r["stop_state"] == "HALT_STRUCTURAL"
