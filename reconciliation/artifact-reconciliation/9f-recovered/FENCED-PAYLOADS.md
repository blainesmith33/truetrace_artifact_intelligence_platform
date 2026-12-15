# Historical matched fences (not current instructions)

## Block 0, line 481

```
src/aletheia_forensis/operator/cli.py
```

## Block 1, line 486

```
python -m aletheia_forensis.operator.cli <command> [options]
```

## Block 2, line 498

```
operator scan
operator plan
operator dry-run
operator apply
```

## Block 3, line 513

```
--library-root <path>        # descriptive only (never authoritative)
--policy-snapshot-id <id>    # REQUIRED
--toolchain-manifest-id <id> # REQUIRED
```

## Block 4, line 611

```
--plan-id <id>
--approval-record <path>   # ApprovalRecordSchema_1.json
```

## Block 5, line 686

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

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
```

## Block 6, line 976

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

echo "=== operator/runner.py ==="
sed -n '1,260p' src/aletheia_forensis/operator/runner.py

echo "=== operator/build.py ==="
sed -n '1,260p' src/aletheia_forensis/operator/build.py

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
```

## Block 7, line 2104

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

echo "=== dupe_mislabel/correction_plan.py ==="
sed -n '1,320p' src/aletheia_forensis/dupe_mislabel/correction_plan.py

echo "=== dupe_mislabel/*persist* (if any) ==="
rg -n "persist_.*correction|correction_plan.*persist|correction_plan_id" -S src/aletheia_forensis/dupe_mislabel src/aletheia_forensis/runners | head -n 200

echo "=== safety schemas (Plan/DryRun/ApprovalRequest/ApprovalRecord) ==="
sed -n '1,260p' src/aletheia_forensis/safety/schemas/PlanSchema_1.json
sed -n '1,340p' src/aletheia_forensis/safety/schemas/DryRunReportSchema_1.json
sed -n '1,340p' src/aletheia_forensis/safety/schemas/ApprovalRequestSchema_1.json
sed -n '1,340p' src/aletheia_forensis/safety/schemas/ApprovalRecordSchema_1.json
```

## Block 8, line 2589

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

echo "=== WHO CALLS build_correction_plan ==="
rg -n "build_correction_plan" -S src/aletheia_forensis | head -n 200

echo "=== WHO REFERENCES plan_items / action_type constants ==="
rg -n "PROPOSE_RENAME|PROPOSE_MOVE|MARK_REDUNDANT|GROUP_UNDER_CANONICAL|plan_items" -S src/aletheia_forensis | head -n 200

echo "=== DUPE_MISLABEL PERSISTENCE SURFACES (broad) ==="
rg -n "persist_|write_.*json|evidence_store|atomic|os\.replace|store_root" -S src/aletheia_forensis/dupe_mislabel src/aletheia_forensis/runners | head -n 250

echo "=== EVIDENCE STORE PATH CONVENTIONS (so we persist safely) ==="
rg -n "evidence_store_root|evidence_store|operator_reports|persist_" -S src/aletheia_forensis/runners | head -n 250
```

## Block 9, line 2751

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

echo "=== dupe_mislabel/__init__.py ==="
sed -n '1,220p' src/aletheia_forensis/dupe_mislabel/__init__.py

echo "=== dupe_mislabel/build.py ==="
sed -n '1,320p' src/aletheia_forensis/dupe_mislabel/build.py

echo "=== dupe_mislabel/canonical.py ==="
sed -n '1,320p' src/aletheia_forensis/dupe_mislabel/canonical.py

echo "=== dupe_mislabel/duplicate_object.py ==="
sed -n '1,260p' src/aletheia_forensis/dupe_mislabel/duplicate_object.py

echo "=== dupe_mislabel/mislabel_object.py ==="
sed -n '1,260p' src/aletheia_forensis/dupe_mislabel/mislabel_object.py

echo "=== dupe_mislabel/duplicate_cluster.py ==="
sed -n '1,320p' src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py

echo "=== dupe_mislabel/validate.py ==="
sed -n '1,260p' src/aletheia_forensis/dupe_mislabel/validate.py

echo "=== correction_plan schema ==="
sed -n '1,260p' src/aletheia_forensis/dupe_mislabel/schemas/correction_plan.schema.json
```

## Block 10, line 3907

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

echo "=== evidence object / file mapping ==="
rg -n "file_id|source_path|absolute_path|relative_path|media_path|path_on_disk|original_path" -S src/aletheia_forensis/evidence | head -n 200

echo "=== evidence schemas ==="
ls -la src/aletheia_forensis/evidence/schemas || true
find src/aletheia_forensis/evidence -maxdepth 3 -type f -name "*.json" -print

echo "=== evidence object definitions ==="
rg -n "class .*Evidence|dataclass.*Evidence|file_id" -S src/aletheia_forensis/evidence | head -n 200

echo "=== show evidence object module(s) that define file_id/path ==="
# pick the most likely file after the grep results; if unsure, paste these:
ls -la src/aletheia_forensis/evidence
```

## Block 11, line 4011

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

echo "=== evidence/object.py ==="
sed -n '1,260p' src/aletheia_forensis/evidence/object.py

echo "=== evidence/snapshot.py (full) ==="
sed -n '1,340p' src/aletheia_forensis/evidence/snapshot.py
```

## Block 12, line 4459

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

echo "=== schema/validate.py ==="
sed -n '1,260p' src/aletheia_forensis/schema/validate.py

echo "=== schema package tree ==="
tree -a -L 4 src/aletheia_forensis/schema

echo "=== grep for validate_schema_strict registry keys ==="
rg -n "validate_schema_strict|_SCHEMAS|schema_key" -S src/aletheia_forensis/schema | head -n 200
```

## Block 13, line 4631

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

# -------------------------
# 1) REPLACE schema/validate.py (adds file_location_index schema_key)
# -------------------------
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

    # NEW: snapshot-bound, descriptive location mapping (execution bridge)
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
PY

# -------------------------
# 2) CREATE schema/schemas/file_location_index.schema.json
# -------------------------
cat > src/aletheia_forensis/schema/schemas/file_location_index.schema.json <<'JSON'
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "FileLocationIndexSchema",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "object_type",
    "file_location_index_id",
    "evidence_snapshot_id",
    "policy_snapshot_id",
    "toolchain_manifest_id",
    "entries",
    "created_utc"
  ],
  "properties": {
    "schema_version": { "const": "1.0" },
    "object_type": { "const": "FileLocationIndex" },

    "file_location_index_id": {
      "type": "string",
      "pattern": "^blake3:[0-9a-f]{64}$"
    },

    "evidence_snapshot_id": { "type": "string", "minLength": 10 },
    "policy_snapshot_id": { "type": "string", "minLength": 10 },
    "toolchain_manifest_id": { "type": "string", "minLength": 10 },

    "entries": {
      "type": "array",
      "minItems": 1,
      "items": { "$ref": "#/definitions/entry" }
    },

    "created_utc": { "type": "string", "minLength": 10 }
  },
  "definitions": {
    "entry": {
      "type": "object",
      "additionalProperties": false,
      "required": ["file_id", "relative_paths"],
      "properties": {
        "file_id": {
          "type": "string",
          "pattern": "^blake3:[0-9a-f]{64}$"
        },
        "relative_paths": {
          "type": "array",
          "minItems": 1,
          "items": { "type": "string", "minLength": 1 }
        }
      }
    }
  }
}
JSON

# -------------------------
# 3) CREATE evidence/location_index.py
# -------------------------
cat > src/aletheia_forensis/evidence/location_index.py <<'PY'
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Iterable, List, Mapping, Sequence, Tuple

from aletheia_forensis.schema.validate import validate_schema_strict
from aletheia_forensis.storage.atomic import atomic_write_bytes
from aletheia_forensis.storage.locks import file_lock
from aletheia_forensis.util.canonical_json import canonical_json_bytes


SCHEMA_VERSION = "1.0"
OBJECT_TYPE = "FileLocationIndex"


class FileLocationIndexError(RuntimeError):
    pass


def _now_utc() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def _validate_relative_path(p: str) -> None:
    # Descriptive surface, but must be safe to interpret as *relative*.
    if not isinstance(p, str) or not p or p.strip() != p:
        raise FileLocationIndexError(f"invalid relative path: {p!r}")
    if "\x00" in p:
        raise FileLocationIndexError("relative path contains NUL byte")
    # forbid absolute POSIX paths
    if p.startswith("/"):
        raise FileLocationIndexError(f"absolute path forbidden (must be relative): {p!r}")
    # forbid Windows drive or UNC
    if len(p) >= 2 and p[1] == ":":
        raise FileLocationIndexError(f"windows drive path forbidden (must be relative): {p!r}")
    if p.startswith("\\\\"):
        raise FileLocationIndexError(f"UNC path forbidden (must be relative): {p!r}")
    # forbid traversal segments
    parts = [x for x in p.replace("\\", "/").split("/") if x]
    if any(seg == ".." for seg in parts):
        raise FileLocationIndexError(f"path traversal segment '..' forbidden: {p!r}")


def _validate_file_id(file_id: str) -> None:
    if not (isinstance(file_id, str) and file_id.startswith("blake3:") and len(file_id) >= 10):
        raise FileLocationIndexError(f"invalid file_id: {file_id!r}")


def _compute_location_index_id(material: Dict[str, Any]) -> str:
    # LOCKED derivation style (snapshot-like): prefix + canonical JSON + newline framing
    import blake3 as _blake3

    payload = b"FileLocationIndex:v1\n" + canonical_json_bytes(material) + b"\n"
    return "blake3:" + _blake3.blake3(payload).hexdigest()


@dataclass(frozen=True)
class FileLocationIndex:
    schema_version: str
    object_type: str
    file_location_index_id: str

    evidence_snapshot_id: str
    policy_snapshot_id: str
    toolchain_manifest_id: str

    entries: List[Dict[str, Any]]
    created_utc: str

    def to_dict(self) -> Dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "object_type": self.object_type,
            "file_location_index_id": self.file_location_index_id,
            "evidence_snapshot_id": self.evidence_snapshot_id,
            "policy_snapshot_id": self.policy_snapshot_id,
            "toolchain_manifest_id": self.toolchain_manifest_id,
            "entries": self.entries,
            "created_utc": self.created_utc,
        }


def build_file_location_index(
    *,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    toolchain_manifest_id: str,
    locations: Mapping[str, Sequence[str]],
) -> Dict[str, Any]:
    """
    Build a snapshot-bound mapping from file_id -> relative paths.

    Governance:
    - Paths are DESCRIPTIVE, not decision-driving.
    - Binding to evidence_snapshot_id prevents silent drift: execution must only use
      locations that are explicitly tied to the snapshot used for decisions/plans.

    Determinism:
    - ID is derived from canonical content excluding created_utc.
    - entries are sorted by file_id; path lists sorted/deduped.
    """
    entries: List[Dict[str, Any]] = []

    for file_id, rel_paths in locations.items():
        _validate_file_id(file_id)
        if not isinstance(rel_paths, Sequence) or len(rel_paths) == 0:
            raise FileLocationIndexError(f"locations[{file_id!r}] must be non-empty list/sequence")
        norm: List[str] = []
        for p in rel_paths:
            _validate_relative_path(str(p))
            norm.append(str(p).replace("\\", "/"))
        # canonicalize
        norm = sorted(set(norm))
        entries.append({"file_id": file_id, "relative_paths": norm})

    if not entries:
        raise FileLocationIndexError("FileLocationIndex.entries must be non-empty")

    entries.sort(key=lambda e: e["file_id"])

    material: Dict[str, Any] = {
        "schema_version": SCHEMA_VERSION,
        "object_type": OBJECT_TYPE,
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "entries": entries,
    }
    idx_id = _compute_location_index_id(material)

    obj: Dict[str, Any] = dict(material)
    obj["file_location_index_id"] = idx_id
    obj["created_utc"] = _now_utc()

    validate_schema_strict("file_location_index", obj)
    return obj


def _object_path(evidence_store_root: Path, file_location_index_id: str) -> Path:
    shard = file_location_index_id.split(":", 1)[1][:2]
    return (
        evidence_store_root
        / "location_index"
        / "blake3"
        / shard
        / f"{file_location_index_id}.json"
    )


def persist_file_location_index_immutable(
    *,
    evidence_store_root: Path,
    obj: Mapping[str, Any],
) -> Path:
    if not isinstance(obj, Mapping):
        raise FileLocationIndexError("obj must be a mapping")
    idx_id = obj.get("file_location_index_id")
    if not isinstance(idx_id, str) or not idx_id.startswith("blake3:"):
        raise FileLocationIndexError("obj missing/invalid file_location_index_id")

    validate_schema_strict("file_location_index", dict(obj))

    path = _object_path(evidence_store_root, idx_id)
    path.parent.mkdir(parents=True, exist_ok=True)

    data = canonical_json_bytes(dict(obj)) + b"\n"

    lock_path = path.with_suffix(path.suffix + ".lock")
    with file_lock(lock_path):
        if path.exists():
            existing = path.read_bytes()
            if existing != data:
                raise FileLocationIndexError(
                    "IMMUTABILITY VIOLATION: FileLocationIndex exists with different bytes "
                    f"(file_location_index_id={idx_id})"
                )
            return path

        atomic_write_bytes(path, data)
        return path
PY
```

## Block 14, line 4981

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

cat > src/aletheia_forensis/safety/evaluator.py <<'PY'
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
PY

# 2) CREATE: src/aletheia_forensis/schema/schemas/file_location_index.schema.json
cat > src/aletheia_forensis/schema/schemas/file_location_index.schema.json <<'JSON'
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "FileLocationIndexSchema",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "object_type",
    "file_location_index_id",
    "evidence_snapshot_id",
    "policy_snapshot_id",
    "toolchain_manifest_id",
    "entries",
    "created_utc"
  ],
  "properties": {
    "schema_version": { "const": "1.0" },
    "object_type": { "const": "FileLocationIndex" },

    "file_location_index_id": {
      "type": "string",
      "pattern": "^blake3:[0-9a-f]{64}$"
    },

    "evidence_snapshot_id": { "type": "string", "minLength": 10 },
    "policy_snapshot_id": { "type": "string", "minLength": 10 },
    "toolchain_manifest_id": { "type": "string", "minLength": 10 },

    "entries": {
      "type": "array",
      "minItems": 1,
      "items": { "$ref": "#/definitions/entry" }
    },

    "created_utc": { "type": "string", "minLength": 10 }
  },
  "definitions": {
    "entry": {
      "type": "object",
      "additionalProperties": false,
      "required": ["file_id", "relative_paths"],
      "properties": {
        "file_id": {
          "type": "string",
          "pattern": "^blake3:[0-9a-f]{64}$"
        },
        "relative_paths": {
          "type": "array",
          "minItems": 1,
          "items": { "type": "string", "minLength": 1 }
        }
      }
    }
  }
}
JSON

# 3) CREATE: src/aletheia_forensis/evidence/location_index.py
cat > src/aletheia_forensis/evidence/location_index.py <<'PY'
from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Mapping, Sequence

from aletheia_forensis.schema.validate import validate_schema_strict
from aletheia_forensis.storage.atomic import atomic_write_bytes
from aletheia_forensis.storage.locks import file_lock
from aletheia_forensis.util.canonical_json import canonical_json_bytes


SCHEMA_VERSION = "1.0"
OBJECT_TYPE = "FileLocationIndex"


class FileLocationIndexError(RuntimeError):
    pass


def _now_utc_iso_no_subseconds() -> str:
    return (
        datetime.now(timezone.utc)
        .replace(microsecond=0)
        .isoformat()
        .replace("+00:00", "Z")
    )


def _validate_file_id(file_id: str) -> None:
    if not (isinstance(file_id, str) and file_id.startswith("blake3:") and len(file_id) >= 10):
        raise FileLocationIndexError(f"invalid file_id: {file_id!r}")


def _validate_relative_path(p: str) -> str:
    if not isinstance(p, str) or not p or p.strip() != p:
        raise FileLocationIndexError(f"invalid relative path: {p!r}")
    if "\x00" in p:
        raise FileLocationIndexError("relative path contains NUL byte")

    # Normalize separators to forward slash for storage.
    p = p.replace("\\", "/")

    # Must be relative (no leading slash, no Windows drive, no UNC)
    if p.startswith("/"):
        raise FileLocationIndexError(f"absolute path forbidden (must be relative): {p!r}")
    if len(p) >= 2 and p[1] == ":":
        raise FileLocationIndexError(f"windows drive path forbidden (must be relative): {p!r}")
    if p.startswith("//"):
        raise FileLocationIndexError(f"UNC-like path forbidden (must be relative): {p!r}")

    parts = [seg for seg in p.split("/") if seg]
    if any(seg == ".." for seg in parts):
        raise FileLocationIndexError(f"path traversal '..' forbidden: {p!r}")

    return p


def _compute_id(material: Dict[str, Any]) -> str:
    import blake3 as _blake3
    payload = b"FileLocationIndex:v1\n" + canonical_json_bytes(material) + b"\n"
    return "blake3:" + _blake3.blake3(payload).hexdigest()


def build_file_location_index(
    *,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    toolchain_manifest_id: str,
    locations: Mapping[str, Sequence[str]],
) -> Dict[str, Any]:
    """
    Snapshot-bound mapping from file_id -> observed relative path(s).

    Governance:
    - DESCRIPTIVE only; not used to decide identity/quality/duplicates.
    - Required for safe execution/dry-run translation later.

    Determinism:
    - ID derived from canonical content excluding created_utc.
    - entries sorted by file_id; relative_paths sorted/deduped.
    """
    entries: list[dict[str, Any]] = []

    for file_id, rels in locations.items():
        _validate_file_id(file_id)
        if not isinstance(rels, Sequence) or len(rels) == 0:
            raise FileLocationIndexError(f"locations[{file_id!r}] must be a non-empty sequence")

        norm: list[str] = []
        for p in rels:
            norm.append(_validate_relative_path(str(p)))

        norm = sorted(set(norm))
        entries.append({"file_id": file_id, "relative_paths": norm})

    if not entries:
        raise FileLocationIndexError("entries must be non-empty")

    entries.sort(key=lambda e: e["file_id"])

    material: Dict[str, Any] = {
        "schema_version": SCHEMA_VERSION,
        "object_type": OBJECT_TYPE,
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "entries": entries,
    }

    idx_id = _compute_id(material)

    obj: Dict[str, Any] = dict(material)
    obj["file_location_index_id"] = idx_id
    obj["created_utc"] = _now_utc_iso_no_subseconds()

    validate_schema_strict("file_location_index", obj)
    return obj


def _object_path(evidence_store_root: Path, file_location_index_id: str) -> Path:
    shard = file_location_index_id.split(":", 1)[1][:2]
    return evidence_store_root / "location_index" / "blake3" / shard / f"{file_location_index_id}.json"


def persist_file_location_index_immutable(
    *,
    evidence_store_root: Path,
    obj: Dict[str, Any],
) -> Path:
    validate_schema_strict("file_location_index", obj)

    idx_id = obj.get("file_location_index_id")
    if not isinstance(idx_id, str) or not idx_id.startswith("blake3:"):
        raise FileLocationIndexError("missing/invalid file_location_index_id")

    path = _object_path(evidence_store_root, idx_id)
    path.parent.mkdir(parents=True, exist_ok=True)

    data = canonical_json_bytes(obj) + b"\n"

    lock_path = path.with_suffix(path.suffix + ".lock")
    with file_lock(lock_path):
        if path.exists():
            existing = path.read_bytes()
            if existing != data:
                raise FileLocationIndexError(
                    "IMMUTABILITY VIOLATION: FileLocationIndex exists with different bytes "
                    f"(file_location_index_id={idx_id})"
                )
            return path

        atomic_write_bytes(path, data)
        return path
PY

# 4) sanity check: schema file appears
ls -la src/aletheia_forensis/schema/schemas | rg -n "file_location_index"

# 5) run tests
PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Block 15, line 6021

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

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

    # snapshot-bound descriptive mapping for execution/dry-run surfaces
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
PY

# Prove we are not using a stale .pyc / cached import:
rm -rf src/aletheia_forensis/schema/__pycache__

PYTHONPATH=src ./.venv/bin/python -c "from aletheia_forensis.schema.validate import validate_schema_strict; print('schema.validate import OK')"

# Now rerun tests cleanly
PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Block 16, line 6224

```py
if schema_key not in _SCHEMA_FILES:
    raise SchemaError(f"Unknown schema key '{schema_key}'")
