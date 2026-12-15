# Eight original runner revisions and wrapper proposal

Historical source recovery, 2026-12-15. Raw: `TrueTrace/Aletheia Forensis b_ The Reel Forensics Engine – Project Index_697e5b61-fdf8-8325-b025-e8c78470ea2c.raw.json` (blob `f2a22740674ddd441b38b0634c16a8a7921464be`); Markdown blob `8dbb37cf2a8f3003b11a54cac8d24519d685c9d4`. Historical evidence only, not new authorization or runtime certification.

## Source assistant message `f3cf4d43-5852-4e7d-be60-aaad530904ff`

Great — ToolchainManifest is now **implemented + tested + green**, so the last real blocker to running on your library is the **run spine** (a top-level orchestrator module you can invoke).

Below is a **minimal, governance-clean `run_library.py`** you can drop in that:

- Builds + persists **PolicySnapshot** (assumes your policy snapshot persistence exists as `policy/snapshot_store.py`; if your function names differ, adjust the import lines only)
- Builds + persists **ToolchainManifest** (now real)
- Enumerates video files under `--root`
- Builds + persists **EvidenceSnapshot + EvidenceObjects** (assumes your Evidence subsystem provides snapshot + object persistence; again, adjust only import names if needed)
- Runs **Quality** via your existing snapshot runner
- Runs **Duplicate/Mislabel** via your dupe_mislabel pipeline objects (cluster + mislabel + correction plan)
- Writes a **run_index.json** into `work/runs/<run_id>/run_index.json`
- Never mutates your library (read-only), never applies plans (dry-run only)

Because your repo is not packaged, it’s invoked via `PYTHONPATH=src ... -m`.

---

# ✅ Create: `src/aletheia_forensis/run_library.py` (full file)

