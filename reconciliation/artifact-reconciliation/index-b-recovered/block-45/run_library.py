from __future__ import annotations

import argparse
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Callable
import json
import inspect

from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.ids.primitives import blake3_id

from aletheia_forensis.toolchain.build import build_toolchain_manifest
from aletheia_forensis.toolchain.persist import persist_toolchain_manifest

from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot  # type: ignore
from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot  # type: ignore
from aletheia_forensis.evidence.object import EvidenceObject, persist_evidence_object_immutable  # type: ignore

# dupe/mislabel
from aletheia_forensis.dupe_mislabel.duplicate_object import build_duplicate_object  # type: ignore
from aletheia_forensis.dupe_mislabel.duplicate_cluster import build_duplicate_clusters  # type: ignore


VIDEO_SUFFIXES = {".mkv", ".mp4", ".avi", ".mov", ".m4v", ".wmv", ".webm"}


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


def _try_import_identity_builders():
    """
    Returns (build_identity_object, persist_identity_object) or (None, None).
    """
    try:
        from aletheia_forensis.identity.build import build_identity_object  # type: ignore
    except Exception:
        return None, None

    persist_fn = None
    # likely candidates
    for modname, fnname in [
        ("aletheia_forensis.identity.object", "persist_identity_object_immutable"),
        ("aletheia_forensis.identity.object", "persist_identity_object"),
        ("aletheia_forensis.identity.persist", "persist_identity_object_immutable"),
        ("aletheia_forensis.identity.persist", "persist_identity_object"),
    ]:
        try:
            m = __import__(modname, fromlist=[fnname])
            persist_fn = getattr(m, fnname)
            break
        except Exception:
            continue

    return build_identity_object, persist_fn