```

## Block 17, line 6239

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

# 1) FULL FILE REPLACEMENT (complete module)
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

    # snapshot-bound descriptive mapping for execution/dry-run surfaces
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
PY

# 2) PROVE THE FILE PARSES (compile reads source; this fails if truncated)
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src ./.venv/bin/python -m py_compile src/aletheia_forensis/schema/validate.py

# 3) Hard-clear caches anyway, then import
rm -rf src/aletheia_forensis/schema/__pycache__
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src ./.venv/bin/python -c "from aletheia_forensis.schema.validate import validate_schema_strict; print('schema.validate import OK (fresh)')"

# 4) Run tests
PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Block 18, line 6444

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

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

    # snapshot-bound descriptive mapping for execution/dry-run surfaces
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
PY

# prove file is complete
tail -n 20 src/aletheia_forensis/schema/validate.py

# force compile from source
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src ./.venv/bin/python -m py_compile src/aletheia_forensis/schema/validate.py

# run tests
PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Block 19, line 6658

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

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

    # snapshot-bound descriptive mapping for execution/dry-run surfaces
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
PY
```

## Block 20, line 6754

```bash
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src ./.venv/bin/python -m py_compile src/aletheia_forensis/schema/validate.py
```

## Block 21, line 6760

```bash
PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Block 22, line 6857

```bash
python - <<'PY'
from pathlib import Path
p = Path("src/aletheia_forensis/schema/validate.py")
data = p.read_bytes()
print("bytes:", len(data))
print("sha256:", __import__("hashlib").sha256(data).hexdigest())
print("tail:")
print(data[-500:].decode("utf-8", "replace"))
PY
```

## Block 23, line 6892

```bash
python - <<'PY'
from pathlib import Path
code = r'''<PASTE EXACT MODULE TEXT HERE>'''
tmp = Path("src/aletheia_forensis/schema/validate.py.tmp")
tmp.write_text(code, encoding="utf-8")
PY

PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src ./.venv/bin/python -m py_compile src/aletheia_forensis/schema/validate.py.tmp
mv src/aletheia_forensis/schema/validate.py.tmp src/aletheia_forensis/schema/validate.py
```

## Block 24, line 6911

```bash
tail -n 60 src/aletheia_forensis/schema/validate.py
```

## Block 25, line 6966

```python
# src/aletheia_forensis/tests/test_schema_validate_tripwire.py

from __future__ import annotations

import pytest

from aletheia_forensis.schema.validate import SchemaError, validate_schema_strict


def test_schema_validate_module_imports_and_executes() -> None:
    """
    Tripwire: ensures schema.validate is syntactically intact and executable.

    We deliberately avoid depending on any particular JSON schema payload here.
    If the module is truncated/corrupted, import will fail or the call will not behave as expected.
    """
    with pytest.raises(SchemaError):
        validate_schema_strict("evidence_object", {})
```

## Block 26, line 7011

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

cat > src/aletheia_forensis/tests/test_schema_validate_tripwire.py <<'PY'
# src/aletheia_forensis/tests/test_schema_validate_tripwire.py

from __future__ import annotations

import pytest

from aletheia_forensis.schema.validate import SchemaError, validate_schema_strict


def test_schema_validate_module_imports_and_executes() -> None:
    """
    Tripwire test.

    Purpose:
    - Fail hard if schema.validate.py is truncated, corrupted, or half-written.
    - Fail hard if validate_schema_strict is missing or non-functional.

    This test intentionally passes invalid input and asserts the
    *expected* SchemaError is raised.
    """
    with pytest.raises(SchemaError):
        validate_schema_strict("evidence_object", {})
PY
```

## Block 27, line 7045

```bash
PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Block 28, line 7083

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

cat > src/aletheia_forensis/evidence/file_location_index.py <<'PY'
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Iterable

from aletheia_forensis.ids.primitives import blake3_id
from aletheia_forensis.schema.validate import validate_schema_strict
from aletheia_forensis.storage.atomic import atomic_write_bytes
from aletheia_forensis.storage.locks import file_lock
from aletheia_forensis.util.canonical_json import canonical_json_bytes


SCHEMA_VERSION = "1.0"
OBJECT_TYPE = "FileLocationIndex"


@dataclass(frozen=True)
class FileLocationIndex:
    schema_version: str
    object_type: str
    file_location_index_id: str

    evidence_snapshot_id: str
    policy_snapshot_id: str

    files: Dict[str, str]  # file_id -> absolute_path (descriptive only)

    def to_dict(self) -> dict:
        return {
            "schema_version": self.schema_version,
            "object_type": self.object_type,
            "file_location_index_id": self.file_location_index_id,
            "evidence_snapshot_id": self.evidence_snapshot_id,
            "policy_snapshot_id": self.policy_snapshot_id,
            "files": self.files,
        }

    @classmethod
    def build(
        cls,
        *,
        evidence_snapshot_id: str,
        policy_snapshot_id: str,
        file_map: Dict[str, str],
    ) -> "FileLocationIndex":
        material = {
            "schema_version": SCHEMA_VERSION,
            "object_type": OBJECT_TYPE,
            "evidence_snapshot_id": evidence_snapshot_id,
            "policy_snapshot_id": policy_snapshot_id,
            "files": dict(sorted(file_map.items())),
        }

        file_location_index_id = blake3_id(canonical_json_bytes(material))

        obj = cls(
            schema_version=SCHEMA_VERSION,
            object_type=OBJECT_TYPE,
            file_location_index_id=file_location_index_id,
            evidence_snapshot_id=evidence_snapshot_id,
            policy_snapshot_id=policy_snapshot_id,
            files=material["files"],
        )

        validate_schema_strict("file_location_index", obj.to_dict())
        return obj


def _object_path(root: Path, idx_id: str) -> Path:
    shard = idx_id[:2]
    return root / "objects" / "blake3" / shard / f"{idx_id}.json"


def persist_file_location_index(
    *,
    evidence_store_root: Path,
    index: FileLocationIndex,
) -> Path:
    path = _object_path(evidence_store_root, index.file_location_index_id)
    path.parent.mkdir(parents=True, exist_ok=True)

    data = canonical_json_bytes(index.to_dict())

    lock_path = path.with_suffix(path.suffix + ".lock")
    with file_lock(lock_path):
        if path.exists():
            existing = path.read_bytes()
            if existing != data:
                raise RuntimeError(
                    "IMMUTABILITY VIOLATION: FileLocationIndex exists with different bytes "
                    f"(file_location_index_id={index.file_location_index_id})"
                )
            return path

        atomic_write_bytes(path, data)
        return path
PY
```

## Block 29, line 7191

```bash
cat > src/aletheia_forensis/tests/test_file_location_index.py <<'PY'
from __future__ import annotations

from pathlib import Path

from aletheia_forensis.evidence.file_location_index import (
    FileLocationIndex,
    persist_file_location_index,
)


def test_file_location_index_build_and_persist(tmp_path: Path) -> None:
    idx = FileLocationIndex.build(
        evidence_snapshot_id="blake3:" + "a" * 64,
        policy_snapshot_id="blake3:" + "b" * 64,
        file_map={
            "blake3:" + "1" * 64: "/media/movies/A.mkv",
            "blake3:" + "2" * 64: "/media/movies/B.mkv",
        },
    )

    out = persist_file_location_index(
        evidence_store_root=tmp_path,
        index=idx,
    )

    assert out.exists()
    assert out.read_text()
PY
```

## Block 30, line 7227

```bash
PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Block 31, line 7484

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
```

## Block 32, line 7490

```bash
cat > src/aletheia_forensis/evidence/file_location_index.py <<'PY'
from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Iterable, List, Mapping, Sequence, Tuple, Union

from aletheia_forensis.ids.primitives import blake3_id
from aletheia_forensis.schema.validate import validate_schema_strict
from aletheia_forensis.storage.atomic import atomic_write_bytes
from aletheia_forensis.storage.locks import file_lock
from aletheia_forensis.util.canonical_json import canonical_json_bytes


SCHEMA_VERSION = "1.0"
OBJECT_TYPE = "FileLocationIndex"


def _utc_now_iso_no_subseconds() -> str:
    return (
        datetime.now(timezone.utc)
        .replace(microsecond=0)
        .isoformat()
        .replace("+00:00", "Z")
    )


def _normalize_entries(
    file_paths: Mapping[str, Union[str, Sequence[str]]],
) -> List[Dict[str, Any]]:
    entries: List[Dict[str, Any]] = []
    for file_id, paths in file_paths.items():
        if isinstance(paths, str):
            rels = [paths]
        else:
            rels = list(paths)

        rels = [p for p in rels if isinstance(p, str) and p]
        rels = sorted(set(rels))

        entries.append({"file_id": file_id, "relative_paths": rels})

    # Deterministic ordering
    entries.sort(key=lambda e: e["file_id"])
    return entries


@dataclass(frozen=True)
class FileLocationIndex:
    schema_version: str
    object_type: str
    file_location_index_id: str

    evidence_snapshot_id: str
    policy_snapshot_id: str
    toolchain_manifest_id: str

    entries: List[Dict[str, Any]]
    created_utc: str

    def to_dict(self) -> Dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "object_type": self.object_type,
            "file_location_index_id": self.file_location_index_id,
            "evidence_snapshot_id": self.evidence_snapshot_id,
            "policy_snapshot_id": self.policy_snapshot_id,
            "toolchain_manifest_id": self.toolchain_manifest_id,
            "entries": self.entries,
            "created_utc": self.created_utc,
        }

    @classmethod
    def build(
        cls,
        *,
        evidence_snapshot_id: str,
        policy_snapshot_id: str,
        toolchain_manifest_id: str,
        file_paths: Mapping[str, Union[str, Sequence[str]]],
    ) -> "FileLocationIndex":
        entries = _normalize_entries(file_paths)

        # ID must be stable for identical content => exclude created_utc from id material.
        id_material = {
            "schema_version": SCHEMA_VERSION,
            "object_type": OBJECT_TYPE,
            "evidence_snapshot_id": evidence_snapshot_id,
            "policy_snapshot_id": policy_snapshot_id,
            "toolchain_manifest_id": toolchain_manifest_id,
            "entries": entries,
        }
        file_location_index_id = blake3_id(canonical_json_bytes(id_material))

        obj = cls(
            schema_version=SCHEMA_VERSION,
            object_type=OBJECT_TYPE,
            file_location_index_id=file_location_index_id,
            evidence_snapshot_id=evidence_snapshot_id,
            policy_snapshot_id=policy_snapshot_id,
            toolchain_manifest_id=toolchain_manifest_id,
            entries=entries,
            created_utc=_utc_now_iso_no_subseconds(),
        )

        validate_schema_strict("file_location_index", obj.to_dict())
        return obj


def _object_path(root: Path, idx_id: str) -> Path:
    shard = idx_id.split(":", 1)[-1][:2] if idx_id.startswith("blake3:") else idx_id[:2]
    return root / "objects" / "blake3" / shard / f"{idx_id}.json"


def _core_without_created(d: Dict[str, Any]) -> Dict[str, Any]:
    out = dict(d)
    out.pop("created_utc", None)
    return out


def persist_file_location_index(
    *,
    evidence_store_root: Path,
    index: FileLocationIndex,
) -> Path:
    path = _object_path(evidence_store_root, index.file_location_index_id)
    path.parent.mkdir(parents=True, exist_ok=True)

    # canonical bytes (includes created_utc for first-write record)
    data = canonical_json_bytes(index.to_dict())

    lock_path = path.with_suffix(path.suffix + ".lock")
    with file_lock(lock_path):
        if path.exists():
            existing_bytes = path.read_bytes()
            try:
                existing = json.loads(existing_bytes.decode("utf-8"))
            except Exception as e:
                raise RuntimeError("Existing FileLocationIndex is not valid JSON") from e

            validate_schema_strict("file_location_index", existing)

            # Immutability: all fields except created_utc must match for same id.
            want_core = _core_without_created(index.to_dict())
            have_core = _core_without_created(existing)

            if canonical_json_bytes(have_core) != canonical_json_bytes(want_core):
                raise RuntimeError(
                    "IMMUTABILITY VIOLATION: FileLocationIndex exists with different core bytes "
                    f"(file_location_index_id={index.file_location_index_id})"
                )
            return path

        atomic_write_bytes(path, data)
        return path
PY
```

## Block 33, line 7655

```bash
cat > src/aletheia_forensis/tests/test_file_location_index.py <<'PY'
from __future__ import annotations

from pathlib import Path

from aletheia_forensis.evidence.file_location_index import (
    FileLocationIndex,
    persist_file_location_index,
)


def test_file_location_index_build_and_persist(tmp_path: Path) -> None:
    idx = FileLocationIndex.build(
        evidence_snapshot_id="blake3:" + "a" * 64,
        policy_snapshot_id="blake3:" + "b" * 64,
        toolchain_manifest_id="blake3:" + "c" * 64,
        file_paths={
            "blake3:" + "1" * 64: ["movies/A.mkv"],
            "blake3:" + "2" * 64: ["movies/B.mkv"],
        },
    )

    out = persist_file_location_index(
        evidence_store_root=tmp_path,
        index=idx,
    )
    assert out.exists()

    # Rebuild with different created_utc should NOT violate immutability (core must match).
    idx2 = FileLocationIndex.build(
        evidence_snapshot_id="blake3:" + "a" * 64,
        policy_snapshot_id="blake3:" + "b" * 64,
        toolchain_manifest_id="blake3:" + "c" * 64,
        file_paths={
            "blake3:" + "1" * 64: ["movies/A.mkv"],
            "blake3:" + "2" * 64: ["movies/B.mkv"],
        },
    )
    out2 = persist_file_location_index(
        evidence_store_root=tmp_path,
        index=idx2,
    )
    assert out2 == out
PY
```

## Block 34, line 7706

```bash
PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Block 35, line 7725

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
```

## Block 36, line 7731

```bash
cat > src/aletheia_forensis/dupe_mislabel/persist.py <<'PY'
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict

from aletheia_forensis.storage.atomic import atomic_write_bytes
from aletheia_forensis.storage.locks import file_lock
from aletheia_forensis.util.canonical_json import canonical_json_bytes

from .validate import validate_artifact


class CorrectionPlanPersistError(RuntimeError):
    pass


def _id_to_filename(plan_id: str) -> str:
    return plan_id.replace(":", "_")


def correction_plan_path(evidence_store_root: Path, plan_id: str) -> Path:
    return (
        evidence_store_root
        / "plans"
        / "correction_plans"
        / "blake3"
        / f"{_id_to_filename(plan_id)}.json"
    )


def persist_correction_plan_immutable(
    *,
    evidence_store_root: Path,
    correction_plan: Dict[str, Any],
) -> Path:
    """
    Persistence rules:
    - schema must validate (dupe_mislabel validator)
    - immutable + idempotent
    - file path derived from plan_id
    """
    validate_artifact(correction_plan)

    plan_id = correction_plan.get("plan_id")
    if not isinstance(plan_id, str) or not plan_id.startswith("blake3:"):
        raise CorrectionPlanPersistError("correction_plan.plan_id must be 'blake3:<hex>'")

    out_path = correction_plan_path(evidence_store_root, plan_id)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    data = canonical_json_bytes(correction_plan) + b"\n"

    lock_path = out_path.with_suffix(out_path.suffix + ".lock")
    with file_lock(lock_path):
        if out_path.exists():
            existing_bytes = out_path.read_bytes()
            try:
                existing = json.loads(existing_bytes.decode("utf-8"))
            except Exception as e:
                raise CorrectionPlanPersistError("Existing CorrectionPlan is not valid JSON") from e

            validate_artifact(existing)

            canonical_existing = canonical_json_bytes(existing) + b"\n"
            if existing_bytes != canonical_existing:
                raise CorrectionPlanPersistError("Existing CorrectionPlan is not canonical JSON")

            if existing_bytes != data:
                raise CorrectionPlanPersistError(
                    "IMMUTABILITY VIOLATION: CorrectionPlan exists with different bytes "
                    f"(plan_id={plan_id})"
                )
            return out_path

        atomic_write_bytes(out_path, data)
        return out_path
PY
```

## Block 37, line 7815

```bash
cat > src/aletheia_forensis/runners/correction_plan_snapshot.py <<'PY'
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict

from aletheia_forensis.dupe_mislabel.persist import persist_correction_plan_immutable


def persist_correction_plan_snapshot(
    *,
    evidence_store_root: Path,
    correction_plan: Dict[str, Any],
) -> Path:
    """
    Runner surface: persist a dupe_mislabel CorrectionPlan into evidence store.

    Path:
      <evidence_store_root>/plans/correction_plans/blake3/<plan_id>.json
    """
    return persist_correction_plan_immutable(
        evidence_store_root=evidence_store_root,
        correction_plan=correction_plan,
    )
PY
```

## Block 38, line 7845

```bash
cat > src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan_persist.py <<'PY'
from __future__ import annotations

from pathlib import Path

from aletheia_forensis.dupe_mislabel.correction_plan import PlanItemInput, build_correction_plan
from aletheia_forensis.dupe_mislabel.persist import persist_correction_plan_immutable


def test_persist_correction_plan_immutable_idempotent(tmp_path: Path) -> None:
    plan = build_correction_plan(
        policy_snapshot_id="blake3:" + "a" * 64,
        evidence_snapshot_ids=["blake3:" + "b" * 64],
        toolchain_manifest_id="blake3:" + "c" * 64,
        reversibility_statement="All actions are reversible by restoring previous path/name.",
        plan_items=[
            PlanItemInput(
                action_type="PROPOSE_RENAME",
                target_file_id="blake3:" + "1" * 64,
                proposed_name="Movie (2020).mkv",
                duplicate_object_ids=["blake3:" + "2" * 64],
                evidence_ids=["blake3:" + "3" * 64],
            )
        ],
    )

    p1 = persist_correction_plan_immutable(evidence_store_root=tmp_path, correction_plan=plan)
    assert p1.exists()

    # Idempotent write
    p2 = persist_correction_plan_immutable(evidence_store_root=tmp_path, correction_plan=plan)
    assert p2 == p1
PY
```

## Block 39, line 7883

```bash
PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Block 40, line 7904

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
```

## Block 41, line 7910

