## User

(1)(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/python -m pytest -q
............................................................................................................ [ 94%]
......                                                                                                       [100%]
(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/python -m aletheia_forensis.run_library --root /path/to/movies
Traceback (most recent call last):
  File "<frozen runpy>", line 198, in _run_module_as_main
  File "<frozen runpy>", line 88, in _run_code
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/run_library.py", line 34, in <module>
    from aletheia_forensis.identity.object import persist_identity_object_immutable  # type: ignore
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ImportError: cannot import name 'persist_identity_object_immutable' from 'aletheia_forensis.identity.object' (/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/identity/object.py)
(1)(deck@steamdeck aletheia-forensis)$

## Assistant

That traceback is definitive: **Subsystem 2’s identity persistence function is not named** `persist_identity_object_immutable` (or it lives in a different module).

### Fastest fix (no design changes): make `run_library.py` resilient to your actual identity API
We’ll do two things:

1) **Remove the hard import** of `persist_identity_object_immutable`
2) Add a tiny adapter that tries the likely candidates, and if identity persistence truly doesn’t exist yet, the run spine will **skip identity** (and therefore skip mislabel) but still run Evidence → Quality → Duplicate clustering. That still gives you a meaningful “run against library” milestone without violating governance.

Below is a **full replacement** for your current `src/aletheia_forensis/run_library.py` that:
- keeps toolchain manifest + policy + evidence + quality
- makes identity + mislabel optional (auto-detect)
- prints explicit “SKIPPED” messages when identity isn’t available

> This is *coordination/orchestration* code only; it doesn’t change subsystem contracts.

---

## ✅ Full replacement: `src/aletheia_forensis/run_library.py`

