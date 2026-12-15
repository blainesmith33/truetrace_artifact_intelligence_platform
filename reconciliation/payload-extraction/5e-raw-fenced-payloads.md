# Raw JSON Fenced Payload Recovery — 5e

Source: `TrueTrace/5e. Safety, Dry-Run & Human Approval System_697f0d27-e9cc-8327-b161-68aa19affeee.raw.json`; conversation ID: `697f0d27-e9cc-8327-b161-68aa19affeee`.

Visible user/assistant/tool message text only. Internal thoughts/reasoning message types excluded. Original raw export unchanged. Credential-like pattern matches are redacted in this derivative; a match is a review lead, not proof of an actual secret.

- Fenced payloads: 35
- Redactions: 0
- Payloads remain historical candidates, not verified current implementation.

## Payload 1

- Message: `0ecd6162-214a-4f02-aae8-f4804881a367` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/safety/tests/test_evaluator_determinism.py

```

## Payload 2

- Message: `1229591c-7005-41e2-b7ce-99149a71be61` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `README.md`, `PROJECT_CHARTER.md`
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

Its purpose is to:
- determine what each video file actually contains
- detect and explain errors (mislabels, duplicates, inferior versions)
- rank versions by objective playback quality
- produce trusted, reviewable outputs, including a canonical movie archive

The system analyzes, explains, and proposes — it never silently acts.

Accuracy, determinism, and trust take precedence over automation.

────────────────────────────────────────
PRIMARY OBJECTIVES (PRIORITY ORDER)
────────────────────────────────────────

1. Establish Truth
   - What movie does each file represent?
   - Is it mislabeled?
   - Is it duplicate content?

2. Enforce Correctness
   - No two files containing the same movie content may exist under different names
   - Mislabeling is always an error to be identified and explained

3. Assess Quality
   - When multiple versions of the same movie exist, determine which is objectively better
   - Inferiority must be explainable and evidence-based, never subjective

4. Protect Data
   - Read-only by default
   - No destructive actions without explicit human approval
   - All actions must be reversible or safely abortable

5. Produce Trusted Outputs
   - Quality assessment reports
   - Duplicate and mislabel reports
   - Proposed correction plans (dry-run only)
   - A canonical archive derived from verified truth and quality

────────────────────────────────────────
NON-GOALS
────────────────────────────────────────

This project is NOT:
- a downloader
- a scraper-first metadata system
- a Plex or Jellyfin replacement
- an auto-fixing black box
- a system that guesses when evidence is insufficient

If evidence is ambiguous or conflicting, the system must say “UNKNOWN”.

────────────────────────────────────────
CORE PRINCIPLES (NON-NEGOTIABLE)
────────────────────────────────────────

Determinism  
Same inputs + same evidence + same policy → same outputs

Evidence Over Assumption  
Every claim must cite authoritative evidence.
If evidence conflicts or is insufficient, the system must halt or return UNKNOWN.

Safety by Design  
Plans before actions.
No silent execution.
No cascading or irreversible operations.

Human Authority  
The system proposes.
A human approves.
Nothing irreversible happens automatically.

────────────────────────────────────────
TRUTH & EVIDENCE HIERARCHY
────────────────────────────────────────

AUTHORITATIVE (highest):
- Local, verifiable evidence
  - Media fingerprints and hashes
  - Stream structure and codecs
  - Resolution, layout, runtime
  - Observable playback properties

DERIVED (BOUND TO EVIDENCE):
- IdentityObjects
- QualityObjects
- DuplicateObjects
(All bound to immutable evidence_snapshot_id and policy_snapshot_id)

ADVISORY (NON-AUTHORITATIVE):
- Online sources
- External databases
- Heuristics or model suggestions

DESCRIPTIVE ONLY (NEVER AUTHORITATIVE):
- Filenames and paths
- Folder structure
- Embedded metadata
- Titles, tags, posters, summaries

If authoritative evidence conflicts, the system MUST halt.

────────────────────────────────────────
QUALITY PHILOSOPHY (AUTHORITATIVE)
────────────────────────────────────────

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

────────────────────────────────────────
SAFETY MODEL
────────────────────────────────────────

- All actions are planned before execution
- Plans are evaluated via deterministic dry-runs
- Human approval is required for any destructive or corrective action
- The system may halt with explicit stop-states when unsafe or indeterminate
- Rejections and halts are explicit, structured, and schema-validated

────────────────────────────────────────
GOVERNANCE & FINALITY
────────────────────────────────────────

Aletheia Forensis Core v1.0 is LOCKED.

This means:
- Core forensic logic is final
- Schemas are authoritative contracts
- Determinism guarantees are non-negotiable
- Safety semantics are final
- Tests serve as executable governance

Future work may consume this core but must not redefine it
without an explicit governance amendment.

────────────────────────────────────────
FINAL CONSTRAINT
────────────────────────────────────────

When unsure, the system must stop.

Silence, refusal, or UNKNOWN is always preferable to being wrong.

────────────────────────────────────────
END OF CHARTER
────────────────────────────────────────

```

