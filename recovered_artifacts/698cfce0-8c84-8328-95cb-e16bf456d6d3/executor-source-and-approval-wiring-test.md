# Actual executor/approval inputs and output

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9m. AI Operator _ Library Doctor_698cfce0-8c84-8328-95cb-e16bf456d6d3.raw.json` (blob `6b47200408467c4fa77fca74ccef178996933ba3`); Markdown blob `64f7352064463f520dfd0e940fa9d6e990cf75a5`. Historical evidence only, not new authorization or runtime certification.

## Source user message `d00af19e-e5ba-455c-9215-287d3f14dae5`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.correction_apply --help
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `3b3c792d-7dd2-49e2-981b-6efb7d906e1c`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.correction_apply -h ; echo "EXIT=$?"
EXIT=0
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `c6799e7e-622b-45b1-9175-f5d975c4c47e`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,260p' src/aletheia_forensis/runners/correction_apply.py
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
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `4ea8ee4f-353e-4183-9c2c-4ee97806c241`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '260,620p' src/aletheia_forensis/runners/correction_apply.py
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
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `3b2a3bb2-7ce8-407c-a526-475b37f3d7d8`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
rg -n "ApprovalRecord|SafetyApprovalRecordSchema|validate_approval_record|approval_record" \
  src/aletheia_forensis/safety src/aletheia_forensis/runners | head -n 200
src/aletheia_forensis/safety/schemas.py:10:SAFETY_APPROVAL_RECORD_SV = "SafetyApprovalRecordSchema:1"
src/aletheia_forensis/safety/schemas.py:19:    SAFETY_APPROVAL_RECORD_SV: "ApprovalRecordSchema_1.json",
src/aletheia_forensis/runners/correction_apply.py:40:def _validate_safety_approval_record(obj: Dict[str, Any]) -> None:
src/aletheia_forensis/runners/correction_apply.py:41:    fn = getattr(safety_validate, "validate_approval_record_strict", None)
src/aletheia_forensis/runners/correction_apply.py:158:    approval_record: Mapping[str, Any],
src/aletheia_forensis/runners/correction_apply.py:167:    - approval_record validates against SafetyApprovalRecordSchema:1
src/aletheia_forensis/runners/correction_apply.py:169:    - correction_plan.plan_id must be in approval_record.plan_ids
src/aletheia_forensis/runners/correction_apply.py:170:    - if dry_run_report exposes approval_request_id, it must equal approval_record.approval_request_id
src/aletheia_forensis/runners/correction_apply.py:179:    _validate_safety_approval_record(dict(approval_record))
src/aletheia_forensis/runners/correction_apply.py:186:    decision = approval_record.get("decision")
src/aletheia_forensis/runners/correction_apply.py:208:    plan_ids = approval_record.get("plan_ids")
src/aletheia_forensis/runners/correction_apply.py:210:        raise RuntimeError("APPROVAL STRUCTURE ERROR: approval_record.plan_ids missing/invalid")
src/aletheia_forensis/runners/correction_apply.py:212:        raise RuntimeError("APPROVAL BINDING MISMATCH: correction plan_id not present in approval_record.plan_ids")
src/aletheia_forensis/runners/correction_apply.py:216:    appr_req = approval_record.get("approval_request_id")
src/aletheia_forensis/runners/correction_apply.py:219:            raise RuntimeError("APPROVAL BINDING MISSING: approval_record.approval_request_id required")
src/aletheia_forensis/runners/correction_apply.py:221:            raise RuntimeError("APPROVAL BINDING MISMATCH: approval_request_id differs (dry_run_report vs approval_record)")
src/aletheia_forensis/runners/correction_apply.py:302:        "approval_record_id": str(approval_record.get("artifact_id") or ""),
src/aletheia_forensis/safety/build.py:121:def build_approval_record(
src/aletheia_forensis/safety/build.py:137:        "schema_version": "SafetyApprovalRecordSchema:1",
src/aletheia_forensis/safety/build.py:138:        "artifact_type": "ApprovalRecord",
src/aletheia_forensis/safety/tests/test_build_min.py:4:    build_approval_record,
src/aletheia_forensis/safety/tests/test_build_min.py:62:def test_build_approval_record_min():
src/aletheia_forensis/safety/tests/test_build_min.py:63:    r = build_approval_record(
src/aletheia_forensis/safety/schemas/ApprovalRecordSchema_1.json:3:  "title": "SafetyApprovalRecordSchema:1",
src/aletheia_forensis/safety/schemas/ApprovalRecordSchema_1.json:20:    "schema_version": { "const": "SafetyApprovalRecordSchema:1" },
src/aletheia_forensis/safety/schemas/ApprovalRecordSchema_1.json:21:    "artifact_type": { "const": "ApprovalRecord" },
src/aletheia_forensis/safety/tests/test_validate.py:52:def test_approval_record_valid_minimal_resolved():
src/aletheia_forensis/safety/tests/test_validate.py:54:        "schema_version": "SafetyApprovalRecordSchema:1",
src/aletheia_forensis/safety/tests/test_validate.py:55:        "artifact_type": "ApprovalRecord",
src/aletheia_forensis/safety/tests/test_approval_validation.py:49:def test_approval_record_valid_minimal():
src/aletheia_forensis/safety/tests/test_approval_validation.py:51:        "schema_version": "SafetyApprovalRecordSchema:1",
src/aletheia_forensis/safety/tests/test_approval_validation.py:52:        "artifact_type": "ApprovalRecord",
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `44b5871a-2256-48c3-b2f7-74e99287b439`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,220p' src/aletheia_forensis/safety/build.py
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
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `aecef6e7-474d-4a4c-aa2b-bf8f45d7634d`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
cat src/aletheia_forensis/safety/schemas/ApprovalRecordSchema_1.json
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
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `e3846fd8-6b1f-46ea-bb1e-1dcc5413e21d`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
import json
from pathlib import Path

from aletheia_forensis.safety.build import build_approval_record
from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.runners.correction_apply import apply_correction_plan_with_approval

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
evidence_store_root = repo_root / "evidence_store"
media_root = Path("/run/media/deck/20 TB/diagnosis_test")

# Inputs you already produced
plan_path = evidence_store_root / "plans" / "correction_plans" / "blake3" / "blake3_e7c60c90346615a716bc99e760927c250273c5aaac70861050b55694ab9a6340.json"
dry_run_path = evidence_store_root / "reports" / "correction_dry_run" / "blake3" / "blake3_8e8e35173706b2a48279b23c6a97a6cd59b9b19f4aaa5f44c4fda95163121e51.json"
approval_request_path = evidence_store_root / "reports" / "safety_bundle" / "blake3" / "blake3:b0b7b6d8f152665ca6b14e206bafa5af3bf0252c47d25f742c603151b261eb2a.approval_request.json"
file_location_index_path = evidence_store_root / "location_index" / "blake3" / "85" / "blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df.json"

plan = json.loads(plan_path.read_text("utf-8"))
dry = json.loads(dry_run_path.read_text("utf-8"))
req = json.loads(approval_request_path.read_text("utf-8"))
loc = json.loads(file_location_index_path.read_text("utf-8"))

# Build a schema-valid approval record (this is the human “yes”)
approval_record = build_approval_record(
    evidence_snapshot_id=req["evidence_snapshot_id"],
    policy_snapshot_id=req["policy_snapshot_id"],
    approval_request_id=req["artifact_id"],
    plan_ids=req["plan_ids"],
    decision="APPROVED",
    human_identity="LOCAL_OPERATOR:deck@steamdeck",
    stop_state="RESOLVED",
    toolchain_manifest_id=req.get("toolchain_manifest_id"),
    notes="ApprovalRecord generated for executor wiring test (expect SKIP for MARK_REDUNDANT).",
)

out_dir = evidence_store_root / "reports" / "safety_bundle" / "blake3"
out_dir.mkdir(parents=True, exist_ok=True)
approval_record_path = out_dir / f"{approval_record['artifact_id']}.approval_record.json"
approval_record_path.write_bytes(canonical_json_bytes(approval_record) + b"\n")

print("WROTE_APPROVAL_RECORD", approval_record_path)

# Apply (will execute only PROPOSE_RENAME/PROPOSE_MOVE; MARK_REDUNDANT will be skipped)
report = apply_correction_plan_with_approval(
    correction_plan=plan,
    dry_run_report=dry,
    approval_record=approval_record,
    file_location_index=loc,
    media_root=media_root,
    evidence_store_root=evidence_store_root,
)

print("APPLY_REPORT_ID", report.get("report_id"))
print("APPLY_STATUS", report.get("status"))
print("APPLY_STOP_STATE", report.get("stop_state"))
print("APPLIED_COUNT", len(report.get("applied") or []))
print("SKIPPED_COUNT", len(report.get("skipped") or []))
PYint("ERRORS_COUNT", len(report.get("errors") or []))
WROTE_APPROVAL_RECORD /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/safety_bundle/blake3/blake3:b3490e7a3de1f3ed518fbf1e7ce7a437cdf96291684d2f26c5f0455c2dbc548d.approval_record.json
APPLY_REPORT_ID blake3:f1117358e8afadd2b1682a840ad06b5653feaa3e91aa3f58f35875019056531b
APPLY_STATUS APPLIED
APPLY_STOP_STATE RESOLVED
APPLIED_COUNT 0
SKIPPED_COUNT 1
ERRORS_COUNT 0
(deck@steamdeck aletheia-forensis)$ 
