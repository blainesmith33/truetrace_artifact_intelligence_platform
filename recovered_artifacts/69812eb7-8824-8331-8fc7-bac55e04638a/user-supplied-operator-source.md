# User-supplied source snapshots

Historical source recovery, 2026-12-15. Raw export: `TrueTrace/9b. AI Operator _ Library Doctor_69812eb7-8824-8331-8fc7-bac55e04638a.raw.json` (blob `70b4dae03b73baecfdcc25baa2e30480e15d6e28`); Markdown blob `5fb24eef929ae03db9be2aa0615f36756b84203a`. Source messages reproduced as historical evidence, not present-day runtime certification or new authorization.

## Source user message `ac0cd9b3-186c-4bc1-837a-8c317690214d`

# src/aletheia_forensis/dev_movies_test.py

from __future__ import annotations

import argparse
import os
from pathlib import Path
from typing import Dict, Iterable, List, Tuple

from blake3 import blake3

from aletheia_forensis.core.hashing import blake3_hash
from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot
from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot
from aletheia_forensis.evidence.object import EvidenceObject, persist_evidence_object_immutable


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

    # Map file_hash -> list of paths (for duplicate detection)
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

    print("DEV_MOVIES_TEST_OK")
    print("movies_root:", str(movies_root))
    print("policy_snapshot_id:", policy_rec.policy_snapshot_id)
    print("evidence_snapshot_id:", snap["evidence_snapshot_id"])
    print("num_files:", len(files))
    print("files (path | size | file_hash):")
    for (file_hash, size), p in zip(files, paths):
        print(f" - {p} | {size} | {file_hash}")

    # Duplicate detection (authoritative: file_hash)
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

dev_movies_test.py

---

## Source user message `031e07cd-98a9-44ca-b220-7cb31060d048`

# src/aletheia_forensis/operator/runner.py

from __future__ import annotations

from typing import Any, Callable, Dict, Mapping, Optional


class OperatorRunnerError(RuntimeError):
    """
    Raised when operator execution is invoked incorrectly or violates runner contract.
    """
    pass


# A "Doctor" is a pure function from an OperatorScope-like mapping to an output mapping.
# The runner does NOT do IO and does NOT assume any concrete output schema here.
DoctorFn = Callable[[Mapping[str, Any]], Mapping[str, Any]]


def run_operator(
    *,
    operator_scope: Mapping[str, Any],
    doctor: DoctorFn,
    advisory_packet: Optional[Mapping[str, Any]] = None,
) -> Dict[str, Any]:
    """
    Operator runtime seam (IO-FREE).

    This module exists to provide a stable import path:
      aletheia_forensis.operator.runner

    Contract:
    - No filesystem access (enforced by operator import-boundary tests elsewhere)
    - Deterministic: the runner is deterministic iff `doctor` is deterministic
    - No authority leakage: advisory input is passed through for explanation only;
      authoritative decisions must be driven by authoritative artifacts, not advisory

    Inputs:
    - operator_scope: validated OperatorScope-like mapping (validation is performed
      by the caller or by higher-level orchestration; this runner stays narrow)
    - doctor: callable implementing "diagnose -> report" logic (pure, no IO)
    - advisory_packet: optional advisory context for explanation only

    Output:
    - dict: a JSON-serializable mapping (the concrete schema is defined in Subsystem 9b)
    """
    if not isinstance(operator_scope, Mapping):
        raise OperatorRunnerError("operator_scope must be a mapping")

    if not callable(doctor):
        raise OperatorRunnerError("doctor must be callable")

    # advisory_packet is intentionally optional and passthrough.
    # DO NOT require it; advisory must never be authoritative.
    if advisory_packet is not None and not isinstance(advisory_packet, Mapping):
        raise OperatorRunnerError("advisory_packet must be a mapping when provided")

    # Delegate to doctor (pure, IO-free by subsystem design)
    out = doctor(operator_scope)

    if not isinstance(out, Mapping):
        raise OperatorRunnerError("doctor must return a mapping")

    # Return a plain dict copy to avoid callers receiving a view/proxy object.
    result: Dict[str, Any] = dict(out)

    # Attach advisory for explanation only (if present). This does not affect decisions.
    if advisory_packet is not None:
        # Keep the key name explicit and stable.
        result.setdefault("advisory", dict(advisory_packet))

    return result

9a got you what you needed

---

## Source user message `0c8ce771-1a0b-47dd-b798-9a029a6e1f05`