```bash
cat > src/aletheia_forensis/safety/from_correction_plan.py <<'PY'
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Dict, List, Sequence, Tuple

from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.ids.primitives import blake3_id as blake3_hex

from .validate import validate_artifact as validate_safety_artifact


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _blake3_id_from_obj(obj: Dict[str, Any]) -> str:
    return "blake3:" + blake3_hex(canonical_json_bytes(obj))


@dataclass(frozen=True)
class SafetyBridgeOutputs:
    safety_plan: Dict[str, Any]
    dry_run_report: Dict[str, Any]
    approval_request: Dict[str, Any]


def _plan_step_from_item(item: Dict[str, Any]) -> Tuple[str, List[str], bool, str]:
    """
    Return (action, target_ids, reversible, notes)
    """
    action = str(item.get("action_type", ""))
    target = str(item.get("target_file_id", ""))
    reversible = True  # CorrectionPlan schema requires reversal_recipe; we treat as reversible if present.
    notes = ""
    rr = item.get("reversal_recipe")
    if isinstance(rr, str) and rr:
        notes = f"reversal_recipe={rr}"
    return (action, [target], reversible, notes)


def build_safety_bundle_from_correction_plan(
    *,
    correction_plan: Dict[str, Any],
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    toolchain_manifest_id: str,
) -> SafetyBridgeOutputs:
    """
    Bridge rules:
    - SafetyPlanSchema requires: plan_id, evidence_snapshot_id, policy_snapshot_id, upstream_plan_ids, toolchain_manifest_id
    - DryRunReportSchema requires: inputs.plan_ids, inputs.upstream_object_ids, would_happen[], would_not_happen[], cannot_happen[]
    - ApprovalRequestSchema requires: stop_state=BLOCKED_HUMAN + scope_lock digests

    NOTE: This does not execute anything. It produces governance artifacts only.
    """
    if correction_plan.get("schema_version") != "CorrectionPlanSchema:1":
        raise ValueError("correction_plan must be CorrectionPlanSchema:1")

    upstream_plan_id = correction_plan.get("plan_id")
    if not isinstance(upstream_plan_id, str):
        raise ValueError("correction_plan.plan_id missing/invalid")

    # -------------------------
    # SafetyPlan
    # -------------------------
    safety_plan_core: Dict[str, Any] = {
        "schema_version": "SafetyPlanSchema:1",
        "artifact_type": "SafetyPlan",
        # Deterministic plan_id for safety artifact from binding inputs
        "plan_id": "",  # set after hash
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "upstream_plan_ids": [upstream_plan_id],
    }
    safety_plan_id = _blake3_id_from_obj({k: v for k, v in safety_plan_core.items() if k != "plan_id"})
    safety_plan_core["plan_id"] = safety_plan_id
    validate_safety_artifact(safety_plan_core)

    # -------------------------
    # DryRunReport
    # -------------------------
    plan_items = correction_plan.get("plan_items", [])
    if not isinstance(plan_items, list) or not plan_items:
        raise ValueError("correction_plan.plan_items missing/invalid")

    # would_happen = derived plan steps (rename/move/mark redundant/group)
    would_happen: List[Dict[str, Any]] = []
    upstream_object_ids: List[str] = []
    for it in plan_items:
        if not isinstance(it, dict):
            continue
        item_id = it.get("item_id")
        if isinstance(item_id, str):
            upstream_object_ids.append(item_id)

        action, target_ids, reversible, notes = _plan_step_from_item(it)
        step: Dict[str, Any] = {"action": action, "target_ids": target_ids, "reversible": reversible}
        if notes:
            step["notes"] = notes
        would_happen.append(step)

    if not would_happen:
        raise ValueError("No valid plan steps derived from correction_plan.plan_items")

    # would_not_happen: explicitly state forbidden actions
    would_not_happen = [
        "DELETE will not occur (forbidden).",
        "OVERWRITE will not occur (forbidden).",
        "TRANSCODE/REMUX will not occur (forbidden).",
        "METADATA MUTATION will not occur (forbidden).",
        "No filesystem changes occur in dry-run.",
    ]

    cannot_happen: List[Dict[str, Any]] = []
    # We can’t compute real collisions here (CorrectionPlan encodes performed=False)
    # but we can declare that execution cannot happen without approval.
    cannot_happen.append(
        {
            "action": "EXECUTE_FILESYSTEM_MUTATION",
            "blocked_by_object_ids": [safety_plan_id],
            "reason": "Execution is blocked pending Subsystem 5 human approval.",
        }
    )

    dry_run_core: Dict[str, Any] = {
        "schema_version": "SafetyDryRunReportSchema:1",
        "artifact_type": "DryRunReport",
        "artifact_id": "",  # set after hash
        "created_utc": _now_utc_iso(),
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "inputs": {
            "plan_ids": [safety_plan_id],
            "upstream_object_ids": sorted(set(upstream_object_ids)) or [upstream_plan_id],
        },
        "would_happen": would_happen,
        "would_not_happen": would_not_happen,
        "cannot_happen": cannot_happen,
        "stop_state": "BLOCKED_HUMAN",
        "approval_request_allowed": True,
        "explanation": "Dry-run derived from dupe_mislabel CorrectionPlan. No execution performed.",
    }

    dry_run_for_id = dict(dry_run_core)
    dry_run_for_id.pop("created_utc", None)
    dry_run_for_id.pop("artifact_id", None)
    dry_run_id = _blake3_id_from_obj(dry_run_for_id)
    dry_run_core["artifact_id"] = dry_run_id
    validate_safety_artifact(dry_run_core)

    # -------------------------
    # ApprovalRequest
    # -------------------------
    # Minimal scope_lock digests: bind to would_happen / would_not_happen content.
    actions_digest = _blake3_id_from_obj({"would_happen": would_happen})
    non_actions_digest = _blake3_id_from_obj({"would_not_happen": would_not_happen, "cannot_happen": cannot_happen})

    approval_req_core: Dict[str, Any] = {
        "schema_version": "SafetyApprovalRequestSchema:1",
        "artifact_type": "ApprovalRequest",
        "artifact_id": "",  # set after hash
        "created_utc": _now_utc_iso(),
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "plan_ids": [safety_plan_id],
        "dry_run_report_id": dry_run_id,
        "stop_state": "BLOCKED_HUMAN",
        "scope_lock": {
            "actions_digest": actions_digest,
            "non_actions_digest": non_actions_digest,
        },
        "explanation": "Approval required to proceed beyond dry-run. This request binds to digests of the dry-run semantics.",
    }

    approval_for_id = dict(approval_req_core)
    approval_for_id.pop("created_utc", None)
    approval_for_id.pop("artifact_id", None)
    approval_id = _blake3_id_from_obj(approval_for_id)
    approval_req_core["artifact_id"] = approval_id
    validate_safety_artifact(approval_req_core)

    return SafetyBridgeOutputs(
        safety_plan=safety_plan_core,
        dry_run_report=dry_run_core,
        approval_request=approval_req_core,
    )
PY
```

## Block 42, line 8107

```bash
cat > src/aletheia_forensis/tests/test_safety_from_correction_plan.py <<'PY'
from __future__ import annotations

from aletheia_forensis.dupe_mislabel.correction_plan import PlanItemInput, build_correction_plan
from aletheia_forensis.safety.from_correction_plan import build_safety_bundle_from_correction_plan


def test_build_safety_bundle_from_correction_plan() -> None:
    cp = build_correction_plan(
        policy_snapshot_id="blake3:" + "a" * 64,
        evidence_snapshot_ids=["blake3:" + "b" * 64],
        toolchain_manifest_id="blake3:" + "c" * 64,
        reversibility_statement="reversible",
        plan_items=[
            PlanItemInput(
                action_type="PROPOSE_RENAME",
                target_file_id="blake3:" + "1" * 64,
                proposed_name="X.mkv",
                evidence_ids=["blake3:" + "2" * 64],
            ),
            PlanItemInput(
                action_type="PROPOSE_MOVE",
                target_file_id="blake3:" + "3" * 64,
                proposed_path="Movies/Sorted",
                evidence_ids=["blake3:" + "4" * 64],
            ),
        ],
    )

    out = build_safety_bundle_from_correction_plan(
        correction_plan=cp,
        evidence_snapshot_id="blake3:" + "b" * 64,
        policy_snapshot_id="blake3:" + "a" * 64,
        toolchain_manifest_id="blake3:" + "c" * 64,
    )

    assert out.safety_plan["schema_version"] == "SafetyPlanSchema:1"
    assert out.dry_run_report["schema_version"] == "SafetyDryRunReportSchema:1"
    assert out.approval_request["schema_version"] == "SafetyApprovalRequestSchema:1"

    assert out.dry_run_report["stop_state"] == "BLOCKED_HUMAN"
    assert out.approval_request["stop_state"] == "BLOCKED_HUMAN"
    assert out.approval_request["dry_run_report_id"] == out.dry_run_report["artifact_id"]
PY
```

## Block 43, line 8156

