# Actual CLI outputs and source inspection

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9l. AI Operator _ Library Doctor_698bf80f-12bc-832b-aebe-de7943ac7246.raw.json` (blob `8d77689cb1e0adb2de8c662fd965b2178a3b408b`); Markdown blob `c18f035c710d4db945a8e32af40363b0d8140bfa`. Historical evidence only, not new authorization or runtime certification.

## Source user message `a789aabb-b2da-41c1-9aa0-a55c49a50011`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis --help
usage: python -m aletheia_forensis [-h]
                                   {apply,dry-run,dupe-mislabel,operator-reports,plan,quality,run-library} ...

Aletheia Forensis operator CLI wrapper.
This is a thin entrypoint that delegates to existing runner modules.

positional arguments:
  {apply,dry-run,dupe-mislabel,operator-reports,plan,quality,run-library}
    apply               Run aletheia_forensis.runners.correction_apply as a CLI module
    dry-run             Run aletheia_forensis.runners.correction_dry_run as a CLI module
    dupe-mislabel       Run aletheia_forensis.runners.dupe_mislabel_snapshot as a CLI module
    operator-reports    Run aletheia_forensis.runners.operator_reports as a CLI module
    plan                Run aletheia_forensis.runners.correction_plan_snapshot as a CLI module
    quality             Run aletheia_forensis.runners.quality_snapshot as a CLI module
    run-library         Run aletheia_forensis.run_library as a CLI module

options:
  -h, --help            show this help message and exit
(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis run-library -- --help
(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m pytest -q
............................................................................................................ [ 86%]
.................                                                                                            [100%]
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `5a04e924-3315-4146-9c8c-71fe657b1cbf`

(deck@steamdeck aletheia-forensis)$ sed -n '1,260p' /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/run_library.py
"""
Aletheia Forensis — Authoritative Runtime Entry Point

This module is the ONLY supported execution entry point for the system.

Rules enforced:
- No runner may return results directly
- All execution paths MUST terminate through Subsystem 6
- Exactly one TerminalOutput is always produced
- Bypass attempts HARD FAIL
"""

from typing import Iterable, Sequence

from aletheia_forensis.termination.orchestrator import (
    orchestrate_termination,
    TerminationResult,
    TerminationOrchestrationError,
)
from aletheia_forensis.termination.claims import Claim


class RuntimeExecutionError(RuntimeError):
    """
    Raised when runtime execution violates termination governance.
    """
    pass


def run_library(
    *,
    evaluated_claims: Sequence[Claim],
    all_claim_ids: Iterable[str],
) -> TerminationResult:
    """
    Execute the Aletheia Forensis runtime and FORCE termination.

    This function is intentionally narrow:
    - It accepts evaluated claims only
    - It always returns a TerminationResult
    - It is not permitted to return intermediate data

    Any attempt to bypass termination is illegal.
    """

    # Defensive: claims must already be evaluated
    for claim in evaluated_claims:
        if not isinstance(claim, Claim):
            raise RuntimeExecutionError(
                "run_library received non-Claim object"
            )

    try:
        return orchestrate_termination(
            evaluated_claims=evaluated_claims,
            all_claim_ids=all_claim_ids,
        )
    except TerminationOrchestrationError as e:
        raise RuntimeExecutionError(
            f"Termination orchestration failed: {e}"
        ) from e
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `9437676a-e5dd-43a3-9b9b-f8bbb8207532`

(deck@steamdeck aletheia-forensis)$ cat > /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/run_library.py <<'PY'
"""
Aletheia Forensis — Authoritative Runtime Entry Point

This module is the ONLY supported execution entry point for the system.

Rules enforced:
- No runner may return results directly
- All execution paths MUST terminate through Subsystem 6
- Exactly one TerminalOutput is always produced
- Bypass attempts HARD FAIL
"""

from __future__ import annotations

import argparse
import sys
from typing import Iterable, Sequence

from aletheia_forensis.termination.orchestrator import (
    orchestrate_termination,
    TerminationResult,
    TerminationOrchestrationError,
)
from aletheia_forensis.termination.claims import Claim


class RuntimeExecutionError(RuntimeError):
    """
    Raised when runtime execution violates termination governance.
    """

    pass


def run_library(
    *,
    evaluated_claims: Sequence[Claim],
    all_claim_ids: Iterable[str],
) -> TerminationResult:
    """
    Execute the Aletheia Forensis runtime and FORCE termination.

    This function is intentionally narrow:
    - It accepts evaluated claims only
    - It always returns a TerminationResult
    - It is not permitted to return intermediate data

    Any attempt to bypass termination is illegal.
    """

    # Defensive: claims must already be evaluated
    for claim in evaluated_claims:
        if not isinstance(claim, Claim):
            raise RuntimeExecutionError("run_library received non-Claim object")

    try:
        return orchestrate_termination(
            evaluated_claims=evaluated_claims,
            all_claim_ids=all_claim_ids,
        )
    except TerminationOrchestrationError as e:
PY  raise SystemExit(main())laims. Use the runner subcommands listed above.\n"it requires\n"
(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m pytest -q
............................................................................................................ [ 86%]
.................                                                                                            [100%]
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `3c27af4e-1f5a-4d40-85a8-c0db6da21e25`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis run-library -- --help
usage: python -m aletheia_forensis run-library [-h] [--explain]

run_library is a PROGRAMMATIC entry point.
It requires already-evaluated termination Claims.

If you are an operator trying to run the pipeline end-to-end, use the
runner subcommands instead:
  python -m aletheia_forensis dupe-mislabel ...
  python -m aletheia_forensis plan ...
  python -m aletheia_forensis dry-run ...
  python -m aletheia_forensis apply ...
  python -m aletheia_forensis operator-reports ...

options:
  -h, --help  show this help message and exit
  --explain   Print why this module is not an operator CLI and exit.
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `088cc185-27dd-437a-8f5b-49a4fcbe8235`

(1)(deck@steamdeck ~)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis/
(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis run-library ; echo "EXIT=$?"
usage: python -m aletheia_forensis run-library [-h] [--explain]

run_library is a PROGRAMMATIC entry point.
It requires already-evaluated termination Claims.

If you are an operator trying to run the pipeline end-to-end, use the
runner subcommands instead:
  python -m aletheia_forensis dupe-mislabel ...
  python -m aletheia_forensis plan ...
  python -m aletheia_forensis dry-run ...
  python -m aletheia_forensis apply ...
  python -m aletheia_forensis operator-reports ...

options:
  -h, --help  show this help message and exit
  --explain   Print why this module is not an operator CLI and exit.

ERROR: run_library is not directly runnable from the shell because it requires
already-evaluated Claims. Use the runner subcommands listed above.
EXIT=2
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `3f02d7bc-41e6-4020-91a9-a843f02390a6`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis dupe-mislabel -- --help
usage: python -m aletheia_forensis.runners.dupe_mislabel_snapshot [-h] --repo-root REPO_ROOT
                                                                  --policy-snapshot-id POLICY_SNAPSHOT_ID
                                                                  --evidence-snapshot-id EVIDENCE_SNAPSHOT_ID
                                                                  --toolchain-manifest-id TOOLCHAIN_MANIFEST_ID

options:
  -h, --help            show this help message and exit
  --repo-root REPO_ROOT
  --policy-snapshot-id POLICY_SNAPSHOT_ID
  --evidence-snapshot-id EVIDENCE_SNAPSHOT_ID
  --toolchain-manifest-id TOOLCHAIN_MANIFEST_ID
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `16fcb50e-43f9-4e1c-998e-9ec6e15301d0`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis plan -- --help
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `cd6c2fec-2fa1-4e3e-94fd-743f755e6a51`

(deck@steamdeck aletheia-forensis)$ sed -n '1,260p' /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/correction_plan_snapshot.py
# src/aletheia_forensis/runners/correction_plan_snapshot.py

from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, Any

from aletheia_forensis.dupe_mislabel.validate import validate_artifact


def _plans_root(evidence_store_root: Path) -> Path:
    return evidence_store_root / "plans" / "correction_plans" / "blake3"


def _write_json_atomic(path: Path, obj: Dict[str, Any]) -> None:
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(obj, indent=2, sort_keys=True), encoding="utf-8")
    tmp.replace(path)


def persist_correction_plan_snapshot(
    *,
    evidence_store_root: Path,
    correction_plan: Dict[str, Any],
) -> Path:
    validate_artifact(correction_plan)

    plan_id = correction_plan["plan_id"]
    out_dir = _plans_root(evidence_store_root)
    out_dir.mkdir(parents=True, exist_ok=True)

    out_path = out_dir / f"{plan_id.replace(':', '_')}.json"
    _write_json_atomic(out_path, correction_plan)
    return out_path


def load_correction_plan_snapshot(
    *,
    evidence_store_root: Path,
    plan_id: str,
) -> Dict[str, Any]:
    path = _plans_root(evidence_store_root) / f"{plan_id.replace(':', '_')}.json"
    if not path.exists():
        raise FileNotFoundError(f"CorrectionPlan not found: {path}")

    obj = json.loads(path.read_text("utf-8"))
    validate_artifact(obj)
    return obj
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `2c5148a7-0fae-4d80-abe7-dec9998639df`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis plan -- --help
usage: python -m aletheia_forensis.runners.correction_plan_snapshot [-h] {persist,load} ...

Persist/load CorrectionPlan snapshots in evidence_store.

positional arguments:
  {persist,load}
    persist       Persist a CorrectionPlan JSON into evidence_store
    load          Load a CorrectionPlan JSON from evidence_store by plan_id

options:
  -h, --help      show this help message and exit
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `5bba797e-f509-4ba4-966f-78eda1b0ea25`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis dry-run -- --help
usage: python -m aletheia_forensis.runners.correction_dry_run [-h] --repo-root REPO_ROOT --plan-id PLAN_ID

options:
  -h, --help            show this help message and exit
  --repo-root REPO_ROOT
  --plan-id PLAN_ID

(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `da2f5b41-7c12-48ea-8c7f-26a80d69f0c8`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis operator-reports -- --help
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `97332c44-8053-4e97-bbb5-68865f69e5ec`

(deck@steamdeck aletheia-forensis)$ sed -n '1,260p' /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/operator_reports.py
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
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `fb5b54ba-8479-4a85-85f3-d4cbf48a604a`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis operator-reports -- --help
usage: python -m aletheia_forensis.runners.operator_reports [-h] {persist} ...

Persist operator-facing DoctorReport artifacts into evidence_store.

positional arguments:
  {persist}
    persist   Persist a DoctorReport JSON into evidence_store/operator_reports/

options:
  -h, --help  show this help message and exit
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `3c2a971a-53c8-4cdc-bdaf-d353dd30ae4b`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
rg -n "DoctorReport|doctor_report_id|persist_doctor_report" src/aletheia_forensis | head -n 50
src/aletheia_forensis/runners/operator_reports.py:27:def persist_doctor_report(
src/aletheia_forensis/runners/operator_reports.py:33:    Persist a DoctorReport JSON artifact under:
src/aletheia_forensis/runners/operator_reports.py:34:      <evidence_store_root>/operator_reports/<doctor_report_id>.json
src/aletheia_forensis/runners/operator_reports.py:40:    rid = report.get("doctor_report_id")
src/aletheia_forensis/runners/operator_reports.py:42:        raise OperatorReportPersistError("DoctorReport missing doctor_report_id")
src/aletheia_forensis/runners/operator_reports.py:55:        description="Persist operator-facing DoctorReport artifacts into evidence_store.",
src/aletheia_forensis/runners/operator_reports.py:59:    p_persist = sub.add_parser("persist", help="Persist a DoctorReport JSON into evidence_store/operator_reports/")
src/aletheia_forensis/runners/operator_reports.py:64:        help="Path to DoctorReport JSON file, or '-' to read from stdin",
src/aletheia_forensis/runners/operator_reports.py:87:            out_path = persist_doctor_report(
src/aletheia_forensis/schema/validate.py:47:    "doctor_report": ("aletheia_forensis.operator.schemas", "DoctorReportSchema_1.json"),
src/aletheia_forensis/operator/ids.py:13:def build_doctor_report_id(canonical_payload: Dict[str, Any]) -> str:
src/aletheia_forensis/operator/object.py:33:class DoctorReport:
src/aletheia_forensis/operator/object.py:36:    doctor_report_id: str
src/aletheia_forensis/operator/object.py:62:    doctor_report_ids: List[str]
src/aletheia_forensis/dev_diagnosis_test.py:22:from aletheia_forensis.runners.operator_reports import persist_doctor_report
src/aletheia_forensis/dev_diagnosis_test.py:39:_DOCTOR_REPORT_SCHEMA_ID = "https://aletheia-forensis/schemas/operator/DoctorReportSchema_1.json"
src/aletheia_forensis/dev_diagnosis_test.py:488:            "doctor_report_id": "dr_placeholder",
src/aletheia_forensis/dev_diagnosis_test.py:734:    report_path = persist_doctor_report(
src/aletheia_forensis/dev_diagnosis_test.py:739:    print("doctor_report_id:", report["doctor_report_id"])
src/aletheia_forensis/operator/validate.py:63:        raise ValueError("DoctorReport.inputs must be non-empty")
src/aletheia_forensis/operator/validate.py:66:            raise ValueError("DoctorReport.inputs must be authoritative=true")
src/aletheia_forensis/operator/validate.py:69:            raise ValueError("DoctorReport.inputs[].artifact_id must be a non-empty string")
src/aletheia_forensis/operator/validate.py:70:        _reject_path_like([aid], "DoctorReport.inputs[].artifact_id")
src/aletheia_forensis/operator/validate.py:75:        raise ValueError("DoctorReport.operator_scope must be an object")
src/aletheia_forensis/operator/validate.py:86:    dr = run.get("doctor_report_ids", [])
src/aletheia_forensis/operator/validate.py:90:        raise ValueError("OperatorRun doctor_report_ids and correction_plan_ids must be lists")
src/aletheia_forensis/operator/validate.py:95:    _reject_path_like([x for x in dr if isinstance(x, str)], "OperatorRun.doctor_report_ids")
src/aletheia_forensis/operator/schemas/OperatorRunSchema_1.json:16:    "doctor_report_ids",
src/aletheia_forensis/operator/schemas/OperatorRunSchema_1.json:44:    "doctor_report_ids": {
src/aletheia_forensis/operator/schemas/OperatorRunSchema_1.json:70:      "required": ["doctor_report_ids", "correction_plan_ids", "model_hash", "advisory_retrieval_set_id"],
src/aletheia_forensis/operator/schemas/OperatorRunSchema_1.json:72:        "doctor_report_ids": { "type": "array", "items": { "type": "string" } },
src/aletheia_forensis/operator/README.md:6:(DoctorReports), which may later propose actions under governance.
src/aletheia_forensis/operator/build.py:5:from aletheia_forensis.operator.ids import build_doctor_report_id, build_operator_run_id
src/aletheia_forensis/operator/build.py:78:    report_id = build_doctor_report_id(canonical_for_id)
src/aletheia_forensis/operator/build.py:81:    out["doctor_report_id"] = report_id
src/aletheia_forensis/operator/build.py:92:    dr_ids = sorted(run["doctor_report_ids"])
src/aletheia_forensis/operator/build.py:96:        "doctor_report_ids": sorted(run["determinism"]["doctor_report_ids"]),
src/aletheia_forensis/operator/build.py:109:        "doctor_report_ids": dr_ids,
src/aletheia_forensis/operator/tests/test_doctor_report_schema.py:11:        "schema_id": "https://aletheia-forensis/schemas/operator/DoctorReportSchema_1.json",
src/aletheia_forensis/operator/tests/test_doctor_report_schema.py:13:        "doctor_report_id": "dr_placeholder",
src/aletheia_forensis/operator/tests/test_operator_run_binding.py:23:        "doctor_report_ids": ["dr_b", "dr_a"],
src/aletheia_forensis/operator/tests/test_operator_run_binding.py:28:            "doctor_report_ids": ["dr_b", "dr_a"],
src/aletheia_forensis/operator/tests/test_operator_run_binding.py:43:    run2["doctor_report_ids"] = []
src/aletheia_forensis/operator/tests/test_operator_run_binding.py:44:    run2["determinism"]["doctor_report_ids"] = []
src/aletheia_forensis/operator/tests/test_operator_run_binding.py:56:    r2["doctor_report_ids"] = list(reversed(r2["doctor_report_ids"]))
src/aletheia_forensis/operator/tests/test_operator_run_binding.py:57:    r2["determinism"]["doctor_report_ids"] = list(reversed(r2["determinism"]["doctor_report_ids"]))
src/aletheia_forensis/operator/tests/test_operator_doctor_report_persist.py:8:from aletheia_forensis.runners.operator_reports import persist_doctor_report
src/aletheia_forensis/operator/tests/test_operator_doctor_report_persist.py:13:        "schema_id": "https://aletheia-forensis/schemas/operator/DoctorReportSchema_1.json",
src/aletheia_forensis/operator/tests/test_operator_doctor_report_persist.py:15:        "doctor_report_id": "dr_placeholder",
src/aletheia_forensis/operator/tests/test_operator_doctor_report_persist.py:48:def test_persist_doctor_report_round_trip(tmp_path: Path) -> None:
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `67a00150-8b74-4350-a2fd-49e88665218a`

(deck@steamdeck aletheia-forensis)$ sed -n '1,220p' /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/operator/build.py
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
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `a5f6fe0f-0080-433f-9bd6-f075fd0781ab`

(deck@steamdeck aletheia-forensis)$ sed -n '1,240p' /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/cli.py
from __future__ import annotations

import argparse
import runpy
import sys
from typing import List, Optional


# Map user-facing subcommands -> existing module entrypoints.
# We intentionally execute these modules "as __main__" so that any existing
# CLI blocks inside them run without us changing locked subsystem code.
MODULE_BY_COMMAND = {
    "run-library": "aletheia_forensis.run_library",
    "dupe-mislabel": "aletheia_forensis.runners.dupe_mislabel_snapshot",
    "quality": "aletheia_forensis.runners.quality_snapshot",
    "plan": "aletheia_forensis.runners.correction_plan_snapshot",
    "dry-run": "aletheia_forensis.runners.correction_dry_run",
    "apply": "aletheia_forensis.runners.correction_apply",
    "operator-reports": "aletheia_forensis.runners.operator_reports",
}


def _build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="python -m aletheia_forensis",
        description=(
            "Aletheia Forensis operator CLI wrapper.\n"
            "This is a thin entrypoint that delegates to existing runner modules."
        ),
        formatter_class=argparse.RawTextHelpFormatter,
    )

    sub = p.add_subparsers(dest="command")

    for cmd, mod in sorted(MODULE_BY_COMMAND.items(), key=lambda kv: kv[0]):
        sp = sub.add_parser(
            cmd,
            help=f"Run {mod} as a CLI module",
            formatter_class=argparse.RawTextHelpFormatter,
        )
        sp.add_argument(
            "args",
            nargs=argparse.REMAINDER,
            help=(
                "Arguments forwarded to the underlying module.\n"
                "Tip: use '--' before forwarded args to avoid argparse ambiguity.\n"
                "Example:\n"
                "  python -m aletheia_forensis run-library -- --help"
            ),
        )

    return p


def _run_module_as_main(module_name: str, argv_tail: List[str]) -> int:
    # Make forwarded argv visible to the delegated module exactly as if it were run directly.
    sys.argv = [module_name] + argv_tail

    try:
        runpy.run_module(module_name, run_name="__main__")
        return 0
    except SystemExit as e:
        # Respect explicit exit codes from the delegated module.
        code = e.code
        if code is None:
            return 0
        if isinstance(code, int):
            return code
        return 1


def main(argv: Optional[List[str]] = None) -> int:
    parser = _build_parser()
    ns = parser.parse_args(argv)

    if not ns.command:
        parser.print_help(sys.stdout)
        return 2

    module_name = MODULE_BY_COMMAND.get(ns.command)
    if not module_name:
        parser.print_help(sys.stdout)
        return 2

    forwarded = list(ns.args or [])
    if forwarded[:1] == ["--"]:
        forwarded = forwarded[1:]

    return _run_module_as_main(module_name, forwarded)
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `19362b98-9397-43bc-83f3-fc7aed2e045d`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis --help
usage: python -m aletheia_forensis [-h]
                                   {apply,doctor-report,dry-run,dupe-mislabel,operator-reports,plan,quality,run-library} ...

Aletheia Forensis operator CLI wrapper.
This is a thin entrypoint that delegates to existing runner modules.

positional arguments:
  {apply,doctor-report,dry-run,dupe-mislabel,operator-reports,plan,quality,run-library}
    apply               Run aletheia_forensis.runners.correction_apply as a CLI module
    doctor-report       Run aletheia_forensis.runners.doctor_report_cli as a CLI module
    dry-run             Run aletheia_forensis.runners.correction_dry_run as a CLI module
    dupe-mislabel       Run aletheia_forensis.runners.dupe_mislabel_snapshot as a CLI module
    operator-reports    Run aletheia_forensis.runners.operator_reports as a CLI module
    plan                Run aletheia_forensis.runners.correction_plan_snapshot as a CLI module
    quality             Run aletheia_forensis.runners.quality_snapshot as a CLI module
    run-library         Run aletheia_forensis.run_library as a CLI module

options:
  -h, --help            show this help message and exit
(deck@steamdeck aletheia-forensis)$ 

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis doctor-report -- --help
usage: python -m aletheia_forensis.runners.doctor_report_cli [-h] {build} ...

Build (ID-bind) a DoctorReport artifact deterministically.

positional arguments:
  {build}
    build     Compute doctor_report_id and validate the DoctorReport JSON

options:
  -h, --help  show this help message and exit
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `e1b0c223-f2c2-4f5d-b91e-4e5be1cad0ee`

(deck@steamdeck aletheia-forensis)$ sed -n '1,260p' /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/dupe_mislabel_snapshot.py
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Dict, List

from aletheia_forensis.dupe_mislabel.duplicate_object import (
    TIER_1,
    build_duplicate_object,
)
from aletheia_forensis.dupe_mislabel.correction_plan import (
    ACTION_MARK_REDUNDANT,
    PlanItemInput,
    build_correction_plan,
)


def _is_probable_evidence_object(obj: Dict[str, Any]) -> bool:
    # We cannot rely on object_type (your objects have it NULL / absent).
    # So: EvidenceObjects reliably contain an evidence_object_id AND a file_hash (or file_id).
    if not isinstance(obj, dict):
        return False
    if "evidence_object_id" not in obj:
        return False
    if "evidence_snapshot_id" not in obj:
        return False
    if ("file_hash" not in obj) and ("file_id" not in obj):
        return False
    return True


def _file_id_from_evidence_obj(obj: Dict[str, Any]) -> str:
    # Locked convention elsewhere: file_id == file_hash (blake3:...)
    if "file_hash" in obj and isinstance(obj["file_hash"], str):
        return obj["file_hash"]
    if "file_id" in obj and isinstance(obj["file_id"], str):
        return obj["file_id"]
    raise KeyError("EvidenceObject missing file_hash/file_id")


def _load_objects(objects_root: Path) -> List[Dict[str, Any]]:
    """
    Load all JSON objects under the EvidenceObject store root.

    CRITICAL:
    EvidenceObjects are sharded under subdirectories (e.g. bl/), so discovery MUST be recursive.
    Determinism: iterate paths in sorted order.
    """
    out: List[Dict[str, Any]] = []
    if not objects_root.exists():
        return out

    # Deterministic recursive scan (supports sharded directories like bl/).
    paths = sorted(
        (p for p in objects_root.rglob("*.json") if p.is_file()),
        key=lambda p: p.as_posix(),
    )

    for p in paths:
        try:
            out.append(json.loads(p.read_text("utf-8")))
        except Exception:
            # Ignore corrupt/non-json entries
            continue
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="python -m aletheia_forensis.runners.dupe_mislabel_snapshot")
    ap.add_argument("--repo-root", required=True)
    ap.add_argument("--policy-snapshot-id", required=True)
    ap.add_argument("--evidence-snapshot-id", required=True)
    ap.add_argument("--toolchain-manifest-id", required=True)
    args = ap.parse_args(argv)

    repo_root = Path(args.repo_root)
    objects_root = repo_root / "evidence_store" / "objects" / "blake3"

    all_objs = _load_objects(objects_root)

    evidence_objs = [
        o
        for o in all_objs
        if _is_probable_evidence_object(o) and o.get("evidence_snapshot_id") == args.evidence_snapshot_id
    ]

    # Deterministic ordering so that "keep first, mark rest redundant" is stable.
    evidence_objs = sorted(
        evidence_objs,
        key=lambda o: (
            str(o.get("file_hash") or o.get("file_id") or ""),
            str(o.get("evidence_object_id") or ""),
        ),
    )

    # If we still have <2 EvidenceObjects, there's no basis to propose redundancy actions.
    # Emit a schema-valid NO-OP plan with empty plan_items (per CorrectionPlanSchema:1 plan_items.minItems=0).
    if len(evidence_objs) < 2:
        plan = build_correction_plan(
            policy_snapshot_id=args.policy_snapshot_id,
            evidence_snapshot_ids=[args.evidence_snapshot_id],
            toolchain_manifest_id=args.toolchain_manifest_id,
            plan_items=[],
            dry_run_only=True,
            requires_subsystem5_approval=True,
            reversibility_statement="NO_OP_NO_TIER1_DUPLICATES_DETECTED",
        )
        print(json.dumps(plan, indent=2))
        return 0

    # Tier-1 duplicate detection: same authoritative file_id/file_hash.
    by_file_id: Dict[str, List[Dict[str, Any]]] = {}
    for eo in evidence_objs:
        fid = _file_id_from_evidence_obj(eo)
        by_file_id.setdefault(fid, []).append(eo)

    duplicate_objects: List[Dict[str, Any]] = []
    plan_items: List[PlanItemInput] = []

    for fid, group in sorted(by_file_id.items(), key=lambda kv: kv[0]):
        if len(group) < 2:
            continue

        # Deterministic: compare all pairs in the group
        for i in range(len(group)):
            for j in range(i + 1, len(group)):
                dup = build_duplicate_object(
                    policy_snapshot_id=args.policy_snapshot_id,
                    evidence_snapshot_id=args.evidence_snapshot_id,
                    toolchain_manifest_id=args.toolchain_manifest_id,
                    file_a_id=fid,
                    file_b_id=fid,
                    tier=TIER_1,
                    file_hash_a=fid,
                    file_hash_b=fid,
                    identity_stop_state_a="UNKNOWN",
                    identity_stop_state_b="UNKNOWN",
                    policy_lineage_compatible=True,
                    evidence_ids=[args.evidence_snapshot_id],
                )
                duplicate_objects.append(dup)

        # Deterministic redundant choice: keep first, mark the rest redundant
        for redundant in group[1:]:
            plan_items.append(
                PlanItemInput(
                    action_type=ACTION_MARK_REDUNDANT,
                    target_file_id=_file_id_from_evidence_obj(redundant),
                    duplicate_object_ids=[
                        d.get("duplicate_object_id")
                        for d in duplicate_objects
                        if d.get("file_a_id") == fid
                    ],
                    mislabel_object_ids=[],
                    evidence_ids=[args.evidence_snapshot_id],
                    preconditions=[],
                )
            )

    # If no duplicates were detected, emit a schema-valid NO-OP plan with empty plan_items.
    if not plan_items:
        plan = build_correction_plan(
            policy_snapshot_id=args.policy_snapshot_id,
            evidence_snapshot_ids=[args.evidence_snapshot_id],
            toolchain_manifest_id=args.toolchain_manifest_id,
            plan_items=[],
            dry_run_only=True,
            requires_subsystem5_approval=True,
            reversibility_statement="NO_OP_NO_TIER1_DUPLICATES_DETECTED",
        )
        print(json.dumps(plan, indent=2))
        return 0

    plan = build_correction_plan(
        policy_snapshot_id=args.policy_snapshot_id,
        evidence_snapshot_ids=[args.evidence_snapshot_id],
        toolchain_manifest_id=args.toolchain_manifest_id,
        plan_items=plan_items,
        dry_run_only=True,
        requires_subsystem5_approval=True,
        reversibility_statement="DRY_RUN_ONLY_LOCAL_DUPLICATE_RESOLUTION",
    )
    print(json.dumps(plan, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `e2c0dc18-cdd1-41d6-85e1-e093c62772ea`

(deck@steamdeck aletheia-forensis)$ sed -n '1,260p' /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/correction_dry_run.py
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Dict, Mapping

from aletheia_forensis.safety.from_correction_plan import build_dry_run_report
from aletheia_forensis.util.atomic_write import write_json_atomic


def build_safety_dry_run_report_from_correction_plan(
    *,
    correction_plan: Mapping[str, Any],
    file_location_index: Mapping[str, Any],
    media_root: Path,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    toolchain_manifest_id: str,
) -> Dict[str, Any]:
    """
    Test-facing convenience wrapper.

    Current safety dry-run report derivation is driven by the correction_plan.
    The extra parameters are accepted to match the runner-level contract used
    by apply/approval workflows and future path-resolution checks.
    """
    # Minimal hard checks for sanity (do not invent schema fields here).
    if not isinstance(file_location_index, Mapping):
        raise TypeError("file_location_index must be a mapping")
    if not isinstance(media_root, Path):
        media_root = Path(media_root)

    # Ensure provided bindings are not empty (caller may supply redundant bindings).
    for k, v in (
        ("evidence_snapshot_id", evidence_snapshot_id),
        ("policy_snapshot_id", policy_snapshot_id),
        ("toolchain_manifest_id", toolchain_manifest_id),
    ):
        if not isinstance(v, str) or not v:
            raise ValueError(f"{k} missing/invalid")

    # For now: report is computed from the plan (which already carries bindings).
    return build_dry_run_report(correction_plan=correction_plan)


def _load_plan(*, repo_root: Path, plan_id: str) -> Dict[str, Any]:
    plans_root = repo_root / "evidence_store" / "plans" / "correction_plans" / "blake3"
    fn = plan_id.replace(":", "_") + ".json"
    p = plans_root / fn
    if not p.exists():
        raise SystemExit(f"ERROR: plan snapshot not found: {p}")
    return json.loads(p.read_text(encoding="utf-8"))


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="python -m aletheia_forensis.runners.correction_dry_run")
    ap.add_argument("--repo-root", required=True)
    ap.add_argument("--plan-id", required=True)
    args = ap.parse_args(argv)

    repo_root = Path(args.repo_root)
    plan = _load_plan(repo_root=repo_root, plan_id=str(args.plan_id))

    report = build_dry_run_report(correction_plan=plan)

    artifact_id = str(report.get("artifact_id") or "")
    if not artifact_id:
        raise SystemExit("ERROR: dry run report missing required field: artifact_id")

    out_dir = repo_root / "evidence_store" / "reports" / "correction_dry_run" / "blake3"
    out_dir.mkdir(parents=True, exist_ok=True)

    out_path = out_dir / f"{artifact_id.replace(':', '_')}.json"
    write_json_atomic(out_path, report)

    print(str(out_path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `197217b8-0edf-4307-9562-a1fede3a2e7b`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis --help
usage: python -m aletheia_forensis [-h]
                                   {pipeline,apply,doctor-report,dry-run,dupe-mislabel,operator-reports,plan,quality,run-library} ...

Aletheia Forensis operator CLI wrapper.
This is a thin entrypoint that delegates to existing runner modules.
It also provides a composite 'pipeline' command for end-to-end ergonomics.

positional arguments:
  {pipeline,apply,doctor-report,dry-run,dupe-mislabel,operator-reports,plan,quality,run-library}
    pipeline            Run dupe/mislabel -> persist plan -> safety dry-run (end-to-end operator path)
    apply               Run aletheia_forensis.runners.correction_apply as a CLI module
    doctor-report       Run aletheia_forensis.runners.doctor_report_cli as a CLI module
    dry-run             Run aletheia_forensis.runners.correction_dry_run as a CLI module
    dupe-mislabel       Run aletheia_forensis.runners.dupe_mislabel_snapshot as a CLI module
    operator-reports    Run aletheia_forensis.runners.operator_reports as a CLI module
    plan                Run aletheia_forensis.runners.correction_plan_snapshot as a CLI module
    quality             Run aletheia_forensis.runners.quality_snapshot as a CLI module
    run-library         Run aletheia_forensis.run_library as a CLI module

options:
  -h, --help            show this help message and exit
(deck@steamdeck aletheia-forensis)$ 

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis pipeline \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1 \
  --evidence-snapshot-id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 \
  --toolchain-manifest-id <YOUR_TOOLCHAIN_MANIFEST_ID>
bash: syntax error near unexpected token `newline'
(2)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `7faba70a-b53b-4b19-8cba-574af513358e`

