from __future__ import annotations

from typing import Any, Dict, List, Optional

from aletheia_forensis.operator.ids import build_doctor_report_id, build_operator_run_id
from aletheia_forensis.operator.validate import (
    validate_doctor_report_dict,
    validate_operator_run_dict,
    validate_operator_scope_dict,
)


def canonicalize_scope(scope: Dict[str, Any]) -> Dict[str, Any]:
    validate_operator_scope_dict(scope)
    return {
        "schema_id": scope["schema_id"],
        "schema_version": scope["schema_version"],
        "identity_scope_ids": sorted(scope["identity_scope_ids"]),
        "allowed_issue_types": sorted(scope["allowed_issue_types"]),
    }


def canonicalize_doctor_report_for_id(report: Dict[str, Any]) -> Dict[str, Any]:
    # validate full object first
    validate_doctor_report_dict(report)

    scope = canonicalize_scope(report["operator_scope"])

    inputs = sorted(
        [
            {
                "artifact_id": i["artifact_id"],
                "schema_key": i["schema_key"],
                "authoritative": True,
            }
            for i in report["inputs"]
        ],
        key=lambda x: (x["schema_key"], x["artifact_id"]),
    )

    def _canon_finding(f: Dict[str, Any]) -> Dict[str, Any]:
        out = {
            "finding_code": f["finding_code"],
            "severity": f["severity"],
            "stop_state": f["stop_state"],
            "authoritative_refs": sorted(f["authoritative_refs"]),
        }
        # recommended_action and explanation are NOT part of the hashed identity surface
        # because they are explanation/proposal surface only.
        return out

    findings = sorted(
        [_canon_finding(f) for f in report["findings"]],
        key=lambda x: (x["finding_code"], x["severity"], x["stop_state"], ",".join(x["authoritative_refs"])),
    )

    determinism = {
        "input_artifact_ids": sorted(report["determinism"]["input_artifact_ids"]),
        "model_hash": report["determinism"]["model_hash"],
        "advisory_retrieval_set_id": report["determinism"]["advisory_retrieval_set_id"],
    }

    return {
        "schema_id": report["schema_id"],
        "schema_version": report["schema_version"],
        "evidence_snapshot_id": report["evidence_snapshot_id"],
        "policy_snapshot_id": report["policy_snapshot_id"],
        "toolchain_manifest_id": report["toolchain_manifest_id"],
        "operator_scope": scope,
        "inputs": inputs,
        "findings": findings,
        "determinism": determinism,
    }


def build_doctor_report(report: Dict[str, Any]) -> Dict[str, Any]:
    canonical_for_id = canonicalize_doctor_report_for_id(report)
    report_id = build_doctor_report_id(canonical_for_id)

    out = dict(report)
    out["doctor_report_id"] = report_id

    validate_doctor_report_dict(out)
    return out


def canonicalize_operator_run_for_id(run: Dict[str, Any]) -> Dict[str, Any]:
    validate_operator_run_dict(run)

    scope = canonicalize_scope(run["operator_scope"])

    dr_ids = sorted(run["doctor_report_ids"])
    cp_ids = sorted(run["correction_plan_ids"])

    determinism = {
        "doctor_report_ids": sorted(run["determinism"]["doctor_report_ids"]),
        "correction_plan_ids": sorted(run["determinism"]["correction_plan_ids"]),
        "model_hash": run["determinism"]["model_hash"],
        "advisory_retrieval_set_id": run["determinism"]["advisory_retrieval_set_id"],
    }

    return {
        "schema_id": run["schema_id"],
        "schema_version": run["schema_version"],
        "evidence_snapshot_id": run["evidence_snapshot_id"],
        "policy_snapshot_id": run["policy_snapshot_id"],
        "toolchain_manifest_id": run["toolchain_manifest_id"],
        "operator_scope": scope,
        "doctor_report_ids": dr_ids,
        "correction_plan_ids": cp_ids,
        "operator_stop_state": run["operator_stop_state"],
        "determinism": determinism,
    }


def build_operator_run(run: Dict[str, Any]) -> Dict[str, Any]:
    canonical_for_id = canonicalize_operator_run_for_id(run)
    run_id = build_operator_run_id(canonical_for_id)

    out = dict(run)
    out["operator_run_id"] = run_id

    validate_operator_run_dict(out)
    return out
