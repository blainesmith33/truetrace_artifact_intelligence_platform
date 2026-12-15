# Raw JSON Fenced Payload Recovery — 9b

Source: `TrueTrace/9b. AI Operator _ Library Doctor_69812eb7-8824-8331-8fc7-bac55e04638a.raw.json`; conversation ID: `69812eb7-8824-8331-8fc7-bac55e04638a`.

Visible user/assistant/tool message text only. Internal thoughts/reasoning message types excluded. Original raw export unchanged. Credential-like pattern matches are redacted in this derivative; a match is a review lead, not proof of an actual secret.

- Fenced payloads: 32
- Redactions: 0
- Payloads remain historical candidates, not verified current implementation.

## Payload 1

- Message: `0211469d-55e9-4e33-a9dc-58513544224b` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
python -m json.tool src/aletheia_forensis/operator/schemas/DoctorReportSchema_1.json >/dev/null && echo "SCHEMA_JSON_OK"
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/operator/tests/test_doctor_report_schema.py

```

## Payload 2

- Message: `17f79275-0c46-48e3-a808-dd1c5612cf36` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/dev_movies_test.py`
- Redactions: 0

```python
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

```

## Payload 3

- Message: `17f79275-0c46-48e3-a808-dd1c5612cf36` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_dev_movies_test_doctor_report_persist.py`
- Redactions: 0

```python
from __future__ import annotations

import json
from pathlib import Path

from aletheia_forensis.dev_movies_test import main as dev_movies_test_main
from aletheia_forensis.operator.validate import validate_doctor_report_dict


def _write_bytes(p: Path, data: bytes) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(data)


def test_dev_movies_test_persists_doctor_report(tmp_path: Path) -> None:
    """
    Regression: dev_movies_test must persist a schema-valid DoctorReport artifact.

    - Uses temp config/evidence roots (no repo mutation)
    - Creates two byte-identical "videos" at different names (duplicate content)
    - Ensures exactly one doctor report is persisted and validates it
    """
    movies_root = tmp_path / "movies"
    config_dir = tmp_path / "config"
    evidence_dir = tmp_path / "evidence_store"

    movies_root.mkdir(parents=True, exist_ok=True)

    # Two duplicates + one unique
    dup_bytes = b"video-bytes-dup-1"
    uniq_bytes = b"video-bytes-uniq-1"

    _write_bytes(movies_root / "A.mkv", dup_bytes)
    _write_bytes(movies_root / "B.mkv", dup_bytes)
    _write_bytes(movies_root / "C.mp4", uniq_bytes)

    dev_movies_test_main(
        [
            "--config-dir",
            str(config_dir),
            "--evidence-dir",
            str(evidence_dir),
            str(movies_root),
        ]
    )

    report_dir = evidence_dir / "operator_reports"
    assert report_dir.exists()

    reports = sorted(report_dir.glob("dr_*.json"))
    assert len(reports) == 1

    obj = json.loads(reports[0].read_text(encoding="utf-8"))
    validate_doctor_report_dict(obj)

    # Must be a duplicate finding OR a structural halt if something is badly wrong.
    codes = {f["finding_code"] for f in obj.get("findings", [])}
    assert "DUPLICATE_CONTENT" in codes or "DUPLICATE_CONTENT_REF_MISSING" in codes

    # Ensure authoritative refs are not path-like (governance).
    for f in obj.get("findings", []):
        for r in f.get("authoritative_refs", []):
            assert "/" not in r and "\\" not in r

```

## Payload 4

- Message: `3639d888-b8ba-470d-b1ad-6d731ca589ae` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `dev_movies_test.py`
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m aletheia_forensis.dev_movies_test "/run/media/deck/20 TB/movies_test"

```

## Payload 5

- Message: `3ae10268-af31-47bc-b25c-108a90f6cd37` (assistant, channel final)
- Language: `markdown`
- Nearby path hints: `src/aletheia_forensis/operator/README.md`
- Redactions: 0

```markdown
# Operator Subsystem (Subsystem 9) — Live Regression Requirement

## Status
This directory implements the **AI Operator / Library Doctor** layer that consumes
authoritative forensic artifacts and emits non-authoritative diagnostics
(DoctorReports), which may later propose actions under governance.

## Mandatory Regression Gate (DO NOT SKIP)

**Unit tests are necessary but NOT sufficient** for Subsystem 9.

Before advancing any Operator changes, you MUST run the live filesystem harness:


```

## Payload 6

- Message: `3ae10268-af31-47bc-b25c-108a90f6cd37` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text

### Why this is mandatory
- Confirms **authoritative truth** is derived from file bytes (BLAKE3), not names.
- Proves determinism and snapshot binding against a real filesystem.
- Detects duplicate content and quality divergence under real conditions.
- Prevents regressions that synthetic tests cannot expose.

## Invariants Enforced
- Operator code remains **IO-free** (import-boundary enforced by tests).
- Descriptive data (paths, filenames) is used **only for explanation**.
- DoctorReports are:
  - schema-validated
  - snapshot-bound
  - deterministic
  - persisted immutably
- Any governance violation must **hard fail**.

## Advancement Rule
No Subsystem 9 work is considered complete unless:
1. Unit tests pass, **and**
2. The live harness above completes successfully and emits a persisted DoctorReport.

Failure to run the live harness invalidates the change.

```

## Payload 7

- Message: `54b4cf16-e187-4bc5-9fa6-e2179d5236d0` (assistant, channel final)
- Language: `python`
- Nearby path hints: `test_doctor_report_schema.py`, `src/aletheia_forensis/operator/tests/test_doctor_report_schema.py`
- Redactions: 0

```python
from __future__ import annotations

import pytest

from aletheia_forensis.operator.validate import validate_doctor_report_dict
from aletheia_forensis.schema.validate import SchemaError


def _valid_min_report() -> dict:
    return {
        "schema_id": "https://aletheia-forensis/schemas/operator/DoctorReportSchema_1.json",
        "schema_version": "1.0",
        "doctor_report_id": "dr_placeholder",
        "evidence_snapshot_id": "evsnap_1",
        "policy_snapshot_id": "polsnap_1",
        "toolchain_manifest_id": "toolchain_dev_movies_test_v1",
        "operator_scope": {
            "schema_id": "https://aletheia-forensis/schemas/operator/OperatorScopeSchema_1.json",
            "schema_version": "1.0",
            "identity_scope_ids": ["identity_scope_1"],
            "allowed_issue_types": ["DUPLICATE"],
        },
        "inputs": [
            {"artifact_id": "evsnap_1", "schema_key": "evidence_snapshot", "authoritative": True},
        ],
        "findings": [
            {
                "finding_code": "NO_DUPLICATES_DETECTED",
                "severity": "INFO",
                "stop_state": "RESOLVED",
                "authoritative_refs": ["evsnap_1"],
            }
        ],
        "determinism": {
            "input_artifact_ids": ["evsnap_1"],
            "model_hash": None,
            "advisory_retrieval_set_id": None,
        },
    }


