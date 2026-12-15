from __future__ import annotations

import inspect
import os
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Tuple

from aletheia_forensis.evidence.file_location_index import FileLocationIndex
from aletheia_forensis.ids.primitives import blake3_id
from aletheia_forensis.util.canonical_json import canonical_json_bytes


_EXCLUDE_DIR_NAMES = {".git", ".venv", "__pycache__", "evidence_store"}


def _file_id_for_bytes(p: Path) -> str:
    # DEV harness: file_id := blake3(file_bytes)
    return blake3_id(p.read_bytes())


def _walk_regular_files(media_root: Path) -> Iterable[Tuple[Path, str]]:
    """
    Yield (abs_path, rel_path_str) for regular files under media_root,
    excluding known internal dirs (evidence_store/.git/.venv/__pycache__).
    Deterministic: yields in sorted order by rel path.
    """
    media_root = media_root.resolve()

    rels: List[str] = []
    for root, dirs, files in os.walk(media_root):
        # prune excluded directories in-place for os.walk
        dirs[:] = [d for d in dirs if d not in _EXCLUDE_DIR_NAMES]

        root_p = Path(root)
        for name in files:
            p = root_p / name
            try:
                if not p.is_file():
                    continue
            except OSError:
                continue

            try:
                rel = str(p.relative_to(media_root))
            except Exception:
                continue

            rels.append(rel)

    for rel in sorted(set(rels)):
        yield (media_root / rel, rel)


def build_file_map(media_root: Path) -> Dict[str, List[str]]:
    """
    Returns: file_id -> [relative_paths...]
    Deterministic ordering + dedupe.
    """
    out: Dict[str, List[str]] = {}
    for abs_p, rel in _walk_regular_files(media_root):
        fid = _file_id_for_bytes(abs_p)
        out.setdefault(fid, []).append(rel)

    for fid in list(out.keys()):
        out[fid] = sorted(set(out[fid]))

    return dict(sorted(out.items(), key=lambda kv: kv[0]))


def _to_entries(file_map: Dict[str, List[str]]) -> List[Dict[str, Any]]:
    entries: List[Dict[str, Any]] = []
    for fid, rels in file_map.items():
        if rels:
            entries.append({"file_id": fid, "relative_paths": list(rels)})
    return entries


def _build_index(
    *,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    toolchain_manifest_id: str,
    file_map: Dict[str, List[str]],
) -> FileLocationIndex:
    sig = inspect.signature(FileLocationIndex.build)
    params = sig.parameters

    kwargs: Dict[str, Any] = dict(
        evidence_snapshot_id=evidence_snapshot_id,
        policy_snapshot_id=policy_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
    )

    if "file_map" in params:
        kwargs["file_map"] = file_map
        return FileLocationIndex.build(**kwargs)

    entries = _to_entries(file_map)

    if "entries" in params:
        kwargs["entries"] = entries
        return FileLocationIndex.build(**kwargs)

    for alt in (
        "file_locations",
        "file_id_to_relative_paths",
        "file_id_to_paths",
        "paths_by_file_id",
        "mapping",
    ):
        if alt in params:
            kwargs[alt] = file_map
            return FileLocationIndex.build(**kwargs)

    remaining = [
        p for p in params.values()
        if p.name not in ("cls", "evidence_snapshot_id", "policy_snapshot_id", "toolchain_manifest_id")
        and p.kind in (inspect.Parameter.POSITIONAL_OR_KEYWORD, inspect.Parameter.KEYWORD_ONLY)
        and p.default is inspect._empty
    ]
    if len(remaining) == 1:
        kwargs[remaining[0].name] = file_map
        return FileLocationIndex.build(**kwargs)

    raise RuntimeError(
        "Unsupported FileLocationIndex.build() signature. "
        f"Parameters={list(params.keys())}. "
        "Expected one of: file_map=..., entries=..., or a known mapping parameter."
    )


def _try_persist(*, evidence_store_root: Path, idx: FileLocationIndex) -> Optional[Path]:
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
    entries = _to_entries(file_map)

    print("DEV_FILE_LOCATION_INDEX_SCAN")
    print("media_root:", str(media_root))
    print("unique_file_ids:", len(file_map))
    print("entry_count:", len(entries))

    if not entries:
        raise SystemExit(
            "No files found under media_root (after excluding evidence_store/.git/.venv/__pycache__)."
        )

    idx = _build_index(
        evidence_snapshot_id=args.evidence_snapshot_id,
        policy_snapshot_id=args.policy_snapshot_id,
        toolchain_manifest_id=args.toolchain_manifest_id,
        file_map=file_map,
    )

    print("DEV_FILE_LOCATION_INDEX_OK")
    print("file_location_index_id:", idx.file_location_index_id)

    if args.evidence_store_root:
        evidence_store_root = Path(args.evidence_store_root).resolve()
        out_path = _try_persist(evidence_store_root=evidence_store_root, idx=idx)
        if out_path is not None:
            print("persisted_path:", str(out_path))
        else:
            print("persisted_path: <no persistence function found; not persisted>")

    b = canonical_json_bytes(idx.to_dict()) + b"\n"
    print("json_bytes_len:", len(b))


if __name__ == "__main__":
    main()
