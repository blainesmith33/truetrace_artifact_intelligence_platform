from aletheia_forensis.safety.validate import validate_plan_or_reject, validate_approval_or_reject


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def _good_plan():
    ph = _fake_id("a")
    return {
        "schema_version": "PlanSchema:2",
        "plan_id": ph,
        "plan_hash": ph,
        "created_utc": "2026-01-31T00:00:00Z",
        "stop_state": "RESOLVED",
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
                "action_id": "A1",
                "action_type": "rename",
                "target_evidence_ids": [_fake_id("f")],
                "reversible": True,
                "rollback_plan": {"type": "undo_rename"},
                "preconditions": [{"check_type": "exists", "params": {"evidence_id": _fake_id("f")}}],
                "postconditions": [{"check_type": "name_is", "params": {"expected": "X"}}],
                "dry_run_projection": {"projection_type": "diff_summary", "summary": {"op": "rename"}}
            },
            {
                "action_id": "A2",
                "action_type": "tag",
                "target_evidence_ids": [_fake_id("g")],
                "reversible": False,
                "irreversible_flag": True,
                "preconditions": [],
                "postconditions": [],
                "dry_run_projection": {"projection_type": "diff_summary", "summary": {"op": "tag"}}
            }
        ]
    }


def test_plan_rejects_duplicate_action_id():
    plan = _good_plan()
    plan["actions"][1]["action_id"] = "A1"
    ok, rej = validate_plan_or_reject(plan)
    assert ok is None
    assert "PLAN_ACTION_ID_NOT_UNIQUE" in rej["failure_codes"]


def test_approval_fails_when_action_id_missing():
    plan = _good_plan()
    ok_plan, rej = validate_plan_or_reject(plan)
    assert ok_plan is not None and rej == {}

    approval = {
        "schema_version": "ApprovalRecordSchema:1",
        "approval_id": _fake_id("r"),
        "created_utc": "2026-01-31T00:00:01Z",
        "plan_id": plan["plan_id"],
        "plan_hash": plan["plan_hash"],
        "evidence_snapshot_id": plan["evidence_snapshot_id"],
        "policy_snapshot_id": plan["policy_snapshot_id"],
        "evidence_ids": [_fake_id("f")],
        "approver_identity": "human:operator",
        "approval_intent": "Approve action A9 in plan",
        "approval_scope": {
            "identity_scope_id": plan["identity_scope_id"],
            "action_ids": ["A9"]
        },
        "validity": {
            "valid": True,
            "invalidation_reasons": []
        }
    }

    ok_app, rej2 = validate_approval_or_reject(approval, plan=ok_plan)
    assert ok_app is None
    assert "APPROVAL_ACTION_ID_MISSING" in rej2["failure_codes"]


def test_approval_targets_must_match_union_of_approved_action_targets():
    plan = _good_plan()
    ok_plan, rej = validate_plan_or_reject(plan)
    assert ok_plan is not None and rej == {}

    # Approve only A1, but provide evidence_ids for A1 + A2 => mismatch
    approval = {
        "schema_version": "ApprovalRecordSchema:1",
        "approval_id": _fake_id("r"),
        "created_utc": "2026-01-31T00:00:01Z",
        "plan_id": plan["plan_id"],
        "plan_hash": plan["plan_hash"],
        "evidence_snapshot_id": plan["evidence_snapshot_id"],
        "policy_snapshot_id": plan["policy_snapshot_id"],
        "evidence_ids": [_fake_id("f"), _fake_id("g")],
        "approver_identity": "human:operator",
        "approval_intent": "Approve action A1 only",
        "approval_scope": {
            "identity_scope_id": plan["identity_scope_id"],
            "action_ids": ["A1"]
        },
        "validity": {
            "valid": True,
            "invalidation_reasons": []
        }
    }

    ok_app, rej2 = validate_approval_or_reject(approval, plan=ok_plan)
    assert ok_app is None
    assert "APPROVAL_TARGETS_MISMATCH" in rej2["failure_codes"]


def test_approval_validates_for_subset_action_ids_with_exact_targets():
    plan = _good_plan()
    ok_plan, rej = validate_plan_or_reject(plan)
    assert ok_plan is not None and rej == {}

    approval = {
        "schema_version": "ApprovalRecordSchema:1",
        "approval_id": _fake_id("r"),
        "created_utc": "2026-01-31T00:00:01Z",
        "plan_id": plan["plan_id"],
        "plan_hash": plan["plan_hash"],
        "evidence_snapshot_id": plan["evidence_snapshot_id"],
        "policy_snapshot_id": plan["policy_snapshot_id"],
        "evidence_ids": [_fake_id("f")],
        "approver_identity": "human:operator",
        "approval_intent": "Approve action A1 only",
        "approval_scope": {
            "identity_scope_id": plan["identity_scope_id"],
            "action_ids": ["A1"]
        },
        "validity": {
            "valid": True,
            "invalidation_reasons": []
        }
    }

    ok_app, rej2 = validate_approval_or_reject(approval, plan=ok_plan)
    assert ok_app is not None
    assert rej2 == {}