def test_doctor_report_schema_accepts_min_valid_object() -> None:
    report = _valid_min_report()
    validate_doctor_report_dict(report)


def test_doctor_report_schema_rejects_missing_required_field() -> None:
    report = _valid_min_report()
    report.pop("toolchain_manifest_id", None)

    with pytest.raises((SchemaError, ValueError)):
        validate_doctor_report_dict(report)


def test_doctor_report_schema_rejects_invalid_stop_state() -> None:
    report = _valid_min_report()
    report["findings"][0]["stop_state"] = "NOT_A_REAL_STATE"

    with pytest.raises((SchemaError, ValueError)):
        validate_doctor_report_dict(report)


def test_doctor_report_schema_rejects_non_authoritative_inputs() -> None:
    report = _valid_min_report()
    report["inputs"][0]["authoritative"] = False

    with pytest.raises((SchemaError, ValueError)):
        validate_doctor_report_dict(report)

```

## Payload 8

- Message: `5585732e-9365-4aa2-b083-e980ceee760d` (assistant, channel final)
- Language: `python`
- Nearby path hints: `dev_movies_test.py`, `src/aletheia_forensis/runners/operator_reports.py`
- Redactions: 0

```python
from __future__ import annotations

import os
from pathlib import Path
from typing import Any, Mapping

from aletheia_forensis.util.canonical_json import canonical_json_bytes


class OperatorReportPersistError(RuntimeError):
    pass


def _atomic_write_bytes(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    with tmp.open("wb") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)


def persist_doctor_report(
    *,
    evidence_store_root: Path,
    report: Mapping[str, Any],
) -> Path:
    """
    Persist a DoctorReport JSON artifact under:
      <evidence_store_root>/operator_reports/<doctor_report_id>.json

    NOTE:
    - This is intentionally outside operator/ to preserve operator IO-free import boundary.
    - Persistence bytes are canonical JSON for determinism.
    """
    rid = report.get("doctor_report_id")
    if not isinstance(rid, str) or not rid:
        raise OperatorReportPersistError("DoctorReport missing doctor_report_id")

    out_dir = evidence_store_root / "operator_reports"
    out_path = out_dir / f"{rid}.json"

    data = canonical_json_bytes(dict(report)) + b"\n"
    _atomic_write_bytes(out_path, data)
    return out_path

```

## Payload 9

- Message: `5585732e-9365-4aa2-b083-e980ceee760d` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_operator_doctor_report_persist.py`
- Redactions: 0

```python
from __future__ import annotations

import json
from pathlib import Path

from aletheia_forensis.operator.build import build_doctor_report
from aletheia_forensis.operator.validate import validate_doctor_report_dict
from aletheia_forensis.runners.operator_reports import persist_doctor_report


def _base_report() -> dict:
    return {
        "schema_id": "https://aletheia-forensis/schemas/operator/DoctorReportSchema_1.json",
        "schema_version": "1.0",
        "doctor_report_id": "dr_placeholder",
        "evidence_snapshot_id": "evsnap_1",
        "policy_snapshot_id": "polsnap_1",
        "toolchain_manifest_id": "toolchain_dev_movies_test_v1",
        "operator_scope": {
            "schema_id": "https://aletheia-forensis/schemas/operator/OperatorScopeSchema_1.json",
            "schema_version": "1.0",
            "identity_scope_ids": ["id2", "id1"],
            "allowed_issue_types": ["DUPLICATE", "MISLABEL"],
        },
        "inputs": [
            {"artifact_id": "a2", "schema_key": "quality_object", "authoritative": True},
            {"artifact_id": "a1", "schema_key": "duplicate_cluster", "authoritative": True},
        ],
        "findings": [
            {
                "finding_code": "DUPLICATE_CONTENT",
                "severity": "ACTIONABLE",
                "stop_state": "BLOCKED_HUMAN",
                "authoritative_refs": ["r2", "r1"],
                "recommended_action": "REVIEW_DUPLICATES",
                "explanation": "explanation text (ignored by id surface)",
            }
        ],
        "determinism": {
            "input_artifact_ids": ["a2", "a1"],
            "model_hash": None,
            "advisory_retrieval_set_id": None,
        },
        "created_at": "2026-02-02T00:00:00Z",
    }


def test_persist_doctor_report_round_trip(tmp_path: Path) -> None:
    evidence_root = tmp_path / "evidence_store"

    built = build_doctor_report(_base_report())
    validate_doctor_report_dict(built)

    out_path = persist_doctor_report(evidence_store_root=evidence_root, report=built)

    assert out_path.exists()
    assert out_path.name == f"{built['doctor_report_id']}.json"
    assert out_path.parent.name == "operator_reports"

    loaded = json.loads(out_path.read_text(encoding="utf-8"))
    validate_doctor_report_dict(loaded)
    assert loaded["doctor_report_id"] == built["doctor_report_id"]

```

## Payload 10

- Message: `7c36bc64-0f14-4848-8e62-10197f12e53b` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
PROJECT CHARTER (AUTHORITATIVE)
────────────────────────────────────────

PROJECT NAME
Aletheia Forensis — The Reel Forensics Engine

VERSION
Core v1.0 (LOCKED)

STATUS
CORE FORENSIC SYSTEM COMPLETE, VERIFIED, AND FINAL

EFFECTIVE DATE
2026-02-01

────────────────────────────────────────
PURPOSE
────────────────────────────────────────

Aletheia Forensis is a forensic-quality system for determining truth,
correctness, and quality within a personal movie library.

It:
- derives truth from file bytes, not names
- detects duplicates, mislabels, and quality divergence
- produces deterministic, reviewable artifacts
- executes actions only under explicit governance

Accuracy, determinism, and human accountability
override convenience and automation.

────────────────────────────────────────
CORE GOVERNANCE (ALWAYS IN FORCE)
────────────────────────────────────────

- Authoritative vs Descriptive Data
  * Authoritative: file bytes, hashes, snapshots, artifact IDs
  * Descriptive: filenames, paths, folder names
  * Descriptive data MUST NOT influence decisions

