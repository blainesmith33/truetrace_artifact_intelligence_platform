from __future__ import annotations

import argparse
from pathlib import Path
from typing import Dict, List, Mapping, Sequence

from aletheia_forensis.core.hashing import blake3_file_id
from aletheia_forensis.evidence.location_index import (
    build_file_location_index,
    persist_file_location_index_immutable,
)
from aletheia_forensis.util.json_io import load_json


def _relpath_posix(media_root: Path, p: Path) -> str:
    # Use forward slashes for storage (location_index normalizes separators).
    return p.relative_to(media_root).as_posix()


def _scan_media_root(media_root: Path) -> Mapping[str, List[str]]:
    """
    Build mapping: file_id -> [relative_paths...]
    file_id is defined as the blake3 of file bytes (via blake3_file_id).
    """
    file_paths: Dict[str, List[str]] = {}

    # Deterministic walk: sort directories and filenames.
    for path in sorted(media_root.rglob("*")):
        if not path.is_file():
            continue
        # Skip obvious sidecar/metadata; keep it conservative for dev tool.
        # (If you later want broader coverage, do it via policy config.)
        if path.name.startswith("."):
            continue

        fid = blake3_file_id(path)
        rel = _relpath_posix(media_root, path)
        file_paths.setdefault(fid, []).append(rel)

    # Deterministic: sort rel paths within each file_id.
    for fid in list(file_paths.keys()):
        file_paths[fid] = sorted(file_paths[fid])

    return file_paths


def main() -> None:
    ap = argparse.ArgumentParser(prog="aletheia_forensis.dev_file_location_index")
    ap.add_argument(
        "media_root",
        help="Absolute path to media root to scan",
    )
    ap.add_argument(
        "--evidence-store-root",
        required=True,
        help="Path to evidence_store directory",
    )
    ap.add_argument(
        "--policy-snapshot-id",
        required=True,
        help="Policy snapshot id (blake3:...)",
    )
    ap.add_argument(
        "--evidence-snapshot-id",
        required=True,
        help="Evidence snapshot id (blake3:...)",
    )
    ap.add_argument(
        "--toolchain-manifest-id",
        required=True,
        help="Toolchain manifest id (blake3:...)",
    )

    args = ap.parse_args()

    media_root = Path(args.media_root).expanduser().resolve()
    evidence_store_root = Path(args.evidence_store_root).expanduser().resolve()

    if not media_root.exists() or not media_root.is_dir():
        raise SystemExit(f"media_root is not a directory: {media_root}")

    print("DEV_FILE_LOCATION_INDEX_SCAN")
    print(f"media_root: {media_root}")

    locations = _scan_media_root(media_root)

    unique_file_ids = len(locations)
    entry_count = unique_file_ids
    print(f"unique_file_ids: {unique_file_ids}")
    print(f"entry_count: {entry_count}")

    # Build and persist the FileLocationIndex object
    obj = build_file_location_index(
        evidence_snapshot_id=args.evidence_snapshot_id,
        policy_snapshot_id=args.policy_snapshot_id,
        toolchain_manifest_id=args.toolchain_manifest_id,
        locations=locations,
    )

    path = persist_file_location_index_immutable(
        evidence_store_root=evidence_store_root,
        obj=obj,
    )

    print("DEV_FILE_LOCATION_INDEX_OK")
    print(f"file_location_index_id: {obj['file_location_index_id']}")
    print(f"file_location_index_path: {path}")


if __name__ == "__main__":
    main()