```bash
PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Block 44, line 8195

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

# FULL FILE REPLACEMENT: src/aletheia_forensis/safety/from_correction_plan.py
cat > src/aletheia_forensis/safety/from_correction_plan.py <<'PY'
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Dict, List, Sequence, Tuple

from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.ids.primitives import blake3_id

# Import validate module (API surface differs across iterations)
from aletheia_forensis.safety import validate as safety_validate


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _id_from_obj(obj: Dict[str, Any]) -> str:
    # ids.primitives.blake3_id already returns "blake3:<hex>"
    return blake3_id(canonical_json_bytes(obj))


def _validate_safety(obj: Dict[str, Any]) -> None:
    """
    Safety validate surface varies. Support the common variants without guessing names in callers.
    Hard-fail if no validation function exists.
    """
    # Preferred: single entrypoint
    fn = getattr(safety_validate, "validate_artifact", None)
    if callable(fn):
        fn(obj)
        return

    # Alternate common names
    fn = getattr(safety_validate, "validate", None)
    if callable(fn):
        fn(obj)
        return

    # Schema-specific validators (if present)
    sv = str(obj.get("schema_version", ""))
    if sv == "SafetyPlanSchema:1":
        fn = getattr(safety_validate, "validate_plan", None) or getattr(safety_validate, "validate_safety_plan", None)
        if callable(fn):
            fn(obj)
            return
    if sv == "SafetyDryRunReportSchema:1":
        fn = getattr(safety_validate, "validate_dry_run_report", None) or getattr(
            safety_validate, "validate_dryrun_report", None
        )
        if callable(fn):
            fn(obj)
            return
    if sv == "SafetyApprovalRequestSchema:1":
        fn = getattr(safety_validate, "validate_approval_request", None)
        if callable(fn):
            fn(obj)
            return
    if sv == "SafetyApprovalRecordSchema:1":
        fn = getattr(safety_validate, "validate_approval_record", None)
        if callable(fn):
            fn(obj)
            return

    raise RuntimeError("Safety validation entrypoint not found in aletheia_forensis.safety.validate")


@dataclass(frozen=True)
class SafetyBridgeOutputs:
    safety_plan: Dict[str, Any]
    dry_run_report: Dict[str, Any]
    approval_request: Dict[str, Any]


def _plan_step_from_item(item: Dict[str, Any]) -> Tuple[str, List[str], bool, str]:
    action = str(item.get("action_type", ""))
    target = str(item.get("target_file_id", ""))
    reversible = True  # schema requires reversal_recipe; treat as reversible
    notes = ""
    rr = item.get("reversal_recipe")
    if isinstance(rr, str) and rr:
        notes = f"reversal_recipe={rr}"
    return (action, [target], reversible, notes)


def build_safety_bundle_from_correction_plan(
    *,
    correction_plan: Dict[str, Any],
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    toolchain_manifest_id: str,
) -> SafetyBridgeOutputs:
    """
    Bridge CorrectionPlan -> SafetyPlan + DryRunReport + ApprovalRequest.

    This produces governance artifacts only. No filesystem mutation.
    """
    if correction_plan.get("schema_version") != "CorrectionPlanSchema:1":
        raise ValueError("correction_plan must be CorrectionPlanSchema:1")

    upstream_plan_id = correction_plan.get("plan_id")
    if not isinstance(upstream_plan_id, str) or not upstream_plan_id:
        raise ValueError("correction_plan.plan_id missing/invalid")

    # -------------------------
    # SafetyPlan
    # -------------------------
    safety_plan_core: Dict[str, Any] = {
        "schema_version": "SafetyPlanSchema:1",
        "artifact_type": "SafetyPlan",
        "plan_id": "",  # set after hash
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "upstream_plan_ids": [upstream_plan_id],
    }
    safety_plan_id = _id_from_obj({k: v for k, v in safety_plan_core.items() if k != "plan_id"})
    safety_plan_core["plan_id"] = safety_plan_id
    _validate_safety(safety_plan_core)

    # -------------------------
    # DryRunReport
    # -------------------------
    plan_items = correction_plan.get("plan_items", [])
    if not isinstance(plan_items, list) or not plan_items:
        raise ValueError("correction_plan.plan_items missing/invalid")

    would_happen: List[Dict[str, Any]] = []
    upstream_object_ids: List[str] = []
    for it in plan_items:
        if not isinstance(it, dict):
            continue
        item_id = it.get("item_id")
        if isinstance(item_id, str) and item_id:
            upstream_object_ids.append(item_id)

        action, target_ids, reversible, notes = _plan_step_from_item(it)
        step: Dict[str, Any] = {"action": action, "target_ids": target_ids, "reversible": reversible}
        if notes:
            step["notes"] = notes
        would_happen.append(step)

    if not would_happen:
        raise ValueError("No valid plan steps derived from correction_plan.plan_items")

    would_not_happen = [
        "DELETE will not occur (forbidden).",
        "OVERWRITE will not occur (forbidden).",
        "TRANSCODE/REMUX will not occur (forbidden).",
        "METADATA MUTATION will not occur (forbidden).",
        "No filesystem changes occur in dry-run.",
    ]

    cannot_happen: List[Dict[str, Any]] = [
        {
            "action": "EXECUTE_FILESYSTEM_MUTATION",
            "blocked_by_object_ids": [safety_plan_id],
            "reason": "Execution is blocked pending Subsystem 5 human approval.",
        }
    ]

    dry_run_core: Dict[str, Any] = {
        "schema_version": "SafetyDryRunReportSchema:1",
        "artifact_type": "DryRunReport",
        "artifact_id": "",  # set after hash
        "created_utc": _now_utc_iso(),
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "inputs": {
            "plan_ids": [safety_plan_id],
            "upstream_object_ids": sorted(set(upstream_object_ids)) or [upstream_plan_id],
        },
        "would_happen": would_happen,
        "would_not_happen": would_not_happen,
        "cannot_happen": cannot_happen,
        "stop_state": "BLOCKED_HUMAN",
        "approval_request_allowed": True,
        "explanation": "Dry-run derived from dupe_mislabel CorrectionPlan. No execution performed.",
    }

    dry_run_for_id = dict(dry_run_core)
    dry_run_for_id.pop("created_utc", None)
    dry_run_for_id.pop("artifact_id", None)
    dry_run_id = _id_from_obj(dry_run_for_id)
    dry_run_core["artifact_id"] = dry_run_id
    _validate_safety(dry_run_core)

    # -------------------------
    # ApprovalRequest
    # -------------------------
    actions_digest = _id_from_obj({"would_happen": would_happen})
    non_actions_digest = _id_from_obj({"would_not_happen": would_not_happen, "cannot_happen": cannot_happen})

    approval_req_core: Dict[str, Any] = {
        "schema_version": "SafetyApprovalRequestSchema:1",
        "artifact_type": "ApprovalRequest",
        "artifact_id": "",  # set after hash
        "created_utc": _now_utc_iso(),
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "plan_ids": [safety_plan_id],
        "dry_run_report_id": dry_run_id,
        "stop_state": "BLOCKED_HUMAN",
        "scope_lock": {
            "actions_digest": actions_digest,
            "non_actions_digest": non_actions_digest,
        },
        "explanation": "Approval required to proceed beyond dry-run. Request binds to digests of the dry-run semantics.",
    }

    approval_for_id = dict(approval_req_core)
    approval_for_id.pop("created_utc", None)
    approval_for_id.pop("artifact_id", None)
    approval_id = _id_from_obj(approval_for_id)
    approval_req_core["artifact_id"] = approval_id
    _validate_safety(approval_req_core)

    return SafetyBridgeOutputs(
        safety_plan=safety_plan_core,
        dry_run_report=dry_run_core,
        approval_request=approval_req_core,
    )
PY

PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Block 45, line 8431

```bash
python - <<'PY'
import aletheia_forensis.safety.validate as v
names = [n for n in dir(v) if n.startswith("validate")]
print("\n".join(sorted(names)))
PY
```

## Block 46, line 8616

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

# FULL FILE REPLACEMENT: src/aletheia_forensis/safety/from_correction_plan.py
cat > src/aletheia_forensis/safety/from_correction_plan.py <<'PY'
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Dict, List, Sequence, Tuple

import importlib.resources as pkg_resources
import json
import jsonschema

from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.ids.primitives import blake3_id


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _id_from_obj(obj: Dict[str, Any]) -> str:
    # ids.primitives.blake3_id already returns "blake3:<hex>"
    return blake3_id(canonical_json_bytes(obj))


# -------------------------------------------------------------------
# Safety schema validation (self-contained; no dependency on safety.validate API)
# -------------------------------------------------------------------

_SCHEMA_BY_VERSION: Dict[str, str] = {
    "SafetyPlanSchema:1": "PlanSchema_1.json",
    "SafetyDryRunReportSchema:1": "DryRunReportSchema_1.json",
    "SafetyApprovalRequestSchema:1": "ApprovalRequestSchema_1.json",
    "SafetyApprovalRecordSchema:1": "ApprovalRecordSchema_1.json",
}


def _load_safety_schema(schema_version: str) -> Dict[str, Any]:
    fname = _SCHEMA_BY_VERSION.get(schema_version)
    if fname is None:
        raise RuntimeError(f"Unsupported safety schema_version: {schema_version!r}")

    data = (
        pkg_resources.files("aletheia_forensis.safety.schemas")
        .joinpath(fname)
        .read_bytes()
    )
    return json.loads(data.decode("utf-8"))


def _validate_safety(obj: Dict[str, Any]) -> None:
    sv = obj.get("schema_version")
    if not isinstance(sv, str):
        raise RuntimeError("Safety artifact missing/non-string schema_version")

    schema = _load_safety_schema(sv)

    # Schemas are draft 2020-12
    jsonschema.Draft202012Validator(schema).validate(obj)


# -------------------------------------------------------------------
# Bridge outputs
# -------------------------------------------------------------------

@dataclass(frozen=True)
class SafetyBridgeOutputs:
    safety_plan: Dict[str, Any]
    dry_run_report: Dict[str, Any]
    approval_request: Dict[str, Any]


def _plan_step_from_item(item: Dict[str, Any]) -> Tuple[str, List[str], bool, str]:
    action = str(item.get("action_type", ""))
    target = str(item.get("target_file_id", ""))
    reversible = True  # CorrectionPlan requires reversal_recipe => treat as reversible
    notes = ""
    rr = item.get("reversal_recipe")
    if isinstance(rr, str) and rr:
        notes = f"reversal_recipe={rr}"
    return (action, [target], reversible, notes)


def build_safety_bundle_from_correction_plan(
    *,
    correction_plan: Dict[str, Any],
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    toolchain_manifest_id: str,
) -> SafetyBridgeOutputs:
    """
    Bridge CorrectionPlan -> SafetyPlan + DryRunReport + ApprovalRequest.

    Produces governance artifacts only. No filesystem mutation.
    """
    if correction_plan.get("schema_version") != "CorrectionPlanSchema:1":
        raise ValueError("correction_plan must be CorrectionPlanSchema:1")

    upstream_plan_id = correction_plan.get("plan_id")
    if not isinstance(upstream_plan_id, str) or not upstream_plan_id:
        raise ValueError("correction_plan.plan_id missing/invalid")

    # -------------------------
    # SafetyPlan
    # -------------------------
    safety_plan_core: Dict[str, Any] = {
        "schema_version": "SafetyPlanSchema:1",
        "artifact_type": "SafetyPlan",
        "plan_id": "",  # filled after hash
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "upstream_plan_ids": [upstream_plan_id],
    }

    safety_plan_id = _id_from_obj({k: v for k, v in safety_plan_core.items() if k != "plan_id"})
    safety_plan_core["plan_id"] = safety_plan_id
    _validate_safety(safety_plan_core)

    # -------------------------
    # DryRunReport
    # -------------------------
    plan_items = correction_plan.get("plan_items", [])
    if not isinstance(plan_items, list) or not plan_items:
        raise ValueError("correction_plan.plan_items missing/invalid")

    would_happen: List[Dict[str, Any]] = []
    upstream_object_ids: List[str] = []

    for it in plan_items:
        if not isinstance(it, dict):
            continue
        item_id = it.get("item_id")
        if isinstance(item_id, str) and item_id:
            upstream_object_ids.append(item_id)

        action, target_ids, reversible, notes = _plan_step_from_item(it)
        step: Dict[str, Any] = {"action": action, "target_ids": target_ids, "reversible": reversible}
        if notes:
            step["notes"] = notes
        would_happen.append(step)

    if not would_happen:
        raise ValueError("No valid plan steps derived from correction_plan.plan_items")

    would_not_happen = [
        "DELETE will not occur (forbidden).",
        "OVERWRITE will not occur (forbidden).",
        "TRANSCODE/REMUX will not occur (forbidden).",
        "METADATA MUTATION will not occur (forbidden).",
        "No filesystem changes occur in dry-run.",
    ]

    cannot_happen: List[Dict[str, Any]] = [
        {
            "action": "EXECUTE_FILESYSTEM_MUTATION",
            "blocked_by_object_ids": [safety_plan_id],
            "reason": "Execution is blocked pending Subsystem 5 human approval.",
        }
    ]

    dry_run_core: Dict[str, Any] = {
        "schema_version": "SafetyDryRunReportSchema:1",
        "artifact_type": "DryRunReport",
        "artifact_id": "",  # filled after hash
        "created_utc": _now_utc_iso(),
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "inputs": {
            "plan_ids": [safety_plan_id],
            "upstream_object_ids": sorted(set(upstream_object_ids)) or [upstream_plan_id],
        },
        "would_happen": would_happen,
        "would_not_happen": would_not_happen,
        "cannot_happen": cannot_happen,
        "stop_state": "BLOCKED_HUMAN",
        "approval_request_allowed": True,
        "explanation": "Dry-run derived from dupe_mislabel CorrectionPlan. No execution performed.",
    }

    dry_run_for_id = dict(dry_run_core)
    dry_run_for_id.pop("created_utc", None)
    dry_run_for_id.pop("artifact_id", None)
    dry_run_id = _id_from_obj(dry_run_for_id)
    dry_run_core["artifact_id"] = dry_run_id
    _validate_safety(dry_run_core)

    # -------------------------
    # ApprovalRequest
    # -------------------------
    actions_digest = _id_from_obj({"would_happen": would_happen})
    non_actions_digest = _id_from_obj({"would_not_happen": would_not_happen, "cannot_happen": cannot_happen})

    approval_req_core: Dict[str, Any] = {
        "schema_version": "SafetyApprovalRequestSchema:1",
        "artifact_type": "ApprovalRequest",
        "artifact_id": "",  # filled after hash
        "created_utc": _now_utc_iso(),
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "plan_ids": [safety_plan_id],
        "dry_run_report_id": dry_run_id,
        "stop_state": "BLOCKED_HUMAN",
        "scope_lock": {
            "actions_digest": actions_digest,
            "non_actions_digest": non_actions_digest,
        },
        "explanation": "Approval required to proceed beyond dry-run. Request binds to digests of the dry-run semantics.",
    }

    approval_for_id = dict(approval_req_core)
    approval_for_id.pop("created_utc", None)
    approval_for_id.pop("artifact_id", None)
    approval_id = _id_from_obj(approval_for_id)
    approval_req_core["artifact_id"] = approval_id
    _validate_safety(approval_req_core)

    return SafetyBridgeOutputs(
        safety_plan=safety_plan_core,
        dry_run_report=dry_run_core,
        approval_request=approval_req_core,
    )
PY

# sanity: compile + tests
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src ./.venv/bin/python -m py_compile src/aletheia_forensis/safety/from_correction_plan.py
PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Block 47, line 8852

```bash
PYTHONPATH=src ./.venv/bin/python - <<'PY'
import aletheia_forensis.safety.validate as v
print("loaded:", v.__file__)
print("validate* symbols:")
print("\n".join(sorted([n for n in dir(v) if "validate" in n.lower()])))
PY
```

## Block 48, line 8956

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

# FULL FILE REPLACEMENT: src/aletheia_forensis/safety/from_correction_plan.py
cat > src/aletheia_forensis/safety/from_correction_plan.py <<'PY'
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Dict, List, Tuple

import importlib.resources as pkg_resources
import json
import jsonschema

from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.ids.primitives import blake3_id


def _now_utc_iso() -> str:
    return (
        datetime.now(timezone.utc)
        .replace(microsecond=0)
        .isoformat()
        .replace("+00:00", "Z")
    )


def _id_from_obj(obj: Dict[str, Any]) -> str:
    # ids.primitives.blake3_id already returns "blake3:<hex>"
    return blake3_id(canonical_json_bytes(obj))


# -------------------------------------------------------------------
# Safety schema validation (self-contained; no dependency on safety.validate API)
# -------------------------------------------------------------------

_SCHEMA_BY_VERSION: Dict[str, str] = {
    "SafetyPlanSchema:1": "PlanSchema_1.json",
    "SafetyDryRunReportSchema:1": "DryRunReportSchema_1.json",
    "SafetyApprovalRequestSchema:1": "ApprovalRequestSchema_1.json",
    "SafetyApprovalRecordSchema:1": "ApprovalRecordSchema_1.json",
}


def _load_safety_schema(schema_version: str) -> Dict[str, Any]:
    fname = _SCHEMA_BY_VERSION.get(schema_version)
    if fname is None:
        raise RuntimeError(f"Unsupported safety schema_version: {schema_version!r}")

    data = (
        pkg_resources.files("aletheia_forensis.safety.schemas")
        .joinpath(fname)
        .read_bytes()
    )
    return json.loads(data.decode("utf-8"))


def _validate_safety(obj: Dict[str, Any]) -> None:
    sv = obj.get("schema_version")
    if not isinstance(sv, str):
        raise RuntimeError("Safety artifact missing/non-string schema_version")

    schema = _load_safety_schema(sv)
    jsonschema.Draft202012Validator(schema).validate(obj)


# -------------------------------------------------------------------
# Bridge outputs
# -------------------------------------------------------------------

@dataclass(frozen=True)
class SafetyBridgeOutputs:
    safety_plan: Dict[str, Any]
    dry_run_report: Dict[str, Any]
    approval_request: Dict[str, Any]


def _plan_step_from_item(item: Dict[str, Any]) -> Tuple[str, List[str], bool, str]:
    action = str(item.get("action_type", ""))
    target = str(item.get("target_file_id", ""))
    reversible = True  # CorrectionPlan requires reversal_recipe => treat as reversible
    notes = ""
    rr = item.get("reversal_recipe")
    if isinstance(rr, str) and rr:
        notes = f"reversal_recipe={rr}"
    return (action, [target], reversible, notes)


def build_safety_bundle_from_correction_plan(
    *,
    correction_plan: Dict[str, Any],
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    toolchain_manifest_id: str,
) -> SafetyBridgeOutputs:
    """
    Bridge CorrectionPlan -> SafetyPlan + DryRunReport + ApprovalRequest.

    Produces governance artifacts only. No filesystem mutation.
    """
    if correction_plan.get("schema_version") != "CorrectionPlanSchema:1":
        raise ValueError("correction_plan must be CorrectionPlanSchema:1")

    upstream_plan_id = correction_plan.get("plan_id")
    if not isinstance(upstream_plan_id, str) or not upstream_plan_id:
        raise ValueError("correction_plan.plan_id missing/invalid")

    # -------------------------
    # SafetyPlan
    # -------------------------
    safety_plan_core: Dict[str, Any] = {
        "schema_version": "SafetyPlanSchema:1",
        "artifact_type": "SafetyPlan",
        "plan_id": "",  # filled after hash
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "upstream_plan_ids": [upstream_plan_id],
    }

    safety_plan_id = _id_from_obj({k: v for k, v in safety_plan_core.items() if k != "plan_id"})
    safety_plan_core["plan_id"] = safety_plan_id
    _validate_safety(safety_plan_core)

    # -------------------------
    # DryRunReport
    # -------------------------
    plan_items = correction_plan.get("plan_items", [])
    if not isinstance(plan_items, list) or not plan_items:
        raise ValueError("correction_plan.plan_items missing/invalid")

    would_happen: List[Dict[str, Any]] = []
    upstream_object_ids: List[str] = []

    for it in plan_items:
        if not isinstance(it, dict):
            continue

        item_id = it.get("item_id")
        if isinstance(item_id, str) and item_id:
            upstream_object_ids.append(item_id)

        action, target_ids, reversible, notes = _plan_step_from_item(it)
        step: Dict[str, Any] = {"action": action, "target_ids": target_ids, "reversible": reversible}
        if notes:
            step["notes"] = notes
        would_happen.append(step)

    if not would_happen:
        raise ValueError("No valid plan steps derived from correction_plan.plan_items")

    would_not_happen = [
        "DELETE will not occur (forbidden).",
        "OVERWRITE will not occur (forbidden).",
        "TRANSCODE/REMUX will not occur (forbidden).",
        "METADATA MUTATION will not occur (forbidden).",
        "No filesystem changes occur in dry-run.",
    ]

    cannot_happen: List[Dict[str, Any]] = [
        {
            "action": "EXECUTE_FILESYSTEM_MUTATION",
            "blocked_by_object_ids": [safety_plan_id],
            "reason": "Execution is blocked pending Subsystem 5 human approval.",
        }
    ]

    dry_run_core: Dict[str, Any] = {
        "schema_version": "SafetyDryRunReportSchema:1",
        "artifact_type": "DryRunReport",
        "artifact_id": "",  # filled after hash
        "created_utc": _now_utc_iso(),
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "inputs": {
            "plan_ids": [safety_plan_id],
            "upstream_object_ids": sorted(set(upstream_object_ids)) or [upstream_plan_id],
        },
        "would_happen": would_happen,
        "would_not_happen": would_not_happen,
        "cannot_happen": cannot_happen,
        "stop_state": "BLOCKED_HUMAN",
        "approval_request_allowed": True,
        "explanation": "Dry-run derived from dupe_mislabel CorrectionPlan. No execution performed.",
    }

    dry_run_for_id = dict(dry_run_core)
    dry_run_for_id.pop("created_utc", None)
    dry_run_for_id.pop("artifact_id", None)
    dry_run_id = _id_from_obj(dry_run_for_id)
    dry_run_core["artifact_id"] = dry_run_id
    _validate_safety(dry_run_core)

    # -------------------------
    # ApprovalRequest
    # -------------------------
    actions_digest = _id_from_obj({"would_happen": would_happen})
    non_actions_digest = _id_from_obj({"would_not_happen": would_not_happen, "cannot_happen": cannot_happen})

    approval_req_core: Dict[str, Any] = {
        "schema_version": "SafetyApprovalRequestSchema:1",
        "artifact_type": "ApprovalRequest",
        "artifact_id": "",  # filled after hash
        "created_utc": _now_utc_iso(),
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "plan_ids": [safety_plan_id],
        "dry_run_report_id": dry_run_id,
        "stop_state": "BLOCKED_HUMAN",
        "scope_lock": {
            "actions_digest": actions_digest,
            "non_actions_digest": non_actions_digest,
        },
        "explanation": "Approval required to proceed beyond dry-run. Request binds to digests of the dry-run semantics.",
    }

    approval_for_id = dict(approval_req_core)
    approval_for_id.pop("created_utc", None)
    approval_for_id.pop("artifact_id", None)
    approval_id = _id_from_obj(approval_for_id)
    approval_req_core["artifact_id"] = approval_id
    _validate_safety(approval_req_core)

    return SafetyBridgeOutputs(
        safety_plan=safety_plan_core,
        dry_run_report=dry_run_core,
        approval_request=approval_req_core,
    )
PY

# sanity: compile + tests (run as separate commands, not appended on the same line)
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src ./.venv/bin/python -m py_compile src/aletheia_forensis/safety/from_correction_plan.py
PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Block 49, line 9275

```py
schema = _load_safety_schema(sv)
```

## Block 50, line 9283

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

# FULL FILE REPLACEMENT: src/aletheia_forensis/safety/from_correction_plan.py
cat > src/aletheia_forensis/safety/from_correction_plan.py <<'PY'
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Dict, List, Tuple

import importlib.resources as pkg_resources
import json
import jsonschema

from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.ids.primitives import blake3_id


def _now_utc_iso() -> str:
    return (
        datetime.now(timezone.utc)
        .replace(microsecond=0)
        .isoformat()
        .replace("+00:00", "Z")
    )


def _id_from_obj(obj: Dict[str, Any]) -> str:
    return blake3_id(canonical_json_bytes(obj))


_SCHEMA_BY_VERSION: Dict[str, str] = {
    "SafetyPlanSchema:1": "PlanSchema_1.json",
    "SafetyDryRunReportSchema:1": "DryRunReportSchema_1.json",
    "SafetyApprovalRequestSchema:1": "ApprovalRequestSchema_1.json",
    "SafetyApprovalRecordSchema:1": "ApprovalRecordSchema_1.json",
}


def _load_safety_schema(schema_version: str) -> Dict[str, Any]:
    fname = _SCHEMA_BY_VERSION.get(schema_version)
    if fname is None:
        raise RuntimeError(f"Unsupported safety schema_version: {schema_version!r}")

    data = (
        pkg_resources.files("aletheia_forensis.safety.schemas")
        .joinpath(fname)
        .read_bytes()
    )
    return json.loads(data.decode("utf-8"))


def _validate_safety(obj: Dict[str, Any]) -> None:
    sv = obj.get("schema_version")
    if not isinstance(sv, str):
        raise RuntimeError("Safety artifact missing/non-string schema_version")

    schema = _load_safety_schema(sv)
    jsonschema.Draft202012Validator(schema).validate(obj)


@dataclass(frozen=True)
class SafetyBridgeOutputs:
    safety_plan: Dict[str, Any]
    dry_run_report: Dict[str, Any]
    approval_request: Dict[str, Any]


def _plan_step_from_item(item: Dict[str, Any]) -> Tuple[str, List[str], bool, str]:
    action = str(item.get("action_type", ""))
    target = str(item.get("target_file_id", ""))
    reversible = True
    notes = ""
    rr = item.get("reversal_recipe")
    if isinstance(rr, str) and rr:
        notes = f"reversal_recipe={rr}"
    return (action, [target], reversible, notes)


def build_safety_bundle_from_correction_plan(
    *,
    correction_plan: Dict[str, Any],
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    toolchain_manifest_id: str,
) -> SafetyBridgeOutputs:
    if correction_plan.get("schema_version") != "CorrectionPlanSchema:1":
        raise ValueError("correction_plan must be CorrectionPlanSchema:1")

    upstream_plan_id = correction_plan.get("plan_id")
    if not isinstance(upstream_plan_id, str) or not upstream_plan_id:
        raise ValueError("correction_plan.plan_id missing/invalid")

    # SafetyPlan
    safety_plan_core: Dict[str, Any] = {
        "schema_version": "SafetyPlanSchema:1",
        "artifact_type": "SafetyPlan",
        "plan_id": "",
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "upstream_plan_ids": [upstream_plan_id],
    }
    safety_plan_id = _id_from_obj({k: v for k, v in safety_plan_core.items() if k != "plan_id"})
    safety_plan_core["plan_id"] = safety_plan_id
    _validate_safety(safety_plan_core)

    # DryRunReport
    plan_items = correction_plan.get("plan_items", [])
    if not isinstance(plan_items, list) or not plan_items:
        raise ValueError("correction_plan.plan_items missing/invalid")

    would_happen: List[Dict[str, Any]] = []
    upstream_object_ids: List[str] = []

    for it in plan_items:
        if not isinstance(it, dict):
            continue

        item_id = it.get("item_id")
        if isinstance(item_id, str) and item_id:
            upstream_object_ids.append(item_id)

        action, target_ids, reversible, notes = _plan_step_from_item(it)
        step: Dict[str, Any] = {"action": action, "target_ids": target_ids, "reversible": reversible}
        if notes:
            step["notes"] = notes
        would_happen.append(step)

    if not would_happen:
        raise ValueError("No valid plan steps derived from correction_plan.plan_items")

    would_not_happen = [
        "DELETE will not occur (forbidden).",
        "OVERWRITE will not occur (forbidden).",
        "TRANSCODE/REMUX will not occur (forbidden).",
        "METADATA MUTATION will not occur (forbidden).",
        "No filesystem changes occur in dry-run.",
    ]

    cannot_happen: List[Dict[str, Any]] = [
        {
            "action": "EXECUTE_FILESYSTEM_MUTATION",
            "blocked_by_object_ids": [safety_plan_id],
            "reason": "Execution is blocked pending Subsystem 5 human approval.",
        }
    ]

    dry_run_core: Dict[str, Any] = {
        "schema_version": "SafetyDryRunReportSchema:1",
        "artifact_type": "DryRunReport",
        "artifact_id": "",
        "created_utc": _now_utc_iso(),
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "inputs": {
            "plan_ids": [safety_plan_id],
            "upstream_object_ids": sorted(set(upstream_object_ids)) or [upstream_plan_id],
        },
        "would_happen": would_happen,
        "would_not_happen": would_not_happen,
        "cannot_happen": cannot_happen,
        "stop_state": "BLOCKED_HUMAN",
        "approval_request_allowed": True,
        "explanation": "Dry-run derived from dupe_mislabel CorrectionPlan. No execution performed.",
    }

    dry_run_for_id = dict(dry_run_core)
    dry_run_for_id.pop("created_utc", None)
    dry_run_for_id.pop("artifact_id", None)
    dry_run_id = _id_from_obj(dry_run_for_id)
    dry_run_core["artifact_id"] = dry_run_id
    _validate_safety(dry_run_core)

    # ApprovalRequest
    actions_digest = _id_from_obj({"would_happen": would_happen})
    non_actions_digest = _id_from_obj({"would_not_happen": would_not_happen, "cannot_happen": cannot_happen})

    approval_req_core: Dict[str, Any] = {
        "schema_version": "SafetyApprovalRequestSchema:1",
        "artifact_type": "ApprovalRequest",
        "artifact_id": "",
        "created_utc": _now_utc_iso(),
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "plan_ids": [safety_plan_id],
        "dry_run_report_id": dry_run_id,
        "stop_state": "BLOCKED_HUMAN",
        "scope_lock": {"actions_digest": actions_digest, "non_actions_digest": non_actions_digest},
        "explanation": "Approval required to proceed beyond dry-run. Request binds to digests of the dry-run semantics.",
    }

    approval_for_id = dict(approval_req_core)
    approval_for_id.pop("created_utc", None)
    approval_for_id.pop("artifact_id", None)
    approval_id = _id_from_obj(approval_for_id)
    approval_req_core["artifact_id"] = approval_id
    _validate_safety(approval_req_core)

    return SafetyBridgeOutputs(
        safety_plan=safety_plan_core,
        dry_run_report=dry_run_core,
        approval_request=approval_req_core,
    )
PY

# HARD GATES: confirm symbol exists + compile + tests
rg -n "def build_safety_bundle_from_correction_plan" src/aletheia_forensis/safety/from_correction_plan.py
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src ./.venv/bin/python -m py_compile src/aletheia_forensis/safety/from_correction_plan.py
PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Block 51, line 9582

```bash
cat > ... <<'PY'
...
@dataclass(frozen=True)
class SafetyBridgeOutputs:
PYTHONPATH=src ./.venv/bin/python -m pytest -qnv/bin/python -m py_compile ...
```

## Block 52, line 9597

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

cat > src/aletheia_forensis/safety/from_correction_plan.py <<'PY'
# ... python content ...
PY

PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src ./.venv/bin/python -m py_compile src/aletheia_forensis/safety/from_correction_plan.py
PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Block 53, line 9610

```bash
# 1) Prove the heredoc closed where you think it did
tail -n 5 src/aletheia_forensis/safety/from_correction_plan.py

# 2) Prove there are no shell tokens inside the .py
rg -n "PYTHONPATH=|pytest -q|py_compile" src/aletheia_forensis/safety/from_correction_plan.py && echo "BAD: shell leaked into .py" || echo "OK"
```

## Block 54, line 9681

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src ./.venv/bin/python - <<'PY'
from aletheia_forensis.dupe_mislabel.correction_plan import build_correction_plan, PlanItemInput
from aletheia_forensis.safety.from_correction_plan import build_safety_bundle_from_correction_plan

cp = build_correction_plan(
    policy_snapshot_id="blake3:" + "a"*64,
    evidence_snapshot_ids=["blake3:" + "b"*64],
    toolchain_manifest_id="blake3:" + "c"*64,
    reversibility_statement="reversible",
    plan_items=[
        PlanItemInput(
            action_type="PROPOSE_RENAME",
            target_file_id="blake3:" + "1"*64,
            proposed_name="X.mkv",
            evidence_ids=["blake3:" + "2"*64],
        )
    ],
)

bundle = build_safety_bundle_from_correction_plan(
    correction_plan=cp,
    evidence_snapshot_id="blake3:" + "b"*64,
    policy_snapshot_id="blake3:" + "a"*64,
    toolchain_manifest_id="blake3:" + "c"*64,
)

print("OK: safety bundle built")
for k in bundle:
    print(" -", k)
PY
```

## Block 55, line 9716

```
OK: safety bundle built
 - safety_plan
 - approval_request
 - dry_run_report
```

## Block 56, line 9796

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src ./.venv/bin/python - <<'PY'
from dataclasses import asdict
from aletheia_forensis.dupe_mislabel.correction_plan import build_correction_plan, PlanItemInput
from aletheia_forensis.safety.from_correction_plan import build_safety_bundle_from_correction_plan

cp = build_correction_plan(
    policy_snapshot_id="blake3:" + "a"*64,
    evidence_snapshot_ids=["blake3:" + "b"*64],
    toolchain_manifest_id="blake3:" + "c"*64,
    reversibility_statement="reversible",
    plan_items=[
        PlanItemInput(
            action_type="PROPOSE_RENAME",
            target_file_id="blake3:" + "1"*64,
            proposed_name="X.mkv",
            evidence_ids=["blake3:" + "2"*64],
        )
    ],
)

bundle = build_safety_bundle_from_correction_plan(
    correction_plan=cp,
    evidence_snapshot_id="blake3:" + "b"*64,
    policy_snapshot_id="blake3:" + "a"*64,
    toolchain_manifest_id="blake3:" + "c"*64,
)

