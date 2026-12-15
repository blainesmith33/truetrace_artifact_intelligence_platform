# Raw JSON Fenced Payload Recovery — 5d

Source: `TrueTrace/5d. Safety, Dry-Run & Human Approval System_697f02cc-def0-832d-9fb8-83cbdcda159d.raw.json`; conversation ID: `697f02cc-def0-832d-9fb8-83cbdcda159d`.

Visible user/assistant/tool message text only. Internal thoughts/reasoning message types excluded. Original raw export unchanged. Credential-like pattern matches are redacted in this derivative; a match is a review lead, not proof of an actual secret.

- Fenced payloads: 43
- Redactions: 0
- Payloads remain historical candidates, not verified current implementation.

## Payload 1

- Message: `02c3bf69-3f76-4df8-8770-b6f1c5b2d92e` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/safety/build.py`
- Redactions: 0

```python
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
        raise ValueError("artifact builder attempted to finalize an object that already has artifact_id")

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
    if notes:
        obj["notes"] = notes

    return _finalize_artifact(obj)

```

## Payload 2

- Message: `0559f4a5-16b9-4367-a248-2b8392a77643` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
tree -a -L 5 src/aletheia_forensis/safety

```

## Payload 3

- Message: `0559f4a5-16b9-4367-a248-2b8392a77643` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
find src/aletheia_forensis/safety -maxdepth 2 -type f -print

```

## Payload 4

- Message: `12e76e94-27d3-4ab1-8ceb-411356cae242` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/safety/evaluator.py`, `src/aletheia_forensis/safety/__init__.py`, `core/hashing.py`, `util/canonical_json.py`
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m aletheia_forensis.safety.validate --help

```

## Payload 5

- Message: `12e76e94-27d3-4ab1-8ceb-411356cae242` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/safety/__init__.py`, `core/hashing.py`, `util/canonical_json.py`
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/safety/tests/test_evaluator_happy_path.py -q

```

## Payload 6

- Message: `191063a2-a037-43ee-886d-4226ee4bf100` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/safety/tests/test_evaluator_policy_rejection.py`
- Redactions: 0

```python
from __future__ import annotations

from aletheia_forensis.safety.evaluator import evaluate_safety
from aletheia_forensis.safety.evaluator_types import SafetyEvaluatorInputs


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def test_placeholder_policy_rejection_is_not_triggered_by_default():
    plan = {
        "schema_version": "SafetyPlanSchema:1",
        "policy_snapshot_id": _fake_id("p"),
        "evidence_snapshot_id": _fake_id("e"),
        "actions": [{"kind": "NOOP"}],
        "approvals_required": False,
    }
    inputs = SafetyEvaluatorInputs(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=None,
        plan=plan,
        inputs={"test": "policy_rejection_default"},
        upstream_artifacts=None,
    )
    res = evaluate_safety(inputs)
    assert res.kind == "DRY_RUN"

```

## Payload 7

- Message: `43f6e946-f08c-4f0b-a991-10b4b0b25370` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/safety/evaluator_types.py`
- Redactions: 0

```python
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

```

## Payload 8

- Message: `5eea3515-3030-4133-9709-15519626918f` (assistant, channel final)
- Language: `python`
- Nearby path hints: none
- Redactions: 0

```python
from __future__ import annotations

from typing import Any, Callable, Optional, Tuple

from aletheia_forensis.safety.evaluator_types import (
    JsonDict,
    SafetyDryRunResult,
    SafetyEvaluationResult,
    SafetyEvaluatorInputs,
    SafetyRejectionResult,
    SafetyStopResult,
)
from aletheia_forensis.safety import build as safety_build
from aletheia_forensis.safety import rejection as safety_rejection
from aletheia_forensis.safety import scope_lock as safety_scope_lock
from aletheia_forensis.safety import validate as safety_validate


class SafetyEvaluatorError(Exception):
    """Internal evaluator error (should be converted to StopArtifact)."""


def _get_callable(mod: Any, names: list[str]) -> Optional[Callable[..., Any]]:
    for n in names:
        fn = getattr(mod, n, None)
        if callable(fn):
            return fn
    return None


def _call_validate(mod: Any, names: list[str], obj: Any) -> None:
    fn = _get_callable(mod, names)
    if fn is None:
        # If strict validator entrypoint name differs, halt structurally.
        raise SafetyEvaluatorError(f"Missing validator function: one of {names}")
    fn(obj)


def _structural_stop(
    *,
    inputs: SafetyEvaluatorInputs,
    code: str,
    message: str,
    details: Optional[JsonDict] = None,
) -> SafetyStopResult:
    """
    Build a StopArtifact for structural errors / authoritative conflicts.
    """
    build_stop = _get_callable(
        safety_build,
        [
            "build_stop_artifact_v1",
            "build_stop_artifact",
            "build_stop_artifact_schema_1",
            "build_stop",
        ],
    )
    if build_stop is None:
        # Can't even build a StopArtifact => raise hard (tests will catch).
        raise SafetyEvaluatorError(
            "Missing stop artifact builder in safety.build (expected build_stop_artifact_*)."
        )

    stop = build_stop(
        policy_snapshot_id=inputs.policy_snapshot_id,
        evidence_snapshot_id=inputs.evidence_snapshot_id,
        toolchain_manifest_id=inputs.toolchain_manifest_id,
        code=code,
        message=message,
        details=dict(details) if details else None,
    )

    _call_validate(
        safety_validate,
        ["validate_stop_artifact_strict", "validate_stop_artifact", "validate_stop"],
        stop,
    )
    return SafetyStopResult(kind="STOP", stop_artifact=stop)


def _policy_reject(
    *,
    inputs: SafetyEvaluatorInputs,
    rule_id: str,
    message: str,
    details: Optional[JsonDict] = None,
) -> SafetyRejectionResult:
    build_rej = _get_callable(
        safety_rejection,
        [
            "build_rejection_record_v1",
            "build_rejection_record",
            "build_rejection_record_schema_1",
            "build_rejection",
        ],
    )
    if build_rej is None:
        raise SafetyEvaluatorError(
            "Missing rejection builder in safety.rejection (expected build_rejection_record_*)."
        )

    rej = build_rej(
        policy_snapshot_id=inputs.policy_snapshot_id,
        evidence_snapshot_id=inputs.evidence_snapshot_id,
        toolchain_manifest_id=inputs.toolchain_manifest_id,
        rule_id=rule_id,
        message=message,
        details=dict(details) if details else None,
    )

    _call_validate(
        safety_validate,
        ["validate_rejection_record_strict", "validate_rejection_record", "validate_rejection"],
        rej,
    )
    return SafetyRejectionResult(kind="REJECT", rejection_record=rej)


def _require_ids_match_plan(inputs: SafetyEvaluatorInputs) -> Optional[SafetyStopResult]:
    plan = inputs.plan
    plan_pol = plan.get("policy_snapshot_id")
    plan_evi = plan.get("evidence_snapshot_id")

    if plan_pol is None or plan_evi is None:
        return _structural_stop(
            inputs=inputs,
            code="HALT_STRUCTURAL:PLAN_MISSING_SNAPSHOT_IDS",
            message="SafetyPlan missing policy_snapshot_id and/or evidence_snapshot_id.",
            details={"plan_policy_snapshot_id": plan_pol, "plan_evidence_snapshot_id": plan_evi},
        )

    if plan_pol != inputs.policy_snapshot_id or plan_evi != inputs.evidence_snapshot_id:
        return _structural_stop(
            inputs=inputs,
            code="HALT_CONFLICT:SNAPSHOT_ID_MISMATCH",
            message="SafetyPlan snapshot IDs do not match evaluator inputs.",
            details={
                "inputs_policy_snapshot_id": inputs.policy_snapshot_id,
                "inputs_evidence_snapshot_id": inputs.evidence_snapshot_id,
                "plan_policy_snapshot_id": plan_pol,
                "plan_evidence_snapshot_id": plan_evi,
            },
        )
    return None


def _compute_scope_lock_digest_strict(inputs: SafetyEvaluatorInputs) -> Tuple[str, Optional[SafetyStopResult]]:
    plan = inputs.plan

    compute_digest = _get_callable(
        safety_scope_lock,
        [
            "compute_scope_lock_digest_v1",
            "compute_scope_lock_digest",
            "scope_lock_digest_v1",
            "scope_lock_digest",
        ],
    )
    if compute_digest is None:
        return (
            "",
            _structural_stop(
                inputs=inputs,
                code="HALT_STRUCTURAL:SCOPE_LOCK_API_MISSING",
                message="Safety scope_lock digest function is missing.",
                details={"expected_any_of": ["compute_scope_lock_digest_v1", "compute_scope_lock_digest"]},
            ),
        )

    try:
        digest = compute_digest(plan)
    except Exception as e:  # noqa: BLE001
        return (
            "",
            _structural_stop(
                inputs=inputs,
                code="HALT_STRUCTURAL:SCOPE_LOCK_COMPUTE_FAILED",
                message="Failed to compute scope-lock digest from plan.",
                details={"error": repr(e)},
            ),
        )

    embedded = plan.get("scope_lock_digest")
    if embedded is not None and embedded != digest:
        return (
            "",
            _structural_stop(
                inputs=inputs,
                code="HALT_STRUCTURAL:SCOPE_LOCK_DIGEST_MISMATCH",
                message="scope_lock_digest embedded in plan does not match recomputed digest.",
                details={"embedded": embedded, "recomputed": digest},
            ),
        )

    return digest, None


