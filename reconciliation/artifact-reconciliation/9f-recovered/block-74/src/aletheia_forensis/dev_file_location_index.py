from __future__ import annotations

import inspect
import os
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional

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
    """
    Returns: file_id -> [relative_paths...]
    Deterministic ordering + dedupe.
    """
    out: Dict[str, List[str]] = {}
    for p in _walk_media_files(media_root):
        rel = str(p.relative_to(media_root))
        fid = _file_id_for_bytes(p)
        out.setdefault(fid, []).append(rel)

    for fid in list(out.keys()):
        out[fid] = sorted(set(out[fid]))

    # Deterministic dict iteration for downstream conversions
    return dict(sorted(out.items(), key=lambda kv: kv[0]))


def _to_entries(file_map: Dict[str, List[str]]) -> List[Dict[str, Any]]:
    """
    Convert file_id -> [relpaths] into schema-style entries:
      [{"file_id": ..., "relative_paths": [...]}, ...]
    """
    entries: List[Dict[str, Any]] = []
    for fid, rels in file_map.items():
        if not rels:
            continue
        entries.append({"file_id": fid, "relative_paths": list(rels)})
    return entries


def _build_index(
    *,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    toolchain_manifest_id: str,
    file_map: Dict[str, List[str]],
) -> FileLocationIndex:
    """
    FileLocationIndex.build API has drifted. Adapt by introspecting signature.
    Supported patterns:
      - build(..., file_map=...)
      - build(..., entries=[{file_id, relative_paths}...])
      - build(..., file_locations=...) / file_id_to_relative_paths=... etc.
    Hard-fail with an actionable message if unknown.
    """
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

    # Common alternate names across iterations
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

    # As a last resort: if there is exactly one remaining required param besides the 3 ids,
    # pass file_map positionally to that param.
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

    idx = _build_index(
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

    b = canonical_json_bytes(idx.to_dict()) + b"\n"
    print("json_bytes_len:", len(b))


if __name__ == "__main__":
    main()