d = asdict(bundle)
print("OK: safety bundle built")
print("keys:", sorted(d.keys()))
for k in sorted(d.keys()):
    v = d[k]
    print(f" - {k}: schema_version={v.get('schema_version')} artifact_type={v.get('artifact_type')}")
PY
```

## Block 57, line 9897

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

mkdir -p src/aletheia_forensis/runners

cat > src/aletheia_forensis/runners/correction_dry_run.py <<'PY'
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Iterable, List, Mapping, Optional, Sequence, Tuple

from aletheia_forensis.ids.primitives import blake3_id
from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.safety import validate as safety_validate


STOP_RESOLVED = "RESOLVED"
STOP_HALT_STRUCTURAL = "HALT_STRUCTURAL"


def _now_utc_iso() -> str:
    return (
        datetime.now(timezone.utc)
        .replace(microsecond=0)
        .isoformat()
        .replace("+00:00", "Z")
    )


def _id_from_obj(obj: Dict[str, Any]) -> str:
    # returns "blake3:<hex>"
    return blake3_id(canonical_json_bytes(obj))


def _validate_safety(obj: Dict[str, Any]) -> None:
    fn = getattr(safety_validate, "validate_safety_artifact", None)
    if callable(fn):
        fn(obj)
        return
    # fallback to strict per-type if present
    sv = str(obj.get("schema_version", ""))
    if sv == "SafetyDryRunReportSchema:1":
        fn = getattr(safety_validate, "validate_dry_run_report_strict", None)
        if callable(fn):
            fn(obj)
            return
    raise RuntimeError("No usable safety validation entrypoint found")


@dataclass(frozen=True)
class PathResolution:
    file_id: str
    current_abs_path: Optional[str]
    proposed_abs_path: Optional[str]
    notes: str


def _collect_upstream_object_ids(correction_plan: Mapping[str, Any]) -> List[str]:
    out: List[str] = []
    for it in correction_plan.get("plan_items", []) or []:
        if not isinstance(it, dict):
            continue
        out.append(str(it.get("target_file_id") or ""))
        just = it.get("justification") or {}
        if isinstance(just, dict):
            for k in ("duplicate_object_ids", "mislabel_object_ids", "evidence_ids"):
                vals = just.get(k) or []
                if isinstance(vals, list):
                    out.extend([str(x) for x in vals])
    out = [x for x in out if isinstance(x, str) and x.startswith("blake3:")]
    out = sorted(set(out))
    if not out:
        pid = str(correction_plan.get("plan_id") or "")
        if pid.startswith("blake3:"):
            out = [pid]
    return out


def _resolve_paths_for_item(
    *,
    media_root: Path,
    file_id: str,
    rel_paths: Sequence[str],
    action_type: str,
    proposed_path: Optional[str],
    proposed_name: Optional[str],
) -> PathResolution:
    # Descriptive mapping may contain multiple relative paths; we pick the first deterministically.
    rel_paths_sorted = sorted([p for p in rel_paths if isinstance(p, str) and p])
    cur_abs: Optional[str] = None
    if rel_paths_sorted:
        cur_abs = str((media_root / rel_paths_sorted[0]).resolve())

    # Only PROPOSE_* actions yield proposed destination paths
    if action_type not in ("PROPOSE_RENAME", "PROPOSE_MOVE"):
        return PathResolution(
            file_id=file_id,
            current_abs_path=cur_abs,
            proposed_abs_path=None,
            notes="non-path-mutating plan item (dry-run only)",
        )

    # Compute destination
    if cur_abs is None:
        return PathResolution(
            file_id=file_id,
            current_abs_path=None,
            proposed_abs_path=None,
            notes="missing current path mapping for file_id in FileLocationIndex",
        )

    cur_p = Path(cur_abs)
    dest_dir = cur_p.parent
    dest_name = cur_p.name

    if proposed_path is not None:
        # proposed_path is treated as library-relative folder, not absolute
        dest_dir = (media_root / proposed_path).resolve()

    if proposed_name is not None:
        dest_name = proposed_name

    dest_abs = str((dest_dir / dest_name).resolve())

    return PathResolution(
        file_id=file_id,
        current_abs_path=cur_abs,
        proposed_abs_path=dest_abs,
        notes="computed proposed destination from plan item",
    )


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
    Produces a SafetyDryRunReport (schema-valid) describing what the CorrectionPlan would do,
    using FileLocationIndex to map file_ids -> relative_paths (descriptive, snapshot-bound).

    No filesystem writes. No approvals. Pure reporting.
    """
    plan_id = str(correction_plan.get("plan_id") or "")
    if not plan_id.startswith("blake3:"):
        raise ValueError("correction_plan.plan_id missing/invalid")

    # FileLocationIndex schema uses entries[] not files{}.
    entries = file_location_index.get("entries")
    if not isinstance(entries, list) or not entries:
        raise ValueError("file_location_index.entries missing/invalid")

    file_to_relpaths: Dict[str, List[str]] = {}
    for e in entries:
        if not isinstance(e, dict):
            continue
        fid = e.get("file_id")
        rels = e.get("relative_paths")
        if isinstance(fid, str) and fid.startswith("blake3:") and isinstance(rels, list) and rels:
            file_to_relpaths[fid] = [str(x) for x in rels if isinstance(x, str)]

    would_happen: List[Dict[str, Any]] = []
    cannot_happen: List[Dict[str, Any]] = []

    for it in correction_plan.get("plan_items", []) or []:
        if not isinstance(it, dict):
            continue

        action_type = str(it.get("action_type") or "")
        target_file_id = str(it.get("target_file_id") or "")

        rels = file_to_relpaths.get(target_file_id, [])
        pr = _resolve_paths_for_item(
            media_root=media_root,
            file_id=target_file_id,
            rel_paths=rels,
            action_type=action_type,
            proposed_path=it.get("proposed_path"),
            proposed_name=it.get("proposed_name"),
        )

        if pr.current_abs_path is None:
            cannot_happen.append(
                {
                    "action": action_type or "UNKNOWN_ACTION",
                    "blocked_by_object_ids": [target_file_id] if target_file_id.startswith("blake3:") else [plan_id],
                    "reason": pr.notes,
                }
            )
            continue

        note_bits: List[str] = [pr.notes]
        note_bits.append(f"from={pr.current_abs_path}")
        if pr.proposed_abs_path is not None:
            note_bits.append(f"to={pr.proposed_abs_path}")

        would_happen.append(
            {
                "action": action_type or "UNKNOWN_ACTION",
                "target_ids": [target_file_id] if target_file_id.startswith("blake3:") else [plan_id],
                "reversible": True,
                "notes": " | ".join(note_bits),
            }
        )

    if not would_happen:
        # schema requires minItems=1 for would_happen; if everything is blocked, we still emit one step
        would_happen = [
            {
                "action": "NO_OP",
                "target_ids": [plan_id],
                "reversible": True,
                "notes": "No executable steps (all items blocked or invalid); dry-run only.",
            }
        ]

    upstream_object_ids = _collect_upstream_object_ids(correction_plan)

    approval_request_allowed = len(cannot_happen) == 0
    stop_state = STOP_RESOLVED if approval_request_allowed else STOP_HALT_STRUCTURAL

    core: Dict[str, Any] = {
        "schema_version": "SafetyDryRunReportSchema:1",
        "artifact_type": "DryRunReport",
        "created_utc": _now_utc_iso(),
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "inputs": {
            "plan_ids": [plan_id],
            "upstream_object_ids": upstream_object_ids,
        },
        "would_happen": would_happen,
        "would_not_happen": ["No filesystem changes performed (dry-run)."],
        "cannot_happen": cannot_happen,
        "stop_state": stop_state,
        "approval_request_allowed": approval_request_allowed,
        "explanation": "Dry-run report derived from CorrectionPlan + FileLocationIndex. Descriptive paths are snapshot-bound and non-authoritative.",
    }

    # Deterministic artifact_id must not depend on created_utc
    core_for_id = dict(core)
    core_for_id.pop("created_utc", None)
    artifact_id = _id_from_obj(core_for_id)

    obj = dict(core)
    obj["artifact_id"] = artifact_id

    _validate_safety(obj)
    return obj
PY
```

## Block 58, line 10160

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

cat > src/aletheia_forensis/tests/test_correction_dry_run.py <<'PY'
from __future__ import annotations

from pathlib import Path

from aletheia_forensis.dupe_mislabel.correction_plan import build_correction_plan, PlanItemInput
from aletheia_forensis.runners.correction_dry_run import build_safety_dry_run_report_from_correction_plan


def test_dry_run_report_from_correction_plan_smoke(tmp_path: Path) -> None:
    cp = build_correction_plan(
        policy_snapshot_id="blake3:" + "a" * 64,
        evidence_snapshot_ids=["blake3:" + "b" * 64],
        toolchain_manifest_id="blake3:" + "c" * 64,
        reversibility_statement="reversible",
        plan_items=[
            PlanItemInput(
                action_type="PROPOSE_RENAME",
                target_file_id="blake3:" + "1" * 64,
                proposed_name="X.mkv",
                evidence_ids=["blake3:" + "2" * 64],
            )
        ],
    )

    # Minimal FileLocationIndex-like dict matching schema: entries[] (not files{})
    fli = {
        "schema_version": "1.0",
        "object_type": "FileLocationIndex",
        "file_location_index_id": "blake3:" + "9" * 64,
        "evidence_snapshot_id": "blake3:" + "b" * 64,
        "policy_snapshot_id": "blake3:" + "a" * 64,
        "toolchain_manifest_id": "blake3:" + "c" * 64,
        "entries": [
            {
                "file_id": "blake3:" + "1" * 64,
                "relative_paths": ["Movies/A.mkv"],
            }
        ],
        "created_utc": "2026-01-01T00:00:00Z",
    }

    r = build_safety_dry_run_report_from_correction_plan(
        correction_plan=cp,
        file_location_index=fli,
        media_root=tmp_path,
        evidence_snapshot_id="blake3:" + "b" * 64,
        policy_snapshot_id="blake3:" + "a" * 64,
        toolchain_manifest_id="blake3:" + "c" * 64,
    )

    assert r["schema_version"] == "SafetyDryRunReportSchema:1"
    assert r["artifact_type"] == "DryRunReport"
    assert r["artifact_id"].startswith("blake3:")
    assert r["approval_request_allowed"] in (True, False)
    assert isinstance(r["would_happen"], list) and len(r["would_happen"]) >= 1
PY
```

## Block 59, line 10226

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Block 60, line 10260

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

cat > src/aletheia_forensis/runners/correction_apply.py <<'PY'
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Mapping, Optional, Sequence, Tuple

import os
import json

from aletheia_forensis.storage.atomic import atomic_write_bytes
from aletheia_forensis.storage.locks import file_lock
from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.ids.primitives import blake3_id

from aletheia_forensis.safety import validate as safety_validate


ACTION_PROPOSE_RENAME = "PROPOSE_RENAME"
ACTION_PROPOSE_MOVE = "PROPOSE_MOVE"
ACTION_MARK_REDUNDANT = "MARK_REDUNDANT"
ACTION_GROUP_UNDER_CANONICAL = "GROUP_UNDER_CANONICAL"

ALLOWED_APPLY_ACTIONS = {ACTION_PROPOSE_RENAME, ACTION_PROPOSE_MOVE}

STOP_RESOLVED = "RESOLVED"
STOP_BLOCKED_HUMAN = "BLOCKED_HUMAN"
STOP_HALT_STRUCTURAL = "HALT_STRUCTURAL"


def _now_utc_iso() -> str:
    return (
        datetime.now(timezone.utc)
        .replace(microsecond=0)
        .isoformat()
        .replace("+00:00", "Z")
    )


def _id_from_obj(obj: Dict[str, Any]) -> str:
    return blake3_id(canonical_json_bytes(obj))


def _validate_safety_approval_record(obj: Dict[str, Any]) -> None:
    fn = getattr(safety_validate, "validate_approval_record_strict", None)
    if callable(fn):
        fn(obj)
        return
    # fallback
    fn = getattr(safety_validate, "validate_safety_artifact", None)
    if callable(fn):
        fn(obj)
        return
    raise RuntimeError("No safety approval record validator available")


def _validate_safety_dry_run_report(obj: Dict[str, Any]) -> None:
    fn = getattr(safety_validate, "validate_dry_run_report_strict", None)
    if callable(fn):
        fn(obj)
        return
    fn = getattr(safety_validate, "validate_safety_artifact", None)
    if callable(fn):
        fn(obj)
        return
    raise RuntimeError("No safety dry-run report validator available")


def _id_to_filename(x: str) -> str:
    return x.replace(":", "_")


def _operator_reports_dir(evidence_store_root: Path) -> Path:
    return evidence_store_root / "operator_reports"


def _persist_operator_report(
    *,
    evidence_store_root: Path,
    report_obj: Dict[str, Any],
    report_id: str,
) -> Path:
    out_dir = _operator_reports_dir(evidence_store_root)
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"{_id_to_filename(report_id)}.json"
    data = canonical_json_bytes(report_obj) + b"\n"

    lock_path = out_path.with_suffix(out_path.suffix + ".lock")
    with file_lock(lock_path):
        if out_path.exists():
            existing = out_path.read_bytes()
            if existing != data:
                raise RuntimeError("IMMUTABILITY VIOLATION: operator report exists with different bytes")
            return out_path
        atomic_write_bytes(out_path, data)
        return out_path


def _file_location_map(file_location_index: Mapping[str, Any]) -> Dict[str, List[str]]:
    entries = file_location_index.get("entries")
    if not isinstance(entries, list) or not entries:
        raise ValueError("file_location_index.entries missing/invalid")

    out: Dict[str, List[str]] = {}
    for e in entries:
        if not isinstance(e, dict):
            continue
        fid = e.get("file_id")
        rels = e.get("relative_paths")
        if isinstance(fid, str) and fid.startswith("blake3:") and isinstance(rels, list) and rels:
            out[fid] = [str(x) for x in rels if isinstance(x, str) and x]
    return out


def _resolve_current_abs(
    *,
    media_root: Path,
    file_id: str,
    file_map: Dict[str, List[str]],
) -> Optional[Path]:
    rels = sorted(file_map.get(file_id, []))
    if not rels:
        return None
    return (media_root / rels[0]).resolve()


def _compute_destination(
    *,
    media_root: Path,
    current_abs: Path,
    action_type: str,
    proposed_path: Optional[str],
    proposed_name: Optional[str],
) -> Path:
    dest_dir = current_abs.parent
    dest_name = current_abs.name

    if action_type == ACTION_PROPOSE_MOVE:
        if not proposed_path:
            raise ValueError("PROPOSE_MOVE missing proposed_path")
        dest_dir = (media_root / proposed_path).resolve()

    if action_type == ACTION_PROPOSE_RENAME:
        if not proposed_name:
            raise ValueError("PROPOSE_RENAME missing proposed_name")
        dest_name = proposed_name

    # allow combined move+rename only if both fields present (schema allows only one required, but plan builder might include both)
    if proposed_path:
        dest_dir = (media_root / proposed_path).resolve()
    if proposed_name:
        dest_name = proposed_name

    return (dest_dir / dest_name).resolve()


def apply_correction_plan_with_approval(
    *,
    correction_plan: Mapping[str, Any],
    dry_run_report: Mapping[str, Any],
    approval_record: Mapping[str, Any],
    file_location_index: Mapping[str, Any],
    media_root: Path,
    evidence_store_root: Path,
) -> Dict[str, Any]:
    """
    Applies rename/move actions from CorrectionPlan ONLY if safety approval allows it.

    This is a stub executor:
    - Only PROPOSE_RENAME / PROPOSE_MOVE are executed
    - Collision checks are mandatory
    - Uses os.replace for atomic rename/move
    - Emits an immutable OperatorCorrectionApplyReport to evidence_store_root/operator_reports
    """
    # Validate safety artifacts
    _validate_safety_dry_run_report(dict(dry_run_report))
    _validate_safety_approval_record(dict(approval_record))

    plan_id = str(correction_plan.get("plan_id") or "")
    plan_hash = str(correction_plan.get("plan_hash") or "")
    if not plan_id.startswith("blake3:") or not plan_hash.startswith("blake3:"):
        raise ValueError("correction_plan missing plan_id/plan_hash")

    # Approval gating (minimal + strict)
    decision = approval_record.get("decision")
    if decision != "APPROVED":
        report = {
            "schema_version": "OperatorCorrectionApplyReport:1",
            "report_type": "CorrectionApply",
            "created_utc": _now_utc_iso(),
            "plan_id": plan_id,
            "plan_hash": plan_hash,
            "status": "BLOCKED",
            "stop_state": STOP_BLOCKED_HUMAN,
            "blockers": ["BLOCKER_NOT_APPROVED; decision!=APPROVED"],
            "applied": [],
            "skipped": [],
            "errors": [],
        }
        report_id = _id_from_obj({k: v for k, v in report.items() if k != "created_utc"})
        report["report_id"] = report_id
        _persist_operator_report(evidence_store_root=evidence_store_root, report_obj=report, report_id=report_id)
        return report

    # Bindings: approval must reference plan_id (and ideally dry-run artifact_id if present)
    bound_plan_id = str(approval_record.get("plan_id") or "")
    if bound_plan_id and bound_plan_id != plan_id:
        raise RuntimeError("APPROVAL BINDING MISMATCH: approval_record.plan_id != correction_plan.plan_id")

    dry_artifact_id = str(dry_run_report.get("artifact_id") or "")
    bound_dry = str(approval_record.get("dry_run_report_id") or approval_record.get("dry_run_report_artifact_id") or "")
    if bound_dry and dry_artifact_id and bound_dry != dry_artifact_id:
        raise RuntimeError("APPROVAL BINDING MISMATCH: approval_record dry_run_report id != provided dry_run_report")

    file_map = _file_location_map(file_location_index)

    applied: List[Dict[str, Any]] = []
    skipped: List[Dict[str, Any]] = []
    errors: List[str] = []

    for it in correction_plan.get("plan_items", []) or []:
        if not isinstance(it, dict):
            continue
        action_type = str(it.get("action_type") or "")
        target_file_id = str(it.get("target_file_id") or "")
        item_id = str(it.get("item_id") or "")

        if action_type not in ALLOWED_APPLY_ACTIONS:
            skipped.append(
                {
                    "item_id": item_id,
                    "action_type": action_type,
                    "target_file_id": target_file_id,
                    "reason": "non-executable action_type (dry-run only in this executor)",
                }
            )
            continue

        cur_abs = _resolve_current_abs(media_root=media_root, file_id=target_file_id, file_map=file_map)
        if cur_abs is None:
            skipped.append(
                {
                    "item_id": item_id,
                    "action_type": action_type,
                    "target_file_id": target_file_id,
                    "reason": "missing current path mapping in FileLocationIndex",
                }
            )
            continue

        try:
            dest_abs = _compute_destination(
                media_root=media_root,
                current_abs=cur_abs,
                action_type=action_type,
                proposed_path=it.get("proposed_path"),
                proposed_name=it.get("proposed_name"),
            )
        except Exception as e:
            errors.append(f"item_id={item_id}: destination_compute_error: {type(e).__name__}: {e}")
            continue

        # collision check (mandatory)
        collision = dest_abs.exists() and dest_abs != cur_abs
        if collision:
            errors.append(f"item_id={item_id}: collision_detected: dest exists: {dest_abs}")
            continue

        # Ensure destination directory exists
        dest_abs.parent.mkdir(parents=True, exist_ok=True)

        try:
            os.replace(str(cur_abs), str(dest_abs))
        except Exception as e:
            errors.append(f"item_id={item_id}: os.replace failed: {type(e).__name__}: {e}")
            continue

        applied.append(
            {
                "item_id": item_id,
                "action_type": action_type,
                "target_file_id": target_file_id,
                "from_abs": str(cur_abs),
                "to_abs": str(dest_abs),
            }
        )

    status = "APPLIED" if errors == [] else "PARTIAL"
    stop_state = STOP_RESOLVED if errors == [] else STOP_HALT_STRUCTURAL

    report = {
        "schema_version": "OperatorCorrectionApplyReport:1",
        "report_type": "CorrectionApply",
        "created_utc": _now_utc_iso(),
        "plan_id": plan_id,
        "plan_hash": plan_hash,
        "dry_run_report_id": dry_artifact_id,
        "approval_record_id": str(approval_record.get("artifact_id") or approval_record.get("approval_record_id") or ""),
        "status": status,
        "stop_state": stop_state,
        "blockers": [],
        "applied": applied,
        "skipped": skipped,
        "errors": errors,
    }

    report_id = _id_from_obj({k: v for k, v in report.items() if k != "created_utc"})
    report["report_id"] = report_id
    _persist_operator_report(evidence_store_root=evidence_store_root, report_obj=report, report_id=report_id)
    return report
PY
```

