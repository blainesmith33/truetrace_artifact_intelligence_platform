from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, Tuple, Optional, List
import json

import jsonschema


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
_APPROVAL_SCHEMA = _load_schema("ApprovalRecordSchema_2.json")
_REJECTION_SCHEMA = _load_schema("RejectionRecordSchema_2.json")


def _mk_rejection(
    *,
    plan_ref_kind: str,
    plan_ref_value: str,
    policy_snapshot_id: str,
    evidence_snapshot_id: str,
    stop_state: str,
    reasons: List[Dict[str, Any]],
) -> Dict[str, Any]:
    rej = {
        "schema_version": "RejectionRecordSchema:2",
        "plan_ref": {"ref_kind": plan_ref_kind, "ref_value": plan_ref_value},
        "policy_snapshot_id": policy_snapshot_id,
        "evidence_snapshot_id": evidence_snapshot_id,
        "stop_state": stop_state,
        "reasons": reasons,
    }
    jsonschema.validate(instance=rej, schema=_REJECTION_SCHEMA)
    return rej


def _ensure_stop_state(obj: Dict[str, Any], path: str = "$.stop_state") -> Optional[Dict[str, Any]]:
    ss = obj.get("stop_state")
    if ss not in _STOP_STATES:
        return {"code": "STOP_STATE_INVALID", "path": path, "detail": f"invalid stop_state: {ss!r}"}
    return None


def _validate_schema_version_exact(obj: Dict[str, Any], expected: str, path: str) -> Optional[Dict[str, Any]]:
    got = obj.get("schema_version")
    if got != expected:
        return {"code": "UNSUPPORTED_SCHEMA_VERSION", "path": path, "detail": f"expected {expected!r}, got {got!r}"}
    return None


def validate_plan_or_reject(plan: Dict[str, Any]) -> Tuple[Optional[Dict[str, Any]], Dict[str, Any]]:
    """
    Returns (validated_plan, rejection_record).
    On success: rejection_record is {}.
    On failure: validated_plan is None and rejection_record is a valid RejectionRecordSchema:2.
    """
    plan_id = plan.get("plan_id")
    plan_hash = plan.get("plan_hash")

    if isinstance(plan_id, str):
        plan_ref_kind = "plan_id"
        plan_ref_value = plan_id
    elif isinstance(plan_hash, str):
        plan_ref_kind = "plan_hash"
        plan_ref_value = plan_hash
    else:
        plan_ref_kind = "unhashed_candidate"
        plan_ref_value = "unhashed_candidate"

    # Deterministic fallback values for rejection if missing (HALT_STRUCTURAL)
    policy_snapshot_id = plan.get("policy_snapshot_id") or "blake3:" + ("0" * 64)
    evidence_snapshot_id = plan.get("evidence_snapshot_id") or "blake3:" + ("0" * 64)
    stop_state = plan.get("stop_state") or "HALT_STRUCTURAL"

    reasons: List[Dict[str, Any]] = []

    r = _validate_schema_version_exact(plan, "PlanSchema:2", "$.schema_version")
    if r:
        reasons.append(r)

    ssr = _ensure_stop_state(plan)
    if ssr:
        reasons.append(ssr)

    # Primary structural validation
    try:
        jsonschema.validate(instance=plan, schema=_PLAN_SCHEMA)
    except jsonschema.ValidationError as e:
        reasons.append({"code": "SCHEMA_INVALID", "path": "$", "detail": e.message})

    # Invariant: plan_id must match plan_hash semantics.
    # Implementation: enforce plan_id == plan_hash (stable identifier equals canonical plan hash).
    if isinstance(plan_id, str) and isinstance(plan_hash, str) and plan_id != plan_hash:
        reasons.append({"code": "PLAN_ID_HASH_MISMATCH", "path": "$", "detail": "plan_id must equal plan_hash"})

    # Invariant: determinism envelope completeness (schema enforces required fields,
    # but we hard-check for empty lists / missing elements too).
    env = plan.get("determinism_envelope") if isinstance(plan.get("determinism_envelope"), dict) else None
    if not env:
        reasons.append({"code": "DETERMINISM_ENVELOPE_MISSING", "path": "$.determinism_envelope"})
    else:
        extractors = env.get("extractors")
        ras = env.get("referenced_artifact_schemas")
        if not isinstance(extractors, list) or len(extractors) < 1:
            reasons.append({"code": "DETERMINISM_INPUTS_INVALID", "path": "$.determinism_envelope.extractors"})
        if not isinstance(ras, list) or len(ras) < 1:
            reasons.append({"code": "DETERMINISM_INPUTS_INVALID", "path": "$.determinism_envelope.referenced_artifact_schemas"})

    # Invariant: actions[] non-empty is enforced by schema; additionally enforce reversibility semantics explicitly.
    actions = plan.get("actions")
    if isinstance(actions, list):
        for idx, a in enumerate(actions):
            if not isinstance(a, dict):
                reasons.append({"code": "SCHEMA_INVALID", "path": f"$.actions[{idx}]", "detail": "action must be object"})
                continue
            rev = a.get("reversible")
            if rev is True and "rollback_plan" not in a:
                reasons.append({"code": "ACTION_REVERSIBILITY_INVALID", "path": f"$.actions[{idx}].rollback_plan"})
            if rev is False:
                if a.get("irreversible_flag") is not True:
                    reasons.append({"code": "ACTION_REVERSIBILITY_INVALID", "path": f"$.actions[{idx}].irreversible_flag"})

    # Invariant: authoritative-only inputs.
    # We enforce by rejecting if clearly non-authoritative “authority claims” appear in authoritative sections.
    # Allowed: plan.descriptive with authority marker.
    if "descriptive" in plan:
        d = plan.get("descriptive")
        if not (isinstance(d, dict) and d.get("authority") == "descriptive_non_authoritative"):
            reasons.append({"code": "AUTHORITATIVE_INPUT_VIOLATION", "path": "$.descriptive", "detail": "descriptive must be explicitly non-authoritative"})

    if reasons:
        rejection = _mk_rejection(
            plan_ref_kind=plan_ref_kind,
            plan_ref_value=str(plan_ref_value),
            policy_snapshot_id=str(policy_snapshot_id),
            evidence_snapshot_id=str(evidence_snapshot_id),
            stop_state=str(stop_state),
            reasons=reasons,
        )
        return None, rejection

    return plan, {}


