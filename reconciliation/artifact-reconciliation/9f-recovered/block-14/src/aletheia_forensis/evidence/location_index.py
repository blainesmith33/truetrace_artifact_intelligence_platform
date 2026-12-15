from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Mapping, Sequence

from aletheia_forensis.schema.validate import validate_schema_strict
from aletheia_forensis.storage.atomic import atomic_write_bytes
from aletheia_forensis.storage.locks import file_lock
from aletheia_forensis.util.canonical_json import canonical_json_bytes


SCHEMA_VERSION = "1.0"
OBJECT_TYPE = "FileLocationIndex"


class FileLocationIndexError(RuntimeError):
    pass


def _now_utc_iso_no_subseconds() -> str:
    return (
        datetime.now(timezone.utc)
        .replace(microsecond=0)
        .isoformat()
        .replace("+00:00", "Z")
    )


def _validate_file_id(file_id: str) -> None:
    if not (isinstance(file_id, str) and file_id.startswith("blake3:") and len(file_id) >= 10):
        raise FileLocationIndexError(f"invalid file_id: {file_id!r}")


def _validate_relative_path(p: str) -> str:
    if not isinstance(p, str) or not p or p.strip() != p:
        raise FileLocationIndexError(f"invalid relative path: {p!r}")
    if "\x00" in p:
        raise FileLocationIndexError("relative path contains NUL byte")

    # Normalize separators to forward slash for storage.
    p = p.replace("\\", "/")

    # Must be relative (no leading slash, no Windows drive, no UNC)
    if p.startswith("/"):
        raise FileLocationIndexError(f"absolute path forbidden (must be relative): {p!r}")
    if len(p) >= 2 and p[1] == ":":
        raise FileLocationIndexError(f"windows drive path forbidden (must be relative): {p!r}")
    if p.startswith("//"):
        raise FileLocationIndexError(f"UNC-like path forbidden (must be relative): {p!r}")

    parts = [seg for seg in p.split("/") if seg]
    if any(seg == ".." for seg in parts):
        raise FileLocationIndexError(f"path traversal '..' forbidden: {p!r}")

    return p


def _compute_id(material: Dict[str, Any]) -> str:
    import blake3 as _blake3
    payload = b"FileLocationIndex:v1\n" + canonical_json_bytes(material) + b"\n"
    return "blake3:" + _blake3.blake3(payload).hexdigest()


def build_file_location_index(
    *,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    toolchain_manifest_id: str,
    locations: Mapping[str, Sequence[str]],
) -> Dict[str, Any]:
    """
    Snapshot-bound mapping from file_id -> observed relative path(s).

    Governance:
    - DESCRIPTIVE only; not used to decide identity/quality/duplicates.
    - Required for safe execution/dry-run translation later.

    Determinism:
    - ID derived from canonical content excluding created_utc.
    - entries sorted by file_id; relative_paths sorted/deduped.
    """
    entries: list[dict[str, Any]] = []

    for file_id, rels in locations.items():
        _validate_file_id(file_id)
        if not isinstance(rels, Sequence) or len(rels) == 0:
            raise FileLocationIndexError(f"locations[{file_id!r}] must be a non-empty sequence")

        norm: list[str] = []
        for p in rels:
            norm.append(_validate_relative_path(str(p)))

        norm = sorted(set(norm))
        entries.append({"file_id": file_id, "relative_paths": norm})

    if not entries:
        raise FileLocationIndexError("entries must be non-empty")

    entries.sort(key=lambda e: e["file_id"])

    material: Dict[str, Any] = {
        "schema_version": SCHEMA_VERSION,
        "object_type": OBJECT_TYPE,
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "entries": entries,
    }

    idx_id = _compute_id(material)

    obj: Dict[str, Any] = dict(material)
    obj["file_location_index_id"] = idx_id
    obj["created_utc"] = _now_utc_iso_no_subseconds()

    validate_schema_strict("file_location_index", obj)
    return obj


def _object_path(evidence_store_root: Path, file_location_index_id: str) -> Path:
    shard = file_location_index_id.split(":", 1)[1][:2]
    return evidence_store_root / "location_index" / "blake3" / shard / f"{file_location_index_id}.json"


def persist_file_location_index_immutable(
    *,
    evidence_store_root: Path,
    obj: Dict[str, Any],
) -> Path:
    validate_schema_strict("file_location_index", obj)

    idx_id = obj.get("file_location_index_id")
    if not isinstance(idx_id, str) or not idx_id.startswith("blake3:"):
        raise FileLocationIndexError("missing/invalid file_location_index_id")

    path = _object_path(evidence_store_root, idx_id)
    path.parent.mkdir(parents=True, exist_ok=True)

    data = canonical_json_bytes(obj) + b"\n"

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