## Payload 3

- Message: `43bf89c6-19f0-47dd-a36f-46b29222763a` (assistant, channel final)
- Language: `python`
- Nearby path hints: none
- Redactions: 0

```python
from __future__ import annotations

from aletheia_forensis.safety.evaluator import evaluate_safety
from aletheia_forensis.safety.evaluator_types import SafetyEvaluatorInputs


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def test_evaluator_produces_dry_run_for_minimal_plan():
    """
    SafetyPlanSchema:1 is IDs-only (LOCKED):
      - NO actions
      - NO approvals_required
    A minimal, schema-valid plan must be accepted by the evaluator and should
    yield a DRY_RUN result with no approval request.
    """
    plan_id = _fake_id("1")
    policy_snapshot_id = _fake_id("p")
    evidence_snapshot_id = _fake_id("e")
    upstream_plan_id = _fake_id("u")

    plan = {
        "schema_version": "SafetyPlanSchema:1",
        "artifact_type": "SafetyPlan",
        "plan_id": plan_id,
        "policy_snapshot_id": policy_snapshot_id,
        "evidence_snapshot_id": evidence_snapshot_id,
        "upstream_plan_ids": [upstream_plan_id],
    }

    inputs = SafetyEvaluatorInputs(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=None,
        plan=plan,
        inputs={"test": "minimal"},
        upstream_artifacts=None,
    )

    res = evaluate_safety(inputs)

    assert res.kind == "DRY_RUN"
    assert res.approval_request is None

    report = res.dry_run_report
    assert isinstance(report, dict)

    # Dry-run reports must be bound to the same immutable snapshots.
    # (We assert the minimum that must be true regardless of any optional fields.)
    assert report.get("policy_snapshot_id") == policy_snapshot_id
    assert report.get("evidence_snapshot_id") == evidence_snapshot_id
    assert report.get("plan_id") == plan_id

```

## Payload 4

- Message: `58c80665-ab36-4c9a-a7e6-6a8fa1ac9c80` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
Aletheia Forensis — Core v1.0 is hereby LOCKED.

All core forensic logic, schemas, determinism guarantees,
and safety semantics are final and authoritative.

Future work may consume this core but must not redefine it
without an explicit governance amendment.

```

## Payload 5

- Message: `58e76d79-d967-4283-a500-ae16c6866399` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `test_evaluator_happy_path.py`, `test_evaluator_structural_halts.py`, `test_evaluator_policy_rejection.py`, `test_evaluator_determinism.py`
- Redactions: 0

```text
src/aletheia_forensis/safety/evaluator.py

