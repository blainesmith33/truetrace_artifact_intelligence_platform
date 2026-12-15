from __future__ import annotations

import os
from pathlib import Path
from typing import Dict, Iterable, List, Optional

from aletheia_forensis.evidence.file_location_index import FileLocationIndex
from aletheia_forensis.ids.primitives import blake3_id
from aletheia_forensis.util.canonical_json import canonical_json_bytes


def _file_id_for_bytes(p: Path) -> str:
    # DEV harness: file_id := blake3(file_bytes)
    return blake3_id(p.read_bytes())


def _walk_media_files(media_root: Path) -> Iterable[Path]:
    for root, _, files in os.walk(media_root):
        for name in files:
            if name.lower().endswith((".mkv", ".mp4", ".avi", ".mov", ".m4v")):
                yield (Path(root) / name)


def build_file_map(media_root: Path) -> Dict[str, List[str]]:
    out: Dict[str, List[str]] = {}
    for p in _walk_media_files(media_root):
        rel = str(p.relative_to(media_root))
        fid = _file_id_for_bytes(p)
        out.setdefault(fid, []).append(rel)

    for fid in list(out.keys()):
        out[fid] = sorted(set(out[fid]))
    return out


def _try_persist(
    *,
    evidence_store_root: Path,
    idx: FileLocationIndex,
) -> Optional[Path]:
    """
    Persistence API name has drifted across iterations. Try known variants.
    Return persisted path if available; else None.
    """
    mod = __import__("aletheia_forensis.evidence.file_location_index", fromlist=["*"])

    for fn_name in (
        "persist_file_location_index_immutable",
        "persist_file_location_index",
        "persist_immutable",
        "persist",
    ):
        fn = getattr(mod, fn_name, None)
        if callable(fn):
            try:
                return fn(evidence_store_root=evidence_store_root, obj=idx)
            except TypeError:
                # Some variants might use different kw names; try the common alternative.
                return fn(root=evidence_store_root, obj=idx)  # type: ignore[misc]

    return None


def main() -> None:
    import argparse

    ap = argparse.ArgumentParser()
    ap.add_argument("media_root", type=str)

    ap.add_argument("--evidence-store-root", required=False, type=str)
    ap.add_argument("--policy-snapshot-id", required=True, type=str)
    ap.add_argument("--evidence-snapshot-id", required=True, type=str)
    ap.add_argument("--toolchain-manifest-id", required=True, type=str)

    args = ap.parse_args()

    media_root = Path(args.media_root).resolve()
    file_map = build_file_map(media_root)

    idx = FileLocationIndex.build(
        evidence_snapshot_id=args.evidence_snapshot_id,
        policy_snapshot_id=args.policy_snapshot_id,
        toolchain_manifest_id=args.toolchain_manifest_id,
        file_map=file_map,
    )

    print("DEV_FILE_LOCATION_INDEX_OK")
    print("media_root:", str(media_root))
    print("file_location_index_id:", idx.file_location_index_id)

    if args.evidence_store_root:
        evidence_store_root = Path(args.evidence_store_root).resolve()
        out_path = _try_persist(evidence_store_root=evidence_store_root, idx=idx)
        if out_path is not None:
            print("persisted_path:", str(out_path))
        else:
            print("persisted_path: <no persistence function found; not persisted>")

    # Always emit the canonical JSON (so you can redirect to a file if you want)
    b = canonical_json_bytes(idx.to_dict()) + b"\n"
    print("json_bytes_len:", len(b))


if __name__ == "__main__":
    main()
