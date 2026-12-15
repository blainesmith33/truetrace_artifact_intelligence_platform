# Historical fenced payloads — 9a

Source: `TrueTrace/9a. AI Operator _ Library Doctor_697fec86-4854-8327-a849-cd8f77356e01.md`

Source blob: `e855c52a4e9edeebd7b69df18157fa7699333962`

Mechanical fence pairing; not certified segmentation.

## Source lines 408–424

```
src/aletheia_forensis/operator/
├── __init__.py
├── ids.py
├── object.py
├── build.py
├── validate.py
├── runner.py
├── schemas/
│   ├── DoctorReportSchema_1.json
│   └── OperatorRunSchema_1.json
└── tests/
    ├── test_doctor_report_schema.py
    ├── test_doctor_report_binding.py
    ├── test_doctor_report_determinism.py
    └── test_operator_inertness.py
```

## Source lines 456–462

```json
{
  "schema_id": "https://aletheia-forensis/schemas/operator/DoctorReportSchema_1.json",
  "schema_version": 1,
  "doctor_report_id": "dr_xxx"
}
```

## Source lines 472–478

```json
{
  "evidence_snapshot_id": "evsnap_xxx",
  "policy_snapshot_id": "polsnap_xxx",
  "toolchain_manifest_id": "toolchain_xxx"
}
```

## Source lines 488–497

```json
{
  "determinism": {
    "file_hashes": [...],
    "schema_versions": [...],
    "model_hash": null,
    "advisory_retrieval_set_id": null
  }
}
```

## Source lines 508–518

```json
{
  "inputs": [
    {
      "artifact_id": "quality_snapshot_xxx",
      "schema_id": "...",
      "authoritative": true
    }
  ]
}
```

## Source lines 533–545

```json
{
  "findings": [
    {
      "finding_code": "DUPLICATE_CLUSTER_ACTIONABLE",
      "severity": "ACTIONABLE",
      "stop_state": "RESOLVED",
      "authoritative_refs": ["dup_cluster_xxx"],
      "recommended_action": "EMIT_CORRECTION_PLAN"
    }
  ]
}
```

## Source lines 556–565

```json
{
  "advisory_refs": [
    {
      "advisory_packet_id": "adv_xxx",
      "used_for": "explanation_only"
    }
  ]
}
```

## Source lines 746–751

```
tests/test_doctor_report_schema.py
tests/test_doctor_report_binding.py
tests/test_doctor_report_determinism.py
tests/test_operator_inertness.py
```

## Source lines 870–886

```json
{
  "schema_id": "https://aletheia-forensis/schemas/operator/OperatorRunSchema_1.json",
  "schema_version": 1,
  "operator_run_id": "oprun_xxx",

  "evidence_snapshot_id": "evsnap_xxx",
  "policy_snapshot_id": "polsnap_xxx",
  "toolchain_manifest_id": "toolchain_xxx",

  "doctor_reports": ["dr_xxx"],
  "correction_plans": ["cp_xxx"],

  "determinism": { ... },
  "created_at": "..."
}
```

## Source lines 926–930

```
tests/test_operator_plan_emission.py
tests/test_operator_no_execution.py
tests/test_operator_run_binding.py
```

## Source lines 1043–1053

```python
def run_operator(
    *,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    toolchain_manifest_id: str,
    scope: OperatorScope,
    allow_advisory: bool,
) -> OperatorRun:
    ...
```

## Source lines 1073–1077

```python
class OperatorScope:
    identity_scope_ids: list[str]
    allowed_issue_types: list[str]
```

## Source lines 1146–1150

```
tests/test_operator_runner_determinism.py
tests/test_operator_runner_scope.py
tests/test_operator_runner_no_side_effects.py
```

## Source lines 1658–1660

```
src/aletheia_forensis/operator/schemas/OperatorScopeSchema_1.json
```

## Source lines 1662–1701

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "schema_id": "https://aletheia-forensis/schemas/operator/OperatorScopeSchema_1.json",
  "schema_version": 1,
  "title": "OperatorScope",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_id",
    "schema_version",
    "identity_scope_ids",
    "allowed_issue_types"
  ],
  "properties": {
    "schema_id": {
      "const": "https://aletheia-forensis/schemas/operator/OperatorScopeSchema_1.json"
    },
    "schema_version": {
      "const": 1
    },
    "identity_scope_ids": {
      "type": "array",
      "minItems": 1,
      "items": {
        "type": "string"
      },
      "description": "Explicit identity or cluster IDs the operator is allowed to examine."
    },
    "allowed_issue_types": {
      "type": "array",
      "minItems": 1,
      "items": {
        "type": "string"
      },
      "description": "Closed list of issue categories the operator may emit findings for."
    }
  }
}
```

## Source lines 1715–1717

```
src/aletheia_forensis/operator/object.py
```

## Source lines 1719–1735

```python
from dataclasses import dataclass
from typing import List

