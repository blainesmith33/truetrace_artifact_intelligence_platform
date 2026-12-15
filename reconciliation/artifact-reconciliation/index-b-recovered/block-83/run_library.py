from __future__ import annotations

import argparse
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Callable, Tuple
import inspect
import json
import sys
import time

from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.ids.primitives import blake3_id, compute_file_id

from aletheia_forensis.toolchain.build import build_toolchain_manifest
from aletheia_forensis.toolchain.persist import persist_toolchain_manifest
from aletheia_forensis.toolchain.persist import ToolchainManifestPersistError  # type: ignore

from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot  # type: ignore
from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot  # type: ignore
from aletheia_forensis.evidence.object import persist_evidence_object_immutable  # type: ignore

from aletheia_forensis.dupe_mislabel.duplicate_object import build_duplicate_object  # type: ignore
from aletheia_forensis.dupe_mislabel.duplicate_cluster import build_duplicate_clusters  # type: ignore


VIDEO_SUFFIXES = {".mkv", ".mp4", ".avi", ".mov", ".m4v", ".wmv", ".webm"}

_SPINNER = ["|", "/", "-", "\\"]


def _eprint(msg: str) -> None:
    print(msg, file=sys.stderr, flush=True)


def _truncate_middle(s: str, max_len: int = 110) -> str:
    if len(s) <= max_len:
        return s
    keep = max_len - 5
    left = keep // 2
    right = keep - left
    return s[:left] + " ... " + s[-right:]


def _progress_line(stage: str, i: int, n: int, item: str, tick: int) -> None:
    pct = (100.0 * i / n) if n else 100.0
    spin = _SPINNER[tick % len(_SPINNER)]
    line = f"[{i:>6}/{n:<6}] ({pct:6.2f}%) {spin} {stage}: {_truncate_middle(item)}"
    sys.stderr.write("\r" + line + " " * 8)
    sys.stderr.flush()


def _progress_done() -> None:
    sys.stderr.write("\n")
    sys.stderr.flush()


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def _list_video_files(root: Path) -> List[Path]:
    root = root.resolve()
    out: List[Path] = []
    for p in root.rglob("*"):
        if p.is_file() and p.suffix.lower() in VIDEO_SUFFIXES:
            out.append(p)
    out.sort(key=lambda x: x.as_posix())
    return out


def _make_run_id(material: Dict[str, Any]) -> str:
    payload = b"RunIndex:v1\n" + canonical_json_bytes(material) + b"\n"
    return blake3_id(payload)


def _default_policy_stub() -> Dict[str, Any]:
    return {"schema_version": "PolicySnapshotSchema:1", "settings": {}}


def _extract_id(x: Any, *, key: str) -> str:
    if isinstance(x, str):
        return x
    if isinstance(x, dict) and isinstance(x.get(key), str):
        return x[key]
    v = getattr(x, key, None)
    if isinstance(v, str):
        return v
    raise TypeError(f"Could not extract {key!r} from {type(x).__name__}: {x!r}")


def _resolve_quality_runner() -> Callable[..., Any]:
    modname = "aletheia_forensis.runners.quality_snapshot"
    m = __import__(modname, fromlist=["*"])

    public = {k: v for k, v in m.__dict__.items() if not k.startswith("_")}
    candidates: List[Callable[..., Any]] = []

    for name, obj in public.items():
        if callable(obj):
            lname = name.lower()
            if lname.startswith("run_") and ("quality" in lname) and ("snapshot" in lname):
                candidates.append(obj)

    if not candidates:
        for name, obj in public.items():
            if callable(obj) and name.lower().startswith("run_"):
                candidates.append(obj)

    if not candidates:
        for nm in ("main", "run", "runner"):
            obj = public.get(nm)
            if callable(obj):
                candidates.append(obj)

    if len(candidates) == 1:
        return candidates[0]

    if len(candidates) > 1:
        candidates.sort(key=lambda f: len(inspect.signature(f).parameters), reverse=True)
        return candidates[0]

    avail = sorted(public.keys())
    raise ImportError(
        f"Could not resolve quality snapshot runner in {modname}. Available symbols: {avail}"
    )


