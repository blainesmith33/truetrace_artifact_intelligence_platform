# Raw JSON Fenced Payload Recovery — 5c

Source: `TrueTrace/5c. Safety, Dry-Run & Human Approval System_697ef601-3e14-8330-baf9-4243d6940454.raw.json`; conversation ID: `697ef601-3e14-8330-baf9-4243d6940454`.

Visible user/assistant/tool message text only. Internal thoughts/reasoning message types excluded. Original raw export unchanged. Credential-like pattern matches are redacted in this derivative; a match is a review lead, not proof of an actual secret.

- Fenced payloads: 75
- Redactions: 0
- Payloads remain historical candidates, not verified current implementation.

## Payload 1

- Message: `39ab14e1-0cd9-4e3c-9d2c-d6de2859cbc0` (assistant, channel final)
- Language: `python`
- Nearby path hints: `scope_lock.py`, `src/aletheia_forensis/safety/__init__.py`
- Redactions: 0

```python
from aletheia_forensis.safety.scope_lock import ...

```

## Payload 2

- Message: `39ab14e1-0cd9-4e3c-9d2c-d6de2859cbc0` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/safety/__init__.py`
- Redactions: 0

```python
from __future__ import annotations

# Public safety subsystem surface

from .validate import SafetySchemaError, validate_safety_artifact
from .build import (
    build_dry_run_report,
    build_approval_request,
    build_approval_record,
    build_stop_artifact,
)
from .rejection import build_rejection_record
from .scope_lock import (
    compute_actions_digest,
    compute_non_actions_digest,
)

__all__ = [
    "SafetySchemaError",
    "validate_safety_artifact",
    "build_dry_run_report",
    "build_approval_request",
    "build_approval_record",
    "build_stop_artifact",
    "build_rejection_record",
    "compute_actions_digest",
    "compute_non_actions_digest",
]

```

## Payload 3

- Message: `39ab14e1-0cd9-4e3c-9d2c-d6de2859cbc0` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q src/aletheia_forensis/safety/tests

```

## Payload 4

- Message: `39ab14e1-0cd9-4e3c-9d2c-d6de2859cbc0` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
.

```

## Payload 5

- Message: `469760be-fb7c-4e25-9797-4b5e8a082634` (assistant, channel final)
- Language: `json`
- Nearby path hints: `src/aletheia_forensis/safety/schemas/PlanSchema_1.json`
- Redactions: 0

```json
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

```

## Payload 6

- Message: `469760be-fb7c-4e25-9797-4b5e8a082634` (assistant, channel final)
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

## Payload 7

- Message: `469760be-fb7c-4e25-9797-4b5e8a082634` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/safety/tests/test_approval_validation.py`
- Redactions: 0

```python
import pytest

from aletheia_forensis.safety.validate import SafetySchemaError, validate_safety_artifact


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def test_approval_request_valid_minimal():
    obj = {
        "schema_version": "SafetyApprovalRequestSchema:1",
        "artifact_type": "ApprovalRequest",
        "artifact_id": _fake_id("a"),
        "created_utc": "2026-01-31T00:00:00Z",
        "evidence_snapshot_id": _fake_id("e"),
        "policy_snapshot_id": _fake_id("p"),
        "plan_ids": [_fake_id("c")],
        "dry_run_report_id": _fake_id("d"),
        "stop_state": "BLOCKED_HUMAN",
        "scope_lock": {
            "actions_digest": _fake_id("x"),
            "non_actions_digest": _fake_id("y"),
        },
    }
    validate_safety_artifact(obj)


def test_approval_request_wrong_stop_state_hard_fails():
    obj = {
        "schema_version": "SafetyApprovalRequestSchema:1",
        "artifact_type": "ApprovalRequest",
        "artifact_id": _fake_id("a"),
        "created_utc": "2026-01-31T00:00:00Z",
        "evidence_snapshot_id": _fake_id("e"),
        "policy_snapshot_id": _fake_id("p"),
        "plan_ids": [_fake_id("c")],
        "dry_run_report_id": _fake_id("d"),
        "stop_state": "UNKNOWN",
        "scope_lock": {
            "actions_digest": _fake_id("x"),
            "non_actions_digest": _fake_id("y"),
        },
    }
    with pytest.raises(SafetySchemaError):
        validate_safety_artifact(obj)


def test_approval_record_valid_minimal():
    obj = {
        "schema_version": "SafetyApprovalRecordSchema:1",
        "artifact_type": "ApprovalRecord",
        "artifact_id": _fake_id("r"),
        "created_utc": "2026-01-31T00:00:00Z",
        "evidence_snapshot_id": _fake_id("e"),
        "policy_snapshot_id": _fake_id("p"),
        "approval_request_id": _fake_id("a"),
        "plan_ids": [_fake_id("c")],
        "decision": "DENIED",
        "human_identity": "blAine",
        "stop_state": "RESOLVED",
    }
    validate_safety_artifact(obj)

```

## Payload 8

- Message: `469760be-fb7c-4e25-9797-4b5e8a082634` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/safety/tests/test_plan_validation.py`
- Redactions: 0

```python
import pytest

from aletheia_forensis.safety.validate import SafetySchemaError, validate_safety_artifact


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def test_plan_valid_minimal():
    obj = {
        "schema_version": "SafetyPlanSchema:1",
        "artifact_type": "SafetyPlan",
        "plan_id": _fake_id("p"),
        "evidence_snapshot_id": _fake_id("e"),
        "policy_snapshot_id": _fake_id("s"),
        "upstream_plan_ids": [_fake_id("u")],
    }
    validate_safety_artifact(obj)


def test_plan_missing_upstream_hard_fails():
    obj = {
        "schema_version": "SafetyPlanSchema:1",
        "artifact_type": "SafetyPlan",
        "plan_id": _fake_id("p"),
        "evidence_snapshot_id": _fake_id("e"),
        "policy_snapshot_id": _fake_id("s"),
        "upstream_plan_ids": [],
    }
    with pytest.raises(SafetySchemaError):
        validate_safety_artifact(obj)

```

## Payload 9

- Message: `469760be-fb7c-4e25-9797-4b5e8a082634` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/safety/tests/test_rejection_record.py`
- Redactions: 0

```python
import pytest

from aletheia_forensis.safety.validate import SafetySchemaError, validate_safety_artifact


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def test_rejection_record_valid_minimal():
    obj = {
        "schema_version": "SafetyRejectionRecordSchema:1",
        "artifact_type": "RejectionRecord",
        "artifact_id": _fake_id("r"),
        "created_utc": "2026-01-31T00:00:00Z",
        "evidence_snapshot_id": _fake_id("e"),
        "policy_snapshot_id": _fake_id("p"),
        "stop_state": "HALT_STRUCTURAL",
        "reasons": ["policy violation"],
        "blocking_object_ids": [],
    }
    validate_safety_artifact(obj)


def test_rejection_record_wrong_stop_state_hard_fails():
    obj = {
        "schema_version": "SafetyRejectionRecordSchema:1",
        "artifact_type": "RejectionRecord",
        "artifact_id": _fake_id("r"),
        "created_utc": "2026-01-31T00:00:00Z",
        "evidence_snapshot_id": _fake_id("e"),
        "policy_snapshot_id": _fake_id("p"),
        "stop_state": "UNKNOWN",
        "reasons": ["nope"],
        "blocking_object_ids": [],
    }
    with pytest.raises(SafetySchemaError):
        validate_safety_artifact(obj)

```

## Payload 10

- Message: `469760be-fb7c-4e25-9797-4b5e8a082634` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q src/aletheia_forensis/safety/tests

```

## Payload 11

- Message: `469760be-fb7c-4e25-9797-4b5e8a082634` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q

```

## Payload 12

- Message: `47ce1e09-2127-46bc-b291-f6767244dc64` (assistant, channel final)
- Language: `python`
- Nearby path hints: `test_build_min.py`, `src/aletheia_forensis/safety/tests/test_build_min.py`
- Redactions: 0

```python
from aletheia_forensis.safety.build import (
    build_dry_run_report,
    build_approval_request,
    build_approval_record,
    build_stop_artifact,
)


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def test_build_dry_run_report_min():
    r = build_dry_run_report(
        evidence_snapshot_id=_fake_id("e"),
        policy_snapshot_id=_fake_id("p"),
        inputs={
            "plan_ids": [_fake_id("c")],
            "upstream_object_ids": [_fake_id("i")],
        },
        would_happen=[
            {"action": "rename", "target_ids": [_fake_id("f")], "reversible": True}
        ],
        would_not_happen=["no delete"],
        cannot_happen=[],
        stop_state="BLOCKED_HUMAN",
        approval_request_allowed=True,
    )
    assert r["artifact_id"].startswith("blake3:")


def test_build_approval_request_min():
    dry = build_dry_run_report(
        evidence_snapshot_id=_fake_id("e"),
        policy_snapshot_id=_fake_id("p"),
        inputs={
            "plan_ids": [_fake_id("c")],
            "upstream_object_ids": [_fake_id("i")],
        },
        would_happen=[
            {"action": "rename", "target_ids": [_fake_id("f")], "reversible": True}
        ],
        would_not_happen=["no delete"],
        cannot_happen=[],
        stop_state="BLOCKED_HUMAN",
        approval_request_allowed=True,
    )

    r = build_approval_request(
        evidence_snapshot_id=_fake_id("e"),
        policy_snapshot_id=_fake_id("p"),
        plan_ids=[_fake_id("c")],
        dry_run_report=dry,
    )

    assert r["stop_state"] == "BLOCKED_HUMAN"
    assert "scope_lock" in r
    assert "actions_digest" in r["scope_lock"]
    assert "non_actions_digest" in r["scope_lock"]


def test_build_approval_record_min():
    r = build_approval_record(
        evidence_snapshot_id=_fake_id("e"),
        policy_snapshot_id=_fake_id("p"),
        approval_request_id=_fake_id("a"),
        plan_ids=[_fake_id("c")],
        decision="APPROVED",
        human_identity="blAine",
        stop_state="RESOLVED",
    )
    assert r["decision"] == "APPROVED"


def test_build_stop_artifact_min():
    r = build_stop_artifact(
        evidence_snapshot_id=_fake_id("e"),
        policy_snapshot_id=_fake_id("p"),
        stop_state="HALT_STRUCTURAL",
        reasons=["schema failure"],
        blocking_object_ids=[],
    )
    assert r["stop_state"] == "HALT_STRUCTURAL"

```

## Payload 13

- Message: `47ce1e09-2127-46bc-b291-f6767244dc64` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q src/aletheia_forensis/safety/tests