from aletheia_forensis.operator.validate import validate_operator_scope


@dataclass(frozen=True)
class OperatorScope:
    schema_id: str
    schema_version: int
    identity_scope_ids: List[str]
    allowed_issue_types: List[str]

    def validate(self) -> None:
        validate_operator_scope(self)
```

## Source lines 1747–1749

```
src/aletheia_forensis/operator/validate.py
```

## Source lines 1751–1792

```python
from aletheia_forensis.schema import validate_schema


_OPERATOR_SCOPE_SCHEMA_URI = (
    "https://aletheia-forensis/schemas/operator/OperatorScopeSchema_1.json"
)


def validate_operator_scope(scope) -> None:
    """
    Governance-critical validation.

    Hard-fails if:
    - schema mismatch
    - empty scope
    - implicit expansion attempts
    """

    validate_schema(
        obj=scope.__dict__,
        schema_uri=_OPERATOR_SCOPE_SCHEMA_URI,
    )

    if not scope.identity_scope_ids:
        raise ValueError("OperatorScope.identity_scope_ids must not be empty")

    if not scope.allowed_issue_types:
        raise ValueError("OperatorScope.allowed_issue_types must not be empty")

    for value in scope.identity_scope_ids:
        if "/" in value or "\\" in value:
            raise ValueError(
                "Filesystem paths are forbidden in OperatorScope.identity_scope_ids"
            )

    for value in scope.allowed_issue_types:
        if value.strip() != value:
            raise ValueError(
                "OperatorScope.allowed_issue_types must be canonical strings"
            )
```

## Source lines 1820–1822

```
src/aletheia_forensis/operator/tests/test_operator_scope_validation.py
```

## Source lines 1824–1875

```python
import pytest

from aletheia_forensis.operator.object import OperatorScope


def test_valid_operator_scope_passes():
    scope = OperatorScope(
        schema_id="https://aletheia-forensis/schemas/operator/OperatorScopeSchema_1.json",
        schema_version=1,
        identity_scope_ids=["identity_1", "identity_2"],
        allowed_issue_types=["DUPLICATE", "MISLABEL"],
    )

    scope.validate()


def test_empty_identity_scope_fails():
    scope = OperatorScope(
        schema_id="https://aletheia-forensis/schemas/operator/OperatorScopeSchema_1.json",
        schema_version=1,
        identity_scope_ids=[],
        allowed_issue_types=["DUPLICATE"],
    )

    with pytest.raises(ValueError):
        scope.validate()


def test_empty_issue_types_fails():
    scope = OperatorScope(
        schema_id="https://aletheia-forensis/schemas/operator/OperatorScopeSchema_1.json",
        schema_version=1,
        identity_scope_ids=["identity_1"],
        allowed_issue_types=[],
    )

    with pytest.raises(ValueError):
        scope.validate()


def test_filesystem_path_rejected():
    scope = OperatorScope(
        schema_id="https://aletheia-forensis/schemas/operator/OperatorScopeSchema_1.json",
        schema_version=1,
        identity_scope_ids=["/mnt/media/movie.mkv"],
        allowed_issue_types=["DUPLICATE"],
    )

    with pytest.raises(ValueError):
        scope.validate()
```

## Source lines 1960–1963

```python
import aletheia_forensis.operator
from aletheia_forensis.operator import runner
```

## Source lines 2004–2009

```text
operator/
├── schemas/
│   ├── DoctorReportSchema_1.json
│   └── OperatorScopeSchema_1.json
```

## Source lines 2126–2129

```text
pkg_a/foo/
pkg_b/foo/
```

## Source lines 3292–3295

```py
schema_version = obj.get("schema_version")
if not isinstance(schema_version, str): raise SchemaError(...)
```

## Source lines 3308–3391

```python
from __future__ import annotations

import json
from functools import lru_cache
from typing import Any, Dict, Set, Tuple

import importlib.resources as pkg_resources
import jsonschema


class SchemaError(ValueError):
    pass


def require_fields(obj: dict, required: set[str], schema_version: str):
    missing = required - obj.keys()
    if missing:
        raise SchemaError(
            f"Schema {schema_version}: missing required fields: {sorted(missing)}"
        )


