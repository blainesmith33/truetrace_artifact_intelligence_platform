from __future__ import annotations

import argparse
from pathlib import Path
from typing import Dict, List, Mapping

from blake3 import blake3

from aletheia_forensis.evidence.location_index import (
    build_file_location_index,
    persist_file_location_index_immutable,
)


def _relpath_posix(media_root: Path, p: Path) -> str:
    return p.relative_to(media_root).as_posix()


def _file_id_for_path(path: Path) -> str:
    """
    Canonical file_id: blake3 of raw file bytes, hex lowercase, prefixed with 'blake3:'.
    Uses streaming reads for large media files.
    """
    h = blake3()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return "blake3:" + h.hexdigest()


def _scan_media_root(media_root: Path) -> Mapping[str, List[str]]:
    """
    Build mapping: file_id -> [relative_paths...]
    Deterministic walk: rglob results are sorted.
    """
    locations: Dict[str, List[str]] = {}

    for path in sorted(media_root.rglob("*")):
        if not path.is_file():
            continue
        if path.name.startswith("."):
            continue

        fid = _file_id_for_path(path)
        rel = _relpath_posix(media_root, path)
        locations.setdefault(fid, []).append(rel)

    for fid in list(locations.keys()):
        locations[fid] = sorted(locations[fid])

    return locations


def build_file_map(media_root: Path) -> Dict[str, List[str]]:
    """
    Public, test-stable helper: build mapping {file_id: [relative_paths...]} for a media root.

    This is the function used by tests and by higher-level tooling that needs to derive
    deterministic file_id -> locations mappings.
    """
    media_root = Path(media_root).expanduser().resolve()
    out = _scan_media_root(media_root)
    return {str(k): list(v) for k, v in out.items()}


def main() -> None:
    ap = argparse.ArgumentParser(prog="aletheia_forensis.dev_file_location_index")
    ap.add_argument("media_root", help="Absolute path to media root to scan")
    ap.add_argument("--evidence-store-root", required=True, help="Path to evidence_store directory")
    ap.add_argument("--policy-snapshot-id", required=True, help="Policy snapshot id (blake3:...)")
    ap.add_argument("--evidence-snapshot-id", required=True, help="Evidence snapshot id (blake3:...)")
    ap.add_argument("--toolchain-manifest-id", required=True, help="Toolchain manifest id (blake3:...)")
    args = ap.parse_args()

    media_root = Path(args.media_root).expanduser().resolve()
    evidence_store_root = Path(args.evidence_store_root).expanduser().resolve()

    if not media_root.exists() or not media_root.is_dir():
        raise SystemExit(f"media_root is not a directory: {media_root}")

    print("DEV_FILE_LOCATION_INDEX_SCAN")
    print(f"media_root: {media_root}")

    locations = _scan_media_root(media_root)

    print(f"unique_file_ids: {len(locations)}")
    print(f"entry_count: {len(locations)}")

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


__all__ = ["build_file_map"]


if __name__ == "__main__":
    main()
