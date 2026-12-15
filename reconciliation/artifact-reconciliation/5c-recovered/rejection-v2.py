from __future__ import annotations

from typing import Dict, List, Optional

from aletheia_forensis.safety.build import build_stop_artifact


def build_rejection_record(
    *,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    reasons: List[str],
    blocking_object_ids: List[str],
    toolchain_manifest_id: Optional[str] = None,
    notes: Optional[str] = None,
) -> Dict[str, object]:
    """
    Build a Safety RejectionRecord.

    A rejection is a hard structural halt caused by policy or safety violations.
    This is a specialized StopArtifact with stop_state = HALT_STRUCTURAL.
    """
    return build_stop_artifact(
        evidence_snapshot_id=evidence_snapshot_id,
        policy_snapshot_id=policy_snapshot_id,
        stop_state="HALT_STRUCTURAL",
        reasons=reasons,
        blocking_object_ids=blocking_object_ids,
        toolchain_manifest_id=toolchain_manifest_id,
        notes=notes,
    )