- Determinism Envelope
  Outputs are deterministic only when:
    file_hash / file_bytes
    extractor_binary_hash
    extractor_config_hash
    schema_version
    policy_snapshot_id
    evidence_snapshot_id
    toolchain_manifest_id
    model_hash (if any)
    advisory_retrieval_set_id (if any)
  Any change = new artifact IDs

- Snapshot Binding
  Every artifact references immutable:
    evidence_snapshot_id
    policy_snapshot_id

- Stop-State Algebra (Authoritative Set)
  RESOLVED
  UNKNOWN
  UNKNOWN_PENDING
  BLOCKED_HUMAN
  CONFLICT
  HALT_CONFLICT
  HALT_STRUCTURAL

- Advisory Non-Authority
  Advisory data may explain only.
  It MUST NEVER influence authoritative decisions.

────────────────────────────────────────
SUBSYSTEM CONTEXT
────────────────────────────────────────

SUBSYSTEM: 9b — AI Operator / Library Doctor  
ROLE: IMPLEMENTATION + HARDENING (NO CORE DESIGN CHANGES)

Subsystem 9 consumes the *locked forensic core* and produces
non-authoritative diagnostics (DoctorReports).

Operator characteristics:
- IO-free core logic (enforced by import-boundary tests)
- Deterministic
- Snapshot-bound
- Produces DoctorReport artifacts
- Does NOT execute actions yet

────────────────────────────────────────
AUTHORITATIVE CURRENT STATE
────────────────────────────────────────

Core forensic subsystems:
- Evidence, Identity, Quality, Dupe/Mislabel: COMPLETE & LOCKED
- Safety / Approval: COMPLETE & LOCKED
- Termination / Governance: COMPLETE & LOCKED
- Advisory: COMPLETE, inert, locked

Operator groundwork:
- operator/ schemas, validation, IDs, determinism: COMPLETE
- DoctorReportSchema_1.json: VALID, JSON-only
- Deterministic DoctorReport ID construction implemented
- Operator import boundary enforced by tests
- DoctorReport persistence implemented outside operator/

Live harness:
- Canonical regression harness:
  /run/media/deck/20 TB/movies_test
- dev_movies_test.py:
  - walks real filesystem
  - hashes bytes with BLAKE3
  - persists PolicySnapshot
  - persists EvidenceSnapshot
  - persists immutable EvidenceObjects
  - builds DoctorReport via IO-free doctor
  - persists DoctorReport
- This harness is a **mandatory regression gate**

────────────────────────────────────────
WHAT HAS JUST BEEN ADDED (LAST STEPS)
────────────────────────────────────────

1) DoctorReport persistence
   - Canonical JSON
   - Immutable
   - Stored under evidence_store/operator_reports/

2) Live Doctor logic (IO-free):
   - DUPLICATE_CONTENT
     * authoritative: same file_hash
     * stop_state: BLOCKED_HUMAN
   - POSSIBLE_SAME_RUNTIME (NEW)
     * authoritative-derived via ffprobe runtime (from bytes)
     * different hashes, same runtime seconds
     * severity: WARNING
     * stop_state: UNKNOWN_PENDING
     * does NOT assert identity
   - Descriptive paths used ONLY in explanation text

3) Deterministic toolchain_manifest_id
   - Fixed dev-only value:
     toolchain_dev_movies_test_v1

4) Operator README
   - Live harness explicitly required
   - Unit tests alone are insufficient

────────────────────────────────────────
CURRENT ACTIVE WORK
────────────────────────────────────────

You are currently running:

PYTHONPATH=src .venv/bin/python -m aletheia_forensis.dev_movies_test "/run/media/deck/20 TB/movies_test"

This run should now:
- detect byte-identical duplicates
- detect same-runtime different-encode candidates
- emit a DoctorReport with >1 findings
- persist the DoctorReport
- print doctor_findings count

Expected outcome for current dataset:
- DUPLICATE_CONTENT for identical 10,000 BC files
- POSSIBLE_SAME_RUNTIME for the two Adjustment Bureau encodes

────────────────────────────────────────
STRICT CONTINUATION RULES FOR NEXT CHAT
────────────────────────────────────────

THIS IS A CONTINUATION, NOT A NEW TOPIC.

Rules:
- NO essays
- NO re-explaining the project
- NO speculative redesign
- ONE hardening step at a time
- Full-file replacements only when requested
- Treat live harness as authoritative proof
- If unsure, STOP and ask

This chat is deep in Subsystem 9b hardening.
Continue exactly where it left off.

────────────────────────────────────────
END HAND-OFF
────────────────────────────────────────

```

## Payload 11

- Message: `9f93eaf0-b13c-4580-aede-3cd671890bed` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/operator/validate.py`
- Redactions: 0

