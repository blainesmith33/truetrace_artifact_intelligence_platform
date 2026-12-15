import pytest
from aletheia_forensis.safety.rejection import build_rejection_record


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def _base_refs():
    return {
        "evidence_ids": [],
        "evidence_gap_ids": [],
        "identity_object_ids": [],
        "quality_object_ids": [],
        "duplicate_object_ids": [],
        "other_authoritative_ids": [],
    }


def _base_det():
    return {
        "schema_versions": ["PlanSchema:1"],
        "extractor_hashes": [_fake_id("e")],
        "model_hashes": [],
        "advisory_retrieval_set_id": None,
    }


def test_rejection_requires_nonempty_failure_codes():
    with pytest.raises(ValueError):
        build_rejection_record(
            rejection_id=_fake_id("r"),
            created_utc="2026-01-31T00:00:00Z",
            rejection_stage="PLAN_VALIDATION",
            stop_state="HALT_STRUCTURAL",
            failure_codes=[],
            failure_summary="nope",
            plan_id=None,
            plan_hash=None,
            evidence_snapshot_id=None,
            policy_snapshot_id=None,
            identity_scope_id=None,
            authoritative_refs=_base_refs(),
            determinism_envelope_refs=_base_det(),
        )


def test_rejection_invalid_stage_hard_fails():
    with pytest.raises(ValueError):
        build_rejection_record(
            rejection_id=_fake_id("r"),
            created_utc="2026-01-31T00:00:00Z",
            rejection_stage="NOT_A_STAGE",
            stop_state="HALT_STRUCTURAL",
            failure_codes=["SCHEMA_INVALID"],
            failure_summary="bad stage",
            plan_id=None,
            plan_hash=None,
            evidence_snapshot_id=None,
            policy_snapshot_id=None,
            identity_scope_id=None,
            authoritative_refs=_base_refs(),
            determinism_envelope_refs=_base_det(),
        )


def test_determinism_missing_forces_halt_structural_and_code():
    det = {"schema_versions": ["X"]}  # missing required keys
    rr = build_rejection_record(
        rejection_id=_fake_id("r"),
        created_utc="2026-01-31T00:00:00Z",
        rejection_stage="PLAN_VALIDATION",
        stop_state="BLOCKED_HUMAN",  # should be overridden
        failure_codes=["SOME_FAILURE"],
        failure_summary="det missing",
        plan_id=None,
        plan_hash=None,
        evidence_snapshot_id=None,
        policy_snapshot_id=None,
        identity_scope_id=None,
        authoritative_refs=_base_refs(),
        determinism_envelope_refs=det,
    )
    assert rr["stop_state"] == "HALT_STRUCTURAL"
    assert "DETERMINISM_ENVELOPE_MISSING" in rr["failure_codes"]
