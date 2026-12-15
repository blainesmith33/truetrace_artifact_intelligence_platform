from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Iterable, List, Mapping, Sequence, Tuple, Union

from aletheia_forensis.ids.primitives import blake3_id
from aletheia_forensis.schema.validate import validate_schema_strict
from aletheia_forensis.storage.atomic import atomic_write_bytes
from aletheia_forensis.storage.locks import file_lock
from aletheia_forensis.util.canonical_json import canonical_json_bytes


SCHEMA_VERSION = "1.0"
OBJECT_TYPE = "FileLocationIndex"


def _utc_now_iso_no_subseconds() -> str:
    return (
        datetime.now(timezone.utc)
        .replace(microsecond=0)
        .isoformat()
        .replace("+00:00", "Z")
    )


def _normalize_entries(
    file_paths: Mapping[str, Union[str, Sequence[str]]],
) -> List[Dict[str, Any]]:
    entries: List[Dict[str, Any]] = []
    for file_id, paths in file_paths.items():
        if isinstance(paths, str):
            rels = [paths]
        else:
            rels = list(paths)

        rels = [p for p in rels if isinstance(p, str) and p]
        rels = sorted(set(rels))

        entries.append({"file_id": file_id, "relative_paths": rels})

    # Deterministic ordering
    entries.sort(key=lambda e: e["file_id"])
    return entries


@dataclass(frozen=True)
class FileLocationIndex:
    schema_version: str
    object_type: str
    file_location_index_id: str

    evidence_snapshot_id: str
    policy_snapshot_id: str
    toolchain_manifest_id: str

    entries: List[Dict[str, Any]]
    created_utc: str

    def to_dict(self) -> Dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "object_type": self.object_type,
            "file_location_index_id": self.file_location_index_id,
            "evidence_snapshot_id": self.evidence_snapshot_id,
            "policy_snapshot_id": self.policy_snapshot_id,
            "toolchain_manifest_id": self.toolchain_manifest_id,
            "entries": self.entries,
            "created_utc": self.created_utc,
        }

    @classmethod
    def build(
        cls,
        *,
        evidence_snapshot_id: str,
        policy_snapshot_id: str,
        toolchain_manifest_id: str,
        file_paths: Mapping[str, Union[str, Sequence[str]]],
    ) -> "FileLocationIndex":
        entries = _normalize_entries(file_paths)

        # ID must be stable for identical content => exclude created_utc from id material.
        id_material = {
            "schema_version": SCHEMA_VERSION,
            "object_type": OBJECT_TYPE,
            "evidence_snapshot_id": evidence_snapshot_id,
            "policy_snapshot_id": policy_snapshot_id,
            "toolchain_manifest_id": toolchain_manifest_id,
            "entries": entries,
        }
        file_location_index_id = blake3_id(canonical_json_bytes(id_material))

        obj = cls(
            schema_version=SCHEMA_VERSION,
            object_type=OBJECT_TYPE,
            file_location_index_id=file_location_index_id,
            evidence_snapshot_id=evidence_snapshot_id,
            policy_snapshot_id=policy_snapshot_id,
            toolchain_manifest_id=toolchain_manifest_id,
            entries=entries,
            created_utc=_utc_now_iso_no_subseconds(),
        )

        validate_schema_strict("file_location_index", obj.to_dict())
        return obj


def _object_path(root: Path, idx_id: str) -> Path:
    shard = idx_id.split(":", 1)[-1][:2] if idx_id.startswith("blake3:") else idx_id[:2]
    return root / "objects" / "blake3" / shard / f"{idx_id}.json"


def _core_without_created(d: Dict[str, Any]) -> Dict[str, Any]:
    out = dict(d)
    out.pop("created_utc", None)
    return out


def persist_file_location_index(
    *,
    evidence_store_root: Path,
    index: FileLocationIndex,
) -> Path:
    path = _object_path(evidence_store_root, index.file_location_index_id)
    path.parent.mkdir(parents=True, exist_ok=True)

    # canonical bytes (includes created_utc for first-write record)
    data = canonical_json_bytes(index.to_dict())

    lock_path = path.with_suffix(path.suffix + ".lock")
    with file_lock(lock_path):
        if path.exists():
            existing_bytes = path.read_bytes()
            try:
                existing = json.loads(existing_bytes.decode("utf-8"))
            except Exception as e:
                raise RuntimeError("Existing FileLocationIndex is not valid JSON") from e

            validate_schema_strict("file_location_index", existing)

            # Immutability: all fields except created_utc must match for same id.
            want_core = _core_without_created(index.to_dict())
            have_core = _core_without_created(existing)

            if canonical_json_bytes(have_core) != canonical_json_bytes(want_core):
                raise RuntimeError(
                    "IMMUTABILITY VIOLATION: FileLocationIndex exists with different core bytes "
                    f"(file_location_index_id={index.file_location_index_id})"
                )
            return path

        atomic_write_bytes(path, data)
        return path
