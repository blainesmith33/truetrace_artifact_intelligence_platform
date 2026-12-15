from __future__ import annotations

from dataclasses import dataclass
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


@dataclass(frozen=True)
class SafetyModelError(Exception):
    rejection: Dict[str, Any]


def _schemas_dir() -> Path:
    return Path(__file__).with_suffix("").parent / "schemas"


def _load_schema(filename: str) -> Dict[str, Any]:
    p = _schemas_dir() / filename
    return json.loads(p.read_text(encoding="utf-8"))


_PLAN_SCHEMA = _load_schema("PlanSchema_1.json")
_APPROVAL_SCHEMA = _load_schema("ApprovalRecordSchema_1.json")
_REJECTION_SCHEMA = _load_schema("RejectionRecordSchema_1.json")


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
        "schema_version": "RejectionRecordSchema:1",
        "plan_ref": {"ref_kind": plan_ref_kind, "ref_value": plan_ref_value},
        "policy_snapshot_id": policy_snapshot_id,
        "evidence_snapshot_id": evidence_snapshot_id,
        "stop_state": stop_state,
        "reasons": reasons,
    }
    # Ensure our own rejection object is valid (hard fail if we can't even reject deterministically)
    jsonschema.validate(instance=rej, schema=_REJECTION_SCHEMA)
    return rej


def reject_from_exception(
    *,
    exc: Exception,
    plan_ref_kind: str,
    plan_ref_value: str,
    policy_snapshot_id: str,
    evidence_snapshot_id: str,
    stop_state: str,
    code: str = "SCHEMA_INVALID",
    path: str = "$",
) -> Dict[str, Any]:
    detail = str(exc)
    return _mk_rejection(
        plan_ref_kind=plan_ref_kind,
        plan_ref_value=plan_ref_value,
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        stop_state=stop_state,
        reasons=[{"code": code, "path": path, "detail": detail}],
    )


def _ensure_stop_state(obj: Dict[str, Any], path: str = "$.stop_state") -> Optional[Dict[str, Any]]:
    ss = obj.get("stop_state")
    if ss not in _STOP_STATES:
        return {"code": "STOP_STATE_INVALID", "path": path, "detail": f"invalid stop_state: {ss!r}"}
    return None


def _validate_schema_version_exact(obj: Dict[str, Any], expected: str, path: str) -> Optional[Dict[str, Any]]:
    got = obj.get("schema_version")
    if got != expected:
        return {
            "code": "UNSUPPORTED_SCHEMA_VERSION",
            "path": path,
            "detail": f"expected {expected!r}, got {got!r}",
        }
    return None


