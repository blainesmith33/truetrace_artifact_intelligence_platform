# Historical standalone artifact — subsystem1/evidence_object.py

Conversation: 1c (697e207d-a7ec-8331-aa1e-dbd5619a19d1)
Raw JSON message ID: 836e7ab6-858d-46b1-b62f-2c4e05961298
Payload ordinal: 23
Original path: subsystem1/evidence_object.py

Versioned historical candidate. Preserve separately; not current canonical implementation.

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Optional, Dict, Any

# import your existing utilities
# from .canonical import canonical_json_bytes
# from .hashing import blake3_hex
# from .storage import atomic_write_bytes, file_lock
# from .schema import validate_schema_strict

SCHEMA_VERSION = "1.0"
OBJECT_TYPE = "EvidenceObject"


@dataclass(frozen=True)
class EvidenceObject:
    schema_version: str
    object_type: str
    evidence_object_id: str

    evidence_snapshot_id: str
    policy_snapshot_id: str

    file_hash: str
    extractor_binary_hash: str
    extractor_config_hash: str

    file_size: Optional[int] = None

    def to_dict(self) -> Dict[str, Any]:
        d: Dict[str, Any] = {
            "schema_version": self.schema_version,
            "object_type": self.object_type,
            "evidence_object_id": self.evidence_object_id,
            "evidence_snapshot_id": self.evidence_snapshot_id,
            "policy_snapshot_id": self.policy_snapshot_id,
            "file_hash": self.file_hash,
            "extractor_binary_hash": self.extractor_binary_hash,
            "extractor_config_hash": self.extractor_config_hash,
        }
        if self.file_size is not None:
            d["file_size"] = self.file_size
        return d

    @staticmethod
    def _material_dict(
        *,
        evidence_snapshot_id: str,
        policy_snapshot_id: str,
        file_hash: str,
        extractor_binary_hash: str,
        extractor_config_hash: str,
        file_size: Optional[int],
    ) -> Dict[str, Any]:
        # IMPORTANT: no evidence_object_id here (prevents circular hashing)
        d: Dict[str, Any] = {
            "schema_version": SCHEMA_VERSION,
            "object_type": OBJECT_TYPE,
            "evidence_snapshot_id": evidence_snapshot_id,
            "policy_snapshot_id": policy_snapshot_id,
            "file_hash": file_hash,
            "extractor_binary_hash": extractor_binary_hash,
            "extractor_config_hash": extractor_config_hash,
        }
        if file_size is not None:
            d["file_size"] = file_size
        return d

    @classmethod
    def build(
        cls,
        *,
        evidence_snapshot_id: str,
        policy_snapshot_id: str,
        file_hash: str,
        extractor_binary_hash: str,
        extractor_config_hash: str,
        file_size: Optional[int] = None,
        # validate: callable injected to avoid import cycles if you prefer
        validate_schema_strict=None,
        canonical_json_bytes=None,
        blake3_hex=None,
    ) -> "EvidenceObject":
        if canonical_json_bytes is None or blake3_hex is None:
            raise ValueError("canonical_json_bytes and blake3_hex must be provided")

        material = cls._material_dict(
            evidence_snapshot_id=evidence_snapshot_id,
            policy_snapshot_id=policy_snapshot_id,
            file_hash=file_hash,
            extractor_binary_hash=extractor_binary_hash,
            extractor_config_hash=extractor_config_hash,
            file_size=file_size,
        )

        evidence_object_id = blake3_hex(canonical_json_bytes(material))

        obj = cls(
            schema_version=SCHEMA_VERSION,
            object_type=OBJECT_TYPE,
            evidence_object_id=evidence_object_id,
            evidence_snapshot_id=evidence_snapshot_id,
            policy_snapshot_id=policy_snapshot_id,
            file_hash=file_hash,
            extractor_binary_hash=extractor_binary_hash,
            extractor_config_hash=extractor_config_hash,
            file_size=file_size,
        )

        # Strict schema validation (hard fail on missing/unsupported)
        if validate_schema_strict is not None:
            validate_schema_strict("evidence_object", obj.to_dict())

        return obj


def _object_path(root: Path, evidence_object_id: str) -> Path:
    """
    Content-addressed storage path.
    Example: objects/blake3/ab/abcdef....json
    """
    shard = evidence_object_id[:2]
    return root / "objects" / "blake3" / shard / f"{evidence_object_id}.json"


def persist_evidence_object_immutable(
    *,
    root: Path,
    obj: EvidenceObject,
    canonical_json_bytes,
    atomic_write_bytes,
    file_lock,
) -> Path:
    """
    Immutable, idempotent persistence:
    - If file doesn't exist: write canonical bytes atomically.
    - If file exists: bytes must match exactly or HARD FAIL.
    """
    path = _object_path(root, obj.evidence_object_id)
    path.parent.mkdir(parents=True, exist_ok=True)

    data = canonical_json_bytes(obj.to_dict())

    lock_path = path.with_suffix(path.suffix + ".lock")
    with file_lock(lock_path):
        if path.exists():
            existing = path.read_bytes()
            if existing != data:
                raise RuntimeError(
                    "IMMUTABILITY VIOLATION: EvidenceObject exists with different bytes "
                    f"(id={obj.evidence_object_id})"
                )
            return path

        atomic_write_bytes(path, data)
        return path
