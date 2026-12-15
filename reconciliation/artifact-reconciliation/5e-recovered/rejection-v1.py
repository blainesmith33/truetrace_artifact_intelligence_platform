from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

from aletheia_forensis.safety.ids import safety_artifact_id
from aletheia_forensis.safety.validate import validate_safety_artifact


def _now_utc() -> str:
    # Human-readable timestamp only; must not influence artifact_id.
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def build_rejection_record(
    *,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    reasons: List[str],
    blocking_object_ids: List[str],
    toolchain_manifest_id: Optional[str] = None,
    notes: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Build a Safety RejectionRecord.

    LOCKED (5e):
    - SafetyRejectionRecordSchema:1 has stop_state const "HALT_STRUCTURAL".
    - additionalProperties=false: do not emit unknown fields.
    - StopArtifactSchema:1 forbids notes/extra props; when detail is needed it must
      be encoded into reasons[]. For schema alignment, this builder MUST NOT emit
      a "notes" field even if passed.

    Determinism:
    - artifact_id MUST be computed before created_utc is added.
    - order-insensitive lists are normalized (sorted).
    """
    # If a caller supplies notes, convert it into a deterministic reason token.
    # This preserves debugging context without violating strict schemas.
    normalized_reasons = list(reasons)
    if notes:
        normalized_reasons.append(f"DETAIL:{notes}")

    obj: Dict[str, Any] = {
        "schema_version": "SafetyRejectionRecordSchema:1",
        "artifact_type": "RejectionRecord",
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "stop_state": "HALT_STRUCTURAL",
        "reasons": sorted(normalized_reasons),
        "blocking_object_ids": sorted(list(blocking_object_ids)),
    }

    if toolchain_manifest_id:
        obj["toolchain_manifest_id"] = toolchain_manifest_id

    # Deterministic ID first (no wall-clock fields).
    obj["artifact_id"] = safety_artifact_id(obj)
    obj["created_utc"] = _now_utc()

    validate_safety_artifact(obj)
    return obj