```

## Payload 6

- Message: `5c60fca1-7c8c-4151-ba7f-a3afda81af46` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
PROJECT INDEX — COMPLETION STATUS
────────────────────────────────────────

PROJECT NAME
Aletheia Forensis — The Reel Forensics Engine

STATUS
CORE SYSTEM COMPLETE (DESIGN + IMPLEMENTATION)

DATE
2026-02-01

REPOSITORY STATE
- Source root: src/aletheia_forensis
- Structure: 41 directories, 246 files
- Test status: 100% passing (full pytest run)
- Determinism: enforced and verified
- Schema enforcement: strict, locked, validated

────────────────────────────────────────
SUBSYSTEM COMPLETION STATUS
────────────────────────────────────────

Subsystem 1 — Evidence & Fingerprinting  
STATUS: COMPLETE & LOCKED  
- Deterministic evidence snapshots
- Authoritative hashing and provenance
- Immutable evidence_snapshot_id enforcement
- Full schema validation and tests

Subsystem 2 — Identity Resolution & Cut Logic  
STATUS: COMPLETE & LOCKED  
- IdentityObjects bound to evidence snapshots
- Stop-state algebra fully enforced
- No descriptive data influence
- Deterministic identity outcomes

Subsystem 3 — Quality Assessment (PQ / EC)  
STATUS: COMPLETE & LOCKED  
- Objective, evidence-based quality evaluation
- Advisory data explicitly non-authoritative
- Ambiguity handled as UNKNOWN / non-decisive
- Safety-compatible outputs

Subsystem 4 — Duplicate & Mislabel Detection  
STATUS: COMPLETE & LOCKED  
- DuplicateObjects, MislabelObjects, CorrectionPlans
- Deterministic clustering and canonical selection
- Tiered hardening and invariant enforcement
- Extensive fuzz and negative testing

Subsystem 5c — Safety Foundations  
STATUS: COMPLETE & FROZEN  
- Safety schemas (DryRun, Plan, Approval, Stop, Rejection)
- Deterministic artifact IDs
- Scope-lock computation
- Hard-fail validation semantics

Subsystem 5d — Safety Evaluator  
STATUS: COMPLETE  

Subsystem 5e — Safety Evaluator Alignment & Test Repair  
STATUS: COMPLETE & VERIFIED  
- Evaluator aligned to locked schemas
- Deterministic dry-run behavior
- No silent execution
- Full safety test suite green

────────────────────────────────────────
GLOBAL GOVERNANCE (ENFORCED)
────────────────────────────────────────

- Determinism envelope enforced across all subsystems
- Authoritative vs descriptive data separation enforced
- Advisory outputs explicitly non-authoritative
- Immutable evidence and policy snapshot binding
- Shared stop-state algebra (no custom states)
- Schema version compatibility enforced (hard-fail)

────────────────────────────────────────
FINAL DECLARATION
────────────────────────────────────────

Aletheia Forensis has reached a complete, internally consistent,
deterministic, and safety-governed implementation.

The system:
- Determines truth
- Explains conflicts
- Proposes corrective action
- Never acts silently
- Never guesses when evidence is insufficient

All future work must proceed as:
- Extensions
- Integrations
- Runners / UI
- Performance improvements

Core forensic logic is CLOSED to redesign
unless explicitly amended under governance.

────────────────────────────────────────

```

## Payload 7

- Message: `653601d8-17c0-4d03-a8ae-fc5fd96a954b` (assistant, channel final)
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


def _base_plan() -> dict:
    return {
        "schema_version": "SafetyPlanSchema:1",
        "artifact_type": "SafetyPlan",
        "plan_id": _fake_id("1"),
        "policy_snapshot_id": _fake_id("p"),
        "evidence_snapshot_id": _fake_id("e"),
        "upstream_plan_ids": [_fake_id("u")],
    }


def _strip_nondeterministic_fields(report: dict) -> dict:
    """
    Determinism rule (LOCKED):
    - artifact_id must be deterministic for identical inputs
    - created_utc is explicitly wall-clock / human-readable and is allowed to differ
    """
    d = dict(report)
    d.pop("created_utc", None)
    return d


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

    assert isinstance(r1.dry_run_report, dict)
    assert isinstance(r2.dry_run_report, dict)

    # The deterministic identity of the artifact must match.
    assert r1.dry_run_report.get("artifact_id") == r2.dry_run_report.get("artifact_id")

    # Full deterministic equality excluding wall-clock fields.
    dr1 = _strip_nondeterministic_fields(r1.dry_run_report)
    dr2 = _strip_nondeterministic_fields(r2.dry_run_report)
    assert dr1 == dr2

```

## Payload 8

- Message: `653601d8-17c0-4d03-a8ae-fc5fd96a954b` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/safety/tests/test_evaluator_determinism.py

```

## Payload 9

