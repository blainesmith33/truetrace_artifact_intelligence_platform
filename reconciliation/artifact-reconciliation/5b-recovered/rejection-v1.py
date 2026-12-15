from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, List, Optional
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

_REJECTION_STAGES = {
    "PLAN_VALIDATION",
    "DRY_RUN",
    "APPROVAL_VALIDATION",
    "EXECUTION_ELIGIBILITY",
}


def _schemas_dir() -> Path:
    return Path(__file__).with_suffix("").parent / "schemas"


def _load_schema(filename: str) -> Dict[str, Any]:
    p = _schemas_dir() / filename
    return json.loads(p.read_text(encoding="utf-8"))


_REJECTION_SCHEMA = _load_schema("RejectionRecordSchema_1.json")


def build_rejection_record(
    *,
    rejection_id: str,
    created_utc: str,
    rejection_stage: str,
    stop_state: str,
    failure_codes: List[str],
    failure_summary: str,

    plan_id: Optional[str],
    plan_hash: Optional[str],
    evidence_snapshot_id: Optional[str],
    policy_snapshot_id: Optional[str],
    identity_scope_id: Optional[str],

    authoritative_refs: Dict[str, List[str]],
    determinism_envelope_refs: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Canonical RejectionRecord builder.

    HARD INVARIANTS (per lock):
    - failure_codes must be non-empty
    - rejection_stage valid
    - stop_state valid
    - determinism awareness: missing determinism inputs => add failure code and force HALT_STRUCTURAL
    """
    if rejection_stage not in _REJECTION_STAGES:
        raise ValueError(f"invalid rejection_stage: {rejection_stage!r}")

    if stop_state not in _STOP_STATES:
        raise ValueError(f"invalid stop_state: {stop_state!r}")

    if not failure_codes:
        raise ValueError("failure_codes must be non-empty")

    # Determinism awareness rule (locked):
    # If determinism envelope elements are missing, that's itself a failure_code and must yield HALT_STRUCTURAL.
    # We interpret "missing elements" as missing required keys OR empty schema_versions/extractor_hashes when determinism is relevant.
    missing_det = False
    for k in ("schema_versions", "extractor_hashes", "model_hashes", "advisory_retrieval_set_id"):
        if k not in determinism_envelope_refs:
            missing_det = True

    if missing_det:
        if "DETERMINISM_ENVELOPE_MISSING" not in failure_codes:
            failure_codes = list(failure_codes) + ["DETERMINISM_ENVELOPE_MISSING"]
        stop_state = "HALT_STRUCTURAL"

    rr = {
        "schema_version": "RejectionRecordSchema:1",
        "rejection_id": rejection_id,
        "created_utc": created_utc,
        "rejection_stage": rejection_stage,
        "stop_state": stop_state,

        "plan_id": plan_id,
        "plan_hash": plan_hash,
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "identity_scope_id": identity_scope_id,

        "failure_codes": failure_codes,
        "failure_summary": failure_summary,

        "authoritative_refs": authoritative_refs,
        "determinism_envelope_refs": determinism_envelope_refs,
    }

    # Hard fail if the rejection cannot be validated (no silent failures).
    jsonschema.validate(instance=rr, schema=_REJECTION_SCHEMA)
    return rr