def reject_unknown_version(version: str, supported: set[str]):
    if version not in supported:
        raise SchemaError(
            f"Unsupported schema_version '{version}', supported={sorted(supported)}"
        )


# schema_key -> (package, filename)
_SCHEMA_FILES: Dict[str, Tuple[str, str]] = {
    # core schema store
    "evidence_object": ("aletheia_forensis.schema.schemas", "evidence_object.schema.json"),
    "evidence_gap": ("aletheia_forensis.schema.schemas", "evidence_gap.schema.json"),
    # operator schema store
    "operator_scope": ("aletheia_forensis.operator.schemas", "OperatorScopeSchema_1.json"),
    "doctor_report": ("aletheia_forensis.operator.schemas", "DoctorReportSchema_1.json"),
    "operator_run": ("aletheia_forensis.operator.schemas", "OperatorRunSchema_1.json"),
}

_SUPPORTED_VERSIONS: Dict[str, Set[str]] = {
    "evidence_object": {"1.0"},
    "evidence_gap": {"1.0"},
    "operator_scope": {"1.0"},
    "doctor_report": {"1.0"},
    "operator_run": {"1.0"},
}


@lru_cache(maxsize=None)
def _load_schema(schema_key: str) -> Dict[str, Any]:
    if schema_key not in _SCHEMA_FILES:
        raise SchemaError(f"Unknown schema key '{schema_key}'")

    package, filename = _SCHEMA_FILES[schema_key]

    try:
        data = pkg_resources.files(package).joinpath(filename).read_bytes()
    except FileNotFoundError as e:
        raise SchemaError(
            f"Schema file not found for '{schema_key}': {package}:{filename}"
        ) from e

    return json.loads(data.decode("utf-8"))


def validate_schema_strict(schema_key: str, obj: Dict[str, Any]) -> None:
    schema_version = obj.get("schema_version")
    if not isinstance(schema_version, str):
        raise SchemaError("Missing or non-string 'schema_version'")

    supported = _SUPPORTED_VERSIONS.get(schema_key)
    if supported is None:
        raise SchemaError(f"No supported versions configured for '{schema_key}'")
    reject_unknown_version(schema_version, supported)

    schema = _load_schema(schema_key)

    try:
        jsonschema.validate(instance=obj, schema=schema)
    except jsonschema.ValidationError as e:
        raise SchemaError(str(e)) from e
```

## Source lines 3399–3432

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "schema_id": "https://aletheia-forensis/schemas/operator/OperatorScopeSchema_1.json",
  "schema_version": "1.0",
  "title": "OperatorScopeSchema_1",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_id",
    "schema_version",
    "identity_scope_ids",
    "allowed_issue_types"
  ],
  "properties": {
    "schema_id": {
      "const": "https://aletheia-forensis/schemas/operator/OperatorScopeSchema_1.json"
    },
    "schema_version": {
      "const": "1.0"
    },
    "identity_scope_ids": {
      "type": "array",
      "minItems": 1,
      "items": { "type": "string" }
    },
    "allowed_issue_types": {
      "type": "array",
      "minItems": 1,
      "items": { "type": "string" }
    }
  }
}
```

## Source lines 3438–3556

```json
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
```

## Source lines 3562–3644

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "schema_id": "https://aletheia-forensis/schemas/operator/OperatorRunSchema_1.json",
  "schema_version": "1.0",
  "title": "OperatorRunSchema_1",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_id",
    "schema_version",
    "operator_run_id",
    "evidence_snapshot_id",
    "policy_snapshot_id",
    "toolchain_manifest_id",
    "operator_scope",
    "doctor_report_ids",
    "correction_plan_ids",
    "operator_stop_state",
    "determinism"
  ],
  "properties": {
    "schema_id": {
      "const": "https://aletheia-forensis/schemas/operator/OperatorRunSchema_1.json"
    },
    "schema_version": { "const": "1.0" },
    "operator_run_id": { "type": "string", "minLength": 1 },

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

    "doctor_report_ids": {
      "type": "array",
      "items": { "type": "string" }
    },

    "correction_plan_ids": {
      "type": "array",
      "items": { "type": "string" }
    },

    "operator_stop_state": {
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

    "determinism": {
      "type": "object",
      "additionalProperties": false,
      "required": ["doctor_report_ids", "correction_plan_ids", "model_hash", "advisory_retrieval_set_id"],
      "properties": {
        "doctor_report_ids": { "type": "array", "items": { "type": "string" } },
        "correction_plan_ids": { "type": "array", "items": { "type": "string" } },
        "model_hash": { "type": ["string", "null"] },
        "advisory_retrieval_set_id": { "type": ["string", "null"] }
      }
    },

    "created_at": { "type": "string" }
  }
}
```

## Source lines 3652–3720

```python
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
```

## Source lines 3728–3830

```python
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
```

## Source lines 3838–3859

```python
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
```

## Source lines 3867–3992

```python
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
```

## Source lines 4000–4047

```python
import pytest