```python
from __future__ import annotations

import argparse
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Iterable, List, Tuple
import json

from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.ids.primitives import blake3_id

# Toolchain manifest (now implemented + tested)
from aletheia_forensis.toolchain.build import build_toolchain_manifest
from aletheia_forensis.toolchain.persist import persist_toolchain_manifest

# ---------------------------------------------------------------------
# NOTE:
# The imports below may need tiny adjustment to match your existing API
# names for policy/evidence runners/persist functions.
# Keep the run spine stable; only change imports + function names.
# ---------------------------------------------------------------------

# Policy snapshot
from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot  # type: ignore

# Evidence snapshot + evidence objects
from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot  # type: ignore
from aletheia_forensis.evidence.object import persist_evidence_object_immutable  # type: ignore
from aletheia_forensis.evidence.object import EvidenceObject  # type: ignore

# Identity objects (if you have a runner; otherwise skip identity persistence for now)
from aletheia_forensis.identity.build import build_identity_object  # type: ignore
from aletheia_forensis.identity.object import persist_identity_object_immutable  # type: ignore

# Quality runner
from aletheia_forensis.runners.quality_snapshot import run_quality_for_evidence_snapshot  # type: ignore

# Dupe/mislabel pipeline pieces
from aletheia_forensis.dupe_mislabel.duplicate_object import build_duplicate_object  # type: ignore
from aletheia_forensis.dupe_mislabel.duplicate_cluster import build_duplicate_clusters  # type: ignore
from aletheia_forensis.dupe_mislabel.mislabel_object import build_mislabel_object  # type: ignore
from aletheia_forensis.dupe_mislabel.correction_plan import build_correction_plan  # type: ignore


VIDEO_SUFFIXES = {".mkv", ".mp4", ".avi", ".mov", ".m4v", ".wmv", ".webm"}


@dataclass(frozen=True)
class RunResult:
    run_id: str
    run_dir: Path
    policy_snapshot_id: str
    toolchain_manifest_id: str
    evidence_snapshot_id: str
    evidence_object_ids: List[str]
    identity_object_ids: List[str]
    quality_object_paths: List[str]
    duplicate_cluster_ids: List[str]
    mislabel_object_ids: List[str]
    correction_plan_ids: List[str]


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def _list_video_files(root: Path) -> List[Path]:
    root = root.resolve()
    out: List[Path] = []
    for p in root.rglob("*"):
        if not p.is_file():
            continue
        if p.suffix.lower() in VIDEO_SUFFIXES:
            out.append(p)
    out.sort(key=lambda x: x.as_posix())
    return out


def _make_run_id(material: Dict[str, Any]) -> str:
    # Deterministic run ID based on stable run inputs; include timestamp separately in run_index.
    payload = b"RunIndex:v1\n" + canonical_json_bytes(material) + b"\n"
    return blake3_id(payload)


def _default_policy_stub() -> Dict[str, Any]:
    """
    Replace this with your real policy snapshot material if you already have it.
    This stub exists purely to unblock running the pipeline; it is still persisted
    as a PolicySnapshot (authoritative) so IDs are real.
    """
    return {"schema_version": "PolicySnapshotSchema:1", "settings": {}}


def main(argv: List[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="aletheia_forensis.run_library")
    ap.add_argument("--root", required=True, help="Root directory of the movie library to analyze (read-only).")
    ap.add_argument(
        "--evidence-store",
        default="evidence_store",
        help="Evidence store directory (default: ./evidence_store).",
    )
    ap.add_argument(
        "--work-dir",
        default="work",
        help="Work directory for run outputs (default: ./work).",
    )
    ap.add_argument(
        "--policy-json",
        default=None,
        help="Optional path to a policy snapshot JSON file. If omitted, a minimal stub policy is used.",
    )
    ap.add_argument(
        "--tool",
        action="append",
        default=[],
        help="Tool entry: name,version,binary_hash[,config_hash]. Can be repeated.",
    )

    args = ap.parse_args(argv)

    lib_root = Path(args.root).resolve()
    if not lib_root.exists() or not lib_root.is_dir():
        raise SystemExit(f"--root must be an existing directory: {lib_root}")

    evidence_store = Path(args.evidence_store).resolve()
    work_dir = Path(args.work_dir).resolve()

    # -----------------------------------------------------------------
    # 1) Policy Snapshot
    # -----------------------------------------------------------------
    if args.policy_json:
        policy_obj = json.loads(Path(args.policy_json).read_text(encoding="utf-8"))
    else:
        policy_obj = _default_policy_stub()

    policy_snapshot_id = persist_policy_snapshot(
        root_policy_dir=Path("config") / "policies",
        policy_obj=policy_obj,
    )

    # -----------------------------------------------------------------
    # 2) Toolchain Manifest (must be persisted; required by governance)
    # -----------------------------------------------------------------
    tools: List[Dict[str, Any]] = []
    for item in args.tool:
        parts = [p.strip() for p in item.split(",")]
        if len(parts) not in (3, 4):
            raise SystemExit("--tool must be: name,version,binary_hash[,config_hash]")
        t: Dict[str, Any] = {"name": parts[0], "version_string": parts[1], "binary_hash": parts[2]}
        t["config_hash"] = parts[3] if len(parts) == 4 else None
        tools.append(t)

    if not tools:
        # Minimal default toolset: you should pass real ones for real runs
        tools = [
            {"name": "ffprobe", "version_string": "unknown", "binary_hash": "blake3:" + ("0" * 64), "config_hash": None}
        ]

    toolchain_manifest = build_toolchain_manifest(
        policy_snapshot_id=policy_snapshot_id,
        tools=tools,
    )
    toolchain_manifest_path = persist_toolchain_manifest(
        root_evidence_dir=evidence_store,
        toolchain_manifest=toolchain_manifest,
    )
    toolchain_manifest_id = toolchain_manifest["toolchain_manifest_id"]

    # -----------------------------------------------------------------
    # 3) Enumerate files
    # -----------------------------------------------------------------
    files = _list_video_files(lib_root)
    if not files:
        raise SystemExit(f"No video files found under: {lib_root}")

    # -----------------------------------------------------------------
    # 4) Evidence Snapshot + Evidence Objects
    # -----------------------------------------------------------------
    file_entries: List[Tuple[str, int]] = []
    evidence_object_ids: List[str] = []

    # Persist snapshot first (expects file hashes already computed in your Evidence subsystem design).
    # If your persist_evidence_snapshot expects different structure, adjust here.
    evidence_snapshot = persist_evidence_snapshot(
        root_evidence_dir=evidence_store,
        policy_snapshot_id=policy_snapshot_id,
        extractors=[],  # Your real pipeline will include extractor provenance records.
        files=[],       # Your Evidence subsystem likely fills this with (file_id, size) tuples.
    )
    evidence_snapshot_id = evidence_snapshot["evidence_snapshot_id"]

    # Build/persist EvidenceObject for each file (this assumes your EvidenceObject builder can take a file path)
    # If your EvidenceObject is built elsewhere, adjust accordingly.
    for p in files:
        eo = EvidenceObject.from_file(  # type: ignore[attr-defined]
            path=p,
            policy_snapshot_id=policy_snapshot_id,
            evidence_snapshot_id=evidence_snapshot_id,
            toolchain_manifest_id=toolchain_manifest_id,
        )
        eo_path = persist_evidence_object_immutable(root_evidence_dir=evidence_store, evidence_object=eo)
        evidence_object_ids.append(eo.evidence_object_id)  # type: ignore[attr-defined]

    # -----------------------------------------------------------------
    # 5) Identity Objects
    # -----------------------------------------------------------------
    identity_object_ids: List[str] = []
    # If you don’t have a filesystem-driven identity extraction yet, you may need to
    # provide identity seeds another way. This is a placeholder that can be wired
    # once your identity builder inputs are finalized for real library runs.
    for eo_id in evidence_object_ids:
        # This assumes you can build identity from EvidenceObject id; adjust as needed.
        ident = build_identity_object(
            policy_snapshot_id=policy_snapshot_id,
            evidence_snapshot_id=evidence_snapshot_id,
            toolchain_manifest_id=toolchain_manifest_id,
            evidence_object_id=eo_id,
        )
        ipath = persist_identity_object_immutable(root_evidence_dir=evidence_store, identity_object=ident)
        identity_object_ids.append(ident["identity_object_id"])

    # -----------------------------------------------------------------
    # 6) Quality Snapshot Runner
    # -----------------------------------------------------------------
    quality_paths = run_quality_for_evidence_snapshot(
        root_evidence_dir=evidence_store,
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
    )

    # -----------------------------------------------------------------
    # 7) Dupe/Mislabel Detection → Correction Plans (dry-run)
    # -----------------------------------------------------------------
    duplicate_objs = []
    for eo_id in evidence_object_ids:
        duplicate_objs.append(
            build_duplicate_object(
                policy_snapshot_id=policy_snapshot_id,
                evidence_snapshot_id=evidence_snapshot_id,
                toolchain_manifest_id=toolchain_manifest_id,
                evidence_object_id=eo_id,
            )
        )

    clusters = build_duplicate_clusters(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
        duplicates=duplicate_objs,
    )
    duplicate_cluster_ids = [c["duplicate_cluster_id"] for c in clusters]

    mislabels = []
    for io_id in identity_object_ids:
        mislabels.append(
            build_mislabel_object(
                policy_snapshot_id=policy_snapshot_id,
                evidence_snapshot_id=evidence_snapshot_id,
                toolchain_manifest_id=toolchain_manifest_id,
                identity_object_id=io_id,
            )
        )
    mislabel_object_ids = [m["mislabel_object_id"] for m in mislabels]

    plans = []
    for cluster in clusters:
        plans.append(
            build_correction_plan(
                policy_snapshot_id=policy_snapshot_id,
                evidence_snapshot_id=evidence_snapshot_id,
                toolchain_manifest_id=toolchain_manifest_id,
                duplicate_cluster=cluster,
                mislabels=mislabels,
            )
        )
    correction_plan_ids = [p["correction_plan_id"] for p in plans]

    # -----------------------------------------------------------------
    # 8) Persist a run index (work/ output)
    # -----------------------------------------------------------------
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

# Two immediate realities (so you don’t waste time)

### A) Your Evidence / Identity builders are probably not *actually* `EvidenceObject.from_file(...)`
I used that as a placeholder in the run spine because I can’t see your EvidenceObject API from here. You will almost certainly need to adjust those **few lines** to match your real constructors/builders.

### B) ToolchainManifest persistence is write-once
So for real runs, you want `build_toolchain_manifest()` to either:
- reuse the existing manifest bytes if it exists (read + return path), or
- generate `created_utc` only once and then treat the manifest as fixed for that `(policy_snapshot_id + platform + tools)` core.

Your current persistence is correct (collision is a hard fail). The run spine will only persist once per unique core.

---

# What to do next (fastest path)
1) Create the file above: `src/aletheia_forensis/run_library.py`
2) Run:
   ```bash
   PYTHONPATH=src .venv/bin/python -m aletheia_forensis.run_library --root /path/to/movies
   ```
3) If you hit import/name mismatches (likely), paste the traceback **top 30 lines** and we’ll adjust imports + the 2–3 builder calls to match your implemented APIs.

Once it runs end-to-end, you’ll have your first “real library dry forensic run” milestone.

---

## Source assistant message `22fb3599-2bf7-4d5b-99a9-ce5b8533a968`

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

---

## Source assistant message `ee93e2e3-476f-4fa0-baf5-b509eb3affdb`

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

---

## Source assistant message `a9a80d41-ad84-4e84-a761-90adea3f85df`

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

---

## Source assistant message `dcafc197-b9b7-4ea6-b6c4-eec6972bbb7e`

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

---

## Source assistant message `075144b8-e7dc-40d4-9010-569acc834dca`

You’re right to push back. Here is a **full, clean replacement** for **`src/aletheia_forensis/run_library.py`** that fixes the current failure by passing the required kw-only **`schema_version`** to `persist_policy_snapshot()` — and also hardens the runner spine so you don’t keep hitting “wrong function name / wrong signature” landmines.

This version additionally:
- Builds a real `files=[(file_id, byte_size), ...]` list for `persist_evidence_snapshot()` (using your already-locked `compute_file_id()`).
- Dynamically resolves:
  - the **quality snapshot runner** (as before)
  - the **EvidenceObject builder** (instead of assuming `EvidenceObject.from_file` exists)
- Fails *loudly and informatively* if your evidence API differs, listing available symbols.

Copy/paste **this entire file** over your existing `run_library.py`.

---

## ✅ FULL REPLACEMENT: `src/aletheia_forensis/run_library.py`

```python
from __future__ import annotations