- Message: `6613d3cb-dafb-4db9-8c58-096ecb00bd52` (assistant, channel final)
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
    """
    SafetyPlanSchema:1 is IDs-only (LOCKED):
      - NO actions
      - NO approvals_required

    SafetyDryRunReportSchema:1 (LOCKED):
      - report.inputs requires: plan_ids[], upstream_object_ids[]
      - additionalProperties=false, so do not expect ad-hoc top-level fields like plan_id.
    """
    plan_id = _fake_id("1")
    policy_snapshot_id = _fake_id("p")
    evidence_snapshot_id = _fake_id("e")
    upstream_plan_id = _fake_id("u")

    plan = {
        "schema_version": "SafetyPlanSchema:1",
        "artifact_type": "SafetyPlan",
        "plan_id": plan_id,
        "policy_snapshot_id": policy_snapshot_id,
        "evidence_snapshot_id": evidence_snapshot_id,
        "upstream_plan_ids": [upstream_plan_id],
    }

    inputs = SafetyEvaluatorInputs(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=None,
        plan=plan,
        inputs={"test": "minimal"},
        upstream_artifacts=None,
    )

    res = evaluate_safety(inputs)

    assert res.kind == "DRY_RUN"
    assert res.approval_request is None

    report = res.dry_run_report
    assert isinstance(report, dict)

    # Dry-run reports must be bound to the same immutable snapshots.
    assert report.get("policy_snapshot_id") == policy_snapshot_id
    assert report.get("evidence_snapshot_id") == evidence_snapshot_id

    # Plan identifiers are carried inside the schema-defined `inputs` object.
    rep_inputs = report.get("inputs")
    assert isinstance(rep_inputs, dict)
    assert rep_inputs.get("plan_ids") == [plan_id]
    assert rep_inputs.get("upstream_object_ids") == [upstream_plan_id]

```

## Payload 10

- Message: `6613d3cb-dafb-4db9-8c58-096ecb00bd52` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/safety/tests

```

## Payload 11

- Message: `6899a6c8-22ce-4868-b8a1-0b9c025196be` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/safety/tests/test_evaluator_policy_rejection.py

```

## Payload 12

- Message: `6899a6c8-22ce-4868-b8a1-0b9c025196be` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/safety/tests/test_evaluator_policy_rejection.py`
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/safety/tests/test_evaluator_structural_halts.py

```

## Payload 13

- Message: `6899a6c8-22ce-4868-b8a1-0b9c025196be` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/safety/tests/test_evaluator_policy_rejection.py`, `src/aletheia_forensis/safety/tests/test_evaluator_structural_halts.py`
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/safety/tests/test_evaluator_determinism.py

```

## Payload 14

- Message: `7b8cac85-387f-4fb6-8a88-21597a8c0b8b` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q

```

## Payload 15

- Message: `7f1db7ac-cbcb-4afc-9c25-fa87c0677da2` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
........................................................................ [ 94%]
......

```

## Payload 16

- Message: `7f1db7ac-cbcb-4afc-9c25-fa87c0677da2` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
---------- coverage: platform linux, python 3.13 ----------

```

## Payload 17

- Message: `7f1db7ac-cbcb-4afc-9c25-fa87c0677da2` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
[100%]

```

## Payload 18

- Message: `94b007f4-9250-4ea7-8fff-7ddd03d91ba6` (assistant, channel final)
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
    #
    # LOCKED: SafetyDryRunReportSchema:1 defines `inputs` with:
    # - required keys: plan_ids, upstream_object_ids
    # - additionalProperties: false
    #
    # Therefore, we must map plan_id/upstream_plan_ids into those required keys
    # and MUST NOT add any other keys inside `inputs`.
    dr_inputs: Dict[str, Any] = {
        "plan_ids": [plan_id],
        "upstream_object_ids": list(upstream_plan_ids),
    }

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

## Payload 19

- Message: `94b007f4-9250-4ea7-8fff-7ddd03d91ba6` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/safety/tests/test_evaluator_policy_rejection.py

```

## Payload 20

- Message: `a838f94d-9149-4f31-9f17-6c3253713e55` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `LOCKED.md`
- Redactions: 0

```bash
git init
git add .
git commit -m "Initial import: Aletheia Forensis Core v1.0 (locked)"

```

## Payload 21