## Block 61, line 10581

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

cat > src/aletheia_forensis/tests/test_correction_apply.py <<'PY'
from __future__ import annotations

from pathlib import Path

from aletheia_forensis.dupe_mislabel.correction_plan import build_correction_plan, PlanItemInput
from aletheia_forensis.runners.correction_dry_run import build_safety_dry_run_report_from_correction_plan
from aletheia_forensis.runners.correction_apply import apply_correction_plan_with_approval


def _write_file(p: Path, data: bytes = b"x") -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(data)


def test_apply_blocks_without_approval(tmp_path: Path) -> None:
    media_root = tmp_path / "media"
    evidence_store = tmp_path / "evidence_store"

    # create file
    src_rel = "Movies/A.mkv"
    src_abs = media_root / src_rel
    _write_file(src_abs, b"aaa")

    cp = build_correction_plan(
        policy_snapshot_id="blake3:" + "a" * 64,
        evidence_snapshot_ids=["blake3:" + "b" * 64],
        toolchain_manifest_id="blake3:" + "c" * 64,
        reversibility_statement="reversible",
        plan_items=[
            PlanItemInput(
                action_type="PROPOSE_RENAME",
                target_file_id="blake3:" + "1" * 64,
                proposed_name="X.mkv",
                evidence_ids=["blake3:" + "2" * 64],
            )
        ],
    )

    fli = {
        "schema_version": "1.0",
        "object_type": "FileLocationIndex",
        "file_location_index_id": "blake3:" + "9" * 64,
        "evidence_snapshot_id": "blake3:" + "b" * 64,
        "policy_snapshot_id": "blake3:" + "a" * 64,
        "toolchain_manifest_id": "blake3:" + "c" * 64,
        "entries": [{"file_id": "blake3:" + "1" * 64, "relative_paths": [src_rel]}],
        "created_utc": "2026-01-01T00:00:00Z",
    }

    dry = build_safety_dry_run_report_from_correction_plan(
        correction_plan=cp,
        file_location_index=fli,
        media_root=media_root,
        evidence_snapshot_id="blake3:" + "b" * 64,
        policy_snapshot_id="blake3:" + "a" * 64,
        toolchain_manifest_id="blake3:" + "c" * 64,
    )

    # Minimal approval record: decision != APPROVED => must block
    approval = {
        "schema_version": "SafetyApprovalRecordSchema:1",
        "artifact_type": "ApprovalRecord",
        "created_utc": "2026-01-01T00:00:00Z",
        "policy_snapshot_id": "blake3:" + "a" * 64,
        "evidence_snapshot_id": "blake3:" + "b" * 64,
        "toolchain_manifest_id": "blake3:" + "c" * 64,
        "plan_id": cp["plan_id"],
        "plan_hash": cp["plan_hash"],
        "dry_run_report_id": dry["artifact_id"],
        "decision": "REJECTED",
        "reason": "no",
        "artifact_id": "blake3:" + "d" * 64,
    }

    r = apply_correction_plan_with_approval(
        correction_plan=cp,
        dry_run_report=dry,
        approval_record=approval,
        file_location_index=fli,
        media_root=media_root,
        evidence_store_root=evidence_store,
    )

    assert r["status"] == "BLOCKED"
    assert (media_root / src_rel).exists()


def test_apply_rename_when_approved(tmp_path: Path) -> None:
    media_root = tmp_path / "media"
    evidence_store = tmp_path / "evidence_store"

    src_rel = "Movies/A.mkv"
    src_abs = media_root / src_rel
    _write_file(src_abs, b"aaa")

    cp = build_correction_plan(
        policy_snapshot_id="blake3:" + "a" * 64,
        evidence_snapshot_ids=["blake3:" + "b" * 64],
        toolchain_manifest_id="blake3:" + "c" * 64,
        reversibility_statement="reversible",
        plan_items=[
            PlanItemInput(
                action_type="PROPOSE_RENAME",
                target_file_id="blake3:" + "1" * 64,
                proposed_name="X.mkv",
                evidence_ids=["blake3:" + "2" * 64],
            )
        ],
    )

    fli = {
        "schema_version": "1.0",
        "object_type": "FileLocationIndex",
        "file_location_index_id": "blake3:" + "9" * 64,
        "evidence_snapshot_id": "blake3:" + "b" * 64,
        "policy_snapshot_id": "blake3:" + "a" * 64,
        "toolchain_manifest_id": "blake3:" + "c" * 64,
        "entries": [{"file_id": "blake3:" + "1" * 64, "relative_paths": [src_rel]}],
        "created_utc": "2026-01-01T00:00:00Z",
    }

    dry = build_safety_dry_run_report_from_correction_plan(
        correction_plan=cp,
        file_location_index=fli,
        media_root=media_root,
        evidence_snapshot_id="blake3:" + "b" * 64,
        policy_snapshot_id="blake3:" + "a" * 64,
        toolchain_manifest_id="blake3:" + "c" * 64,
    )

    approval = {
        "schema_version": "SafetyApprovalRecordSchema:1",
        "artifact_type": "ApprovalRecord",
        "created_utc": "2026-01-01T00:00:00Z",
        "policy_snapshot_id": "blake3:" + "a" * 64,
        "evidence_snapshot_id": "blake3:" + "b" * 64,
        "toolchain_manifest_id": "blake3:" + "c" * 64,
        "plan_id": cp["plan_id"],
        "plan_hash": cp["plan_hash"],
        "dry_run_report_id": dry["artifact_id"],
        "decision": "APPROVED",
        "reason": "ok",
        "artifact_id": "blake3:" + "e" * 64,
    }

    r = apply_correction_plan_with_approval(
        correction_plan=cp,
        dry_run_report=dry,
        approval_record=approval,
        file_location_index=fli,
        media_root=media_root,
        evidence_store_root=evidence_store,
    )

    assert r["status"] in ("APPLIED", "PARTIAL")
    assert not (media_root / "Movies/A.mkv").exists()
    assert (media_root / "Movies/X.mkv").exists()
PY
```

## Block 62, line 10749

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Block 63, line 11190

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

cat > src/aletheia_forensis/runners/correction_apply.py <<'PY'
from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Mapping, Optional

import os

from aletheia_forensis.storage.atomic import atomic_write_bytes
from aletheia_forensis.storage.locks import file_lock
from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.ids.primitives import blake3_id

from aletheia_forensis.safety import validate as safety_validate


ACTION_PROPOSE_RENAME = "PROPOSE_RENAME"
ACTION_PROPOSE_MOVE = "PROPOSE_MOVE"

ALLOWED_APPLY_ACTIONS = {ACTION_PROPOSE_RENAME, ACTION_PROPOSE_MOVE}

STOP_RESOLVED = "RESOLVED"
STOP_BLOCKED_HUMAN = "BLOCKED_HUMAN"
STOP_HALT_STRUCTURAL = "HALT_STRUCTURAL"


def _now_utc_iso() -> str:
    return (
        datetime.now(timezone.utc)
        .replace(microsecond=0)
        .isoformat()
        .replace("+00:00", "Z")
    )


def _id_from_obj(obj: Dict[str, Any]) -> str:
    return blake3_id(canonical_json_bytes(obj))


def _validate_safety_approval_record(obj: Dict[str, Any]) -> None:
    fn = getattr(safety_validate, "validate_approval_record_strict", None)
    if callable(fn):
        fn(obj)
        return
    fn = getattr(safety_validate, "validate_safety_artifact", None)
    if callable(fn):
        fn(obj)
        return
    raise RuntimeError("No safety approval record validator available")


def _validate_safety_dry_run_report(obj: Dict[str, Any]) -> None:
    fn = getattr(safety_validate, "validate_dry_run_report_strict", None)
    if callable(fn):
        fn(obj)
        return
    fn = getattr(safety_validate, "validate_safety_artifact", None)
    if callable(fn):
        fn(obj)
        return
    raise RuntimeError("No safety dry-run report validator available")


def _id_to_filename(x: str) -> str:
    return x.replace(":", "_")


def _operator_reports_dir(evidence_store_root: Path) -> Path:
    return evidence_store_root / "operator_reports"


def _persist_operator_report(
    *,
    evidence_store_root: Path,
    report_obj: Dict[str, Any],
    report_id: str,
) -> Path:
    out_dir = _operator_reports_dir(evidence_store_root)
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"{_id_to_filename(report_id)}.json"
    data = canonical_json_bytes(report_obj) + b"\n"

    lock_path = out_path.with_suffix(out_path.suffix + ".lock")
    with file_lock(lock_path):
        if out_path.exists():
            existing = out_path.read_bytes()
            if existing != data:
                raise RuntimeError(
                    "IMMUTABILITY VIOLATION: operator report exists with different bytes"
                )
            return out_path
        atomic_write_bytes(out_path, data)
        return out_path


def _file_location_map(file_location_index: Mapping[str, Any]) -> Dict[str, List[str]]:
    entries = file_location_index.get("entries")
    if not isinstance(entries, list) or not entries:
        raise ValueError("file_location_index.entries missing/invalid")

    out: Dict[str, List[str]] = {}
    for e in entries:
        if not isinstance(e, dict):
            continue
        fid = e.get("file_id")
        rels = e.get("relative_paths")
        if isinstance(fid, str) and fid.startswith("blake3:") and isinstance(rels, list) and rels:
            out[fid] = [str(x) for x in rels if isinstance(x, str) and x]
    return out


def _resolve_current_abs(
    *,
    media_root: Path,
    file_id: str,
    file_map: Dict[str, List[str]],
) -> Optional[Path]:
    rels = sorted(file_map.get(file_id, []))
    if not rels:
        return None
    return (media_root / rels[0]).resolve()


def _compute_destination(
    *,
    media_root: Path,
    current_abs: Path,
    action_type: str,
    proposed_path: Optional[str],
    proposed_name: Optional[str],
) -> Path:
    dest_dir = current_abs.parent
    dest_name = current_abs.name

    if action_type == ACTION_PROPOSE_MOVE:
        if not proposed_path:
            raise ValueError("PROPOSE_MOVE missing proposed_path")
        dest_dir = (media_root / proposed_path).resolve()

    if action_type == ACTION_PROPOSE_RENAME:
        if not proposed_name:
            raise ValueError("PROPOSE_RENAME missing proposed_name")
        dest_name = proposed_name

    # Allow combined (move+rename) if both are present
    if proposed_path:
        dest_dir = (media_root / proposed_path).resolve()
    if proposed_name:
        dest_name = proposed_name

    return (dest_dir / dest_name).resolve()


def apply_correction_plan_with_approval(
    *,
    correction_plan: Mapping[str, Any],
    dry_run_report: Mapping[str, Any],
    approval_record: Mapping[str, Any],
    file_location_index: Mapping[str, Any],
    media_root: Path,
    evidence_store_root: Path,
) -> Dict[str, Any]:
    """
    Applies rename/move actions from CorrectionPlan ONLY if safety approval allows it.

    Gating:
    - approval_record validates against SafetyApprovalRecordSchema:1
    - decision must be APPROVED
    - correction_plan.plan_id must be in approval_record.plan_ids
    - if dry_run_report exposes approval_request_id, it must equal approval_record.approval_request_id

    Execution:
    - Only PROPOSE_RENAME / PROPOSE_MOVE are executed
    - Collision checks are mandatory
    - Uses os.replace for atomic rename/move
    - Emits an immutable OperatorCorrectionApplyReport to evidence_store_root/operator_reports
    """
    _validate_safety_dry_run_report(dict(dry_run_report))
    _validate_safety_approval_record(dict(approval_record))

    plan_id = str(correction_plan.get("plan_id") or "")
    plan_hash = str(correction_plan.get("plan_hash") or "")
    if not plan_id.startswith("blake3:") or not plan_hash.startswith("blake3:"):
        raise ValueError("correction_plan missing plan_id/plan_hash")

    decision = approval_record.get("decision")
    if decision != "APPROVED":
        report = {
            "schema_version": "OperatorCorrectionApplyReport:1",
            "report_type": "CorrectionApply",
            "created_utc": _now_utc_iso(),
            "plan_id": plan_id,
            "plan_hash": plan_hash,
            "status": "BLOCKED",
            "stop_state": STOP_BLOCKED_HUMAN,
            "blockers": ["BLOCKER_NOT_APPROVED; decision!=APPROVED"],
            "applied": [],
            "skipped": [],
            "errors": [],
        }
        report_id = _id_from_obj({k: v for k, v in report.items() if k != "created_utc"})
        report["report_id"] = report_id
        _persist_operator_report(
            evidence_store_root=evidence_store_root, report_obj=report, report_id=report_id
        )
        return report

    plan_ids = approval_record.get("plan_ids")
    if not (isinstance(plan_ids, list) and plan_ids and all(isinstance(x, str) for x in plan_ids)):
        raise RuntimeError("APPROVAL STRUCTURE ERROR: approval_record.plan_ids missing/invalid")
    if plan_id not in plan_ids:
        raise RuntimeError("APPROVAL BINDING MISMATCH: correction plan_id not present in approval_record.plan_ids")

    # Optional but strong binding if dry_run_report includes approval_request_id
    dry_req = dry_run_report.get("approval_request_id")
    appr_req = approval_record.get("approval_request_id")
    if isinstance(dry_req, str) and dry_req:
        if not isinstance(appr_req, str) or not appr_req:
            raise RuntimeError("APPROVAL BINDING MISSING: approval_record.approval_request_id required")
        if appr_req != dry_req:
            raise RuntimeError("APPROVAL BINDING MISMATCH: approval_request_id differs (dry_run_report vs approval_record)")

    file_map = _file_location_map(file_location_index)

    applied: List[Dict[str, Any]] = []
    skipped: List[Dict[str, Any]] = []
    errors: List[str] = []

    for it in correction_plan.get("plan_items", []) or []:
        if not isinstance(it, dict):
            continue
        action_type = str(it.get("action_type") or "")
        target_file_id = str(it.get("target_file_id") or "")
        item_id = str(it.get("item_id") or "")

        if action_type not in ALLOWED_APPLY_ACTIONS:
            skipped.append(
                {
                    "item_id": item_id,
                    "action_type": action_type,
                    "target_file_id": target_file_id,
                    "reason": "non-executable action_type (dry-run only in this executor)",
                }
            )
            continue

        cur_abs = _resolve_current_abs(media_root=media_root, file_id=target_file_id, file_map=file_map)
        if cur_abs is None:
            skipped.append(
                {
                    "item_id": item_id,
                    "action_type": action_type,
                    "target_file_id": target_file_id,
                    "reason": "missing current path mapping in FileLocationIndex",
                }
            )
            continue

        try:
            dest_abs = _compute_destination(
                media_root=media_root,
                current_abs=cur_abs,
                action_type=action_type,
                proposed_path=it.get("proposed_path"),
                proposed_name=it.get("proposed_name"),
            )
        except Exception as e:
            errors.append(f"item_id={item_id}: destination_compute_error: {type(e).__name__}: {e}")
            continue

        if dest_abs.exists() and dest_abs != cur_abs:
            errors.append(f"item_id={item_id}: collision_detected: dest exists: {dest_abs}")
            continue

        dest_abs.parent.mkdir(parents=True, exist_ok=True)

        try:
            os.replace(str(cur_abs), str(dest_abs))
        except Exception as e:
            errors.append(f"item_id={item_id}: os.replace failed: {type(e).__name__}: {e}")
            continue

        applied.append(
            {
                "item_id": item_id,
                "action_type": action_type,
                "target_file_id": target_file_id,
                "from_abs": str(cur_abs),
                "to_abs": str(dest_abs),
            }
        )

    status = "APPLIED" if errors == [] else "PARTIAL"
    stop_state = STOP_RESOLVED if errors == [] else STOP_HALT_STRUCTURAL

    report = {
        "schema_version": "OperatorCorrectionApplyReport:1",
        "report_type": "CorrectionApply",
        "created_utc": _now_utc_iso(),
        "plan_id": plan_id,
        "plan_hash": plan_hash,
        "approval_record_id": str(approval_record.get("artifact_id") or ""),
        "status": status,
        "stop_state": stop_state,
        "blockers": [],
        "applied": applied,
        "skipped": skipped,
        "errors": errors,
    }

    report_id = _id_from_obj({k: v for k, v in report.items() if k != "created_utc"})
    report["report_id"] = report_id
    _persist_operator_report(
        evidence_store_root=evidence_store_root, report_obj=report, report_id=report_id
    )
    return report
PY
```

## Block 64, line 11519

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

cat > src/aletheia_forensis/tests/test_correction_apply.py <<'PY'
from __future__ import annotations

from pathlib import Path

from aletheia_forensis.dupe_mislabel.correction_plan import build_correction_plan, PlanItemInput
from aletheia_forensis.runners.correction_dry_run import build_safety_dry_run_report_from_correction_plan
from aletheia_forensis.runners.correction_apply import apply_correction_plan_with_approval


def _write_file(p: Path, data: bytes = b"x") -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(data)


def _approval_record(*, decision: str, approval_request_id: str, plan_id: str) -> dict:
    # Must match SafetyApprovalRecordSchema:1 (strict)
    return {
        "schema_version": "SafetyApprovalRecordSchema:1",
        "artifact_type": "ApprovalRecord",
        "artifact_id": "blake3:" + ("d" if decision != "APPROVED" else "e") * 64,
        "created_utc": "2026-01-01T00:00:00Z",
        "evidence_snapshot_id": "blake3:" + "b" * 64,
        "policy_snapshot_id": "blake3:" + "a" * 64,
        "toolchain_manifest_id": "blake3:" + "c" * 64,
        "approval_request_id": approval_request_id,
        "plan_ids": [plan_id],
        "decision": decision,  # APPROVED | DENIED | ABORTED
        "human_identity": "test-human",
        "stop_state": "RESOLVED",
        "notes": "test",
    }


def test_apply_blocks_without_approval(tmp_path: Path) -> None:
    media_root = tmp_path / "media"
    evidence_store = tmp_path / "evidence_store"

    src_rel = "Movies/A.mkv"
    _write_file(media_root / src_rel, b"aaa")

    cp = build_correction_plan(
        policy_snapshot_id="blake3:" + "a" * 64,
        evidence_snapshot_ids=["blake3:" + "b" * 64],
        toolchain_manifest_id="blake3:" + "c" * 64,
        reversibility_statement="reversible",
        plan_items=[
            PlanItemInput(
                action_type="PROPOSE_RENAME",
                target_file_id="blake3:" + "1" * 64,
                proposed_name="X.mkv",
                evidence_ids=["blake3:" + "2" * 64],
            )
        ],
    )

    fli = {
        "schema_version": "1.0",
        "object_type": "FileLocationIndex",
        "file_location_index_id": "blake3:" + "9" * 64,
        "evidence_snapshot_id": "blake3:" + "b" * 64,
        "policy_snapshot_id": "blake3:" + "a" * 64,
        "toolchain_manifest_id": "blake3:" + "c" * 64,
        "entries": [{"file_id": "blake3:" + "1" * 64, "relative_paths": [src_rel]}],
        "created_utc": "2026-01-01T00:00:00Z",
    }

    dry = build_safety_dry_run_report_from_correction_plan(
        correction_plan=cp,
        file_location_index=fli,
        media_root=media_root,
        evidence_snapshot_id="blake3:" + "b" * 64,
        policy_snapshot_id="blake3:" + "a" * 64,
        toolchain_manifest_id="blake3:" + "c" * 64,
    )

    approval_request_id = str(dry.get("approval_request_id") or ("blake3:" + "f" * 64))
    approval = _approval_record(
        decision="DENIED",
        approval_request_id=approval_request_id,
        plan_id=cp["plan_id"],
    )

    r = apply_correction_plan_with_approval(
        correction_plan=cp,
        dry_run_report=dry,
        approval_record=approval,
        file_location_index=fli,
        media_root=media_root,
        evidence_store_root=evidence_store,
    )

    assert r["status"] == "BLOCKED"
    assert (media_root / "Movies/A.mkv").exists()