def validate_plan_or_reject(plan: Dict[str, Any]) -> Tuple[Optional[Dict[str, Any]], Dict[str, Any]]:
    """
    Returns (validated_plan, rejection_record).
    On success: rejection_record is an empty dict {}.
    On failure: validated_plan is None and rejection_record is valid + non-empty.
    """
    # We must be able to emit a deterministic rejection even if plan is malformed.
    # For plan_ref_value, prefer plan_hash if present, else label as unhashed candidate.
    plan_hash = plan.get("plan_hash")
    plan_ref_kind = "plan_hash" if isinstance(plan_hash, str) else "unhashed_candidate"
    plan_ref_value = plan_hash if isinstance(plan_hash, str) else "unhashed_candidate"

    # We also need policy/evidence for rejection; if absent, deterministic hard-stop
    policy_snapshot_id = plan.get("policy_snapshot_id") or "blake3:" + ("0" * 64)
    evidence_snapshot_id = plan.get("evidence_snapshot_id") or "blake3:" + ("0" * 64)
    stop_state = plan.get("stop_state") or "HALT_STRUCTURAL"

    reasons: List[Dict[str, Any]] = []

    r = _validate_schema_version_exact(plan, "PlanSchema:1", "$.schema_version")
    if r:
        reasons.append(r)

    ssr = _ensure_stop_state(plan)
    if ssr:
        reasons.append(ssr)

    try:
        jsonschema.validate(instance=plan, schema=_PLAN_SCHEMA)
    except jsonschema.ValidationError as e:
        # Convert schema failure into structured reason(s)
        reasons.append({"code": "SCHEMA_INVALID", "path": "$", "detail": e.message})

    # Additional invariants beyond raw schema (still “required fields only”):
    # plan_hash_semantics.inputs must include the declared required inputs and be unique.
    sem = plan.get("plan_hash_semantics") if isinstance(plan.get("plan_hash_semantics"), dict) else None
    if sem:
        inputs = sem.get("inputs")
        if not isinstance(inputs, list) or len(inputs) < 1 or len(set(inputs)) != len(inputs):
            reasons.append({"code": "PLAN_HASH_SEMANTICS_INVALID", "path": "$.plan_hash_semantics.inputs"})
        else:
            allowed = {"schema_version", "policy_snapshot_id", "evidence_snapshot_id", "plan_payload"}
            if any(i not in allowed for i in inputs):
                reasons.append({"code": "PLAN_HASH_SEMANTICS_INVALID", "path": "$.plan_hash_semantics.inputs"})

    if reasons:
        rejection = _mk_rejection(
            plan_ref_kind=plan_ref_kind,
            plan_ref_value=plan_ref_value,
            policy_snapshot_id=policy_snapshot_id,
            evidence_snapshot_id=evidence_snapshot_id,
            stop_state=stop_state,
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
    ApprovalRecord can only reference a valid Plan.
    Returns (validated_approval, rejection_record).
    """
    # If caller violated ordering (plan not validated), force rejection deterministically.
    if not isinstance(plan, dict) or plan.get("schema_version") != "PlanSchema:1":
        rejection = _mk_rejection(
            plan_ref_kind="unhashed_candidate",
            plan_ref_value="invalid_plan_reference",
            policy_snapshot_id=approval.get("policy_snapshot_id") or "blake3:" + ("0" * 64),
            evidence_snapshot_id=approval.get("evidence_snapshot_id") or "blake3:" + ("0" * 64),
            stop_state=approval.get("stop_state") or "HALT_STRUCTURAL",
            reasons=[{"code": "PLAN_REFERENCE_INVALID", "path": "$", "detail": "approval requires a valid Plan"}],
        )
        return None, rejection

    reasons: List[Dict[str, Any]] = []

    r = _validate_schema_version_exact(approval, "ApprovalRecordSchema:1", "$.schema_version")
    if r:
        reasons.append(r)

    ssr = _ensure_stop_state(approval)
    if ssr:
        reasons.append(ssr)

    try:
        jsonschema.validate(instance=approval, schema=_APPROVAL_SCHEMA)
    except jsonschema.ValidationError as e:
        reasons.append({"code": "SCHEMA_INVALID", "path": "$", "detail": e.message})

    # Binding enforcement: approval must match plan’s authoritative bindings + hash.
    if approval.get("plan_hash") != plan.get("plan_hash"):
        reasons.append({"code": "PLAN_REFERENCE_INVALID", "path": "$.plan_hash", "detail": "does not match plan_hash"})

    if approval.get("policy_snapshot_id") != plan.get("policy_snapshot_id"):
        reasons.append({"code": "SNAPSHOT_MISMATCH", "path": "$.policy_snapshot_id", "detail": "does not match plan"})

    if approval.get("evidence_snapshot_id") != plan.get("evidence_snapshot_id"):
        reasons.append({"code": "SNAPSHOT_MISMATCH", "path": "$.evidence_snapshot_id", "detail": "does not match plan"})

    if reasons:
        rejection = _mk_rejection(
            plan_ref_kind="plan_hash",
            plan_ref_value=str(plan.get("plan_hash")),
            policy_snapshot_id=str(plan.get("policy_snapshot_id")),
            evidence_snapshot_id=str(plan.get("evidence_snapshot_id")),
            stop_state=str(approval.get("stop_state") or plan.get("stop_state") or "HALT_STRUCTURAL"),
            reasons=reasons,
        )
        return None, rejection

    return approval, {}