```

## Payload 14

- Message: `49f1c60e-f0b4-47de-aae6-67bb59cd1c1d` (assistant, channel final)
- Language: `json`
- Nearby path hints: `PlanSchema_1.json`, `RejectionRecordSchema_1.json`, `validate.py`, `src/aletheia_forensis/safety/schemas/PlanSchema_1.json`
- Redactions: 0

```json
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

```

## Payload 15

- Message: `49f1c60e-f0b4-47de-aae6-67bb59cd1c1d` (assistant, channel final)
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

## Payload 16

- Message: `49f1c60e-f0b4-47de-aae6-67bb59cd1c1d` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/safety/validate.py`
- Redactions: 0

```python
from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict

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


def validate_safety_artifact(obj: Dict[str, Any]) -> None:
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

    schema = _load_schema(sv)
    try:
        jsonschema.validate(instance=obj, schema=schema)
    except jsonschema.ValidationError as e:
        raise SafetySchemaError(f"schema validation failed for {sv}: {e.message}") from e

```

## Payload 17

- Message: `49f1c60e-f0b4-47de-aae6-67bb59cd1c1d` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q src/aletheia_forensis/safety/tests

```

## Payload 18

- Message: `50d5d8f5-f2ac-49ab-9e6a-36f743c4822b` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
PROJECT CHARTER (AUTHORITATIVE)

[PASTE THE FULL Aletheia Forensis PROJECT CHARTER HERE — VERBATIM]

────────────────────────────────────────
SUBSYSTEM CONTEXT
────────────────────────────────────────

We are implementing:

Subsystem 5d — Safety Evaluator & Orchestration Layer

This chat follows Subsystem 5c, which is DESIGN + FOUNDATION COMPLETE and LOCKED.

What is already DONE and MUST NOT be re-litigated:

- Safety schemas (DryRunReport, ApprovalRequest, ApprovalRecord, StopArtifact, RejectionRecord, SafetyPlan)
- Safety validator with hard-fail semantics
- Deterministic safety artifact IDs
- Safety builders with enforced scope-lock computation
- Scope-lock digest semantics
- Safety rejection helper
- Full test coverage for schemas, builders, and determinism

All tests for Subsystem 5c are green.

────────────────────────────────────────
IMPLEMENTATION RULES (NON-NEGOTIABLE)
────────────────────────────────────────

- This is a CODE IMPLEMENTATION chat.
- No conceptual redesign unless explicitly requested.
- No patch / diff blocks.
- Full-file replacements ONLY.
- If a file needs to change, the user will provide the full current file and expects a full replacement.
- Determinism is mandatory.
- Advisory data is non-authoritative.
- When unsure, STOP.

────────────────────────────────────────
SCOPE OF THIS CHAT
────────────────────────────────────────

Implement the Safety Evaluator that:

- Consumes upstream authoritative artifacts
- Produces:
  - DryRunReport (+ ApprovalRequest), OR
  - StopArtifact, OR
  - RejectionRecord
- Enforces policy and structural safety
- Never executes actions
- Never mutates data

Execution, runners, UI, and automation are OUT OF SCOPE.

```

## Payload 19

- Message: `5c599d20-2207-46f8-a022-e2fcb4a786f1` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/safety/validate.py`, `src/aletheia_forensis/safety/rejection.py`
- Redactions: 0

```bash
cat > src/aletheia_forensis/safety/validate.py <<'EOF'
from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict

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
    "SafetyDryRunReportSchema:1": _SchemaRef("SafetyDryRunReportSchema:1", "DryRunReportSchema_1.json"),
    "SafetyApprovalRequestSchema:1": _SchemaRef("SafetyApprovalRequestSchema:1", "ApprovalRequestSchema_1.json"),
    "SafetyApprovalRecordSchema:1": _SchemaRef("SafetyApprovalRecordSchema:1", "ApprovalRecordSchema_1.json"),
    "SafetyStopArtifactSchema:1": _SchemaRef("SafetyStopArtifactSchema:1", "StopArtifactSchema_1.json"),
    "SafetyRejectionRecordSchema:1": _SchemaRef("SafetyRejectionRecordSchema:1", "RejectionRecordSchema_1.json"),
    # Optional / placeholder. Keep only if you want a safety-owned plan wrapper.
    "SafetyPlanSchema:1": _SchemaRef("SafetyPlanSchema:1", "PlanSchema_1.json"),
}


def _load_schema(schema_version: str) -> Dict[str, Any]:
    ref = _SCHEMAS.get(schema_version)
    if ref is None:
        raise SafetySchemaError(f"unsupported schema_version: {schema_version!r}")
    p = _SCHEMA_DIR / ref.filename
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except FileNotFoundError as e:
        raise SafetySchemaError(f"missing schema file for {schema_version}: {p}") from e


def validate_safety_artifact(obj: Dict[str, Any]) -> None:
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

    schema = _load_schema(sv)
    try:
        jsonschema.validate(instance=obj, schema=schema)
    except jsonschema.ValidationError as e:
        raise SafetySchemaError(f"schema validation failed for {sv}: {e.message}") from e
EOF

```

## Payload 20

- Message: `5c599d20-2207-46f8-a022-e2fcb4a786f1` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/safety/rejection.py`, `validate.py`
- Redactions: 0

```bash
cat > src/aletheia_forensis/safety/rejection.py <<'EOF'
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List, Optional


@dataclass(frozen=True)
class RejectionRecord:
    schema_version: str
    artifact_type: str
    artifact_id: str
    created_utc: str
    evidence_snapshot_id: str
    policy_snapshot_id: str
    stop_state: str
    reasons: List[str]
    blocking_object_ids: List[str]
    toolchain_manifest_id: Optional[str] = None
    notes: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        d: Dict[str, Any] = {
            "schema_version": self.schema_version,
            "artifact_type": self.artifact_type,
            "artifact_id": self.artifact_id,
            "created_utc": self.created_utc,
            "evidence_snapshot_id": self.evidence_snapshot_id,
            "policy_snapshot_id": self.policy_snapshot_id,
            "stop_state": self.stop_state,
            "reasons": list(self.reasons),
            "blocking_object_ids": list(self.blocking_object_ids),
        }
        if self.toolchain_manifest_id is not None:
            d["toolchain_manifest_id"] = self.toolchain_manifest_id
        if self.notes is not None:
            d["notes"] = self.notes
        return d
EOF

```

## Payload 21

- Message: `5c599d20-2207-46f8-a022-e2fcb4a786f1` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `DryRunReportSchema_1.json`
- Redactions: 0

```bash
cat > src/aletheia_forensis/safety/schemas/DryRunReportSchema_1.json <<'EOF'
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
EOF

```

## Payload 22

- Message: `5c599d20-2207-46f8-a022-e2fcb4a786f1` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `ApprovalRequestSchema_1.json`
- Redactions: 0

```bash
cat > src/aletheia_forensis/safety/schemas/ApprovalRequestSchema_1.json <<'EOF'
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
EOF

```

## Payload 23

- Message: `5c599d20-2207-46f8-a022-e2fcb4a786f1` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `ApprovalRecordSchema_1.json`
- Redactions: 0

```bash
cat > src/aletheia_forensis/safety/schemas/ApprovalRecordSchema_1.json <<'EOF'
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
EOF

```

## Payload 24

- Message: `5c599d20-2207-46f8-a022-e2fcb4a786f1` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `StopArtifactSchema_1.json`
- Redactions: 0

```bash
cat > src/aletheia_forensis/safety/schemas/StopArtifactSchema_1.json <<'EOF'
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "SafetyStopArtifactSchema:1",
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
    "schema_version": { "const": "SafetyStopArtifactSchema:1" },
    "artifact_type": { "const": "StopArtifact" },
    "artifact_id": { "type": "string", "minLength": 10 },
    "created_utc": { "type": "string", "minLength": 10 },

    "evidence_snapshot_id": { "type": "string", "minLength": 10 },
    "policy_snapshot_id": { "type": "string", "minLength": 10 },
    "toolchain_manifest_id": { "type": "string", "minLength": 10 },

    "stop_state": {
      "type": "string",
      "enum": [
        "UNKNOWN",
        "UNKNOWN_PENDING",
        "CONFLICT",
        "HALT_CONFLICT",
        "HALT_STRUCTURAL"
      ]
    },
    "reasons": {
      "type": "array",
      "items": { "type": "string", "minLength": 1 },
      "minItems": 1
    },
    "blocking_object_ids": {
      "type": "array",
      "items": { "type": "string", "minLength": 10 },
      "minItems": 0
    }
  }
}
EOF

```

## Payload 25

- Message: `5c599d20-2207-46f8-a022-e2fcb4a786f1` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `RejectionRecordSchema_1.json`
- Redactions: 0

```bash
cat > src/aletheia_forensis/safety/schemas/RejectionRecordSchema_1.json <<'EOF'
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
EOF

```

## Payload 26

- Message: `5c599d20-2207-46f8-a022-e2fcb4a786f1` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `PlanSchema_1.json`
- Redactions: 0

```bash
cat > src/aletheia_forensis/safety/schemas/PlanSchema_1.json <<'EOF'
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
    "upstream_plan_ids": {
      "type": "array",
      "items": { "type": "string", "minLength": 10 },
      "minItems": 1
    }
  }
}
EOF

```

## Payload 27

- Message: `5c599d20-2207-46f8-a022-e2fcb4a786f1` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `test_validate.py`
- Redactions: 0

