from __future__ import annotations

import pytest

from aletheia_forensis.operator.validate import validate_doctor_report_dict
from aletheia_forensis.schema.validate import SchemaError


def _valid_min_report() -> dict:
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
            }
        ],
        "determinism": {
            "input_artifact_ids": ["evsnap_1"],
            "model_hash": None,
            "advisory_retrieval_set_id": None,
        },
    }


def test_doctor_report_schema_accepts_min_valid_object() -> None:
    report = _valid_min_report()
    validate_doctor_report_dict(report)


def test_doctor_report_schema_rejects_missing_required_field() -> None:
    report = _valid_min_report()
    report.pop("toolchain_manifest_id", None)

    with pytest.raises((SchemaError, ValueError)):
        validate_doctor_report_dict(report)


def test_doctor_report_schema_rejects_invalid_stop_state() -> None:
    report = _valid_min_report()
    report["findings"][0]["stop_state"] = "NOT_A_REAL_STATE"

    with pytest.raises((SchemaError, ValueError)):
        validate_doctor_report_dict(report)


def test_doctor_report_schema_rejects_non_authoritative_inputs() -> None:
    report = _valid_min_report()
    report["inputs"][0]["authoritative"] = False

    with pytest.raises((SchemaError, ValueError)):
        validate_doctor_report_dict(report)
