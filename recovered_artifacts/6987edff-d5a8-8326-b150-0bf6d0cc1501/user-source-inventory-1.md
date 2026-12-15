# Actual source and schema inventory, part 1

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9f. AI Operator _ Library Doctor_6987edff-d5a8-8326-b150-0bf6d0cc1501.raw.json` (blob `d778f0ae8f338e553075acd2a36af971ea54748f`); Markdown blob `2d97cc609027de25fa63279558e32ae89eb0c6b3`. Historical evidence only, not new authorization or runtime certification.

## Source user message `cd4bdb59-d5e4-4973-90f3-8072c8eaaea5`

(deck@ExosSteamDeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis

echo "=== OPERATOR TREE ==="
tree -a -L 4 src/aletheia_forensis/operator || true

echo "=== SAFETY TREE ==="
tree -a -L 4 src/aletheia_forensis/safety

echo "=== TERMINATION TREE ==="
tree -a -L 4 src/aletheia_forensis/termination

echo "=== FIND CLI ENTRYPOINTS ==="
rg -n "if __name__ == .__main__." -S src/aletheia_forensis | head -n 200

echo "=== FIND EXISTING OPERATOR REPORT / DOCTOR REPORT ==="
rg -n "DoctorReport|operator_reports|POSSIBLE_SAME_RUNTIME|POSSIBLE_EPISODIC_CONTENT" -S src/aletheia_forensis | head -n 200

echo "=== FIND SAFETY PLAN/APPLY SURFACES ==="
rg -n "PlanSchema_1|ApprovalRequestSchema_1|ApprovalRecordSchema_1|DryRunReportSchema_1|RejectionRecordSchema_1|StopArtifactSchema_1" -S src/aletheia_forensis/safety | head -n 200

echo "=== FIND ANY EXISTING 'apply' OR FILESYSTEM MUTATION LAYER ==="
rg -n "os\.rename|shutil\.move|unlink\(|rmdir\(|replace\(|quarantine" -S src/aletheia_forensis | head -n 200
=== OPERATOR TREE ===
src/aletheia_forensis/operator
├── build.py
├── ids.py
├── __init__.py
├── object.py
├── __pycache__
│   ├── build.cpython-313.pyc
│   ├── ids.cpython-313.pyc
│   ├── __init__.cpython-313.pyc
│   ├── runner.cpython-313.pyc
│   └── validate.cpython-313.pyc
├── README.md
├── runner.py
├── schemas
│   ├── DoctorReportSchema_1.json
│   ├── __init__.py
│   ├── OperatorRunSchema_1.json
│   ├── OperatorScopeSchema_1.json
│   └── __pycache__
│       └── __init__.cpython-313.pyc
├── tests
│   ├── __init__.py
│   ├── __pycache__
│   │   ├── __init__.cpython-313.pyc
│   │   ├── test_doctor_report_schema.cpython-313-pytest-9.0.2.pyc
│   │   └── test_operator_doctor_report_persist.cpython-313-pytest-9.0.2.pyc
│   ├── test_doctor_report_determinism.py
│   ├── test_doctor_report_schema.py
│   ├── test_operator_doctor_report_persist.py
│   ├── test_operator_import_boundary.py
│   ├── test_operator_run_binding.py
│   └── test_operator_scope_validation.py
└── validate.py

6 directories, 27 files
=== SAFETY TREE ===
src/aletheia_forensis/safety
├── build.py
├── evaluator.py
├── evaluator_types.py
├── ids.py
├── __init__.py
├── __pycache__
│   ├── build.cpython-313.pyc
│   ├── evaluator.cpython-313.pyc
│   ├── evaluator_types.cpython-313.pyc
│   ├── ids.cpython-313.pyc
│   ├── __init__.cpython-313.pyc
│   ├── rejection.cpython-313.pyc
│   ├── scope_lock.cpython-313.pyc
│   └── validate.cpython-313.pyc
├── rejection.py
├── schemas
│   ├── ApprovalRecordSchema_1.json
│   ├── ApprovalRequestSchema_1.json
│   ├── DryRunReportSchema_1.json
│   ├── PlanSchema_1.json
│   ├── RejectionRecordSchema_1.json
│   └── StopArtifactSchema_1.json
├── scope_lock.py
├── tests
│   ├── __pycache__
│   │   ├── test_approval_validation.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_build_min.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_evaluator_determinism.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_evaluator_happy_path.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_evaluator_policy_rejection.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_evaluator_structural_halts.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_plan_validation.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_rejection_record.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_scope_lock_determinism.cpython-313-pytest-9.0.2.pyc
│   │   └── test_validate.cpython-313-pytest-9.0.2.pyc
│   ├── test_approval_validation.py
│   ├── test_build_min.py
│   ├── test_evaluator_determinism.py
│   ├── test_evaluator_happy_path.py
│   ├── test_evaluator_policy_rejection.py
│   ├── test_evaluator_structural_halts.py
│   ├── test_plan_validation.py
│   ├── test_rejection_record.py
│   ├── test_scope_lock_determinism.py
│   └── test_validate.py
└── validate.py

5 directories, 42 files
=== TERMINATION TREE ===
src/aletheia_forensis/termination
├── absence.py
├── admissibility.py
├── claims.py
├── dependencies.py
├── determinism.py
├── orchestrator.py
├── outcomes.py
├── propagate.py
├── __pycache__
│   ├── absence.cpython-313.pyc
│   ├── admissibility.cpython-313.pyc
│   ├── claims.cpython-313.pyc
│   ├── dependencies.cpython-313.pyc
│   ├── determinism.cpython-313.pyc
│   ├── orchestrator.cpython-313.pyc
│   ├── outcomes.cpython-313.pyc
│   ├── propagate.cpython-313.pyc
│   ├── scope.cpython-313.pyc
│   ├── stop_states.cpython-313.pyc
│   ├── terminal.cpython-313.pyc
│   └── validate.cpython-313.pyc
├── schemas
│   ├── ClaimAbsenceSchema_1.json
│   ├── ClaimDependencySchema_1.json
│   ├── ClaimSchema_1.json
│   ├── DeterminismEnvelopeSchema_1.json
│   ├── EvidenceAdmissibilitySchema_1.json
│   ├── StopStateSchema_1.json
│   └── TerminalOutputSchema_1.json
├── scope.py
├── stop_states.py
├── terminal.py
├── tests
│   ├── __pycache__
│   │   ├── test_absence_recording.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_claim_outcomes_closed.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_determinism_envelope_binding.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_evidence_admissibility.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_runtime_enforcement.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_scope_exhaustiveness.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_stop_state_propagation.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_terminal_output_exclusivity.cpython-313-pytest-9.0.2.pyc
│   │   └── test_undefined_behavior_halts.cpython-313-pytest-9.0.2.pyc
│   ├── test_absence_recording.py
│   ├── test_claim_outcomes_closed.py
│   ├── test_determinism_envelope_binding.py
│   ├── test_evidence_admissibility.py
│   ├── test_runtime_enforcement.py
│   ├── test_scope_exhaustiveness.py
│   ├── test_stop_state_propagation.py
│   ├── test_terminal_output_exclusivity.py
│   └── test_undefined_behavior_halts.py
└── validate.py

5 directories, 49 files
=== FIND CLI ENTRYPOINTS ===
src/aletheia_forensis/dev_smoke.py:88:if __name__ == "__main__":
src/aletheia_forensis/dev_diagnosis_test.py:779:if __name__ == "__main__":
src/aletheia_forensis/dev_smoke_quality.py:85:if __name__ == "__main__":
src/aletheia_forensis/advisory/cli.py:297:if __name__ == "__main__":
=== FIND EXISTING OPERATOR REPORT / DOCTOR REPORT ===
src/aletheia_forensis/schema/validate.py:37:    "doctor_report": ("aletheia_forensis.operator.schemas", "DoctorReportSchema_1.json"),
src/aletheia_forensis/dev_diagnosis_test.py:22:from aletheia_forensis.runners.operator_reports import persist_doctor_report
src/aletheia_forensis/dev_diagnosis_test.py:39:_DOCTOR_REPORT_SCHEMA_ID = "https://aletheia-forensis/schemas/operator/DoctorReportSchema_1.json"
src/aletheia_forensis/dev_diagnosis_test.py:435:                        "finding_code": "POSSIBLE_SAME_RUNTIME",
src/aletheia_forensis/dev_diagnosis_test.py:458:                    "finding_code": "POSSIBLE_EPISODIC_CONTENT",
src/aletheia_forensis/dev_diagnosis_test.py:765:        expected.append("POSSIBLE_SAME_RUNTIME")
src/aletheia_forensis/dev_diagnosis_test.py:768:        expected.append("POSSIBLE_EPISODIC_CONTENT")
src/aletheia_forensis/operator/schemas/DoctorReportSchema_1.json:3:  "schema_id": "https://aletheia-forensis/schemas/operator/DoctorReportSchema_1.json",
src/aletheia_forensis/operator/schemas/DoctorReportSchema_1.json:5:  "title": "DoctorReportSchema_1",
src/aletheia_forensis/operator/schemas/DoctorReportSchema_1.json:22:      "const": "https://aletheia-forensis/schemas/operator/DoctorReportSchema_1.json"
src/aletheia_forensis/operator/object.py:33:class DoctorReport:
src/aletheia_forensis/operator/README.md:6:(DoctorReports), which may later propose actions under governance.
src/aletheia_forensis/operator/tests/test_doctor_report_schema.py:11:        "schema_id": "https://aletheia-forensis/schemas/operator/DoctorReportSchema_1.json",
src/aletheia_forensis/operator/validate.py:63:        raise ValueError("DoctorReport.inputs must be non-empty")
src/aletheia_forensis/operator/validate.py:66:            raise ValueError("DoctorReport.inputs must be authoritative=true")
src/aletheia_forensis/operator/validate.py:69:            raise ValueError("DoctorReport.inputs[].artifact_id must be a non-empty string")
src/aletheia_forensis/operator/validate.py:70:        _reject_path_like([aid], "DoctorReport.inputs[].artifact_id")
src/aletheia_forensis/operator/validate.py:75:        raise ValueError("DoctorReport.operator_scope must be an object")
src/aletheia_forensis/operator/tests/test_operator_doctor_report_persist.py:8:from aletheia_forensis.runners.operator_reports import persist_doctor_report
src/aletheia_forensis/operator/tests/test_operator_doctor_report_persist.py:13:        "schema_id": "https://aletheia-forensis/schemas/operator/DoctorReportSchema_1.json",
src/aletheia_forensis/operator/tests/test_operator_doctor_report_persist.py:58:    assert out_path.parent.name == "operator_reports"
src/aletheia_forensis/operator/tests/test_operator_doctor_report_persist.py:68:    - DoctorReports may contain >1 findings (e.g., DUPLICATE_CONTENT + POSSIBLE_SAME_RUNTIME).
src/aletheia_forensis/operator/tests/test_operator_doctor_report_persist.py:83:            "finding_code": "POSSIBLE_SAME_RUNTIME",
src/aletheia_forensis/operator/tests/test_operator_doctor_report_persist.py:98:    assert "POSSIBLE_SAME_RUNTIME" in codes
src/aletheia_forensis/operator/tests/test_doctor_report_determinism.py:6:        "schema_id": "https://aletheia-forensis/schemas/operator/DoctorReportSchema_1.json",
src/aletheia_forensis/runners/operator_reports.py:30:    Persist a DoctorReport JSON artifact under:
src/aletheia_forensis/runners/operator_reports.py:31:      <evidence_store_root>/operator_reports/<doctor_report_id>.json
src/aletheia_forensis/runners/operator_reports.py:39:        raise OperatorReportPersistError("DoctorReport missing doctor_report_id")
src/aletheia_forensis/runners/operator_reports.py:41:    out_dir = evidence_store_root / "operator_reports"
=== FIND SAFETY PLAN/APPLY SURFACES ===
src/aletheia_forensis/safety/evaluator.py:84:    - RejectionRecordSchema_1.json sets stop_state = const "HALT_STRUCTURAL".
src/aletheia_forensis/safety/evaluator_types.py:30:    # Canonical, schema-validated SafetyPlan (PlanSchema_1.json)
src/aletheia_forensis/safety/validate.py:27:        "SafetyDryRunReportSchema:1", "DryRunReportSchema_1.json"
src/aletheia_forensis/safety/validate.py:30:        "SafetyApprovalRequestSchema:1", "ApprovalRequestSchema_1.json"
src/aletheia_forensis/safety/validate.py:33:        "SafetyApprovalRecordSchema:1", "ApprovalRecordSchema_1.json"
src/aletheia_forensis/safety/validate.py:36:        "SafetyStopArtifactSchema:1", "StopArtifactSchema_1.json"
src/aletheia_forensis/safety/validate.py:39:        "SafetyRejectionRecordSchema:1", "RejectionRecordSchema_1.json"
src/aletheia_forensis/safety/validate.py:41:    "SafetyPlanSchema:1": _SchemaRef("SafetyPlanSchema:1", "PlanSchema_1.json"),
=== FIND ANY EXISTING 'apply' OR FILESYSTEM MUTATION LAYER ===
src/aletheia_forensis/archive/naming.py:154:            cleaned = cleaned.replace(ch, "_")
src/aletheia_forensis/toolchain/persist.py:67:    tmp.replace(out_path)
src/aletheia_forensis/policy/snapshot_store.py:30:        .replace(microsecond=0)
src/aletheia_forensis/policy/snapshot_store.py:32:        .replace("+00:00", "Z")
src/aletheia_forensis/policy/snapshot_store.py:37:    return snapshot_id.replace(":", "_")
src/aletheia_forensis/safety/build.py:16:    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
src/aletheia_forensis/quality/persist.py:153:    tmp_path.replace(target_path)
src/aletheia_forensis/safety/rejection.py:12:    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
src/aletheia_forensis/runners/operator_reports.py:21:    os.replace(tmp, path)
src/aletheia_forensis/storage/locks.py:32:            os.unlink(self.lock_path)
src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py:44:    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
src/aletheia_forensis/storage/atomic.py:19:    os.replace(tmp_path, path)
src/aletheia_forensis/storage/atomic.py:38:    os.replace(tmp_path, path)
src/aletheia_forensis/dupe_mislabel/duplicate_object.py:81:    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
src/aletheia_forensis/dupe_mislabel/mislabel_object.py:43:    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
src/aletheia_forensis/dupe_mislabel/correction_plan.py:35:    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
src/aletheia_forensis/evidence/snapshot.py:147:        .replace(microsecond=0)
src/aletheia_forensis/evidence/snapshot.py:149:        .replace("+00:00", "Z")
src/aletheia_forensis/evidence/snapshot.py:154:    return snapshot_id.replace(":", "_")
src/aletheia_forensis/tests/test_policy_snapshot_store.py:51:        p.write_text(txt.replace('"x":1', '"x":2'), "utf-8")
(deck@ExosSteamDeck aletheia-forensis)$ 

---

## Source user message `c84c6f5b-5671-4497-be2a-ee84589bb847`

echo "=== operator/object.py ==="
sed -n '1,260p' src/aletheia_forensis/operator/object.py

echo "=== operator/validate.py ==="
sed -n '1,260p' src/aletheia_forensis/operator/validate.py

echo "=== safety/evaluator.py ==="
sed -n '1,320p' src/aletheia_forensis/safety/evaluator.py

echo "=== safety/build.py ==="
sed -n '1,260p' src/aletheia_forensis/safety/build.py

echo "=== safety/evaluator_types.py ==="
sed -n '1,260p' src/aletheia_forensis/safety/evaluator_types.py

echo "=== safety/scope_lock.py ==="
sed -n '1,320p' src/aletheia_forensis/safety/scope_lock.py

echo "=== safety/validate.py ==="
sed -n '1,260p' src/aletheia_forensis/safety/validate.py
=== operator/runner.py ===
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
=== operator/build.py ===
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
=== operator/object.py ===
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
=== operator/validate.py ===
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
=== safety/evaluator.py ===
from __future__ import annotations

from typing import Any, Dict, List, Optional

from aletheia_forensis.safety.evaluator_types import (
    SafetyDryRunResult,
    SafetyEvaluationResult,
    SafetyEvaluatorInputs,
    SafetyRejectionResult,
    SafetyStopResult,
)
from aletheia_forensis.safety.build import (
    build_approval_request,
    build_dry_run_report,
    build_stop_artifact,
)
from aletheia_forensis.safety.rejection import build_rejection_record
from aletheia_forensis.safety.validate import (
    SafetySchemaError,
    validate_approval_request_strict,
    validate_dry_run_report_strict,
    validate_plan_strict,
    validate_rejection_record_strict,
    validate_stop_artifact_strict,
)

# ────────────────────────────────────────
# LOCKED PLACEHOLDER SEMANTICS (AUTHORITATIVE)
# ────────────────────────────────────────

PLACEHOLDER_ACTION: str = "NOOP_PLACEHOLDER"

PLACEHOLDER_NOTES: str = (
    "SafetyPlanSchema:1 contains orchestration IDs only; "
    "evaluator did not derive executable actions."
)

PLACEHOLDER_WOULD_NOT_HAPPEN: str = (
    "No executable actions derived by evaluator from SafetyPlanSchema:1 (IDs-only)."
)


def _detail_reason(detail: Optional[str]) -> List[str]:
    """
    StopArtifactSchema:1 does not allow notes or extra properties.
    Any detail must be encoded into reasons[].
    """
    if not detail:
        return []
    return [f"DETAIL:{detail}"]


def _stop(
    *,
    inputs: SafetyEvaluatorInputs,
    stop_state: str,
    reasons: List[str],
    blocking_object_ids: Optional[List[str]] = None,
    detail: Optional[str] = None,
) -> SafetyStopResult:
    stop = build_stop_artifact(
        evidence_snapshot_id=inputs.evidence_snapshot_id,
        policy_snapshot_id=inputs.policy_snapshot_id,
        stop_state=stop_state,
        reasons=list(reasons) + _detail_reason(detail),
        blocking_object_ids=list(blocking_object_ids or []),
        toolchain_manifest_id=inputs.toolchain_manifest_id,
    )
    validate_stop_artifact_strict(stop)
    return SafetyStopResult(kind="STOP", stop_artifact=stop)


def _reject(
    *,
    inputs: SafetyEvaluatorInputs,
    reasons: List[str],
    blocking_object_ids: Optional[List[str]] = None,
    notes: Optional[str] = None,
) -> SafetyRejectionResult:
    """
    Build a RejectionRecord.

    IMPORTANT (schema-locked):
    - RejectionRecordSchema_1.json sets stop_state = const "HALT_STRUCTURAL".
      Therefore callers MUST NOT supply an arbitrary stop_state.
    """
    rej = build_rejection_record(
        evidence_snapshot_id=inputs.evidence_snapshot_id,
        policy_snapshot_id=inputs.policy_snapshot_id,
        reasons=reasons,
        blocking_object_ids=list(blocking_object_ids or []),
        toolchain_manifest_id=inputs.toolchain_manifest_id,
        notes=notes,
    )
    validate_rejection_record_strict(rej)
    return SafetyRejectionResult(kind="REJECT", rejection_record=rej)


def _require_ids_match_plan(inputs: SafetyEvaluatorInputs) -> Optional[SafetyStopResult]:
    plan = inputs.plan
    plan_pol = plan.get("policy_snapshot_id")
    plan_evi = plan.get("evidence_snapshot_id")

    if plan_pol is None or plan_evi is None:
        return _stop(
            inputs=inputs,
            stop_state="HALT_STRUCTURAL",
            reasons=["PLAN_MISSING_SNAPSHOT_IDS"],
        )

    if plan_pol != inputs.policy_snapshot_id or plan_evi != inputs.evidence_snapshot_id:
        return _stop(
            inputs=inputs,
            stop_state="HALT_CONFLICT",
            reasons=["SNAPSHOT_ID_MISMATCH"],
        )

    return None


def evaluate_safety(inputs: SafetyEvaluatorInputs) -> SafetyEvaluationResult:
    """
    Safety Evaluator (Subsystem 5d)

    Input SafetyPlanSchema:1 contains only orchestration IDs:
      - plan_id
      - upstream_plan_ids

    This evaluator therefore:
      - validates schema + snapshot binding
      - emits a DryRunReport
      - never executes anything, never mutates anything
    """
    # 1) Strict plan schema validation (hard-fail => StopArtifact).
    try:
        validate_plan_strict(inputs.plan)
    except SafetySchemaError as e:
        return _stop(
            inputs=inputs,
            stop_state="HALT_STRUCTURAL",
            reasons=["PLAN_SCHEMA_INVALID"],
            detail=str(e),
        )

    # 2) Enforce plan snapshot IDs match evaluator inputs.
    stop = _require_ids_match_plan(inputs)
    if stop is not None:
        return stop

    # 3) Extract plan IDs (schema-required).
    plan_id = inputs.plan.get("plan_id")
    upstream_plan_ids = inputs.plan.get("upstream_plan_ids")

    if not isinstance(plan_id, str) or len(plan_id) < 10:
        return _stop(
            inputs=inputs,
            stop_state="HALT_STRUCTURAL",
            reasons=["PLAN_ID_INVALID"],
        )

    if not isinstance(upstream_plan_ids, list) or not upstream_plan_ids:
        return _stop(
            inputs=inputs,
            stop_state="HALT_STRUCTURAL",
            reasons=["UPSTREAM_PLAN_IDS_INVALID"],
        )

    normalized_upstream_ids: List[str] = []
    for x in upstream_plan_ids:
        if not isinstance(x, str) or len(x) < 10:
            return _stop(
                inputs=inputs,
                stop_state="HALT_STRUCTURAL",
                reasons=["UPSTREAM_PLAN_IDS_INVALID"],
            )
        normalized_upstream_ids.append(x)

    normalized_upstream_ids = sorted(normalized_upstream_ids)

    # 4) Build DryRunReport (schema-locked shape).
    dr_inputs: Dict[str, Any] = {
        "plan_ids": [plan_id],
        "upstream_object_ids": normalized_upstream_ids,
    }

    would_happen = [
        {
            "action": PLACEHOLDER_ACTION,
            "target_ids": [plan_id],
            "reversible": True,
            "notes": PLACEHOLDER_NOTES,
        }
    ]

    would_not_happen = [PLACEHOLDER_WOULD_NOT_HAPPEN]

    dry_run = build_dry_run_report(
        evidence_snapshot_id=inputs.evidence_snapshot_id,
        policy_snapshot_id=inputs.policy_snapshot_id,
        toolchain_manifest_id=inputs.toolchain_manifest_id,
        inputs=dr_inputs,
        would_happen=would_happen,
        would_not_happen=would_not_happen,
        cannot_happen=[],
        stop_state="UNKNOWN_PENDING",
        approval_request_allowed=False,
        explanation=PLACEHOLDER_NOTES,
    )
    validate_dry_run_report_strict(dry_run)

    approval_req = None

    # Keep these referenced so the module remains wired without lint churn.
    _ = build_approval_request
    _ = validate_approval_request_strict
    _ = _reject

    return SafetyDryRunResult(
        kind="DRY_RUN",
        dry_run_report=dry_run,
        approval_request=approval_req,
    )
=== safety/build.py ===
from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

from aletheia_forensis.safety.ids import safety_artifact_id
from aletheia_forensis.safety.scope_lock import (
    compute_actions_digest,
    compute_non_actions_digest,
)
from aletheia_forensis.safety.validate import validate_safety_artifact


def _now_utc() -> str:
    # Human-readable timestamp for artifacts. MUST NOT affect deterministic IDs.
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def _finalize_artifact(obj: Dict[str, Any]) -> Dict[str, Any]:
    """
    Determinism rule:
    - artifact_id must be a pure function of deterministic fields.
    - created_utc must not influence artifact_id.

    Therefore:
    1) compute artifact_id without created_utc
    2) then add created_utc
    3) validate the final object
    """
    if "artifact_id" in obj:
        raise ValueError(
            "artifact builder attempted to finalize an object that already has artifact_id"
        )

    # Compute deterministic ID before any wall-clock fields are added.
    obj["artifact_id"] = safety_artifact_id(obj)

    # Add wall-clock metadata after ID computation.
    obj["created_utc"] = _now_utc()

    validate_safety_artifact(obj)
    return obj


def build_dry_run_report(
    *,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    inputs: Dict[str, Any],
    would_happen: List[Dict[str, Any]],
    would_not_happen: List[str],
    cannot_happen: List[Dict[str, Any]],
    stop_state: str,
    approval_request_allowed: bool,
    toolchain_manifest_id: Optional[str] = None,
    explanation: Optional[str] = None,
) -> Dict[str, Any]:
    obj: Dict[str, Any] = {
        "schema_version": "SafetyDryRunReportSchema:1",
        "artifact_type": "DryRunReport",
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "inputs": inputs,
        "would_happen": would_happen,
        # Order-insensitive list => normalize for determinism.
        "would_not_happen": sorted(list(would_not_happen)),
        "cannot_happen": cannot_happen,
        "stop_state": stop_state,
        "approval_request_allowed": approval_request_allowed,
    }

    if toolchain_manifest_id:
        obj["toolchain_manifest_id"] = toolchain_manifest_id
    if explanation:
        obj["explanation"] = explanation

    return _finalize_artifact(obj)


def build_approval_request(
    *,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    plan_ids: List[str],
    dry_run_report: Dict[str, Any],
    toolchain_manifest_id: Optional[str] = None,
    explanation: Optional[str] = None,
) -> Dict[str, Any]:
    # Normalize to ensure determinism and stable scope-lock computation.
    plan_ids_norm = sorted(list(plan_ids))

    scope_lock = {
        "actions_digest": compute_actions_digest(
            plan_ids=plan_ids_norm,
            dry_run_report=dry_run_report,
        ),
        "non_actions_digest": compute_non_actions_digest(
            dry_run_report=dry_run_report,
        ),
    }

    obj: Dict[str, Any] = {
        "schema_version": "SafetyApprovalRequestSchema:1",
        "artifact_type": "ApprovalRequest",
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "plan_ids": plan_ids_norm,
        "dry_run_report_id": dry_run_report["artifact_id"],
        "stop_state": "BLOCKED_HUMAN",
        "scope_lock": scope_lock,
    }

    if toolchain_manifest_id:
        obj["toolchain_manifest_id"] = toolchain_manifest_id
    if explanation:
        obj["explanation"] = explanation

    return _finalize_artifact(obj)


def build_approval_record(
    *,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    approval_request_id: str,
    plan_ids: List[str],
    decision: str,
    human_identity: str,
    stop_state: str,
    toolchain_manifest_id: Optional[str] = None,
    notes: Optional[str] = None,
) -> Dict[str, Any]:
    # Normalize plan_ids for determinism (order-insensitive).
    plan_ids_norm = sorted(list(plan_ids))

    obj: Dict[str, Any] = {
        "schema_version": "SafetyApprovalRecordSchema:1",
        "artifact_type": "ApprovalRecord",
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "approval_request_id": approval_request_id,
        "plan_ids": plan_ids_norm,
        "decision": decision,
        "human_identity": human_identity,
        "stop_state": stop_state,
    }

    if toolchain_manifest_id:
        obj["toolchain_manifest_id"] = toolchain_manifest_id
    if notes:
        obj["notes"] = notes

    return _finalize_artifact(obj)


def build_stop_artifact(
    *,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    stop_state: str,
    reasons: List[str],
    blocking_object_ids: List[str],
    toolchain_manifest_id: Optional[str] = None,
    notes: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Build a StopArtifact.

    IMPORTANT:
    - SafetyStopArtifactSchema:1 does NOT allow 'notes' (additionalProperties=false).
    - We accept 'notes' for backward compatibility with callers, but we MUST NOT
      serialize it onto the StopArtifact object.
    """
    _ = notes  # intentionally discarded (schema forbids it)

    obj: Dict[str, Any] = {
        "schema_version": "SafetyStopArtifactSchema:1",
        "artifact_type": "StopArtifact",
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "stop_state": stop_state,
        # Order-insensitive lists => normalize for determinism.
        "reasons": sorted(list(reasons)),
        "blocking_object_ids": sorted(list(blocking_object_ids)),
    }

    if toolchain_manifest_id:
        obj["toolchain_manifest_id"] = toolchain_manifest_id

    return _finalize_artifact(obj)
=== safety/evaluator_types.py ===
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Optional, Sequence, Literal, Union


JsonDict = Dict[str, Any]


@dataclass(frozen=True)
class SafetyEvaluatorInputs:
    """
    Authoritative inputs for Safety Evaluator (Subsystem 5d).

    Decision-driving:
    - policy_snapshot_id
    - evidence_snapshot_id
    - plan (SafetyPlanSchema:1)

    Non-decision-driving (explanation / trace only):
    - upstream_artifacts
    - inputs (opaque input echo for DryRunReport.inputs)
    """
    policy_snapshot_id: str
    evidence_snapshot_id: str

    # Optional but supported throughout Safety artifacts.
    toolchain_manifest_id: Optional[str]

    # Canonical, schema-validated SafetyPlan (PlanSchema_1.json)
    plan: JsonDict

    # Optional: echo of evaluator inputs for auditability. Must be treated as descriptive.
    # We keep it explicit rather than reusing upstream_artifacts for clarity.
    inputs: Optional[JsonDict] = None

    # Optional: upstream artifacts included only for traceability / explanation.
    upstream_artifacts: Optional[Sequence[JsonDict]] = None


@dataclass(frozen=True)
class SafetyDryRunResult:
    kind: Literal["DRY_RUN"]
    dry_run_report: JsonDict
    approval_request: Optional[JsonDict]


@dataclass(frozen=True)
class SafetyStopResult:
    kind: Literal["STOP"]
    stop_artifact: JsonDict


@dataclass(frozen=True)
class SafetyRejectionResult:
    kind: Literal["REJECT"]
    rejection_record: JsonDict


SafetyEvaluationResult = Union[SafetyDryRunResult, SafetyStopResult, SafetyRejectionResult]
=== safety/scope_lock.py ===
from __future__ import annotations

from typing import Any, Dict, Iterable, List

from aletheia_forensis.core.hashing import blake3_hash
from aletheia_forensis.util.canonical_json import canonical_json_bytes


def _sorted_list(val: Iterable[Any]) -> List[Any]:
    """
    Normalize a list-like value for deterministic hashing.

    - Converts to list
    - Sorts if elements are orderable
    - Preserves order for non-orderable elements (but still materializes)
    """
    lst = list(val)
    try:
        return sorted(lst)
    except TypeError:
        # Fallback: keep original order if elements are not comparable
        return lst


def compute_actions_digest(
    *,
    plan_ids: List[str],
    dry_run_report: Dict[str, Any],
) -> str:
    """
    Digest of everything the approval WOULD authorize.

    Includes (deterministic, canonicalized):
    - plan_ids (sorted)
    - DryRunReport.would_happen
    - DryRunReport.cannot_happen
    """
    payload = {
        "plan_ids": _sorted_list(plan_ids),
        "would_happen": dry_run_report.get("would_happen", []),
        "cannot_happen": dry_run_report.get("cannot_happen", []),
    }

    return "blake3:" + blake3_hash(canonical_json_bytes(payload))


def compute_non_actions_digest(
    *,
    dry_run_report: Dict[str, Any],
) -> str:
    """
    Digest of everything the approval explicitly does NOT authorize.

    Includes:
    - DryRunReport.would_not_happen (normalized)
    """
    payload = {
        "would_not_happen": _sorted_list(
            dry_run_report.get("would_not_happen", [])
        ),
    }

    return "blake3:" + blake3_hash(canonical_json_bytes(payload))
=== safety/validate.py ===
from __future__ import annotations

import json
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Any, Dict, Mapping

import jsonschema


class SafetySchemaError(ValueError):
    """Hard-fail for any safety artifact schema incompatibility or invalid payload."""


@dataclass(frozen=True)
class _SchemaRef:
    schema_version: str
    filename: str


_SCHEMA_DIR = Path(__file__).resolve().parent / "schemas"

# Authoritative list of supported safety schemas.
_SCHEMAS: Dict[str, _SchemaRef] = {
    "SafetyDryRunReportSchema:1": _SchemaRef(
        "SafetyDryRunReportSchema:1", "DryRunReportSchema_1.json"
    ),
    "SafetyApprovalRequestSchema:1": _SchemaRef(
        "SafetyApprovalRequestSchema:1", "ApprovalRequestSchema_1.json"
    ),
    "SafetyApprovalRecordSchema:1": _SchemaRef(
        "SafetyApprovalRecordSchema:1", "ApprovalRecordSchema_1.json"
    ),
    "SafetyStopArtifactSchema:1": _SchemaRef(
        "SafetyStopArtifactSchema:1", "StopArtifactSchema_1.json"
    ),
    "SafetyRejectionRecordSchema:1": _SchemaRef(
        "SafetyRejectionRecordSchema:1", "RejectionRecordSchema_1.json"
    ),
    "SafetyPlanSchema:1": _SchemaRef("SafetyPlanSchema:1", "PlanSchema_1.json"),
}


@lru_cache(maxsize=64)
def _load_schema(schema_version: str) -> Dict[str, Any]:
    ref = _SCHEMAS.get(schema_version)
    if ref is None:
        raise SafetySchemaError(f"unsupported schema_version: {schema_version!r}")

    p = _SCHEMA_DIR / ref.filename
    try:
        raw = p.read_text(encoding="utf-8")
    except FileNotFoundError as e:
        raise SafetySchemaError(f"missing schema file for {schema_version}: {p}") from e

    if not raw.strip():
        raise SafetySchemaError(f"schema file is empty for {schema_version}: {p}")

    try:
        return json.loads(raw)
    except json.JSONDecodeError as e:
        raise SafetySchemaError(
            f"schema file is not valid JSON for {schema_version}: {p} ({e.msg})"
        ) from e


@lru_cache(maxsize=64)
def _validator_for(schema_version: str) -> jsonschema.Draft202012Validator:
    schema = _load_schema(schema_version)
    try:
        jsonschema.Draft202012Validator.check_schema(schema)
    except Exception as e:  # noqa: BLE001
        raise SafetySchemaError(
            f"invalid JSON schema for {schema_version}: {e!r}"
        ) from e
    return jsonschema.Draft202012Validator(schema)


def validate_safety_artifact(obj: Mapping[str, Any]) -> None:
    """
    Validate a Safety subsystem artifact.

    HARD FAILS:
    - missing schema_version
    - unsupported schema_version
    - any jsonschema validation error
    """
    sv = obj.get("schema_version")
    if not isinstance(sv, str) or not sv:
        raise SafetySchemaError("missing or invalid schema_version")

    v = _validator_for(sv)
    try:
        v.validate(instance=dict(obj))
    except jsonschema.ValidationError as e:
        raise SafetySchemaError(f"schema validation failed for {sv}: {e.message}") from e


# -----------------------------------------------------------------------------
# Strict convenience entrypoints (used by evaluator/tests)
# -----------------------------------------------------------------------------


def validate_plan_strict(obj: Mapping[str, Any]) -> None:
    validate_safety_artifact(_require_schema_version(obj, "SafetyPlanSchema:1"))


def validate_dry_run_report_strict(obj: Mapping[str, Any]) -> None:
    validate_safety_artifact(_require_schema_version(obj, "SafetyDryRunReportSchema:1"))


def validate_approval_request_strict(obj: Mapping[str, Any]) -> None:
    validate_safety_artifact(_require_schema_version(obj, "SafetyApprovalRequestSchema:1"))


def validate_approval_record_strict(obj: Mapping[str, Any]) -> None:
    validate_safety_artifact(_require_schema_version(obj, "SafetyApprovalRecordSchema:1"))


def validate_stop_artifact_strict(obj: Mapping[str, Any]) -> None:
    validate_safety_artifact(_require_schema_version(obj, "SafetyStopArtifactSchema:1"))


def validate_rejection_record_strict(obj: Mapping[str, Any]) -> None:
    validate_safety_artifact(_require_schema_version(obj, "SafetyRejectionRecordSchema:1"))


def _require_schema_version(obj: Mapping[str, Any], expected: str) -> Dict[str, Any]:
    sv = obj.get("schema_version")
    if sv != expected:
        raise SafetySchemaError(
            f"schema_version mismatch: expected {expected!r}, got {sv!r}"
        )
    return dict(obj)
(deck@ExosSteamDeck aletheia-forensis)$ 

---

## Source user message `294f82dc-d38e-454c-8abd-6b69e9081c73`

(deck@ExosSteamDeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis

echo "=== dupe_mislabel/correction_plan.py ==="
sed -n '1,320p' src/aletheia_forensis/dupe_mislabel/correction_plan.py

echo "=== dupe_mislabel/*persist* (if any) ==="
rg -n "persist_.*correction|correction_plan.*persist|correction_plan_id" -S src/aletheia_forensis/dupe_mislabel src/aletheia_forensis/runners | head -n 200

echo "=== safety schemas (Plan/DryRun/ApprovalRequest/ApprovalRecord) ==="
sed -n '1,260p' src/aletheia_forensis/safety/schemas/PlanSchema_1.json
sed -n '1,340p' src/aletheia_forensis/safety/schemas/DryRunReportSchema_1.json
sed -n '1,340p' src/aletheia_forensis/safety/schemas/ApprovalRequestSchema_1.json
sed -n '1,340p' src/aletheia_forensis/safety/schemas/ApprovalRecordSchema_1.json
=== dupe_mislabel/correction_plan.py ===
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Sequence

from .ids import blake3_id_from_obj
from .validate import validate_artifact


ACTION_PROPOSE_RENAME = "PROPOSE_RENAME"
ACTION_PROPOSE_MOVE = "PROPOSE_MOVE"
ACTION_MARK_REDUNDANT = "MARK_REDUNDANT"
ACTION_GROUP_UNDER_CANONICAL = "GROUP_UNDER_CANONICAL"

_ALLOWED_ACTIONS = {
    ACTION_PROPOSE_RENAME,
    ACTION_PROPOSE_MOVE,
    ACTION_MARK_REDUNDANT,
    ACTION_GROUP_UNDER_CANONICAL,
}

_FORBIDDEN_ACTIONS = {
    "DELETE",
    "OVERWRITE",
    "TRANSCODE",
    "REMUX",
    "MUTATE_METADATA",
}

STOP_STATE_RESOLVED = "RESOLVED"


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


@dataclass(frozen=True)
class PlanItemInput:
    action_type: str
    target_file_id: str
    proposed_path: Optional[str] = None
    proposed_name: Optional[str] = None
    duplicate_object_ids: Optional[Sequence[str]] = None
    mislabel_object_ids: Optional[Sequence[str]] = None
    evidence_ids: Optional[Sequence[str]] = None
    preconditions: Optional[Sequence[str]] = None

    # Schema wants reversal_recipe as a string
    reversal_recipe: str = "REVERSE_BY_RESTORING_PREVIOUS_PATH_AND_NAME"


class CorrectionPlanError(ValueError):
    pass


def build_correction_plan(
    *,
    policy_snapshot_id: str,
    evidence_snapshot_ids: Sequence[str],
    toolchain_manifest_id: str,
    plan_items: Sequence[PlanItemInput],
    reversibility_statement: str,
    dry_run_only: bool = True,
    requires_subsystem5_approval: bool = True,
) -> Dict[str, Any]:
    """
    LOCKED enforcement:
    - dry_run_only MUST be true (hard-fail if false)
    - requires_subsystem5_approval MUST be true (hard-fail if false)
    - Forbidden operations MUST hard-fail
    - Deterministic plan_hash from canonical content
    """

    if dry_run_only is not True:
        raise CorrectionPlanError("Violation: dry_run_only must be true")
    if requires_subsystem5_approval is not True:
        raise CorrectionPlanError("Violation: requires_subsystem5_approval must be true")
    if not reversibility_statement:
        raise CorrectionPlanError("Missing reversibility_statement")

    built_items: List[Dict[str, Any]] = []

    for pi in plan_items:
        if pi.action_type in _FORBIDDEN_ACTIONS:
            raise CorrectionPlanError(f"Forbidden action_type: {pi.action_type}")
        if pi.action_type not in _ALLOWED_ACTIONS:
            raise CorrectionPlanError(f"Unsupported action_type: {pi.action_type}")

        if pi.action_type in (ACTION_PROPOSE_RENAME, ACTION_PROPOSE_MOVE):
            if (pi.proposed_path is None) and (pi.proposed_name is None):
                raise CorrectionPlanError(
                    f"{pi.action_type} requires proposed_path and/or proposed_name"
                )

        item_core: Dict[str, Any] = {
            "action_type": pi.action_type,
            "target_file_id": pi.target_file_id,
            "justification": {
                "duplicate_object_ids": sorted(set(pi.duplicate_object_ids or [])),
                "mislabel_object_ids": sorted(set(pi.mislabel_object_ids or [])),
                "evidence_ids": sorted(set(pi.evidence_ids or [])),
            },
            "preconditions": list(pi.preconditions or []),

            # Schema requires reversal_recipe as a string
            "reversal_recipe": pi.reversal_recipe,

            # Schema requires collision_check object with performed/collision_detected/details
            # For this subsystem: we DO NOT touch filesystem, so checks are "not performed".
            "collision_check": {
                "performed": False,
                "collision_detected": False,
                "details": "NOT_PERFORMED_DRY_RUN_ONLY",
            },
        }

        # Omit optional fields entirely when not present (schema does not allow null)
        if pi.proposed_path is not None:
            item_core["proposed_path"] = pi.proposed_path
        if pi.proposed_name is not None:
            item_core["proposed_name"] = pi.proposed_name

        item_id = blake3_id_from_obj(item_core)
        item = dict(item_core)
        item["item_id"] = item_id
        built_items.append(item)

    built_items.sort(key=lambda x: x["item_id"])

    core_for_hash: Dict[str, Any] = {
        "schema_version": "CorrectionPlanSchema:1",
        "policy_snapshot_id": policy_snapshot_id,
        "evidence_snapshot_ids": sorted(set(evidence_snapshot_ids)),
        "toolchain_manifest_id": toolchain_manifest_id,
        "created_timestamp_utc": _now_utc_iso(),
        "dry_run_only": True,
        "requires_subsystem5_approval": True,
        "reversibility_statement": reversibility_statement,
        "plan_items": built_items,
        "stop_state": STOP_STATE_RESOLVED,
    }

    # Deterministic IDs from canonical core (minus timestamp — but timestamp is inside core now).
    # We must keep determinism: therefore plan_hash must NOT depend on created_timestamp_utc.
    # We compute the hash from a timestamp-free canonical object.
    core_for_hash_id = dict(core_for_hash)
    core_for_hash_id.pop("created_timestamp_utc", None)

    plan_hash = blake3_id_from_obj(core_for_hash_id)

    obj = dict(core_for_hash)
    obj["plan_hash"] = plan_hash
    obj["plan_id"] = plan_hash

    validate_artifact(obj)
    return obj

__all__ = [
    "PlanItemInput",
    "CorrectionPlanError",
    "build_correction_plan",
    "ACTION_PROPOSE_RENAME",
    "ACTION_PROPOSE_MOVE",
    "ACTION_MARK_REDUNDANT",
    "ACTION_GROUP_UNDER_CANONICAL",
]
=== dupe_mislabel/*persist* (if any) ===
=== safety schemas (Plan/DryRun/ApprovalRequest/ApprovalRecord) ===
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "SafetyPlanSchema:1",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "artifact_type",
    "plan_id",
    "evidence_snapshot_id",
    "policy_snapshot_id",
    "upstream_plan_ids"
  ],
  "properties": {
    "schema_version": { "const": "SafetyPlanSchema:1" },
    "artifact_type": { "const": "SafetyPlan" },
    "plan_id": { "type": "string", "minLength": 10 },
    "evidence_snapshot_id": { "type": "string", "minLength": 10 },
    "policy_snapshot_id": { "type": "string", "minLength": 10 },
    "toolchain_manifest_id": { "type": "string", "minLength": 10 },
    "upstream_plan_ids": {
      "type": "array",
      "items": { "type": "string", "minLength": 10 },
      "minItems": 1
    }
  }
}
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "SafetyDryRunReportSchema:1",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "artifact_type",
    "artifact_id",
    "created_utc",
    "evidence_snapshot_id",
    "policy_snapshot_id",
    "inputs",
    "would_happen",
    "would_not_happen",
    "cannot_happen",
    "stop_state",
    "approval_request_allowed"
  ],
  "properties": {
    "schema_version": { "const": "SafetyDryRunReportSchema:1" },
    "artifact_type": { "const": "DryRunReport" },
    "artifact_id": { "type": "string", "minLength": 10 },
    "created_utc": { "type": "string", "minLength": 10 },

    "evidence_snapshot_id": { "type": "string", "minLength": 10 },
    "policy_snapshot_id": { "type": "string", "minLength": 10 },
    "toolchain_manifest_id": { "type": "string", "minLength": 10 },

    "inputs": {
      "type": "object",
      "additionalProperties": false,
      "required": ["plan_ids", "upstream_object_ids"],
      "properties": {
        "plan_ids": {
          "type": "array",
          "items": { "type": "string", "minLength": 10 },
          "minItems": 1
        },
        "upstream_object_ids": {
          "type": "array",
          "items": { "type": "string", "minLength": 10 },
          "minItems": 1
        }
      }
    },

    "would_happen": {
      "type": "array",
      "items": { "$ref": "#/$defs/plan_step" },
      "minItems": 1
    },
    "would_not_happen": {
      "type": "array",
      "items": { "type": "string", "minLength": 1 },
      "minItems": 1
    },
    "cannot_happen": {
      "type": "array",
      "items": { "$ref": "#/$defs/cannot_item" },
      "minItems": 0
    },

    "stop_state": { "$ref": "#/$defs/stop_state" },
    "approval_request_allowed": { "type": "boolean" },

    "explanation": { "type": "string" }
  },
  "$defs": {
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
    "plan_step": {
      "type": "object",
      "additionalProperties": false,
      "required": ["action", "target_ids", "reversible"],
      "properties": {
        "action": { "type": "string", "minLength": 1 },
        "target_ids": {
          "type": "array",
          "items": { "type": "string", "minLength": 10 },
          "minItems": 1
        },
        "reversible": { "type": "boolean" },
        "notes": { "type": "string" }
      }
    },
    "cannot_item": {
      "type": "object",
      "additionalProperties": false,
      "required": ["action", "blocked_by_object_ids", "reason"],
      "properties": {
        "action": { "type": "string", "minLength": 1 },
        "blocked_by_object_ids": {
          "type": "array",
          "items": { "type": "string", "minLength": 10 },
          "minItems": 1
        },
        "reason": { "type": "string", "minLength": 1 }
      }
    }
  }
}
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "SafetyApprovalRequestSchema:1",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "artifact_type",
    "artifact_id",
    "created_utc",
    "evidence_snapshot_id",
    "policy_snapshot_id",
    "plan_ids",
    "dry_run_report_id",
    "stop_state",
    "scope_lock"
  ],
  "properties": {
    "schema_version": { "const": "SafetyApprovalRequestSchema:1" },
    "artifact_type": { "const": "ApprovalRequest" },
    "artifact_id": { "type": "string", "minLength": 10 },
    "created_utc": { "type": "string", "minLength": 10 },

    "evidence_snapshot_id": { "type": "string", "minLength": 10 },
    "policy_snapshot_id": { "type": "string", "minLength": 10 },
    "toolchain_manifest_id": { "type": "string", "minLength": 10 },

    "plan_ids": {
      "type": "array",
      "items": { "type": "string", "minLength": 10 },
      "minItems": 1
    },
    "dry_run_report_id": { "type": "string", "minLength": 10 },

    "stop_state": { "const": "BLOCKED_HUMAN" },

    "scope_lock": {
      "type": "object",
      "additionalProperties": false,
      "required": ["actions_digest", "non_actions_digest"],
      "properties": {
        "actions_digest": { "type": "string", "minLength": 10 },
        "non_actions_digest": { "type": "string", "minLength": 10 }
      }
    },

    "explanation": { "type": "string" }
  }
}
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "SafetyApprovalRecordSchema:1",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "artifact_type",
    "artifact_id",
    "created_utc",
    "evidence_snapshot_id",
    "policy_snapshot_id",
    "approval_request_id",
    "plan_ids",
    "decision",
    "human_identity",
    "stop_state"
  ],
  "properties": {
    "schema_version": { "const": "SafetyApprovalRecordSchema:1" },
    "artifact_type": { "const": "ApprovalRecord" },
    "artifact_id": { "type": "string", "minLength": 10 },
    "created_utc": { "type": "string", "minLength": 10 },

    "evidence_snapshot_id": { "type": "string", "minLength": 10 },
    "policy_snapshot_id": { "type": "string", "minLength": 10 },
    "toolchain_manifest_id": { "type": "string", "minLength": 10 },

    "approval_request_id": { "type": "string", "minLength": 10 },
    "plan_ids": {
      "type": "array",
      "items": { "type": "string", "minLength": 10 },
      "minItems": 1
    },

    "decision": {
      "type": "string",
      "enum": ["APPROVED", "DENIED", "ABORTED"]
    },
    "human_identity": { "type": "string", "minLength": 1 },

    "stop_state": {
      "type": "string",
      "enum": ["RESOLVED", "UNKNOWN_PENDING"]
    },

    "notes": { "type": "string" }
  }
}
(deck@ExosSteamDeck aletheia-forensis)$ 

---

## Source user message `4a1e2d22-bb1b-4f9b-99b4-e5ae862a9c42`

(deck@ExosSteamDeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis

echo "=== WHO CALLS build_correction_plan ==="
rg -n "build_correction_plan" -S src/aletheia_forensis | head -n 200

echo "=== WHO REFERENCES plan_items / action_type constants ==="
rg -n "PROPOSE_RENAME|PROPOSE_MOVE|MARK_REDUNDANT|GROUP_UNDER_CANONICAL|plan_items" -S src/aletheia_forensis | head -n 200

echo "=== DUPE_MISLABEL PERSISTENCE SURFACES (broad) ==="
rg -n "persist_|write_.*json|evidence_store|atomic|os\.replace|store_root" -S src/aletheia_forensis/dupe_mislabel src/aletheia_forensis/runners | head -n 250

echo "=== EVIDENCE STORE PATH CONVENTIONS (so we persist safely) ==="
rg -n "evidence_store_root|evidence_store|operator_reports|persist_" -S src/aletheia_forensis/runners | head -n 250
=== WHO CALLS build_correction_plan ===
src/aletheia_forensis/dupe_mislabel/correction_plan.py:57:def build_correction_plan(
src/aletheia_forensis/dupe_mislabel/correction_plan.py:162:    "build_correction_plan",
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py:4:    build_correction_plan,
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py:16:        build_correction_plan(
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py:30:        build_correction_plan(
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py:46:        build_correction_plan(
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py:83:    a = build_correction_plan(
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py:90:    b = build_correction_plan(
src/aletheia_forensis/tests/test_dupe_mislabel_integration_pipeline.py:8:    build_correction_plan,
src/aletheia_forensis/tests/test_dupe_mislabel_integration_pipeline.py:76:    plan_1 = build_correction_plan(
src/aletheia_forensis/tests/test_dupe_mislabel_integration_pipeline.py:85:    plan_2 = build_correction_plan(
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan_invariants.py:2:    build_correction_plan,
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan_invariants.py:39:    plan = build_correction_plan(
src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py:11:    build_correction_plan,
src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py:37:def test_build_correction_plan_hard_fails_if_not_dry_run():
src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py:45:        build_correction_plan(
src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py:56:def test_build_correction_plan_hard_fails_if_approval_gate_disabled():
src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py:64:        build_correction_plan(
src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py:75:def test_build_correction_plan_hard_fails_if_reversibility_statement_missing():
src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py:82:        build_correction_plan(
src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py:93:def test_build_correction_plan_hard_fails_on_forbidden_action_type():
src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py:100:        build_correction_plan(
src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py:111:def test_build_correction_plan_hard_fails_on_unsupported_action_type():
src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py:118:        build_correction_plan(
=== WHO REFERENCES plan_items / action_type constants ===
src/aletheia_forensis/dupe_mislabel/schemas/correction_plan.schema.json:18:    "plan_items",
src/aletheia_forensis/dupe_mislabel/schemas/correction_plan.schema.json:44:    "plan_items": {
src/aletheia_forensis/dupe_mislabel/schemas/correction_plan.schema.json:64:            "enum": ["PROPOSE_RENAME", "PROPOSE_MOVE", "MARK_REDUNDANT", "GROUP_UNDER_CANONICAL"]
src/aletheia_forensis/dupe_mislabel/schemas/correction_plan.schema.json:110:              "properties": { "action_type": { "const": "PROPOSE_RENAME" } },
src/aletheia_forensis/dupe_mislabel/schemas/correction_plan.schema.json:117:              "properties": { "action_type": { "const": "PROPOSE_MOVE" } },
src/aletheia_forensis/dupe_mislabel/correction_plan.py:11:ACTION_PROPOSE_RENAME = "PROPOSE_RENAME"
src/aletheia_forensis/dupe_mislabel/correction_plan.py:12:ACTION_PROPOSE_MOVE = "PROPOSE_MOVE"
src/aletheia_forensis/dupe_mislabel/correction_plan.py:13:ACTION_MARK_REDUNDANT = "MARK_REDUNDANT"
src/aletheia_forensis/dupe_mislabel/correction_plan.py:14:ACTION_GROUP_UNDER_CANONICAL = "GROUP_UNDER_CANONICAL"
src/aletheia_forensis/dupe_mislabel/correction_plan.py:17:    ACTION_PROPOSE_RENAME,
src/aletheia_forensis/dupe_mislabel/correction_plan.py:18:    ACTION_PROPOSE_MOVE,
src/aletheia_forensis/dupe_mislabel/correction_plan.py:19:    ACTION_MARK_REDUNDANT,
src/aletheia_forensis/dupe_mislabel/correction_plan.py:20:    ACTION_GROUP_UNDER_CANONICAL,
src/aletheia_forensis/dupe_mislabel/correction_plan.py:62:    plan_items: Sequence[PlanItemInput],
src/aletheia_forensis/dupe_mislabel/correction_plan.py:84:    for pi in plan_items:
src/aletheia_forensis/dupe_mislabel/correction_plan.py:90:        if pi.action_type in (ACTION_PROPOSE_RENAME, ACTION_PROPOSE_MOVE):
src/aletheia_forensis/dupe_mislabel/correction_plan.py:140:        "plan_items": built_items,
src/aletheia_forensis/dupe_mislabel/correction_plan.py:163:    "ACTION_PROPOSE_RENAME",
src/aletheia_forensis/dupe_mislabel/correction_plan.py:164:    "ACTION_PROPOSE_MOVE",
src/aletheia_forensis/dupe_mislabel/correction_plan.py:165:    "ACTION_MARK_REDUNDANT",
src/aletheia_forensis/dupe_mislabel/correction_plan.py:166:    "ACTION_GROUP_UNDER_CANONICAL",
src/aletheia_forensis/dupe_mislabel/validate.py:81:    allowed = {"PROPOSE_RENAME", "PROPOSE_MOVE", "MARK_REDUNDANT", "GROUP_UNDER_CANONICAL"}
src/aletheia_forensis/dupe_mislabel/validate.py:82:    for i, item in enumerate(plan.get("plan_items", [])):
src/aletheia_forensis/dupe_mislabel/validate.py:85:            raise SchemaValidationError(f"CorrectionPlan forbidden action_type at plan_items[{i}]: {at!r}")
src/aletheia_forensis/dupe_mislabel/validate.py:95:                        f"CorrectionPlan forbidden operation token in plan_items[{i}].{k}"
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py:20:            plan_items=[],
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py:34:            plan_items=[],
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py:50:            plan_items=[
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py:71:            action_type="MARK_REDUNDANT",
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py:76:            action_type="PROPOSE_RENAME",
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py:87:        plan_items=items,
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py:94:        plan_items=list(reversed(items)),  # reversed order
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py:104:    item_ids = [it["item_id"] for it in a["plan_items"]]
src/aletheia_forensis/tests/test_dupe_mislabel_integration_pipeline.py:10:    ACTION_MARK_REDUNDANT,
src/aletheia_forensis/tests/test_dupe_mislabel_integration_pipeline.py:67:    plan_items = [
src/aletheia_forensis/tests/test_dupe_mislabel_integration_pipeline.py:69:            action_type=ACTION_MARK_REDUNDANT,
src/aletheia_forensis/tests/test_dupe_mislabel_integration_pipeline.py:80:        plan_items=plan_items,
src/aletheia_forensis/tests/test_dupe_mislabel_integration_pipeline.py:89:        plan_items=plan_items,
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan_invariants.py:4:    ACTION_PROPOSE_MOVE,
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan_invariants.py:5:    ACTION_MARK_REDUNDANT,
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan_invariants.py:27:            action_type=ACTION_MARK_REDUNDANT,
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan_invariants.py:32:            action_type=ACTION_PROPOSE_MOVE,
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan_invariants.py:43:        plan_items=items,
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan_invariants.py:49:    plan_items = plan["plan_items"]
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan_invariants.py:50:    ids = [pi["item_id"] for pi in plan_items]
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan_invariants.py:53:    for pi in plan_items:
src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py:39:        action_type="MARK_REDUNDANT",
src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py:49:            plan_items=[pi],
src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py:58:        action_type="MARK_REDUNDANT",
src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py:68:            plan_items=[pi],
src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py:77:        action_type="MARK_REDUNDANT",
src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py:86:            plan_items=[pi],
src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py:104:            plan_items=[pi],
src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py:122:            plan_items=[pi],
=== DUPE_MISLABEL PERSISTENCE SURFACES (broad) ===
src/aletheia_forensis/runners/quality_snapshot.py:29:    from aletheia_forensis.quality.persist import persist_quality_object  # type: ignore
src/aletheia_forensis/runners/quality_snapshot.py:34:        p = persist_quality_object(root_evidence_dir=root_evidence_dir, quality_object=qo)
src/aletheia_forensis/runners/operator_reports.py:14:def _atomic_write_bytes(path: Path, data: bytes) -> None:
src/aletheia_forensis/runners/operator_reports.py:21:    os.replace(tmp, path)
src/aletheia_forensis/runners/operator_reports.py:24:def persist_doctor_report(
src/aletheia_forensis/runners/operator_reports.py:26:    evidence_store_root: Path,
src/aletheia_forensis/runners/operator_reports.py:31:      <evidence_store_root>/operator_reports/<doctor_report_id>.json
src/aletheia_forensis/runners/operator_reports.py:41:    out_dir = evidence_store_root / "operator_reports"
src/aletheia_forensis/runners/operator_reports.py:45:    _atomic_write_bytes(out_path, data)
=== EVIDENCE STORE PATH CONVENTIONS (so we persist safely) ===
src/aletheia_forensis/runners/quality_snapshot.py:29:    from aletheia_forensis.quality.persist import persist_quality_object  # type: ignore
src/aletheia_forensis/runners/quality_snapshot.py:34:        p = persist_quality_object(root_evidence_dir=root_evidence_dir, quality_object=qo)
src/aletheia_forensis/runners/operator_reports.py:24:def persist_doctor_report(
src/aletheia_forensis/runners/operator_reports.py:26:    evidence_store_root: Path,
src/aletheia_forensis/runners/operator_reports.py:31:      <evidence_store_root>/operator_reports/<doctor_report_id>.json
src/aletheia_forensis/runners/operator_reports.py:41:    out_dir = evidence_store_root / "operator_reports"
(deck@ExosSteamDeck aletheia-forensis)$ 