```bash
cat > src/aletheia_forensis/safety/tests/test_validate.py <<'EOF'
import pytest

from aletheia_forensis.safety.validate import SafetySchemaError, validate_safety_artifact


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def test_dry_run_report_valid_minimal():
    obj = {
        "schema_version": "SafetyDryRunReportSchema:1",
        "artifact_type": "DryRunReport",
        "artifact_id": _fake_id("d"),
        "created_utc": "2026-01-31T00:00:00Z",
        "evidence_snapshot_id": _fake_id("e"),
        "policy_snapshot_id": _fake_id("p"),
        "inputs": {
            "plan_ids": [_fake_id("c")],
            "upstream_object_ids": [_fake_id("i"), _fake_id("q")],
        },
        "would_happen": [{"action": "rename", "target_ids": [_fake_id("f")], "reversible": True}],
        "would_not_happen": ["no delete"],
        "cannot_happen": [],
        "stop_state": "BLOCKED_HUMAN",
        "approval_request_allowed": True,
    }
    validate_safety_artifact(obj)


def test_approval_request_forces_blocked_human():
    obj = {
        "schema_version": "SafetyApprovalRequestSchema:1",
        "artifact_type": "ApprovalRequest",
        "artifact_id": _fake_id("a"),
        "created_utc": "2026-01-31T00:00:00Z",
        "evidence_snapshot_id": _fake_id("e"),
        "policy_snapshot_id": _fake_id("p"),
        "plan_ids": [_fake_id("c")],
        "dry_run_report_id": _fake_id("d"),
        "stop_state": "BLOCKED_HUMAN",
        "scope_lock": {"actions_digest": _fake_id("x"), "non_actions_digest": _fake_id("y")},
    }
    validate_safety_artifact(obj)


def test_approval_record_valid_minimal_resolved():
    obj = {
        "schema_version": "SafetyApprovalRecordSchema:1",
        "artifact_type": "ApprovalRecord",
        "artifact_id": _fake_id("r"),
        "created_utc": "2026-01-31T00:00:00Z",
        "evidence_snapshot_id": _fake_id("e"),
        "policy_snapshot_id": _fake_id("p"),
        "approval_request_id": _fake_id("a"),
        "plan_ids": [_fake_id("c")],
        "decision": "APPROVED",
        "human_identity": "blAine",
        "stop_state": "RESOLVED",
    }
    validate_safety_artifact(obj)


def test_stop_artifact_valid_minimal():
    obj = {
        "schema_version": "SafetyStopArtifactSchema:1",
        "artifact_type": "StopArtifact",
        "artifact_id": _fake_id("s"),
        "created_utc": "2026-01-31T00:00:00Z",
        "evidence_snapshot_id": _fake_id("e"),
        "policy_snapshot_id": _fake_id("p"),
        "stop_state": "HALT_STRUCTURAL",
        "reasons": ["schema mismatch"],
        "blocking_object_ids": [],
    }
    validate_safety_artifact(obj)


def test_unsupported_schema_version_hard_fails():
    with pytest.raises(SafetySchemaError):
        validate_safety_artifact({"schema_version": "SafetyDryRunReportSchema:999"})


def test_missing_schema_version_hard_fails():
    with pytest.raises(SafetySchemaError):
        validate_safety_artifact({"artifact_type": "DryRunReport"})


def test_invalid_stop_state_hard_fails():
    obj = {
        "schema_version": "SafetyStopArtifactSchema:1",
        "artifact_type": "StopArtifact",
        "artifact_id": _fake_id("s"),
        "created_utc": "2026-01-31T00:00:00Z",
        "evidence_snapshot_id": _fake_id("e"),
        "policy_snapshot_id": _fake_id("p"),
        "stop_state": "NOT_A_STATE",
        "reasons": ["nope"],
        "blocking_object_ids": [],
    }
    with pytest.raises(SafetySchemaError):
        validate_safety_artifact(obj)
EOF

```

## Payload 28

- Message: `5c599d20-2207-46f8-a022-e2fcb4a786f1` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q src/aletheia_forensis/safety/tests/test_validate.py

```

## Payload 29

- Message: `5c599d20-2207-46f8-a022-e2fcb4a786f1` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/safety/tests/test_validate.py`
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q

```

## Payload 30

- Message: `5d00f429-eb6e-4177-9da8-8a9451a1a592` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/safety/scope_lock.py`, `lock.py`, `scope-lock.py`, `scopelock.py`, `scope_lock.py`
- Redactions: 0

```python
from __future__ import annotations

from typing import Any, Dict, List

from aletheia_forensis.core.hashing import blake3_hash
from aletheia_forensis.util.canonical_json import canonical_json_bytes


def compute_actions_digest(*, plan_ids: List[str], dry_run_report: Dict[str, Any]) -> str:
    """
    Digest of everything the approval WOULD authorize.

    Includes:
    - sorted plan_ids
    - DryRunReport.would_happen
    - DryRunReport.cannot_happen
    """
    payload = {
        "plan_ids": sorted(plan_ids),
        "would_happen": dry_run_report.get("would_happen", []),
        "cannot_happen": dry_run_report.get("cannot_happen", []),
    }
    return "blake3:" + blake3_hash(canonical_json_bytes(payload))


def compute_non_actions_digest(*, dry_run_report: Dict[str, Any]) -> str:
    """
    Digest of everything the approval explicitly does NOT authorize.

    Includes:
    - DryRunReport.would_not_happen
    """
    payload = {"would_not_happen": dry_run_report.get("would_not_happen", [])}
    return "blake3:" + blake3_hash(canonical_json_bytes(payload))

```

## Payload 31

- Message: `5d00f429-eb6e-4177-9da8-8a9451a1a592` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q src/aletheia_forensis/safety/tests

```

## Payload 32

- Message: `5d00f429-eb6e-4177-9da8-8a9451a1a592` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
ls -la src/aletheia_forensis/safety

```

## Payload 33

- Message: `6151e6aa-4c6a-4ec7-8a10-ab5832b27a65` (assistant, channel final)
- Language: `python`
- Nearby path hints: `validate.py`
- Redactions: 0

```python
cat > src/aletheia_forensis/safety/validate.py <<'EOF'

```

## Payload 34

- Message: `6151e6aa-4c6a-4ec7-8a10-ab5832b27a65` (assistant, channel final)
- Language: `python`
- Nearby path hints: `validate.py`, `src/aletheia_forensis/safety/validate.py`
- Redactions: 0

```python
from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict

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
    # Optional wrapper; safe to keep even if unused.
    "SafetyPlanSchema:1": _SchemaRef("SafetyPlanSchema:1", "PlanSchema_1.json"),
}


def _load_schema(schema_version: str) -> Dict[str, Any]:
    ref = _SCHEMAS.get(schema_version)
    if ref is None:
        raise SafetySchemaError(f"unsupported schema_version: {schema_version!r}")

    p = _SCHEMA_DIR / ref.filename
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except FileNotFoundError as e:
        raise SafetySchemaError(f"missing schema file for {schema_version}: {p}") from e


def validate_safety_artifact(obj: Dict[str, Any]) -> None:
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

    schema = _load_schema(sv)
    try:
        jsonschema.validate(instance=obj, schema=schema)
    except jsonschema.ValidationError as e:
        raise SafetySchemaError(f"schema validation failed for {sv}: {e.message}") from e

```

## Payload 35

- Message: `6151e6aa-4c6a-4ec7-8a10-ab5832b27a65` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q src/aletheia_forensis/safety/tests/test_validate.py

```

## Payload 36

- Message: `6b5c1692-a0a8-4f70-82c1-9e7a56d0e515` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `PlanSchema_1.json`, `ApprovalRecordSchema_1.json`, `RejectionRecordSchema_1.json`, `dupe_mislabel/validate.py`
- Redactions: 0

```bash
sed -n '1,240p' src/aletheia_forensis/safety/validate.py

```

## Payload 37

- Message: `6b5c1692-a0a8-4f70-82c1-9e7a56d0e515` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `rdSchema_1.json`, `dupe_mislabel/validate.py`, `src/aletheia_forensis/safety/validate.py`
- Redactions: 0

```bash
sed -n '1,240p' src/aletheia_forensis/safety/rejection.py

```

## Payload 38

- Message: `6b5c1692-a0a8-4f70-82c1-9e7a56d0e515` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `dupe_mislabel/validate.py`, `src/aletheia_forensis/safety/validate.py`, `src/aletheia_forensis/safety/rejection.py`
- Redactions: 0

```bash
ls -la src/aletheia_forensis/safety/schemas

```

## Payload 39

- Message: `6b5c1692-a0a8-4f70-82c1-9e7a56d0e515` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `dupe_mislabel/validate.py`, `src/aletheia_forensis/safety/validate.py`, `src/aletheia_forensis/safety/rejection.py`
- Redactions: 0

```bash
python - <<'PY'
from pathlib import Path
p = Path("src/aletheia_forensis/safety/schemas")
for name in ["PlanSchema_1.json","ApprovalRecordSchema_1.json","RejectionRecordSchema_1.json"]:
    print("\n====", name, "====")
    print((p/name).read_text(encoding="utf-8")[:1200])
PY

```

## Payload 40

- Message: `6fbf4b47-b385-4306-af25-aeae0bf10c22` (assistant, channel final)
- Language: `python`
- Nearby path hints: `safety/ids.py`, `src/aletheia_forensis/safety/ids.py`
- Redactions: 0

```python
from __future__ import annotations

from typing import Any, Dict

from aletheia_forensis.core.hashing import blake3_hash
from aletheia_forensis.util.canonical_json import canonical_json_bytes


def safety_artifact_id(payload: Dict[str, Any]) -> str:
    """
    Compute a deterministic safety artifact ID.

    ID = "blake3:" + blake3_hash(canonical_json_bytes(payload))

    The payload MUST already include:
    - schema_version
    - artifact_type
    - evidence_snapshot_id
    - policy_snapshot_id
    """
    data = canonical_json_bytes(payload)
    return "blake3:" + blake3_hash(data)

```

## Payload 41

- Message: `6fbf4b47-b385-4306-af25-aeae0bf10c22` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q src/aletheia_forensis/safety/tests

```

## Payload 42

- Message: `77c8c7f5-8831-4419-a1a0-cfe4d3a06e96` (assistant, channel final)
- Language: `diff`
- Nearby path hints: `dry_run_report.schema.json`, `approval_request.schema.json`, `approval_record.schema.json`, `stop_artifact.schema.json`, `src/aletheia_forensis/safety/validate.py`
- Redactions: 0

