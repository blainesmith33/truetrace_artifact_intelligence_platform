from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List, Optional


@dataclass(frozen=True)
class RejectionRecord:
    schema_version: str
    artifact_type: str
    artifact_id: str
    created_utc: str
    evidence_snapshot_id: str
    policy_snapshot_id: str
    stop_state: str
    reasons: List[str]
    blocking_object_ids: List[str]
    toolchain_manifest_id: Optional[str] = None
    notes: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        d: Dict[str, Any] = {
            "schema_version": self.schema_version,
            "artifact_type": self.artifact_type,
            "artifact_id": self.artifact_id,
            "created_utc": self.created_utc,
            "evidence_snapshot_id": self.evidence_snapshot_id,
            "policy_snapshot_id": self.policy_snapshot_id,
            "stop_state": self.stop_state,
            "reasons": list(self.reasons),
            "blocking_object_ids": list(self.blocking_object_ids),
        }
        if self.toolchain_manifest_id is not None:
            d["toolchain_manifest_id"] = self.toolchain_manifest_id
        if self.notes is not None:
            d["notes"] = self.notes
        return d