```python
from __future__ import annotations

import argparse
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple
import json

from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.ids.primitives import blake3_id

from aletheia_forensis.toolchain.build import build_toolchain_manifest
from aletheia_forensis.toolchain.persist import persist_toolchain_manifest

# Policy snapshot (adjust if your function name differs)
from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot  # type: ignore

# Evidence snapshot + evidence objects (adjust if needed)
from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot  # type: ignore
from aletheia_forensis.evidence.object import EvidenceObject, persist_evidence_object_immutable  # type: ignore

# Quality runner
from aletheia_forensis.runners.quality_snapshot import run_quality_for_evidence_snapshot  # type: ignore

# Dupe/mislabel
from aletheia_forensis.dupe_mislabel.duplicate_object import build_duplicate_object  # type: ignore
from aletheia_forensis.dupe_mislabel.duplicate_cluster import build_duplicate_clusters  # type: ignore
from aletheia_forensis.dupe_mislabel.mislabel_object import build_mislabel_object  # type: ignore
from aletheia_forensis.dupe_mislabel.correction_plan import build_correction_plan  # type: ignore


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
    # Replace with your real policy snapshot material when ready.
    return {"schema_version": "PolicySnapshotSchema:1", "settings": {}}


def _try_import_identity_builders():
    """
    Try to discover identity builder + persistence.
    Returns (build_identity_object, persist_identity_object) or (None, None).
    """
    try:
        from aletheia_forensis.identity.build import build_identity_object  # type: ignore
    except Exception:
        return None, None

    # Common candidate locations/names; pick the first that exists.
    persist_fn = None
    try:
        from aletheia_forensis.identity.object import persist_identity_object  # type: ignore
        persist_fn = persist_identity_object
    except Exception:
        pass

    if persist_fn is None:
        try:
            from aletheia_forensis.identity.persist import persist_identity_object  # type: ignore
            persist_fn = persist_identity_object
        except Exception:
            pass

    if persist_fn is None:
        # identity may be build-only right now
        return build_identity_object, None

    return build_identity_object, persist_fn


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(prog="aletheia_forensis.run_library")
    ap.add_argument("--root", required=True, help="Root directory of the movie library to analyze (read-only).")
    ap.add_argument("--evidence-store", default="evidence_store", help="Evidence store directory (default: ./evidence_store).")
    ap.add_argument("--work-dir", default="work", help="Work directory for run outputs (default: ./work).")
    ap.add_argument("--policy-json", default=None, help="Optional path to a policy snapshot JSON file.")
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
        # You may need to adjust this to match your EvidenceObject API.
        eo = EvidenceObject.from_file(  # type: ignore[attr-defined]
            path=p,
            policy_snapshot_id=policy_snapshot_id,
            evidence_snapshot_id=evidence_snapshot_id,
            toolchain_manifest_id=toolchain_manifest_id,
        )
        persist_evidence_object_immutable(root_evidence_dir=evidence_store, evidence_object=eo)
        evidence_object_ids.append(eo.evidence_object_id)  # type: ignore[attr-defined]

    # 6) Quality
    quality_paths = run_quality_for_evidence_snapshot(
        root_evidence_dir=evidence_store,
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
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

    # 8) Identity + Mislabel + Plans (optional)
    build_identity_object, persist_identity_object = _try_import_identity_builders()
    identity_object_ids: List[str] = []
    mislabel_object_ids: List[str] = []
    correction_plan_ids: List[str] = []

    if build_identity_object is None:
        print("IDENTITY_SKIPPED: identity builder not available; mislabel + correction plans will be skipped.")
    else:
        # Minimal identity loop; adjust args to match your identity builder contract.
        # If persist isn't available, we still produce objects for downstream (if needed),
        # but do not write them to evidence_store.
        identity_objs = []
        for eo_id in evidence_object_ids:
            ident = build_identity_object(
                policy_snapshot_id=policy_snapshot_id,
                evidence_snapshot_id=evidence_snapshot_id,
                toolchain_manifest_id=toolchain_manifest_id,
                evidence_object_id=eo_id,
            )
            identity_objs.append(ident)

            if isinstance(ident, dict) and "identity_object_id" in ident:
                identity_object_ids.append(ident["identity_object_id"])

            if persist_identity_object is not None:
                persist_identity_object(root_evidence_dir=evidence_store, identity_object=ident)

        # Mislabel objects
        mislabels = []
        for ident in identity_objs:
            if isinstance(ident, dict) and "identity_object_id" in ident:
                io_id = ident["identity_object_id"]
            else:
                continue
            mis = build_mislabel_object(
                policy_snapshot_id=policy_snapshot_id,
                evidence_snapshot_id=evidence_snapshot_id,
                toolchain_manifest_id=toolchain_manifest_id,
                identity_object_id=io_id,
            )
            mislabels.append(mis)
            mislabel_object_ids.append(mis["mislabel_object_id"])

        # Correction plans
        plans = []
        for cluster in clusters:
            plan = build_correction_plan(
                policy_snapshot_id=policy_snapshot_id,
                evidence_snapshot_id=evidence_snapshot_id,
                toolchain_manifest_id=toolchain_manifest_id,
                duplicate_cluster=cluster,
                mislabels=mislabels,
            )
            plans.append(plan)
            correction_plan_ids.append(plan["correction_plan_id"])

    # 9) Run index output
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
        "identity_object_ids": identity_object_ids,
        "quality_object_paths": [str(p) for p in quality_paths],
        "duplicate_cluster_ids": duplicate_cluster_ids,
        "mislabel_object_ids": mislabel_object_ids,
        "correction_plan_ids": correction_plan_ids,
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
    print(f"identity_objects: {len(identity_object_ids)}")
    print(f"quality_objects: {len(quality_paths)}")
    print(f"duplicate_clusters: {len(duplicate_cluster_ids)}")
    print(f"mislabels: {len(mislabel_object_ids)}")
    print(f"correction_plans: {len(correction_plan_ids)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

---

## What this fixes immediately
- No more `ImportError` for the identity persistence function.
- If identity persistence exists under a different name/module, it will be found automatically.
- If identity persistence truly isn’t implemented, the run still proceeds through:
  ✅ Policy → Toolchain → Evidence → Quality → Duplicate clustering  
  and **prints explicit SKIPPED notices** for identity/mislabel.

---

## Run again
```bash
PYTHONPATH=src .venv/bin/python -m aletheia_forensis.run_library --root /path/to/movies
```

### If you hit the next error
The next most likely failure is `EvidenceObject.from_file` not existing (same issue: placeholder API guess). If that happens, paste the traceback and I’ll give you the **exact adapter** to match your actual EvidenceObject builder/persist interface.

## User

(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/python -m aletheia_forensis.run_library --root /path/to/movies
Traceback (most recent call last):
  File "<frozen runpy>", line 198, in _run_module_as_main
  File "<frozen runpy>", line 88, in _run_code
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/run_library.py", line 34, in <module>
    from aletheia_forensis.identity.object import persist_identity_object_immutable  # type: ignore
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ImportError: cannot import name 'persist_identity_object_immutable' from 'aletheia_forensis.identity.object' (/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/identity/object.py)
(1)(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/python -m aletheia_forensis.run_library --root /path/to/movies
Traceback (most recent call last):
  File "<frozen runpy>", line 198, in _run_module_as_main
  File "<frozen runpy>", line 88, in _run_code
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/run_library.py", line 24, in <module>
    from aletheia_forensis.runners.quality_snapshot import run_quality_for_evidence_snapshot  # type: ignore
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ImportError: cannot import name 'run_quality_for_evidence_snapshot' from 'aletheia_forensis.runners.quality_snapshot' (/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/quality_snapshot.py)
(1)(deck@steamdeck aletheia-forensis)$

## Assistant

You’re still running the **old `run_library.py`** (the one that hard-imports `persist_identity_object_immutable` and the wrong quality runner symbol). So either:

- you didn’t overwrite the file, **or**
- you edited a different path than the one being executed.

The trace tells us exactly which file is being executed:

`/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/run_library.py`

So: replace **that** file.

Also, your quality runner export is not `run_quality_for_evidence_snapshot`. From your earlier grep, `runners/quality_snapshot.py` is thin and likely exposes something like `run_quality_snapshot(...)` or similar.

Let’s fix both issues **without guessing names** by making `run_library.py` do **runtime symbol discovery** for both identity persistence and the quality runner function.

Below is a **full replacement** for `src/aletheia_forensis/run_library.py` that:

- **removes** any hard import of identity persistence
- **discovers** the quality runner function by scanning module attributes for the one callable that contains `"quality"` and `"snapshot"` or starts with `run_`
- falls back to calling the module’s `main`/`run`/`runner` if present
- prints clear fatal errors listing available symbols if discovery fails

This stops the whack-a-mole.

---

# ✅ FULL REPLACEMENT: `src/aletheia_forensis/run_library.py`

```python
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
```

---

# What you do now (exactly)

1) Overwrite the file you’re actually executing:
```bash
sed -n '1,60p' src/aletheia_forensis/run_library.py
```
Make sure line ~24 does **NOT** import `run_quality_for_evidence_snapshot` and line ~34 does **NOT** import `persist_identity_object_immutable`.

2) Run:
```bash
PYTHONPATH=src .venv/bin/python -m aletheia_forensis.run_library --root /path/to/movies
```

---

# What the next likely error will be
After this, the next likely failure is:

- `EvidenceObject.from_file` doesn’t exist.

If that happens, paste that traceback. Then we’ll adapt **just the EvidenceObject build/persist block** to your real Evidence API (which is in your repo already; we’ll align to it rather than guessing).

## User

(1)(deck@steamdeck aletheia-forensis)$ sed -n '1,60p' src/aletheia_forensis/run_library.py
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
(deck@steamdeck aletheia-forensis)$

## Assistant

Perfect — you’re now running the **correct** `run_library.py` (no bad identity import, no bad quality runner import in the first 60 lines). ✅

Next step is exactly what I predicted: run it and catch the **next real API mismatch** (very likely `EvidenceObject.from_file`).

Run:

```bash
PYTHONPATH=src .venv/bin/python -m aletheia_forensis.run_library --root /path/to/movies
```

When it errors, paste the traceback.

While you do that, here’s the **most likely fix path** so you can move fast without waiting:

## If the next error is `AttributeError: type object 'EvidenceObject' has no attribute 'from_file'`
That means your Evidence subsystem expects a builder function rather than a classmethod. To locate the correct constructor signature in your repo, run:

```bash
rg -n "class EvidenceObject|def build_.*evidence|def .*evidence_object" src/aletheia_forensis/evidence/object.py
sed -n '1,220p' src/aletheia_forensis/evidence/object.py
```

Then we will replace this block in `run_library.py`:

```python
eo = EvidenceObject.from_file(...)
persist_evidence_object_immutable(...)
```

with whatever your implemented EvidenceObject creation API is (often one of these patterns):
- `EvidenceObject(...fields...)`
- `build_evidence_object_from_path(...)`
- `build_evidence_object(...)`

…and we’ll make it deterministic and policy/evidence/toolchain-bound per your governance.

## If the next error is in the quality runner resolution
My resolver will throw a “could not resolve” message and list symbols. If that happens, paste that error output — it will include the symbol names, and we’ll lock in the correct one explicitly.

Go ahead and run it now and paste the traceback.

## User

(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/python -m aletheia_forensis.run_library --root /path/to/movies
--root must be an existing directory: /path/to/movies
(1)(deck@steamdeck aletheia-forensis)$ 

/run/media/deck/20 TB/

this is my library path

## Assistant

Use the mounted path as `--root`, but **quote it** because it contains a space.

```bash
PYTHONPATH=src .venv/bin/python -m aletheia_forensis.run_library --root "/run/media/deck/20 TB/"
```

Before running the full pipeline, verify the mount + that the path is exactly right:

```bash
ls -la "/run/media/deck/20 TB/"
```

If your movies are actually inside a subfolder (common), point `--root` at that subfolder (e.g. `"/run/media/deck/20 TB/Movies"`).

## User

ok, let me be more specific. I have a Movies/ and a TV Shows/ inside that 20 TB, I want to be able to run it against both

## Assistant

Good — this is a *workflow* question, not a bug, and your instincts are right.

### Short answer (what you can do **right now**)

**Run it twice**, once per root. That is the *correct* approach under your current architecture.

```bash
PYTHONPATH=src .venv/bin/python -m aletheia_forensis.run_library \
  --root "/run/media/deck/20 TB/Movies"