def validate_approval_or_reject(
    approval: Dict[str, Any],
    *,
    plan: Dict[str, Any],
) -> Tuple[Optional[Dict[str, Any]], Dict[str, Any]]:
    """
    ApprovalRecord can only reference a valid Plan AND plan.stop_state must be RESOLVED.
    Returns (validated_approval, rejection_record).
    """
    reasons: List[Dict[str, Any]] = []

    # Plan must be a validated PlanSchema:2
    if not isinstance(plan, dict) or plan.get("schema_version") != "PlanSchema:2":
        rej = _mk_rejection(
            plan_ref_kind="unhashed_candidate",
            plan_ref_value="invalid_plan_reference",
            policy_snapshot_id=approval.get("policy_snapshot_id") or "blake3:" + ("0" * 64),
            evidence_snapshot_id=approval.get("evidence_snapshot_id") or "blake3:" + ("0" * 64),
            stop_state="HALT_STRUCTURAL",
            reasons=[{"code": "PLAN_REFERENCE_INVALID", "path": "$", "detail": "approval requires a valid PlanSchema:2"}],
        )
        return None, rej

    # Schema/version validation
    r = _validate_schema_version_exact(approval, "ApprovalRecordSchema:2", "$.schema_version")
    if r:
        reasons.append(r)

    try:
        jsonschema.validate(instance=approval, schema=_APPROVAL_SCHEMA)
    except jsonschema.ValidationError as e:
        reasons.append({"code": "SCHEMA_INVALID", "path": "$", "detail": e.message})

    # Stop-state gating: only RESOLVED plans are eligible for approval
    if plan.get("stop_state") != "RESOLVED":
        reasons.append({"code": "PLAN_NOT_APPROVABLE", "path": "$.stop_state", "detail": "plan.stop_state must be RESOLVED for approval"})

    # Binding enforcement: approval must match plan_id/plan_hash + snapshot bindings
    if approval.get("plan_id") != plan.get("plan_id"):
        reasons.append({"code": "PLAN_REFERENCE_INVALID", "path": "$.plan_id", "detail": "does not match plan.plan_id"})
    if approval.get("plan_hash") != plan.get("plan_hash"):
        reasons.append({"code": "PLAN_REFERENCE_INVALID", "path": "$.plan_hash", "detail": "does not match plan.plan_hash"})

    if approval.get("policy_snapshot_id") != plan.get("policy_snapshot_id"):
        reasons.append({"code": "SNAPSHOT_MISMATCH", "path": "$.policy_snapshot_id", "detail": "does not match plan"})
    if approval.get("evidence_snapshot_id") != plan.get("evidence_snapshot_id"):
        reasons.append({"code": "SNAPSHOT_MISMATCH", "path": "$.evidence_snapshot_id", "detail": "does not match plan"})

    if reasons:
        rej = _mk_rejection(
            plan_ref_kind="plan_id",
            plan_ref_value=str(plan.get("plan_id")),
            policy_snapshot_id=str(plan.get("policy_snapshot_id")),
            evidence_snapshot_id=str(plan.get("evidence_snapshot_id")),
            stop_state="HALT_STRUCTURAL",
            reasons=reasons,
        )
        return None, rej

    return approval, {}
