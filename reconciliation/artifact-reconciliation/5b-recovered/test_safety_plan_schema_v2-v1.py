from aletheia_forensis.safety.validate import validate_plan_or_reject, validate_approval_or_reject


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def _good_plan(stop_state="RESOLVED"):
    ph = _fake_id("a")
    return {
        "schema_version": "PlanSchema:2",
        "plan_id": ph,
        "plan_hash": ph,
        "created_utc": "2026-01-31T00:00:00Z",
        "stop_state": stop_state,
        "evidence_snapshot_id": _fake_id("e"),
        "policy_snapshot_id": _fake_id("p"),
        "identity_scope_id": _fake_id("s"),
        "referenced_artifacts": {
            "identity_object_ids": [_fake_id("i")],
            "quality_object_ids": [],
            "duplicate_object_ids": [],
            "other_authoritative_ids": []
        },
        "determinism_envelope": {
            "schema_versions": {"plan_schema_version": "PlanSchema:2"},
            "extractors": [
                {
                    "extractor_name": "ffprobe",
                    "extractor_binary_hash": _fake_id("b"),
                    "extractor_config_hash": _fake_id("c")
                }
            ],
            "toolchain_manifest_id": _fake_id("t"),
            "referenced_artifact_schemas": [
                {"artifact_id": _fake_id("i"), "schema_version": "IdentityObjectSchema:1"}
            ]
        },
        "actions": [
            {
                "action_type": "rename",
                "target_evidence_ids": [_fake_id("f")],
                "reversible": True,
                "rollback_plan": {"type": "undo_rename"},
                "preconditions": [{"check_type": "exists", "params": {"evidence_id": _fake_id("f")}}],
                "postconditions": [{"check_type": "name_is", "params": {"expected": "X"}}],
                "dry_run_projection": {"projection_type": "diff_summary", "summary": {"op": "rename"}}
            }
        ]
    }


def test_plan_validates_v2():
    plan = _good_plan()
    ok, rej = validate_plan_or_reject(plan)
    assert ok is not None
    assert rej == {}


def test_plan_rejects_id_hash_mismatch():
    plan = _good_plan()
    plan["plan_id"] = _fake_id("d")
    ok, rej = validate_plan_or_reject(plan)
    assert ok is None
    assert any(r["code"] == "PLAN_ID_HASH_MISMATCH" for r in rej["reasons"])


def test_plan_rejects_missing_determinism_inputs():
    plan = _good_plan()
    plan["determinism_envelope"]["extractors"] = []
    ok, rej = validate_plan_or_reject(plan)
    assert ok is None
    assert any(r["code"] in ("SCHEMA_INVALID", "DETERMINISM_INPUTS_INVALID") for r in rej["reasons"])


def test_plan_rejects_irreversible_without_flag():
    plan = _good_plan()
    a = plan["actions"][0]
    a["reversible"] = False
    a.pop("rollback_plan", None)
    # missing irreversible_flag should fail
    ok, rej = validate_plan_or_reject(plan)
    assert ok is None
    assert any(r["code"] in ("SCHEMA_INVALID", "ACTION_REVERSIBILITY_INVALID") for r in rej["reasons"])


def test_approval_rejects_if_plan_not_resolved():
    plan = _good_plan(stop_state="BLOCKED_HUMAN")
    ok_plan, rej = validate_plan_or_reject(plan)
    assert ok_plan is not None and rej == {}

    approval = {
        "schema_version": "ApprovalRecordSchema:2",
        "plan_id": plan["plan_id"],
        "plan_hash": plan["plan_hash"],
        "policy_snapshot_id": plan["policy_snapshot_id"],
        "evidence_snapshot_id": plan["evidence_snapshot_id"],
        "approved_by": "human:operator",
        "created_utc": "2026-01-31T00:00:01Z"
    }

    ok_app, rej2 = validate_approval_or_reject(approval, plan=ok_plan)
    assert ok_app is None
    assert any(r["code"] == "PLAN_NOT_APPROVABLE" for r in rej2["reasons"])


def test_approval_validates_only_for_resolved_plan():
    plan = _good_plan(stop_state="RESOLVED")
    ok_plan, rej = validate_plan_or_reject(plan)
    assert ok_plan is not None and rej == {}

    approval = {
        "schema_version": "ApprovalRecordSchema:2",
        "plan_id": plan["plan_id"],
        "plan_hash": plan["plan_hash"],
        "policy_snapshot_id": plan["policy_snapshot_id"],
        "evidence_snapshot_id": plan["evidence_snapshot_id"],
        "approved_by": "human:operator",
        "created_utc": "2026-01-31T00:00:01Z"
    }

    ok_app, rej2 = validate_approval_or_reject(approval, plan=ok_plan)
    assert ok_app is not None
    assert rej2 == {}
