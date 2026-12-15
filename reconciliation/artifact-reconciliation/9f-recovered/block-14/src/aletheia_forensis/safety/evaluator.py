from __future__ import annotations

from typing import Any, Dict, List, Optional, Sequence, Tuple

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

# dupe_mislabel CorrectionPlan schema is Draft-07 and validated there; here we treat it as an upstream artifact.
_CORRECTION_PLAN_SCHEMA_VERSION = "CorrectionPlanSchema:1"
_LOCATION_INDEX_OBJECT_TYPE = "FileLocationIndex"


def _detail_reason(detail: Optional[str]) -> List[str]:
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


def _index_upstream(upstream: Optional[Sequence[Dict[str, Any]]]) -> Tuple[List[Dict[str, Any]], Optional[Dict[str, Any]]]:
    """
    Returns:
      (correction_plans, file_location_index_or_none)
    """
    plans: List[Dict[str, Any]] = []
    loc: Optional[Dict[str, Any]] = None

    for a in (upstream or []):
        if not isinstance(a, dict):
            continue
        if a.get("schema_version") == _CORRECTION_PLAN_SCHEMA_VERSION:
            plans.append(a)
            continue
        if a.get("object_type") == _LOCATION_INDEX_OBJECT_TYPE and a.get("schema_version") == "1.0":
            loc = a

    return plans, loc


def _location_map(loc_index: Dict[str, Any]) -> Dict[str, List[str]]:
    out: Dict[str, List[str]] = {}
    entries = loc_index.get("entries", [])
    if not isinstance(entries, list):
        return out
    for e in entries:
        if not isinstance(e, dict):
            continue
        fid = e.get("file_id")
        rps = e.get("relative_paths")
        if isinstance(fid, str) and isinstance(rps, list) and rps:
            out[fid] = [str(x) for x in rps if isinstance(x, str) and x]
    return out


