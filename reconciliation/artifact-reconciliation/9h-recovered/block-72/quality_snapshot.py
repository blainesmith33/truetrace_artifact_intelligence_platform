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
        kwargs: Dict[str, Any] = {
            "policy_snapshot": policy_snapshot,
            "evidence_object": ev,
        }

        needs_new = any(
            k in params
            for k in (
                "evidence_object_id",
                "evidence_snapshot_id",
                "policy_snapshot_id",
                "determinism_envelope",
            )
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


def _id_to_filename(x: str) -> str:
    return x.replace(":", "_")


def _load_json(path: Path) -> dict:
    obj = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(obj, dict):
        raise ValueError(f"Expected JSON object at {path}")
    return obj


def _policy_snapshot_path(repo_root: Path, policy_snapshot_id: str) -> Path:
    hexv = policy_snapshot_id.split(":", 1)[1]
    return repo_root / "config" / "policies" / "snapshots" / "blake3" / f"blake3_{hexv}.json"


def _evidence_snapshot_path(repo_root: Path, evidence_snapshot_id: str) -> Path:
    hexv = evidence_snapshot_id.split(":", 1)[1]
    return repo_root / "evidence_store" / "snapshots" / "blake3" / f"blake3_{hexv}.json"


def _iter_evidence_objects(repo_root: Path) -> Iterable[dict]:
    root = repo_root / "evidence_store" / "objects" / "blake3"
    if not root.exists():
        return []
    for p in root.rglob("*.json"):
        try:
            obj = json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            continue
        if isinstance(obj, dict):
            yield obj


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="python -m aletheia_forensis.runners.quality_snapshot")
    ap.add_argument("root_evidence_dir", help="Target root directory for persisted QualityObjects")
    ap.add_argument("--repo-root", required=True, help="Repo root containing config/ and evidence_store/")
    ap.add_argument("--policy-snapshot-id", required=True, help="Policy snapshot id (e.g. blake3:<hex>)")
    ap.add_argument("--evidence-snapshot-id", required=True, help="Evidence snapshot id (e.g. blake3:<hex>)")
    ap.add_argument("--print-paths", action="store_true", help="Print persisted paths (one per line)")
    args = ap.parse_args(argv)

    repo_root = Path(args.repo_root)
    out_root = Path(args.root_evidence_dir)

    policy_snapshot_id = args.policy_snapshot_id
    evidence_snapshot_id = args.evidence_snapshot_id

    try:
        policy_path = _policy_snapshot_path(repo_root, policy_snapshot_id)
        snap_path = _evidence_snapshot_path(repo_root, evidence_snapshot_id)

        policy_record = _load_json(policy_path)
        snap_record = _load_json(snap_path)

        # Sanity check: enforce requested IDs match file contents
        if policy_record.get("policy_snapshot_id") != policy_snapshot_id:
            raise ValueError("policy snapshot id mismatch (file content does not match requested id)")
        if snap_record.get("evidence_snapshot_id") != evidence_snapshot_id:
            raise ValueError("evidence snapshot id mismatch (file content does not match requested id)")

        # EvidenceSnapshotSchema:1 has: files: [{file_id, byte_size}, ...]
        files = snap_record.get("files")
        if not isinstance(files, list):
            raise ValueError("evidence snapshot missing/invalid 'files' list")
        file_hashes = set()
        for f in files:
            if isinstance(f, dict):
                fid = f.get("file_id")
                if isinstance(fid, str) and fid:
                    file_hashes.add(fid)

        if not file_hashes:
            raise ValueError("evidence snapshot has no file_ids")

        matched: list[dict] = []
        for ev in _iter_evidence_objects(repo_root):
            if ev.get("object_type") != "EvidenceObject":
                continue
            if ev.get("evidence_snapshot_id") != evidence_snapshot_id:
                continue
            if ev.get("file_hash") not in file_hashes:
                continue
            matched.append(ev)

        if not matched:
            raise ValueError("No matching EvidenceObjects found for evidence_snapshot_id + file set")

        out_paths = run_quality_snapshot(
            root_evidence_dir=out_root,
            policy_snapshot=policy_record,
            evidence_objects=matched,
        )

        if args.print_paths:
            for p in out_paths:
                print(str(p))

        return 0
    except Exception as e:
        print(f"QUALITY_SNAPSHOT_ERROR: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