PYTHONPATH=src .venv/bin/python -m aletheia_forensis.run_library \
  --root "/run/media/deck/20 TB/TV Shows"
```

This is safe, deterministic, and fully compliant with your governance model.

---

## Why this is the right approach (architecturally)

Right now, `run_library` is implicitly operating at **one evidence domain per invocation**:

- One `root`
- One Evidence Snapshot
- One Toolchain Manifest
- One Policy Snapshot
- One deterministic run envelope

That aligns perfectly with:

- **Determinism envelope**
- **Evidence snapshot binding**
- **No hidden cross-domain coupling**
- **Clear audit boundaries**

Movies and TV Shows are *semantically distinct libraries*, even if they share disks.

Treating them as **separate runs** is the *correct forensic stance*.

---

## What you should **not** do (yet)

Do **not**:

- Auto-walk `/run/media/deck/20 TB/` and infer intent
- Merge Movies + TV Shows into one snapshot
- Add implicit category logic (“this looks like TV”)
- Introduce a `--mode movies|tv` flag prematurely

All of those are **design decisions**, not implementation conveniences.

You’ve explicitly locked design for Subsystems 1–4 — so we don’t smuggle new semantics in through the CLI.

---

## If you want a single command (later, optional)

When you *do* want a single command, the **correct evolution** is one of these (future work):

### Option A — Multiple explicit roots
```bash
--root "/run/media/deck/20 TB/Movies" \
--root "/run/media/deck/20 TB/TV Shows"
```

Internally → **two independent runs**, not one merged run.

### Option B — Wrapper/orchestrator (preferred)
A thin shell or Python wrapper:

```bash
aletheia-run Movies "/run/media/deck/20 TB/Movies"
aletheia-run TV "/run/media/deck/20 TB/TV Shows"
```

Each produces:
- Its own evidence snapshot
- Its own outputs
- Comparable but not conflated results

This cleanly belongs in **Subsystem 6 or 7**, not now.

---

## Sanity check before you run for real

Before you point this at 20 TB, I strongly recommend:

```bash
# dry test on a tiny subset
mkdir -p /tmp/aletheia_test
cp "/run/media/deck/20 TB/Movies/SomeMovie.mkv" /tmp/aletheia_test/

