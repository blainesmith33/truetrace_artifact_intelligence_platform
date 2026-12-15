from __future__ import annotations

import os
from pathlib import Path
from typing import Dict, Iterable, List, Tuple

from aletheia_forensis.evidence.file_location_index import FileLocationIndex, persist_file_location_index_immutable
from aletheia_forensis.ids.primitives import blake3_id
from aletheia_forensis.util.canonical_json import canonical_json_bytes


def _file_id_for_bytes(p: Path) -> str:
    # DEV harness: file_id := blake3(file_bytes). This matches the “file_id is a content hash” expectation.
    # If you later swap to EvidenceObject-derived ids, this harness can be updated.
    return blake3_id(p.read_bytes())


def _walk_media_files(media_root: Path) -> Iterable[Path]:
    for root, _, files in os.walk(media_root):
        for name in files:
            # keep it simple; adjust extensions if you want
            if name.lower().endswith((".mkv", ".mp4", ".avi", ".mov", ".m4v")):
                yield (Path(root) / name)


def build_file_map(media_root: Path) -> Dict[str, List[str]]:
    out: Dict[str, List[str]] = {}
    for p in _walk_media_files(media_root):
        rel = str(p.relative_to(media_root))
        fid = _file_id_for_bytes(p)
        out.setdefault(fid, []).append(rel)

    # Canonicalize: sort paths per file_id
    for fid in list(out.keys()):
        out[fid] = sorted(set(out[fid]))
    return out


def main() -> None:
    import argparse

    ap = argparse.ArgumentParser()
    ap.add_argument("media_root", type=str)
    ap.add_argument("--evidence-store-root", required=True, type=str)
    ap.add_argument("--policy-snapshot-id", required=True, type=str)
    ap.add_argument("--evidence-snapshot-id", required=True, type=str)
    ap.add_argument("--toolchain-manifest-id", required=True, type=str)
    args = ap.parse_args()

    media_root = Path(args.media_root).resolve()
    evidence_store_root = Path(args.evidence_store_root).resolve()

    file_map = build_file_map(media_root)

    idx = FileLocationIndex.build(
        evidence_snapshot_id=args.evidence_snapshot_id,
        policy_snapshot_id=args.policy_snapshot_id,
        toolchain_manifest_id=args.toolchain_manifest_id,
        file_map=file_map,
    )

    out_path = persist_file_location_index_immutable(
        evidence_store_root=evidence_store_root,
        obj=idx,
    )

    print("DEV_FILE_LOCATION_INDEX_OK")
    print("media_root:", str(media_root))
    print("file_location_index_id:", idx.file_location_index_id)
    print("path:", str(out_path))


if __name__ == "__main__":
    main()
