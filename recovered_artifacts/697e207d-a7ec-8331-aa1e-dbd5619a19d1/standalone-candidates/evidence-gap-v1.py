# Historical standalone artifact — src/aletheia_forensis/evidence/gap.py

Conversation: 1c (697e207d-a7ec-8331-aa1e-dbd5619a19d1)
Raw JSON message ID: e25510db-a535-4d37-9c10-c53005a6ea42
Payload ordinal: 60
Original path: src/aletheia_forensis/evidence/gap.py
Disposition: EvidenceGap implementation payload.

Preserved as historical source. Not executed or declared current canonical implementation.

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict

from aletheia_forensis.ids.primitives import blake3_id
from aletheia_forensis.schema.validate import validate_schema_strict
from aletheia_forensis.storage.atomic import atomic_write_bytes
from aletheia_forensis.storage.locks import file_lock
from aletheia_forensis.util.canonical_json import canonical_json_bytes

SCHEMA_VERSION = "1.0"
OBJECT_TYPE = "EvidenceGap"
STOP_STATE = "HALT_STRUCTURAL"


@dataclass(frozen=True)
class EvidenceGap:
    schema_version: str
    object_type: str
    gap_id: str
    stop_state: str

    evidence_snapshot_id: str
    policy_snapshot_id: str
    reason: str

    def to_dict(self) -> Dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "object_type": self.object_type,
            "gap_id": self.gap_id,
            "stop_state": self.stop_state,
            "evidence_snapshot_id": self.evidence_snapshot_id,
            "policy_snapshot_id": self.policy_snapshot_id,
            "reason": self.reason,
        }

    @classmethod
    def build(
        cls,
        *,
        evidence_snapshot_id: str,
        policy_snapshot_id: str,
        reason: str,
    ) -> "EvidenceGap":
        material = {
            "schema_version": SCHEMA_VERSION,
            "object_type": OBJECT_TYPE,
            "stop_state": STOP_STATE,
            "evidence_snapshot_id": evidence_snapshot_id,
            "policy_snapshot_id": policy_snapshot_id,
            "reason": reason,
        }

        gap_id = blake3_id(canonical_json_bytes(material))

        obj = cls(
            schema_version=SCHEMA_VERSION,
            object_type=OBJECT_TYPE,
            gap_id=gap_id,
            stop_state=STOP_STATE,
            evidence_snapshot_id=evidence_snapshot_id,
            policy_snapshot_id=policy_snapshot_id,
            reason=reason,
        )

        validate_schema_strict("evidence_gap", obj.to_dict())
        return obj


def _gap_path(evidence_store_root: Path, gap_id: str) -> Path:
    shard = gap_id.split(":", 1)[1][:2]
    return (
        evidence_store_root
        / "gaps"
        / "blake3"
        / shard
        / f"{gap_id}.json"
    )


def persist_evidence_gap_immutable(
    *,
    evidence_store_root: Path,
    gap: EvidenceGap,
) -> Path:
    path = _gap_path(evidence_store_root, gap.gap_id)
    path.parent.mkdir(parents=True, exist_ok=True)

    data = canonical_json_bytes(gap.to_dict())

    lock_path = path.with_suffix(path.suffix + ".lock")
    with file_lock(lock_path):
        if path.exists():
            existing = path.read_bytes()
            if existing != data:
                raise RuntimeError(
                    "IMMUTABILITY VIOLATION: EvidenceGap exists with different bytes "
                    f"(gap_id={gap.gap_id})"
                )
            return path

        atomic_write_bytes(path, data)
        return path