```diff
diff --git a/src/aletheia_forensis/safety/__init__.py b/src/aletheia_forensis/safety/__init__.py
new file mode 100644
index 0000000..d6b4c6d
--- /dev/null
+++ b/src/aletheia_forensis/safety/__init__.py
@@ -0,0 +1,3 @@
+"""
+Subsystem 5c — Safety, Dry-Run & Human Approval System.
+"""
diff --git a/src/aletheia_forensis/safety/validate.py b/src/aletheia_forensis/safety/validate.py
new file mode 100644
index 0000000..c3c2d3a
--- /dev/null
+++ b/src/aletheia_forensis/safety/validate.py
@@ -0,0 +1,125 @@
+from __future__ import annotations
+
+import json
+from dataclasses import dataclass
+from pathlib import Path
+from typing import Any, Dict
+
+import jsonschema
+
+
+_SCHEMA_DIR = Path(__file__).resolve().parent / "schemas"
+
+
+class SafetySchemaError(ValueError):
+    """Hard-fail for any schema incompatibility or invalid artifact."""
+
+
+@dataclass(frozen=True)
+class SafetySchemaRef:
+    name: str
+    filename: str
+
+
+SCHEMAS: Dict[str, SafetySchemaRef] = {
+    "SafetyDryRunReportSchema:1": SafetySchemaRef(
+        name="SafetyDryRunReportSchema:1",
+        filename="dry_run_report.schema.json",
+    ),
+    "SafetyApprovalRequestSchema:1": SafetySchemaRef(
+        name="SafetyApprovalRequestSchema:1",
+        filename="approval_request.schema.json",
+    ),
+    "SafetyApprovalRecordSchema:1": SafetySchemaRef(
+        name="SafetyApprovalRecordSchema:1",
+        filename="approval_record.schema.json",
+    ),
+    "SafetyStopArtifactSchema:1": SafetySchemaRef(
+        name="SafetyStopArtifactSchema:1",
+        filename="stop_artifact.schema.json",
+    ),
+}
+
+
+def _load_schema(schema_version: str) -> Dict[str, Any]:
+    ref = SCHEMAS.get(schema_version)
+    if ref is None:
+        raise SafetySchemaError(f"unsupported schema_version: {schema_version!r}")
+    p = _SCHEMA_DIR / ref.filename
+    try:
+        return json.loads(p.read_text(encoding="utf-8"))
+    except FileNotFoundError as e:
+        raise SafetySchemaError(f"missing schema file for {schema_version}: {p}") from e
+
+
+def validate_safety_artifact(obj: Dict[str, Any]) -> None:
+    """
+    Validate a Safety subsystem artifact.
+
+    HARD FAILS:
+    - missing schema_version
+    - unsupported schema_version
+    - any jsonschema validation error
+    """
+    sv = obj.get("schema_version")
+    if not isinstance(sv, str) or not sv:
+        raise SafetySchemaError("missing or invalid schema_version")
+
+    schema = _load_schema(sv)
+    try:
+        jsonschema.validate(instance=obj, schema=schema)
+    except jsonschema.ValidationError as e:
+        raise SafetySchemaError(f"schema validation failed for {sv}: {e.message}") from e
diff --git a/src/aletheia_forensis/safety/schemas/dry_run_report.schema.json b/src/aletheia_forensis/safety/schemas/dry_run_report.schema.json
new file mode 100644
index 0000000..f0e9a2c
--- /dev/null
+++ b/src/aletheia_forensis/safety/schemas/dry_run_report.schema.json
@@ -0,0 +1,147 @@
+{
+  "$schema": "https://json-schema.org/draft/2020-12/schema",
+  "title": "SafetyDryRunReportSchema:1",
+  "type": "object",
+  "additionalProperties": false,
+  "required": [
+    "schema_version",
+    "artifact_type",
+    "artifact_id",
+    "created_utc",
+    "evidence_snapshot_id",
+    "policy_snapshot_id",
+    "inputs",
+    "would_happen",
+    "would_not_happen",
+    "cannot_happen",
+    "stop_state",
+    "approval_request_allowed"
+  ],
+  "properties": {
+    "schema_version": { "const": "SafetyDryRunReportSchema:1" },
+    "artifact_type": { "const": "DryRunReport" },
+    "artifact_id": { "type": "string", "minLength": 10 },
+    "created_utc": { "type": "string", "minLength": 10 },
+    "evidence_snapshot_id": { "type": "string", "minLength": 10 },
+    "policy_snapshot_id": { "type": "string", "minLength": 10 },
+    "toolchain_manifest_id": { "type": "string", "minLength": 10 },
+    "inputs": {
+      "type": "object",
+      "additionalProperties": false,
+      "required": ["plan_ids", "upstream_object_ids"],
+      "properties": {
+        "plan_ids": {
+          "type": "array",
+          "items": { "type": "string", "minLength": 10 },
+          "minItems": 1
+        },
+        "upstream_object_ids": {
+          "type": "array",
+          "items": { "type": "string", "minLength": 10 },
+          "minItems": 1
+        }
+      }
+    },
+    "would_happen": {
+      "type": "array",
+      "items": { "$ref": "#/$defs/plan_step" },
+      "minItems": 1
+    },
+    "would_not_happen": {
+      "type": "array",
+      "items": { "type": "string", "minLength": 1 },
+      "minItems": 1
+    },
+    "cannot_happen": {
+      "type": "array",
+      "items": { "$ref": "#/$defs/cannot_item" },
+      "minItems": 0
+    },
+    "stop_state": { "$ref": "#/$defs/stop_state" },
+    "approval_request_allowed": { "type": "boolean" },
+    "explanation": { "type": "string" }
+  },
+  "$defs": {
+    "stop_state": {
+      "type": "string",
+      "enum": [
+        "RESOLVED",
+        "UNKNOWN",
+        "UNKNOWN_PENDING",
+        "BLOCKED_HUMAN",
+        "CONFLICT",
+        "HALT_CONFLICT",
+        "HALT_STRUCTURAL"
+      ]
+    },
+    "plan_step": {
+      "type": "object",
+      "additionalProperties": false,
+      "required": ["action", "target_ids", "reversible"],
+      "properties": {
+        "action": { "type": "string", "minLength": 1 },
+        "target_ids": {
+          "type": "array",
+          "items": { "type": "string", "minLength": 10 },
+          "minItems": 1
+        },
+        "reversible": { "type": "boolean" },
+        "notes": { "type": "string" }
+      }
+    },
+    "cannot_item": {
+      "type": "object",
+      "additionalProperties": false,
+      "required": ["action", "blocked_by_object_ids", "reason"],
+      "properties": {
+        "action": { "type": "string", "minLength": 1 },
+        "blocked_by_object_ids": {
+          "type": "array",
+          "items": { "type": "string", "minLength": 10 },
+          "minItems": 1
+        },
+        "reason": { "type": "string", "minLength": 1 }
+      }
+    }
+  }
+}
diff --git a/src/aletheia_forensis/safety/schemas/approval_request.schema.json b/src/aletheia_forensis/safety/schemas/approval_request.schema.json
new file mode 100644
index 0000000..13b8761
--- /dev/null
+++ b/src/aletheia_forensis/safety/schemas/approval_request.schema.json
@@ -0,0 +1,96 @@
+{
+  "$schema": "https://json-schema.org/draft/2020-12/schema",
+  "title": "SafetyApprovalRequestSchema:1",
+  "type": "object",
+  "additionalProperties": false,
+  "required": [
+    "schema_version",
+    "artifact_type",
+    "artifact_id",
+    "created_utc",
+    "evidence_snapshot_id",
+    "policy_snapshot_id",
+    "plan_ids",
+    "dry_run_report_id",
+    "stop_state",
+    "scope_lock"
+  ],
+  "properties": {
+    "schema_version": { "const": "SafetyApprovalRequestSchema:1" },
+    "artifact_type": { "const": "ApprovalRequest" },
+    "artifact_id": { "type": "string", "minLength": 10 },
+    "created_utc": { "type": "string", "minLength": 10 },
+    "evidence_snapshot_id": { "type": "string", "minLength": 10 },
+    "policy_snapshot_id": { "type": "string", "minLength": 10 },
+    "toolchain_manifest_id": { "type": "string", "minLength": 10 },
+    "plan_ids": {
+      "type": "array",
+      "items": { "type": "string", "minLength": 10 },
+      "minItems": 1
+    },
+    "dry_run_report_id": { "type": "string", "minLength": 10 },
+    "stop_state": { "const": "BLOCKED_HUMAN" },
+    "scope_lock": {
+      "type": "object",
+      "additionalProperties": false,
+      "required": ["actions_digest", "non_actions_digest"],
+      "properties": {
+        "actions_digest": { "type": "string", "minLength": 10 },
+        "non_actions_digest": { "type": "string", "minLength": 10 }
+      }
+    },
+    "explanation": { "type": "string" }
+  }
+}
diff --git a/src/aletheia_forensis/safety/schemas/approval_record.schema.json b/src/aletheia_forensis/safety/schemas/approval_record.schema.json
new file mode 100644
index 0000000..6cbf1e2
--- /dev/null
+++ b/src/aletheia_forensis/safety/schemas/approval_record.schema.json
@@ -0,0 +1,88 @@
+{
+  "$schema": "https://json-schema.org/draft/2020-12/schema",
+  "title": "SafetyApprovalRecordSchema:1",
+  "type": "object",
+  "additionalProperties": false,
+  "required": [
+    "schema_version",
+    "artifact_type",
+    "artifact_id",
+    "created_utc",
+    "evidence_snapshot_id",
+    "policy_snapshot_id",
+    "approval_request_id",
+    "plan_ids",
+    "decision",
+    "human_identity",
+    "stop_state"
+  ],
+  "properties": {
+    "schema_version": { "const": "SafetyApprovalRecordSchema:1" },
+    "artifact_type": { "const": "ApprovalRecord" },
+    "artifact_id": { "type": "string", "minLength": 10 },
+    "created_utc": { "type": "string", "minLength": 10 },
+    "evidence_snapshot_id": { "type": "string", "minLength": 10 },
+    "policy_snapshot_id": { "type": "string", "minLength": 10 },
+    "toolchain_manifest_id": { "type": "string", "minLength": 10 },
+    "approval_request_id": { "type": "string", "minLength": 10 },
+    "plan_ids": {
+      "type": "array",
+      "items": { "type": "string", "minLength": 10 },
+      "minItems": 1
+    },
+    "decision": {
+      "type": "string",
+      "enum": ["APPROVED", "DENIED", "ABORTED"]
+    },
+    "human_identity": { "type": "string", "minLength": 1 },
+    "stop_state": {
+      "type": "string",
+      "enum": ["RESOLVED", "UNKNOWN_PENDING"]
+    },
+    "notes": { "type": "string" }
+  }
+}
diff --git a/src/aletheia_forensis/safety/schemas/stop_artifact.schema.json b/src/aletheia_forensis/safety/schemas/stop_artifact.schema.json
new file mode 100644
index 0000000..92e9cd7
--- /dev/null
+++ b/src/aletheia_forensis/safety/schemas/stop_artifact.schema.json
@@ -0,0 +1,86 @@
+{
+  "$schema": "https://json-schema.org/draft/2020-12/schema",
+  "title": "SafetyStopArtifactSchema:1",
+  "type": "object",
+  "additionalProperties": false,
+  "required": [
+    "schema_version",
+    "artifact_type",
+    "artifact_id",
+    "created_utc",
+    "evidence_snapshot_id",
+    "policy_snapshot_id",
+    "stop_state",
+    "reasons",
+    "blocking_object_ids"
+  ],
+  "properties": {
+    "schema_version": { "const": "SafetyStopArtifactSchema:1" },
+    "artifact_type": { "const": "StopArtifact" },
+    "artifact_id": { "type": "string", "minLength": 10 },
+    "created_utc": { "type": "string", "minLength": 10 },
+    "evidence_snapshot_id": { "type": "string", "minLength": 10 },
+    "policy_snapshot_id": { "type": "string", "minLength": 10 },
+    "toolchain_manifest_id": { "type": "string", "minLength": 10 },
+    "stop_state": {
+      "type": "string",
+      "enum": [
+        "UNKNOWN",
+        "UNKNOWN_PENDING",
+        "CONFLICT",
+        "HALT_CONFLICT",
+        "HALT_STRUCTURAL"
+      ]
+    },
+    "reasons": {
+      "type": "array",
+      "items": { "type": "string", "minLength": 1 },
+      "minItems": 1
+    },
+    "blocking_object_ids": {
+      "type": "array",
+      "items": { "type": "string", "minLength": 10 },
+      "minItems": 0
+    }
+  }
+}

```