{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "schema_id": "https://aletheia-forensis/schemas/operator/DoctorReportSchema_1.json",
  "schema_version": "1.0",
  "title": "DoctorReportSchema_1",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_id",
    "schema_version",
    "doctor_report_id",
    "evidence_snapshot_id",
    "policy_snapshot_id",
    "toolchain_manifest_id",
    "operator_scope",
    "inputs",
    "findings",
    "determinism"
  ],
  "properties": {
    "schema_id": {
      "const": "https://aletheia-forensis/schemas/operator/DoctorReportSchema_1.json"
    },
    "schema_version": { "const": "1.0" },
    "doctor_report_id": { "type": "string", "minLength": 1 },

    "evidence_snapshot_id": { "type": "string", "minLength": 1 },
    "policy_snapshot_id": { "type": "string", "minLength": 1 },
    "toolchain_manifest_id": { "type": "string", "minLength": 1 },

    "operator_scope": {
      "type": "object",
      "additionalProperties": false,
      "required": ["schema_id", "schema_version", "identity_scope_ids", "allowed_issue_types"],
      "properties": {
        "schema_id": { "const": "https://aletheia-forensis/schemas/operator/OperatorScopeSchema_1.json" },
        "schema_version": { "const": "1.0" },
        "identity_scope_ids": { "type": "array", "minItems": 1, "items": { "type": "string" } },
        "allowed_issue_types": { "type": "array", "minItems": 1, "items": { "type": "string" } }
      }
    },

    "inputs": {
      "type": "array",
      "minItems": 1,
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": ["artifact_id", "schema_key", "authoritative"],
        "properties": {
          "artifact_id": { "type": "string", "minLength": 1 },
          "schema_key": { "type": "string", "minLength": 1 },
          "authoritative": { "const": true }
        }
      }
    },

    "findings": {
      "type": "array",
      "minItems": 1,
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": ["finding_code", "severity", "stop_state", "authoritative_refs"],
        "properties": {
          "finding_code": { "type": "string", "minLength": 1 },
          "severity": { "type": "string", "enum": ["INFO", "WARNING", "ACTIONABLE"] },
          "stop_state": {
            "type": "string",
            "enum": [
              "RESOLVED",
              "UNKNOWN",
              "UNKNOWN_PENDING",
              "BLOCKED_HUMAN",
              "CONFLICT",
              "HALT_CONFLICT",
              "HALT_STRUCTURAL"
            ]
          },
          "authoritative_refs": {
            "type": "array",
            "minItems": 1,
            "items": { "type": "string", "minLength": 1 }
          },
          "recommended_action": { "type": "string" },
          "explanation": { "type": "string" }
        }
      }
    },

    "advisory_refs": {
      "type": "array",
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": ["advisory_packet_id", "used_for"],
        "properties": {
          "advisory_packet_id": { "type": "string", "minLength": 1 },
          "used_for": { "const": "explanation_only" }
        }
      }
    },

    "determinism": {
      "type": "object",
      "additionalProperties": false,
      "required": ["input_artifact_ids", "model_hash", "advisory_retrieval_set_id"],
      "properties": {
        "input_artifact_ids": { "type": "array", "items": { "type": "string" } },
        "model_hash": { "type": ["string", "null"] },
        "advisory_retrieval_set_id": { "type": ["string", "null"] }
      }
    },

    "created_at": { "type": "string" }
  }
}

DoctorReportSchema_1.json

you are muddying the waters. I don't want you to write books in here. you are splashing around having fun, but all I need from you after I past EACH file is to wait and I will  paste the next, until they're all done. please acknowledge you know what I'm saying


---

## Source user message `23840efd-cbe7-49d7-b83e-608f69fcfa3a`

from __future__ import annotations

from typing import Any, Dict, List, Optional

from aletheia_forensis.operator.ids import build_doctor_report_id, build_operator_run_id
from aletheia_forensis.operator.validate import (
    validate_doctor_report_dict,
    validate_operator_run_dict,
    validate_operator_scope_dict,
)


def canonicalize_scope(scope: Dict[str, Any]) -> Dict[str, Any]:
    validate_operator_scope_dict(scope)
    return {
        "schema_id": scope["schema_id"],
        "schema_version": scope["schema_version"],
        "identity_scope_ids": sorted(scope["identity_scope_ids"]),
        "allowed_issue_types": sorted(scope["allowed_issue_types"]),
    }