def _resolve_evidence_object_builder() -> Callable[..., Any]:
    modname = "aletheia_forensis.evidence.object"
    m = __import__(modname, fromlist=["*"])
    public = {k: v for k, v in m.__dict__.items() if not k.startswith("_")}

    EvidenceObject = public.get("EvidenceObject")
    if EvidenceObject is not None and hasattr(EvidenceObject, "from_file"):
        fn = getattr(EvidenceObject, "from_file")
        if callable(fn):
            return fn

    build_candidates: List[Callable[..., Any]] = []
    for name, obj in public.items():
        if callable(obj):
            lname = name.lower()
            if lname.startswith("build_") and ("evidence" in lname) and ("object" in lname):
                build_candidates.append(obj)

    if not build_candidates:
        for name, obj in public.items():
            if callable(obj):
                lname = name.lower()
                if lname.startswith("make_") and ("evidence" in lname) and ("object" in lname):
                    build_candidates.append(obj)

    if len(build_candidates) == 1:
        return build_candidates[0]

    if len(build_candidates) > 1:
        build_candidates.sort(key=lambda f: len(inspect.signature(f).parameters), reverse=True)
        return build_candidates[0]

    avail = sorted(public.keys())
    raise ImportError(
        f"Could not resolve EvidenceObject builder in {modname}. Available symbols: {avail}"
    )


def _call_with_supported_kwargs(fn: Callable[..., Any], **kwargs: Any) -> Any:
    sig = inspect.signature(fn)
    accepted = set(sig.parameters.keys())
    filtered = {k: v for k, v in kwargs.items() if k in accepted}
    if not filtered:
        raise RuntimeError(
            f"Callable {getattr(fn, '__name__', repr(fn))} has unexpected signature: {sig}. "
            f"Provided keys: {sorted(kwargs.keys())}"
        )
    return fn(**filtered)


def _toolchain_manifest_path_for_id(root_evidence_dir: Path, toolchain_manifest_id: str) -> Path:
    """
    Matches the store convention used elsewhere: evidence_store/objects/blake3/<id>.json
    """
    return root_evidence_dir / "objects" / "blake3" / f"{toolchain_manifest_id}.json"


