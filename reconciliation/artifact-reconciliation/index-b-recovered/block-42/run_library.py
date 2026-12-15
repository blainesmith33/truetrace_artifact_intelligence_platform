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