from aletheia_forensis.operator.validate import validate_operator_scope_dict


def test_valid_operator_scope_passes():
    scope = {
        "schema_id": "https://aletheia-forensis/schemas/operator/OperatorScopeSchema_1.json",
        "schema_version": "1.0",
        "identity_scope_ids": ["identity_1", "identity_2"],
        "allowed_issue_types": ["DUPLICATE", "MISLABEL"],
    }
    validate_operator_scope_dict(scope)


def test_empty_identity_scope_fails():
    scope = {
        "schema_id": "https://aletheia-forensis/schemas/operator/OperatorScopeSchema_1.json",
        "schema_version": "1.0",
        "identity_scope_ids": [],
        "allowed_issue_types": ["DUPLICATE"],
    }
    with pytest.raises(Exception):
        validate_operator_scope_dict(scope)


def test_empty_issue_types_fails():
    scope = {
        "schema_id": "https://aletheia-forensis/schemas/operator/OperatorScopeSchema_1.json",
        "schema_version": "1.0",
        "identity_scope_ids": ["identity_1"],
        "allowed_issue_types": [],
    }
    with pytest.raises(Exception):
        validate_operator_scope_dict(scope)


def test_filesystem_path_rejected():
    scope = {
        "schema_id": "https://aletheia-forensis/schemas/operator/OperatorScopeSchema_1.json",
        "schema_version": "1.0",
        "identity_scope_ids": ["/mnt/media/movie.mkv"],
        "allowed_issue_types": ["DUPLICATE"],
    }
    with pytest.raises(ValueError):
        validate_operator_scope_dict(scope)
```

## Source lines 4055–4133

```python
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
```

## Source lines 4137–4198

```python
import pytest

from aletheia_forensis.operator.build import build_operator_run


def _base_run():
    return {
        "schema_id": "https://aletheia-forensis/schemas/operator/OperatorRunSchema_1.json",
        "schema_version": "1.0",
        "operator_run_id": "oprun_placeholder",

        "evidence_snapshot_id": "evsnap_1",
        "policy_snapshot_id": "polsnap_1",
        "toolchain_manifest_id": "toolchain_1",

        "operator_scope": {
            "schema_id": "https://aletheia-forensis/schemas/operator/OperatorScopeSchema_1.json",
            "schema_version": "1.0",
            "identity_scope_ids": ["id1"],
            "allowed_issue_types": ["DUPLICATE"],
        },

        "doctor_report_ids": ["dr_b", "dr_a"],
        "correction_plan_ids": [],
        "operator_stop_state": "UNKNOWN_PENDING",

        "determinism": {
            "doctor_report_ids": ["dr_b", "dr_a"],
            "correction_plan_ids": [],
            "model_hash": None,
            "advisory_retrieval_set_id": None,
        },
        "created_at": "2026-02-02T00:00:00Z",
    }


def test_operator_run_requires_some_reference():
    run = _base_run()
    out = build_operator_run(run)
    assert out["operator_run_id"].startswith("oprun_")

    run2 = _base_run()
    run2["doctor_report_ids"] = []
    run2["determinism"]["doctor_report_ids"] = []
    run2["correction_plan_ids"] = []
    run2["determinism"]["correction_plan_ids"] = []
    with pytest.raises(ValueError):
        build_operator_run(run2)


def test_operator_run_id_order_invariant():
    r1 = _base_run()
    out1 = build_operator_run(r1)

    r2 = _base_run()
    r2["doctor_report_ids"] = list(reversed(r2["doctor_report_ids"]))
    r2["determinism"]["doctor_report_ids"] = list(reversed(r2["determinism"]["doctor_report_ids"]))
    out2 = build_operator_run(r2)

    assert out1["operator_run_id"] == out2["operator_run_id"]
```

## Source lines 4204–4243

```python
import ast
import pathlib


_FORBIDDEN_IMPORT_TOPLEVEL = {
    "os",
    "pathlib",
    "shutil",
    "subprocess",
}