import argparse
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Callable, Iterable, Tuple
import inspect
import json

from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.ids.primitives import blake3_id, compute_file_id

from aletheia_forensis.toolchain.build import build_toolchain_manifest
from aletheia_forensis.toolchain.persist import persist_toolchain_manifest

from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot  # type: ignore
from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot  # type: ignore
from aletheia_forensis.evidence.object import persist_evidence_object_immutable  # type: ignore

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


def _resolve_evidence_object_builder() -> Callable[..., Any]:
    """
    Resolve an EvidenceObject builder without assuming a specific API name.

    Tries, in order:
      1) EvidenceObject.from_file (classmethod)
      2) evidence.object.build_* function
      3) evidence.object.make_* function

    Returns a callable that can be invoked with keyword args.
    """
    modname = "aletheia_forensis.evidence.object"
    m = __import__(modname, fromlist=["*"])
    public = {k: v for k, v in m.__dict__.items() if not k.startswith("_")}

    # 1) EvidenceObject.from_file
    EvidenceObject = public.get("EvidenceObject")
    if EvidenceObject is not None and hasattr(EvidenceObject, "from_file"):
        fn = getattr(EvidenceObject, "from_file")
        if callable(fn):
            return fn

    # 2) build_* candidates
    build_candidates: List[Callable[..., Any]] = []
    for name, obj in public.items():
        if callable(obj):
            lname = name.lower()
            if lname.startswith("build_") and ("evidence" in lname) and ("object" in lname):
                build_candidates.append(obj)

    # 3) make_* candidates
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
    """
    Call a function with only the kwargs it supports (by signature).
    Hard-fails if no kwargs match (meaning we guessed wrong or signature is unexpected).
    """
    sig = inspect.signature(fn)
    accepted = set(sig.parameters.keys())

    filtered = {k: v for k, v in kwargs.items() if k in accepted}
    if not filtered:
        raise RuntimeError(
            f"Callable {getattr(fn, '__name__', repr(fn))} has unexpected signature: {sig}. "
            f"Provided keys: {sorted(kwargs.keys())}"
        )
    return fn(**filtered)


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

    policy_schema_version = policy_obj.get("schema_version", "PolicySnapshotSchema:1")

    policy_snapshot_id = persist_policy_snapshot(
        root_config_dir=Path("config"),
        schema_version=policy_schema_version,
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
        # Placeholder entry; replace with real hashes when you wire tool hashing.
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

    # 4) Evidence snapshot files list (authoritative file_id == file_hash)
    file_entries: List[Tuple[str, int]] = []
    for p in files:
        fid, size = compute_file_id(p)
        file_entries.append((fid, size))

    # 5) Evidence snapshot
    evidence_snapshot = persist_evidence_snapshot(
        root_evidence_dir=evidence_store,
        policy_snapshot_id=policy_snapshot_id,
        extractors=[],
        files=file_entries,
    )
    evidence_snapshot_id = evidence_snapshot["evidence_snapshot_id"]

    # 6) Evidence objects
    evidence_object_builder = _resolve_evidence_object_builder()
    evidence_object_ids: List[str] = []

    for p in files:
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

        # Try common attribute / dict shapes
        eo_id = getattr(eo, "evidence_object_id", None)
        if eo_id is None and isinstance(eo, dict):
            eo_id = eo.get("evidence_object_id")

        if not isinstance(eo_id, str):
            raise RuntimeError(
                "Could not determine evidence_object_id from built EvidenceObject. "
                f"type={type(eo)} keys={(list(eo.keys()) if isinstance(eo, dict) else 'n/a')}"
            )

        evidence_object_ids.append(eo_id)

    # 7) Quality runner
    quality_runner = _resolve_quality_runner()
    quality_paths = _call_with_supported_kwargs(
        quality_runner,
        root_evidence_dir=evidence_store,
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
    )

    # 8) Duplicate clustering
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

## Run it

```bash
./work/bin/run_both.sh
```

### What will happen next
If your Evidence subsystem doesn’t expose an EvidenceObject builder that matches `path/file_path/...` inputs, this file will now fail with a **single, explicit error** listing the available evidence.object symbols — and then I’ll give you the next **full-file replacement** (still no “you edit it”).

---

## Source assistant message `d438015f-b505-4218-9dd0-f8d473230805`

Yep — this error is **100% on me**: your `persist_policy_snapshot()` does **not** return a `policy_snapshot_id` string. It returns a **`PolicySnapshotRecord`** object, and that object is getting stuffed into the toolchain manifest core — which then explodes canonical JSON (correctly) because dataclass/record types are forbidden.

So the fix is: **accept either return shape**, and always extract the **string ID** before passing it anywhere.

Below is a **full-file replacement** for `src/aletheia_forensis/run_library.py` that:

- ✅ Extracts `policy_snapshot_id` from `persist_policy_snapshot()` no matter whether it returns:
  - a string id
  - a dict with `policy_snapshot_id`
  - a record/dataclass with `.policy_snapshot_id`
- ✅ Keeps your required `schema_version=` kw-only argument
- ✅ Leaves everything else as-is

Copy/paste this entire file over your current one.

---

## ✅ FULL REPLACEMENT: `src/aletheia_forensis/run_library.py`

```python
from __future__ import annotations

import argparse
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Callable, Tuple
import inspect
import json

from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.ids.primitives import blake3_id, compute_file_id

from aletheia_forensis.toolchain.build import build_toolchain_manifest
from aletheia_forensis.toolchain.persist import persist_toolchain_manifest

from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot  # type: ignore
from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot  # type: ignore
from aletheia_forensis.evidence.object import persist_evidence_object_immutable  # type: ignore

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


def _extract_id(x: Any, *, key: str) -> str:
    """
    Extract a blake3:<hex> ID from common return shapes:
      - direct string
      - dict with key
      - object with attribute key
    """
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

    policy_schema_version = policy_obj.get("schema_version", "PolicySnapshotSchema:1")

    policy_record = persist_policy_snapshot(
        root_config_dir=Path("config"),
        schema_version=policy_schema_version,
        policy_obj=policy_obj,
    )
    policy_snapshot_id = _extract_id(policy_record, key="policy_snapshot_id")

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

    # 4) Evidence snapshot files list
    file_entries: List[Tuple[str, int]] = []
    for p in files:
        fid, size = compute_file_id(p)
        file_entries.append((fid, size))

    # 5) Evidence snapshot
    evidence_snapshot = persist_evidence_snapshot(
        root_evidence_dir=evidence_store,
        policy_snapshot_id=policy_snapshot_id,
        extractors=[],
        files=file_entries,
    )
    evidence_snapshot_id = _extract_id(evidence_snapshot, key="evidence_snapshot_id")

    # 6) Evidence objects
    evidence_object_builder = _resolve_evidence_object_builder()
    evidence_object_ids: List[str] = []

    for p in files:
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
            raise RuntimeError(
                "Could not determine evidence_object_id from built EvidenceObject. "
                f"type={type(eo)} keys={(list(eo.keys()) if isinstance(eo, dict) else 'n/a')}"
            )

        evidence_object_ids.append(eo_id)

    # 7) Quality runner
    quality_runner = _resolve_quality_runner()
    quality_paths = _call_with_supported_kwargs(
        quality_runner,
        root_evidence_dir=evidence_store,
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
    )

    # 8) Duplicate clustering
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

### Now run

```bash
./work/bin/run_both.sh
```

**Next expected break:** evidence object construction (if your evidence builder signature differs). When it fails, paste the traceback — and I’ll give you the next **full replacement** again (no editing on your side).

---

## Source assistant message `46df7cfd-aa73-4109-b11a-695ffaae6826`

Absolutely. You can add **progress + current file + % + spinner** with **zero extra dependencies**, and it won’t affect determinism (it’s just stdout/stderr).

Below is a **full replacement** for `src/aletheia_forensis/run_library.py` based on the last working version, with:

- **Live progress line** (same-line update): `[#/N] (xx.x%) <spinner> <stage>: <file>`
- **Spinner** that ticks each file
- **Stage banners** so you know what phase you’re in
- Writes progress to **stderr** so your final `RUN_OK` output stays clean

Copy/paste the whole file.

---

## ✅ FULL REPLACEMENT: `src/aletheia_forensis/run_library.py` (with progress + spinner)

```python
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

from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot  # type: ignore
from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot  # type: ignore
from aletheia_forensis.evidence.object import persist_evidence_object_immutable  # type: ignore

from aletheia_forensis.dupe_mislabel.duplicate_object import build_duplicate_object  # type: ignore
from aletheia_forensis.dupe_mislabel.duplicate_cluster import build_duplicate_clusters  # type: ignore


VIDEO_SUFFIXES = {".mkv", ".mp4", ".avi", ".mov", ".m4v", ".wmv", ".webm"}


# ----------------------------
# Progress / UX helpers
# ----------------------------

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
    # overwrite same line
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
    """
    Extract a blake3:<hex> ID from common return shapes:
      - direct string
      - dict with key
      - object with attribute key
    """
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
    toolchain_manifest_path = persist_toolchain_manifest(
        root_evidence_dir=evidence_store,
        toolchain_manifest=toolchain_manifest,
    )
    toolchain_manifest_id = toolchain_manifest["toolchain_manifest_id"]
    _eprint(f"toolchain_manifest_id: {toolchain_manifest_id}")
    _eprint(f"toolchain_manifest_path: {toolchain_manifest_path}")

    # 3) Enumerate files
    _eprint("== Stage 3/6: enumerate files ==")
    files = _list_video_files(lib_root)
    if not files:
        raise SystemExit(f"No video files found under: {lib_root}")
    _eprint(f"files_found: {len(files)}")

    # 4) Compute file_ids (hash bytes) for evidence snapshot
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

    _eprint("  - running quality snapshot runner (this may take a while; progress depends on runner)")
    quality_runner = _resolve_quality_runner()
    quality_paths = _call_with_supported_kwargs(
        quality_runner,
        root_evidence_dir=evidence_store,
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
    )
    qn = len(quality_paths or [])
    _eprint(f"  - quality_done: {qn}")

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
```

---

### Notes on what you’ll see
- While hashing, you’ll see a live line like:
  ` [  123/  912] ( 13.49%) / hash: /run/media/deck/20 TB/Movies/...`
- Same for EvidenceObject creation and DuplicateObject building.
- Quality runner progress depends on whether your quality runner itself prints progress. This wrapper can’t know per-file internals unless the runner exposes hooks — but we still clearly show “now in quality stage”.

If you paste a snippet of your **quality snapshot runner** (`src/aletheia_forensis/runners/quality_snapshot.py`), I can also add **per-evidence-object progress** inside it the same way.

---

## Source assistant message `d14364a5-b0ed-4979-85ae-3d961f9f78c0`

That collision is happening because you already have a **ToolchainManifest** persisted at that ID, but the one we just built has **different bytes** (most commonly because `created_utc` and/or `platform_fingerprint` differ, while the ID computation is stable across those in your current implementation). Your persistence layer is doing the right thing: **write-once** and **hard-fail on differing bytes**.

So the runner must become “collision-aware”:

- **Never overwrite** an existing manifest.
- If persist throws a collision, **load the existing manifest JSON from disk** and proceed using it.
- Print a clear message so you know what happened.

Below is a **full replacement** of `src/aletheia_forensis/run_library.py` (includes the progress/spinner changes + fixes this collision case).

---

## ✅ FULL REPLACEMENT: `src/aletheia_forensis/run_library.py`

```python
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
```

---

### Why this is the correct behavior
- Your store is **immutable**. A collision means “same claimed ID, different bytes” → **we must not write**.
- The runner therefore treats the already-persisted manifest as authoritative and continues using it.
- This makes repeated runs safe and prevents your evidence store from ever being mutated.

Run again:

```bash
./work/bin/run_both.sh
```

If it trips next inside **EvidenceObject builder** or **quality runner** (common signature mismatch), paste the traceback and I’ll drop another full replacement.