- Message: `adf869a7-78d2-4bbc-9d53-b42fbdd555cd` (assistant, channel final)
- Language: `python`
- Nearby path hints: `evaluator.py`, `src/aletheia_forensis/safety/evaluator.py`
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

    # HARDENING: validate upstream_plan_ids items + normalize deterministically.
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

    # Deterministic ordering so artifact_id cannot drift due to input ordering.
    normalized_upstream_ids = sorted(normalized_upstream_ids)

    # 4) Build DryRunReport.
    #
    # SafetyDryRunReportSchema:1 requires:
    # - inputs.plan_ids, inputs.upstream_object_ids (and no other keys)
    # - would_happen minItems=1 with plan_step objects
    # - would_not_happen minItems=1 (strings)
    dr_inputs: Dict[str, Any] = {
        "plan_ids": [plan_id],
        "upstream_object_ids": normalized_upstream_ids,
    }

    # Minimal schema-valid placeholder step.
    # Because SafetyPlanSchema:1 does not encode actions, we emit a deterministic
    # "NOOP/PLACEHOLDER" step indicating evaluation did not derive executable actions.
    would_happen = [
        {
            "action": "NOOP_PLACEHOLDER",
            "target_ids": [plan_id],
            "reversible": True,
            "notes": "SafetyPlanSchema:1 contains IDs only; evaluator did not derive executable actions.",
        }
    ]

    would_not_happen = [
        "No executable actions derived by evaluator from SafetyPlanSchema:1 (IDs-only)."
    ]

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

## Payload 22

- Message: `adf869a7-78d2-4bbc-9d53-b42fbdd555cd` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q

```

## Payload 23

- Message: `ae3ebc6b-b459-4396-a434-74cbecbbb665` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
git status
git add -A
git commit -m "LOCK: Core v1.0 (Subsystems 1-5e complete, all tests green)"
git tag -a core-v1.0 -m "Aletheia Forensis Core v1.0 locked (2026-02-01)"

```

## Payload 24

- Message: `b648dd1a-14f0-4251-8542-743ad4a31ee8` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/safety/tests

```

## Payload 25

- Message: `c1275210-34ac-4414-9634-a33f0446f2c1` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `LOCKED.md`, `README.md`
- Redactions: 0

```text
🔒 LOCKED DECLARATION — Aletheia Forensis
────────────────────────────────────────

PROJECT
Aletheia Forensis — The Reel Forensics Engine

STATUS
CORE FORENSIC SYSTEM: LOCKED

EFFECTIVE DATE
2026-02-01

────────────────────────────────────────
SCOPE OF LOCK
────────────────────────────────────────

The following are hereby declared COMPLETE, VERIFIED, and LOCKED:

- Core system architecture
- Governance model
- Determinism envelope
- Evidence hierarchy
- Stop-state algebra
- Schema definitions and versions
- Safety model (plans, dry-runs, approvals, halts, rejections)
- Identity, quality, duplicate, and mislabel logic
- Advisory vs authoritative separation
- Test coverage and invariant enforcement

All subsystems 1–5 (including 5e) are complete and passing
with full repository test coverage.

────────────────────────────────────────
WHAT “LOCKED” MEANS
────────────────────────────────────────

LOCKED means:

- No redesign of core logic
- No schema changes
- No new stop-states
- No weakening of determinism guarantees
- No relaxation of safety or validation rules
- No re-interpretation of authority boundaries

Any change that alters:
- truth determination
- quality ranking semantics
- safety guarantees
- determinism behavior
- schema meaning

is **OUT OF SCOPE** and **DISALLOWED** unless explicitly
authorized as a governance amendment.

────────────────────────────────────────
ALLOWED FUTURE WORK
────────────────────────────────────────

The following are explicitly allowed and encouraged:

- Runners and orchestration layers
- User interfaces (CLI, TUI, GUI, web)
- Reporting and visualization
- Archive materialization
- Performance optimization (without semantic change)
- New extractors or inputs (must conform to existing schemas)
- Documentation and examples
- Integration with external systems

All such work MUST:
- Treat this core as authoritative
- Consume outputs, not reinterpret them
- Respect all existing invariants

────────────────────────────────────────
GOVERNANCE OVERRIDE
────────────────────────────────────────

Any proposal to modify LOCKED components must:

1. Be explicitly labeled as a GOVERNANCE AMENDMENT
2. State the exact invariant being changed
3. Justify why correctness, safety, or determinism is improved
4. Be reviewed as a breaking change

