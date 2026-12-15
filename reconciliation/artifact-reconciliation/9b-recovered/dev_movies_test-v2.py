from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
from typing import Any, Callable, Dict, Iterable, List, Mapping, Optional, Tuple

from blake3 import blake3

from aletheia_forensis.core.hashing import blake3_hash
from aletheia_forensis.evidence.object import EvidenceObject, persist_evidence_object_immutable
from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot
from aletheia_forensis.operator.build import build_doctor_report
from aletheia_forensis.operator.runner import run_operator
from aletheia_forensis.operator.validate import validate_doctor_report_dict
from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot
from aletheia_forensis.util.canonical_json import canonical_json_bytes


_VIDEO_EXTS = {
    ".mkv",
    ".mp4",
    ".avi",
    ".mov",
    ".m4v",
    ".wmv",
    ".flv",
    ".webm",
}

# Fixed, deterministic dev-only toolchain manifest id for this harness (non-path-like).
_TOOLCHAIN_MANIFEST_ID = "toolchain_dev_movies_test_v1"

# Operator schema constants (must match schemas).
_OPERATOR_SCOPE_SCHEMA_ID = "https://aletheia-forensis/schemas/operator/OperatorScopeSchema_1.json"
_DOCTOR_REPORT_SCHEMA_ID = "https://aletheia-forensis/schemas/operator/DoctorReportSchema_1.json"


def _iter_media_files(root: Path) -> Iterable[Path]:
    """
    Deterministic traversal:
    - Walk directory tree
    - Sort directories and files
    - Yield only known video extensions
    """
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames.sort()
        filenames.sort()
        for fn in filenames:
            p = Path(dirpath) / fn
            if p.suffix.lower() in _VIDEO_EXTS:
                yield p


def _blake3_file_streaming(path: Path, chunk_size: int = 1024 * 1024) -> str:
    """
    Deterministic streaming BLAKE3 hash of file contents.
    Returns: "blake3:<hex>"
    """
    h = blake3()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(chunk_size), b""):
            h.update(chunk)
    return f"blake3:{h.hexdigest()}"