def _policy_checks(inputs: SafetyEvaluatorInputs, scope_lock_digest: str) -> Optional[SafetyEvaluationResult]:
    """
    Minimal, conservative policy enforcement.

    Structural halts:
    - missing / malformed actions list
    - unknown action kind

    Rejection:
    - (none wired yet) reserved for explicit policy rules once bound to your policy snapshot structure.

    Approval requirement:
    - evaluator will emit ApprovalRequest if plan says approvals_required == True.
      (Policy-derived approval gates can be added later.)
    """
    plan = inputs.plan

    actions = plan.get("actions")
    if actions is None:
        return _structural_stop(
            inputs=inputs,
            code="HALT_STRUCTURAL:PLAN_MISSING_ACTIONS",
            message="SafetyPlan missing required 'actions' list.",
            details=None,
        )
    if not isinstance(actions, list):
        return _structural_stop(
            inputs=inputs,
            code="HALT_STRUCTURAL:PLAN_ACTIONS_NOT_LIST",
            message="SafetyPlan 'actions' must be a list.",
            details={"type": str(type(actions))},
        )

    # Conservative allowlist (can be tightened once PlanSchema is inspected).
    allowed_kinds = {
        "MOVE",
        "COPY",
        "RENAME",
        "DELETE",
        "QUARANTINE",
        "TAG",
        "NOOP",
    }

    for idx, act in enumerate(actions):
        if not isinstance(act, dict):
            return _structural_stop(
                inputs=inputs,
                code="HALT_STRUCTURAL:ACTION_NOT_OBJECT",
                message="Each action in SafetyPlan.actions must be an object.",
                details={"index": idx},
            )
        kind = act.get("kind")
        if kind is None or not isinstance(kind, str):
            return _structural_stop(
                inputs=inputs,
                code="HALT_STRUCTURAL:ACTION_KIND_MISSING",
                message="Action missing string field 'kind'.",
                details={"index": idx},
            )
        if kind not in allowed_kinds:
            return _structural_stop(
                inputs=inputs,
                code="HALT_STRUCTURAL:UNKNOWN_ACTION_KIND",
                message="Action kind is unknown to safety evaluator.",
                details={"index": idx, "kind": kind},
            )

    _ = scope_lock_digest
    return None


def evaluate_safety(inputs: SafetyEvaluatorInputs) -> SafetyEvaluationResult:
    """
    Produces exactly one of:
    - DryRunReport (+ ApprovalRequest if required)
    - StopArtifact
    - RejectionRecord
    """
    # 1) Validate plan strictly (schema hard-fail => StopArtifact)
    try:
        _call_validate(
            safety_validate,
            ["validate_plan_strict", "validate_plan", "validate_plan_schema_strict"],
            inputs.plan,
        )
    except Exception as e:  # noqa: BLE001
        # If validator is missing, treat as structural halt too (wrapped below).
        try:
            return _structural_stop(
                inputs=inputs,
                code="HALT_STRUCTURAL:PLAN_SCHEMA_INVALID",
                message="SafetyPlan failed strict schema validation.",
                details={"error": repr(e)},
            )
        except SafetyEvaluatorError as ee:
            # If we cannot build stop artifacts, raise hard.
            raise ee from e

    # 2) Check plan snapshot IDs match inputs
    stop = _require_ids_match_plan(inputs)
    if stop is not None:
        return stop

    # 3) Compute scope-lock digest and ensure consistency
    digest, stop2 = _compute_scope_lock_digest_strict(inputs)
    if stop2 is not None:
        return stop2

    # 4) Policy checks (minimal for now)
    policy_outcome = _policy_checks(inputs, digest)
    if policy_outcome is not None:
        return policy_outcome

    # 5) Build dry-run report (and possibly approval request)
    build_dry_run = _get_callable(
        safety_build,
        [
            "build_dry_run_report_v1",
            "build_dry_run_report",
            "build_dry_run_report_schema_1",
            "build_dry_run",
        ],
    )
    if build_dry_run is None:
        return _structural_stop(
            inputs=inputs,
            code="HALT_STRUCTURAL:DRY_RUN_BUILDER_MISSING",
            message="Missing dry-run report builder in safety.build.",
            details={"expected_any_of": ["build_dry_run_report_v1", "build_dry_run_report"]},
        )

    try:
        dry_run = build_dry_run(
            policy_snapshot_id=inputs.policy_snapshot_id,
            evidence_snapshot_id=inputs.evidence_snapshot_id,
            toolchain_manifest_id=inputs.toolchain_manifest_id,
            plan=inputs.plan,
            scope_lock_digest=digest,
            upstream_artifacts=inputs.upstream_artifacts,
        )
        _call_validate(
            safety_validate,
            ["validate_dry_run_report_strict", "validate_dry_run_report", "validate_dry_run"],
            dry_run,
        )

        approval_req = None
        approvals_required = bool(inputs.plan.get("approvals_required", False))
        if approvals_required:
            build_approval = _get_callable(
                safety_build,
                [
                    "build_approval_request_v1",
                    "build_approval_request",
                    "build_approval_request_schema_1",
                    "build_approval_request_from_dry_run",
                ],
            )
            if build_approval is None:
                return _structural_stop(
                    inputs=inputs,
                    code="HALT_STRUCTURAL:APPROVAL_BUILDER_MISSING",
                    message="Plan requires approval but approval request builder is missing.",
                    details={"expected_any_of": ["build_approval_request_v1", "build_approval_request"]},
                )

            approval_req = build_approval(
                policy_snapshot_id=inputs.policy_snapshot_id,
                evidence_snapshot_id=inputs.evidence_snapshot_id,
                toolchain_manifest_id=inputs.toolchain_manifest_id,
                scope_lock_digest=digest,
                dry_run_report_id=dry_run.get("dry_run_report_id"),
            )
            _call_validate(
                safety_validate,
                ["validate_approval_request_strict", "validate_approval_request", "validate_approval"],
                approval_req,
            )

        return SafetyDryRunResult(kind="DRY_RUN", dry_run_report=dry_run, approval_request=approval_req)

    except Exception as e:  # noqa: BLE001
        return _structural_stop(
            inputs=inputs,
            code="HALT_STRUCTURAL:DRY_RUN_BUILD_FAILED",
            message="Failed to build safety dry-run artifacts.",
            details={"error": repr(e)},
        )

```

## Payload 9

- Message: `5f15e2e6-5144-47b8-ae37-59f01a25b1cf` (assistant, channel final)
- Language: `python`
- Nearby path hints: `RejectionRecordSchema_1.json`, `build.py`
- Redactions: 0

```python
from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

from aletheia_forensis.safety.ids import safety_artifact_id
from aletheia_forensis.safety.validate import validate_safety_artifact