def test_apply_rename_when_approved(tmp_path: Path) -> None:
    media_root = tmp_path / "media"
    evidence_store = tmp_path / "evidence_store"

    src_rel = "Movies/A.mkv"
    _write_file(media_root / src_rel, b"aaa")

    cp = build_correction_plan(
        policy_snapshot_id="blake3:" + "a" * 64,
        evidence_snapshot_ids=["blake3:" + "b" * 64],
        toolchain_manifest_id="blake3:" + "c" * 64,
        reversibility_statement="reversible",
        plan_items=[
            PlanItemInput(
                action_type="PROPOSE_RENAME",
                target_file_id="blake3:" + "1" * 64,
                proposed_name="X.mkv",
                evidence_ids=["blake3:" + "2" * 64],
            )
        ],
    )

    fli = {
        "schema_version": "1.0",
        "object_type": "FileLocationIndex",
        "file_location_index_id": "blake3:" + "9" * 64,
        "evidence_snapshot_id": "blake3:" + "b" * 64,
        "policy_snapshot_id": "blake3:" + "a" * 64,
        "toolchain_manifest_id": "blake3:" + "c" * 64,
        "entries": [{"file_id": "blake3:" + "1" * 64, "relative_paths": [src_rel]}],
        "created_utc": "2026-01-01T00:00:00Z",
    }

    dry = build_safety_dry_run_report_from_correction_plan(
        correction_plan=cp,
        file_location_index=fli,
        media_root=media_root,
        evidence_snapshot_id="blake3:" + "b" * 64,
        policy_snapshot_id="blake3:" + "a" * 64,
        toolchain_manifest_id="blake3:" + "c" * 64,
    )

    approval_request_id = str(dry.get("approval_request_id") or ("blake3:" + "f" * 64))
    approval = _approval_record(
        decision="APPROVED",
        approval_request_id=approval_request_id,
        plan_id=cp["plan_id"],
    )

    r = apply_correction_plan_with_approval(
        correction_plan=cp,
        dry_run_report=dry,
        approval_record=approval,
        file_location_index=fli,
        media_root=media_root,
        evidence_store_root=evidence_store,
    )

    assert r["status"] in ("APPLIED", "PARTIAL")
    assert not (media_root / "Movies/A.mkv").exists()
    assert (media_root / "Movies/X.mkv").exists()
PY
```

## Block 65, line 11686

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Block 66, line 11720

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

cat > src/aletheia_forensis/dev_file_location_index.py <<'PY'
from __future__ import annotations

import os
from pathlib import Path
from typing import Dict, Iterable, List, Tuple

from aletheia_forensis.evidence.file_location_index import FileLocationIndex, persist_file_location_index_immutable
from aletheia_forensis.ids.primitives import blake3_id
from aletheia_forensis.util.canonical_json import canonical_json_bytes


def _file_id_for_bytes(p: Path) -> str:
    # DEV harness: file_id := blake3(file_bytes). This matches the “file_id is a content hash” expectation.
    # If you later swap to EvidenceObject-derived ids, this harness can be updated.
    return blake3_id(p.read_bytes())


def _walk_media_files(media_root: Path) -> Iterable[Path]:
    for root, _, files in os.walk(media_root):
        for name in files:
            # keep it simple; adjust extensions if you want
            if name.lower().endswith((".mkv", ".mp4", ".avi", ".mov", ".m4v")):
                yield (Path(root) / name)


def build_file_map(media_root: Path) -> Dict[str, List[str]]:
    out: Dict[str, List[str]] = {}
    for p in _walk_media_files(media_root):
        rel = str(p.relative_to(media_root))
        fid = _file_id_for_bytes(p)
        out.setdefault(fid, []).append(rel)

    # Canonicalize: sort paths per file_id
    for fid in list(out.keys()):
        out[fid] = sorted(set(out[fid]))
    return out


def main() -> None:
    import argparse

    ap = argparse.ArgumentParser()
    ap.add_argument("media_root", type=str)
    ap.add_argument("--evidence-store-root", required=True, type=str)
    ap.add_argument("--policy-snapshot-id", required=True, type=str)
    ap.add_argument("--evidence-snapshot-id", required=True, type=str)
    ap.add_argument("--toolchain-manifest-id", required=True, type=str)
    args = ap.parse_args()

    media_root = Path(args.media_root).resolve()
    evidence_store_root = Path(args.evidence_store_root).resolve()

    file_map = build_file_map(media_root)

    idx = FileLocationIndex.build(
        evidence_snapshot_id=args.evidence_snapshot_id,
        policy_snapshot_id=args.policy_snapshot_id,
        toolchain_manifest_id=args.toolchain_manifest_id,
        file_map=file_map,
    )

    out_path = persist_file_location_index_immutable(
        evidence_store_root=evidence_store_root,
        obj=idx,
    )

    print("DEV_FILE_LOCATION_INDEX_OK")
    print("media_root:", str(media_root))
    print("file_location_index_id:", idx.file_location_index_id)
    print("path:", str(out_path))


if __name__ == "__main__":
    main()
PY
```

## Block 67, line 11803

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

cat > src/aletheia_forensis/tests/test_dev_file_location_index.py <<'PY'
from __future__ import annotations

from pathlib import Path

from aletheia_forensis.dev_file_location_index import build_file_map


def test_build_file_map_basic(tmp_path: Path) -> None:
    media = tmp_path / "media"
    (media / "Movies").mkdir(parents=True, exist_ok=True)
    (media / "Movies" / "A.mkv").write_bytes(b"aaa")
    (media / "Movies" / "B.mkv").write_bytes(b"bbb")

    m = build_file_map(media)
    assert isinstance(m, dict)
    assert len(m) == 2
    for fid, rels in m.items():
        assert fid.startswith("blake3:")
        assert isinstance(rels, list) and rels
        assert all(isinstance(x, str) and x for x in rels)
PY
```

## Block 68, line 11832

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Block 69, line 11841

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.dev_file_location_index \
  "/run/media/deck/20 TB/movies_test" \
  --evidence-store-root "/run/media/deck/20 TB/movies_test/evidence_store" \
  --policy-snapshot-id "blake3:<your_policy_snapshot_id>" \
  --evidence-snapshot-id "blake3:<your_evidence_snapshot_id>" \
  --toolchain-manifest-id "blake3:<your_toolchain_manifest_id>"
```

## Block 70, line 11893

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

cat > src/aletheia_forensis/dev_file_location_index.py <<'PY'
from __future__ import annotations

import os
from pathlib import Path
from typing import Dict, Iterable, List, Optional

from aletheia_forensis.evidence.file_location_index import FileLocationIndex
from aletheia_forensis.ids.primitives import blake3_id
from aletheia_forensis.util.canonical_json import canonical_json_bytes


def _file_id_for_bytes(p: Path) -> str:
    # DEV harness: file_id := blake3(file_bytes)
    return blake3_id(p.read_bytes())


def _walk_media_files(media_root: Path) -> Iterable[Path]:
    for root, _, files in os.walk(media_root):
        for name in files:
            if name.lower().endswith((".mkv", ".mp4", ".avi", ".mov", ".m4v")):
                yield (Path(root) / name)


def build_file_map(media_root: Path) -> Dict[str, List[str]]:
    out: Dict[str, List[str]] = {}
    for p in _walk_media_files(media_root):
        rel = str(p.relative_to(media_root))
        fid = _file_id_for_bytes(p)
        out.setdefault(fid, []).append(rel)

    for fid in list(out.keys()):
        out[fid] = sorted(set(out[fid]))
    return out


def _try_persist(
    *,
    evidence_store_root: Path,
    idx: FileLocationIndex,
) -> Optional[Path]:
    """
    Persistence API name has drifted across iterations. Try known variants.
    Return persisted path if available; else None.
    """
    mod = __import__("aletheia_forensis.evidence.file_location_index", fromlist=["*"])

    for fn_name in (
        "persist_file_location_index_immutable",
        "persist_file_location_index",
        "persist_immutable",
        "persist",
    ):
        fn = getattr(mod, fn_name, None)
        if callable(fn):
            try:
                return fn(evidence_store_root=evidence_store_root, obj=idx)
            except TypeError:
                # Some variants might use different kw names; try the common alternative.
                return fn(root=evidence_store_root, obj=idx)  # type: ignore[misc]

    return None


def main() -> None:
    import argparse

    ap = argparse.ArgumentParser()
    ap.add_argument("media_root", type=str)

    ap.add_argument("--evidence-store-root", required=False, type=str)
    ap.add_argument("--policy-snapshot-id", required=True, type=str)
    ap.add_argument("--evidence-snapshot-id", required=True, type=str)
    ap.add_argument("--toolchain-manifest-id", required=True, type=str)

    args = ap.parse_args()

    media_root = Path(args.media_root).resolve()
    file_map = build_file_map(media_root)

    idx = FileLocationIndex.build(
        evidence_snapshot_id=args.evidence_snapshot_id,
        policy_snapshot_id=args.policy_snapshot_id,
        toolchain_manifest_id=args.toolchain_manifest_id,
        file_map=file_map,
    )

    print("DEV_FILE_LOCATION_INDEX_OK")
    print("media_root:", str(media_root))
    print("file_location_index_id:", idx.file_location_index_id)

    if args.evidence_store_root:
        evidence_store_root = Path(args.evidence_store_root).resolve()
        out_path = _try_persist(evidence_store_root=evidence_store_root, idx=idx)
        if out_path is not None:
            print("persisted_path:", str(out_path))
        else:
            print("persisted_path: <no persistence function found; not persisted>")

    # Always emit the canonical JSON (so you can redirect to a file if you want)
    b = canonical_json_bytes(idx.to_dict()) + b"\n"
    print("json_bytes_len:", len(b))


if __name__ == "__main__":
    main()
PY
```

## Block 71, line 12007

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Block 72, line 12016

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.dev_file_location_index \
  "/run/media/deck/20 TB/movies_test" \
  --evidence-store-root "/run/media/deck/20 TB/movies_test/evidence_store" \
  --policy-snapshot-id "blake3:<POLICY>" \
  --evidence-snapshot-id "blake3:<EVIDENCE_SNAPSHOT>" \
  --toolchain-manifest-id "blake3:<TOOLCHAIN>"
```

## Block 73, line 12028

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
rg -n "def persist" -S src/aletheia_forensis/evidence/file_location_index.py
```

## Block 74, line 12065

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

cat > src/aletheia_forensis/dev_file_location_index.py <<'PY'
from __future__ import annotations

import inspect
import os
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional

from aletheia_forensis.evidence.file_location_index import FileLocationIndex
from aletheia_forensis.ids.primitives import blake3_id
from aletheia_forensis.util.canonical_json import canonical_json_bytes


def _file_id_for_bytes(p: Path) -> str:
    # DEV harness: file_id := blake3(file_bytes)
    return blake3_id(p.read_bytes())


def _walk_media_files(media_root: Path) -> Iterable[Path]:
    for root, _, files in os.walk(media_root):
        for name in files:
            if name.lower().endswith((".mkv", ".mp4", ".avi", ".mov", ".m4v")):
                yield (Path(root) / name)


def build_file_map(media_root: Path) -> Dict[str, List[str]]:
    """
    Returns: file_id -> [relative_paths...]
    Deterministic ordering + dedupe.
    """
    out: Dict[str, List[str]] = {}
    for p in _walk_media_files(media_root):
        rel = str(p.relative_to(media_root))
        fid = _file_id_for_bytes(p)
        out.setdefault(fid, []).append(rel)

    for fid in list(out.keys()):
        out[fid] = sorted(set(out[fid]))

    # Deterministic dict iteration for downstream conversions
    return dict(sorted(out.items(), key=lambda kv: kv[0]))


def _to_entries(file_map: Dict[str, List[str]]) -> List[Dict[str, Any]]:
    """
    Convert file_id -> [relpaths] into schema-style entries:
      [{"file_id": ..., "relative_paths": [...]}, ...]
    """
    entries: List[Dict[str, Any]] = []
    for fid, rels in file_map.items():
        if not rels:
            continue
        entries.append({"file_id": fid, "relative_paths": list(rels)})
    return entries


def _build_index(
    *,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    toolchain_manifest_id: str,
    file_map: Dict[str, List[str]],
) -> FileLocationIndex:
    """
    FileLocationIndex.build API has drifted. Adapt by introspecting signature.
    Supported patterns:
      - build(..., file_map=...)
      - build(..., entries=[{file_id, relative_paths}...])
      - build(..., file_locations=...) / file_id_to_relative_paths=... etc.
    Hard-fail with an actionable message if unknown.
    """
    sig = inspect.signature(FileLocationIndex.build)
    params = sig.parameters

    kwargs: Dict[str, Any] = dict(
        evidence_snapshot_id=evidence_snapshot_id,
        policy_snapshot_id=policy_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
    )

    if "file_map" in params:
        kwargs["file_map"] = file_map
        return FileLocationIndex.build(**kwargs)

    entries = _to_entries(file_map)

    if "entries" in params:
        kwargs["entries"] = entries
        return FileLocationIndex.build(**kwargs)

    # Common alternate names across iterations
    for alt in (
        "file_locations",
        "file_id_to_relative_paths",
        "file_id_to_paths",
        "paths_by_file_id",
        "mapping",
    ):
        if alt in params:
            kwargs[alt] = file_map
            return FileLocationIndex.build(**kwargs)

    # As a last resort: if there is exactly one remaining required param besides the 3 ids,
    # pass file_map positionally to that param.
    remaining = [
        p for p in params.values()
        if p.name not in ("cls", "evidence_snapshot_id", "policy_snapshot_id", "toolchain_manifest_id")
        and p.kind in (inspect.Parameter.POSITIONAL_OR_KEYWORD, inspect.Parameter.KEYWORD_ONLY)
        and p.default is inspect._empty
    ]
    if len(remaining) == 1:
        kwargs[remaining[0].name] = file_map
        return FileLocationIndex.build(**kwargs)

    raise RuntimeError(
        "Unsupported FileLocationIndex.build() signature. "
        f"Parameters={list(params.keys())}. "
        "Expected one of: file_map=..., entries=..., or a known mapping parameter."
    )


def _try_persist(*, evidence_store_root: Path, idx: FileLocationIndex) -> Optional[Path]:
    """
    Persistence API name has drifted across iterations. Try known variants.
    Return persisted path if available; else None.
    """
    mod = __import__("aletheia_forensis.evidence.file_location_index", fromlist=["*"])

    for fn_name in (
        "persist_file_location_index_immutable",
        "persist_file_location_index",
        "persist_immutable",
        "persist",
    ):
        fn = getattr(mod, fn_name, None)
        if callable(fn):
            try:
                return fn(evidence_store_root=evidence_store_root, obj=idx)
            except TypeError:
                return fn(root=evidence_store_root, obj=idx)  # type: ignore[misc]
    return None


def main() -> None:
    import argparse

    ap = argparse.ArgumentParser()
    ap.add_argument("media_root", type=str)
    ap.add_argument("--evidence-store-root", required=False, type=str)
    ap.add_argument("--policy-snapshot-id", required=True, type=str)
    ap.add_argument("--evidence-snapshot-id", required=True, type=str)
    ap.add_argument("--toolchain-manifest-id", required=True, type=str)
    args = ap.parse_args()

    media_root = Path(args.media_root).resolve()
    file_map = build_file_map(media_root)

    idx = _build_index(
        evidence_snapshot_id=args.evidence_snapshot_id,
        policy_snapshot_id=args.policy_snapshot_id,
        toolchain_manifest_id=args.toolchain_manifest_id,
        file_map=file_map,
    )

    print("DEV_FILE_LOCATION_INDEX_OK")
    print("media_root:", str(media_root))
    print("file_location_index_id:", idx.file_location_index_id)

    if args.evidence_store_root:
        evidence_store_root = Path(args.evidence_store_root).resolve()
        out_path = _try_persist(evidence_store_root=evidence_store_root, idx=idx)
        if out_path is not None:
            print("persisted_path:", str(out_path))
        else:
            print("persisted_path: <no persistence function found; not persisted>")

    b = canonical_json_bytes(idx.to_dict()) + b"\n"
    print("json_bytes_len:", len(b))


if __name__ == "__main__":
    main()
PY
```

## Block 75, line 12255

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.dev_file_location_index \
  "/run/media/deck/20 TB/movies_test" \
  --evidence-store-root "/run/media/deck/20 TB/movies_test/evidence_store" \
  --policy-snapshot-id "blake3:<POLICY>" \
  --evidence-snapshot-id "blake3:<EVIDENCE_SNAPSHOT>" \
  --toolchain-manifest-id "blake3:<TOOLCHAIN>"
```

## Block 76, line 12403

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

cat > src/aletheia_forensis/dev_file_location_index.py <<'PY'
from __future__ import annotations

import inspect
import os
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Tuple

from aletheia_forensis.evidence.file_location_index import FileLocationIndex
from aletheia_forensis.ids.primitives import blake3_id
from aletheia_forensis.util.canonical_json import canonical_json_bytes


_EXCLUDE_DIR_NAMES = {".git", ".venv", "__pycache__", "evidence_store"}


def _file_id_for_bytes(p: Path) -> str:
    # DEV harness: file_id := blake3(file_bytes)
    return blake3_id(p.read_bytes())


def _walk_regular_files(media_root: Path) -> Iterable[Tuple[Path, str]]:
    """
    Yield (abs_path, rel_path_str) for regular files under media_root,
    excluding known internal dirs (evidence_store/.git/.venv/__pycache__).
    Deterministic: yields in sorted order by rel path.
    """
    media_root = media_root.resolve()

    rels: List[str] = []
    for root, dirs, files in os.walk(media_root):
        # prune excluded directories in-place for os.walk
        dirs[:] = [d for d in dirs if d not in _EXCLUDE_DIR_NAMES]

        root_p = Path(root)
        for name in files:
            p = root_p / name
            try:
                if not p.is_file():
                    continue
            except OSError:
                continue

            try:
                rel = str(p.relative_to(media_root))
            except Exception:
                continue

            rels.append(rel)

    for rel in sorted(set(rels)):
        yield (media_root / rel, rel)


def build_file_map(media_root: Path) -> Dict[str, List[str]]:
    """
    Returns: file_id -> [relative_paths...]
    Deterministic ordering + dedupe.
    """
    out: Dict[str, List[str]] = {}
    for abs_p, rel in _walk_regular_files(media_root):
        fid = _file_id_for_bytes(abs_p)
        out.setdefault(fid, []).append(rel)

    for fid in list(out.keys()):
        out[fid] = sorted(set(out[fid]))

    return dict(sorted(out.items(), key=lambda kv: kv[0]))


def _to_entries(file_map: Dict[str, List[str]]) -> List[Dict[str, Any]]:
    entries: List[Dict[str, Any]] = []
    for fid, rels in file_map.items():
        if rels:
            entries.append({"file_id": fid, "relative_paths": list(rels)})
    return entries


def _build_index(
    *,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    toolchain_manifest_id: str,
    file_map: Dict[str, List[str]],
) -> FileLocationIndex:
    sig = inspect.signature(FileLocationIndex.build)
    params = sig.parameters

    kwargs: Dict[str, Any] = dict(
        evidence_snapshot_id=evidence_snapshot_id,
        policy_snapshot_id=policy_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
    )

    if "file_map" in params:
        kwargs["file_map"] = file_map
        return FileLocationIndex.build(**kwargs)

    entries = _to_entries(file_map)

    if "entries" in params:
        kwargs["entries"] = entries
        return FileLocationIndex.build(**kwargs)

    for alt in (
        "file_locations",
        "file_id_to_relative_paths",
        "file_id_to_paths",
        "paths_by_file_id",
        "mapping",
    ):
        if alt in params:
            kwargs[alt] = file_map
            return FileLocationIndex.build(**kwargs)

    remaining = [
        p for p in params.values()
        if p.name not in ("cls", "evidence_snapshot_id", "policy_snapshot_id", "toolchain_manifest_id")
        and p.kind in (inspect.Parameter.POSITIONAL_OR_KEYWORD, inspect.Parameter.KEYWORD_ONLY)
        and p.default is inspect._empty
    ]
    if len(remaining) == 1:
        kwargs[remaining[0].name] = file_map
        return FileLocationIndex.build(**kwargs)

    raise RuntimeError(
        "Unsupported FileLocationIndex.build() signature. "
        f"Parameters={list(params.keys())}. "
        "Expected one of: file_map=..., entries=..., or a known mapping parameter."
    )


def _try_persist(*, evidence_store_root: Path, idx: FileLocationIndex) -> Optional[Path]:
    mod = __import__("aletheia_forensis.evidence.file_location_index", fromlist=["*"])

    for fn_name in (
        "persist_file_location_index_immutable",
        "persist_file_location_index",
        "persist_immutable",
        "persist",
    ):
        fn = getattr(mod, fn_name, None)
        if callable(fn):
            try:
                return fn(evidence_store_root=evidence_store_root, obj=idx)
            except TypeError:
                return fn(root=evidence_store_root, obj=idx)  # type: ignore[misc]
    return None


def main() -> None:
    import argparse

    ap = argparse.ArgumentParser()
    ap.add_argument("media_root", type=str)
    ap.add_argument("--evidence-store-root", required=False, type=str)
    ap.add_argument("--policy-snapshot-id", required=True, type=str)
    ap.add_argument("--evidence-snapshot-id", required=True, type=str)
    ap.add_argument("--toolchain-manifest-id", required=True, type=str)
    args = ap.parse_args()

    media_root = Path(args.media_root).resolve()
    file_map = build_file_map(media_root)
    entries = _to_entries(file_map)

    print("DEV_FILE_LOCATION_INDEX_SCAN")
    print("media_root:", str(media_root))
    print("unique_file_ids:", len(file_map))
    print("entry_count:", len(entries))

    if not entries:
        raise SystemExit(
            "No files found under media_root (after excluding evidence_store/.git/.venv/__pycache__)."
        )

    idx = _build_index(
        evidence_snapshot_id=args.evidence_snapshot_id,
        policy_snapshot_id=args.policy_snapshot_id,
        toolchain_manifest_id=args.toolchain_manifest_id,
        file_map=file_map,
    )

    print("DEV_FILE_LOCATION_INDEX_OK")
    print("file_location_index_id:", idx.file_location_index_id)

    if args.evidence_store_root:
        evidence_store_root = Path(args.evidence_store_root).resolve()
        out_path = _try_persist(evidence_store_root=evidence_store_root, idx=idx)
        if out_path is not None:
            print("persisted_path:", str(out_path))
        else:
            print("persisted_path: <no persistence function found; not persisted>")

    b = canonical_json_bytes(idx.to_dict()) + b"\n"
    print("json_bytes_len:", len(b))


if __name__ == "__main__":
    main()
PY

PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src ./.venv/bin/python -m py_compile src/aletheia_forensis/dev_file_location_index.py
```