def canonicalize_doctor_report_for_id(report: Dict[str, Any]) -> Dict[str, Any]:
    # validate full object first
    validate_doctor_report_dict(report)

    scope = canonicalize_scope(report["operator_scope"])

    inputs = sorted(
        [
            {
                "artifact_id": i["artifact_id"],
                "schema_key": i["schema_key"],
                "authoritative": True,
            }
            for i in report["inputs"]
        ],
        key=lambda x: (x["schema_key"], x["artifact_id"]),
    )

    def _canon_finding(f: Dict[str, Any]) -> Dict[str, Any]:
        out = {
            "finding_code": f["finding_code"],
            "severity": f["severity"],
            "stop_state": f["stop_state"],
            "authoritative_refs": sorted(f["authoritative_refs"]),
        }
        # recommended_action and explanation are NOT part of the hashed identity surface
        # because they are explanation/proposal surface only.
        return out

    findings = sorted(
        [_canon_finding(f) for f in report["findings"]],
        key=lambda x: (x["finding_code"], x["severity"], x["stop_state"], ",".join(x["authoritative_refs"])),
    )

    determinism = {
        "input_artifact_ids": sorted(report["determinism"]["input_artifact_ids"]),
        "model_hash": report["determinism"]["model_hash"],
        "advisory_retrieval_set_id": report["determinism"]["advisory_retrieval_set_id"],
    }

    return {
        "schema_id": report["schema_id"],
        "schema_version": report["schema_version"],
        "evidence_snapshot_id": report["evidence_snapshot_id"],
        "policy_snapshot_id": report["policy_snapshot_id"],
        "toolchain_manifest_id": report["toolchain_manifest_id"],
        "operator_scope": scope,
        "inputs": inputs,
        "findings": findings,
        "determinism": determinism,
    }


def build_doctor_report(report: Dict[str, Any]) -> Dict[str, Any]:
    canonical_for_id = canonicalize_doctor_report_for_id(report)
    report_id = build_doctor_report_id(canonical_for_id)

    out = dict(report)
    out["doctor_report_id"] = report_id

    validate_doctor_report_dict(out)
    return out


def canonicalize_operator_run_for_id(run: Dict[str, Any]) -> Dict[str, Any]:
    validate_operator_run_dict(run)

    scope = canonicalize_scope(run["operator_scope"])

    dr_ids = sorted(run["doctor_report_ids"])
    cp_ids = sorted(run["correction_plan_ids"])

    determinism = {
        "doctor_report_ids": sorted(run["determinism"]["doctor_report_ids"]),
        "correction_plan_ids": sorted(run["determinism"]["correction_plan_ids"]),
        "model_hash": run["determinism"]["model_hash"],
        "advisory_retrieval_set_id": run["determinism"]["advisory_retrieval_set_id"],
    }

    return {
        "schema_id": run["schema_id"],
        "schema_version": run["schema_version"],
        "evidence_snapshot_id": run["evidence_snapshot_id"],
        "policy_snapshot_id": run["policy_snapshot_id"],
        "toolchain_manifest_id": run["toolchain_manifest_id"],
        "operator_scope": scope,
        "doctor_report_ids": dr_ids,
        "correction_plan_ids": cp_ids,
        "operator_stop_state": run["operator_stop_state"],
        "determinism": determinism,
    }


def build_operator_run(run: Dict[str, Any]) -> Dict[str, Any]:
    canonical_for_id = canonicalize_operator_run_for_id(run)
    run_id = build_operator_run_id(canonical_for_id)

    out = dict(run)
    out["operator_run_id"] = run_id

    validate_operator_run_dict(out)
    return out

build.py

---

## Source user message `9844fdee-0c2d-4e5b-9f50-460b4771b43f`

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List, Optional


@dataclass(frozen=True)
class OperatorScope:
    schema_id: str
    schema_version: str
    identity_scope_ids: List[str]
    allowed_issue_types: List[str]


@dataclass(frozen=True)
class DoctorInputRef:
    artifact_id: str
    schema_key: str
    authoritative: bool = True


@dataclass(frozen=True)
class DoctorFinding:
    finding_code: str
    severity: str
    stop_state: str
    authoritative_refs: List[str]
    recommended_action: Optional[str] = None
    explanation: Optional[str] = None


@dataclass(frozen=True)
class DoctorReport:
    schema_id: str
    schema_version: str
    doctor_report_id: str

    evidence_snapshot_id: str
    policy_snapshot_id: str
    toolchain_manifest_id: str

    operator_scope: OperatorScope
    inputs: List[DoctorInputRef]
    findings: List[DoctorFinding]

    determinism: Dict[str, Any]
    advisory_refs: Optional[List[Dict[str, Any]]] = None
    created_at: Optional[str] = None


