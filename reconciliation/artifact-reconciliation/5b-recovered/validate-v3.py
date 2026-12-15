from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, Tuple, Optional, List, Set
import json
import jsonschema

from aletheia_forensis.safety.rejection import build_rejection_record


_STOP_STATES = {
    "RESOLVED",
    "UNKNOWN",
    "UNKNOWN_PENDING",
    "BLOCKED_HUMAN",
    "CONFLICT",
    "HALT_CONFLICT",
    "HALT_STRUCTURAL",
}


def _schemas_dir() -> Path:
    return Path(__file__).with_suffix("").parent / "schemas"


def _load_schema(filename: str) -> Dict[str, Any]:
    p = _schemas_dir() / filename
    return json.loads(p.read_text(encoding="utf-8"))


_PLAN_SCHEMA = _load_schema("PlanSchema_2.json")
_APPROVAL_SCHEMA = _load_schema("ApprovalRecordSchema_1.json")


def _ensure_stop_state(obj: Dict[str, Any], path: str = "$.stop_state") -> Optional[str]:
    ss = obj.get("stop_state")
    if ss not in _STOP_STATES:
        return f"STOP_STATE_INVALID at {path}: {ss!r}"
    return None


def _validate_schema_version_exact(obj: Dict[str, Any], expected: str) -> Optional[str]:
    got = obj.get("schema_version")
    if got != expected:
        return f"UNSUPPORTED_SCHEMA_VERSION: expected {expected!r}, got {got!r}"
    return None


def _plan_action_ids(plan: Dict[str, Any]) -> List[str]:
    actions = plan.get("actions")
    if not isinstance(actions, list):
        return []
    ids: List[str] = []
    for a in actions:
        if isinstance(a, dict) and isinstance(a.get("action_id"), str):
            ids.append(a["action_id"])
    return ids


def _action_targets_by_id(plan: Dict[str, Any]) -> Dict[str, Set[str]]:
    out: Dict[str, Set[str]] = {}
    for a in plan.get("actions", []):
        if not isinstance(a, dict):
            continue
        aid = a.get("action_id")
        tids = a.get("target_evidence_ids")
        if isinstance(aid, str) and isinstance(tids, list):
            out[aid] = {t for t in tids if isinstance(t, str)}
    return out