def _walk_py_files():
    base = pathlib.Path(__file__).resolve().parents[1]  # operator/
    for p in base.rglob("*.py"):
        # allow tests to use pathlib for scanning themselves
        if "tests" in p.parts:
            continue
        yield p


def test_operator_import_boundary():
    for path in _walk_py_files():
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    top = alias.name.split(".")[0]
                    assert top not in _FORBIDDEN_IMPORT_TOPLEVEL, (
                        f"Forbidden import '{top}' in {path}"
                    )
            elif isinstance(node, ast.ImportFrom):
                if node.module is None:
                    continue
                top = node.module.split(".")[0]
                assert top not in _FORBIDDEN_IMPORT_TOPLEVEL, (
                    f"Forbidden import '{top}' in {path}"
                )
```

## Source lines 4281–4283

```bash
PYTHONPATH=src pytest -q
```

## Source lines 4296–4298

```bash
PYTHONPATH=src pytest src/aletheia_forensis/operator/tests -q
```

## Source lines 4351–4353

```bash
python3 -m pip install pytest
```

## Source lines 4357–4359

```bash
PYTHONPATH=src pytest -q
```

## Source lines 4369–4371

```bash
PYTHONPATH=src python3 -m pytest -q
```

## Source lines 4383–4385

```bash
sudo python3 -m pip install pytest
```

## Source lines 4389–4391

```bash
PYTHONPATH=src pytest -q
```

## Source lines 4399–4401

```bash
PYTHONPATH=src python3 -m pytest -q
```

## Source lines 4442–4444

```bash
python3 --version
```

## Source lines 4456–4458

```bash
sudo pacman -S python-pip
```

## Source lines 4482–4484

```bash
ls -la .venv
```

## Source lines 4487–4489

```bash
source .venv/bin/activate
```

## Source lines 4494–4496

```bash
PYTHONPATH=src pytest -q
```

## Source lines 4499–4501

```bash
PYTHONPATH=src python -m pytest -q
```

## Source lines 4507–4509

```bash
ls -la .venv/bin
```

## Source lines 4513–4515

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q
```

## Source lines 4553–4555

```bash
source .venv/bin/activate
```

## Source lines 4558–4560

```bash
PYTHONPATH=src pytest -q
```

## Source lines 4563–4565

```bash
PYTHONPATH=src python -m pytest -q
```

## Source lines 4678–4680

```bash
source .venv/bin/activate
```

## Source lines 4684–4686

```bash
PYTHONPATH=src python -m aletheia_forensis.run_library --help
```

## Source lines 4689–4691

```bash
PYTHONPATH=src python run_library.py --help
```

## Source lines 4699–4701

```bash
PYTHONPATH=src python -m aletheia_forensis.run_library --input-dir /path/to/movies_test
```

## Source lines 4704–4706

```bash
PYTHONPATH=src python -m aletheia_forensis.run_library /path/to/movies_test
```

## Source lines 4709–4711

```bash
PYTHONPATH=src python -m aletheia_forensis.run_library --config /path/to/config.json
```

## Source lines 4750–4752

```bash
PYTHONPATH=src python run_library.py --help
```

## Source lines 4761–4763

```bash
sed -n '1,200p' run_library.py
```

## Source lines 4767–4769

```bash
sed -n '1,200p' src/aletheia_forensis/run_library.py
```

## Source lines 4782–4784

```bash
rg -n "argparse|click|typer|fire|__main__|if __name__ == '__main__'" run_library.py src/aletheia_forensis/run_library.py src/aletheia_forensis/runners -S
```

## Source lines 4793–4795

```bash
PYTHONPATH=src python -c "from aletheia_forensis.run_library import run_library; run_library(..., input_dir='...')"
```

## Source lines 4804–4806

```bash
PYTHONPATH=src python run_library.py --help
```

## Source lines 4827–4829

```
(deck@steamdeck aletheia-forensis)$ (deck@steamdeck aletheia-forensis)$ ...
```

## Source lines 4840–4842

```bash
PYTHONPATH=src python run_library.py --help
```

## Source lines 4847–4849

```bash
sed -n '1,200p' run_library.py
```

## Source lines 4852–4854

```bash
sed -n '1,200p' src/aletheia_forensis/run_library.py
```

## Source lines 4876–4878

```bash
sed -n '1,200p' src/aletheia_forensis/run_library.py
```

## Source lines 4902–4904

```bash
sed -n '1,200p' /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/run_library.py
```

