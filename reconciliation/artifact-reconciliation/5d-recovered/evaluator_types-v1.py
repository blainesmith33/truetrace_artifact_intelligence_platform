from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping, Optional, Sequence, Literal, Union


JsonDict = Mapping[str, Any]


@dataclass(frozen=True)
class SafetyEvaluatorInputs:
    """
    Authoritative inputs for Safety Evaluator (Subsystem 5d).

    Notes:
    - Upstream artifacts may be provided for explanation/audit only.
    - Decisions MUST be driven by SafetyPlan + immutable IDs + policy snapshot.
    - Advisory/descriptive fields are never decision-driving.
    """
    policy_snapshot_id: str
    evidence_snapshot_id: str

    # Optional but recommended if your repo now enforces ToolchainManifest linkage.
    toolchain_manifest_id: Optional[str]

    # Canonical, schema-validated SafetyPlan (PlanSchema_1.json)
    plan: JsonDict

    # Optional: upstream artifacts included only for traceability / explanation.
    # The evaluator may copy stable identifiers into outputs but must not use
    # these to override plan intent.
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