@dataclass(frozen=True)
class OperatorRun:
    schema_id: str
    schema_version: str
    operator_run_id: str

    evidence_snapshot_id: str
    policy_snapshot_id: str
    toolchain_manifest_id: str

    operator_scope: OperatorScope
    doctor_report_ids: List[str]
    correction_plan_ids: List[str]
    operator_stop_state: str

    determinism: Dict[str, Any]
    created_at: Optional[str] = None

object.py

---

## Source user message `87c090c5-0b9a-4ff7-87f9-b5f5049969de`

from __future__ import annotations

from typing import Any, Dict, Iterable, List

from aletheia_forensis.schema.validate import SchemaError, validate_schema_strict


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

    _reject_path_like(ids, "OperatorScope.identity_scope_ids")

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
        _reject_path_like(refs, "DoctorFinding.authoritative_refs")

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

validate.py

---

## Source user message `a07847d2-5b3b-4b4e-a219-1777a405712f`

from __future__ import annotations

from typing import Any, Dict, List

from aletheia_forensis.core.hashing import blake3_hash
from aletheia_forensis.util.canonical_json import canonical_json_bytes


def _sorted_list(values: List[str]) -> List[str]:
    return sorted(values)


def build_doctor_report_id(canonical_payload: Dict[str, Any]) -> str:
    digest = blake3_hash(canonical_json_bytes(canonical_payload))
    return f"dr_{digest}"


def build_operator_run_id(canonical_payload: Dict[str, Any]) -> str:
    digest = blake3_hash(canonical_json_bytes(canonical_payload))
    return f"oprun_{digest}"

ids.py

---

## Source user message `487b741b-9a8c-451f-9fea-40204743db6d`

from aletheia_forensis.operator.build import build_doctor_report


def _base_report():
    return {
        "schema_id": "https://aletheia-forensis/schemas/operator/DoctorReportSchema_1.json",
        "schema_version": "1.0",
        "doctor_report_id": "dr_placeholder",

        "evidence_snapshot_id": "evsnap_1",
        "policy_snapshot_id": "polsnap_1",
        "toolchain_manifest_id": "toolchain_1",

        "operator_scope": {
            "schema_id": "https://aletheia-forensis/schemas/operator/OperatorScopeSchema_1.json",
            "schema_version": "1.0",
            "identity_scope_ids": ["id2", "id1"],
            "allowed_issue_types": ["MISLABEL", "DUPLICATE"],
        },

        "inputs": [
            {"artifact_id": "a2", "schema_key": "quality_object", "authoritative": True},
            {"artifact_id": "a1", "schema_key": "duplicate_cluster", "authoritative": True},
        ],

        "findings": [
            {
                "finding_code": "X",
                "severity": "ACTIONABLE",
                "stop_state": "RESOLVED",
                "authoritative_refs": ["r2", "r1"],
                "recommended_action": "EMIT_CORRECTION_PLAN",
                "explanation": "hello",
            },
            {
                "finding_code": "Y",
                "severity": "WARNING",
                "stop_state": "UNKNOWN_PENDING",
                "authoritative_refs": ["r3"],
                "explanation": "world",
            },
        ],

        "determinism": {
            "input_artifact_ids": ["a2", "a1"],
            "model_hash": None,
            "advisory_retrieval_set_id": None,
        },
        "created_at": "2026-02-02T00:00:00Z",
    }


def test_doctor_report_id_order_invariant():
    r1 = _base_report()
    out1 = build_doctor_report(r1)

    r2 = _base_report()
    r2["inputs"] = list(reversed(r2["inputs"]))
    r2["findings"] = list(reversed(r2["findings"]))
    r2["findings"][0]["authoritative_refs"] = list(reversed(r2["findings"][0]["authoritative_refs"]))
    r2["determinism"]["input_artifact_ids"] = list(reversed(r2["determinism"]["input_artifact_ids"]))
    out2 = build_doctor_report(r2)

    assert out1["doctor_report_id"] == out2["doctor_report_id"]


def test_doctor_report_id_ignores_explanation_text():
    r1 = _base_report()
    out1 = build_doctor_report(r1)

    r2 = _base_report()
    r2["findings"][0]["explanation"] = "changed explanation"
    r2["findings"][1]["explanation"] = "changed explanation 2"
    r2["created_at"] = "2026-02-03T00:00:00Z"
    out2 = build_doctor_report(r2)

    assert out1["doctor_report_id"] == out2["doctor_report_id"]

test_doctor_report_determinism.py

---

## Source user message `11355ded-fa25-4885-86af-e37368dc58dd`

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
operator_reports.py

I already have that file but I'll do the others. while you're writing this book.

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
test_operator_doctor_report_persist.py

both of these files already existed. if you want them replaced I can