## Source lines 4996–4998

```bash
PYTHONPATH=src rg -n "movies|library|scan|walk|root_dir|input_dir|media_dir|directory|pathlib\.Path\(|os\.walk\(|glob\(" src/aletheia_forensis -S
```

## Source lines 5008–5010

```bash
sed -n '1,200p' src/aletheia_forensis/dev_smoke.py
```

## Source lines 5012–5014

```bash
sed -n '1,200p' src/aletheia_forensis/dev_smoke_quality.py
```

## Source lines 5043–5045

```bash
sed -n '1,200p' src/aletheia_forensis/dev_smoke.py
```

## Source lines 5177–5179

```bash
reset
```

## Source lines 5184–5186

```bash
sed -n '1,200p' src/aletheia_forensis/dev_smoke.py
```

## Source lines 5325–5327

```bash
PYTHONPATH=src rg -n "os\.walk\(|Path\(|pathlib\.Path|rglob\(|glob\(|iterdir\(|walk\(|scan|library_root|input_dir|media_dir|movies_test" src/aletheia_forensis -S
```

## Source lines 5335–5337

```bash
PYTHONPATH=src rg -n "def main\(|if __name__ == .__main__.|argparse|click|typer" src/aletheia_forensis -S
```

## Source lines 5347–5349

```bash
PYTHONPATH=src python -m aletheia_forensis.dev_smoke
```

## Source lines 5388–5390

```bash
PYTHONPATH=src rg -n "os\.walk\(|Path\(|pathlib\.Path|rglob\(|glob\(|iterdir\(|walk\(|scan|library_root|input_dir|media_dir|movies_test" src/aletheia_forensis -S
```

## Source lines 5394–5396

```bash
PYTHONPATH=src python -m aletheia_forensis.operator.live_movies_test /path/to/movies_test
```

## Source lines 5509–5674

```python
# src/aletheia_forensis/dev_movies_test.py

from __future__ import annotations

import argparse
import os
from pathlib import Path
from typing import Iterable, List, Tuple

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


def _blake3_file(path: Path, chunk_size: int = 1024 * 1024) -> str:
    """
    Deterministic BLAKE3 hash of file contents.
    Returns: "blake3:<hex>"
    """
    h = None  # incremental hasher not available via core.hashing, so we buffer-read
    # We implement chunked hashing by collecting bytes chunks and hashing the concatenation
    # ONLY for small test sets. movies_test is expected to be tiny.

    # NOTE: If you later want scalable hashing for full libraries,
    # we should add a streaming blake3 helper in core/hashing.py.

    data_parts: List[bytes] = []
    with path.open("rb") as f:
        while True:
            b = f.read(chunk_size)
            if not b:
                break
            data_parts.append(b)
    data = b"".join(data_parts)
    digest = blake3_hash(data)
    return f"blake3:{digest}"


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
    # We must provide extractor hashes; for now we bind them deterministically to a constant config.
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
    for p in _iter_media_files(movies_root):
        file_hash = _blake3_file(p)
        size = p.stat().st_size
        files.append((file_hash, size))
        paths.append(p)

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
    print("evidence_object_ids:")
    for oid in evidence_object_ids:
        print(" -", oid)
    print("evidence_object_paths:")
    for p in persisted_paths:
        print(" -", p)


if __name__ == "__main__":
    main()
```

## Source lines 5682–5684

```bash
PYTHONPATH=src python -m aletheia_forensis.dev_movies_test /path/to/movies_test
```

## Source lines 5690–5692

```bash
PYTHONPATH=src python -m aletheia_forensis.dev_movies_test ~/movies_test
```

## Source lines 5730–5732

```bash
find /home/deck -maxdepth 4 -type d -name "movies_test" 2>/dev/null
```

## Source lines 5741–5743

```bash
PYTHONPATH=src python -m aletheia_forensis.dev_movies_test "/home/deck/WHATEVER/movies_test"
```

## Source lines 5752–5754

```bash
PYTHONPATH=src python -m aletheia_forensis.dev_movies_test "$HOME/movies_test"
```

## Source lines 5779–5781

```
(1)(deck@steamdeck aletheia-forensis)$ (deck@steamdeck aletheia-forensis)$ ...
```

## Source lines 5795–5797

```bash
find /home/deck -maxdepth 6 -type d -name "movies_test" 2>/dev/null
```

## Source lines 5801–5803

```bash
PYTHONPATH=src python -m aletheia_forensis.dev_movies_test "/home/deck/.../movies_test"
```

## Source lines 5831–5833

