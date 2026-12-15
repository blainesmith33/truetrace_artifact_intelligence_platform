from __future__ import annotations

import argparse
import inspect
import os
from pathlib import Path
from typing import Any, Dict, Iterable, List, Mapping, Optional, Sequence, Tuple

from aletheia_forensis.evidence.file_location_index import FileLocationIndex
from aletheia_forensis.ids.primitives import blake3_id


VIDEO_EXTS = (".mkv", ".mp4", ".avi", ".mov", ".m4v")


def _file_id_for_bytes(p: Path) -> str:
    # DEV harness: file_id := blake3(file_bytes)
    return blake3_id(p.read_bytes())


def _walk_media_files(media_root: Path) -> Iterable[Path]:
    for root, _, files in os.walk(media_root):
        for name in files:
            if name.lower().endswith(VIDEO_EXTS):
                yield Path(root) / name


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


def _call_compat(fn: Any, candidates: Mapping[str, Any]) -> Any:
    """
    Call fn with only the kwargs it accepts.
    Hard-fail if fn has required kwargs we cannot satisfy.
    """
    sig = inspect.signature(fn)
    params = sig.parameters

    accepts_var_kw = any(p.kind == inspect.Parameter.VAR_KEYWORD for p in params.values())

    kwargs: Dict[str, Any] = {}
    for k, v in candidates.items():
        if accepts_var_kw or k in params:
            kwargs[k] = v

    # verify required parameters are present
    missing_required: List[str] = []
    for name, p in params.items():
        if p.kind in (inspect.Parameter.VAR_POSITIONAL, inspect.Parameter.VAR_KEYWORD):
            continue
        if p.default is inspect._empty and name not in kwargs:
            missing_required.append(name)

    if missing_required:
        raise TypeError(
            f"{fn.__name__} missing required args {missing_required}; "
            f"available candidates={sorted(candidates.keys())}, "
            f"fn_params={list(params.keys())}"
        )

    return fn(**kwargs)


def _build_index(
    *,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    toolchain_manifest_id: str,
    file_map: Dict[str, List[str]],
) -> FileLocationIndex:
    entries = _to_entries(file_map)
    if not entries:
        raise SystemExit(
            "DEV_FILE_LOCATION_INDEX_EMPTY: no video files found under media_root "
            f"(extensions={VIDEO_EXTS})"
        )

    build_fn = FileLocationIndex.build
    build_candidates: Dict[str, Any] = {
        # common governance bindings
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        # common payload forms (support multiple build signatures)
        "file_map": file_map,          # older dev shape
        "files": file_map,             # possible alias
        "entries": entries,            # schema shape
        "file_entries": entries,       # possible alias
    }
    return _call_compat(build_fn, build_candidates)


def _try_persist(*, evidence_store_root: Path, idx: FileLocationIndex) -> Optional[Path]:
    # Import lazily so this file can still be imported even if evidence module changes.
    import aletheia_forensis.evidence.file_location_index as mod

    # Prefer immutable persist if it exists; otherwise fall back.
    fn = getattr(mod, "persist_file_location_index_immutable", None)
    if not callable(fn):
        fn = getattr(mod, "persist_file_location_index", None)
    if not callable(fn):
        return None

    persist_candidates: Dict[str, Any] = {
        # root arg variants seen across the codebase
        "evidence_store_root": evidence_store_root,
        "root_evidence_dir": evidence_store_root,
        "root": evidence_store_root,
        "evidence_root": evidence_store_root,
        # object arg variants
        "obj": idx,
        "index": idx,
        "artifact": idx,
    }
    return _call_compat(fn, persist_candidates)


def main(argv: Optional[Sequence[str]] = None) -> None:
    ap = argparse.ArgumentParser(prog="aletheia_forensis.dev_file_location_index")
    ap.add_argument("media_root", type=Path)
    ap.add_argument("--evidence-store-root", type=Path, required=True)
    ap.add_argument("--policy-snapshot-id", type=str, required=True)
    ap.add_argument("--evidence-snapshot-id", type=str, required=True)
    ap.add_argument("--toolchain-manifest-id", type=str, required=True)
    args = ap.parse_args(argv)

    media_root = args.media_root
    evidence_store_root = args.evidence_store_root

    file_map = build_file_map(media_root)

    print("DEV_FILE_LOCATION_INDEX_SCAN")
    print(f"media_root: {media_root}")
    print(f"unique_file_ids: {len(file_map)}")
    print(f"entry_count: {len(file_map)}")

    idx = _build_index(
        evidence_snapshot_id=args.evidence_snapshot_id,
        policy_snapshot_id=args.policy_snapshot_id,
        toolchain_manifest_id=args.toolchain_manifest_id,
        file_map=file_map,
    )

    print("DEV_FILE_LOCATION_INDEX_OK")
    print(f"file_location_index_id: {idx.file_location_index_id}")

    out_path = _try_persist(evidence_store_root=evidence_store_root, idx=idx)
    if out_path is None:
        print("DEV_FILE_LOCATION_INDEX_NOTE: persist function not found; not persisted")
        return

    print("DEV_FILE_LOCATION_INDEX_PERSISTED")
    print(f"path: {out_path}")


if __name__ == "__main__":
    main()