```python
from __future__ import annotations

from typing import Any, Dict, Iterable

from aletheia_forensis.schema.validate import validate_schema_strict


_STOP_STATES = {
    "RESOLVED",
    "UNKNOWN",
    "UNKNOWN_PENDING",
    "BLOCKED_HUMAN",
    "CONFLICT",
    "HALT_CONFLICT",
    "HALT_STRUCTURAL",
}


def _reject_path_like(values: Iterable[str], field: str) -> None:
    for v in values:
        if "/" in v or "\\" in v:
            raise ValueError(f"{field}: filesystem/path-like value is forbidden: {v!r}")


def validate_operator_scope_dict(scope: Dict[str, Any]) -> None:
    validate_schema_strict("operator_scope", scope)

    ids = scope.get("identity_scope_ids", [])
    issues = scope.get("allowed_issue_types", [])

    if not isinstance(ids, list) or not ids:
        raise ValueError("OperatorScope.identity_scope_ids must be a non-empty list")
    if not isinstance(issues, list) or not issues:
        raise ValueError("OperatorScope.allowed_issue_types must be a non-empty list")

    _reject_path_like([x for x in ids if isinstance(x, str)], "OperatorScope.identity_scope_ids")

    for s in issues:
        if not isinstance(s, str) or s.strip() != s or not s:
            raise ValueError("OperatorScope.allowed_issue_types must be canonical strings")


def validate_doctor_report_dict(report: Dict[str, Any]) -> None:
    validate_schema_strict("doctor_report", report)

    stop_states = []
    for f in report.get("findings", []):
        st = f.get("stop_state")
        stop_states.append(st)

        refs = f.get("authoritative_refs", [])
        if not isinstance(refs, list) or not refs:
            raise ValueError("DoctorFinding.authoritative_refs must be non-empty")
        _reject_path_like([x for x in refs if isinstance(x, str)], "DoctorFinding.authoritative_refs")

    for st in stop_states:
        if st not in _STOP_STATES:
            raise ValueError(f"Invalid stop_state: {st!r}")

    # inputs must be authoritative and non-path-like
    inputs = report.get("inputs", [])
    if not isinstance(inputs, list) or not inputs:
        raise ValueError("DoctorReport.inputs must be non-empty")
    for inp in inputs:
        if inp.get("authoritative") is not True:
            raise ValueError("DoctorReport.inputs must be authoritative=true")
        aid = inp.get("artifact_id")
        if not isinstance(aid, str) or not aid:
            raise ValueError("DoctorReport.inputs[].artifact_id must be a non-empty string")
        _reject_path_like([aid], "DoctorReport.inputs[].artifact_id")

    # operator_scope nested must validate
    scope = report.get("operator_scope")
    if not isinstance(scope, dict):
        raise ValueError("DoctorReport.operator_scope must be an object")
    validate_operator_scope_dict(scope)


def validate_operator_run_dict(run: Dict[str, Any]) -> None:
    validate_schema_strict("operator_run", run)

    st = run.get("operator_stop_state")
    if st not in _STOP_STATES:
        raise ValueError(f"Invalid operator_stop_state: {st!r}")

    dr = run.get("doctor_report_ids", [])
    cp = run.get("correction_plan_ids", [])

    if not isinstance(dr, list) or not isinstance(cp, list):
        raise ValueError("OperatorRun doctor_report_ids and correction_plan_ids must be lists")

    if len(dr) == 0 and len(cp) == 0:
        raise ValueError("OperatorRun must reference at least one doctor report or correction plan")

    _reject_path_like([x for x in dr if isinstance(x, str)], "OperatorRun.doctor_report_ids")
    _reject_path_like([x for x in cp if isinstance(x, str)], "OperatorRun.correction_plan_ids")

    scope = run.get("operator_scope")
    if not isinstance(scope, dict):
        raise ValueError("OperatorRun.operator_scope must be an object")
    validate_operator_scope_dict(scope)

```

## Payload 12

- Message: `9f93eaf0-b13c-4580-aede-3cd671890bed` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/operator/tests/test_doctor_report_schema.py

```

## Payload 13

- Message: `b98b1735-198b-42d9-8d0b-2fcabd8778e0` (assistant, channel final)
- Language: `python`
- Nearby path hints: none
- Redactions: 0

```python
# src/aletheia_forensis/dev_movies_test.py

from __future__ import annotations

import argparse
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
                # Authoritative refs MUST NOT include paths; use EvidenceObject IDs.
                if not oids:
                    # Structural safety: if we somehow lack refs, halt structurally.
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

                # Explanation may include descriptive paths.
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

        # Build and validate (deterministic id).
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
        "movies_root",
        type=str,
        help="Path to your movies_test/ folder (or any small test folder).",
    )
    args = parser.parse_args(argv)

    movies_root = Path(args.movies_root).expanduser().resolve()
    if not movies_root.exists() or not movies_root.is_dir():
        raise SystemExit(f"movies_root must be an existing directory: {movies_root}")

    project_root = Path(__file__).resolve().parents[2]
    root_config_dir = project_root / "config"
    root_evidence_dir = project_root / "evidence_store"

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
    # Bind config hash deterministically to a constant config string.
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
        # Must be non-empty; for this harness we scope to a single synthetic identity scope.
        "identity_scope_ids": ["identity_scope_dev_movies_test"],
        "allowed_issue_types": ["DUPLICATE"],
    }

    # Authoritative inputs:
    # - evidence_snapshot_id
    # - policy_snapshot_id
    # - every EvidenceObject ID created for this run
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

    # Already validated by doctor; validate again here as a guardrail.
    validate_doctor_report_dict(dict(doctor_report))

    print("doctor_report_id:", doctor_report["doctor_report_id"])
    print("doctor_findings:", len(doctor_report["findings"]))

    # Preserve the original stdout duplicate warning (descriptive), but now the authoritative
    # result is the DoctorReport's findings (authoritative refs are EvidenceObject IDs).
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

```

## Payload 14

- Message: `bbd3e5f0-1d68-4cf1-9bae-5ca5645476b6` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `src/aletheia_forensis/operator/schemas/DoctorReportSchema_1.json`
- Redactions: 0

```text
test_doctor_report_schema.py

```

## Payload 15

- Message: `bbd3e5f0-1d68-4cf1-9bae-5ca5645476b6` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `src/aletheia_forensis/operator/schemas/DoctorReportSchema_1.json`, `test_doctor_report_schema.py`
- Redactions: 0

```text
operator/schemas/DoctorReportSchema_1.json

```

## Payload 16

- Message: `bbd3e5f0-1d68-4cf1-9bae-5ca5645476b6` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `test_doctor_report_schema.py`, `operator/schemas/DoctorReportSchema_1.json`
- Redactions: 0

```text
operator/tests/test_doctor_report_schema.py

```

## Payload 17

- Message: `bbd3e5f0-1d68-4cf1-9bae-5ca5645476b6` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `eport_schema.py`, `src/aletheia_forensis/operator/schemas/DoctorReportSchema_1.json`
- Redactions: 0

```text
src/aletheia_forensis/operator/tests/test_doctor_report_schema.py

```

## Payload 18

- Message: `bbd3e5f0-1d68-4cf1-9bae-5ca5645476b6` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `operator/build.py`, `operator/runner.py`, `dev_movies_test.py`
- Redactions: 0

```text
schema restored

```

## Payload 19

- Message: `d46f3980-6abd-444a-846b-d63b4cb0bfa4` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/dev_movies_test.py`
- Redactions: 0