def _atomic_write_bytes(path: Path, data: bytes) -> None:
    """
    Atomic write (best-effort cross-platform):
    write to sibling temp file, then replace.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    with tmp.open("wb") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)


def _persist_doctor_report(
    *,
    evidence_store_root: Path,
    report: Mapping[str, Any],
) -> Path:
    """
    Persist a DoctorReport as a canonical JSON artifact under evidence_store_root.

    NOTE: This is a dev harness persistence function. Operator code remains IO-free.
    """
    report_id = report.get("doctor_report_id")
    if not isinstance(report_id, str) or not report_id:
        raise ValueError("DoctorReport missing doctor_report_id")

    out_dir = evidence_store_root / "operator_reports"
    out_path = out_dir / f"{report_id}.json"

    # Canonical bytes for deterministic persisted content.
    payload = dict(report)
    data = canonical_json_bytes(payload) + b"\n"
    _atomic_write_bytes(out_path, data)
    return out_path


def _make_duplicate_doctor(
    *,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    toolchain_manifest_id: str,
    operator_scope: Dict[str, Any],
    input_artifact_ids: List[str],
    inputs: List[Dict[str, Any]],
    file_hash_to_evidence_object_ids: Dict[str, List[str]],
    file_hash_to_paths: Dict[str, List[str]],
) -> Callable[[Mapping[str, Any]], Mapping[str, Any]]:
    """
    Build a pure, IO-free doctor function that emits a DoctorReport dict.

    Authoritative decisions:
      - file_hash -> EvidenceObject IDs

    Descriptive explanation only:
      - filesystem paths (may contain / and \\)
    """

    def doctor(_: Mapping[str, Any]) -> Mapping[str, Any]:
        dup_hashes = [h for h, ps in file_hash_to_paths.items() if len(ps) > 1]

        findings: List[Dict[str, Any]] = []
        if dup_hashes:
            for h in sorted(dup_hashes):
                oids = sorted(file_hash_to_evidence_object_ids.get(h, []))
                if not oids:
                    findings.append(
                        {
                            "finding_code": "DUPLICATE_CONTENT_REF_MISSING",
                            "severity": "ACTIONABLE",
                            "stop_state": "HALT_STRUCTURAL",
                            "authoritative_refs": [evidence_snapshot_id],
                            "recommended_action": "INVESTIGATE_PIPELINE",
                            "explanation": f"Duplicate hash {h} detected, but no EvidenceObject IDs were bound.",
                        }
                    )
                    continue

                path_lines = "\n".join(f" - {p}" for p in sorted(file_hash_to_paths[h]))
                findings.append(
                    {
                        "finding_code": "DUPLICATE_CONTENT",
                        "severity": "ACTIONABLE",
                        "stop_state": "BLOCKED_HUMAN",
                        "authoritative_refs": oids,
                        "recommended_action": "REVIEW_DUPLICATES",
                        "explanation": (
                            f"Same file_hash detected at multiple paths.\n"
                            f"file_hash: {h}\n"
                            f"paths:\n{path_lines}"
                        ),
                    }
                )
        else:
            # Schema requires at least one finding.
            findings.append(
                {
                    "finding_code": "NO_DUPLICATES_DETECTED",
                    "severity": "INFO",
                    "stop_state": "RESOLVED",
                    "authoritative_refs": [evidence_snapshot_id],
                    "explanation": "No duplicate content detected by file_hash across scanned media files.",
                }
            )

        report: Dict[str, Any] = {
            "schema_id": _DOCTOR_REPORT_SCHEMA_ID,
            "schema_version": "1.0",
            "doctor_report_id": "dr_placeholder",
            "evidence_snapshot_id": evidence_snapshot_id,
            "policy_snapshot_id": policy_snapshot_id,
            "toolchain_manifest_id": toolchain_manifest_id,
            "operator_scope": dict(operator_scope),
            "inputs": list(inputs),
            "findings": findings,
            "determinism": {
                "input_artifact_ids": sorted(input_artifact_ids),
                "model_hash": None,
                "advisory_retrieval_set_id": None,
            },
        }

        built = build_doctor_report(report)
        validate_doctor_report_dict(built)
        return built

    return doctor


def main(argv: List[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        prog="dev_movies_test",
        description="Persist PolicySnapshot + EvidenceSnapshot + EvidenceObjects for a test movie folder.",
    )
    parser.add_argument(
        "--config-dir",
        type=str,
        default=None,
        help="Override config/ root (default: <repo>/config).",
    )
    parser.add_argument(
        "--evidence-dir",
        type=str,
        default=None,
        help="Override evidence_store/ root (default: <repo>/evidence_store).",
    )
    parser.add_argument(
        "movies_root",
        type=str,
        help="Path to your movies_test/ folder (or any small test folder).",
    )
    args = parser.parse_args(argv)

    movies_root = Path(args.movies_root).expanduser().resolve()
    if not movies_root.exists() or not movies_root.is_dir():
        raise SystemExit(f"movies_root must be an existing directory: {movies_root}")

    project_root = Path(__file__).resolve().parents[2]
    root_config_dir = (
        Path(args.config_dir).expanduser().resolve()
        if args.config_dir is not None
        else (project_root / "config")
    )
    root_evidence_dir = (
        Path(args.evidence_dir).expanduser().resolve()
        if args.evidence_dir is not None
        else (project_root / "evidence_store")
    )

    # 1) PolicySnapshot (idempotent)
    policy_obj = {
        "policy_snapshot_version": "1.0",
        "expected_probes": [],
        "notes": f"dev_movies_test: {movies_root}",
    }
    policy_rec = persist_policy_snapshot(
        root_config_dir=root_config_dir,
        schema_version="PolicySnapshotSchema:1",
        policy_obj=policy_obj,
    )

    # 2) Extractor provenance (local filesystem scanner)
    extractor_config_bytes = b"dev_movies_test:local_fs:v1"
    extractor = {
        "schema_version": "ExtractorProvenanceSchema:1",
        "extractor_name": "dev_movies_test_local_fs",
        "extractor_binary_hash": "blake3:" + ("0" * 64),
        "extractor_binary_hash_method": "manifest_v1",
        "extractor_config_hash": "blake3:" + blake3_hash(extractor_config_bytes),
    }

    # 3) Enumerate files and compute (file_hash, size)
    files: List[Tuple[str, int]] = []
    paths: List[Path] = []

    # Map file_hash -> list of paths (descriptive; for explanation only)
    by_hash: Dict[str, List[str]] = {}

    for p in _iter_media_files(movies_root):
        file_hash = _blake3_file_streaming(p)
        size = p.stat().st_size
        files.append((file_hash, size))
        paths.append(p)
        by_hash.setdefault(file_hash, []).append(str(p))

    if not files:
        raise SystemExit(f"No video files found under: {movies_root}")

    # 4) EvidenceSnapshot (idempotent)
    snap = persist_evidence_snapshot(
        root_evidence_dir=root_evidence_dir,
        policy_snapshot_id=policy_rec.policy_snapshot_id,
        extractors=[extractor],
        files=files,
    )

    # 5) EvidenceObjects (header-only, immutable persistence)
    persisted_paths: List[str] = []
    evidence_object_ids: List[str] = []
    file_hash_to_evidence_object_ids: Dict[str, List[str]] = {}

    for (file_hash, size), p in zip(files, paths):
        ev_obj = EvidenceObject.build(
            evidence_snapshot_id=snap["evidence_snapshot_id"],
            policy_snapshot_id=policy_rec.policy_snapshot_id,
            file_hash=file_hash,
            extractor_binary_hash=extractor["extractor_binary_hash"],
            extractor_config_hash=extractor["extractor_config_hash"],
            file_size=size,
        )
        out_path = persist_evidence_object_immutable(
            evidence_store_root=root_evidence_dir, obj=ev_obj
        )
        persisted_paths.append(str(out_path))
        evidence_object_ids.append(ev_obj.evidence_object_id)
        file_hash_to_evidence_object_ids.setdefault(file_hash, []).append(ev_obj.evidence_object_id)

    print("DEV_MOVIES_TEST_OK")
    print("movies_root:", str(movies_root))
    print("policy_snapshot_id:", policy_rec.policy_snapshot_id)
    print("evidence_snapshot_id:", snap["evidence_snapshot_id"])
    print("toolchain_manifest_id:", _TOOLCHAIN_MANIFEST_ID)
    print("num_files:", len(files))
    print("files (path | size | file_hash):")
    for (file_hash, size), p in zip(files, paths):
        print(f" - {p} | {size} | {file_hash}")

    # 6) Operator doctor report (IO-free): duplicates -> DoctorReport
    operator_scope = {
        "schema_id": _OPERATOR_SCOPE_SCHEMA_ID,
        "schema_version": "1.0",
        "identity_scope_ids": ["identity_scope_dev_movies_test"],
        "allowed_issue_types": ["DUPLICATE"],
    }

    inputs: List[Dict[str, Any]] = [
        {"artifact_id": snap["evidence_snapshot_id"], "schema_key": "evidence_snapshot", "authoritative": True},
        {"artifact_id": policy_rec.policy_snapshot_id, "schema_key": "policy_snapshot", "authoritative": True},
    ]
    for oid in sorted(evidence_object_ids):
        inputs.append({"artifact_id": oid, "schema_key": "evidence_object", "authoritative": True})

    input_artifact_ids = [i["artifact_id"] for i in inputs]

    doctor = _make_duplicate_doctor(
        evidence_snapshot_id=snap["evidence_snapshot_id"],
        policy_snapshot_id=policy_rec.policy_snapshot_id,
        toolchain_manifest_id=_TOOLCHAIN_MANIFEST_ID,
        operator_scope=operator_scope,
        input_artifact_ids=input_artifact_ids,
        inputs=inputs,
        file_hash_to_evidence_object_ids=file_hash_to_evidence_object_ids,
        file_hash_to_paths=by_hash,  # descriptive only
    )

    doctor_report = run_operator(operator_scope=operator_scope, doctor=doctor, advisory_packet=None)
    validate_doctor_report_dict(dict(doctor_report))

    report_path = _persist_doctor_report(evidence_store_root=root_evidence_dir, report=doctor_report)

    print("doctor_report_id:", doctor_report["doctor_report_id"])
    print("doctor_report_path:", str(report_path))
    print("doctor_findings:", len(doctor_report["findings"]))

    # Descriptive warning retained.
    dup_hashes = [h for h, ps in by_hash.items() if len(ps) > 1]
    if dup_hashes:
        print("WARNING: duplicate content detected (same file_hash at multiple paths):")
        for h in sorted(dup_hashes):
            print(f" - {h}")
            for pp in sorted(by_hash[h]):
                print(f"    * {pp}")

    print("evidence_object_ids:")
    for oid in evidence_object_ids:
        print(" -", oid)
    print("evidence_object_paths:")
    for p in persisted_paths:
        print(" -", p)


if __name__ == "__main__":
    main()