```bash
find /home/deck -type d -name "movies_test" 2>/dev/null
```

## Source lines 5879–5881

```bash
ls -la /run/media/deck 2>/dev/null
```

## Source lines 5885–5887

```bash
find /run/media/deck -type d -iname "*movie*" 2>/dev/null | head
```

## Source lines 5893–5896

```bash
ls -la /mnt 2>/dev/null
ls -la /media 2>/dev/null
```

## Source lines 5900–5902

```bash
find /mnt /media -type d -iname "*movie*" 2>/dev/null | head
```

## Source lines 5911–5913

```bash
find / -type f -name "SomeMovieFile.mkv" 2>/dev/null | head
```

## Source lines 5922–5924

```bash
ls -la /run/media/deck 2>/dev/null
```

## Source lines 5928–5930

```bash
ls -la /mnt /media 2>/dev/null
```

## Source lines 5946–5948

```bash
PYTHONPATH=src python -m aletheia_forensis.dev_movies_test "/run/media/deck/20 TB/movies_test"
```

## Source lines 5953–5955

```bash
PYTHONPATH=src python -m aletheia_forensis.dev_movies_test /run/media/deck/20\ TB/movies_test
```

## Source lines 5995–6012

```bash
source .venv/bin/activate
python - <<'PY'
from pathlib import Path
from blake3 import blake3

root = Path("/run/media/deck/20 TB/movies_test")
files = sorted([p for p in root.rglob("*") if p.is_file()])

print("FILES:", len(files))
for p in files:
    h = blake3()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    print(f"{p} | {p.stat().st_size} | {h.hexdigest()}")
PY
```

## Source lines 6024–6026

```bash
ls -lah "/run/media/deck/20 TB/movies_test"
```

## Source lines 6030–6032

```bash
find "/run/media/deck/20 TB/movies_test" -type f -maxdepth 3 -print
```

## Source lines 6107–6124

```bash
source .venv/bin/activate
python - <<'PY'
from pathlib import Path
from blake3 import blake3

root = Path("/run/media/deck/20 TB/movies_test")
files = sorted([p for p in root.rglob("*") if p.is_file()])

print("FILES:", len(files))
for p in files:
    h = blake3()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    print(f"{p} | {p.stat().st_size} | {h.hexdigest()}")
PY
```

## Source lines 6186–6360

```python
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
```

## Source lines 6434–6436

```bash
PYTHONPATH=src python -m aletheia_forensis.dev_movies_test "/run/media/deck/20 TB/movies_test"
```

## Source lines 6473–6679