(2)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis pipeline \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1 \
  --evidence-snapshot-id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 \
  --toolchain-manifest-id blake3:fc9f1301c02960bbe06ddbcc980c065ce616af41d7b07a158d9b9e51eb7d342d
{
  "dry_run_report_path": "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/correction_dry_run/blake3/blake3_e450b6b4004a512b4a2bd0139b753d7d22b57bbd42760cb3dd46e3cbae9d605e.json",
  "plan_id": "blake3:18e56a99df301237411408aaf8c5d85414574b23163e6b9b90fc42afbba6397e",
  "plan_path": "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/plans/correction_plans/blake3/blake3_18e56a99df301237411408aaf8c5d85414574b23163e6b9b90fc42afbba6397e.json"
}
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `6f1bd8bb-41ce-428b-b0fd-0bfc880e68b1`

(deck@steamdeck aletheia-forensis)$ python3 - <<'PY'
import json
from pathlib import Path

p = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/correction_dry_run/blake3/blake3_e450b6b4004a512b4a2bd0139b753d7d22b57bbd42760cb3dd46e3cbae9d605e.json")
obj = json.loads(p.read_text(encoding="utf-8"))

keys = ["artifact_id", "stop_state", "would_happen", "approval_request_allowed", "notes"]
print(json.dumps({k: obj.get(k) for k in keys}, indent=2, sort_keys=True))
PY
{
  "approval_request_allowed": false,
  "artifact_id": "blake3:e450b6b4004a512b4a2bd0139b753d7d22b57bbd42760cb3dd46e3cbae9d605e",
  "notes": null,
  "stop_state": "RESOLVED",
  "would_happen": [
    {
      "action": "NO_OP",
      "notes": "NO_VALID_PLAN_ITEMS",
      "reversible": true,
      "target_ids": [
        "blake3:18e56a99df301237411408aaf8c5d85414574b23163e6b9b90fc42afbba6397e"
      ]
    }
  ]
}
(deck@steamdeck aletheia-forensis)$ 