def _load_json(path: Path) -> Dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(prog="aletheia_forensis.run_library")
    ap.add_argument("--root", required=True, help="Root directory of the library to analyze (read-only).")
    ap.add_argument("--evidence-store", default="evidence_store", help="Evidence store dir (default: ./evidence_store).")
    ap.add_argument("--work-dir", default="work", help="Work dir for run outputs (default: ./work).")
    ap.add_argument("--policy-json", default=None, help="Optional path to policy snapshot JSON.")
    ap.add_argument(
        "--tool",
        action="append",
        default=[],
        help="Tool entry: name,version,binary_hash[,config_hash]. Repeatable.",
    )
    args = ap.parse_args(argv)

    lib_root = Path(args.root).resolve()
    if not lib_root.exists() or not lib_root.is_dir():
        raise SystemExit(f"--root must be an existing directory: {lib_root}")

    evidence_store = Path(args.evidence_store).resolve()
    work_dir = Path(args.work_dir).resolve()

    _eprint(f"== Aletheia Forensis run ==")
    _eprint(f"root: {lib_root}")
    _eprint(f"evidence_store: {evidence_store}")
    _eprint(f"work_dir: {work_dir}")

    # 1) Policy snapshot
    _eprint("== Stage 1/6: policy snapshot ==")
    if args.policy_json:
        policy_obj = json.loads(Path(args.policy_json).read_text(encoding="utf-8"))
    else:
        policy_obj = _default_policy_stub()

    policy_schema_version = policy_obj.get("schema_version", "PolicySnapshotSchema:1")

    policy_record = persist_policy_snapshot(
        root_config_dir=Path("config"),
        schema_version=policy_schema_version,
        policy_obj=policy_obj,
    )
    policy_snapshot_id = _extract_id(policy_record, key="policy_snapshot_id")
    _eprint(f"policy_snapshot_id: {policy_snapshot_id}")

    # 2) Toolchain manifest
    _eprint("== Stage 2/6: toolchain manifest ==")
    tools: List[Dict[str, Any]] = []
    for item in args.tool:
        parts = [p.strip() for p in item.split(",")]
        if len(parts) not in (3, 4):
            raise SystemExit("--tool must be: name,version,binary_hash[,config_hash]")
        t: Dict[str, Any] = {"name": parts[0], "version_string": parts[1], "binary_hash": parts[2]}
        t["config_hash"] = parts[3] if len(parts) == 4 else None
        tools.append(t)

    if not tools:
        tools = [
            {
                "name": "ffprobe",
                "version_string": "unknown",
                "binary_hash": "blake3:" + ("0" * 64),
                "config_hash": None,
            }
        ]

    toolchain_manifest = build_toolchain_manifest(policy_snapshot_id=policy_snapshot_id, tools=tools)
    toolchain_manifest_id = toolchain_manifest["toolchain_manifest_id"]
    desired_path = _toolchain_manifest_path_for_id(evidence_store, toolchain_manifest_id)

    # Persist (collision-aware):
    # - If collision happens, DO NOT overwrite.
    # - Load the existing manifest and proceed with it.
    try:
        toolchain_manifest_path = persist_toolchain_manifest(
            root_evidence_dir=evidence_store,
            toolchain_manifest=toolchain_manifest,
        )
        _eprint(f"toolchain_manifest_id: {toolchain_manifest_id}")
        _eprint(f"toolchain_manifest_path: {toolchain_manifest_path}")
    except ToolchainManifestPersistError as e:
        if desired_path.exists():
            existing = _load_json(desired_path)
            existing_id = existing.get("toolchain_manifest_id")
            if existing_id != toolchain_manifest_id:
                raise  # unexpected: path exists but contents disagree
            toolchain_manifest = existing
            toolchain_manifest_path = desired_path
            _eprint(
                "toolchain_manifest: NOTE existing manifest found; refusing to overwrite. "
                "Using persisted manifest already on disk."
            )
            _eprint(f"toolchain_manifest_id: {toolchain_manifest_id}")
            _eprint(f"toolchain_manifest_path: {toolchain_manifest_path}")
        else:
            raise  # collision but file missing -> real error

    # 3) Enumerate files
    _eprint("== Stage 3/6: enumerate files ==")
    files = _list_video_files(lib_root)
    if not files:
        raise SystemExit(f"No video files found under: {lib_root}")
    _eprint(f"files_found: {len(files)}")

    # 4) Compute file_ids for evidence snapshot
    _eprint("== Stage 4/6: hash files for evidence snapshot (file_id == blake3(file_bytes)) ==")
    file_entries: List[Tuple[str, int]] = []
    tick = 0
    t0 = time.time()
    n = len(files)
    for idx, p in enumerate(files, start=1):
        _progress_line("hash", idx, n, p.as_posix(), tick)
        tick += 1
        fid, size = compute_file_id(p)
        file_entries.append((fid, size))
    _progress_done()
    _eprint(f"hash_done: {len(file_entries)} files in {time.time() - t0:.1f}s")

    # 5) Evidence snapshot
    _eprint("== Stage 5/6: persist evidence snapshot ==")
    evidence_snapshot = persist_evidence_snapshot(
        root_evidence_dir=evidence_store,
        policy_snapshot_id=policy_snapshot_id,
        extractors=[],
        files=file_entries,
    )
    evidence_snapshot_id = _extract_id(evidence_snapshot, key="evidence_snapshot_id")
    _eprint(f"evidence_snapshot_id: {evidence_snapshot_id}")

    toolchain_manifest_id = toolchain_manifest["toolchain_manifest_id"]

    # 6) Evidence objects + Quality + Dedupe
    _eprint("== Stage 6/6: evidence objects -> quality -> dupe clustering ==")

    _eprint("  - resolving EvidenceObject builder")
    evidence_object_builder = _resolve_evidence_object_builder()

    _eprint("  - building + persisting EvidenceObjects")
    evidence_object_ids: List[str] = []
    tick = 0
    t0 = time.time()
    for idx, p in enumerate(files, start=1):
        _progress_line("evidence", idx, n, p.as_posix(), tick)
        tick += 1

        eo = _call_with_supported_kwargs(
            evidence_object_builder,
            path=p,
            file_path=p,
            policy_snapshot_id=policy_snapshot_id,
            evidence_snapshot_id=evidence_snapshot_id,
            toolchain_manifest_id=toolchain_manifest_id,
        )
        persist_evidence_object_immutable(
            root_evidence_dir=evidence_store,
            evidence_object=eo,
        )

        eo_id = getattr(eo, "evidence_object_id", None)
        if eo_id is None and isinstance(eo, dict):
            eo_id = eo.get("evidence_object_id")

        if not isinstance(eo_id, str):
            _progress_done()
            raise RuntimeError(
                "Could not determine evidence_object_id from built EvidenceObject. "
                f"type={type(eo)} keys={(list(eo.keys()) if isinstance(eo, dict) else 'n/a')}"
            )

        evidence_object_ids.append(eo_id)

    _progress_done()
    _eprint(f"  - evidence_objects_done: {len(evidence_object_ids)} in {time.time() - t0:.1f}s")

    _eprint("  - running quality snapshot runner (progress depends on runner)")
    quality_runner = _resolve_quality_runner()
    quality_paths = _call_with_supported_kwargs(
        quality_runner,
        root_evidence_dir=evidence_store,
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
    )
    _eprint(f"  - quality_done: {len(quality_paths or [])}")

    _eprint("  - building duplicate objects")
    duplicate_objs = []
    t0 = time.time()
    tick = 0
    dn = len(evidence_object_ids)
    for idx, eo_id in enumerate(evidence_object_ids, start=1):
        _progress_line("dupe_obj", idx, dn, eo_id, tick)
        tick += 1
        duplicate_objs.append(
            build_duplicate_object(
                policy_snapshot_id=policy_snapshot_id,
                evidence_snapshot_id=evidence_snapshot_id,
                toolchain_manifest_id=toolchain_manifest_id,
                evidence_object_id=eo_id,
            )
        )
    _progress_done()
    _eprint(f"  - duplicate_objects_done: {len(duplicate_objs)} in {time.time() - t0:.1f}s")

    _eprint("  - building duplicate clusters")
    clusters = build_duplicate_clusters(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
        duplicates=duplicate_objs,
    )
    duplicate_cluster_ids = [c["duplicate_cluster_id"] for c in clusters]
    _eprint(f"  - duplicate_clusters_done: {len(duplicate_cluster_ids)}")

    # Run index output
    run_core = {
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "evidence_snapshot_id": evidence_snapshot_id,
        "library_root": str(lib_root),
        "file_count": len(files),
    }
    run_id = _make_run_id(run_core)

    run_dir = work_dir / "runs" / run_id
    run_dir.mkdir(parents=True, exist_ok=True)

    run_index = {
        "schema_version": "RunIndexSchema:1",
        "run_id": run_id,
        "created_utc": _utc_now_iso(),
        "run_core": run_core,
        "toolchain_manifest_path": str(toolchain_manifest_path),
        "evidence_object_ids": evidence_object_ids,
        "quality_object_paths": [str(p) for p in (quality_paths or [])],
        "duplicate_cluster_ids": duplicate_cluster_ids,
    }
    (run_dir / "run_index.json").write_bytes(canonical_json_bytes(run_index))

    print("RUN_OK")
    print(f"run_id: {run_id}")
    print(f"run_dir: {run_dir}")
    print(f"policy_snapshot_id: {policy_snapshot_id}")
    print(f"toolchain_manifest_id: {toolchain_manifest_id}")
    print(f"evidence_snapshot_id: {evidence_snapshot_id}")
    print(f"files: {len(files)}")
    print(f"evidence_objects: {len(evidence_object_ids)}")
    print(f"quality_objects: {len(quality_paths or [])}")
    print(f"duplicate_clusters: {len(duplicate_cluster_ids)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
