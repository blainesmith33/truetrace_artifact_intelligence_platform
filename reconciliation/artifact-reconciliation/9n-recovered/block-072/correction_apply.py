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

# Special routing prefix: if a plan proposes a path under this prefix,
# the executor routes it to the DRIVE ROOT quarantine folder:
#   quarantine_root := media_root.parent / "__aletheia_quarantine__"
QUARANTINE_PREFIX = "__aletheia_quarantine__"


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
    source_relative_path: Optional[str],
) -> Optional[Path]:
    """
    Resolve the specific instance to operate on.

    If source_relative_path is provided:
      - MUST match one of the known relative_paths for file_id in FileLocationIndex
      - This prevents arbitrary path injection and enables instance-level targeting.

    Otherwise:
      - Deterministic fallback: first relative path in sorted order for file_id.
    """
    rels = sorted(file_map.get(file_id, []))
    if not rels:
        return None

    if isinstance(source_relative_path, str) and source_relative_path:
        if source_relative_path not in rels:
            raise RuntimeError(
                "SOURCE_RELATIVE_PATH_NOT_IN_LOCATION_INDEX: "
                f"file_id={file_id} source_relative_path={source_relative_path}"
            )
        return (media_root / source_relative_path).resolve()

    return (media_root / rels[0]).resolve()


def _quarantine_root_for_media_root(media_root: Path) -> Path:
    # Drive root is the parent directory of the library/media root.
    # Example:
    #   media_root = /run/media/deck/20 TB/Movies
    #   quarantine_root = /run/media/deck/20 TB/__aletheia_quarantine__
    return (media_root.parent / QUARANTINE_PREFIX).resolve()


def _assert_safe_relpath(rel: str) -> None:
    if not isinstance(rel, str) or not rel:
        raise ValueError("invalid empty relpath")
    if rel.startswith(("/", "\\")):
        raise ValueError(f"absolute proposed_path is forbidden: {rel!r}")
    # Basic traversal guard (string form).
    parts = Path(rel).parts
    if any(p == ".." for p in parts):
        raise ValueError(f"path traversal '..' is forbidden in proposed_path: {rel!r}")


def _assert_within_base(*, base: Path, p: Path, what: str) -> None:
    base_r = base.resolve()
    p_r = p.resolve()
    try:
        # Python 3.9+ Path.is_relative_to
        if not p_r.is_relative_to(base_r):  # type: ignore[attr-defined]
            raise RuntimeError(f"{what} escapes base; base={base_r} path={p_r}")
    except AttributeError:
        # Fallback (should not happen on Py3.13)
        base_str = str(base_r).rstrip(os.sep) + os.sep
        if not str(p_r).startswith(base_str):
            raise RuntimeError(f"{what} escapes base; base={base_r} path={p_r}")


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

    quarantine_root = _quarantine_root_for_media_root(media_root)

    # MOVE routing:
    # - If proposed_path begins with "__aletheia_quarantine__/", route to drive-root quarantine.
    # - Otherwise, route under media_root.
    if action_type == ACTION_PROPOSE_MOVE:
        if not proposed_path:
            raise ValueError("PROPOSE_MOVE missing proposed_path")
        _assert_safe_relpath(proposed_path)

        if proposed_path == QUARANTINE_PREFIX or proposed_path.startswith(QUARANTINE_PREFIX + "/"):
            # Strip prefix so we don't create __aletheia_quarantine__/__aletheia_quarantine__/...
            rel = proposed_path[len(QUARANTINE_PREFIX) :].lstrip("/")
            if not rel:
                raise ValueError("quarantine proposed_path missing subpath after prefix")
            dest_dir = (quarantine_root / rel).resolve()
            _assert_within_base(base=quarantine_root, p=dest_dir, what="quarantine destination dir")
        else:
            dest_dir = (media_root / proposed_path).resolve()
            _assert_within_base(base=media_root, p=dest_dir, what="media_root destination dir")

    if action_type == ACTION_PROPOSE_RENAME:
        if not proposed_name:
            raise ValueError("PROPOSE_RENAME missing proposed_name")
        dest_name = proposed_name

    # Allow combined (move+rename) if both are present
    if proposed_path:
        _assert_safe_relpath(proposed_path)
        if proposed_path == QUARANTINE_PREFIX or proposed_path.startswith(QUARANTINE_PREFIX + "/"):
            rel = proposed_path[len(QUARANTINE_PREFIX) :].lstrip("/")
            if not rel:
                raise ValueError("quarantine proposed_path missing subpath after prefix")
            dest_dir = (quarantine_root / rel).resolve()
            _assert_within_base(base=quarantine_root, p=dest_dir, what="quarantine destination dir")
        else:
            dest_dir = (media_root / proposed_path).resolve()
            _assert_within_base(base=media_root, p=dest_dir, what="media_root destination dir")

    if proposed_name:
        dest_name = proposed_name

    dest = (dest_dir / dest_name).resolve()

    # Final containment sanity:
    # If dest_dir is under quarantine_root, dest must be too; else under media_root.
    if dest_dir.resolve() == quarantine_root or str(dest_dir.resolve()).startswith(str(quarantine_root) + os.sep):
        _assert_within_base(base=quarantine_root, p=dest, what="quarantine destination path")
    else:
        _assert_within_base(base=media_root, p=dest, what="media_root destination path")

    return dest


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

    Quarantine routing:
    - If proposed_path starts with "__aletheia_quarantine__/", destination is placed at:
        media_root.parent / "__aletheia_quarantine__" / <rest-of-path>
      (i.e., quarantine exists OUTSIDE the library folder at the drive root.)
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
        raise RuntimeError(
            "APPROVAL BINDING MISMATCH: correction plan_id not present in approval_record.plan_ids"
        )

    # Optional but strong binding if dry_run_report includes approval_request_id
    dry_req = dry_run_report.get("approval_request_id")
    appr_req = approval_record.get("approval_request_id")
    if isinstance(dry_req, str) and dry_req:
        if not isinstance(appr_req, str) or not appr_req:
            raise RuntimeError("APPROVAL BINDING MISSING: approval_record.approval_request_id required")
        if appr_req != dry_req:
            raise RuntimeError(
                "APPROVAL BINDING MISMATCH: approval_request_id differs (dry_run_report vs approval_record)"
            )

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

        try:
            cur_abs = _resolve_current_abs(
                media_root=media_root,
                file_id=target_file_id,
                file_map=file_map,
                source_relative_path=it.get("source_relative_path"),
            )
        except Exception as e:
            errors.append(f"item_id={item_id}: resolve_current_abs_error: {type(e).__name__}: {e}")
            continue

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

        try:
            dest_abs.parent.mkdir(parents=True, exist_ok=True)
        except Exception as e:
            errors.append(f"item_id={item_id}: mkdir failed: {type(e).__name__}: {e}")
            continue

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
