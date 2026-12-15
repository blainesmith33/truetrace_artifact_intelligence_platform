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
    # Human-readable timestamp for artifacts. MUST NOT affect deterministic IDs.
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def _finalize_artifact(obj: Dict[str, Any]) -> Dict[str, Any]:
    """
    Determinism rule:
    - artifact_id must be a pure function of deterministic fields.
    - created_utc must not influence artifact_id.

    Therefore:
    1) compute artifact_id without created_utc
    2) then add created_utc
    3) validate the final object
    """
    if "artifact_id" in obj:
        raise ValueError(
            "artifact builder attempted to finalize an object that already has artifact_id"
        )

    # Compute deterministic ID before any wall-clock fields are added.
    obj["artifact_id"] = safety_artifact_id(obj)

    # Add wall-clock metadata after ID computation.
    obj["created_utc"] = _now_utc()

    validate_safety_artifact(obj)
    return obj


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
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "inputs": inputs,
        "would_happen": would_happen,
        # Order-insensitive list => normalize for determinism.
        "would_not_happen": sorted(list(would_not_happen)),
        "cannot_happen": cannot_happen,
        "stop_state": stop_state,
        "approval_request_allowed": approval_request_allowed,
    }

    if toolchain_manifest_id:
        obj["toolchain_manifest_id"] = toolchain_manifest_id
    if explanation:
        obj["explanation"] = explanation

    return _finalize_artifact(obj)


def build_approval_request(
    *,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    plan_ids: List[str],
    dry_run_report: Dict[str, Any],
    toolchain_manifest_id: Optional[str] = None,
    explanation: Optional[str] = None,
) -> Dict[str, Any]:
    # Normalize to ensure determinism and stable scope-lock computation.
    plan_ids_norm = sorted(list(plan_ids))

    scope_lock = {
        "actions_digest": compute_actions_digest(
            plan_ids=plan_ids_norm,
            dry_run_report=dry_run_report,
        ),
        "non_actions_digest": compute_non_actions_digest(
            dry_run_report=dry_run_report,
        ),
    }

    obj: Dict[str, Any] = {
        "schema_version": "SafetyApprovalRequestSchema:1",
        "artifact_type": "ApprovalRequest",
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "plan_ids": plan_ids_norm,
        "dry_run_report_id": dry_run_report["artifact_id"],
        "stop_state": "BLOCKED_HUMAN",
        "scope_lock": scope_lock,
    }

    if toolchain_manifest_id:
        obj["toolchain_manifest_id"] = toolchain_manifest_id
    if explanation:
        obj["explanation"] = explanation

    return _finalize_artifact(obj)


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
    # Normalize plan_ids for determinism (order-insensitive).
    plan_ids_norm = sorted(list(plan_ids))

    obj: Dict[str, Any] = {
        "schema_version": "SafetyApprovalRecordSchema:1",
        "artifact_type": "ApprovalRecord",
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "approval_request_id": approval_request_id,
        "plan_ids": plan_ids_norm,
        "decision": decision,
        "human_identity": human_identity,
        "stop_state": stop_state,
    }

    if toolchain_manifest_id:
        obj["toolchain_manifest_id"] = toolchain_manifest_id
    if notes:
        obj["notes"] = notes

    return _finalize_artifact(obj)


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
    """
    Build a StopArtifact.

    IMPORTANT:
    - SafetyStopArtifactSchema:1 does NOT allow 'notes' (additionalProperties=false).
    - We accept 'notes' for backward compatibility with callers, but we MUST NOT
      serialize it onto the StopArtifact object.
    """
    _ = notes  # intentionally discarded (schema forbids it)

    obj: Dict[str, Any] = {
        "schema_version": "SafetyStopArtifactSchema:1",
        "artifact_type": "StopArtifact",
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "stop_state": stop_state,
        # Order-insensitive lists => normalize for determinism.
        "reasons": sorted(list(reasons)),
        "blocking_object_ids": sorted(list(blocking_object_ids)),
    }

    if toolchain_manifest_id:
        obj["toolchain_manifest_id"] = toolchain_manifest_id

    return _finalize_artifact(obj)