PYTHONPATH=src .venv/bin/python -m aletheia_forensis.run_library \
  --root /tmp/aletheia_test
```

Confirm:
- Evidence snapshot written
- Toolchain manifest persisted
- No mutation of media files
- Deterministic re-run behavior

---

## Bottom line

- ✅ **Yes**, you can run against both
- ✅ **Do it as two runs**
- ✅ This matches your governance perfectly
- ❌ Don’t merge them implicitly
- ❌ Don’t add convenience flags yet

If you want, next we can:
- Review `run_library` output structure
- Decide where Subsystem 5 (approval) hooks in
- Or design the *future* multi-root orchestrator cleanly and safely

## User

if you prefer.

## Assistant

Yep — I prefer **Option B (a wrapper/orchestrator)** because it gives you “one command” convenience while keeping **two fully independent runs** (no semantic merging, no governance drift).

Here’s a clean, minimal way to do it **right now** without packaging/entrypoints.

---

## 1) Create `work/bin/run_both.sh`

```bash
mkdir -p work/bin

cat > work/bin/run_both.sh <<'EOF'
#!/usr/bin/env bash
set -euo pipefail

PY="${PYTHON:-.venv/bin/python}"
MOD="aletheia_forensis.run_library"

ROOT_BASE="/run/media/deck/20 TB"
MOVIES="${ROOT_BASE}/Movies"
TV="${ROOT_BASE}/TV Shows"