## Payload 43

- Message: `7b179e30-0a9a-4eeb-96ac-48c9b8e5706b` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/safety/scope_lock.py`, `test_scope_lock_determinism.py`
- Redactions: 0

```python
from __future__ import annotations

from typing import Any, Dict, List

from aletheia_forensis.core.hashing import blake3_hash
from aletheia_forensis.util.canonical_json import canonical_json_bytes


def compute_actions_digest(
    *,
    plan_ids: List[str],
    dry_run_report: Dict[str, Any],
) -> str:
    """
    Digest of everything the approval WOULD authorize.

    Includes:
    - ordered plan_ids
    - DryRunReport.would_happen
    - DryRunReport.cannot_happen
    """
    payload = {
        "plan_ids": sorted(plan_ids),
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
    """
    payload = {
        "would_not_happen": dry_run_report.get("would_not_happen", []),
    }
    return "blake3:" + blake3_hash(canonical_json_bytes(payload))

```

## Payload 44

- Message: `7b179e30-0a9a-4eeb-96ac-48c9b8e5706b` (assistant, channel final)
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
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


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
        "created_utc": _now_utc(),
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "inputs": inputs,
        "would_happen": would_happen,
        "would_not_happen": would_not_happen,
        "cannot_happen": cannot_happen,
        "stop_state": stop_state,
        "approval_request_allowed": approval_request_allowed,
    }

    if toolchain_manifest_id:
        obj["toolchain_manifest_id"] = toolchain_manifest_id
    if explanation:
        obj["explanation"] = explanation

    obj["artifact_id"] = safety_artifact_id(obj)
    validate_safety_artifact(obj)
    return obj


def build_approval_request(
    *,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    plan_ids: List[str],
    dry_run_report: Dict[str, Any],
    toolchain_manifest_id: Optional[str] = None,
    explanation: Optional[str] = None,
) -> Dict[str, Any]:
    scope_lock = {
        "actions_digest": compute_actions_digest(
            plan_ids=plan_ids,
            dry_run_report=dry_run_report,
        ),
        "non_actions_digest": compute_non_actions_digest(
            dry_run_report=dry_run_report,
        ),
    }

    obj: Dict[str, Any] = {
        "schema_version": "SafetyApprovalRequestSchema:1",
        "artifact_type": "ApprovalRequest",
        "created_utc": _now_utc(),
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "plan_ids": list(plan_ids),
        "dry_run_report_id": dry_run_report["artifact_id"],
        "stop_state": "BLOCKED_HUMAN",
        "scope_lock": scope_lock,
    }

    if toolchain_manifest_id:
        obj["toolchain_manifest_id"] = toolchain_manifest_id
    if explanation:
        obj["explanation"] = explanation

    obj["artifact_id"] = safety_artifact_id(obj)
    validate_safety_artifact(obj)
    return obj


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
    obj: Dict[str, Any] = {
        "schema_version": "SafetyApprovalRecordSchema:1",
        "artifact_type": "ApprovalRecord",
        "created_utc": _now_utc(),
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "approval_request_id": approval_request_id,
        "plan_ids": plan_ids,
        "decision": decision,
        "human_identity": human_identity,
        "stop_state": stop_state,
    }

    if toolchain_manifest_id:
        obj["toolchain_manifest_id"] = toolchain_manifest_id
    if notes:
        obj["notes"] = notes

    obj["artifact_id"] = safety_artifact_id(obj)
    validate_safety_artifact(obj)
    return obj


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
        "created_utc": _now_utc(),
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "stop_state": stop_state,
        "reasons": reasons,
        "blocking_object_ids": blocking_object_ids,
    }

    if toolchain_manifest_id:
        obj["toolchain_manifest_id"] = toolchain_manifest_id
    if notes:
        obj["notes"] = notes

    obj["artifact_id"] = safety_artifact_id(obj)
    validate_safety_artifact(obj)
    return obj

```

## Payload 45

- Message: `7b179e30-0a9a-4eeb-96ac-48c9b8e5706b` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/safety/tests/test_scope_lock_determinism.py`
- Redactions: 0

```python
from aletheia_forensis.safety.build import (
    build_dry_run_report,
    build_approval_request,
)


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def test_scope_lock_changes_when_would_happen_changes():
    dry1 = build_dry_run_report(
        evidence_snapshot_id=_fake_id("e"),
        policy_snapshot_id=_fake_id("p"),
        inputs={"plan_ids": [_fake_id("c")], "upstream_object_ids": [_fake_id("i")]},
        would_happen=[{"action": "rename", "target_ids": [_fake_id("f")], "reversible": True}],
        would_not_happen=["no delete"],
        cannot_happen=[],
        stop_state="BLOCKED_HUMAN",
        approval_request_allowed=True,
    )

    dry2 = build_dry_run_report(
        evidence_snapshot_id=_fake_id("e"),
        policy_snapshot_id=_fake_id("p"),
        inputs={"plan_ids": [_fake_id("c")], "upstream_object_ids": [_fake_id("i")]},
        would_happen=[{"action": "delete", "target_ids": [_fake_id("f")], "reversible": False}],
        would_not_happen=["no delete"],
        cannot_happen=[],
        stop_state="BLOCKED_HUMAN",
        approval_request_allowed=True,
    )

    ar1 = build_approval_request(
        evidence_snapshot_id=_fake_id("e"),
        policy_snapshot_id=_fake_id("p"),
        plan_ids=[_fake_id("c")],
        dry_run_report=dry1,
    )

    ar2 = build_approval_request(
        evidence_snapshot_id=_fake_id("e"),
        policy_snapshot_id=_fake_id("p"),
        plan_ids=[_fake_id("c")],
        dry_run_report=dry2,
    )

    assert ar1["scope_lock"]["actions_digest"] != ar2["scope_lock"]["actions_digest"]


def test_scope_lock_changes_when_non_actions_change():
    dry1 = build_dry_run_report(
        evidence_snapshot_id=_fake_id("e"),
        policy_snapshot_id=_fake_id("p"),
        inputs={"plan_ids": [_fake_id("c")], "upstream_object_ids": [_fake_id("i")]},
        would_happen=[{"action": "rename", "target_ids": [_fake_id("f")], "reversible": True}],
        would_not_happen=["no delete"],
        cannot_happen=[],
        stop_state="BLOCKED_HUMAN",
        approval_request_allowed=True,
    )

    dry2 = build_dry_run_report(
        evidence_snapshot_id=_fake_id("e"),
        policy_snapshot_id=_fake_id("p"),
        inputs={"plan_ids": [_fake_id("c")], "upstream_object_ids": [_fake_id("i")]},
        would_happen=[{"action": "rename", "target_ids": [_fake_id("f")], "reversible": True}],
        would_not_happen=["no delete", "no reencode"],
        cannot_happen=[],
        stop_state="BLOCKED_HUMAN",
        approval_request_allowed=True,
    )

    ar1 = build_approval_request(
        evidence_snapshot_id=_fake_id("e"),
        policy_snapshot_id=_fake_id("p"),
        plan_ids=[_fake_id("c")],
        dry_run_report=dry1,
    )

    ar2 = build_approval_request(
        evidence_snapshot_id=_fake_id("e"),
        policy_snapshot_id=_fake_id("p"),
        plan_ids=[_fake_id("c")],
        dry_run_report=dry2,
    )

    assert ar1["scope_lock"]["non_actions_digest"] != ar2["scope_lock"]["non_actions_digest"]

```

## Payload 46

- Message: `7b179e30-0a9a-4eeb-96ac-48c9b8e5706b` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q src/aletheia_forensis/safety/tests

```

## Payload 47

- Message: `941e2b0b-146d-4f92-b184-23b8fe31a934` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/safety/build.py`, `src/aletheia_forensis/safety/ids.py`, `src/aletheia_forensis/safety/tests/test_build_min.py`
- Redactions: 0

```python
from __future__ import annotations

from typing import Any, Dict

from aletheia_forensis.core.hashing import blake3_hex
from aletheia_forensis.util.canonical_json import canonical_json_bytes


def safety_artifact_id(payload: Dict[str, Any]) -> str:
    """
    Compute a deterministic safety artifact ID.

    The payload MUST already include:
    - schema_version
    - artifact_type
    - evidence_snapshot_id
    - policy_snapshot_id
    """
    data = canonical_json_bytes(payload)
    return "blake3:" + blake3_hex(data)

```

## Payload 48

- Message: `941e2b0b-146d-4f92-b184-23b8fe31a934` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/safety/build.py`
- Redactions: 0

```python
from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

from aletheia_forensis.safety.ids import safety_artifact_id
from aletheia_forensis.safety.validate import validate_safety_artifact


def _now_utc() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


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
        "created_utc": _now_utc(),
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "inputs": inputs,
        "would_happen": would_happen,
        "would_not_happen": would_not_happen,
        "cannot_happen": cannot_happen,
        "stop_state": stop_state,
        "approval_request_allowed": approval_request_allowed,
    }

    if toolchain_manifest_id:
        obj["toolchain_manifest_id"] = toolchain_manifest_id
    if explanation:
        obj["explanation"] = explanation

    obj["artifact_id"] = safety_artifact_id(obj)
    validate_safety_artifact(obj)
    return obj


def build_approval_request(
    *,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    plan_ids: List[str],
    dry_run_report_id: str,
    scope_lock: Dict[str, str],
    toolchain_manifest_id: Optional[str] = None,
    explanation: Optional[str] = None,
) -> Dict[str, Any]:
    obj: Dict[str, Any] = {
        "schema_version": "SafetyApprovalRequestSchema:1",
        "artifact_type": "ApprovalRequest",
        "created_utc": _now_utc(),
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "plan_ids": plan_ids,
        "dry_run_report_id": dry_run_report_id,
        "stop_state": "BLOCKED_HUMAN",
        "scope_lock": scope_lock,
    }

    if toolchain_manifest_id:
        obj["toolchain_manifest_id"] = toolchain_manifest_id
    if explanation:
        obj["explanation"] = explanation

    obj["artifact_id"] = safety_artifact_id(obj)
    validate_safety_artifact(obj)
    return obj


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
    obj: Dict[str, Any] = {
        "schema_version": "SafetyApprovalRecordSchema:1",
        "artifact_type": "ApprovalRecord",
        "created_utc": _now_utc(),
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "approval_request_id": approval_request_id,
        "plan_ids": plan_ids,
        "decision": decision,
        "human_identity": human_identity,
        "stop_state": stop_state,
    }

    if toolchain_manifest_id:
        obj["toolchain_manifest_id"] = toolchain_manifest_id
    if notes:
        obj["notes"] = notes

    obj["artifact_id"] = safety_artifact_id(obj)
    validate_safety_artifact(obj)
    return obj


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
        "created_utc": _now_utc(),
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "stop_state": stop_state,
        "reasons": reasons,
        "blocking_object_ids": blocking_object_ids,
    }

    if toolchain_manifest_id:
        obj["toolchain_manifest_id"] = toolchain_manifest_id
    if notes:
        obj["notes"] = notes

    obj["artifact_id"] = safety_artifact_id(obj)
    validate_safety_artifact(obj)
    return obj

```

## Payload 49

- Message: `941e2b0b-146d-4f92-b184-23b8fe31a934` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/safety/tests/test_build_min.py`
- Redactions: 0

```python
from aletheia_forensis.safety.build import (
    build_dry_run_report,
    build_approval_request,
    build_approval_record,
    build_stop_artifact,
)


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def test_build_dry_run_report_min():
    r = build_dry_run_report(
        evidence_snapshot_id=_fake_id("e"),
        policy_snapshot_id=_fake_id("p"),
        inputs={
            "plan_ids": [_fake_id("c")],
            "upstream_object_ids": [_fake_id("i")],
        },
        would_happen=[
            {"action": "rename", "target_ids": [_fake_id("f")], "reversible": True}
        ],
        would_not_happen=["no delete"],
        cannot_happen=[],
        stop_state="BLOCKED_HUMAN",
        approval_request_allowed=True,
    )
    assert r["artifact_id"].startswith("blake3:")


def test_build_approval_request_min():
    r = build_approval_request(
        evidence_snapshot_id=_fake_id("e"),
        policy_snapshot_id=_fake_id("p"),
        plan_ids=[_fake_id("c")],
        dry_run_report_id=_fake_id("d"),
        scope_lock={"actions_digest": _fake_id("x"), "non_actions_digest": _fake_id("y")},
    )
    assert r["stop_state"] == "BLOCKED_HUMAN"


def test_build_approval_record_min():
    r = build_approval_record(
        evidence_snapshot_id=_fake_id("e"),
        policy_snapshot_id=_fake_id("p"),
        approval_request_id=_fake_id("a"),
        plan_ids=[_fake_id("c")],
        decision="APPROVED",
        human_identity="blAine",
        stop_state="RESOLVED",
    )
    assert r["decision"] == "APPROVED"


def test_build_stop_artifact_min():
    r = build_stop_artifact(
        evidence_snapshot_id=_fake_id("e"),
        policy_snapshot_id=_fake_id("p"),
        stop_state="HALT_STRUCTURAL",
        reasons=["schema failure"],
        blocking_object_ids=[],
    )
    assert r["stop_state"] == "HALT_STRUCTURAL"

```

## Payload 50

- Message: `941e2b0b-146d-4f92-b184-23b8fe31a934` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q src/aletheia_forensis/safety/tests

```

## Payload 51

- Message: `94e9ac0d-aeb4-4b84-93f4-3ec9d85fd31a` (assistant, channel final)
- Language: `text`
- Nearby path hints: `src/aletheia_forensis/safety/rejection.py`
- Redactions: 0

```text
cat > src/aletheia_forensis/safety/rejection.py << 'EOF'

```

## Payload 52

- Message: `94e9ac0d-aeb4-4b84-93f4-3ec9d85fd31a` (assistant, channel final)
- Language: `python`
- Nearby path hints: `rejection.py`, `src/aletheia_forensis/safety/rejection.py`
- Redactions: 0

```python
from __future__ import annotations

from typing import Dict, List, Optional

from aletheia_forensis.safety.build import build_stop_artifact


def build_rejection_record(
    *,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    reasons: List[str],
    blocking_object_ids: List[str],
    toolchain_manifest_id: Optional[str] = None,
    notes: Optional[str] = None,
) -> Dict[str, object]:
    """
    Build a Safety RejectionRecord.

    A rejection is a hard structural halt caused by policy or safety violations.
    This is a specialized StopArtifact with stop_state = HALT_STRUCTURAL.
    """
    return build_stop_artifact(
        evidence_snapshot_id=evidence_snapshot_id,
        policy_snapshot_id=policy_snapshot_id,
        stop_state="HALT_STRUCTURAL",
        reasons=reasons,
        blocking_object_ids=blocking_object_ids,
        toolchain_manifest_id=toolchain_manifest_id,
        notes=notes,
    )

```

## Payload 53

- Message: `94e9ac0d-aeb4-4b84-93f4-3ec9d85fd31a` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q src/aletheia_forensis/safety/tests

```

## Payload 54

- Message: `94e9ac0d-aeb4-4b84-93f4-3ec9d85fd31a` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
.

```

## Payload 55

- Message: `a47fb1ba-4259-4df9-99ab-e6bfccb35c2e` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
cat > src/aletheia_forensis/safety/tests/test_validate.py <<'EOF'

```

## Payload 56

- Message: `a47fb1ba-4259-4df9-99ab-e6bfccb35c2e` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `src/aletheia_forensis/safety/tests/test_validate.py`
- Redactions: 0

```text
NameError: name 'cat' is not defined

```

## Payload 57

- Message: `a47fb1ba-4259-4df9-99ab-e6bfccb35c2e` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/safety/tests/test_validate.py`
- Redactions: 0

```bash
sed -n '1,40p' src/aletheia_forensis/safety/tests/test_validate.py

```

## Payload 58

- Message: `cb0e98a4-6939-423e-835d-758b784ad874` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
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

Subsystem 5d — Safety Evaluator & Orchestration Layer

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
- Full test coverage for schemas, builders, and determinism

All Subsystem 5c tests are green.

────────────────────────────────────────
IMPLEMENTATION RULES (NON-NEGOTIABLE)
────────────────────────────────────────

- This is a CODE IMPLEMENTATION chat.
- No conceptual redesign unless explicitly requested.
- NO patch or diff edits.
- FULL-FILE REPLACEMENTS ONLY.
- If a file must change, the user provides the full current file and expects a full replacement.
- Determinism is mandatory.
- Advisory data is non-authoritative.
- When unsure, STOP.

────────────────────────────────────────
SCOPE OF THIS CHAT
────────────────────────────────────────

Implement the Safety Evaluator that:

- Consumes upstream authoritative artifacts
- Produces exactly one of:
  - DryRunReport (+ ApprovalRequest)
  - StopArtifact
  - RejectionRecord
- Enforces policy and structural safety
- Never executes actions
- Never mutates data

Execution, runners, UI, and automation are OUT OF SCOPE.

```

## Payload 59

- Message: `cb60f4aa-dbf3-421c-8441-01aa632c7392` (assistant, channel final)
- Language: `python`
- Nearby path hints: `test_validate.py`, `src/aletheia_forensis/safety/tests/test_validate.py`
- Redactions: 0

```python
import pytest

from aletheia_forensis.safety.validate import SafetySchemaError, validate_safety_artifact


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def test_dry_run_report_valid_minimal():
    obj = {
        "schema_version": "SafetyDryRunReportSchema:1",
        "artifact_type": "DryRunReport",
        "artifact_id": _fake_id("d"),
        "created_utc": "2026-01-31T00:00:00Z",
        "evidence_snapshot_id": _fake_id("e"),
        "policy_snapshot_id": _fake_id("p"),
        "inputs": {
            "plan_ids": [_fake_id("c")],
            "upstream_object_ids": [_fake_id("i"), _fake_id("q")],
        },
        "would_happen": [
            {"action": "rename", "target_ids": [_fake_id("f")], "reversible": True}
        ],
        "would_not_happen": ["no delete"],
        "cannot_happen": [],
        "stop_state": "BLOCKED_HUMAN",
        "approval_request_allowed": True,
    }
    validate_safety_artifact(obj)


def test_approval_request_forces_blocked_human():
    obj = {
        "schema_version": "SafetyApprovalRequestSchema:1",
        "artifact_type": "ApprovalRequest",
        "artifact_id": _fake_id("a"),
        "created_utc": "2026-01-31T00:00:00Z",
        "evidence_snapshot_id": _fake_id("e"),
        "policy_snapshot_id": _fake_id("p"),
        "plan_ids": [_fake_id("c")],
        "dry_run_report_id": _fake_id("d"),
        "stop_state": "BLOCKED_HUMAN",
        "scope_lock": {
            "actions_digest": _fake_id("x"),
            "non_actions_digest": _fake_id("y"),
        },
    }
    validate_safety_artifact(obj)


def test_approval_record_valid_minimal_resolved():
    obj = {
        "schema_version": "SafetyApprovalRecordSchema:1",
        "artifact_type": "ApprovalRecord",
        "artifact_id": _fake_id("r"),
        "created_utc": "2026-01-31T00:00:00Z",
        "evidence_snapshot_id": _fake_id("e"),
        "policy_snapshot_id": _fake_id("p"),
        "approval_request_id": _fake_id("a"),
        "plan_ids": [_fake_id("c")],
        "decision": "APPROVED",
        "human_identity": "blAine",
        "stop_state": "RESOLVED",
    }
    validate_safety_artifact(obj)


def test_stop_artifact_valid_minimal():
    obj = {
        "schema_version": "SafetyStopArtifactSchema:1",
        "artifact_type": "StopArtifact",
        "artifact_id": _fake_id("s"),
        "created_utc": "2026-01-31T00:00:00Z",
        "evidence_snapshot_id": _fake_id("e"),
        "policy_snapshot_id": _fake_id("p"),
        "stop_state": "HALT_STRUCTURAL",
        "reasons": ["schema mismatch"],
        "blocking_object_ids": [],
    }
    validate_safety_artifact(obj)


def test_unsupported_schema_version_hard_fails():
    with pytest.raises(SafetySchemaError):
        validate_safety_artifact({"schema_version": "SafetyDryRunReportSchema:999"})


def test_missing_schema_version_hard_fails():
    with pytest.raises(SafetySchemaError):
        validate_safety_artifact({"artifact_type": "DryRunReport"})


def test_invalid_stop_state_hard_fails():
    obj = {
        "schema_version": "SafetyStopArtifactSchema:1",
        "artifact_type": "StopArtifact",
        "artifact_id": _fake_id("s"),
        "created_utc": "2026-01-31T00:00:00Z",
        "evidence_snapshot_id": _fake_id("e"),
        "policy_snapshot_id": _fake_id("p"),
        "stop_state": "NOT_A_STATE",
        "reasons": ["nope"],
        "blocking_object_ids": [],
    }
    with pytest.raises(SafetySchemaError):
        validate_safety_artifact(obj)

```

## Payload 60

- Message: `cb60f4aa-dbf3-421c-8441-01aa632c7392` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q src/aletheia_forensis/safety/tests/test_validate.py

```

## Payload 61

- Message: `cb60f4aa-dbf3-421c-8441-01aa632c7392` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/safety/tests/test_validate.py`
- Redactions: 0

```bash
rg -n "^cat > " src/aletheia_forensis/safety

```

## Payload 62

- Message: `cc5b5775-de22-4429-8639-6e9232ae6412` (assistant, channel final)
- Language: `json`
- Nearby path hints: `src/aletheia_forensis/safety/schemas/DryRunReportSchema_1.json`
- Redactions: 0

```json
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

```

## Payload 63

- Message: `cc5b5775-de22-4429-8639-6e9232ae6412` (assistant, channel final)
- Language: `json`
- Nearby path hints: `src/aletheia_forensis/safety/schemas/ApprovalRequestSchema_1.json`
- Redactions: 0

```json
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

```

## Payload 64

- Message: `cc5b5775-de22-4429-8639-6e9232ae6412` (assistant, channel final)
- Language: `json`
- Nearby path hints: `src/aletheia_forensis/safety/schemas/StopArtifactSchema_1.json`
- Redactions: 0

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "SafetyStopArtifactSchema:1",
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
    "schema_version": { "const": "SafetyStopArtifactSchema:1" },
    "artifact_type": { "const": "StopArtifact" },
    "artifact_id": { "type": "string", "minLength": 10 },
    "created_utc": { "type": "string", "minLength": 10 },

    "evidence_snapshot_id": { "type": "string", "minLength": 10 },
    "policy_snapshot_id": { "type": "string", "minLength": 10 },
    "toolchain_manifest_id": { "type": "string", "minLength": 10 },

    "stop_state": {
      "type": "string",
      "enum": [
        "UNKNOWN",
        "UNKNOWN_PENDING",
        "CONFLICT",
        "HALT_CONFLICT",
        "HALT_STRUCTURAL"
      ]
    },
    "reasons": {
      "type": "array",
      "items": { "type": "string", "minLength": 1 },
      "minItems": 1
    },
    "blocking_object_ids": {
      "type": "array",
      "items": { "type": "string", "minLength": 10 },
      "minItems": 0
    }
  }
}

```

## Payload 65

- Message: `cc5b5775-de22-4429-8639-6e9232ae6412` (assistant, channel final)
- Language: `json`
- Nearby path hints: `ApprovalRecordSchema_1.json`, `src/aletheia_forensis/safety/schemas/ApprovalRecordSchema_1.json`
- Redactions: 0

```json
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

```

## Payload 66

- Message: `cc5b5775-de22-4429-8639-6e9232ae6412` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q src/aletheia_forensis/safety/tests/test_validate.py

```

## Payload 67

- Message: `d7942857-743f-48f9-b3a4-d106671f12dc` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/safety/tests/test_validate.py`
- Redactions: 0

```python
cat > src/aletheia_forensis/safety/tests/test_validate.py <<'EOF'

```

## Payload 68

- Message: `d7942857-743f-48f9-b3a4-d106671f12dc` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/safety/tests/test_validate.py`
- Redactions: 0

```python
import pytest

from aletheia_forensis.safety.validate import SafetySchemaError, validate_safety_artifact


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def test_dry_run_report_valid_minimal():
    obj = {
        "schema_version": "SafetyDryRunReportSchema:1",
        "artifact_type": "DryRunReport",
        "artifact_id": _fake_id("d"),
        "created_utc": "2026-01-31T00:00:00Z",
        "evidence_snapshot_id": _fake_id("e"),
        "policy_snapshot_id": _fake_id("p"),
        "inputs": {
            "plan_ids": [_fake_id("c")],
            "upstream_object_ids": [_fake_id("i"), _fake_id("q")],
        },
        "would_happen": [
            {"action": "rename", "target_ids": [_fake_id("f")], "reversible": True}
        ],
        "would_not_happen": ["no delete"],
        "cannot_happen": [],
        "stop_state": "BLOCKED_HUMAN",
        "approval_request_allowed": True,
    }
    validate_safety_artifact(obj)


def test_approval_request_forces_blocked_human():
    obj = {
        "schema_version": "SafetyApprovalRequestSchema:1",
        "artifact_type": "ApprovalRequest",
        "artifact_id": _fake_id("a"),
        "created_utc": "2026-01-31T00:00:00Z",
        "evidence_snapshot_id": _fake_id("e"),
        "policy_snapshot_id": _fake_id("p"),
        "plan_ids": [_fake_id("c")],
        "dry_run_report_id": _fake_id("d"),
        "stop_state": "BLOCKED_HUMAN",
        "scope_lock": {
            "actions_digest": _fake_id("x"),
            "non_actions_digest": _fake_id("y"),
        },
    }
    validate_safety_artifact(obj)


def test_approval_record_valid_minimal_resolved():
    obj = {
        "schema_version": "SafetyApprovalRecordSchema:1",
        "artifact_type": "ApprovalRecord",
        "artifact_id": _fake_id("r"),
        "created_utc": "2026-01-31T00:00:00Z",
        "evidence_snapshot_id": _fake_id("e"),
        "policy_snapshot_id": _fake_id("p"),
        "approval_request_id": _fake_id("a"),
        "plan_ids": [_fake_id("c")],
        "decision": "APPROVED",
        "human_identity": "blAine",
        "stop_state": "RESOLVED",
    }
    validate_safety_artifact(obj)


def test_stop_artifact_valid_minimal():
    obj = {
        "schema_version": "SafetyStopArtifactSchema:1",
        "artifact_type": "StopArtifact",
        "artifact_id": _fake_id("s"),
        "created_utc": "2026-01-31T00:00:00Z",
        "evidence_snapshot_id": _fake_id("e"),
        "policy_snapshot_id": _fake_id("p"),
        "stop_state": "HALT_STRUCTURAL",
        "reasons": ["schema mismatch"],
        "blocking_object_ids": [],
    }
    validate_safety_artifact(obj)


def test_unsupported_schema_version_hard_fails():
    with pytest.raises(SafetySchemaError):
        validate_safety_artifact({"schema_version": "SafetyDryRunReportSchema:999"})


def test_missing_schema_version_hard_fails():
    with pytest.raises(SafetySchemaError):
        validate_safety_artifact({"artifact_type": "DryRunReport"})


def test_invalid_stop_state_hard_fails():
    obj = {
        "schema_version": "SafetyStopArtifactSchema:1",
        "artifact_type": "StopArtifact",
        "artifact_id": _fake_id("s"),
        "created_utc": "2026-01-31T00:00:00Z",
        "evidence_snapshot_id": _fake_id("e"),
        "policy_snapshot_id": _fake_id("p"),
        "stop_state": "NOT_A_STATE",
        "reasons": ["nope"],
        "blocking_object_ids": [],
    }
    with pytest.raises(SafetySchemaError):
        validate_safety_artifact(obj)

```

## Payload 69

- Message: `d7942857-743f-48f9-b3a4-d106671f12dc` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q src/aletheia_forensis/safety/tests/test_validate.py

```

## Payload 70

- Message: `daaf1265-0a54-461f-b88b-2aafc64a235f` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
tree -a -L 5 src/aletheia_forensis

```

## Payload 71

- Message: `dd1cbe3f-f201-492f-bf75-53411579526c` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `letheia_forensis/safety/validate.py`, `src/aletheia_forensis/safety/validate.py`
- Redactions: 0

```bash
sed -n '1,260p' src/aletheia_forensis/safety/validate.py

```

## Payload 72

- Message: `e08658f1-e2f7-4dcf-89d9-4d2c2fc89287` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/safety/plan_hash.py`
- Redactions: 0

```python
# src/aletheia_forensis/safety/plan_hash.py
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping


HASH_MODE_ENFORCED = "HASH_ENFORCED"
HASH_MODE_DEFERRED = "HASH_DEFERRED"


@dataclass(frozen=True)
class PlanHashResult:
    """
    plan_hash is a stable identifier semantics: plan_id == plan_hash (enforced elsewhere).
    """
    canonical_bytes: bytes
    computed_plan_hash: str


def _require_dict(obj: Any, *, name: str) -> Mapping[str, Any]:
    if not isinstance(obj, dict):
        raise TypeError(f"{name} must be a dict, got {type(obj).__name__}")
    return obj


def _canonical_json_bytes(payload: Any) -> bytes:
    """
    Uses existing util/canonical_json.py.

    Hard-fails if the canonical JSON utility is not available in the expected shape.
    """
    # Locked requirement: use existing utilities.
    from aletheia_forensis.util import canonical_json as cj  # type: ignore

    # We intentionally support a small set of plausible helper names to avoid
    # coupling to one exact symbol name; if none exist, we hard-fail.
    if hasattr(cj, "canonical_json_bytes"):
        b = cj.canonical_json_bytes(payload)  # type: ignore[attr-defined]
        if not isinstance(b, (bytes, bytearray)):
            raise TypeError("canonical_json_bytes() must return bytes")
        return bytes(b)

    if hasattr(cj, "canonical_dumps"):
        s = cj.canonical_dumps(payload)  # type: ignore[attr-defined]
        if not isinstance(s, str):
            raise TypeError("canonical_dumps() must return str")
        return s.encode("utf-8")

    if hasattr(cj, "dumps_canonical"):
        s = cj.dumps_canonical(payload)  # type: ignore[attr-defined]
        if not isinstance(s, str):
            raise TypeError("dumps_canonical() must return str")
        return s.encode("utf-8")

    raise RuntimeError(
        "Canonical JSON utility missing: expected one of "
        "canonical_json_bytes / canonical_dumps / dumps_canonical in util/canonical_json.py"
    )


def _blake3_id(data: bytes) -> str:
    """
    Uses existing core/hashing.py.

    Hard-fails if hashing utility is not available in the expected shape.
    """
    # Locked requirement: use existing utilities.
    from aletheia_forensis.core import hashing as h  # type: ignore

    # Prefer an ID-forming helper if present (usually returns 'blake3:<hex>').
    for attr in ("blake3_id_from_bytes", "blake3_id", "blake3_digest_id"):
        if hasattr(h, attr):
            fn = getattr(h, attr)
            out = fn(data)
            if not isinstance(out, str):
                raise TypeError(f"{attr}() must return str")
            return out

    # Fallback: digest hex then prefix.
    for attr in ("blake3_hex_from_bytes", "blake3_hex", "blake3_digest_hex"):
        if hasattr(h, attr):
            fn = getattr(h, attr)
            hex_ = fn(data)
            if not isinstance(hex_, str):
                raise TypeError(f"{attr}() must return str")
            return "blake3:" + hex_

    raise RuntimeError(
        "Hashing utility missing: expected one of "
        "blake3_id_from_bytes/blake3_id/blake3_digest_id or blake3_hex_from_bytes/blake3_hex/blake3_digest_hex "
        "in core/hashing.py"
    )


def canonical_plan_payload(plan: Mapping[str, Any]) -> dict[str, Any]:
    """
    Canonical Plan hashing excludes Plan.plan_hash itself (LOCKED).
    Everything else stays, including determinism_envelope + hash_validation_mode.
    """
    plan_d = dict(plan)

    # Exclude plan_hash *field itself* from the hashed payload.
    # Do NOT exclude any other identifiers; plan_id==plan_hash semantics are enforced elsewhere.
    if "plan_hash" in plan_d:
        plan_d = dict(plan_d)
        plan_d.pop("plan_hash", None)

    return plan_d


def compute_plan_hash(plan: Mapping[str, Any]) -> PlanHashResult:
    """
    Compute canonical plan hash = blake3(canonical_json_bytes(plan_without_plan_hash)).
    """
    payload = canonical_plan_payload(plan)
    b = _canonical_json_bytes(payload)
    hid = _blake3_id(b)
    return PlanHashResult(canonical_bytes=b, computed_plan_hash=hid)


def validate_plan_hash_enforced(plan: Mapping[str, Any]) -> tuple[bool, str]:
    """
    Returns (ok, computed_hash). Caller decides how to emit RejectionRecord.

    LOCKED behavior:
    - plan_hash required
    - recompute and compare
    - mismatch => hard-fail (caller must emit RejectionRecord)
    """
    plan_d = _require_dict(plan, name="plan")

    claimed = plan_d.get("plan_hash")
    if not isinstance(claimed, str) or not claimed:
        raise ValueError("Plan.plan_hash is required for HASH_ENFORCED validation")

    res = compute_plan_hash(plan_d)
    return (res.computed_plan_hash == claimed, res.computed_plan_hash)


def read_hash_validation_mode(plan: Mapping[str, Any]) -> str:
    plan_d = _require_dict(plan, name="plan")
    env = plan_d.get("determinism_envelope")
    if not isinstance(env, dict):
        raise ValueError("Plan.determinism_envelope is required and must be an object")
    mode = env.get("hash_validation_mode")
    if not isinstance(mode, str) or not mode:
        raise ValueError("Plan.determinism_envelope.hash_validation_mode is required")
    if mode not in (HASH_MODE_ENFORCED, HASH_MODE_DEFERRED):
        raise ValueError(f"Unsupported hash_validation_mode: {mode}")
    return mode

```

## Payload 73

- Message: `e08658f1-e2f7-4dcf-89d9-4d2c2fc89287` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/safety/validate.py`, `validate.py`
- Redactions: 0

```python
# src/aletheia_forensis/safety/validate.py

from __future__ import annotations

from typing import Any, Mapping

from aletheia_forensis.safety.plan_hash import (
    HASH_MODE_ENFORCED,
    read_hash_validation_mode,
    validate_plan_hash_enforced,
)

# ... existing imports ...


def _as_dict(obj: Any, *, name: str) -> Mapping[str, Any]:
    if not isinstance(obj, dict):
        raise TypeError(f"{name} must be a dict, got {type(obj).__name__}")
    return obj


def validate_plan_and_hash_or_reject(plan: Mapping[str, Any], *, stage: str = "PLAN_VALIDATE"):
    """
    Wrapper: run existing PlanSchema validation, then enforce HASH_ENFORCED rules.

    Returns your existing "validated plan" structure on success.
    On failure: MUST emit RejectionRecord (LOCKED), then raise (or return an error object),
    consistent with your existing safety subsystem conventions.
    """
    plan_d = _as_dict(plan, name="plan")

    # 1) Existing schema validation (already implemented in your subsystem)
    # Replace `validate_plan_schema(...)` with your actual function name.
    try:
        validated = validate_plan_schema(plan_d)  # type: ignore[name-defined]
    except Exception as e:
        # Must already be handled by your existing code path; keep as-is.
        raise

    # 2) Hash validation mode dispatch
    try:
        mode = read_hash_validation_mode(validated)
    except Exception as e:
        # Missing determinism is structural per locked rules.
        # Emit RejectionRecord with stop_state = HALT_STRUCTURAL.
        emit_rejection_record(  # type: ignore[name-defined]
            rejection_stage=stage,
            stop_state="HALT_STRUCTURAL",
            failure_codes=["MISSING_DETERMINISM_ENVELOPE"],
            authoritative_refs=[
                {"ref_type": "plan", "ref_id": validated.get("plan_id", "<missing>")}
            ],
            detail=str(e),
        )
        raise

    if mode == HASH_MODE_ENFORCED:
        try:
            ok, computed = validate_plan_hash_enforced(validated)
        except Exception as e:
            emit_rejection_record(  # type: ignore[name-defined]
                rejection_stage=stage,
                stop_state="HALT_STRUCTURAL",
                failure_codes=["PLAN_HASH_RECOMPUTE_FAILED"],
                authoritative_refs=[
                    {"ref_type": "plan", "ref_id": validated.get("plan_id", "<missing>")}
                ],
                detail=str(e),
            )
            raise

        if not ok:
            emit_rejection_record(  # type: ignore[name-defined]
                rejection_stage=stage,
                stop_state="HALT_CONFLICT",
                failure_codes=["PLAN_HASH_MISMATCH"],
                authoritative_refs=[
                    {"ref_type": "plan", "ref_id": validated.get("plan_id", "<missing>")},
                    {"ref_type": "plan_hash_claimed", "ref_id": validated.get("plan_hash")},
                    {"ref_type": "plan_hash_computed", "ref_id": computed},
                ],
                detail="HASH_ENFORCED mismatch between claimed plan_hash and canonical recomputation",
            )
            raise ValueError("Plan hash mismatch (HASH_ENFORCED)")

    # HASH_DEFERRED: do not recompute here (locked behavior); ApprovalRecord must match plan_hash.
    return validated

```

## Payload 74

- Message: `e08658f1-e2f7-4dcf-89d9-4d2c2fc89287` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/safety/tests/test_plan_hashing.py`
- Redactions: 0

```python
# src/aletheia_forensis/safety/tests/test_plan_hashing.py
from __future__ import annotations

import copy

import pytest

from aletheia_forensis.safety.plan_hash import (
    HASH_MODE_ENFORCED,
    compute_plan_hash,
    validate_plan_hash_enforced,
)


def _minimal_plan_base():
    # Minimal “shape” for hashing tests; your schema may require more.
    # Add fields here only if your PlanSchema_1 requires them.
    return {
        "schema_version": "PlanSchema:1",
        "plan_id": "blake3:" + ("a" * 64),
        "plan_hash": "blake3:" + ("b" * 64),  # overwritten in tests
        "evidence_snapshot_id": "blake3:" + ("e" * 64),
        "policy_snapshot_id": "blake3:" + ("p" * 64),
        "stop_state": "RESOLVED",
        "determinism_envelope": {
            "schema_version": "DeterminismEnvelopeSchema:1",
            "hash_validation_mode": HASH_MODE_ENFORCED,
            "file_hash": "blake3:" + ("f" * 64),
            "extractor_binary_hash": "blake3:" + ("1" * 64),
            "extractor_config_hash": "blake3:" + ("2" * 64),
            "model_hash": None,
            "advisory_retrieval_set_id": None,
        },
        "actions": [
            {
                "action_id": "A1",
                "action_type": "NOOP_TEST",  # must exist if schema constrains this; otherwise harmless
                "target_evidence_ids": ["blake3:" + ("t" * 64)],
                "reversibility": {"reversible": True, "rollback_strategy": "NONE"},
            }
        ],
    }


def test_plan_hash_idempotent():
    plan = _minimal_plan_base()
    # compute hash from canonical payload (excluding plan_hash)
    h1 = compute_plan_hash(plan).computed_plan_hash
    h2 = compute_plan_hash(plan).computed_plan_hash
    assert h1 == h2


def test_plan_hash_order_invariant_for_object_keys():
    plan = _minimal_plan_base()

    # Create a semantically identical plan with scrambled key insertion order
    # while preserving list order (list order is semantically meaningful).
    plan2 = {}
    for k in reversed(list(plan.keys())):
        plan2[k] = copy.deepcopy(plan[k])

    h1 = compute_plan_hash(plan).computed_plan_hash
    h2 = compute_plan_hash(plan2).computed_plan_hash
    assert h1 == h2


def test_hash_enforced_mismatch_is_detected():
    plan = _minimal_plan_base()
    computed = compute_plan_hash(plan).computed_plan_hash

    # Claim a different hash
    plan_bad = copy.deepcopy(plan)
    plan_bad["plan_hash"] = "blake3:" + ("9" * 64)

    ok, recomputed = validate_plan_hash_enforced(plan_bad)
    assert recomputed == computed
    assert ok is False

```

## Payload 75

- Message: `e08658f1-e2f7-4dcf-89d9-4d2c2fc89287` (assistant, channel final)
- Language: `python`
- Nearby path hints: none
- Redactions: 0

```python
# src/aletheia_forensis/safety/__init__.py
from .plan_hash import compute_plan_hash, validate_plan_hash_enforced  # noqa: F401

```