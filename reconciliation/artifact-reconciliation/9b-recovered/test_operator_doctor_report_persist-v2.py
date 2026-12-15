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
            "identity_scope_ids": ["identity_scope_1"],
            "allowed_issue_types": ["DUPLICATE"],
        },
        "inputs": [
            {"artifact_id": "evsnap_1", "schema_key": "evidence_snapshot", "authoritative": True},
        ],
        "findings": [
            {
                "finding_code": "NO_DUPLICATES_DETECTED",
                "severity": "INFO",
                "stop_state": "RESOLVED",
                "authoritative_refs": ["evsnap_1"],
                "explanation": "explanation text",
            }
        ],
        "determinism": {
            "input_artifact_ids": ["evsnap_1"],
            "model_hash": None,
            "advisory_retrieval_set_id": None,
        },
    }


def test_persist_doctor_report_round_trip(tmp_path: Path) -> None:
    evidence_root = tmp_path / "evidence_store"

    built = build_doctor_report(_base_report())
    validate_doctor_report_dict(built)

    out_path = persist_doctor_report(evidence_store_root=evidence_root, report=built)
    assert out_path.exists()

    loaded = json.loads(out_path.read_text(encoding="utf-8"))
    validate_doctor_report_dict(loaded)
    assert loaded["doctor_report_id"] == built["doctor_report_id"]
