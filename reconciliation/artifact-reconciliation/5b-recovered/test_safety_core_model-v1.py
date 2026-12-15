from aletheia_forensis.safety.validate import (
    validate_plan_or_reject,
    validate_approval_or_reject,
)

def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def _good_plan():
    return {
        "schema_version": "PlanSchema:1",
        "plan_hash": _fake_id("a"),
        "plan_hash_semantics": {
            "hash_alg": "blake3",
            "canonicalization": "canonical_json",
            "inputs": ["schema_version", "policy_snapshot_id", "evidence_snapshot_id", "plan_payload"],
        },
        "policy_snapshot_id": _fake_id("p"),
        "evidence_snapshot_id": _fake_id("e"),
        "stop_state": "BLOCKED_HUMAN",
        "plan_payload": {"kind": "NOOP"}  # opaque; behavior out of scope
    }


def test_plan_validates():
    plan = _good_plan()
    ok, rej = validate_plan_or_reject(plan)
    assert ok is not None
    assert rej == {}


def test_plan_rejects_on_wrong_schema_version():
    plan = _good_plan()
    plan["schema_version"] = "PlanSchema:999"
    ok, rej = validate_plan_or_reject(plan)
    assert ok is None
    assert rej["schema_version"] == "RejectionRecordSchema:1"
    assert any(r["code"] == "UNSUPPORTED_SCHEMA_VERSION" for r in rej["reasons"])


def test_plan_rejects_on_invalid_stop_state():
    plan = _good_plan()
    plan["stop_state"] = "DONE"  # forbidden
    ok, rej = validate_plan_or_reject(plan)
    assert ok is None
    assert any(r["code"] == "STOP_STATE_INVALID" for r in rej["reasons"])


def test_plan_rejects_on_hash_semantics_inputs_duplicates():
    plan = _good_plan()
    plan["plan_hash_semantics"]["inputs"] = ["schema_version", "schema_version"]
    ok, rej = validate_plan_or_reject(plan)
    assert ok is None
    assert any(r["code"] == "PLAN_HASH_SEMANTICS_INVALID" for r in rej["reasons"])


def test_approval_validates_and_binds_to_plan():
    plan = _good_plan()
    ok_plan, rej = validate_plan_or_reject(plan)
    assert ok_plan is not None
    assert rej == {}

    approval = {
        "schema_version": "ApprovalRecordSchema:1",
        "plan_hash": plan["plan_hash"],
        "policy_snapshot_id": plan["policy_snapshot_id"],
        "evidence_snapshot_id": plan["evidence_snapshot_id"],
        "stop_state": "RESOLVED",
        "approved_by": "human:operator"
    }

    ok_app, rej2 = validate_approval_or_reject(approval, plan=ok_plan)
    assert ok_app is not None
    assert rej2 == {}


def test_approval_rejects_on_snapshot_mismatch():
    plan = _good_plan()
    ok_plan, rej = validate_plan_or_reject(plan)
    assert ok_plan is not None
    assert rej == {}

    approval = {
        "schema_version": "ApprovalRecordSchema:1",
        "plan_hash": plan["plan_hash"],
        "policy_snapshot_id": _fake_id("x"),  # mismatch
        "evidence_snapshot_id": plan["evidence_snapshot_id"],
        "stop_state": "RESOLVED",
        "approved_by": "human:operator"
    }

    ok_app, rej2 = validate_approval_or_reject(approval, plan=ok_plan)
    assert ok_app is None
    assert any(r["code"] == "SNAPSHOT_MISMATCH" for r in rej2["reasons"])


def test_approval_rejects_without_valid_plan_reference():
    approval = {
        "schema_version": "ApprovalRecordSchema:1",
        "plan_hash": _fake_id("a"),
        "policy_snapshot_id": _fake_id("p"),
        "evidence_snapshot_id": _fake_id("e"),
        "stop_state": "RESOLVED",
        "approved_by": "human:operator"
    }
    ok_app, rej = validate_approval_or_reject(approval, plan={"schema_version": "NotAPlan"})
    assert ok_app is None
    assert any(r["code"] == "PLAN_REFERENCE_INVALID" for r in rej["reasons"])