def validate_plan_or_reject(plan: Dict[str, Any]) -> Tuple[Optional[Dict[str, Any]], Dict[str, Any]]:
    failure_codes: List[str] = []
    summary_parts: List[str] = []

    # Basic schema/version/stop-state
    v = _validate_schema_version_exact(plan, "PlanSchema:2")
    if v:
        failure_codes.append("PLAN_SCHEMA_VERSION_INVALID")
        summary_parts.append(v)

    ss_err = _ensure_stop_state(plan)
    if ss_err:
        failure_codes.append("PLAN_STOP_STATE_INVALID")
        summary_parts.append(ss_err)

    try:
        jsonschema.validate(instance=plan, schema=_PLAN_SCHEMA)
    except jsonschema.ValidationError as e:
        failure_codes.append("PLAN_SCHEMA_INVALID")
        summary_parts.append(e.message)

    # plan_id must equal plan_hash (stable identifier semantics)
    if isinstance(plan.get("plan_id"), str) and isinstance(plan.get("plan_hash"), str):
        if plan["plan_id"] != plan["plan_hash"]:
            failure_codes.append("PLAN_ID_HASH_MISMATCH")
            summary_parts.append("plan_id must equal plan_hash")
    else:
        failure_codes.append("PLAN_MISSING_ID_OR_HASH")
        summary_parts.append("plan_id and plan_hash are required")

    # action_id uniqueness (locked amendment)
    aids = _plan_action_ids(plan)
    if len(aids) != len(set(aids)):
        failure_codes.append("PLAN_ACTION_ID_NOT_UNIQUE")
        summary_parts.append("action_id must be unique within Plan.actions[]")

    # determinism envelope completeness already required by schema; add a structural guard
    env = plan.get("determinism_envelope")
    if not isinstance(env, dict):
        failure_codes.append("DETERMINISM_ENVELOPE_MISSING")
        summary_parts.append("determinism_envelope missing")
    else:
        if not isinstance(env.get("extractors"), list) or len(env.get("extractors")) < 1:
            failure_codes.append("DETERMINISM_INPUTS_MISSING")
            summary_parts.append("determinism_envelope.extractors must be non-empty")
        if not isinstance(env.get("referenced_artifact_schemas"), list) or len(env.get("referenced_artifact_schemas")) < 1:
            failure_codes.append("DETERMINISM_INPUTS_MISSING")
            summary_parts.append("determinism_envelope.referenced_artifact_schemas must be non-empty")

    if failure_codes:
        rr = build_rejection_record(
            rejection_id="blake3:" + ("0" * 64),
            created_utc=plan.get("created_utc") or "1970-01-01T00:00:00Z",
            rejection_stage="PLAN_VALIDATION",
            stop_state=plan.get("stop_state") or "HALT_STRUCTURAL",
            failure_codes=failure_codes,
            failure_summary="; ".join(summary_parts) or "Plan validation failed",
            plan_id=plan.get("plan_id"),
            plan_hash=plan.get("plan_hash"),
            evidence_snapshot_id=plan.get("evidence_snapshot_id"),
            policy_snapshot_id=plan.get("policy_snapshot_id"),
            identity_scope_id=plan.get("identity_scope_id"),
            authoritative_refs={
                "evidence_ids": [],
                "evidence_gap_ids": [],
                "identity_object_ids": plan.get("referenced_artifacts", {}).get("identity_object_ids", []) if isinstance(plan.get("referenced_artifacts"), dict) else [],
                "quality_object_ids": plan.get("referenced_artifacts", {}).get("quality_object_ids", []) if isinstance(plan.get("referenced_artifacts"), dict) else [],
                "duplicate_object_ids": plan.get("referenced_artifacts", {}).get("duplicate_object_ids", []) if isinstance(plan.get("referenced_artifacts"), dict) else [],
                "other_authoritative_ids": plan.get("referenced_artifacts", {}).get("other_authoritative_ids", []) if isinstance(plan.get("referenced_artifacts"), dict) else []
            },
            determinism_envelope_refs={
                "schema_versions": [plan.get("schema_version")] if isinstance(plan.get("schema_version"), str) else [],
                "extractor_hashes": [],
                "model_hashes": [],
                "advisory_retrieval_set_id": None
            },
        )
        return None, rr

    return plan, {}