def _resolve_quality_runner() -> Callable[..., Any]:
    """
    Resolve the quality snapshot runner callable from aletheia_forensis.runners.quality_snapshot
    without assuming an exported name.

    Strategy:
    - import module
    - look for obvious callables: run_* containing 'quality' and 'snapshot'
    - otherwise pick the only public callable starting with run_
    - otherwise fail with a clear symbol dump
    """
    modname = "aletheia_forensis.runners.quality_snapshot"
    m = __import__(modname, fromlist=["*"])

    candidates: List[Callable[..., Any]] = []
    public = {k: v for k, v in m.__dict__.items() if not k.startswith("_")}

    for name, obj in public.items():
        if callable(obj):
            lname = name.lower()
            if lname.startswith("run_") and ("quality" in lname) and ("snapshot" in lname):
                candidates.append(obj)

    if not candidates:
        for name, obj in public.items():
            if callable(obj) and name.lower().startswith("run_"):
                candidates.append(obj)

    # If still none, try main-like
    if not candidates:
        for nm in ("main", "run", "runner"):
            obj = public.get(nm)
            if callable(obj):
                candidates.append(obj)

    if len(candidates) == 1:
        return candidates[0]

    if len(candidates) > 1:
        # Prefer the one with the most parameters (likely the real runner)
        candidates.sort(key=lambda f: len(inspect.signature(f).parameters), reverse=True)
        return candidates[0]

    # Fail with a helpful message
    avail = sorted(public.keys())
    raise ImportError(
        f"Could not resolve quality snapshot runner in {modname}. "
        f"Available symbols: {avail}"
    )


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(prog="aletheia_forensis.run_library")
    ap.add_argument("--root", required=True, help="Root directory of the movie library to analyze (read-only).")
    ap.add_argument("--evidence-store", default="evidence_store", help="Evidence store dir (default: ./evidence_store).")
    ap.add_argument("--work-dir", default="work", help="Work dir for run outputs (default: ./work).")
    ap.add_argument("--policy-json", default=None, help="Optional path to policy snapshot JSON.")
    ap.add_argument("--tool", action="append", default=[], help="Tool entry: name,version,binary_hash[,config_hash]. Repeatable.")
    args = ap.parse_args(argv)

    lib_root = Path(args.root).resolve()
    if not lib_root.exists() or not lib_root.is_dir():
        raise SystemExit(f"--root must be an existing directory: {lib_root}")

    evidence_store = Path(args.evidence_store).resolve()
    work_dir = Path(args.work_dir).resolve()

    # 1) Policy snapshot
    if args.policy_json:
        policy_obj = json.loads(Path(args.policy_json).read_text(encoding="utf-8"))
    else:
        policy_obj = _default_policy_stub()

    policy_snapshot_id = persist_policy_snapshot(
        root_policy_dir=Path("config") / "policies",
        policy_obj=policy_obj,
    )

    # 2) Toolchain manifest
    tools: List[Dict[str, Any]] = []
    for item in args.tool:
        parts = [p.strip() for p in item.split(",")]
        if len(parts) not in (3, 4):
            raise SystemExit("--tool must be: name,version,binary_hash[,config_hash]")
        t: Dict[str, Any] = {"name": parts[0], "version_string": parts[1], "binary_hash": parts[2]}
        t["config_hash"] = parts[3] if len(parts) == 4 else None
        tools.append(t)

    if not tools:
        tools = [{"name": "ffprobe", "version_string": "unknown", "binary_hash": "blake3:" + ("0" * 64), "config_hash": None}]

    toolchain_manifest = build_toolchain_manifest(policy_snapshot_id=policy_snapshot_id, tools=tools)
    toolchain_manifest_path = persist_toolchain_manifest(root_evidence_dir=evidence_store, toolchain_manifest=toolchain_manifest)
    toolchain_manifest_id = toolchain_manifest["toolchain_manifest_id"]

    # 3) Enumerate files
    files = _list_video_files(lib_root)
    if not files:
        raise SystemExit(f"No video files found under: {lib_root}")

    # 4) Evidence snapshot
    evidence_snapshot = persist_evidence_snapshot(
        root_evidence_dir=evidence_store,
        policy_snapshot_id=policy_snapshot_id,
        extractors=[],
        files=[],
    )
    evidence_snapshot_id = evidence_snapshot["evidence_snapshot_id"]

    # 5) Evidence objects
    evidence_object_ids: List[str] = []
    for p in files:
        # If this API differs in your Evidence subsystem, adjust THIS block only.
        eo = EvidenceObject.from_file(  # type: ignore[attr-defined]
            path=p,
            policy_snapshot_id=policy_snapshot_id,
            evidence_snapshot_id=evidence_snapshot_id,
            toolchain_manifest_id=toolchain_manifest_id,
        )
        persist_evidence_object_immutable(root_evidence_dir=evidence_store, evidence_object=eo)
        evidence_object_ids.append(eo.evidence_object_id)  # type: ignore[attr-defined]

    # 6) Quality runner (resolved dynamically)
    quality_runner = _resolve_quality_runner()

    # Call style: prefer keyword args if supported
    sig = inspect.signature(quality_runner)
    kwargs = {}
    for k in sig.parameters.keys():
        if k == "root_evidence_dir":
            kwargs[k] = evidence_store
        elif k == "policy_snapshot_id":
            kwargs[k] = policy_snapshot_id
        elif k == "evidence_snapshot_id":
            kwargs[k] = evidence_snapshot_id
        elif k == "toolchain_manifest_id":
            kwargs[k] = toolchain_manifest_id

    if kwargs:
        quality_paths = quality_runner(**kwargs)
    else:
        # If the runner takes positional args only, you will hit here; we then fail loudly.
        raise RuntimeError(
            f"Quality runner {quality_runner.__name__} has unexpected signature: {sig}. "
            "Expected keyword args including root_evidence_dir/policy_snapshot_id/evidence_snapshot_id/toolchain_manifest_id."
        )

    # 7) Duplicate clustering
    duplicate_objs = [
        build_duplicate_object(
            policy_snapshot_id=policy_snapshot_id,
            evidence_snapshot_id=evidence_snapshot_id,
            toolchain_manifest_id=toolchain_manifest_id,
            evidence_object_id=eo_id,
        )
        for eo_id in evidence_object_ids
    ]
    clusters = build_duplicate_clusters(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
        duplicates=duplicate_objs,
    )
    duplicate_cluster_ids = [c["duplicate_cluster_id"] for c in clusters]

    # 8) Work output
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