```python
from __future__ import annotations

import argparse
import json
import os
import subprocess
from pathlib import Path
from typing import Any, Callable, Dict, Iterable, List, Mapping, Tuple

from blake3 import blake3

from aletheia_forensis.core.hashing import blake3_hash
from aletheia_forensis.evidence.object import EvidenceObject, persist_evidence_object_immutable
from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot
from aletheia_forensis.operator.build import build_doctor_report
from aletheia_forensis.operator.runner import run_operator
from aletheia_forensis.operator.validate import validate_doctor_report_dict
from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot
from aletheia_forensis.runners.operator_reports import persist_doctor_report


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


def _ffprobe_duration_seconds(path: Path) -> int | None:
    """
    Derive runtime from bytes via ffprobe (authoritative-derived).
    Returns integer seconds (rounded to nearest second) or None if unavailable.

    NOTE: This is a dev harness. ffprobe is treated as part of the local toolchain.
    """
    cmd = [
        "ffprobe",
        "-v",
        "error",
        "-print_format",
        "json",
        "-show_format",
        str(path),
    ]
    try:
        proc = subprocess.run(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
            text=True,
        )
    except FileNotFoundError:
        return None

    if proc.returncode != 0:
        return None

    try:
        payload = json.loads(proc.stdout)
    except Exception:
        return None

    fmt = payload.get("format") if isinstance(payload, dict) else None
    if not isinstance(fmt, dict):
        return None

    dur = fmt.get("duration")
    try:
        dur_f = float(dur)
    except Exception:
        return None

    if dur_f <= 0:
        return None

    # Rounded seconds for stable grouping (tolerant of tiny container differences)
    return int(round(dur_f))


def _make_doctor(
    *,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    toolchain_manifest_id: str,
    operator_scope: Dict[str, Any],
    input_artifact_ids: List[str],
    inputs: List[Dict[str, Any]],
    file_hash_to_evidence_object_ids: Dict[str, List[str]],
    file_hash_to_paths: Dict[str, List[str]],  # descriptive only
    duration_seconds_to_evidence_object_ids: Dict[int, List[str]],
    duration_seconds_to_paths: Dict[int, List[str]],  # descriptive only
    ffprobe_available: bool,
) -> Callable[[Mapping[str, Any]], Mapping[str, Any]]:
    """
    Pure, IO-free doctor that emits a schema-valid DoctorReport dict.

    Authoritative decisions:
      - DUPLICATE_CONTENT: file_hash (bytes) => EvidenceObject IDs
      - POSSIBLE_SAME_RUNTIME: duration seconds (bytes-derived) => EvidenceObject IDs

    Descriptive explanation only:
      - filesystem paths
    """

    def doctor(_: Mapping[str, Any]) -> Mapping[str, Any]:
        findings: List[Dict[str, Any]] = []

        # 1) Exact duplicates (authoritative by file_hash)
        dup_hashes = [h for h, ps in file_hash_to_paths.items() if len(ps) > 1]
        if dup_hashes:
            for h in sorted(dup_hashes):
                oids = sorted(set(file_hash_to_evidence_object_ids.get(h, [])))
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

        # 2) Possible same-movie candidates by runtime (authoritative-derived from bytes)
        if not ffprobe_available:
            # Do not invent additional findings if tool is missing; keep report stable.
            # We only include this as explanation surface when there are no other findings.
            pass
        else:
            runtime_sets = [
                (sec, sorted(set(oids)))
                for sec, oids in duration_seconds_to_evidence_object_ids.items()
                if len(set(oids)) > 1
            ]
            for sec, oids in sorted(runtime_sets, key=lambda x: x[0]):
                path_lines = "\n".join(f" - {p}" for p in sorted(duration_seconds_to_paths.get(sec, [])))
                findings.append(
                    {
                        "finding_code": "POSSIBLE_SAME_RUNTIME",
                        "severity": "WARNING",
                        "stop_state": "UNKNOWN_PENDING",
                        "authoritative_refs": oids,
                        "recommended_action": "RUN_IDENTITY_AND_QUALITY_PIPELINE",
                        "explanation": (
                            "Multiple distinct EvidenceObjects share the same ffprobe-derived runtime seconds "
                            "but differ by bytes (different file_hash). This may indicate multiple encodes of the "
                            "same title, or a coincidental runtime match. This finding does NOT assert identity.\n"
                            f"runtime_seconds: {sec}\n"
                            f"paths:\n{path_lines}"
                        ),
                    }
                )

        if not findings:
            findings.append(
                {
                    "finding_code": "NO_ISSUES_DETECTED",
                    "severity": "INFO",
                    "stop_state": "RESOLVED",
                    "authoritative_refs": [evidence_snapshot_id],
                    "explanation": (
                        "No duplicate bytes detected. "
                        + ("ffprobe unavailable; runtime candidate detection skipped." if not ffprobe_available else "No runtime candidate sets detected.")
                    ),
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
        "movies_root",
        type=str,
        help="Path to your movies_test/ folder (or any small test folder).",
    )
    args = parser.parse_args(argv)

    movies_root = Path(args.movies_root).expanduser().resolve()
    if not movies_root.exists() or not movies_root.is_dir():
        raise SystemExit(f"movies_root must be an existing directory: {movies_root}")

    project_root = Path(__file__).resolve().parents[2]
    root_config_dir = project_root / "config"
    root_evidence_dir = project_root / "evidence_store"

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

    # Descriptive: file_hash -> list of filesystem paths (explanation only)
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

    # Runtime grouping (authoritative-derived from bytes; paths are explanatory)
    duration_seconds_to_evidence_object_ids: Dict[int, List[str]] = {}
    duration_seconds_to_paths: Dict[int, List[str]] = {}
    ffprobe_available = True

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

        sec = _ffprobe_duration_seconds(p)
        if sec is None:
            ffprobe_available = False
        else:
            duration_seconds_to_evidence_object_ids.setdefault(sec, []).append(ev_obj.evidence_object_id)
            duration_seconds_to_paths.setdefault(sec, []).append(str(p))

    print("DEV_MOVIES_TEST_OK")
    print("movies_root:", str(movies_root))
    print("policy_snapshot_id:", policy_rec.policy_snapshot_id)
    print("evidence_snapshot_id:", snap["evidence_snapshot_id"])
    print("toolchain_manifest_id:", _TOOLCHAIN_MANIFEST_ID)
    print("num_files:", len(files))
    print("files (path | size | file_hash):")
    for (file_hash, size), p in zip(files, paths):
        print(f" - {p} | {size} | {file_hash}")

    # 6) Operator doctor report (IO-free): duplicates + runtime candidates
    operator_scope = {
        "schema_id": _OPERATOR_SCOPE_SCHEMA_ID,
        "schema_version": "1.0",
        "identity_scope_ids": ["identity_scope_dev_movies_test"],
        "allowed_issue_types": ["DUPLICATE", "QUALITY_DIVERGENCE"],
    }

    inputs: List[Dict[str, Any]] = [
        {"artifact_id": snap["evidence_snapshot_id"], "schema_key": "evidence_snapshot", "authoritative": True},
        {"artifact_id": policy_rec.policy_snapshot_id, "schema_key": "policy_snapshot", "authoritative": True},
    ]
    for oid in sorted(evidence_object_ids):
        inputs.append({"artifact_id": oid, "schema_key": "evidence_object", "authoritative": True})
    input_artifact_ids = [i["artifact_id"] for i in inputs]

    doctor = _make_doctor(
        evidence_snapshot_id=snap["evidence_snapshot_id"],
        policy_snapshot_id=policy_rec.policy_snapshot_id,
        toolchain_manifest_id=_TOOLCHAIN_MANIFEST_ID,
        operator_scope=operator_scope,
        input_artifact_ids=input_artifact_ids,
        inputs=inputs,
        file_hash_to_evidence_object_ids=file_hash_to_evidence_object_ids,
        file_hash_to_paths=by_hash,  # descriptive only
        duration_seconds_to_evidence_object_ids=duration_seconds_to_evidence_object_ids,
        duration_seconds_to_paths=duration_seconds_to_paths,  # descriptive only
        ffprobe_available=ffprobe_available,
    )

    doctor_report = run_operator(operator_scope=operator_scope, doctor=doctor, advisory_packet=None)
    validate_doctor_report_dict(dict(doctor_report))

    report_path = persist_doctor_report(evidence_store_root=root_evidence_dir, report=doctor_report)

    print("doctor_report_id:", doctor_report["doctor_report_id"])
    print("doctor_report_path:", str(report_path))
    print("doctor_findings:", len(doctor_report["findings"]))

    # Descriptive duplicate warning retained (stdout only).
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

```