def evaluate_safety(inputs: SafetyEvaluatorInputs) -> SafetyEvaluationResult:
    """
    Safety Evaluator (Subsystem 5d)

    Upgraded behavior (still NO EXECUTION):
    - validates plan schema + snapshot binding
    - reads upstream artifacts (trace-only) to derive DryRunReport.would_happen:
        * CorrectionPlanSchema:1 plan_items become steps
      and checks that FileLocationIndex exists and covers the target_file_id(s).
    - emits ApprovalRequest when and only when all steps are executable in principle
      (i.e., location coverage exists and no structural blockers detected)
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

    plan_id = inputs.plan.get("plan_id")
    upstream_plan_ids = inputs.plan.get("upstream_plan_ids")

    if not isinstance(plan_id, str) or len(plan_id) < 10:
        return _stop(inputs=inputs, stop_state="HALT_STRUCTURAL", reasons=["PLAN_ID_INVALID"])

    if not isinstance(upstream_plan_ids, list) or not upstream_plan_ids:
        return _stop(inputs=inputs, stop_state="HALT_STRUCTURAL", reasons=["UPSTREAM_PLAN_IDS_INVALID"])

    # 3) Gather upstream artifacts (descriptive/trace), derive actions
    correction_plans, loc_index = _index_upstream(inputs.upstream_artifacts)

    if not correction_plans:
        # No upstream actions to evaluate => structural unknown pending
        dry_run = build_dry_run_report(
            evidence_snapshot_id=inputs.evidence_snapshot_id,
            policy_snapshot_id=inputs.policy_snapshot_id,
            toolchain_manifest_id=inputs.toolchain_manifest_id,
            inputs={"plan_ids": [plan_id], "upstream_object_ids": sorted([str(x) for x in upstream_plan_ids])},
            would_happen=[{"action": "NO_UPSTREAM_ACTIONS", "target_ids": [plan_id], "reversible": True, "notes": "No CorrectionPlanSchema:1 artifacts provided to evaluator."}],
            would_not_happen=["No filesystem mutations will occur without CorrectionPlan upstream artifacts."],
            cannot_happen=[],
            stop_state="UNKNOWN_PENDING",
            approval_request_allowed=False,
            explanation="Missing upstream CorrectionPlan artifacts; nothing to approve.",
        )
        validate_dry_run_report_strict(dry_run)
        return SafetyDryRunResult(kind="DRY_RUN", dry_run_report=dry_run, approval_request=None)

    if loc_index is None:
        # Without location index, we cannot even validate executability; block approval.
        dry_run = build_dry_run_report(
            evidence_snapshot_id=inputs.evidence_snapshot_id,
            policy_snapshot_id=inputs.policy_snapshot_id,
            toolchain_manifest_id=inputs.toolchain_manifest_id,
            inputs={"plan_ids": [plan_id], "upstream_object_ids": sorted([str(x) for x in upstream_plan_ids])},
            would_happen=[{"action": "DERIVED_ACTIONS_PRESENT_BUT_NO_LOCATION_INDEX", "target_ids": [plan_id], "reversible": True, "notes": "CorrectionPlan items exist but FileLocationIndex is missing; cannot apply."}],
            would_not_happen=["No filesystem mutations can be approved without a snapshot-bound FileLocationIndex."],
            cannot_happen=[{"action": "APPLY_CORRECTIONS", "blocked_by_object_ids": sorted([str(x) for x in upstream_plan_ids]), "reason": "MISSING_FILE_LOCATION_INDEX"}],
            stop_state="UNKNOWN_PENDING",
            approval_request_allowed=False,
            explanation="FileLocationIndex is required to map target_file_id -> observed relative path(s).",
        )
        validate_dry_run_report_strict(dry_run)
        return SafetyDryRunResult(kind="DRY_RUN", dry_run_report=dry_run, approval_request=None)

    loc_id = loc_index.get("file_location_index_id", "")
    loc_map = _location_map(loc_index)

    would_happen: List[Dict[str, Any]] = []
    cannot_happen: List[Dict[str, Any]] = []
    would_not_happen: List[str] = [
        "No deletes, overwrites, transcodes, remuxes, or metadata mutation (forbidden by CorrectionPlanSchema:1)."
    ]

    # Derive steps from all correction plans provided
    for cp in correction_plans:
        cp_id = str(cp.get("plan_id", ""))
        items = cp.get("plan_items", [])
        if not isinstance(items, list) or not items:
            continue

        for it in items:
            if not isinstance(it, dict):
                continue
            action_type = str(it.get("action_type", ""))
            item_id = str(it.get("item_id", ""))
            target_file_id = str(it.get("target_file_id", ""))

            notes_parts: List[str] = [f"correction_plan_id={cp_id}", f"plan_item_id={item_id}", f"action_type={action_type}"]

            if isinstance(it.get("proposed_path"), str):
                notes_parts.append(f"proposed_path={it['proposed_path']}")

## User

(deck@ExosSteamDeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis

echo "=== schema/validate.py ==="
sed -n '1,260p' src/aletheia_forensis/schema/validate.py

echo "=== schema package tree ==="
tree -a -L 4 src/aletheia_forensis/schema

echo "=== grep for validate_schema_strict registry keys ==="
rg -n "validate_schema_strict|_SCHEMAS|schema_key" -S src/aletheia_forensis/schema | head -n 200
=== schema/validate.py ===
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
=== schema package tree ===
src/aletheia_forensis/schema
├── __pycache__
│   └── validate.cpython-313.pyc
├── schemas
│   ├── cut_descriptor.schema.json
│   ├── evidence_gap.schema.json
│   ├── evidence_object.schema.json
│   ├── identity_object.schema.json
│   ├── __init__.py
│   └── __pycache__
│       └── __init__.cpython-313.pyc
└── validate.py

4 directories, 8 files
=== grep for validate_schema_strict registry keys ===
src/aletheia_forensis/schema/validate.py:30:# schema_key -> (package, filename)
src/aletheia_forensis/schema/validate.py:51:def _load_schema(schema_key: str) -> Dict[str, Any]:
src/aletheia_forensis/schema/validate.py:52:    if schema_key not in _SCHEMA_FILES:
src/aletheia_forensis/schema/validate.py:53:        raise SchemaError(f"Unknown schema key '{schema_key}'")
src/aletheia_forensis/schema/validate.py:55:    package, filename = _SCHEMA_FILES[schema_key]
src/aletheia_forensis/schema/validate.py:61:            f"Schema file not found for '{schema_key}': {package}:{filename}"
src/aletheia_forensis/schema/validate.py:67:def validate_schema_strict(schema_key: str, obj: Dict[str, Any]) -> None:
src/aletheia_forensis/schema/validate.py:72:    supported = _SUPPORTED_VERSIONS.get(schema_key)
src/aletheia_forensis/schema/validate.py:74:        raise SchemaError(f"No supported versions configured for '{schema_key}'")
src/aletheia_forensis/schema/validate.py:77:    schema = _load_schema(schema_key)
(deck@ExosSteamDeck aletheia-forensis)$ (deck@ExosSteamDeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis

echo "=== schema/validate.py ==="
sed -n '1,260p' src/aletheia_forensis/schema/validate.py

echo "=== schema package tree ==="
tree -a -L 4 src/aletheia_forensis/schema

echo "=== grep for validate_schema_strict registry keys ==="
rg -n "validate_schema_strict|_SCHEMAS|schema_key" -S src/aletheia_forensis/schema | head -n 200
=== schema/validate.py ===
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
(deck@ExosSteamDeck aletheia-forensis)$ :77:    schema = _load_schema(schema_key)ted versions configured for '{schem
bash: syntax error near unexpected token `$'
=== schema/validate.py ===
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
=== schema package tree ===
src/aletheia_forensis/schema
├── __pycache__
│   └── validate.cpython-313.pyc
├── schemas
│   ├── cut_descriptor.schema.json
│   ├── evidence_gap.schema.json
│   ├── evidence_object.schema.json
│   ├── identity_object.schema.json
│   ├── __init__.py
│   └── __pycache__
│       └── __init__.cpython-313.pyc
└── validate.py

4 directories, 8 files
=== grep for validate_schema_strict registry keys ===
src/aletheia_forensis/schema/validate.py:30:# schema_key -> (package, filename)
src/aletheia_forensis/schema/validate.py:51:def _load_schema(schema_key: str) -> Dict[str, Any]:
src/aletheia_forensis/schema/validate.py:52:    if schema_key not in _SCHEMA_FILES:
src/aletheia_forensis/schema/validate.py:53:        raise SchemaError(f"Unknown schema key '{schema_key}'")
src/aletheia_forensis/schema/validate.py:55:    package, filename = _SCHEMA_FILES[schema_key]
src/aletheia_forensis/schema/validate.py:61:            f"Schema file not found for '{schema_key}': {package}:{filename}"
src/aletheia_forensis/schema/validate.py:67:def validate_schema_strict(schema_key: str, obj: Dict[str, Any]) -> None:
src/aletheia_forensis/schema/validate.py:72:    supported = _SUPPORTED_VERSIONS.get(schema_key)
src/aletheia_forensis/schema/validate.py:74:        raise SchemaError(f"No supported versions configured for '{schema_key}'")
src/aletheia_forensis/schema/validate.py:77:    schema = _load_schema(schema_key)
bash: ===: command not found
bash: from: command not found
bash: import: command not found
bash: from: command not found
bash: from: command not found
bash: import: command not found
bash: import: command not found
bash: syntax error near unexpected token `('
bash: pass: command not found
bash: syntax error near unexpected token `('
bash: syntax error near unexpected token `('
bash: syntax error near unexpected token `('
bash: fSchema {schema_version}: missing required fields: {sorted(missing)}: command not found
bash: syntax error near unexpected token `)'
bash: syntax error near unexpected token `('
bash: syntax error near unexpected token `('
bash: fUnsupported schema_version '{version}', supported={sorted(supported)}: command not found
bash: syntax error near unexpected token `)'
bash: _SCHEMA_FILES:: command not found
bash: syntax error near unexpected token `"aletheia_forensis.schema.schemas",'
bash: syntax error near unexpected token `"aletheia_forensis.schema.schemas",'
bash: syntax error near unexpected token `"aletheia_forensis.operator.schemas",'
bash: syntax error near unexpected token `"aletheia_forensis.operator.schemas",'
bash: syntax error near unexpected token `"aletheia_forensis.operator.schemas",'
bash: syntax error near unexpected token `}'
bash: _SUPPORTED_VERSIONS:: command not found
bash: evidence_object:: command not found
bash: evidence_gap:: command not found
bash: operator_scope:: command not found
bash: doctor_report:: command not found
bash: operator_run:: command not found
bash: syntax error near unexpected token `}'
bash: syntax error near unexpected token `maxsize=None'
bash: syntax error near unexpected token `('
bash: syntax error near unexpected token `('
bash: package,: command not found
bash: try:: command not found
bash: syntax error near unexpected token `('
bash: except: command not found
bash: syntax error near unexpected token `('
bash: fSchema file not found for '{schema_key}': {package}:{filename}: command not found
bash: syntax error near unexpected token `)'
bash: syntax error near unexpected token `('
bash: syntax error near unexpected token `('
bash: syntax error near unexpected token `('
bash: syntax error near unexpected token `('
bash: syntax error near unexpected token `('
bash: syntax error near unexpected token `('
bash: syntax error near unexpected token `('
bash: syntax error near unexpected token `schema_version,'
bash: syntax error near unexpected token `('
bash: try:: command not found
bash: syntax error near unexpected token `instance=obj,'
bash: except: command not found
bash: syntax error near unexpected token `('
bash: ===: command not found
bash: src/aletheia_forensis/schema: Is a directory
bash: ├──: command not found
bash: │  : command not found
bash: ├──: command not found
bash: │  : command not found
bash: │  : command not found
bash: │  : command not found
bash: │  : command not found
bash: │  : command not found
bash: │  : command not found
bash: │  : command not found
bash: └──: command not found
bash: 4: command not found
bash: ===: command not found
bash: syntax error near unexpected token `('
bash: syntax error near unexpected token `('
bash: src/aletheia_forensis/schema/validate.py:52:: No such file or directory
bash: syntax error near unexpected token `('
bash: src/aletheia_forensis/schema/validate.py:55:: No such file or directory
bash: src/aletheia_forensis/schema/validate.py:61:: No such file or directory
bash: syntax error near unexpected token `('
bash: syntax error near unexpected token `('
bash: syntax error near unexpected token `('
bash: syntax error near unexpected token `('
bash: syntax error near unexpected token `$'
(2)(deck@ExosSteamDeck aletheia-forensis)$

## Assistant

You’re fine. The **repo didn’t change** — the mess you’re seeing is just your terminal getting fed raw Python because a previous paste got truncated and the shell interpreted fragments (`:77:` etc). Ignore that output.

What matters: `schema/validate.py` is still the old version (no `file_location_index`). So we proceed by **actually writing** the file + adding the new schema + adding the new evidence module, then running pytest.

Below is one clean, copy/paste-safe block.

---

## Fix: add `file_location_index` schema + module (full-file replacements/creates)

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

# 1) FULL FILE REPLACEMENT: src/aletheia_forensis/schema/validate.py
cat > src/aletheia_forensis/schema/validate.py <<'PY'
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

    # NEW: snapshot-bound descriptive mapping for execution/dry-run surfaces
    "file_location_index": ("aletheia_forensis.schema.schemas", "file_location_index.schema.json"),

    # operator schema store
    "operator_scope": ("aletheia_forensis.operator.schemas", "OperatorScopeSchema_1.json"),
    "doctor_report": ("aletheia_forensis.operator.schemas", "DoctorReportSchema_1.json"),
    "operator_run": ("aletheia_forensis.operator.schemas", "OperatorRunSchema_1.json"),
}

_SUPPORTED_VERSIONS: Dict[str, Set[str]] = {
    "evidence_object": {"1.0"},
    "evidence_gap": {"1.0"},
    "file_location_index": {"1.0"},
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