## Block 77, line 12618

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.dev_file_location_index \
  "/run/media/deck/20 TB/movies_test" \
  --evidence-store-root "/run/media/deck/20 TB/movies_test/evidence_store" \
  --policy-snapshot-id "blake3:................................................................" \
  --evidence-snapshot-id "blake3:................................................................" \
  --toolchain-manifest-id "blake3:................................................................"
```

## Block 78, line 12634

```bash
cd "/run/media/deck/20 TB/movies_test"
find . -maxdepth 4 -type f | head -n 50
```

## Block 79, line 12649

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

# (optional sanity) show some files exist
find "/run/media/deck/20 TB/diagnosis_test" -type f | head -n 40

# run the harness (SUBSTITUTE real ids)
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.dev_file_location_index \
  "/run/media/deck/20 TB/diagnosis_test" \
  --evidence-store-root "/run/media/deck/20 TB/diagnosis_test/evidence_store" \
  --policy-snapshot-id "blake3:PUT_REAL_64_HEX_HERE" \
  --evidence-snapshot-id "blake3:PUT_REAL_64_HEX_HERE" \
  --toolchain-manifest-id "blake3:PUT_REAL_64_HEX_HERE"
```

## Block 80, line 12717

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

# FULL FILE REPLACEMENT: src/aletheia_forensis/dev_file_location_index.py
cat > src/aletheia_forensis/dev_file_location_index.py <<'PY'
from __future__ import annotations

import argparse
import inspect
import os
from pathlib import Path
from typing import Any, Dict, Iterable, List, Mapping, Optional, Sequence, Tuple

from aletheia_forensis.evidence.file_location_index import FileLocationIndex
from aletheia_forensis.ids.primitives import blake3_id


VIDEO_EXTS = (".mkv", ".mp4", ".avi", ".mov", ".m4v")


def _file_id_for_bytes(p: Path) -> str:
    # DEV harness: file_id := blake3(file_bytes)
    return blake3_id(p.read_bytes())


def _walk_media_files(media_root: Path) -> Iterable[Path]:
    for root, _, files in os.walk(media_root):
        for name in files:
            if name.lower().endswith(VIDEO_EXTS):
                yield Path(root) / name


def build_file_map(media_root: Path) -> Dict[str, List[str]]:
    """
    Returns: file_id -> [relative_paths...]
    Deterministic ordering + dedupe.
    """
    out: Dict[str, List[str]] = {}
    for p in _walk_media_files(media_root):
        rel = str(p.relative_to(media_root))
        fid = _file_id_for_bytes(p)
        out.setdefault(fid, []).append(rel)

    for fid in list(out.keys()):
        out[fid] = sorted(set(out[fid]))

    return dict(sorted(out.items(), key=lambda kv: kv[0]))


def _to_entries(file_map: Dict[str, List[str]]) -> List[Dict[str, Any]]:
    """
    Convert file_id -> [relpaths] into schema-style entries:
      [{"file_id": ..., "relative_paths": [...]}, ...]
    """
    entries: List[Dict[str, Any]] = []
    for fid, rels in file_map.items():
        if not rels:
            continue
        entries.append({"file_id": fid, "relative_paths": list(rels)})
    return entries


def _call_compat(fn: Any, candidates: Mapping[str, Any]) -> Any:
    """
    Call fn with only the kwargs it accepts.
    Hard-fail if fn has required kwargs we cannot satisfy.
    """
    sig = inspect.signature(fn)
    params = sig.parameters

    accepts_var_kw = any(p.kind == inspect.Parameter.VAR_KEYWORD for p in params.values())

    kwargs: Dict[str, Any] = {}
    for k, v in candidates.items():
        if accepts_var_kw or k in params:
            kwargs[k] = v

    # verify required parameters are present
    missing_required: List[str] = []
    for name, p in params.items():
        if p.kind in (inspect.Parameter.VAR_POSITIONAL, inspect.Parameter.VAR_KEYWORD):
            continue
        if p.default is inspect._empty and name not in kwargs:
            missing_required.append(name)

    if missing_required:
        raise TypeError(
            f"{fn.__name__} missing required args {missing_required}; "
            f"available candidates={sorted(candidates.keys())}, "
            f"fn_params={list(params.keys())}"
        )

    return fn(**kwargs)


def _build_index(
    *,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    toolchain_manifest_id: str,
    file_map: Dict[str, List[str]],
) -> FileLocationIndex:
    entries = _to_entries(file_map)
    if not entries:
        raise SystemExit(
            "DEV_FILE_LOCATION_INDEX_EMPTY: no video files found under media_root "
            f"(extensions={VIDEO_EXTS})"
        )

    build_fn = FileLocationIndex.build
    build_candidates: Dict[str, Any] = {
        # common governance bindings
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        # common payload forms (support multiple build signatures)
        "file_map": file_map,          # older dev shape
        "files": file_map,             # possible alias
        "entries": entries,            # schema shape
        "file_entries": entries,       # possible alias
    }
    return _call_compat(build_fn, build_candidates)


def _try_persist(*, evidence_store_root: Path, idx: FileLocationIndex) -> Optional[Path]:
    # Import lazily so this file can still be imported even if evidence module changes.
    import aletheia_forensis.evidence.file_location_index as mod

    # Prefer immutable persist if it exists; otherwise fall back.
    fn = getattr(mod, "persist_file_location_index_immutable", None)
    if not callable(fn):
        fn = getattr(mod, "persist_file_location_index", None)
    if not callable(fn):
        return None

    persist_candidates: Dict[str, Any] = {
        # root arg variants seen across the codebase
        "evidence_store_root": evidence_store_root,
        "root_evidence_dir": evidence_store_root,
        "root": evidence_store_root,
        "evidence_root": evidence_store_root,
        # object arg variants
        "obj": idx,
        "index": idx,
        "artifact": idx,
    }
    return _call_compat(fn, persist_candidates)


def main(argv: Optional[Sequence[str]] = None) -> None:
    ap = argparse.ArgumentParser(prog="aletheia_forensis.dev_file_location_index")
    ap.add_argument("media_root", type=Path)
    ap.add_argument("--evidence-store-root", type=Path, required=True)
    ap.add_argument("--policy-snapshot-id", type=str, required=True)
    ap.add_argument("--evidence-snapshot-id", type=str, required=True)
    ap.add_argument("--toolchain-manifest-id", type=str, required=True)
    args = ap.parse_args(argv)

    media_root = args.media_root
    evidence_store_root = args.evidence_store_root

    file_map = build_file_map(media_root)

    print("DEV_FILE_LOCATION_INDEX_SCAN")
    print(f"media_root: {media_root}")
    print(f"unique_file_ids: {len(file_map)}")
    print(f"entry_count: {len(file_map)}")

    idx = _build_index(
        evidence_snapshot_id=args.evidence_snapshot_id,
        policy_snapshot_id=args.policy_snapshot_id,
        toolchain_manifest_id=args.toolchain_manifest_id,
        file_map=file_map,
    )

    print("DEV_FILE_LOCATION_INDEX_OK")
    print(f"file_location_index_id: {idx.file_location_index_id}")

    out_path = _try_persist(evidence_store_root=evidence_store_root, idx=idx)
    if out_path is None:
        print("DEV_FILE_LOCATION_INDEX_NOTE: persist function not found; not persisted")
        return

    print("DEV_FILE_LOCATION_INDEX_PERSISTED")
    print(f"path: {out_path}")


if __name__ == "__main__":
    main()
PY

PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src ./.venv/bin/python -m py_compile src/aletheia_forensis/dev_file_location_index.py
PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Block 81, line 12990

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

# FULL FILE REPLACEMENT: src/aletheia_forensis/dev_file_location_index.py
cat > src/aletheia_forensis/dev_file_location_index.py <<'PY'
from __future__ import annotations

import argparse
import inspect
import os
from pathlib import Path
from typing import Any, Dict, Iterable, List, Mapping, Optional, Sequence

from aletheia_forensis.evidence.file_location_index import FileLocationIndex
from aletheia_forensis.ids.primitives import blake3_id


VIDEO_EXTS = (".mkv", ".mp4", ".avi", ".mov", ".m4v")


def _file_id_for_bytes(p: Path) -> str:
    # DEV harness: file_id := blake3(file_bytes)
    return blake3_id(p.read_bytes())


def _walk_media_files(media_root: Path) -> Iterable[Path]:
    for root, _, files in os.walk(media_root):
        for name in files:
            if name.lower().endswith(VIDEO_EXTS):
                yield Path(root) / name


def build_file_map(media_root: Path) -> Dict[str, List[str]]:
    """
    Returns: file_id -> [relative_paths...]
    Deterministic ordering + dedupe.
    """
    out: Dict[str, List[str]] = {}
    for p in _walk_media_files(media_root):
        rel = str(p.relative_to(media_root))
        fid = _file_id_for_bytes(p)
        out.setdefault(fid, []).append(rel)

    for fid in list(out.keys()):
        out[fid] = sorted(set(out[fid]))

    return dict(sorted(out.items(), key=lambda kv: kv[0]))


def _to_entries(file_map: Dict[str, List[str]]) -> List[Dict[str, Any]]:
    """
    Convert file_id -> [relpaths] into schema-style entries:
      [{"file_id": ..., "relative_paths": [...]}, ...]
    """
    entries: List[Dict[str, Any]] = []
    for fid, rels in file_map.items():
        if not rels:
            continue
        entries.append({"file_id": fid, "relative_paths": list(rels)})
    return entries


def _call_compat(fn: Any, candidates: Mapping[str, Any]) -> Any:
    """
    Call fn with only the kwargs it accepts.
    Hard-fail if fn has required kwargs we cannot satisfy.
    """
    sig = inspect.signature(fn)
    params = sig.parameters
    accepts_var_kw = any(p.kind == inspect.Parameter.VAR_KEYWORD for p in params.values())

    kwargs: Dict[str, Any] = {}
    for k, v in candidates.items():
        if accepts_var_kw or k in params:
            kwargs[k] = v

    missing_required: List[str] = []
    for name, p in params.items():
        if p.kind in (inspect.Parameter.VAR_POSITIONAL, inspect.Parameter.VAR_KEYWORD):
            continue
        if p.default is inspect._empty and name not in kwargs:
            missing_required.append(name)

    if missing_required:
        raise TypeError(
            f"{fn.__name__} missing required args {missing_required}; "
            f"available candidates={sorted(candidates.keys())}, "
            f"fn_params={list(params.keys())}"
        )

    return fn(**kwargs)


def _build_index(
    *,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    toolchain_manifest_id: str,
    file_map: Dict[str, List[str]],
) -> FileLocationIndex:
    entries = _to_entries(file_map)
    if not entries:
        raise SystemExit(
            "DEV_FILE_LOCATION_INDEX_EMPTY: no video files found under media_root "
            f"(extensions={VIDEO_EXTS})"
        )

    build_candidates: Dict[str, Any] = {
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        # support multiple build signatures
        "file_map": file_map,
        "files": file_map,
        "entries": entries,
        "file_entries": entries,
    }
    return _call_compat(FileLocationIndex.build, build_candidates)


def _try_persist(*, evidence_store_root: Path, idx: FileLocationIndex) -> Optional[Path]:
    import aletheia_forensis.evidence.file_location_index as mod

    fn = getattr(mod, "persist_file_location_index_immutable", None)
    if not callable(fn):
        fn = getattr(mod, "persist_file_location_index", None)
    if not callable(fn):
        return None

    persist_candidates: Dict[str, Any] = {
        # root arg variants
        "evidence_store_root": evidence_store_root,
        "root_evidence_dir": evidence_store_root,
        "root": evidence_store_root,
        "evidence_root": evidence_store_root,
        # object arg variants
        "obj": idx,
        "index": idx,
        "artifact": idx,
    }
    return _call_compat(fn, persist_candidates)


def main(argv: Optional[Sequence[str]] = None) -> None:
    ap = argparse.ArgumentParser(prog="aletheia_forensis.dev_file_location_index")
    ap.add_argument("media_root", type=Path)
    ap.add_argument("--evidence-store-root", type=Path, required=True)
    ap.add_argument("--policy-snapshot-id", type=str, required=True)
    ap.add_argument("--evidence-snapshot-id", type=str, required=True)
    ap.add_argument("--toolchain-manifest-id", type=str, required=True)
    args = ap.parse_args(argv)

    media_root = args.media_root
    evidence_store_root = args.evidence_store_root

    file_map = build_file_map(media_root)

    print("DEV_FILE_LOCATION_INDEX_SCAN")
    print(f"media_root: {media_root}")
    print(f"unique_file_ids: {len(file_map)}")
    print(f"entry_count: {len(file_map)}")

    idx = _build_index(
        evidence_snapshot_id=args.evidence_snapshot_id,
        policy_snapshot_id=args.policy_snapshot_id,
        toolchain_manifest_id=args.toolchain_manifest_id,
        file_map=file_map,
    )

    print("DEV_FILE_LOCATION_INDEX_OK")
    print(f"file_location_index_id: {idx.file_location_index_id}")

    out_path = _try_persist(evidence_store_root=evidence_store_root, idx=idx)
    if out_path is None:
        print("DEV_FILE_LOCATION_INDEX_NOTE: persist function not found; not persisted")
        return

    print("DEV_FILE_LOCATION_INDEX_PERSISTED")
    print(f"path: {out_path}")


if __name__ == "__main__":
    main()
PY

PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src ./.venv/bin/python -m py_compile src/aletheia_forensis/dev_file_location_index.py
PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Block 82, line 13181

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.dev_file_location_index \
  "/run/media/deck/20 TB/diagnosis_test" \
  --evidence-store-root "/run/media/deck/20 TB/diagnosis_test/evidence_store" \
  --policy-snapshot-id "blake3:PUT_REAL_64_HEX_HERE" \
  --evidence-snapshot-id "blake3:PUT_REAL_64_HEX_HERE" \
  --toolchain-manifest-id "blake3:PUT_REAL_64_HEX_HERE"
```

## Block 83, line 13238

```text
policy_snapshot_id: blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1
evidence_snapshot_id: blake3:3d4f71526b47e78576376...
```

## Block 84, line 13245

```bash
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.dev_file_location_index \
  "/run/media/deck/20 TB/diagnosis_test" \
  --evidence-store-root "/run/media/deck/20 TB/diagnosis_test/evidence_store" \
  --policy-snapshot-id "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1" \
  --evidence-snapshot-id "blake3:3d4f71526b47e78576376..." \
  --toolchain-manifest-id "blake3:<YOUR_EXISTING_TOOLCHAIN_MANIFEST_ID>"
```

## Block 85, line 13262

```bash
POLICY_ID="blake3:$(printf 'policy-dev' | b3sum | cut -d' ' -f1)"
EVIDENCE_ID="blake3:$(printf 'evidence-dev' | b3sum | cut -d' ' -f1)"
TOOLCHAIN_ID="blake3:$(printf 'toolchain-dev' | b3sum | cut -d' ' -f1)"

PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.dev_file_location_index \
  "/run/media/deck/20 TB/diagnosis_test" \
  --evidence-store-root "/run/media/deck/20 TB/diagnosis_test/evidence_store" \
  --policy-snapshot-id "$POLICY_ID" \
  --evidence-snapshot-id "$EVIDENCE_ID" \
  --toolchain-manifest-id "$TOOLCHAIN_ID"
```

## Block 86, line 13328

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

python - <<'PY'
from __future__ import annotations

import os
from pathlib import Path

from aletheia_forensis.ids.primitives import blake3_id
from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot
from aletheia_forensis.dev_file_location_index import main as run_fli

MEDIA_ROOT = Path("/run/media/deck/20 TB/diagnosis_test")
EVIDENCE_STORE_ROOT = MEDIA_ROOT / "evidence_store"

# 1) pick latest policy snapshot id from config/policies/snapshots/blake3
pol_dir = Path("config/policies/snapshots/blake3")
pol_files = sorted(pol_dir.glob("blake3_*.json"))
if not pol_files:
    raise SystemExit(f"No policy snapshots found at: {pol_dir}")
latest_pol = pol_files[-1].stem  # blake3_<hex>
policy_snapshot_id = latest_pol.replace("blake3_", "blake3:")

# 2) toolchain_manifest_id: deterministic dev id (stable)
toolchain_manifest_id = blake3_id(b"AletheiaForensis:DEV_TOOLCHAIN:v1\n")

# 3) evidence_snapshot_id: reuse most recent in target evidence_store if present; else build+persist
snap_dir = EVIDENCE_STORE_ROOT / "snapshots" / "blake3"
existing = sorted(snap_dir.glob("blake3_*.json")) if snap_dir.exists() else []
if existing:
    latest = existing[-1].stem  # blake3_<hex>
    evidence_snapshot_id = latest.replace("blake3_", "blake3:")
else:
    # Build file list: (file_id, byte_size) where file_id := blake3(file_bytes)
    files = []
    for root, _, names in os.walk(MEDIA_ROOT):
        for n in names:
            if n.lower().endswith((".mkv",".mp4",".avi",".mov",".m4v")):
                p = Path(root) / n
                b = p.read_bytes()
                files.append((blake3_id(b), len(b)))

    # Minimal extractor provenance for snapshot determinism (dev)
    extractors = [{
        "schema_version": "ExtractorProvenanceSchema:1",
        "extractor_name": "dev_file_bytes",
        "extractor_binary_hash": blake3_id(b"dev_file_bytes:v1\n"),
        "extractor_binary_hash_method": "manifest_v1",
        "extractor_config_hash": blake3_id(b"dev_default\n"),
    }]

    rec = persist_evidence_snapshot(
        root_evidence_dir=EVIDENCE_STORE_ROOT,
        policy_snapshot_id=policy_snapshot_id,
        extractors=extractors,
        files=files,
    )
    evidence_snapshot_id = rec["evidence_snapshot_id"]

# 4) invoke dev_file_location_index CLI programmatically (no placeholders)
argv = [
    "dev_file_location_index",
    str(MEDIA_ROOT),
    "--evidence-store-root", str(EVIDENCE_STORE_ROOT),
    "--policy-snapshot-id", policy_snapshot_id,
    "--evidence-snapshot-id", evidence_snapshot_id,
    "--toolchain-manifest-id", toolchain_manifest_id,
]
print("RUN:")
print(" ", " ".join(argv))
import sys
sys.argv = argv
run_fli()
PY
```

## Block 87, line 14052

```bash
tree -a -L 5 /home/deck/ai-computer-diagnostician/aletheia-forensis
```