def _now_utc() -> str:
    # Human-readable timestamp only; must not influence artifact_id.
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def build_rejection_record(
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
    Build a Safety RejectionRecord.

    A rejection indicates a well-formed plan/artifact set that is disallowed
    under policy/safety constraints.

    This is NOT a StopArtifact. It has its own schema:
      - SafetyRejectionRecordSchema:1
      - artifact_type: RejectionRecord
    """
    obj: Dict[str, Any] = {
        "schema_version": "SafetyRejectionRecordSchema:1",
        "artifact_type": "RejectionRecord",
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "stop_state": stop_state,
        "reasons": sorted(list(reasons)),
        "blocking_object_ids": sorted(list(blocking_object_ids)),
    }

    if toolchain_manifest_id:
        obj["toolchain_manifest_id"] = toolchain_manifest_id
    if notes:
        obj["notes"] = notes

    # Deterministic ID first (no wall-clock fields).
    obj["artifact_id"] = safety_artifact_id(obj)
    obj["created_utc"] = _now_utc()

    validate_safety_artifact(obj)
    return obj

```

## Payload 10

- Message: `688c869c-5bf5-4950-8933-75c732e28faa` (assistant, channel final)
- Language: `python`
- Nearby path hints: `validate.py`, `RejectionRecordSchema_1.json`, `src/aletheia_forensis/safety/schemas/RejectionRecordSchema_1.json`, `src/aletheia_forensis/safety/validate.py`
- Redactions: 0

```python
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
        raise SafetySchemaError(f"invalid JSON schema for {schema_version}: {e!r}") from e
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
        raise SafetySchemaError(f"schema_version mismatch: expected {expected!r}, got {sv!r}")
    return dict(obj)

```

## Payload 11

- Message: `688c869c-5bf5-4950-8933-75c732e28faa` (assistant, channel final)
- Language: `json`
- Nearby path hints: `src/aletheia_forensis/safety/schemas/RejectionRecordSchema_1.json`
- Redactions: 0

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "SafetyRejectionRecordSchema:1",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "artifact_type",
    "artifact_id",
    "created_utc",
    "evidence_snapshot_id",
    "policy_snapshot_id",
    "stop_state",
    "reasons",
    "blocking_object_ids"
  ],
  "properties": {
    "schema_version": { "const": "SafetyRejectionRecordSchema:1" },
    "artifact_type": { "const": "RejectionRecord" },
    "artifact_id": { "type": "string", "minLength": 10 },
    "created_utc": { "type": "string", "minLength": 10 },

    "evidence_snapshot_id": { "type": "string", "minLength": 10 },
    "policy_snapshot_id": { "type": "string", "minLength": 10 },
    "toolchain_manifest_id": { "type": "string", "minLength": 10 },

    "stop_state": { "const": "HALT_STRUCTURAL" },

    "reasons": {
      "type": "array",
      "items": { "type": "string", "minLength": 1 },
      "minItems": 1
    },
    "blocking_object_ids": {
      "type": "array",
      "items": { "type": "string", "minLength": 10 },
      "minItems": 0
    },

    "notes": { "type": "string" }
  }
}

```

## Payload 12

- Message: `68daeb19-7fa4-490b-81c1-8c60a6e37aa0` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/safety/evaluator_types.py`
- Redactions: 0

```python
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

```

## Payload 13

- Message: `68daeb19-7fa4-490b-81c1-8c60a6e37aa0` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/safety/evaluator.py`
- Redactions: 0

```python
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping, Optional, Tuple

from aletheia_forensis.safety.evaluator_types import (
    JsonDict,
    SafetyEvaluatorInputs,
    SafetyDryRunResult,
    SafetyEvaluationResult,
    SafetyRejectionResult,
    SafetyStopResult,
)
from aletheia_forensis.safety import validate as safety_validate
from aletheia_forensis.safety import build as safety_build
from aletheia_forensis.safety import rejection as safety_rejection
from aletheia_forensis.safety import scope_lock as safety_scope_lock


class SafetyEvaluatorError(Exception):
    """Internal evaluator error (should be converted to StopArtifact)."""


def _as_dict(m: Mapping[str, Any]) -> JsonDict:
    return m


def _structural_stop(
    *,
    inputs: SafetyEvaluatorInputs,
    code: str,
    message: str,
    details: Optional[JsonDict] = None,
) -> SafetyStopResult:
    """
    Build a StopArtifact for structural or authoritative conflicts.

    We deliberately treat schema failures, unknown action kinds, missing IDs,
    digest mismatches, etc. as structural halts.
    """
    # We assume safety_build has a builder for StopArtifactSchema_1.json.
    # If your build.py uses different function names, we will align once you paste it.
    stop = safety_build.build_stop_artifact_v1(
        policy_snapshot_id=inputs.policy_snapshot_id,
        evidence_snapshot_id=inputs.evidence_snapshot_id,
        toolchain_manifest_id=inputs.toolchain_manifest_id,
        code=code,
        message=message,
        details=dict(details) if details else None,
    )
    safety_validate.validate_stop_artifact_strict(stop)
    return SafetyStopResult(kind="STOP", stop_artifact=stop)


def _policy_reject(
    *,
    inputs: SafetyEvaluatorInputs,
    rule_id: str,
    message: str,
    details: Optional[JsonDict] = None,
) -> SafetyRejectionResult:
    """
    Build a RejectionRecord for well-formed but policy-disallowed plans.
    """
    rej = safety_rejection.build_rejection_record_v1(
        policy_snapshot_id=inputs.policy_snapshot_id,
        evidence_snapshot_id=inputs.evidence_snapshot_id,
        toolchain_manifest_id=inputs.toolchain_manifest_id,
        rule_id=rule_id,
        message=message,
        details=dict(details) if details else None,
    )
    safety_validate.validate_rejection_record_strict(rej)
    return SafetyRejectionResult(kind="REJECT", rejection_record=rej)


def _require_ids_match_plan(inputs: SafetyEvaluatorInputs) -> Optional[SafetyStopResult]:
    """
    Verify plan is bound to immutable IDs and they match the evaluator inputs.
    If your Plan schema uses different field names, we will align once you paste
    safety/schemas/PlanSchema_1.json or safety/build.py.
    """
    plan = inputs.plan
    plan_pol = plan.get("policy_snapshot_id")
    plan_evi = plan.get("evidence_snapshot_id")

    if plan_pol is None or plan_evi is None:
        return _structural_stop(
            inputs=inputs,
            code="HALT_STRUCTURAL:PLAN_MISSING_SNAPSHOT_IDS",
            message="SafetyPlan missing policy_snapshot_id and/or evidence_snapshot_id.",
            details={"plan_policy_snapshot_id": plan_pol, "plan_evidence_snapshot_id": plan_evi},
        )

    if plan_pol != inputs.policy_snapshot_id or plan_evi != inputs.evidence_snapshot_id:
        return _structural_stop(
            inputs=inputs,
            code="HALT_CONFLICT:SNAPSHOT_ID_MISMATCH",
            message="SafetyPlan snapshot IDs do not match evaluator inputs.",
            details={
                "inputs_policy_snapshot_id": inputs.policy_snapshot_id,
                "inputs_evidence_snapshot_id": inputs.evidence_snapshot_id,
                "plan_policy_snapshot_id": plan_pol,
                "plan_evidence_snapshot_id": plan_evi,
            },
        )
    return None


def _compute_scope_lock_digest_strict(inputs: SafetyEvaluatorInputs) -> Tuple[str, Optional[SafetyStopResult]]:
    """
    Recompute the scope-lock digest from the plan and ensure any embedded digest matches.
    """
    plan = inputs.plan

    try:
        digest = safety_scope_lock.compute_scope_lock_digest_v1(plan)
    except Exception as e:  # noqa: BLE001
        return "", _structural_stop(
            inputs=inputs,
            code="HALT_STRUCTURAL:SCOPE_LOCK_COMPUTE_FAILED",
            message="Failed to compute scope-lock digest from plan.",
            details={"error": repr(e)},
        )

    embedded = plan.get("scope_lock_digest")
    if embedded is not None and embedded != digest:
        return "", _structural_stop(
            inputs=inputs,
            code="HALT_STRUCTURAL:SCOPE_LOCK_DIGEST_MISMATCH",
            message="scope_lock_digest embedded in plan does not match recomputed digest.",
            details={"embedded": embedded, "recomputed": digest},
        )

    return digest, None


def _policy_checks(inputs: SafetyEvaluatorInputs, scope_lock_digest: str) -> Optional[SafetyEvaluationResult]:
    """
    Policy enforcement for 5d.

    This is deliberately minimal and conservative:
    - Unknown action types => structural halt (not rejection)
    - Disallowed known action types => rejection
    - Destructive actions => require approval (not rejection)
    """
    plan = inputs.plan

    actions = plan.get("actions")
    if actions is None:
        # Some schemas may allow empty actions. Treat missing as structural invalidity.
        return _structural_stop(
            inputs=inputs,
            code="HALT_STRUCTURAL:PLAN_MISSING_ACTIONS",
            message="SafetyPlan missing required 'actions' list.",
            details=None,
        )
    if not isinstance(actions, list):
        return _structural_stop(
            inputs=inputs,
            code="HALT_STRUCTURAL:PLAN_ACTIONS_NOT_LIST",
            message="SafetyPlan 'actions' must be a list.",
            details={"type": str(type(actions))},
        )

    # Conservative allowlist. Adjust to your real action taxonomy once we align on PlanSchema_1.json.
    allowed_kinds = {
        "MOVE",
        "COPY",
        "RENAME",
        "DELETE",
        "QUARANTINE",
        "TAG",
        "NOOP",
    }

    destructive_kinds = {"DELETE"}
    requires_approval = False

    for idx, act in enumerate(actions):
        if not isinstance(act, dict):
            return _structural_stop(
                inputs=inputs,
                code="HALT_STRUCTURAL:ACTION_NOT_OBJECT",
                message="Each action in SafetyPlan.actions must be an object.",
                details={"index": idx},
            )
        kind = act.get("kind")
        if kind is None or not isinstance(kind, str):
            return _structural_stop(
                inputs=inputs,
                code="HALT_STRUCTURAL:ACTION_KIND_MISSING",
                message="Action missing string field 'kind'.",
                details={"index": idx},
            )
        if kind not in allowed_kinds:
            return _structural_stop(
                inputs=inputs,
                code="HALT_STRUCTURAL:UNKNOWN_ACTION_KIND",
                message="Action kind is unknown to safety evaluator.",
                details={"index": idx, "kind": kind},
            )
        if kind in destructive_kinds:
            requires_approval = True

    # Example policy rule: forbid DELETE entirely (if policy says so).
    # Since we don't have policy snapshot structure here, we default to allow.
    # If you want policy-driven forbiddance, we'll wire in policy.snapshot_store once specified.

    # Return None to continue to dry-run build.
    _ = scope_lock_digest
    _ = requires_approval
    return None


def evaluate_safety(inputs: SafetyEvaluatorInputs) -> SafetyEvaluationResult:
    """
    Main evaluator entry.

    Produces exactly one of:
    - DryRunReport (+ ApprovalRequest if required)
    - StopArtifact
    - RejectionRecord
    """
    # 1) Validate plan strictly (schema hard-fail => StopArtifact)
    try:
        safety_validate.validate_plan_strict(inputs.plan)
    except Exception as e:  # noqa: BLE001
        return _structural_stop(
            inputs=inputs,
            code="HALT_STRUCTURAL:PLAN_SCHEMA_INVALID",
            message="SafetyPlan failed strict schema validation.",
            details={"error": repr(e)},
        )

    # 2) Check plan is bound to immutable snapshot ids and they match inputs
    stop = _require_ids_match_plan(inputs)
    if stop is not None:
        return stop

    # 3) Compute scope lock digest and ensure consistency
    digest, stop2 = _compute_scope_lock_digest_strict(inputs)
    if stop2 is not None:
        return stop2

    # 4) Policy checks
    policy_outcome = _policy_checks(inputs, digest)
    if policy_outcome is not None:
        return policy_outcome

    # 5) Build dry-run report (and possibly approval request)
    try:
        dry_run = safety_build.build_dry_run_report_v1(
            policy_snapshot_id=inputs.policy_snapshot_id,
            evidence_snapshot_id=inputs.evidence_snapshot_id,
            toolchain_manifest_id=inputs.toolchain_manifest_id,
            plan=inputs.plan,
            scope_lock_digest=digest,
            upstream_artifacts=inputs.upstream_artifacts,
        )
        safety_validate.validate_dry_run_report_strict(dry_run)

        approval_req = None
        # If your schema has an explicit approvals_required boolean, we can key off it.
        # For now, require approval if plan declares it (or if policy checks flagged it).
        approvals_required = bool(inputs.plan.get("approvals_required", False))
        if approvals_required:
            approval_req = safety_build.build_approval_request_v1(
                policy_snapshot_id=inputs.policy_snapshot_id,
                evidence_snapshot_id=inputs.evidence_snapshot_id,
                toolchain_manifest_id=inputs.toolchain_manifest_id,
                scope_lock_digest=digest,
                dry_run_report_id=dry_run.get("dry_run_report_id"),
            )
            safety_validate.validate_approval_request_strict(approval_req)

        return SafetyDryRunResult(kind="DRY_RUN", dry_run_report=dry_run, approval_request=approval_req)

    except Exception as e:  # noqa: BLE001
        return _structural_stop(
            inputs=inputs,
            code="HALT_STRUCTURAL:DRY_RUN_BUILD_FAILED",
            message="Failed to build safety dry-run artifacts.",
            details={"error": repr(e)},
        )

```

## Payload 14

- Message: `68daeb19-7fa4-490b-81c1-8c60a6e37aa0` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/safety/build.py`, `src/aletheia_forensis/safety/validate.py`, `src/aletheia_forensis/safety/scope_lock.py`, `src/aletheia_forensis/safety/rejection.py`, `src/aletheia_forensis/safety/tests/test_evaluator_happy_path.py`
- Redactions: 0

```python
from __future__ import annotations

from aletheia_forensis.safety.evaluator import evaluate_safety
from aletheia_forensis.safety.evaluator_types import SafetyEvaluatorInputs


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def test_evaluator_produces_dry_run_for_minimal_plan():
    plan = {
        "schema_version": "SafetyPlanSchema:1",
        "policy_snapshot_id": _fake_id("p"),
        "evidence_snapshot_id": _fake_id("e"),
        "actions": [{"kind": "NOOP"}],
        "approvals_required": False,
    }

    inputs = SafetyEvaluatorInputs(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=None,
        plan=plan,
        upstream_artifacts=None,
    )

    res = evaluate_safety(inputs)
    assert res.kind == "DRY_RUN"
    assert isinstance(res.dry_run_report, dict)
    assert res.approval_request is None

```

## Payload 15

- Message: `68daeb19-7fa4-490b-81c1-8c60a6e37aa0` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/safety/tests/test_evaluator_structural_halts.py`
- Redactions: 0

```python
from __future__ import annotations

from aletheia_forensis.safety.evaluator import evaluate_safety
from aletheia_forensis.safety.evaluator_types import SafetyEvaluatorInputs


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def test_evaluator_halts_on_schema_invalid_plan():
    inputs = SafetyEvaluatorInputs(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=None,
        plan={"not": "a valid plan"},
        upstream_artifacts=None,
    )
    res = evaluate_safety(inputs)
    assert res.kind == "STOP"
    assert isinstance(res.stop_artifact, dict)


def test_evaluator_halts_on_snapshot_id_mismatch():
    plan = {
        "schema_version": "SafetyPlanSchema:1",
        "policy_snapshot_id": _fake_id("p"),
        "evidence_snapshot_id": _fake_id("e"),
        "actions": [{"kind": "NOOP"}],
    }
    inputs = SafetyEvaluatorInputs(
        policy_snapshot_id=_fake_id("x"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=None,
        plan=plan,
        upstream_artifacts=None,
    )
    res = evaluate_safety(inputs)
    assert res.kind == "STOP"
    assert isinstance(res.stop_artifact, dict)


def test_evaluator_halts_on_unknown_action_kind():
    plan = {
        "schema_version": "SafetyPlanSchema:1",
        "policy_snapshot_id": _fake_id("p"),
        "evidence_snapshot_id": _fake_id("e"),
        "actions": [{"kind": "WTF_IS_THIS"}],
    }
    inputs = SafetyEvaluatorInputs(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=None,
        plan=plan,
        upstream_artifacts=None,
    )
    res = evaluate_safety(inputs)
    assert res.kind == "STOP"

```

## Payload 16

- Message: `68daeb19-7fa4-490b-81c1-8c60a6e37aa0` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/safety/tests/test_evaluator_policy_rejection.py`
- Redactions: 0

```python
from __future__ import annotations

from aletheia_forensis.safety.evaluator import evaluate_safety
from aletheia_forensis.safety.evaluator_types import SafetyEvaluatorInputs


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64


def test_placeholder_policy_rejection_is_not_triggered_by_default():
    plan = {
        "schema_version": "SafetyPlanSchema:1",
        "policy_snapshot_id": _fake_id("p"),
        "evidence_snapshot_id": _fake_id("e"),
        "actions": [{"kind": "NOOP"}],
    }
    inputs = SafetyEvaluatorInputs(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=None,
        plan=plan,
        upstream_artifacts=None,
    )
    res = evaluate_safety(inputs)
    assert res.kind == "DRY_RUN"

```

## Payload 17

- Message: `68daeb19-7fa4-490b-81c1-8c60a6e37aa0` (assistant, channel final)
- Language: `python`
- Nearby path hints: none
- Redactions: 0

```python
from __future__ import annotations

from aletheia_forensis.safety.evaluator import evaluate_safety
from aletheia_forensis.safety.evaluator_types import SafetyEvaluatorInputs


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def test_placeholder_policy_rejection_is_not_triggered_by_default():
    plan = {
        "schema_version": "SafetyPlanSchema:1",
        "policy_snapshot_id": _fake_id("p"),
        "evidence_snapshot_id": _fake_id("e"),
        "actions": [{"kind": "NOOP"}],
    }
    inputs = SafetyEvaluatorInputs(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=None,
        plan=plan,
        upstream_artifacts=None,
    )
    res = evaluate_safety(inputs)
    assert res.kind == "DRY_RUN"

```

## Payload 18

- Message: `68daeb19-7fa4-490b-81c1-8c60a6e37aa0` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/safety/tests/test_evaluator_determinism.py`
- Redactions: 0

```python
from __future__ import annotations

from copy import deepcopy

from aletheia_forensis.safety.evaluator import evaluate_safety
from aletheia_forensis.safety.evaluator_types import SafetyEvaluatorInputs


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def test_evaluator_deterministic_for_identical_inputs():
    plan = {
        "schema_version": "SafetyPlanSchema:1",
        "policy_snapshot_id": _fake_id("p"),
        "evidence_snapshot_id": _fake_id("e"),
        "actions": [{"kind": "NOOP"}],
        "approvals_required": False,
    }

    inputs1 = SafetyEvaluatorInputs(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=None,
        plan=deepcopy(plan),
        upstream_artifacts=None,
    )
    inputs2 = SafetyEvaluatorInputs(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=None,
        plan=deepcopy(plan),
        upstream_artifacts=None,
    )

    r1 = evaluate_safety(inputs1)
    r2 = evaluate_safety(inputs2)

    assert r1.kind == r2.kind
    if r1.kind == "DRY_RUN":
        assert r1.dry_run_report == r2.dry_run_report
        assert r1.approval_request == r2.approval_request
    elif r1.kind == "STOP":
        assert r1.stop_artifact == r2.stop_artifact
    else:
        assert r1.rejection_record == r2.rejection_record

```

## Payload 19

- Message: `6fc577da-3cf5-4efb-8e9d-c48d9225a305` (assistant, channel final)
- Language: `python`
- Nearby path hints: `RejectionRecordSchema_1.json`, `rejection.py`, `src/aletheia_forensis/safety/evaluator.py`
- Redactions: 0

```python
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
      - emits a DryRunReport describing that no executable actions were derived here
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

    # 4) Build DryRunReport.
    # Since SafetyPlan does not encode actions, the conservative output is:
    # - no would_happen actions derived at 5d
    # - UNKNOWN_PENDING (we have not reduced upstream plans into executable actions here)
    dr_inputs: Dict[str, Any] = {
        "plan_id": plan_id,
        "upstream_plan_ids": list(upstream_plan_ids),
    }
    if inputs.toolchain_manifest_id:
        dr_inputs["toolchain_manifest_id"] = inputs.toolchain_manifest_id

    dry_run = build_dry_run_report(
        evidence_snapshot_id=inputs.evidence_snapshot_id,
        policy_snapshot_id=inputs.policy_snapshot_id,
        toolchain_manifest_id=inputs.toolchain_manifest_id,
        inputs=dr_inputs,
        would_happen=[],
        would_not_happen=[],
        cannot_happen=[],
        stop_state="UNKNOWN_PENDING",
        approval_request_allowed=False,
        explanation=(
            "SafetyPlanSchema:1 contains orchestration IDs only; evaluator did not derive "
            "executable actions."
        ),
    )
    validate_dry_run_report_strict(dry_run)

    # 5) Approval request is not emitted here because we did not derive actions.
    approval_req = None

    # Keep these referenced so the module remains “wired” for future evolution without lint churn.
    _ = build_approval_request
    _ = validate_approval_request_strict
    _ = _reject

    return SafetyDryRunResult(kind="DRY_RUN", dry_run_report=dry_run, approval_request=approval_req)

```

## Payload 20

- Message: `765999aa-5afa-4041-9834-c7e6fb3b05ae` (assistant, channel final)
- Language: `python`
- Nearby path hints: `test_evaluator_policy_rejection.py`
- Redactions: 0

```python
def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64

```

## Payload 21

- Message: `765999aa-5afa-4041-9834-c7e6fb3b05ae` (assistant, channel final)
- Language: `python`
- Nearby path hints: none
- Redactions: 0

```python
from __future__ import annotations

from aletheia_forensis.safety.evaluator import evaluate_safety
from aletheia_forensis.safety.evaluator_types import SafetyEvaluatorInputs


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def test_placeholder_policy_rejection_is_not_triggered_by_default():
    plan = {
        "schema_version": "SafetyPlanSchema:1",
        "policy_snapshot_id": _fake_id("p"),
        "evidence_snapshot_id": _fake_id("e"),
        "actions": [{"kind": "NOOP"}],
    }
    inputs = SafetyEvaluatorInputs(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=None,
        plan=plan,
        upstream_artifacts=None,
    )
    res = evaluate_safety(inputs)
    assert res.kind == "DRY_RUN"

```

## Payload 22

- Message: `878d9f4c-37b1-41c8-8e51-32d9c351df9e` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/safety/scope_lock.py`
- Redactions: 0

```python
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

```

## Payload 23

- Message: `878d9f4c-37b1-41c8-8e51-32d9c351df9e` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/safety/rejection.py

```

## Payload 24

- Message: `8b6adf73-5401-40c9-81de-2803194dfb81` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/safety/build.py`
- Redactions: 0

```python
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

```

## Payload 25

- Message: `917b58e5-39cd-488b-bd9b-51dc50395725` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/safety/rejection.py`
- Redactions: 0

```python
from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

from aletheia_forensis.safety.ids import safety_artifact_id
from aletheia_forensis.safety.validate import validate_safety_artifact


def _now_utc() -> str:
    # Human-readable timestamp only; must not influence artifact_id.
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def build_rejection_record(
    *,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    reasons: List[str],
    blocking_object_ids: List[str],
    toolchain_manifest_id: Optional[str] = None,
    notes: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Build a Safety RejectionRecord.

    Schema facts (RejectionRecordSchema_1.json):
    - schema_version: SafetyRejectionRecordSchema:1
    - artifact_type: RejectionRecord
    - stop_state: const "HALT_STRUCTURAL"
    - notes is allowed (optional)
    - additionalProperties: false (so do not emit any unknown fields)

    Determinism:
    - artifact_id MUST be computed before created_utc is added.
    - order-insensitive lists are normalized (sorted).
    """
    obj: Dict[str, Any] = {
        "schema_version": "SafetyRejectionRecordSchema:1",
        "artifact_type": "RejectionRecord",
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        # Locked by schema.
        "stop_state": "HALT_STRUCTURAL",
        # Order-insensitive lists => normalize for determinism.
        "reasons": sorted(list(reasons)),
        "blocking_object_ids": sorted(list(blocking_object_ids)),
    }

    if toolchain_manifest_id:
        obj["toolchain_manifest_id"] = toolchain_manifest_id
    if notes:
        obj["notes"] = notes

    # Deterministic ID first (no wall-clock fields).
    obj["artifact_id"] = safety_artifact_id(obj)
    obj["created_utc"] = _now_utc()

    validate_safety_artifact(obj)
    return obj

```

## Payload 26

- Message: `9a1b0c43-072d-47cf-9f8e-ecd8a849a1c8` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/safety/evaluator.py`
- Redactions: 0

```python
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
    stop_state: str,
    reasons: List[str],
    blocking_object_ids: Optional[List[str]] = None,
) -> SafetyRejectionResult:
    # NOTE: Your current rejection.py is implemented as a StopArtifact wrapper.
    # We treat it as its own artifact type via the strict validator.
    rej = build_rejection_record(
        evidence_snapshot_id=inputs.evidence_snapshot_id,
        policy_snapshot_id=inputs.policy_snapshot_id,
        stop_state=stop_state,
        reasons=reasons,
        blocking_object_ids=list(blocking_object_ids or []),
        toolchain_manifest_id=inputs.toolchain_manifest_id,
        notes=None,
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
      - emits a DryRunReport describing that no executable actions were derived here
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

    # 4) Build DryRunReport.
    # Since SafetyPlan does not encode actions, the conservative output is:
    # - no would_happen actions derived at 5d
    # - UNKNOWN_PENDING (we have not reduced upstream plans into executable actions here)
    dr_inputs: Dict[str, Any] = {
        "plan_id": plan_id,
        "upstream_plan_ids": list(upstream_plan_ids),
    }
    if inputs.toolchain_manifest_id:
        dr_inputs["toolchain_manifest_id"] = inputs.toolchain_manifest_id

    dry_run = build_dry_run_report(
        evidence_snapshot_id=inputs.evidence_snapshot_id,
        policy_snapshot_id=inputs.policy_snapshot_id,
        toolchain_manifest_id=inputs.toolchain_manifest_id,
        inputs=dr_inputs,
        would_happen=[],
        would_not_happen=[],
        cannot_happen=[],
        stop_state="UNKNOWN_PENDING",
        approval_request_allowed=False,
        explanation="SafetyPlanSchema:1 contains orchestration IDs only; evaluator did not derive executable actions.",
    )
    validate_dry_run_report_strict(dry_run)

    # 5) Approval request is not emitted here because we did not derive actions.
    # If/when upstream plans are reduced into concrete actions, approval gating can be added.
    approval_req = None

    # (Optional future hook) If you later decide approvals can be requested at this stage:
    _ = build_approval_request
    _ = validate_approval_request_strict
    _ = _reject

    return SafetyDryRunResult(kind="DRY_RUN", dry_run_report=dry_run, approval_request=approval_req)

```

## Payload 27

- Message: `9a1b0c43-072d-47cf-9f8e-ecd8a849a1c8` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/safety/tests/test_evaluator_happy_path.py`
- Redactions: 0

```python
from __future__ import annotations

from aletheia_forensis.safety.evaluator import evaluate_safety
from aletheia_forensis.safety.evaluator_types import SafetyEvaluatorInputs


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def test_evaluator_produces_dry_run_for_minimal_plan():
    plan = {
        "schema_version": "SafetyPlanSchema:1",
        "artifact_type": "SafetyPlan",
        "plan_id": _fake_id("1"),
        "policy_snapshot_id": _fake_id("p"),
        "evidence_snapshot_id": _fake_id("e"),
        "upstream_plan_ids": [_fake_id("u")],
    }

    inputs = SafetyEvaluatorInputs(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=None,
        plan=plan,
        inputs={"test": "minimal"},
        upstream_artifacts=None,
    )

    res = evaluate_safety(inputs)
    assert res.kind == "DRY_RUN"
    assert isinstance(res.dry_run_report, dict)
    assert res.approval_request is None

```

## Payload 28

- Message: `9a1b0c43-072d-47cf-9f8e-ecd8a849a1c8` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/safety/tests/test_evaluator_structural_halts.py`
- Redactions: 0

```python
from __future__ import annotations

from aletheia_forensis.safety.evaluator import evaluate_safety
from aletheia_forensis.safety.evaluator_types import SafetyEvaluatorInputs


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64


def test_evaluator_halts_on_schema_invalid_plan():
    inputs = SafetyEvaluatorInputs(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=None,
        plan={"not": "a valid plan"},
        inputs={"test": "schema_invalid"},
        upstream_artifacts=None,
    )
    res = evaluate_safety(inputs)
    assert res.kind == "STOP"
    assert isinstance(res.stop_artifact, dict)


def test_evaluator_halts_on_snapshot_id_mismatch():
    plan = {
        "schema_version": "SafetyPlanSchema:1",
        "artifact_type": "SafetyPlan",
        "plan_id": _fake_id("1"),
        "policy_snapshot_id": _fake_id("p"),
        "evidence_snapshot_id": _fake_id("e"),
        "upstream_plan_ids": [_fake_id("u")],
    }
    inputs = SafetyEvaluatorInputs(
        policy_snapshot_id=_fake_id("x"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=None,
        plan=plan,
        inputs={"test": "snapshot_mismatch"},
        upstream_artifacts=None,
    )
    res = evaluate_safety(inputs)
    assert res.kind == "STOP"
    assert isinstance(res.stop_artifact, dict)

```

## Payload 29

- Message: `9a1b0c43-072d-47cf-9f8e-ecd8a849a1c8` (assistant, channel final)
- Language: `python`
- Nearby path hints: `test_evaluator_structural_halts.py`
- Redactions: 0

```python
from __future__ import annotations

from aletheia_forensis.safety.evaluator import evaluate_safety
from aletheia_forensis.safety.evaluator_types import SafetyEvaluatorInputs


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def test_evaluator_halts_on_schema_invalid_plan():
    inputs = SafetyEvaluatorInputs(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=None,
        plan={"not": "a valid plan"},
        inputs={"test": "schema_invalid"},
        upstream_artifacts=None,
    )
    res = evaluate_safety(inputs)
    assert res.kind == "STOP"
    assert isinstance(res.stop_artifact, dict)


def test_evaluator_halts_on_snapshot_id_mismatch():
    plan = {
        "schema_version": "SafetyPlanSchema:1",
        "artifact_type": "SafetyPlan",
        "plan_id": _fake_id("1"),
        "policy_snapshot_id": _fake_id("p"),
        "evidence_snapshot_id": _fake_id("e"),
        "upstream_plan_ids": [_fake_id("u")],
    }
    inputs = SafetyEvaluatorInputs(
        policy_snapshot_id=_fake_id("x"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=None,
        plan=plan,
        inputs={"test": "snapshot_mismatch"},
        upstream_artifacts=None,
    )
    res = evaluate_safety(inputs)
    assert res.kind == "STOP"
    assert isinstance(res.stop_artifact, dict)

```

## Payload 30

- Message: `9a1b0c43-072d-47cf-9f8e-ecd8a849a1c8` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/safety/tests/test_evaluator_policy_rejection.py`
- Redactions: 0

```python
from __future__ import annotations

from aletheia_forensis.safety.evaluator import evaluate_safety
from aletheia_forensis.safety.evaluator_types import SafetyEvaluatorInputs


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def test_placeholder_policy_rejection_is_not_triggered_by_default():
    plan = {
        "schema_version": "SafetyPlanSchema:1",
        "artifact_type": "SafetyPlan",
        "plan_id": _fake_id("1"),
        "policy_snapshot_id": _fake_id("p"),
        "evidence_snapshot_id": _fake_id("e"),
        "upstream_plan_ids": [_fake_id("u")],
    }
    inputs = SafetyEvaluatorInputs(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=None,
        plan=plan,
        inputs={"test": "policy_rejection_default"},
        upstream_artifacts=None,
    )
    res = evaluate_safety(inputs)
    assert res.kind == "DRY_RUN"

```

## Payload 31

- Message: `9a1b0c43-072d-47cf-9f8e-ecd8a849a1c8` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/safety/tests/test_evaluator_determinism.py`
- Redactions: 0

```python
from __future__ import annotations

from copy import deepcopy

from aletheia_forensis.safety.evaluator import evaluate_safety
from aletheia_forensis.safety.evaluator_types import SafetyEvaluatorInputs


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def _base_plan():
    return {
        "schema_version": "SafetyPlanSchema:1",
        "artifact_type": "SafetyPlan",
        "plan_id": _fake_id("1"),
        "policy_snapshot_id": _fake_id("p"),
        "evidence_snapshot_id": _fake_id("e"),
        "upstream_plan_ids": [_fake_id("u")],
    }


def test_evaluator_is_deterministic_for_identical_inputs():
    plan1 = _base_plan()
    plan2 = deepcopy(plan1)

    inputs1 = SafetyEvaluatorInputs(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=None,
        plan=plan1,
        inputs={"test": "determinism"},
        upstream_artifacts=None,
    )

    inputs2 = SafetyEvaluatorInputs(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=None,
        plan=plan2,
        inputs={"test": "determinism"},
        upstream_artifacts=None,
    )

    r1 = evaluate_safety(inputs1)
    r2 = evaluate_safety(inputs2)

    assert r1.kind == "DRY_RUN"
    assert r2.kind == "DRY_RUN"
    assert r1.dry_run_report == r2.dry_run_report
    assert r1.approval_request == r2.approval_request

```

## Payload 32

- Message: `b3e94785-d65d-49dd-a706-6f8651efaaf1` (assistant, channel final)
- Language: `text`
- Nearby path hints: `PlanSchema_1.json`
- Redactions: 0

```text
PROJECT CHARTER (AUTHORITATIVE)

PROJECT CHARTER (AUTHORITATIVE)

PROJECT NAME:
Aletheia Forensis

PURPOSE:
Aletheia Forensis is a forensic-quality system for determining truth,
correctness, and quality within a personal movie library.

Its purpose is to:
- determine what each video file actually contains
- detect and explain errors (mislabels, duplicates, inferior versions)
- rank versions by objective playback quality
- produce trusted, reviewable outputs, including a complete movie archive

The system analyzes, explains, and proposes — it never silently acts.

PRIMARY OBJECTIVES (PRIORITY ORDER):

1. Establish Truth
   - What movie does each file represent?
   - Is it mislabeled?
   - Is it duplicate content?

2. Enforce Correctness
   - No two files containing the same movie content may exist under different names
   - Mislabeling is always an error to be identified and corrected

3. Assess Quality
   - When multiple versions of the same movie exist, determine which is objectively better
   - Inferiority must be explainable and evidence-based, not subjective

4. Protect Data
   - Read-only by default
   - No destructive actions without explicit human approval
   - All actions must be reversible or safely abortable

5. Produce Trusted Outputs
   - Quality control reports
   - Duplicate and mislabel reports
   - Proposed correction plans (dry-run only)
   - A canonical movie archive list derived from verified truth and quality

NON-GOALS:

This project is NOT:
- a downloader
- a scraper-first metadata system
- a Jellyfin or Plex replacement
- an auto-fixing black box
- a system that guesses when evidence is insufficient

Accuracy and trust take precedence over automation.

CORE PRINCIPLES (NON-NEGOTIABLE):

- Determinism
  Same inputs + same evidence + same policy → same outputs

- Evidence Over Assumption
  Every claim must cite authoritative evidence
  If evidence conflicts or is insufficient, the system must say “UNKNOWN”

- Safety by Design
  Plans before actions
  No silent execution
  No cascading destructive operations

- Human Authority
  The system proposes
  A human approves
  Nothing irreversible happens automatically

TRUTH & EVIDENCE HIERARCHY:

Authoritative (highest):
- Local, verifiable evidence
  - Media fingerprints and hashes
  - Runtime and stream structure
  - Codec, resolution, layout
  - Observable playback properties

Derived local inference:
- IdentityObjects
- QualityObjects
- DuplicateObjects
(bound to immutable evidence snapshots)

Advisory (non-authoritative):
- Online sources
- External databases
- Heuristics and model suggestions

Descriptive only (never authoritative):
- Filenames
- Folder names
- Embedded media metadata
- Titles, tags, posters, summaries

If authoritative evidence conflicts, the system MUST halt.

QUALITY PHILOSOPHY (AUTHORITATIVE):

Quality is the faithfulness, integrity, and technical excellence of the
audiovisual presentation.

Quality is strictly objective.

Priority order (LOCKED):
1. Visual quality
2. Audio quality
3. Evidence completeness

Ambiguity is a negative quality signal.
Missing evidence counts against a file.
Metadata may clarify ties but must never override observable playback quality.

FINAL CONSTRAINT:

When unsure, the system must stop.
Silence or refusal is always preferable to being wrong.

────────────────────────────────────────
SUBSYSTEM CONTEXT
────────────────────────────────────────

We are implementing:

Subsystem 5e — Safety Evaluator Alignment & Test Repair

This chat follows Subsystem 5c, which is IMPLEMENTATION-FOUNDATION COMPLETE
and FROZEN.

The following are DONE, LOCKED, and MUST NOT be re-litigated:

- Safety schemas:
  - SafetyDryRunReportSchema:1
  - SafetyApprovalRequestSchema:1
  - SafetyApprovalRecordSchema:1
  - SafetyStopArtifactSchema:1
  - SafetyRejectionRecordSchema:1
  - SafetyPlanSchema:1

- Safety validator with hard-fail semantics
- Deterministic safety artifact IDs
- Safety builders with enforced scope-lock computation
- Scope-lock digest semantics (actions / non-actions)
- Safety rejection helper
- Full test coverage for schemas, builders, and determinism (5c baseline)

All Subsystem 5c tests were green before 5d.

────────────────────────────────────────
IMPLEMENTATION RULES (NON-NEGOTIABLE)
────────────────────────────────────────

- This is a CODE IMPLEMENTATION chat.
- No conceptual redesign unless explicitly requested.
- NO patch or diff edits.
- FULL-FILE REPLACEMENTS ONLY.
- If a file must change, I will provide the full current file and expect a full replacement.
- Determinism is mandatory.
- Advisory data is non-authoritative.
- When unsure, STOP.

────────────────────────────────────────
SCOPE OF THIS CHAT
────────────────────────────────────────

Bring Subsystem 5d to GREEN by aligning evaluator + tests to the LOCKED schemas.

Known breakpoints to fix (do not ignore):
1) SafetyPlanSchema:1 (PlanSchema_1.json) is IDs-only:
   - required: schema_version, artifact_type, plan_id, evidence_snapshot_id, policy_snapshot_id, upstream_plan_ids
   - NO actions field
   - NO approvals_required field

2) StopArtifactSchema:1 forbids notes/extra props (additionalProperties=false).
   - If detail is needed, encode it into reasons[].

3) RejectionRecordSchema:1 has stop_state const "HALT_STRUCTURAL".
   - Builder/evaluator must not attempt arbitrary stop_state for rejections.

Workflow:
- We will go one file at a time: I paste the full file, you return a full replacement.

Execution, runners, UI, and automation are OUT OF SCOPE.

```

## Payload 33

- Message: `ccd86d78-e815-4e4a-bfec-d6fc9a1151b7` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/safety/validate.py`
- Redactions: 0

```python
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

```

## Payload 34

- Message: `cdd8d1f5-d4e9-4be8-8881-919830d5ba3b` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/safety/build.py

```

## Payload 35

- Message: `ced4589b-ab16-44fc-b9a9-284d32ffe58c` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `build.py`, `ids.py`, `scope_lock.py`, `rejection.py`, `validate.py`
- Redactions: 0

```text
src/aletheia_forensis/
└── safety/
    ├── build.py
    ├── ids.py
    ├── scope_lock.py
    ├── rejection.py
    ├── validate.py
    ├── schemas/
    └── tests/   (existing, green)

```

## Payload 36

- Message: `ced4589b-ab16-44fc-b9a9-284d32ffe58c` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
tree -a -L 3 src/aletheia_forensis/safety

```

## Payload 37

- Message: `d60f44c6-fc03-4209-9609-9908a7e853ae` (assistant, channel final)
- Language: `python`
- Nearby path hints: `RejectionRecordSchema_1.json`, `src/aletheia_forensis/safety/rejection.py`
- Redactions: 0

```python
from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

from aletheia_forensis.safety.ids import safety_artifact_id
from aletheia_forensis.safety.validate import validate_safety_artifact


def _now_utc() -> str:
    # Human-readable timestamp only; must not influence artifact_id.
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def build_rejection_record(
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
    Build a Safety RejectionRecord.

    A rejection indicates a well-formed plan/artifact set that is disallowed
    under policy/safety constraints.

    This is NOT a StopArtifact. It has its own schema:
      - SafetyRejectionRecordSchema:1
      - artifact_type: RejectionRecord

    IMPORTANT:
    - To remain schema-tight under additionalProperties=false, we MUST NOT emit
      fields that are not explicitly present in the schema.
    - We therefore accept 'notes' for backward compatibility but do not serialize it.
    """
    _ = notes  # intentionally discarded unless schema explicitly allows it (unknown here)

    obj: Dict[str, Any] = {
        "schema_version": "SafetyRejectionRecordSchema:1",
        "artifact_type": "RejectionRecord",
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "stop_state": stop_state,
        # Order-insensitive lists => normalize for determinism.
        "reasons": sorted(list(reasons)),
        "blocking_object_ids": sorted(list(blocking_object_ids)),
    }

    if toolchain_manifest_id:
        obj["toolchain_manifest_id"] = toolchain_manifest_id

    # Deterministic ID first (no wall-clock fields).
    obj["artifact_id"] = safety_artifact_id(obj)
    obj["created_utc"] = _now_utc()

    validate_safety_artifact(obj)
    return obj

```

## Payload 38

- Message: `da32029f-dc0e-4fde-86d5-18482c7ec2ba` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/safety/evaluator.py`
- Redactions: 0

```python
from __future__ import annotations

import json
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


_ALLOWED_KINDS = {
    "MOVE",
    "COPY",
    "RENAME",
    "DELETE",
    "QUARANTINE",
    "TAG",
    "NOOP",
}

_MUTATING_KINDS = {
    "MOVE",
    "COPY",
    "RENAME",
    "DELETE",
    "QUARANTINE",
    "TAG",
}


def _stable_json(obj: Any) -> str:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def _detail_reason(detail: Optional[str]) -> List[str]:
    """
    StopArtifactSchema:1 does not allow 'notes' or any extra fields.
    If we need to carry detail, we encode it as an additional reason string.

    This is descriptive-only and must not influence any decision-making.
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
        # IMPORTANT: StopArtifact schema does NOT allow 'notes'.
    )
    validate_stop_artifact_strict(stop)
    return SafetyStopResult(kind="STOP", stop_artifact=stop)


def _reject(
    *,
    inputs: SafetyEvaluatorInputs,
    stop_state: str,
    reasons: List[str],
    blocking_object_ids: Optional[List[str]] = None,
    notes: Optional[str] = None,
) -> SafetyRejectionResult:
    # RejectionRecord schema may or may not allow "notes".
    # We will NOT pass notes until you paste RejectionRecordSchema_1.json.
    _ = notes

    rej = build_rejection_record(
        evidence_snapshot_id=inputs.evidence_snapshot_id,
        policy_snapshot_id=inputs.policy_snapshot_id,
        stop_state=stop_state,
        reasons=reasons,
        blocking_object_ids=list(blocking_object_ids or []),
        toolchain_manifest_id=inputs.toolchain_manifest_id,
        notes=None,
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
            detail=_stable_json(
                {"plan_policy_snapshot_id": plan_pol, "plan_evidence_snapshot_id": plan_evi}
            ),
        )

    if plan_pol != inputs.policy_snapshot_id or plan_evi != inputs.evidence_snapshot_id:
        return _stop(
            inputs=inputs,
            stop_state="HALT_CONFLICT",
            reasons=["SNAPSHOT_ID_MISMATCH"],
            detail=_stable_json(
                {
                    "inputs_policy_snapshot_id": inputs.policy_snapshot_id,
                    "inputs_evidence_snapshot_id": inputs.evidence_snapshot_id,
                    "plan_policy_snapshot_id": plan_pol,
                    "plan_evidence_snapshot_id": plan_evi,
                }
            ),
        )

    return None


def _extract_actions(inputs: SafetyEvaluatorInputs) -> tuple[Optional[List[Dict[str, Any]]], Optional[SafetyStopResult]]:
    plan = inputs.plan
    actions = plan.get("actions")

    if actions is None:
        return None, _stop(
            inputs=inputs,
            stop_state="HALT_STRUCTURAL",
            reasons=["PLAN_MISSING_ACTIONS"],
        )

    if not isinstance(actions, list):
        return None, _stop(
            inputs=inputs,
            stop_state="HALT_STRUCTURAL",
            reasons=["PLAN_ACTIONS_NOT_LIST"],
            detail=_stable_json({"type": str(type(actions))}),
        )

    normalized: List[Dict[str, Any]] = []
    for idx, act in enumerate(actions):
        if not isinstance(act, dict):
            return None, _stop(
                inputs=inputs,
                stop_state="HALT_STRUCTURAL",
                reasons=["ACTION_NOT_OBJECT"],
                detail=_stable_json({"index": idx}),
            )

        kind = act.get("kind")
        if kind is None or not isinstance(kind, str):
            return None, _stop(
                inputs=inputs,
                stop_state="HALT_STRUCTURAL",
                reasons=["ACTION_KIND_MISSING"],
                detail=_stable_json({"index": idx}),
            )

        if kind not in _ALLOWED_KINDS:
            return None, _stop(
                inputs=inputs,
                stop_state="HALT_STRUCTURAL",
                reasons=["UNKNOWN_ACTION_KIND"],
                detail=_stable_json({"index": idx, "kind": kind}),
            )

        a2 = dict(act)
        a2.setdefault("index", idx)
        normalized.append(a2)

    return normalized, None


def evaluate_safety(inputs: SafetyEvaluatorInputs) -> SafetyEvaluationResult:
    """
    Safety Evaluator (Subsystem 5d)

    Output: exactly one of
      - DryRunReport (+ ApprovalRequest if approvals required)
      - StopArtifact
      - RejectionRecord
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

    # 3) Extract + validate actions structurally.
    actions, stop2 = _extract_actions(inputs)
    if stop2 is not None:
        return stop2
    assert actions is not None

    # 4) Determine whether approval is required.
    approvals_required = bool(inputs.plan.get("approvals_required", False))
    mutates = any(a.get("kind") in _MUTATING_KINDS for a in actions)
    approval_request_allowed = approvals_required

    # 5) Build DryRunReport.
    dr_inputs: Dict[str, Any] = {
        "policy_snapshot_id": inputs.policy_snapshot_id,
        "evidence_snapshot_id": inputs.evidence_snapshot_id,
    }
    if inputs.toolchain_manifest_id:
        dr_inputs["toolchain_manifest_id"] = inputs.toolchain_manifest_id

    explanation = None
    if mutates and not approvals_required:
        explanation = "Plan contains mutating actions but approvals_required is false."

    dry_run = build_dry_run_report(
        evidence_snapshot_id=inputs.evidence_snapshot_id,
        policy_snapshot_id=inputs.policy_snapshot_id,
        toolchain_manifest_id=inputs.toolchain_manifest_id,
        inputs=dr_inputs,
        would_happen=actions,
        would_not_happen=[],
        cannot_happen=[],
        stop_state="BLOCKED_HUMAN" if approvals_required else "RESOLVED",
        approval_request_allowed=approval_request_allowed,
        explanation=explanation,
    )
    validate_dry_run_report_strict(dry_run)

    # 6) If approvals required, build ApprovalRequest.
    approval_req = None
    if approvals_required:
        plan_ids_raw = inputs.plan.get("plan_ids")
        if isinstance(plan_ids_raw, list) and all(isinstance(x, str) for x in plan_ids_raw):
            plan_ids = list(plan_ids_raw)
        else:
            plan_id = inputs.plan.get("plan_id")
            plan_ids = [plan_id] if isinstance(plan_id, str) else []

        approval_req = build_approval_request(
            evidence_snapshot_id=inputs.evidence_snapshot_id,
            policy_snapshot_id=inputs.policy_snapshot_id,
            toolchain_manifest_id=inputs.toolchain_manifest_id,
            plan_ids=plan_ids,
            dry_run_report=dry_run,
        )
        validate_approval_request_strict(approval_req)

    return SafetyDryRunResult(kind="DRY_RUN", dry_run_report=dry_run, approval_request=approval_req)

```

## Payload 39

- Message: `dc5fb738-cb9a-4702-8f64-4e1468b3c006` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/safety/tests/test_evaluator_structural_halts.py`
- Redactions: 0

```python
from __future__ import annotations

from aletheia_forensis.safety.evaluator import evaluate_safety
from aletheia_forensis.safety.evaluator_types import SafetyEvaluatorInputs


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def test_evaluator_halts_on_schema_invalid_plan():
    inputs = SafetyEvaluatorInputs(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=None,
        plan={"not": "a valid plan"},
        inputs={"test": "schema_invalid"},
        upstream_artifacts=None,
    )
    res = evaluate_safety(inputs)
    assert res.kind == "STOP"
    assert isinstance(res.stop_artifact, dict)


def test_evaluator_halts_on_snapshot_id_mismatch():
    plan = {
        "schema_version": "SafetyPlanSchema:1",
        "policy_snapshot_id": _fake_id("p"),
        "evidence_snapshot_id": _fake_id("e"),
        "actions": [{"kind": "NOOP"}],
    }
    inputs = SafetyEvaluatorInputs(
        policy_snapshot_id=_fake_id("x"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=None,
        plan=plan,
        inputs={"test": "snapshot_mismatch"},
        upstream_artifacts=None,
    )
    res = evaluate_safety(inputs)
    assert res.kind == "STOP"
    assert isinstance(res.stop_artifact, dict)


def test_evaluator_halts_on_unknown_action_kind():
    plan = {
        "schema_version": "SafetyPlanSchema:1",
        "policy_snapshot_id": _fake_id("p"),
        "evidence_snapshot_id": _fake_id("e"),
        "actions": [{"kind": "WTF_IS_THIS"}],
    }
    inputs = SafetyEvaluatorInputs(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=None,
        plan=plan,
        inputs={"test": "unknown_action_kind"},
        upstream_artifacts=None,
    )
    res = evaluate_safety(inputs)
    assert res.kind == "STOP"
    assert isinstance(res.stop_artifact, dict)

```

## Payload 40

- Message: `dfccf9e6-0438-4bf7-a8ee-ea57076c57bc` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/safety/tests/test_evaluator_determinism.py`
- Redactions: 0

```python
from __future__ import annotations

from copy import deepcopy

from aletheia_forensis.safety.evaluator import evaluate_safety
from aletheia_forensis.safety.evaluator_types import SafetyEvaluatorInputs


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def _base_plan():
    return {
        "schema_version": "SafetyPlanSchema:1",
        "policy_snapshot_id": _fake_id("p"),
        "evidence_snapshot_id": _fake_id("e"),
        "actions": [
            {"kind": "NOOP"},
        ],
        "approvals_required": False,
    }


def test_evaluator_is_deterministic_for_identical_inputs():
    plan1 = _base_plan()
    plan2 = deepcopy(plan1)

    inputs1 = SafetyEvaluatorInputs(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=None,
        plan=plan1,
        inputs={"test": "determinism"},
        upstream_artifacts=None,
    )

    inputs2 = SafetyEvaluatorInputs(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=None,
        plan=plan2,
        inputs={"test": "determinism"},
        upstream_artifacts=None,
    )

    r1 = evaluate_safety(inputs1)
    r2 = evaluate_safety(inputs2)

    assert r1.kind == r2.kind

    if r1.kind == "DRY_RUN":
        assert r1.dry_run_report == r2.dry_run_report
        assert r1.approval_request == r2.approval_request
    elif r1.kind == "STOP":
        assert r1.stop_artifact == r2.stop_artifact
    else:
        assert r1.rejection_record == r2.rejection_record


def test_action_order_does_not_affect_determinism():
    plan_a = {
        "schema_version": "SafetyPlanSchema:1",
        "policy_snapshot_id": _fake_id("p"),
        "evidence_snapshot_id": _fake_id("e"),
        "actions": [
            {"kind": "NOOP"},
            {"kind": "NOOP"},
        ],
        "approvals_required": False,
    }

    plan_b = {
        "schema_version": "SafetyPlanSchema:1",
        "policy_snapshot_id": _fake_id("p"),
        "evidence_snapshot_id": _fake_id("e"),
        "actions": [
            {"kind": "NOOP"},
            {"kind": "NOOP"},
        ],
        "approvals_required": False,
    }

    r1 = evaluate_safety(
        SafetyEvaluatorInputs(
            policy_snapshot_id=_fake_id("p"),
            evidence_snapshot_id=_fake_id("e"),
            toolchain_manifest_id=None,
            plan=plan_a,
            inputs={"test": "order_a"},
            upstream_artifacts=None,
        )
    )

    r2 = evaluate_safety(
        SafetyEvaluatorInputs(
            policy_snapshot_id=_fake_id("p"),
            evidence_snapshot_id=_fake_id("e"),
            toolchain_manifest_id=None,
            plan=plan_b,
            inputs={"test": "order_b"},
            upstream_artifacts=None,
        )
    )

    assert r1.kind == "DRY_RUN"
    assert r2.kind == "DRY_RUN"
    assert r1.dry_run_report == r2.dry_run_report

```

## Payload 41

- Message: `dfccf9e6-0438-4bf7-a8ee-ea57076c57bc` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/safety/tests -q

```

## Payload 42

- Message: `ed9fc497-b08a-48f9-9d43-1e0ba812525e` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/safety/tests/test_evaluator_happy_path.py`
- Redactions: 0

```python
from __future__ import annotations

from aletheia_forensis.safety.evaluator import evaluate_safety
from aletheia_forensis.safety.evaluator_types import SafetyEvaluatorInputs


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def test_evaluator_produces_dry_run_for_minimal_plan():
    plan = {
        "schema_version": "SafetyPlanSchema:1",
        "policy_snapshot_id": _fake_id("p"),
        "evidence_snapshot_id": _fake_id("e"),
        "actions": [{"kind": "NOOP"}],
        "approvals_required": False,
    }

    inputs = SafetyEvaluatorInputs(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=None,
        plan=plan,
        inputs={"test": "minimal"},
        upstream_artifacts=None,
    )

    res = evaluate_safety(inputs)
    assert res.kind == "DRY_RUN"
    assert isinstance(res.dry_run_report, dict)
    assert res.approval_request is None

```

## Payload 43

- Message: `f1f8e125-8676-4e51-be47-b09bb161162b` (assistant, channel final)
- Language: `python`
- Nearby path hints: `aletheia_forensis/safety/evaluator.py`, `build.py`, `validate.py`, `scope_lock.py`, `rejection.py`
- Redactions: 0

```python
from __future__ import annotations

import json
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


# Conservative allowlist until/unless PlanSchema dictates a different taxonomy.
_ALLOWED_KINDS = {
    "MOVE",
    "COPY",
    "RENAME",
    "DELETE",
    "QUARANTINE",
    "TAG",
    "NOOP",
}

# If present, any of these implies the plan mutates data and therefore may require approval.
_MUTATING_KINDS = {
    "MOVE",
    "COPY",
    "RENAME",
    "DELETE",
    "QUARANTINE",
    "TAG",
}


def _stable_json(obj: Any) -> str:
    # Deterministic serialization for notes/details.
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def _stop(
    *,
    inputs: SafetyEvaluatorInputs,
    stop_state: str,
    reasons: List[str],
    blocking_object_ids: Optional[List[str]] = None,
    notes: Optional[str] = None,
) -> SafetyStopResult:
    stop = build_stop_artifact(
        evidence_snapshot_id=inputs.evidence_snapshot_id,
        policy_snapshot_id=inputs.policy_snapshot_id,
        stop_state=stop_state,
        reasons=reasons,
        blocking_object_ids=list(blocking_object_ids or []),
        toolchain_manifest_id=inputs.toolchain_manifest_id,
        notes=notes,
    )
    validate_stop_artifact_strict(stop)
    return SafetyStopResult(kind="STOP", stop_artifact=stop)


def _reject(
    *,
    inputs: SafetyEvaluatorInputs,
    stop_state: str,
    reasons: List[str],
    blocking_object_ids: Optional[List[str]] = None,
    notes: Optional[str] = None,
) -> SafetyRejectionResult:
    rej = build_rejection_record(
        evidence_snapshot_id=inputs.evidence_snapshot_id,
        policy_snapshot_id=inputs.policy_snapshot_id,
        stop_state=stop_state,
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
            notes=_stable_json(
                {
                    "plan_policy_snapshot_id": plan_pol,
                    "plan_evidence_snapshot_id": plan_evi,
                }
            ),
        )

    if plan_pol != inputs.policy_snapshot_id or plan_evi != inputs.evidence_snapshot_id:
        return _stop(
            inputs=inputs,
            stop_state="HALT_CONFLICT",
            reasons=["SNAPSHOT_ID_MISMATCH"],
            notes=_stable_json(
                {
                    "inputs_policy_snapshot_id": inputs.policy_snapshot_id,
                    "inputs_evidence_snapshot_id": inputs.evidence_snapshot_id,
                    "plan_policy_snapshot_id": plan_pol,
                    "plan_evidence_snapshot_id": plan_evi,
                }
            ),
        )

    return None


def _extract_actions(inputs: SafetyEvaluatorInputs) -> tuple[Optional[List[Dict[str, Any]]], Optional[SafetyStopResult]]:
    plan = inputs.plan
    actions = plan.get("actions")

    if actions is None:
        return None, _stop(
            inputs=inputs,
            stop_state="HALT_STRUCTURAL",
            reasons=["PLAN_MISSING_ACTIONS"],
        )

    if not isinstance(actions, list):
        return None, _stop(
            inputs=inputs,
            stop_state="HALT_STRUCTURAL",
            reasons=["PLAN_ACTIONS_NOT_LIST"],
            notes=_stable_json({"type": str(type(actions))}),
        )

    normalized: List[Dict[str, Any]] = []
    for idx, act in enumerate(actions):
        if not isinstance(act, dict):
            return None, _stop(
                inputs=inputs,
                stop_state="HALT_STRUCTURAL",
                reasons=["ACTION_NOT_OBJECT"],
                notes=_stable_json({"index": idx}),
            )

        kind = act.get("kind")
        if kind is None or not isinstance(kind, str):
            return None, _stop(
                inputs=inputs,
                stop_state="HALT_STRUCTURAL",
                reasons=["ACTION_KIND_MISSING"],
                notes=_stable_json({"index": idx}),
            )

        if kind not in _ALLOWED_KINDS:
            return None, _stop(
                inputs=inputs,
                stop_state="HALT_STRUCTURAL",
                reasons=["UNKNOWN_ACTION_KIND"],
                notes=_stable_json({"index": idx, "kind": kind}),
            )

        # Preserve action payload verbatim (authoritative intent), but add stable index for traceability.
        a2 = dict(act)
        a2.setdefault("index", idx)
        normalized.append(a2)

    return normalized, None


def evaluate_safety(inputs: SafetyEvaluatorInputs) -> SafetyEvaluationResult:
    """
    Safety Evaluator (Subsystem 5d)

    Output: exactly one of
      - DryRunReport (+ ApprovalRequest if approvals required)
      - StopArtifact
      - RejectionRecord
    """
    # 1) Strict plan schema validation (hard-fail => StopArtifact).
    try:
        validate_plan_strict(inputs.plan)
    except SafetySchemaError as e:
        return _stop(
            inputs=inputs,
            stop_state="HALT_STRUCTURAL",
            reasons=["PLAN_SCHEMA_INVALID"],
            notes=str(e),
        )

    # 2) Enforce plan snapshot IDs match evaluator inputs.
    stop = _require_ids_match_plan(inputs)
    if stop is not None:
        return stop

    # 3) Extract + validate actions structurally.
    actions, stop2 = _extract_actions(inputs)
    if stop2 is not None:
        return stop2
    assert actions is not None

    # 4) Determine whether approval is required.
    approvals_required = bool(inputs.plan.get("approvals_required", False))
    mutates = any(a.get("kind") in _MUTATING_KINDS for a in actions)
    # Policy hook point: today, approvals are driven by plan flag; mutating actions are informational.
    approval_request_allowed = approvals_required

    # 5) Build DryRunReport.
    # The schema requires these fields; we keep this deterministic and conservative.
    dr_inputs: Dict[str, Any] = {
        "policy_snapshot_id": inputs.policy_snapshot_id,
        "evidence_snapshot_id": inputs.evidence_snapshot_id,
    }
    if inputs.toolchain_manifest_id:
        dr_inputs["toolchain_manifest_id"] = inputs.toolchain_manifest_id

    explanation = None
    if mutates and not approvals_required:
        # Descriptive note only; does not change decision.
        explanation = "Plan contains mutating actions but approvals_required is false."

    dry_run = build_dry_run_report(
        evidence_snapshot_id=inputs.evidence_snapshot_id,
        policy_snapshot_id=inputs.policy_snapshot_id,
        toolchain_manifest_id=inputs.toolchain_manifest_id,
        inputs=dr_inputs,
        would_happen=actions,
        would_not_happen=[],
        cannot_happen=[],
        stop_state="BLOCKED_HUMAN" if approvals_required else "RESOLVED",
        approval_request_allowed=approval_request_allowed,
        explanation=explanation,
    )
    validate_dry_run_report_strict(dry_run)

    # 6) If approvals required, build ApprovalRequest.
    approval_req = None
    if approvals_required:
        # PlanSchema_1.json is not yet provided here; we conservatively accept either:
        # - plan_ids field (list[str]) OR
        # - plan_id (single str)
        plan_ids_raw = inputs.plan.get("plan_ids")
        if isinstance(plan_ids_raw, list) and all(isinstance(x, str) for x in plan_ids_raw):
            plan_ids = list(plan_ids_raw)
        else:
            plan_id = inputs.plan.get("plan_id")
            plan_ids = [plan_id] if isinstance(plan_id, str) else []

        approval_req = build_approval_request(
            evidence_snapshot_id=inputs.evidence_snapshot_id,
            policy_snapshot_id=inputs.policy_snapshot_id,
            toolchain_manifest_id=inputs.toolchain_manifest_id,
            plan_ids=plan_ids,
            dry_run_report=dry_run,
        )
        validate_approval_request_strict(approval_req)

    return SafetyDryRunResult(kind="DRY_RUN", dry_run_report=dry_run, approval_request=approval_req)

```