```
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

The system analyzes, explains, proposes, and EXECUTES — it never silently acts.

Accuracy, determinism, trust, and human accountability
take precedence over blind automation.

────────────────────────────────────────
PRIMARY OBJECTIVES (PRIORITY ORDER)
────────────────────────────────────────

1. Establish Truth
   - What movie does each file represent?
   - Is it mislabeled?
   - Is it duplicate content?

2. Enforce Correctness
   - No two files containing the same movie content may exist under different names
   - Mislabeling is always an error to be identified and corrected

3. Assess Quality
   - When multiple versions of the same movie exist, determine which is best by objective playback quality

4. Improve Infrastructure (AI-Driven, Governed)
   - Diagnose problems automatically
   - Propose concrete corrective actions
   - Execute approved changes safely and transparently
   - Preserve full provenance and auditability

────────────────────────────────────────
CORE GOVERNANCE (ALWAYS IN FORCE)
────────────────────────────────────────

- Authoritative vs Descriptive Data
  Descriptive data (filenames, paths, folder names, metadata)
  MUST NOT influence decisions.
  Authoritative evidence (bytes, hashes, snapshots) always prevails.

- Determinism Envelope
  Outputs are deterministic ONLY when all inputs are identical:
    file_hash (or authoritative file_bytes)
    extractor_binary_hash
    extractor_config_hash
    schema_version
    policy_snapshot_id
    evidence_snapshot_id
    model_hash (if used)
    advisory_retrieval_set_id (if referenced)
  Any change requires a new evaluation and new artifact IDs.

- Snapshot Binding
  Every artifact MUST reference immutable:
    evidence_snapshot_id
    policy_snapshot_id

- Schema Compatibility
  Every artifact MUST validate against its declared schema version.
  Unsupported or mismatched schemas MUST HARD FAIL.

- Stop-State Algebra (Authoritative Set)
  RESOLVED
  UNKNOWN
  UNKNOWN_PENDING
  BLOCKED_HUMAN
  CONFLICT
  HALT_CONFLICT
  HALT_STRUCTURAL

  No subsystem may invent new states or aliases.
  If no state applies, the system MUST HARD FAIL.

- Advisory Non-Authority
  Advisory output is NON-AUTHORITATIVE.
  Advisory data may explain or propose,
  but MUST NEVER influence authoritative decisions.

────────────────────────────────────────
MISSION STATEMENT (AUTHORITATIVE)
────────────────────────────────────────

To create AI-powered systems that operate, adapt, and improve
complex real-world infrastructure under strict human approval
and oversight.

────────────────────────────────────────
SUBSYSTEM CONTEXT
────────────────────────────────────────

SUBSYSTEM: 9b — AI Operator / Library Doctor (Implementation & Hardening)
CHAT ROLE: IMPLEMENTATION ONLY (NO CORE DESIGN CHANGES)

Subsystem 9 turns the completed forensic core into an ACTIVE OPERATOR.

The operator:
- reads authoritative artifacts
- diagnoses problems
- emits structured DoctorReports
- proposes CorrectionPlans
- routes plans through safety / approval
- executes approved actions
- always terminates through Subsystem 6

────────────────────────────────────────
AUTHORITATIVE CURRENT STATE (HAND-OFF)
────────────────────────────────────────

Core system status:
- Evidence, Identity, Quality, Dupe/Mislabel subsystems: COMPLETE & LOCKED
- Safety / Dry-run / Approval system: COMPLETE & LOCKED
- Termination & Governance layer (Subsystem 6): COMPLETE & LOCKED
- Advisory Intelligence Layer (Subsystem 8): COMPLETE, INERT, LOCKED
- All pytest tests across repository: PASSING (100%)

Operator groundwork completed:
- operator/ package exists with schemas, validation, determinism, and import-boundary tests
- OperatorScope schema + validation hardened
- No operator code may import filesystem / OS primitives directly (enforced by tests)

Live harness established:
- A real filesystem harness exists at:
  /run/media/deck/20 TB/movies_test

- dev_movies_test runner exists (under src/aletheia_forensis/)
  and is used to:
  - walk a real directory
  - hash file contents with BLAKE3 (authoritative)
  - persist PolicySnapshot
  - persist EvidenceSnapshot
  - persist immutable EvidenceObjects
  - print per-file path, size, and file_hash
  - warn on duplicate content (same file_hash at multiple paths)

Verified live result:
- Two differently named files were proven byte-identical
- Same BLAKE3 hash → same EvidenceObject ID
- Confirms governance rule: descriptive names do not affect truth

movies_test is now the canonical live regression harness for Subsystem 9.

────────────────────────────────────────
WHAT IS EXPLICITLY NOT DONE YET
────────────────────────────────────────

- No DoctorReport producer exists yet
- No baseline “Doctor” logic exists to read artifacts and emit findings
- No CorrectionPlan generation wired into operator
- No operator-to-safety execution loop exists
- No operator-driven Claim emission exists

These are the responsibilities of Subsystem 9b onward.

────────────────────────────────────────
STARTING POINT FOR SUBSYSTEM 9b
────────────────────────────────────────

FIRST OBJECTIVE:
Implement a baseline, deterministic Library Doctor that:

1) Reads authoritative artifacts (EvidenceObjects, snapshots)
2) Detects actionable conditions (starting with duplicates)
3) Emits a DoctorReport artifact:
   - schema-validated
   - snapshot-bound
   - deterministic
   - non-authoritative
4) Uses descriptive data ONLY for explanation, never for decisions
5) Produces NO side effects
6) Can be run repeatedly against movies_test as a live harness

Constraints:
- FULL-FILE REPLACEMENTS ONLY
- NO PATCH BLOCKS
- ONE HARDENING STEP AT A TIME
- STOP IMMEDIATELY on any governance violation
- movies_test is the required proving ground for every operator step

────────────────────────────────────────
END HAND-OFF
────────────────────────────────────────
```

## Source lines 6730–6732

```
.
```

## Source lines 6814–6887

```python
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
```

## Source lines 6895–6898

```bash
source .venv/bin/activate
PYTHONPATH=src pytest -q
```

## Source lines 7003–7005

```python
DEV_TOOLCHAIN_MANIFEST_ID = "toolchain_manifest:dev_movies_test:v1"
```

## Source lines 7009–7011

```python
DEV_TOOLCHAIN_MANIFEST_ID = "blake3:" + ("d" * 64)
```
