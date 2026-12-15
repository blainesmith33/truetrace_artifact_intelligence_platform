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