## Payload 20

- Message: `d46f3980-6abd-444a-846b-d63b4cb0bfa4` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m aletheia_forensis.dev_movies_test "/run/media/deck/20 TB/movies_test"

```

## Payload 21

- Message: `df53b4a7-c9e9-4aff-886a-dab16b92460d` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
A

```

## Payload 22

- Message: `df53b4a7-c9e9-4aff-886a-dab16b92460d` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
B

```

## Payload 23

- Message: `df53b4a7-c9e9-4aff-886a-dab16b92460d` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
C

```

## Payload 24

- Message: `df53b4a7-c9e9-4aff-886a-dab16b92460d` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
D

```

## Payload 25

- Message: `e3bd1a36-723a-46c1-9cae-11465fbc504d` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/dev_movies_test.py`
- Redactions: 0

```python
from __future__ import annotations

import argparse
import os
from pathlib import Path
from typing import Any, Callable, Dict, Iterable, List, Mapping, Tuple

from blake3 import blake3

from aletheia_forensis.core.hashing import blake3_hash
from aletheia_forensis.evidence.object import EvidenceObject, persist_evidence_object_immutable
from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot
from aletheia_forensis.operator.build import build_doctor_report
from aletheia_forensis.operator.runner import run_operator
from aletheia_forensis.operator.validate import validate_doctor_report_dict
from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot
from aletheia_forensis.runners.operator_reports import persist_doctor_report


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
    Pure, IO-free doctor that emits a schema-valid DoctorReport dict.

    Authoritative:
      - EvidenceObject IDs (derived from file bytes)

    Descriptive (explanation only):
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
        "movies_root",
        type=str,
        help="Path to your movies_test/ folder (or any small test folder).",
    )
    args = parser.parse_args(argv)

    movies_root = Path(args.movies_root).expanduser().resolve()
    if not movies_root.exists() or not movies_root.is_dir():
        raise SystemExit(f"movies_root must be an existing directory: {movies_root}")

    project_root = Path(__file__).resolve().parents[2]
    root_config_dir = project_root / "config"
    root_evidence_dir = project_root / "evidence_store"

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

    # Descriptive: file_hash -> list of filesystem paths (explanation only)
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

    report_path = persist_doctor_report(evidence_store_root=root_evidence_dir, report=doctor_report)

    print("doctor_report_id:", doctor_report["doctor_report_id"])
    print("doctor_report_path:", str(report_path))
    print("doctor_findings:", len(doctor_report["findings"]))

    # Descriptive warning retained (stdout only).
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

```

## Payload 26

- Message: `e96e1bf7-d75f-4516-a4b1-f352aed45fa0` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/runners/operator_reports.py`
- Redactions: 0

```python
from __future__ import annotations

import os
from pathlib import Path
from typing import Any, Mapping

from aletheia_forensis.util.canonical_json import canonical_json_bytes


class OperatorReportPersistError(RuntimeError):
    pass


def _atomic_write_bytes(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    with tmp.open("wb") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)


def persist_doctor_report(*, evidence_store_root: Path, report: Mapping[str, Any]) -> Path:
    """
    Persist DoctorReport under:
      <evidence_store_root>/operator_reports/<doctor_report_id>.json

    Canonical JSON bytes are used for deterministic persisted content.
    """
    rid = report.get("doctor_report_id")
    if not isinstance(rid, str) or not rid:
        raise OperatorReportPersistError("DoctorReport missing doctor_report_id")

    out_dir = evidence_store_root / "operator_reports"
    out_path = out_dir / f"{rid}.json"

    data = canonical_json_bytes(dict(report)) + b"\n"
    _atomic_write_bytes(out_path, data)
    return out_path

```

## Payload 27

- Message: `e96e1bf7-d75f-4516-a4b1-f352aed45fa0` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/dev_movies_test.py`
- Redactions: 0

```python
from __future__ import annotations

import argparse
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
from aletheia_forensis.runners.operator_reports import persist_doctor_report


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
        "movies_root",
        type=str,
        help="Path to your movies_test/ folder (or any small test folder).",
    )
    args = parser.parse_args(argv)

    movies_root = Path(args.movies_root).expanduser().resolve()
    if not movies_root.exists() or not movies_root.is_dir():
        raise SystemExit(f"movies_root must be an existing directory: {movies_root}")

    project_root = Path(__file__).resolve().parents[2]
    root_config_dir = project_root / "config"
    root_evidence_dir = project_root / "evidence_store"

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

    report_path = persist_doctor_report(evidence_store_root=root_evidence_dir, report=doctor_report)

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

```

## Payload 28

- Message: `e96e1bf7-d75f-4516-a4b1-f352aed45fa0` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_operator_doctor_report_persist.py`
- Redactions: 0

```python
from __future__ import annotations

import json
from pathlib import Path

from aletheia_forensis.operator.build import build_doctor_report
from aletheia_forensis.operator.validate import validate_doctor_report_dict
from aletheia_forensis.runners.operator_reports import persist_doctor_report