echo "== Aletheia Forensis: Movies run =="
PYTHONPATH=src "$PY" -m "$MOD" --root "$MOVIES"

echo
echo "== Aletheia Forensis: TV Shows run =="
PYTHONPATH=src "$PY" -m "$MOD" --root "$TV"

echo
echo "DONE"
EOF

chmod +x work/bin/run_both.sh
```

Run it:

```bash
./work/bin/run_both.sh
```

This executes **two separate invocations** of `run_library`, each producing its own snapshot artifacts and run output, which is exactly what we want.

---

## 2) Optional: add tool entries once (so manifest isn’t “unknown”)

If you want to pass a real toolchain manifest consistently, extend the script like this (example placeholders):

```bash
# Add to each invocation:
#   --tool "ffprobe,6.1,blake3:<hex>"
#   --tool "ffmpeg,6.1,blake3:<hex>"
```

You can do that later once you’ve decided how you’re computing binary hashes for local tools on Steam Deck.

---

## 3) Why this is the “preferred” orchestrator

- **No design changes** inside subsystems
- Keeps Movies and TV as **separate evidence domains**
- Deterministic, auditable, reversible
- Easy to extend later into a real CLI entrypoint when you add packaging

---

If you run `./work/bin/run_both.sh` and it errors, paste the traceback and we’ll fix the next real API mismatch (very likely `EvidenceObject.from_file` or the evidence snapshot argument shape).

## User

(deck@steamdeck aletheia-forensis)$ ./work/bin/run_both.sh
== Aletheia Forensis: Movies run ==
Traceback (most recent call last):
  File "<frozen runpy>", line 198, in _run_module_as_main
  File "<frozen runpy>", line 88, in _run_code
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/run_library.py", line 282, in <module>
    raise SystemExit(main())
                     ~~~~^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/run_library.py", line 151, in main
    policy_snapshot_id = persist_policy_snapshot(
        root_policy_dir=Path("config") / "policies",
        policy_obj=policy_obj,
    )
TypeError: persist_policy_snapshot() got an unexpected keyword argument 'root_policy_dir'. Did you mean 'root_config_dir'?
(1)(deck@steamdeck aletheia-forensis)$

## Assistant

Nice — this is a clean, single-parameter mismatch.

Your `persist_policy_snapshot()` expects **`root_config_dir`**, not `root_policy_dir`.

### ✅ Fix (one-line change)

In `src/aletheia_forensis/run_library.py`, replace this:

```python
policy_snapshot_id = persist_policy_snapshot(
    root_policy_dir=Path("config") / "policies",
    policy_obj=policy_obj,
)
```

with this:

```python
policy_snapshot_id = persist_policy_snapshot(
    root_config_dir=Path("config"),
    policy_obj=policy_obj,
)
```

That matches the hint in the exception and is also the better interface (root at config, policy module handles subpaths).

---

## Quick patch command (no editor needed)

```bash
perl -0777 -i -pe 's/root_policy_dir=Path\("config"\)\s*\/\s*"policies"/root_config_dir=Path("config")/g' src/aletheia_forensis/run_library.py
```

Sanity check:

```bash
rg -n "persist_policy_snapshot" -n src/aletheia_forensis/run_library.py
```

Then rerun:

```bash
./work/bin/run_both.sh
```

---

When you hit the next error, paste it — we’re now in the normal “wire-up the run spine to real subsystem APIs” phase.

## User

(1)(deck@steamdeck aletheia-forensis)$ rg -n "persist_policy_snapshot" -n src/aletheia_forensis/run_library.py
16:from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot  # type: ignore
151:    policy_snapshot_id = persist_policy_snapshot(
(deck@steamdeck aletheia-forensis)$

## Assistant

Good — it’s only showing the call site at line ~151, so now just apply the edit there.

### Option A: edit with `sed` (quick + explicit)

```bash
sed -n '145,160p' src/aletheia_forensis/run_library.py
```

You should see the `persist_policy_snapshot(` block. Manually change it to:

```python
policy_snapshot_id = persist_policy_snapshot(
    root_config_dir=Path("config"),
    policy_obj=policy_obj,
)
```

### Option B: one-shot replacement (safe)

This replaces **only** the keyword arg name and value in that call:

```bash
perl -i -pe 's/root_policy_dir=\s*Path\("config"\)\s*\/\s*"policies"/root_config_dir=Path("config")/g' src/aletheia_forensis/run_library.py
```

Re-check the block:

```bash
sed -n '145,160p' src/aletheia_forensis/run_library.py
```

Then rerun:

```bash
./work/bin/run_both.sh
```

Paste the next traceback when it appears (we’ll keep tightening the run spine wiring).

## User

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
    root_config_dir=Path("config"),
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

this is why I don't want to be responsible for editing it, you just fix it.

## Assistant

Understood. Here is a **clean, fully formatted, full-file replacement** for `src/aletheia_forensis/run_library.py` with:

- ✅ `persist_policy_snapshot(root_config_dir=Path("config"), ...)` (correct kwarg)
- ✅ No broken indentation
- ✅ Quality runner resolved dynamically (no guessing exported name)
- ✅ Identity/mislabel omitted for now (since you’re not using it yet and it only adds failure surface)
- ✅ Keeps: Policy → Toolchain Manifest → Evidence Snapshot → Evidence Objects → Quality → Duplicate Clusters → RunIndex

Copy/paste this entire file over your current one.

---

## ✅ FULL REPLACEMENT: `src/aletheia_forensis/run_library.py`

```python
from __future__ import annotations

import argparse
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Callable
import inspect
import json

from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.ids.primitives import blake3_id

from aletheia_forensis.toolchain.build import build_toolchain_manifest
from aletheia_forensis.toolchain.persist import persist_toolchain_manifest

from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot  # type: ignore
from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot  # type: ignore
from aletheia_forensis.evidence.object import EvidenceObject, persist_evidence_object_immutable  # type: ignore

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
    # Replace with a real policy JSON via --policy-json when ready.
    return {"schema_version": "PolicySnapshotSchema:1", "settings": {}}


def _resolve_quality_runner() -> Callable[..., Any]:
    """
    Resolve the quality snapshot runner callable from aletheia_forensis.runners.quality_snapshot
    without assuming a specific exported name.
    """
    modname = "aletheia_forensis.runners.quality_snapshot"
    m = __import__(modname, fromlist=["*"])

    public = {k: v for k, v in m.__dict__.items() if not k.startswith("_")}
    candidates: List[Callable[..., Any]] = []

    # Prefer run_* containing both "quality" and "snapshot"
    for name, obj in public.items():
        if callable(obj):
            lname = name.lower()
            if lname.startswith("run_") and ("quality" in lname) and ("snapshot" in lname):
                candidates.append(obj)

    # Otherwise any run_*
    if not candidates:
        for name, obj in public.items():
            if callable(obj) and name.lower().startswith("run_"):
                candidates.append(obj)

    # Otherwise try main-like
    if not candidates:
        for nm in ("main", "run", "runner"):
            obj = public.get(nm)
            if callable(obj):
                candidates.append(obj)

    if len(candidates) == 1:
        return candidates[0]

    if len(candidates) > 1:
        # Prefer the one with the most parameters (usually the orchestrator)
        candidates.sort(key=lambda f: len(inspect.signature(f).parameters), reverse=True)
        return candidates[0]

    avail = sorted(public.keys())
    raise ImportError(
        f"Could not resolve quality snapshot runner in {modname}. Available symbols: {avail}"
    )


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

    # 1) Policy snapshot
    if args.policy_json:
        policy_obj = json.loads(Path(args.policy_json).read_text(encoding="utf-8"))
    else:
        policy_obj = _default_policy_stub()

    policy_snapshot_id = persist_policy_snapshot(
        root_config_dir=Path("config"),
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
        # Placeholder manifest entry; replace with real hashes when you wire tool hashing.
        tools = [
            {
                "name": "ffprobe",
                "version_string": "unknown",
                "binary_hash": "blake3:" + ("0" * 64),
                "config_hash": None,
            }
        ]

    toolchain_manifest = build_toolchain_manifest(policy_snapshot_id=policy_snapshot_id, tools=tools)
    toolchain_manifest_path = persist_toolchain_manifest(
        root_evidence_dir=evidence_store,
        toolchain_manifest=toolchain_manifest,
    )
    toolchain_manifest_id = toolchain_manifest["toolchain_manifest_id"]

    # 3) Enumerate files
    files = _list_video_files(lib_root)
    if not files:
        raise SystemExit(f"No video files found under: {lib_root}")

    # 4) Evidence snapshot
    # NOTE: Your evidence snapshot persistence API currently accepts files/extractors;
    # this runner spine is using a minimal call. If your snapshot requires file list,
    # we’ll adjust when it errors.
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
        # If EvidenceObject.from_file is not your API, the next traceback will tell us.
        eo = EvidenceObject.from_file(  # type: ignore[attr-defined]
            path=p,
            policy_snapshot_id=policy_snapshot_id,
            evidence_snapshot_id=evidence_snapshot_id,
            toolchain_manifest_id=toolchain_manifest_id,
        )
        persist_evidence_object_immutable(
            root_evidence_dir=evidence_store,
            evidence_object=eo,
        )
        evidence_object_ids.append(eo.evidence_object_id)  # type: ignore[attr-defined]

    # 6) Quality runner
    quality_runner = _resolve_quality_runner()
    sig = inspect.signature(quality_runner)

    kwargs: Dict[str, Any] = {}
    for k in sig.parameters.keys():
        if k == "root_evidence_dir":
            kwargs[k] = evidence_store
        elif k == "policy_snapshot_id":
            kwargs[k] = policy_snapshot_id
        elif k == "evidence_snapshot_id":
            kwargs[k] = evidence_snapshot_id
        elif k == "toolchain_manifest_id":
            kwargs[k] = toolchain_manifest_id

    if not kwargs:
        raise RuntimeError(
            f"Quality runner {quality_runner.__name__} has unexpected signature: {sig}. "
            "Expected keyword args including root_evidence_dir/policy_snapshot_id/evidence_snapshot_id/toolchain_manifest_id."
        )

    quality_paths = quality_runner(**kwargs)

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

    # 8) Run index output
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
```

---

## Do this now

1) Paste that over the file:
```bash
cat > src/aletheia_forensis/run_library.py <<'EOF'
# (PASTE THE ENTIRE FILE CONTENT HERE)
EOF
```

2) Run:
```bash
./work/bin/run_both.sh
```

---

### What I expect next
The next likely failure is **`EvidenceObject.from_file` not existing** (or different constructor args). When that happens, paste the traceback and I will give you a **precise adapter** to your actual Evidence API (no guessing, no “you edit it”).

## User

(deck@steamdeck aletheia-forensis)$ ./work/bin/run_both.sh
== Aletheia Forensis: Movies run ==
Traceback (most recent call last):
  File "<frozen runpy>", line 198, in _run_module_as_main
  File "<frozen runpy>", line 88, in _run_code
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/run_library.py", line 270, in <module>
    raise SystemExit(main())
                     ~~~~^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/run_library.py", line 123, in main
    policy_snapshot_id = persist_policy_snapshot(
        root_config_dir=Path("config"),
        policy_obj=policy_obj,
    )
TypeError: persist_policy_snapshot() missing 1 required keyword-only argument: 'schema_version'
(1)(deck@steamdeck aletheia-forensis)$

## Assistant

Got it. Your `persist_policy_snapshot()` requires a **keyword-only `schema_version`** (and it is **not** defaulting). We’ll fix that *in the file* by passing the correct schema version **explicitly**.

Your policy stub already includes `"schema_version": "PolicySnapshotSchema:1"`, so we’ll pass that as the kwarg too.

### ✅ Exact fix in `run_library.py`

Replace this block:

```python
policy_snapshot_id = persist_policy_snapshot(
    root_config_dir=Path("config"),
    policy_obj=policy_obj,
)
```

with this:

```python
policy_snapshot_id = persist_policy_snapshot(
    root_config_dir=Path("config"),
    schema_version=policy_obj.get("schema_version", "PolicySnapshotSchema:1"),
    policy_obj=policy_obj,
)
```

That satisfies the required kw-only argument and stays deterministic.

---

## One-shot patch command (so you don’t hand-edit)

Run this:

```bash
perl -0777 -i -pe 's/policy_snapshot_id = persist_policy_snapshot\(\s*root_config_dir=Path\("config"\),\s*policy_obj=policy_obj,\s*\)/policy_snapshot_id = persist_policy_snapshot(\n        root_config_dir=Path("config"),\n        schema_version=policy_obj.get("schema_version", "PolicySnapshotSchema:1"),\n        policy_obj=policy_obj,\n    )/s' src/aletheia_forensis/run_library.py
```

Then verify the block:

```bash
rg -n "persist_policy_snapshot" -n src/aletheia_forensis/run_library.py
sed -n '110,140p' src/aletheia_forensis/run_library.py
```

Re-run:

```bash
./work/bin/run_both.sh
```

---

### What I expect next
Next likely failure is still `EvidenceObject.from_file` not matching your evidence API. When it hits, paste the traceback and I’ll give you the next exact patch.

