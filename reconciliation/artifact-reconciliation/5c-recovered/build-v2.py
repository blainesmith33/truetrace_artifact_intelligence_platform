from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

from aletheia_forensis.safety.ids import safety_artifact_id
from aletheia_forensis.safety.scope_lock import (
    compute_actions_digest,
    compute_non_actions_digest,
)
from aletheia_forensis.safety.validate import validate_safety_artifact


def _now_utc() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def build_dry_run_report(
    *,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    inputs: Dict[str, Any],
    would_happen: List[Dict[str, Any]],
    would_not_happen: List[str],
    cannot_happen: List[Dict[str, Any]],
    stop_state: str,
    approval_request_allowed: bool,
    toolchain_manifest_id: Optional[str] = None,
    explanation: Optional[str] = None,
) -> Dict[str, Any]:
    obj: Dict[str, Any] = {
        "schema_version": "SafetyDryRunReportSchema:1",
        "artifact_type": "DryRunReport",
        "created_utc": _now_utc(),
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "inputs": inputs,
        "would_happen": would_happen,
        "would_not_happen": would_not_happen,
        "cannot_happen": cannot_happen,
        "stop_state": stop_state,
        "approval_request_allowed": approval_request_allowed,
    }

    if toolchain_manifest_id:
        obj["toolchain_manifest_id"] = toolchain_manifest_id
    if explanation:
        obj["explanation"] = explanation

    obj["artifact_id"] = safety_artifact_id(obj)
    validate_safety_artifact(obj)
    return obj


def build_approval_request(
    *,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    plan_ids: List[str],
    dry_run_report: Dict[str, Any],
    toolchain_manifest_id: Optional[str] = None,
    explanation: Optional[str] = None,
) -> Dict[str, Any]:
    scope_lock = {
        "actions_digest": compute_actions_digest(
            plan_ids=plan_ids,
            dry_run_report=dry_run_report,
        ),
        "non_actions_digest": compute_non_actions_digest(
            dry_run_report=dry_run_report,
        ),
    }

    obj: Dict[str, Any] = {
        "schema_version": "SafetyApprovalRequestSchema:1",
        "artifact_type": "ApprovalRequest",
        "created_utc": _now_utc(),
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "plan_ids": list(plan_ids),
        "dry_run_report_id": dry_run_report["artifact_id"],
        "stop_state": "BLOCKED_HUMAN",
        "scope_lock": scope_lock,
    }

    if toolchain_manifest_id:
        obj["toolchain_manifest_id"] = toolchain_manifest_id
    if explanation:
        obj["explanation"] = explanation

    obj["artifact_id"] = safety_artifact_id(obj)
    validate_safety_artifact(obj)
    return obj


def build_approval_record(
    *,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    approval_request_id: str,
    plan_ids: List[str],
    decision: str,
    human_identity: str,
    stop_state: str,
    toolchain_manifest_id: Optional[str] = None,
    notes: Optional[str] = None,
) -> Dict[str, Any]:
    obj: Dict[str, Any] = {
        "schema_version": "SafetyApprovalRecordSchema:1",
        "artifact_type": "ApprovalRecord",
        "created_utc": _now_utc(),
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "approval_request_id": approval_request_id,
        "plan_ids": plan_ids,
        "decision": decision,
        "human_identity": human_identity,
        "stop_state": stop_state,
    }

    if toolchain_manifest_id:
        obj["toolchain_manifest_id"] = toolchain_manifest_id
    if notes:
        obj["notes"] = notes

    obj["artifact_id"] = safety_artifact_id(obj)
    validate_safety_artifact(obj)
    return obj


def build_stop_artifact(
    *,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    stop_state: str,
    reasons: List[str],
    blocking_object_ids: List[str],
    toolchain_manifest_id: Optional[str] = None,
    notes: Optional[str] = None,
) -> Dict[str, Any]:
    obj: Dict[str, Any] = {
        "schema_version": "SafetyStopArtifactSchema:1",
        "artifact_type": "StopArtifact",
        "created_utc": _now_utc(),
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "stop_state": stop_state,
        "reasons": reasons,
        "blocking_object_ids": blocking_object_ids,
    }

    if toolchain_manifest_id:
        obj["toolchain_manifest_id"] = toolchain_manifest_id
    if notes:
        obj["notes"] = notes

    obj["artifact_id"] = safety_artifact_id(obj)
    validate_safety_artifact(obj)
    return obj