def _base_report() -> dict:
    return {
        "schema_id": "https://aletheia-forensis/schemas/operator/DoctorReportSchema_1.json",
        "schema_version": "1.0",
        "doctor_report_id": "dr_placeholder",
        "evidence_snapshot_id": "evsnap_1",
        "policy_snapshot_id": "polsnap_1",
        "toolchain_manifest_id": "toolchain_dev_movies_test_v1",
        "operator_scope": {
            "schema_id": "https://aletheia-forensis/schemas/operator/OperatorScopeSchema_1.json",
            "schema_version": "1.0",
            "identity_scope_ids": ["identity_scope_1"],
            "allowed_issue_types": ["DUPLICATE"],
        },
        "inputs": [
            {"artifact_id": "evsnap_1", "schema_key": "evidence_snapshot", "authoritative": True},
        ],
        "findings": [
            {
                "finding_code": "NO_DUPLICATES_DETECTED",
                "severity": "INFO",
                "stop_state": "RESOLVED",
                "authoritative_refs": ["evsnap_1"],
                "explanation": "explanation text",
            }
        ],
        "determinism": {
            "input_artifact_ids": ["evsnap_1"],
            "model_hash": None,
            "advisory_retrieval_set_id": None,
        },
    }


def test_persist_doctor_report_round_trip(tmp_path: Path) -> None:
    evidence_root = tmp_path / "evidence_store"

    built = build_doctor_report(_base_report())
    validate_doctor_report_dict(built)

    out_path = persist_doctor_report(evidence_store_root=evidence_root, report=built)
    assert out_path.exists()

    loaded = json.loads(out_path.read_text(encoding="utf-8"))
    validate_doctor_report_dict(loaded)
    assert loaded["doctor_report_id"] == built["doctor_report_id"]

```

## Payload 29

- Message: `e96e1bf7-d75f-4516-a4b1-f352aed45fa0` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/tests/test_operator_doctor_report_persist.py
PYTHONPATH=src .venv/bin/python -m aletheia_forensis.dev_movies_test "/run/media/deck/20 TB/movies_test"

```

## Payload 30

- Message: `edf81ba0-9df6-426f-a404-a13c35f20b8b` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
PROJECT: Aletheia Forensis — The Reel Forensics Engine
SUBSYSTEM: 9b — AI Operator / Library Doctor
CHAT ROLE: IMPLEMENTATION & HARDENING (CONTINUATION)

────────────────────────────────────────
AUTHORITATIVE CONTEXT (DO NOT REWRITE)
────────────────────────────────────────

CORE STATUS:
- Core forensic subsystems (Evidence, Identity, Quality, Dupe/Mislabel): COMPLETE & LOCKED
- Safety / Approval / Dry-Run: COMPLETE & LOCKED
- Termination & Governance (Subsystem 6): COMPLETE & LOCKED
- Advisory Intelligence Layer (Subsystem 8): COMPLETE, INERT, LOCKED
- Operator schemas, IDs, determinism, validation, import boundaries: IMPLEMENTED & PASSING
- All pytest tests: PASSING
- Operator remains IO-FREE by contract

LIVE HARNESS (MANDATORY REGRESSION):
/run/media/deck/20 TB/movies_test

Harness command:
PYTHONPATH=src .venv/bin/python -m aletheia_forensis.dev_movies_test "/run/media/deck/20 TB/movies_test"

Unit tests are NOT sufficient alone. Every Operator change must be proven on the live filesystem harness.

────────────────────────────────────────
CURRENT IMPLEMENTATION STATE
────────────────────────────────────────

- dev_movies_test.py:
  - Walks real filesystem deterministically
  - Computes authoritative BLAKE3 hashes
  - Persists PolicySnapshot
  - Persists EvidenceSnapshot
  - Persists immutable EvidenceObjects
  - Builds and persists DoctorReport
  - Prints doctor_report_id and doctor_report_path

- DoctorReport:
  - Schema-validated
  - Snapshot-bound
  - Deterministic ID
  - Persisted under evidence_store/operator_reports/

- Operator Doctor logic (current):
  1) DUPLICATE_CONTENT
     - Authoritative: identical file_hash → EvidenceObject IDs
     - Severity: ACTIONABLE
     - Stop state: BLOCKED_HUMAN
     - Filenames/paths used ONLY in explanation

  2) POSSIBLE_SAME_RUNTIME
     - Authoritative-derived: ffprobe runtime (from bytes, not names)
     - Severity: WARNING
     - Stop state: UNKNOWN_PENDING
     - Indicates possible different encodes of same movie
     - Does NOT assert identity
     - EvidenceObject IDs are authoritative refs
     - Paths are explanation-only

- ffprobe is treated as part of the dev toolchain
  - If unavailable, runtime detection is skipped deterministically
  - No fake findings are invented

────────────────────────────────────────
WHAT IS CURRENTLY RUNNING
────────────────────────────────────────

A live run is in progress against:
"/run/media/deck/20 TB/movies_test"

Expected behavior:
- Duplicate byte-identical files trigger DUPLICATE_CONTENT
- Same-movie different-encode files (same runtime, different hashes) trigger POSSIBLE_SAME_RUNTIME
- DoctorReport persisted and printed

────────────────────────────────────────
CRITICAL COMMUNICATION RULE FOR THIS CHAT
────────────────────────────────────────

This chat is in **deep-dive hardening mode**.

DO NOT:
- Write long explanations
- Re-explain established architecture
- Speculate or brainstorm
- Expand scope
- Introduce new abstractions
- Send “books”

DO:
- One step at a time
- Concrete observations
- Surgical changes only
- Full-file replacements when requested
- Treat live harness output as authoritative

If verbosity increases, STOP and correct immediately.

────────────────────────────────────────
NEXT STEP (AFTER LIVE RUN COMPLETES)
────────────────────────────────────────

- Confirm whether POSSIBLE_SAME_RUNTIME fired
- Validate findings count and stop states
- Decide whether to:
  - Lock current Doctor behavior, or
  - Add one additional byte-derived heuristic (only if justified)

No other work proceeds until the live run is reviewed.

────────────────────────────────────────
END HAND-OFF
────────────────────────────────────────

```

## Payload 31

- Message: `f7bde095-3af8-4da5-8203-592f7f3d2141` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/dev_movies_test.py`
- Redactions: 0

