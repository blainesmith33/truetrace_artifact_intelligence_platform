from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, Iterable, List
import argparse
import inspect
import json
import sys


def run_quality_snapshot(
    *,
    root_evidence_dir: Path,
    policy_snapshot: Any,
    evidence_objects: Iterable[Any],
) -> List[Path]:
    """
    Snapshot-level Quality runner (non-authoritative orchestration).

    CRITICAL: This runner stays permissive for dev harnesses/tests.
    It adapts to the current build_quality_object signature instead of enforcing
    a single strict input shape.

    - If build_quality_object only accepts (policy_snapshot, evidence_object) (legacy),
      we call it that way (this is what test_quality_snapshot_runner monkeypatches).
    - If it requires the newer explicit-id/determinism args, we provide them from
      dict-like EvidenceObjects and dict-like PolicySnapshot records.
    """
    from aletheia_forensis.quality.build import build_quality_object  # type: ignore
    from aletheia_forensis.quality.persist import persist_quality_object  # type: ignore
    from aletheia_forensis.quality.schema import QUALITY_SCHEMA_VERSION  # type: ignore

    sig = inspect.signature(build_quality_object)
    params = set(sig.parameters.keys())

    out: List[Path] = []

    for ev in evidence_objects:
        # Always pass the stable minimal args first.
        kwargs: Dict[str, Any] = {
            "policy_snapshot": policy_snapshot,
            "evidence_object": ev,
        }

        # If the builder expects the new explicit fields, we must be able to derive them
        # from authoritative dict artifacts.
        needs_new = any(
            k in params
            for k in ("evidence_object_id", "evidence_snapshot_id", "policy_snapshot_id", "determinism_envelope")
        )

        if needs_new:
            if not isinstance(policy_snapshot, dict):
                raise ValueError(
                    "quality.build.build_quality_object requires dict policy_snapshot with policy_snapshot_id"
                )
            policy_snapshot_id = policy_snapshot.get("policy_snapshot_id")
            if not isinstance(policy_snapshot_id, str) or not policy_snapshot_id:
                raise ValueError("policy_snapshot missing/invalid 'policy_snapshot_id'")

            if not isinstance(ev, dict):
                raise ValueError("quality.build.build_quality_object requires dict evidence_object with ids")

            evidence_object_id = ev.get("evidence_object_id")
            evidence_snapshot_id = ev.get("evidence_snapshot_id")
            if not isinstance(evidence_object_id, str) or not evidence_object_id:
                raise ValueError("evidence_object missing/invalid 'evidence_object_id'")
            if not isinstance(evidence_snapshot_id, str) or not evidence_snapshot_id:
                raise ValueError("evidence_object missing/invalid 'evidence_snapshot_id'")

            determinism_envelope: Dict[str, Any] = {
                "file_hash": ev.get("file_hash"),
                "extractor_binary_hash": ev.get("extractor_binary_hash"),
                "extractor_config_hash": ev.get("extractor_config_hash"),
                "schema_version": QUALITY_SCHEMA_VERSION,
                "policy_snapshot_id": policy_snapshot_id,
                "evidence_snapshot_id": evidence_snapshot_id,
                "model_hash": None,
                "advisory_retrieval_set_id": None,
            }

            # Only provide kwargs that the builder actually accepts.
            if "evidence_object_id" in params:
                kwargs["evidence_object_id"] = evidence_object_id
            if "evidence_snapshot_id" in params:
                kwargs["evidence_snapshot_id"] = evidence_snapshot_id
            if "policy_snapshot_id" in params:
                kwargs["policy_snapshot_id"] = policy_snapshot_id
            if "determinism_envelope" in params:
                kwargs["determinism_envelope"] = determinism_envelope

        qo = build_quality_object(**kwargs)
        p = persist_quality_object(root_evidence_dir=root_evidence_dir, quality_object=qo)
        out.append(p)

    return out


def _load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _policy_snapshot_path(repo_root: Path, policy_snapshot_id: str) -> Path:
    hexv = policy_snapshot_id.split(":", 1)[1]
    return repo_root / "config" / "policies" / "snapshots" / "blake3" / f"blake3_{hexv}.json"


def _evidence_snapshot_path(repo_root: Path, evidence_snapshot_id: str) -> Path:
    hexv = evidence_snapshot_id.split(":", 1)[1]
    return repo_root / "evidence_store" / "snapshots" / "blake3" / f"blake3_{hexv}.json"


def _collect_evidence_objects_for_snapshot(repo_root: Path, evidence_snapshot_id: str) -> list[dict]:
    """
    EvidenceSnapshotSchema:1 stores only file hashes in snap['files'].
    EvidenceObjects live in evidence_store/objects/blake3/** and are keyed by:
      - object_type == "EvidenceObject"
      - evidence_snapshot_id == <target>
      - file_hash in snapshot.files[*].file_id
    """
    snap = _load_json(_evidence_snapshot_path(repo_root, evidence_snapshot_id))
    file_hashes = {f["file_id"] for f in snap.get("files", []) if isinstance(f, dict) and "file_id" in f}

    objects_root = repo_root / "evidence_store" / "objects" / "blake3"
    out: list[dict] = []
    for p in objects_root.rglob("*.json"):
        obj = _load_json(p)
        if not isinstance(obj, dict):
            continue
        if obj.get("object_type") != "EvidenceObject":
            continue
        if obj.get("evidence_snapshot_id") != evidence_snapshot_id:
            continue
        if obj.get("file_hash") not in file_hashes:
            continue
        out.append(obj)
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        prog="python -m aletheia_forensis.runners.quality_snapshot",
        description="Run Quality assessment for an evidence snapshot and persist QualityObjects under the given root.",
    )
    ap.add_argument("root_evidence_dir", type=Path, help="Root evidence directory (e.g., /run/media/.../diagnosis_test)")
    ap.add_argument("--repo-root", type=Path, default=Path.cwd(), help="Repository root (default: CWD)")
    ap.add_argument("--policy-snapshot-id", required=True, help="Policy snapshot id (blake3:<hex>)")
    ap.add_argument("--evidence-snapshot-id", required=False, help="Evidence snapshot id (blake3:<hex>). If omitted, uses the one stored in the evidence snapshot file is not possible; so this should normally be provided.")
    ap.add_argument("--print-paths", action="store_true", help="Print persisted output paths to stdout")
    args = ap.parse_args(argv)

    repo_root = args.repo_root.resolve()
    root_evidence_dir = args.root_evidence_dir

    policy = _load_json(_policy_snapshot_path(repo_root, args.policy_snapshot_id))

    if args.evidence_snapshot_id is None:
        ap.error("--evidence-snapshot-id is required (cannot infer safely from root_evidence_dir)")

    evidence_objects = _collect_evidence_objects_for_snapshot(repo_root, args.evidence_snapshot_id)

    out_paths = run_quality_snapshot(
        root_evidence_dir=root_evidence_dir,
        policy_snapshot=policy,
        evidence_objects=evidence_objects,
    )

    if args.print_paths:
        for p in out_paths:
            print(str(p))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
