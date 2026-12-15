from __future__ import annotations

from aletheia_forensis.dupe_mislabel.correction_plan import PlanItemInput, build_correction_plan
from aletheia_forensis.safety.from_correction_plan import build_safety_bundle_from_correction_plan


def test_build_safety_bundle_from_correction_plan() -> None:
    cp = build_correction_plan(
        policy_snapshot_id="blake3:" + "a" * 64,
        evidence_snapshot_ids=["blake3:" + "b" * 64],
        toolchain_manifest_id="blake3:" + "c" * 64,
        reversibility_statement="reversible",
        plan_items=[
            PlanItemInput(
                action_type="PROPOSE_RENAME",
                target_file_id="blake3:" + "1" * 64,
                proposed_name="X.mkv",
                evidence_ids=["blake3:" + "2" * 64],
            ),
            PlanItemInput(
                action_type="PROPOSE_MOVE",
                target_file_id="blake3:" + "3" * 64,
                proposed_path="Movies/Sorted",
                evidence_ids=["blake3:" + "4" * 64],
            ),
        ],
    )

    out = build_safety_bundle_from_correction_plan(
        correction_plan=cp,
        evidence_snapshot_id="blake3:" + "b" * 64,
        policy_snapshot_id="blake3:" + "a" * 64,
        toolchain_manifest_id="blake3:" + "c" * 64,
    )

    assert out.safety_plan["schema_version"] == "SafetyPlanSchema:1"
    assert out.dry_run_report["schema_version"] == "SafetyDryRunReportSchema:1"
    assert out.approval_request["schema_version"] == "SafetyApprovalRequestSchema:1"

    assert out.dry_run_report["stop_state"] == "BLOCKED_HUMAN"
    assert out.approval_request["stop_state"] == "BLOCKED_HUMAN"
    assert out.approval_request["dry_run_report_id"] == out.dry_run_report["artifact_id"]
