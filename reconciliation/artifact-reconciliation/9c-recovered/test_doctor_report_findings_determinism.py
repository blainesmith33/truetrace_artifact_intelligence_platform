from __future__ import annotations

import json
from pathlib import Path

from aletheia_forensis.operator.build import build_doctor_report
from aletheia_forensis.operator.validate import validate_doctor_report_dict
from aletheia_forensis.runners.operator_reports import persist_doctor_report


def _base_report() -> dict:
    return {
        "schema_id": "https://aletheia-forensis/schemas/operator/DoctorReportSchema_1.json",
        "schema_version": "1.0",
        "doctor_report_id": "dr_placeholder",
        "evidence_snapshot_id": "evsnap_1",
        "policy_snapshot_id": "polsnap_1",
        "toolchain_manifest_id": "toolchain_dev_movies_test_v1",
        "operator_scope": {
            "schema_id": "https://aletheia-forensis/schemas/operator/OperatorScopeSchema_1.json",
            "schema_version": "1.0",
            "identity_scope_ids": ["id2", "id1"],
            "allowed_issue_types": ["DUPLICATE", "MISLABEL"],
        },
        "inputs": [
            {"artifact_id": "a2", "schema_key": "quality_object", "authoritative": True},
            {"artifact_id": "a1", "schema_key": "duplicate_cluster", "authoritative": True},
        ],
        "findings": [
            {
                "finding_code": "DUPLICATE_CONTENT",
                "severity": "ACTIONABLE",
                "stop_state": "BLOCKED_HUMAN",
                "authoritative_refs": ["r2", "r1"],
                "recommended_action": "REVIEW_DUPLICATES",
                "explanation": "explanation text (ignored by id surface)",
            }
        ],
        "determinism": {
            "input_artifact_ids": ["a2", "a1"],
            "model_hash": None,
            "advisory_retrieval_set_id": None,
        },
        "created_at": "2026-02-02T00:00:00Z",
    }


def test_persist_doctor_report_round_trip(tmp_path: Path) -> None:
    evidence_root = tmp_path / "evidence_store"

    built = build_doctor_report(_base_report())
    validate_doctor_report_dict(built)

    out_path = persist_doctor_report(evidence_store_root=evidence_root, report=built)

    assert out_path.exists()
    assert out_path.name == f"{built['doctor_report_id']}.json"
    assert out_path.parent.name == "operator_reports"

    loaded = json.loads(out_path.read_text(encoding="utf-8"))
    validate_doctor_report_dict(loaded)
    assert loaded["doctor_report_id"] == built["doctor_report_id"]


def test_doctor_report_multiple_findings_persist_and_id_changes(tmp_path: Path) -> None:
    """
    Hardening invariant:
    - DoctorReports may contain >1 findings (e.g., DUPLICATE_CONTENT + POSSIBLE_SAME_RUNTIME).
    - Such reports must validate and persist.
    - The deterministic doctor_report_id surface MUST change when findings change.
    """
    evidence_root = tmp_path / "evidence_store"

    base = _base_report()
    built_1 = build_doctor_report(base)
    validate_doctor_report_dict(built_1)
    assert len(built_1["findings"]) == 1

    # Add a second finding (no ffprobe or real files; pure data-level invariant).
    multi = _base_report()
    multi["findings"] = list(multi["findings"]) + [
        {
            "finding_code": "POSSIBLE_SAME_RUNTIME",
            "severity": "WARNING",
            "stop_state": "UNKNOWN_PENDING",
            "authoritative_refs": ["r4", "r3"],
            "recommended_action": "RUN_IDENTITY_AND_QUALITY_PIPELINE",
            "explanation": "second finding (ignored by id surface)",
        }
    ]

    built_2 = build_doctor_report(multi)
    validate_doctor_report_dict(built_2)
    assert len(built_2["findings"]) == 2

    codes = {f["finding_code"] for f in built_2["findings"]}
    assert "DUPLICATE_CONTENT" in codes
    assert "POSSIBLE_SAME_RUNTIME" in codes

    # Deterministic ID surface must reflect the change in findings content.
    assert built_2["doctor_report_id"] != built_1["doctor_report_id"]

    out_path = persist_doctor_report(evidence_store_root=evidence_root, report=built_2)
    assert out_path.exists()

    loaded = json.loads(out_path.read_text(encoding="utf-8"))
    validate_doctor_report_dict(loaded)
    assert loaded["doctor_report_id"] == built_2["doctor_report_id"]
    assert len(loaded["findings"]) == 2
