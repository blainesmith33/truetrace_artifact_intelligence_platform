from __future__ import annotations

from pathlib import Path

from aletheia_forensis.dupe_mislabel.correction_plan import build_correction_plan, PlanItemInput
from aletheia_forensis.runners.correction_dry_run import build_safety_dry_run_report_from_correction_plan


def test_dry_run_report_from_correction_plan_smoke(tmp_path: Path) -> None:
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
            )
        ],
    )

    # Minimal FileLocationIndex-like dict matching schema: entries[] (not files{})
    fli = {
        "schema_version": "1.0",
        "object_type": "FileLocationIndex",
        "file_location_index_id": "blake3:" + "9" * 64,
        "evidence_snapshot_id": "blake3:" + "b" * 64,
        "policy_snapshot_id": "blake3:" + "a" * 64,
        "toolchain_manifest_id": "blake3:" + "c" * 64,
        "entries": [
            {
                "file_id": "blake3:" + "1" * 64,
                "relative_paths": ["Movies/A.mkv"],
            }
        ],
        "created_utc": "2026-01-01T00:00:00Z",
    }

    r = build_safety_dry_run_report_from_correction_plan(
        correction_plan=cp,
        file_location_index=fli,
        media_root=tmp_path,
        evidence_snapshot_id="blake3:" + "b" * 64,
        policy_snapshot_id="blake3:" + "a" * 64,
        toolchain_manifest_id="blake3:" + "c" * 64,
    )

    assert r["schema_version"] == "SafetyDryRunReportSchema:1"
    assert r["artifact_type"] == "DryRunReport"
    assert r["artifact_id"].startswith("blake3:")
    assert r["approval_request_allowed"] in (True, False)
    assert isinstance(r["would_happen"], list) and len(r["would_happen"]) >= 1
