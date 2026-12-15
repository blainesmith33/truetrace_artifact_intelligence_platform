from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Iterable, List, Mapping, Sequence, Tuple

from aletheia_forensis.schema.validate import validate_schema_strict
from aletheia_forensis.storage.atomic import atomic_write_bytes
from aletheia_forensis.storage.locks import file_lock
from aletheia_forensis.util.canonical_json import canonical_json_bytes


SCHEMA_VERSION = "1.0"
OBJECT_TYPE = "FileLocationIndex"


class FileLocationIndexError(RuntimeError):
    pass


def _now_utc() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def _validate_relative_path(p: str) -> None:
    # Descriptive surface, but must be safe to interpret as *relative*.
    if not isinstance(p, str) or not p or p.strip() != p:
        raise FileLocationIndexError(f"invalid relative path: {p!r}")
    if "\x00" in p:
        raise FileLocationIndexError("relative path contains NUL byte")
    # forbid absolute POSIX paths
    if p.startswith("/"):
        raise FileLocationIndexError(f"absolute path forbidden (must be relative): {p!r}")
    # forbid Windows drive or UNC
    if len(p) >= 2 and p[1] == ":":
        raise FileLocationIndexError(f"windows drive path forbidden (must be relative): {p!r}")
    if p.startswith("\\\\"):
        raise FileLocationIndexError(f"UNC path forbidden (must be relative): {p!r}")
    # forbid traversal segments
    parts = [x for x in p.replace("\\", "/").split("/") if x]
    if any(seg == ".." for seg in parts):
        raise FileLocationIndexError(f"path traversal segment '..' forbidden: {p!r}")


def _validate_file_id(file_id: str) -> None:
    if not (isinstance(file_id, str) and file_id.startswith("blake3:") and len(file_id) >= 10):
        raise FileLocationIndexError(f"invalid file_id: {file_id!r}")


def _compute_location_index_id(material: Dict[str, Any]) -> str:
    # LOCKED derivation style (snapshot-like): prefix + canonical JSON + newline framing
    import blake3 as _blake3

    payload = b"FileLocationIndex:v1\n" + canonical_json_bytes(material) + b"\n"
    return "blake3:" + _blake3.blake3(payload).hexdigest()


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


def build_file_location_index(
    *,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    toolchain_manifest_id: str,
    locations: Mapping[str, Sequence[str]],
) -> Dict[str, Any]:
    """
    Build a snapshot-bound mapping from file_id -> relative paths.

    Governance:
    - Paths are DESCRIPTIVE, not decision-driving.
    - Binding to evidence_snapshot_id prevents silent drift: execution must only use
      locations that are explicitly tied to the snapshot used for decisions/plans.

    Determinism:
    - ID is derived from canonical content excluding created_utc.
    - entries are sorted by file_id; path lists sorted/deduped.
    """
    entries: List[Dict[str, Any]] = []

    for file_id, rel_paths in locations.items():
        _validate_file_id(file_id)
        if not isinstance(rel_paths, Sequence) or len(rel_paths) == 0:
            raise FileLocationIndexError(f"locations[{file_id!r}] must be non-empty list/sequence")
        norm: List[str] = []
        for p in rel_paths:
            _validate_relative_path(str(p))
            norm.append(str(p).replace("\\", "/"))
        # canonicalize
        norm = sorted(set(norm))
        entries.append({"file_id": file_id, "relative_paths": norm})

    if not entries:
        raise FileLocationIndexError("FileLocationIndex.entries must be non-empty")

    entries.sort(key=lambda e: e["file_id"])

    material: Dict[str, Any] = {
        "schema_version": SCHEMA_VERSION,
        "object_type": OBJECT_TYPE,
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "entries": entries,
    }
    idx_id = _compute_location_index_id(material)

    obj: Dict[str, Any] = dict(material)
    obj["file_location_index_id"] = idx_id
    obj["created_utc"] = _now_utc()

    validate_schema_strict("file_location_index", obj)
    return obj


def _object_path(evidence_store_root: Path, file_location_index_id: str) -> Path:
    shard = file_location_index_id.split(":", 1)[1][:2]
    return (
        evidence_store_root
        / "location_index"
        / "blake3"
        / shard
        / f"{file_location_index_id}.json"
    )


def persist_file_location_index_immutable(
    *,
    evidence_store_root: Path,
    obj: Mapping[str, Any],
) -> Path:
    if not isinstance(obj, Mapping):
        raise FileLocationIndexError("obj must be a mapping")
    idx_id = obj.get("file_location_index_id")
    if not isinstance(idx_id, str) or not idx_id.startswith("blake3:"):
        raise FileLocationIndexError("obj missing/invalid file_location_index_id")

    validate_schema_strict("file_location_index", dict(obj))

    path = _object_path(evidence_store_root, idx_id)
    path.parent.mkdir(parents=True, exist_ok=True)

    data = canonical_json_bytes(dict(obj)) + b"\n"

    lock_path = path.with_suffix(path.suffix + ".lock")
    with file_lock(lock_path):
        if path.exists():
            existing = path.read_bytes()
            if existing != data:
                raise FileLocationIndexError(
                    "IMMUTABILITY VIOLATION: FileLocationIndex exists with different bytes "
                    f"(file_location_index_id={idx_id})"
                )
            return path

        atomic_write_bytes(path, data)
        return path