def validate_approval_or_reject(
    approval: Dict[str, Any],
    *,
    plan: Dict[str, Any],
) -> Tuple[Optional[Dict[str, Any]], Dict[str, Any]]:
    failure_codes: List[str] = []
    summary_parts: List[str] = []

    # Approval schema/version
    v = _validate_schema_version_exact(approval, "ApprovalRecordSchema:1")
    if v:
        failure_codes.append("APPROVAL_SCHEMA_VERSION_INVALID")
        summary_parts.append(v)

    try:
        jsonschema.validate(instance=approval, schema=_APPROVAL_SCHEMA)
    except jsonschema.ValidationError as e:
        failure_codes.append("APPROVAL_SCHEMA_INVALID")
        summary_parts.append(e.message)

    # Plan must be validated PlanSchema:2
    if not isinstance(plan, dict) or plan.get("schema_version") != "PlanSchema:2":
        failure_codes.append("PLAN_REFERENCE_INVALID")
        summary_parts.append("approval requires a valid PlanSchema:2")
    else:
        # Plan approvability: only RESOLVED eligible
        if plan.get("stop_state") != "RESOLVED":
            failure_codes.append("PLAN_NOT_APPROVABLE")
            summary_parts.append("plan.stop_state must be RESOLVED for approval")

        # Plan binding
        if approval.get("plan_id") != plan.get("plan_id"):
            failure_codes.append("PLAN_ID_MISMATCH")
            summary_parts.append("approval.plan_id does not match plan.plan_id")
        if approval.get("plan_hash") != plan.get("plan_hash"):
            failure_codes.append("PLAN_HASH_MISMATCH")
            summary_parts.append("approval.plan_hash does not match plan.plan_hash")

        # Snapshot binding
        if approval.get("evidence_snapshot_id") != plan.get("evidence_snapshot_id"):
            failure_codes.append("EVIDENCE_SNAPSHOT_MISMATCH")
            summary_parts.append("approval.evidence_snapshot_id does not match plan")
        if approval.get("policy_snapshot_id") != plan.get("policy_snapshot_id"):
            failure_codes.append("POLICY_SNAPSHOT_MISMATCH")
            summary_parts.append("approval.policy_snapshot_id does not match plan")

        # Identity scope binding
        scope = approval.get("approval_scope") if isinstance(approval.get("approval_scope"), dict) else {}
        if scope.get("identity_scope_id") != plan.get("identity_scope_id"):
            failure_codes.append("IDENTITY_SCOPE_MISMATCH")
            summary_parts.append("approval_scope.identity_scope_id does not match plan.identity_scope_id")

        # Action-id existence + target binding
        action_ids = scope.get("action_ids") if isinstance(scope.get("action_ids"), list) else []
        plan_action_ids = set(_plan_action_ids(plan))
        missing = [a for a in action_ids if isinstance(a, str) and a not in plan_action_ids]
        if missing:
            failure_codes.append("APPROVAL_ACTION_ID_MISSING")
            summary_parts.append(f"unknown action_id(s): {missing!r}")

        # Exact target binding: approval.evidence_ids must equal union of targets of approved actions
        targets_by_id = _action_targets_by_id(plan)
        approved_targets: Set[str] = set()
        for aid in action_ids:
            if isinstance(aid, str) and aid in targets_by_id:
                approved_targets |= targets_by_id[aid]

        evidence_ids = approval.get("evidence_ids") if isinstance(approval.get("evidence_ids"), list) else []
        approval_targets = {e for e in evidence_ids if isinstance(e, str)}

        if approved_targets and approval_targets != approved_targets:
            failure_codes.append("APPROVAL_TARGETS_MISMATCH")
            summary_parts.append("approval.evidence_ids does not exactly match approved action targets")

        # Validity structure must block execution if invalid
        validity = approval.get("validity") if isinstance(approval.get("validity"), dict) else {}
        if validity.get("valid") is False:
            failure_codes.append("APPROVAL_MARKED_INVALID")
            summary_parts.append("approval.validity.valid is false")

    if failure_codes:
        rr = build_rejection_record(
            rejection_id=approval.get("approval_id") or ("blake3:" + ("0" * 64)),
            created_utc=approval.get("created_utc") or "1970-01-01T00:00:00Z",
            rejection_stage="APPROVAL_VALIDATION",
            stop_state="HALT_STRUCTURAL",
            failure_codes=failure_codes,
            failure_summary="; ".join(summary_parts) or "Approval validation failed",
            plan_id=approval.get("plan_id"),
            plan_hash=approval.get("plan_hash"),
            evidence_snapshot_id=approval.get("evidence_snapshot_id"),
            policy_snapshot_id=approval.get("policy_snapshot_id"),
            identity_scope_id=(approval.get("approval_scope") or {}).get("identity_scope_id") if isinstance(approval.get("approval_scope"), dict) else None,
            authoritative_refs={
                "evidence_ids": approval.get("evidence_ids", []) if isinstance(approval.get("evidence_ids"), list) else [],
                "evidence_gap_ids": [],
                "identity_object_ids": [],
                "quality_object_ids": [],
                "duplicate_object_ids": [],
                "other_authoritative_ids": []
            },
            determinism_envelope_refs={
                "schema_versions": [approval.get("schema_version")] if isinstance(approval.get("schema_version"), str) else [],
                "extractor_hashes": [],
                "model_hashes": [],
                "advisory_retrieval_set_id": None
            },
        )
        return None, rr

    return approval, {}