```python
from __future__ import annotations

import argparse
import os
from pathlib import Path
from typing import Any, Callable, Dict, Iterable, List, Mapping, Tuple

from blake3 import blake3

from aletheia_forensis.core.hashing import blake3_hash
from aletheia_forensis.evidence.object import EvidenceObject, persist_evidence_object_immutable
from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot
from aletheia_forensis.operator.build import build_doctor_report
from aletheia_forensis.operator.runner import run_operator
from aletheia_forensis.operator.validate import validate_doctor_report_dict
from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot
from aletheia_forensis.runners.operator_reports import persist_doctor_report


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


def _make_doctor(
    *,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    toolchain_manifest_id: str,
    operator_scope: Dict[str, Any],
    input_artifact_ids: List[str],
    inputs: List[Dict[str, Any]],
    file_hash_to_evidence_object_ids: Dict[str, List[str]],
    file_hash_to_paths: Dict[str, List[str]],  # descriptive only
    file_size_to_evidence_object_ids: Dict[int, List[str]],
) -> Callable[[Mapping[str, Any]], Mapping[str, Any]]:
    """
    Pure, IO-free doctor that emits a schema-valid DoctorReport dict.

    Authoritative decisions:
      - duplicate bytes: file_hash -> EvidenceObject IDs
      - possible alternate encodes: file_size collisions (same size, different bytes)

    Descriptive explanation only:
      - filesystem paths (may contain / and \\)
    """

    def doctor(_: Mapping[str, Any]) -> Mapping[str, Any]:
        findings: List[Dict[str, Any]] = []

        # 1) Exact duplicates (authoritative by file_hash)
        dup_hashes = [h for h, ps in file_hash_to_paths.items() if len(ps) > 1]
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

        # 2) Possible alternate encodes (authoritative-only: same file_size, different hashes)
        # This does NOT assert identity equivalence; it just flags a byte-derived candidate set.
        size_collision_sets = [
            (sz, sorted(set(oids)))
            for sz, oids in file_size_to_evidence_object_ids.items()
            if len(set(oids)) > 1
        ]
        for sz, oids in sorted(size_collision_sets, key=lambda x: x[0]):
            findings.append(
                {
                    "finding_code": "POSSIBLE_ALTERNATE_ENCODINGS_BY_SIZE",
                    "severity": "WARNING",
                    "stop_state": "UNKNOWN_PENDING",
                    "authoritative_refs": oids,
                    "recommended_action": "RUN_IDENTITY_AND_QUALITY_PIPELINE",
                    "explanation": (
                        "Multiple distinct EvidenceObjects share the same file_size but differ by bytes "
                        "(different file_hash). This can indicate alternate encodes or coincidental size collision. "
                        "This finding does NOT assert the files are the same movie.\n"
                        f"file_size: {sz}"
                    ),
                }
            )

        if not findings:
            findings.append(
                {
                    "finding_code": "NO_ISSUES_DETECTED",
                    "severity": "INFO",
                    "stop_state": "RESOLVED",
                    "authoritative_refs": [evidence_snapshot_id],
                    "explanation": "No duplicate bytes detected and no byte-derived candidate sets were found.",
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
        "movies_root",
        type=str,
        help="Path to your movies_test/ folder (or any small test folder).",
    )
    args = parser.parse_args(argv)

    movies_root = Path(args.movies_root).expanduser().resolve()
    if not movies_root.exists() or not movies_root.is_dir():
        raise SystemExit(f"movies_root must be an existing directory: {movies_root}")

    project_root = Path(__file__).resolve().parents[2]
    root_config_dir = project_root / "config"
    root_evidence_dir = project_root / "evidence_store"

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

    # Descriptive: file_hash -> list of filesystem paths (explanation only)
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
    file_size_to_evidence_object_ids: Dict[int, List[str]] = {}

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
        file_size_to_evidence_object_ids.setdefault(size, []).append(ev_obj.evidence_object_id)

    print("DEV_MOVIES_TEST_OK")
    print("movies_root:", str(movies_root))
    print("policy_snapshot_id:", policy_rec.policy_snapshot_id)
    print("evidence_snapshot_id:", snap["evidence_snapshot_id"])
    print("toolchain_manifest_id:", _TOOLCHAIN_MANIFEST_ID)
    print("num_files:", len(files))
    print("files (path | size | file_hash):")
    for (file_hash, size), p in zip(files, paths):
        print(f" - {p} | {size} | {file_hash}")

    # 6) Operator doctor report (IO-free): duplicates + byte-derived candidates
    operator_scope = {
        "schema_id": _OPERATOR_SCOPE_SCHEMA_ID,
        "schema_version": "1.0",
        "identity_scope_ids": ["identity_scope_dev_movies_test"],
        "allowed_issue_types": ["DUPLICATE", "QUALITY_DIVERGENCE"],
    }

    inputs: List[Dict[str, Any]] = [
        {"artifact_id": snap["evidence_snapshot_id"], "schema_key": "evidence_snapshot", "authoritative": True},
        {"artifact_id": policy_rec.policy_snapshot_id, "schema_key": "policy_snapshot", "authoritative": True},
    ]
    for oid in sorted(evidence_object_ids):
        inputs.append({"artifact_id": oid, "schema_key": "evidence_object", "authoritative": True})
    input_artifact_ids = [i["artifact_id"] for i in inputs]

    doctor = _make_doctor(
        evidence_snapshot_id=snap["evidence_snapshot_id"],
        policy_snapshot_id=policy_rec.policy_snapshot_id,
        toolchain_manifest_id=_TOOLCHAIN_MANIFEST_ID,
        operator_scope=operator_scope,
        input_artifact_ids=input_artifact_ids,
        inputs=inputs,
        file_hash_to_evidence_object_ids=file_hash_to_evidence_object_ids,
        file_hash_to_paths=by_hash,  # descriptive only
        file_size_to_evidence_object_ids=file_size_to_evidence_object_ids,
    )

    doctor_report = run_operator(operator_scope=operator_scope, doctor=doctor, advisory_packet=None)
    validate_doctor_report_dict(dict(doctor_report))

    report_path = persist_doctor_report(evidence_store_root=root_evidence_dir, report=doctor_report)

    print("doctor_report_id:", doctor_report["doctor_report_id"])
    print("doctor_report_path:", str(report_path))
    print("doctor_findings:", len(doctor_report["findings"]))

    # Descriptive duplicate warning retained (stdout only).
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

```

## Payload 32

- Message: `f7bde095-3af8-4da5-8203-592f7f3d2141` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m aletheia_forensis.dev_movies_test "/run/media/deck/20 TB/movies_test"

```