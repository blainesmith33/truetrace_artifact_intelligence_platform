from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Iterable

from aletheia_forensis.ids.primitives import blake3_id
from aletheia_forensis.schema.validate import validate_schema_strict
from aletheia_forensis.storage.atomic import atomic_write_bytes
from aletheia_forensis.storage.locks import file_lock
from aletheia_forensis.util.canonical_json import canonical_json_bytes


SCHEMA_VERSION = "1.0"
OBJECT_TYPE = "FileLocationIndex"


@dataclass(frozen=True)
class FileLocationIndex:
    schema_version: str
    object_type: str
    file_location_index_id: str

    evidence_snapshot_id: str
    policy_snapshot_id: str

    files: Dict[str, str]  # file_id -> absolute_path (descriptive only)

    def to_dict(self) -> dict:
        return {
            "schema_version": self.schema_version,
            "object_type": self.object_type,
            "file_location_index_id": self.file_location_index_id,
            "evidence_snapshot_id": self.evidence_snapshot_id,
            "policy_snapshot_id": self.policy_snapshot_id,
            "files": self.files,
        }

    @classmethod
    def build(
        cls,
        *,
        evidence_snapshot_id: str,
        policy_snapshot_id: str,
        file_map: Dict[str, str],
    ) -> "FileLocationIndex":
        material = {
            "schema_version": SCHEMA_VERSION,
            "object_type": OBJECT_TYPE,
            "evidence_snapshot_id": evidence_snapshot_id,
            "policy_snapshot_id": policy_snapshot_id,
            "files": dict(sorted(file_map.items())),
        }

        file_location_index_id = blake3_id(canonical_json_bytes(material))

        obj = cls(
            schema_version=SCHEMA_VERSION,
            object_type=OBJECT_TYPE,
            file_location_index_id=file_location_index_id,
            evidence_snapshot_id=evidence_snapshot_id,
            policy_snapshot_id=policy_snapshot_id,
            files=material["files"],
        )

        validate_schema_strict("file_location_index", obj.to_dict())
        return obj


def _object_path(root: Path, idx_id: str) -> Path:
    shard = idx_id[:2]
    return root / "objects" / "blake3" / shard / f"{idx_id}.json"


def persist_file_location_index(
    *,
    evidence_store_root: Path,
    index: FileLocationIndex,
) -> Path:
    path = _object_path(evidence_store_root, index.file_location_index_id)
    path.parent.mkdir(parents=True, exist_ok=True)

    data = canonical_json_bytes(index.to_dict())

    lock_path = path.with_suffix(path.suffix + ".lock")
    with file_lock(lock_path):
        if path.exists():
            existing = path.read_bytes()
            if existing != data:
                raise RuntimeError(
                    "IMMUTABILITY VIOLATION: FileLocationIndex exists with different bytes "
                    f"(file_location_index_id={index.file_location_index_id})"
                )
            return path

        atomic_write_bytes(path, data)
        return path