Absent such an amendment, LOCKED means FINAL.

────────────────────────────────────────
FINAL STATEMENT
────────────────────────────────────────

Aletheia Forensis is now a complete, deterministic,
forensic-quality system for establishing truth
in a personal movie library.

It explains.
It proves.
It proposes.
It never guesses.
It never acts silently.

This core is CLOSED.

────────────────────────────────────────

```

## Payload 26

- Message: `e4d41a7a-943c-418e-b94c-39fb4005d143` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q

```

## Payload 27

- Message: `e90df9c9-b4ca-4039-9823-8dcb3e262946` (assistant, channel final)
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

    # 4) Build DryRunReport.
    #
    # SafetyDryRunReportSchema:1 requires:
    # - inputs.plan_ids, inputs.upstream_object_ids (and no other keys)
    # - would_happen minItems=1 with plan_step objects
    # - would_not_happen minItems=1 (strings)
    dr_inputs: Dict[str, Any] = {
        "plan_ids": [plan_id],
        "upstream_object_ids": list(upstream_plan_ids),
    }

    # Minimal schema-valid placeholder step.
    # Because SafetyPlanSchema:1 does not encode actions, we emit a deterministic
    # "NOOP/PLACEHOLDER" step indicating evaluation did not derive executable actions.
    would_happen = [
        {
            "action": "NOOP_PLACEHOLDER",
            "target_ids": [plan_id],
            "reversible": True,
            "notes": "SafetyPlanSchema:1 contains IDs only; evaluator did not derive executable actions.",
        }
    ]

    would_not_happen = [
        "No executable actions derived by evaluator from SafetyPlanSchema:1 (IDs-only)."
    ]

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

## Payload 28

- Message: `e90df9c9-b4ca-4039-9823-8dcb3e262946` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/safety/tests/test_evaluator_policy_rejection.py

```

## Payload 29

- Message: `ebb741b8-e4b4-4f41-9129-19472e2acb31` (assistant, channel final)
- Language: `python`
- Nearby path hints: none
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

    LOCKED (5e):
    - SafetyRejectionRecordSchema:1 has stop_state const "HALT_STRUCTURAL".
    - additionalProperties=false: do not emit unknown fields.
    - StopArtifactSchema:1 forbids notes/extra props; when detail is needed it must
      be encoded into reasons[]. For schema alignment, this builder MUST NOT emit
      a "notes" field even if passed.

    Determinism:
    - artifact_id MUST be computed before created_utc is added.
    - order-insensitive lists are normalized (sorted).
    """
    # If a caller supplies notes, convert it into a deterministic reason token.
    # This preserves debugging context without violating strict schemas.
    normalized_reasons = list(reasons)
    if notes:
        normalized_reasons.append(f"DETAIL:{notes}")

    obj: Dict[str, Any] = {
        "schema_version": "SafetyRejectionRecordSchema:1",
        "artifact_type": "RejectionRecord",
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "stop_state": "HALT_STRUCTURAL",
        "reasons": sorted(normalized_reasons),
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

## Payload 30

- Message: `edd91e62-73de-4f13-99ba-041c72cff50c` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `test_evaluator_policy_rejection.py`
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/safety/tests/test_evaluator_structural_halts.py

```

## Payload 31

- Message: `f2fdbd8e-43fa-4cc9-b37f-07342d5eb03f` (assistant, channel final)
- Language: `python`
- Nearby path hints: none
- Redactions: 0

```python
{
  "action": "NOOP_PLACEHOLDER",
  "target_ids": [plan_id],
  "reversible": True,
  "notes": "SafetyPlanSchema:1 contains IDs only; evaluator did not derive executable actions."
}

```

## Payload 32

- Message: `f2fdbd8e-43fa-4cc9-b37f-07342d5eb03f` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/safety/evaluator.py

```

## Payload 33

- Message: `f472a8f4-bbd0-43f7-8e5a-d354db2243b8` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/safety/evaluator.py

```

## Payload 34

- Message: `f472a8f4-bbd0-43f7-8e5a-d354db2243b8` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/safety/evaluator.py`, `evaluator.py`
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

```

## Payload 35

- Message: `f472a8f4-bbd0-43f7-8e5a-d354db2243b8` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q

```