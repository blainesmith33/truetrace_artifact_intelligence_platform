# Historical matched fences (not current instructions)

## Block 72, line 13189

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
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
PY
```

## Block 73, line 13631

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Block 74, line 14157

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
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
PY
```

## Block 75, line 14599

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
cat > src/aletheia_forensis/tests/test_correction_apply_quarantine_routing.py <<'PY'
from __future__ import annotations

from pathlib import Path

import pytest

from aletheia_forensis.runners.correction_apply import (
    ACTION_PROPOSE_MOVE,
    QUARANTINE_PREFIX,
    _compute_destination,
)


def test_quarantine_prefix_routes_to_drive_root_not_library_root(tmp_path: Path) -> None:
    # Simulate a "drive root" and a library under it.
    drive_root = tmp_path / "drive"
    media_root = drive_root / "diagnosis_test"
    media_root.mkdir(parents=True, exist_ok=True)

    current_abs = media_root / "Movies" / "A.mkv"
    current_abs.parent.mkdir(parents=True, exist_ok=True)
    current_abs.write_bytes(b"aaa")

    proposed_path = f"{QUARANTINE_PREFIX}/redundant/66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619"

    dest = _compute_destination(
        media_root=media_root,
        current_abs=current_abs,
        action_type=ACTION_PROPOSE_MOVE,
        proposed_path=proposed_path,
        proposed_name=None,
    )

    # Expected: drive_root/__aletheia_quarantine__/redundant/<id>/A.mkv
    assert dest == (
        drive_root
        / QUARANTINE_PREFIX
        / "redundant"
        / "66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619"
        / "A.mkv"
    )


def test_quarantine_prefix_does_not_double_nest(tmp_path: Path) -> None:
    drive_root = tmp_path / "drive"
    media_root = drive_root / "diagnosis_test"
    media_root.mkdir(parents=True, exist_ok=True)

    current_abs = media_root / "A.mkv"
    current_abs.write_bytes(b"aaa")

    proposed_path = f"{QUARANTINE_PREFIX}/{QUARANTINE_PREFIX}/redundant/x"

    dest = _compute_destination(
        media_root=media_root,
        current_abs=current_abs,
        action_type=ACTION_PROPOSE_MOVE,
        proposed_path=proposed_path,
        proposed_name=None,
    )

    # This is allowed as a literal subpath (we don't "normalize away" names),
    # but it must still be rooted at drive_root/__aletheia_quarantine__/...
    assert str(dest).startswith(str(drive_root / QUARANTINE_PREFIX))


@pytest.mark.parametrize(
    "bad",
    [
        "/absolute/path",
        "../traversal",
        "a/../b",
        r"\windows\absolute",
    ],
)
def test_proposed_path_rejects_absolute_or_traversal(tmp_path: Path, bad: str) -> None:
    drive_root = tmp_path / "drive"
    media_root = drive_root / "diagnosis_test"
    media_root.mkdir(parents=True, exist_ok=True)

    current_abs = media_root / "A.mkv"
    current_abs.write_bytes(b"aaa")

    with pytest.raises(Exception):
        _compute_destination(
            media_root=media_root,
            current_abs=current_abs,
            action_type=ACTION_PROPOSE_MOVE,
            proposed_path=bad,
            proposed_name=None,
        )
PY
```

## Block 76, line 14700

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Block 77, line 14784

```
/run/media/deck/20 TB/media_library/
    movies/
    tv_shows/
```

## Block 78, line 14792

```
media_root = /run/media/deck/20 TB/media_library
```

## Block 79, line 14804

```
/run/media/deck/20 TB/__aletheia_quarantine__/
```

## Block 80, line 14818

```
media_root = /run/media/deck/20 TB
```

## Block 81, line 14824

```
/run/media/deck/__aletheia_quarantine__
```

## Block 82, line 14834

```
/run/media/deck/20 TB/
    media_library/
        movies/
        tv_shows/
    __aletheia_quarantine__/
```

## Block 83, line 14864

```
tree -a -L 4 "/run/media/deck/20_TB"
```

## Block 84, line 14870

```
sudo pacman -S tree
```

## Block 85, line 14876

```
cd "/run/media/deck/20_TB" && \
echo "PWD: $(pwd)" && \
echo "────────────────────────────────────────" && \
tree -a -L 5 && \
echo "────────────────────────────────────────" && \
find . -maxdepth 3 -type d | sort
```

## Block 86, line 14902

```
tree -d -L 5 "/run/media/deck/20_TB"
```

## Block 87, line 14908

```
tree -d "/run/media/deck/20_TB"
```

## Block 88, line 14914

```
sudo pacman -S tree
```

## Block 89, line 14920

```
find "/run/media/deck/20_TB" -type d | sort
```

## Block 90, line 14934

```
/run/media/deck/20_TB/media_library/
```

## Block 91, line 14950

```
tree -d -L 3 "/run/media/deck/20_TB"
```

## Block 92, line 14956

```
20_TB/
├── __aletheia_quarantine__/
└── media_library/
    ├── movies/
    └── tv_shows/
```

## Block 93, line 14970

```
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.dev_diagnosis_test \
"/run/media/deck/20_TB/media_library"
```

## Block 94, line 15017

```bash
cd "/run/media/deck/20_TB" && \
find . -type d -print | sed 's|^\./||' | sort | head -n 400
```

## Block 95, line 15024

```bash
cd "/run/media/deck/20_TB" && \
find . -maxdepth 4 -type d -print | sed 's|^\./||' | sort
```

## Block 96, line 15031

```bash
cd "/run/media/deck/20_TB" && \
find "media_library" "__aletheia_quarantine__" -maxdepth 4 -type d -print | sort
```

## Block 97, line 15055

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.dev_diagnosis_test "/run/media/deck/20_TB/media_library"
```

## Block 98, line 15082

```bash
# 1) Count media files so we know the scale
cd "/run/media/deck/20_TB/media_library" && \
echo "Movies count:" && find movies -type f \( -iname '*.mkv' -o -iname '*.mp4' -o -iname '*.avi' -o -iname '*.m4v' -o -iname '*.mov' \) | wc -l && \
echo "TV count:" && find tv_shows -type f \( -iname '*.mkv' -o -iname '*.mp4' -o -iname '*.avi' -o -iname '*.m4v' -o -iname '*.mov' \) | wc -l
```

## Block 99, line 15091

```bash
# 2) Build a sample library (symlinks only)
SAMPLE="/run/media/deck/20_TB/__aletheia_sample_media_library" && \
rm -rf "$SAMPLE" && mkdir -p "$SAMPLE/movies" "$SAMPLE/tv_shows" && \
cd "/run/media/deck/20_TB/media_library" && \
find movies -type f \( -iname '*.mkv' -o -iname '*.mp4' \) | shuf -n 250 | while read -r p; do ln -s "/run/media/deck/20_TB/media_library/$p" "$SAMPLE/movies/$(basename "$p")"; done && \
find tv_shows -type f \( -iname '*.mkv' -o -iname '*.mp4' \) | shuf -n 250 | while read -r p; do ln -s "/run/media/deck/20_TB/media_library/$p" "$SAMPLE/tv_shows/$(basename "$p")"; done && \
echo "SAMPLE_READY: $SAMPLE"
```

## Block 100, line 15101

```bash
# 3) Time the diagnosis harness on the sample
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
/usr/bin/time -v PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.dev_diagnosis_test "/run/media/deck/20_TB/__aletheia_sample_media_library"
```

## Block 101, line 15157

```
aletheia_forensis.runners.dev_diagnosis_test
```

## Block 102, line 15171

```python
media_files = list(discover_media_files(media_root))
total = len(media_files)
```

## Block 103, line 15182

```python
import sys
import time
import itertools

SPINNER = itertools.cycle(["|", "/", "-", "\\"])

start = time.time()
```

## Block 104, line 15198

```python
for idx, path in enumerate(media_files, start=1):
    spinner = next(SPINNER)
    elapsed = time.time() - start
    rate = idx / elapsed if elapsed > 0 else 0
    remaining = total - idx
    eta = remaining / rate if rate > 0 else 0

    sys.stdout.write(
        f"\r{spinner} [{idx}/{total}] "
        f"{path.name[:50]:50} "
        f"elapsed={elapsed:6.1f}s "
        f"rate={rate:5.2f} f/s "
        f"eta={eta/60:5.1f}m"
    )
    sys.stdout.flush()

    process_file(path)
```

## Block 105, line 15220

```python
print("\nSCAN COMPLETE")
```

## Block 106, line 15230

```
/ [1432/12840] The_Adjustment_Bureau_2011.mkv       elapsed= 312.4s rate= 4.58 f/s eta= 38.2m
```

## Block 107, line 15251

```
[HASHING] 132/12500 ...
```

## Block 108, line 15263

```python
if idx % 500 == 0:
    print(f"\nCHECKPOINT: {idx}/{total} processed")
```

## Block 109, line 15276

```python
import shutil

total_bytes, used, free = shutil.disk_usage(media_root)
```

## Block 110, line 15284

```
Drive free: 10.6 TiB
```

## Block 111, line 15294

```python
import psutil
mem = psutil.Process().memory_info().rss / (1024*1024)
```

## Block 112, line 15301

```
mem=412MB
```

## Block 113, line 15361

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
LOG="logs/diagnosis_test_$(date -u +%Y%m%dT%H%M%SZ).log" && \
mkdir -p logs && \
PYTHONPATH=src stdbuf -oL -eL ./.venv/bin/python -u -m aletheia_forensis.dev_diagnosis_test \
  "/run/media/deck/20_TB/diagnosis_test" \
  2>&1 | tee "$LOG"
```

## Block 114, line 15398

```bash
cd "/run/media/deck/20_TB/media_library" && \
echo "COUNTING VIDEO FILES..." && \
find movies tv_shows -type f \
  \( -iname "*.mp4" -o -iname "*.mkv" -o -iname "*.avi" -o -iname "*.mov" \) \
  | tee /tmp/all_video_files.txt \
  | wc -l
```

## Block 115, line 15418

```bash
echo "MOVIES:" && \
grep "^movies/" /tmp/all_video_files.txt | wc -l && \
echo "TV_SHOWS:" && \
grep "^tv_shows/" /tmp/all_video_files.txt | wc -l
```

## Block 116, line 15429

```bash
shuf -n 10 /tmp/all_video_files.txt
```

## Block 117, line 15503

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONUNBUFFERED=1 PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.dev_diagnosis_test \
  "/run/media/deck/20_TB/diagnosis_test" \
  2>&1 | tee "/tmp/aletheia_diagnosis_test.log"
```

## Block 118, line 15511

```bash
tail -f "/tmp/aletheia_diagnosis_test.log"
```

## Block 119, line 15540

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
rg -n "dev_diagnosis_test|Diagnosis|doctor_report|ffprobe" src/aletheia_forensis -S && \
echo "────────────────────────────────────────" && \
sed -n '1,260p' src/aletheia_forensis/dev_diagnosis_test.py
```

## Block 120, line 15548

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
rg -n "for .* in .*files|iter_.*files|walk|rglob|glob\\(" src/aletheia_forensis -S | head -n 80
```

## Block 121, line 15566

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
ionice -c2 -n7 nice -n 10 \
PYTHONUNBUFFERED=1 PYTHONPATH=src ./.venv/bin/python -m <YOUR_SCAN_MODULE> \
  "/run/media/deck/20_TB/media_library" \
  2>&1 | tee "/tmp/aletheia_scan_media_library.log"
```

## Block 122, line 15625

```bash
cd "/run/media/deck/20_TB/media_library" && \
TOTAL=$(wc -l < /tmp/all_video_files.txt) && \
echo "TOTAL=$TOTAL" && \
pv -l -s "$TOTAL" /tmp/all_video_files.txt > /dev/null
```

## Block 123, line 15647

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,260p' src/aletheia_forensis/dev_diagnosis_test.py
```

## Block 124, line 15653

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
rg -n "rglob\\(|glob\\(|os\\.walk|iter_.*file|for .* in .*files|ffprobe" src/aletheia_forensis -S | head -n 120
```

## Block 125, line 15700

```bash
sudo pacman -S pv
```

## Block 126, line 15706

```bash
cd "/run/media/deck/20_TB/media_library" && \
TOTAL=$(wc -l < /tmp/all_video_files.txt) && \
pv -l -s "$TOTAL" /tmp/all_video_files.txt > /dev/null
```

## Block 127, line 15726

```bash
cd "/run/media/deck/20_TB/media_library" && \
TOTAL=$(wc -l < /tmp/all_video_files.txt) && \
COUNT=0 && \
while read -r line; do
  COUNT=$((COUNT+1))
  if (( COUNT % 200 == 0 )); then
    printf "\rProgress: %d/%d (%.2f%%)" \
      "$COUNT" "$TOTAL" "$(echo "$COUNT*100/$TOTAL" | bc -l)"
  fi
done < /tmp/all_video_files.txt && \
echo
```

## Block 128, line 15782

```bash
sed -n '1,300p' src/aletheia_forensis/dev_diagnosis_test.py
```

## Block 129, line 15795

```
/run/media/deck/20_TB/media_library
```

## Block 130, line 15813

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONUNBUFFERED=1 PYTHONPATH=src ./.venv/bin/python \
  -m aletheia_forensis.dev_diagnosis_test \
  "/run/media/deck/20_TB/media_library" \
  2>&1 | tee "/tmp/aletheia_media_library.log"
```

## Block 131, line 15841

```bash
htop
```

## Block 132, line 15847

```bash
watch -n 2 "ls -lh /tmp/aletheia_media_library.log"
```

## Block 133, line 15893

```bash
pgrep -af "aletheia_forensis\.dev_diagnosis_test|dev_diagnosis_test"
```

## Block 134, line 15899

```bash
PID=$(pgrep -f "aletheia_forensis\.dev_diagnosis_test|dev_diagnosis_test" | head -n1) && \
ps -p "$PID" -o pid,etime,%cpu,%mem,cmd && \
echo "----" && \
cat /proc/"$PID"/io 2>/dev/null | sed -n '1,12

## User

I don't think you fully understand what I'm saying. I'm expecting to see LIVE updates as to what it's doing. are you sure you understand what I'm saying?

## Assistant

Yes. You want **live progress in Konsole while the scan is running**: at minimum *current file*, plus *N of total*, and ideally rate/ETA. Right now you’re not getting that because the runner isn’t emitting progress during the loop (it’s buffering work and printing only a final summary).

There are only two real ways to get true live updates:

1) **Change the code** to emit progress as it iterates files (best).
2) Wrap it externally with something that shows progress **only for the file enumeration**, not for the internal work (this won’t show “which file is being scanned” inside the Python loop unless Python prints it).

So: we need (1).

## What to implement (minimal, robust, doesn’t spam)
Add a small progress reporter that writes to **stderr** and updates the same line:

- `SCAN 123/5786 (2.1%) | current=tv_shows/.../S03E03.mkv | 14.2 it/s | ETA 00:06:43`
- Throttle updates (e.g., every 0.25s or every 25 files)
- Always flush
- Still works with `tee` (stderr is captured by `2>&1`)

Also: you don’t have `pv`, so we can’t rely on that.

## One concrete next step (commands only, no manual edits)
Run this to show me exactly where to wire it (and I’ll give you full-file replacement output for the right file):

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
rg -n "def main\(|dev_diagnosis_test|DEV_DIAGNOSIS_TEST_OK|num_files" -S src/aletheia_forensis | head -n 50
```

## Block 135, line 15940

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
python3 - <<'PY'
from pathlib import Path
import re

root = Path("src/aletheia_forensis")
hits = []
for p in root.rglob("*.py"):
    s = p.read_text("utf-8", errors="ignore")
    if "DEV_DIAGNOSIS_TEST_OK" in s or "dev_diagnosis_test" in s:
        hits.append(p)
print("\n".join(str(x) for x in hits))
PY
```

## Block 136, line 16013

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
cp -av src/aletheia_forensis/dev_diagnosis_test.py /tmp/dev_diagnosis_test.py.current && \
wc -l /tmp/dev_diagnosis_test.py.current && \
sha256sum /tmp/dev_diagnosis_test.py.current
```

## Block 137, line 16023

```bash
split -b 200k -d -a 3 /tmp/dev_diagnosis_test.py.current /tmp/ddt_ && \
ls -1 /tmp/ddt_*
```

## Block 138, line 16030

```bash
sed -n '1,99999p' /tmp/ddt_000
```

## Block 139, line 16841

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
cat > src/aletheia_forensis/dev_diagnosis_test.py <<'PY'
# src/aletheia_forensis/dev_diagnosis_test.py

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path
from typing import Any, Callable, Dict, Iterable, List, Mapping, Optional, Tuple

from blake3 import blake3

from aletheia_forensis.core.hashing import blake3_hash
from aletheia_forensis.evidence.object import EvidenceObject, persist_evidence_object_immutable
from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot
from aletheia_forensis.operator.build import build_doctor_report
from aletheia_forensis.operator.runner import run_operator
from aletheia_forensis.operator.validate import validate_doctor_report_dict
from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot
from aletheia_forensis.runners.operator_reports import persist_doctor_report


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

_TOOLCHAIN_MANIFEST_ID = "toolchain_dev_diagnosis_test_v1"

_OPERATOR_SCOPE_SCHEMA_ID = "https://aletheia-forensis/schemas/operator/OperatorScopeSchema_1.json"
_DOCTOR_REPORT_SCHEMA_ID = "https://aletheia-forensis/schemas/operator/DoctorReportSchema_1.json"

# Runtime bucketing for candidate grouping (seconds).
_RUNTIME_BUCKET_SECONDS = 10

# Weak episodic duration heuristic window (seconds).
# Diagnostic-only; does NOT assert identity.
_EPISODIC_WEAK_MIN_SECONDS = 18 * 60   # 18 minutes
_EPISODIC_WEAK_MAX_SECONDS = 90 * 60   # 90 minutes

# Episodic cluster heuristic:
# IMPORTANT HARDENING:
#  - Require >=3 files in a tight duration band to treat cluster as episodic-like.
#    This avoids false positives where a movie exists in two quality variants (common case).
#  - This still catches mini-series disc rips like your "V" case (3 disks).
_EPISODIC_CLUSTER_MIN_FILES = 3
_EPISODIC_CLUSTER_REL_TOL = 0.05  # 5%
_EPISODIC_CLUSTER_MIN_SECONDS = 10 * 60   # ignore tiny clips
_EPISODIC_CLUSTER_MAX_SECONDS = 12 * 60 * 60  # ignore absurd concatenations


def _iter_media_files(root: Path) -> Iterable[Path]:
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames.sort()
        filenames.sort()
        for fn in filenames:
            p = Path(dirpath) / fn
            if p.suffix.lower() in _VIDEO_EXTS:
                yield p


def _blake3_file_streaming(path: Path, chunk_size: int = 1024 * 1024) -> str:
    h = blake3()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(chunk_size), b""):
            h.update(chunk)
    return f"blake3:{h.hexdigest()}"


def _bucket_seconds(raw_seconds: float, bucket: int) -> int:
    # Deterministic "round half up" bucketing (avoid Python's ties-to-even round()).
    if bucket <= 0:
        raise ValueError("bucket must be > 0")
    if raw_seconds < 0:
        # durations should not be negative; keep deterministic behavior anyway
        q = raw_seconds / float(bucket)
        return int(q - 0.5) * bucket
    q = raw_seconds / float(bucket)
    return int(q + 0.5) * bucket


def _ffprobe_probe(path: Path) -> Dict[str, Any]:
    """
    Authoritative-derived probe (bytes -> ffprobe).
    Returns a dict with:
      - ok: bool
      - duration_raw: float|None
      - duration_rounded_seconds: int|None
      - format_tags: dict[str,str]
      - stream_tags: list[dict[str,str]]
      - chapters: list[dict]  (as returned by ffprobe)
      - errors: list[str]     (descriptive telemetry only)
    """
    cmd = [
        "ffprobe",
        "-v",
        "error",
        "-print_format",
        "json",
        "-show_format",
        "-show_streams",
        "-show_chapters",
        str(path),
    ]

    try:
        proc = subprocess.run(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
            text=True,
        )
    except FileNotFoundError:
        return {
            "ok": False,
            "duration_raw": None,
            "duration_rounded_seconds": None,
            "format_tags": {},
            "stream_tags": [],
            "chapters": [],
            "errors": ["ffprobe_not_found"],
        }

    if proc.returncode != 0:
        return {
            "ok": False,
            "duration_raw": None,
            "duration_rounded_seconds": None,
            "format_tags": {},
            "stream_tags": [],
            "chapters": [],
            "errors": ["ffprobe_returncode_nonzero"],
        }

    try:
        payload = json.loads(proc.stdout)
    except Exception:
        return {
            "ok": False,
            "duration_raw": None,
            "duration_rounded_seconds": None,
            "format_tags": {},
            "stream_tags": [],
            "chapters": [],
            "errors": ["ffprobe_json_parse_failed"],
        }

    fmt = payload.get("format")
    if not isinstance(fmt, dict):
        fmt = {}

    # duration
    duration_raw: Optional[float]
    duration_rounded_seconds: Optional[int]
    try:
        duration_raw = float(fmt.get("duration"))
        if duration_raw <= 0:
            duration_raw = None
    except Exception:
        duration_raw = None

    if duration_raw is None:
        duration_rounded_seconds = None
    else:
        duration_rounded_seconds = int(round(duration_raw))

    # tags
    format_tags: Dict[str, str] = {}
    tags = fmt.get("tags")
    if isinstance(tags, dict):
        for k, v in tags.items():
            if isinstance(k, str) and v is not None:
                format_tags[k] = str(v)

    stream_tags: List[Dict[str, str]] = []
    streams = payload.get("streams")
    if isinstance(streams, list):
        for s in streams:
            if not isinstance(s, dict):
                continue
            st = s.get("tags")
            if isinstance(st, dict):
                out: Dict[str, str] = {}
                for k, v in st.items():
                    if isinstance(k, str) and v is not None:
                        out[k] = str(v)
                if out:
                    stream_tags.append(out)

    chapters = payload.get("chapters")
    if not isinstance(chapters, list):
        chapters = []

    return {
        "ok": True,
        "duration_raw": duration_raw,
        "duration_rounded_seconds": duration_rounded_seconds,
        "format_tags": format_tags,
        "stream_tags": stream_tags,
        "chapters": chapters,
        "errors": [],
    }


def _tags_indicate_episodic(format_tags: Dict[str, str], stream_tags: List[Dict[str, str]]) -> Tuple[bool, Optional[str]]:
    """
    Conservative: only return True on explicit season/episode-style markers.
    """
    episodic_keys = {
        "season",
        "season_number",
        "episode",
        "episode_id",
        "episode_sort",
        "episode_number",
        "tvseason",
        "tvepisode",
        "tvepisodeid",
        "tvshow",
        "show",
        "series",
    }

    def _check_tag_dict(d: Dict[str, str]) -> Optional[str]:
        for k in d.keys():
            kl = k.strip().lower()
            if kl in episodic_keys:
                return f"tag_key:{k}"
        # accept "s01e02" in tag values (very conservative)
        for k, v in d.items():
            if not isinstance(v, str):
                continue
            vl = v.lower()
            for i in range(0, max(0, len(vl) - 5)):
                chunk = vl[i : i + 6]
                if (
                    len(chunk) == 6
                    and chunk[0] == "s"
                    and chunk[3] == "e"
                    and chunk[1:3].isdigit()
                    and chunk[4:6].isdigit()
                ):
                    return f"tag_value_sxxeyy:{k}"
        return None

    r = _check_tag_dict(format_tags)
    if r is not None:
        return True, r

    for st in stream_tags:
        r = _check_tag_dict(st)
        if r is not None:
            return True, r

    return False, None


def _chapters_indicate_episodic(chapters: List[Dict[str, Any]]) -> Tuple[bool, Optional[str]]:
    """
    Conservative heuristic:
      - If there are a small number of long chapters of similar duration, treat as episodic candidate.
      - Targets multi-episode-in-one-file cases while avoiding movies with many short chapters.
    """
    n = len(chapters)
    if n < 2:
        return False, None

    if n > 12:
        return False, None

    durs: List[float] = []
    for ch in chapters:
        if not isinstance(ch, dict):
            continue
        try:
            st = float(ch.get("start_time"))
            et = float(ch.get("end_time"))
        except Exception:
            continue
        dur = et - st
        if dur > 0:
            durs.append(dur)

    if len(durs) < 2:
        return False, None

    long = [d for d in durs if d >= 15 * 60]
    if len(long) < 2:
        return False, None

    long_sorted = sorted(long)
    mn = long_sorted[0]
    mx = long_sorted[-1]
    if mn <= 0:
        return False, None

    if (mx / mn) > 1.5:
        return False, None

    return True, f"chapters_long_similar:n={n},long={len(long)},min={mn:.1f},max={mx:.1f}"


def _duration_is_in_weak_episode_window(duration_raw: Optional[float]) -> Tuple[bool, Optional[str]]:
    """
    Weak single-file heuristic: typical TV episode duration window.
    """
    if duration_raw is None:
        return False, None
    if duration_raw < _EPISODIC_WEAK_MIN_SECONDS:
        return False, None
    if duration_raw > _EPISODIC_WEAK_MAX_SECONDS:
        return False, None
    return True, f"duration_weak_window:{duration_raw:.3f}s"


def _compute_episodic_cluster_members(duration_by_oid: Dict[str, float]) -> Dict[str, str]:
    """
    Returns mapping oid -> reason for oids that appear to be part of an "episodic cluster".

    Definition:
      - Consider only durations within [_EPISODIC_CLUSTER_MIN_SECONDS, _EPISODIC_CLUSTER_MAX_SECONDS]
      - Sort durations.
      - Any window of size >= _EPISODIC_CLUSTER_MIN_FILES where max <= min*(1+tol)
        marks all members in that window as cluster members.
    Deterministic.
    """
    items: List[Tuple[float, str]] = []
    for oid, dur in duration_by_oid.items():
        if dur is None:
            continue
        if dur < _EPISODIC_CLUSTER_MIN_SECONDS:
            continue
        if dur > _EPISODIC_CLUSTER_MAX_SECONDS:
            continue
        items.append((float(dur), oid))

    items.sort(key=lambda x: (x[0], x[1]))

    out: Dict[str, str] = {}
    n = len(items)
    tol = _EPISODIC_CLUSTER_REL_TOL

    j = 0
    for i in range(n):
        if j < i:
            j = i
        base = items[i][0]
        if base <= 0:
            continue

        max_allowed = base * (1.0 + tol)
        while j < n and items[j][0] <= max_allowed:
            j += 1

        window = items[i:j]
        if len(window) >= _EPISODIC_CLUSTER_MIN_FILES:
            dmin = window[0][0]
            dmax = window[-1][0]
            reason = f"duration_cluster:n={len(window)},rel_tol={tol:.3f},min={dmin:.3f},max={dmax:.3f}"
            for _, oid in window:
                out.setdefault(oid, reason)

    return out


def _fmt_eta(seconds: float) -> str:
    if seconds <= 0 or seconds != seconds:  # NaN guard
        return "?"
    s = int(seconds)
    h = s // 3600
    m = (s % 3600) // 60
    sec = s % 60
    if h > 0:
        return f"{h}h{m:02d}m{sec:02d}s"
    if m > 0:
        return f"{m}m{sec:02d}s"
    return f"{sec}s"


def _progress_line(
    *,
    i: int,
    total: int,
    current_path: Path,
    start_ts: float,
) -> str:
    elapsed = max(0.000001, time.time() - start_ts)
    rate = float(i) / elapsed if i > 0 else 0.0
    remaining = (float(total - i) / rate) if rate > 0.0 else float("nan")
    pct = (100.0 * float(i) / float(total)) if total > 0 else 0.0

    p = str(current_path)
    # Keep the line readable in Konsole; show the tail if it is long.
    max_len = 120
    if len(p) > max_len:
        p = "…" + p[-(max_len - 1) :]

    return (
        f"\rSCAN {i}/{total} ({pct:6.2f}%) "
        f"rate={rate:6.2f} files/s ETA={_fmt_eta(remaining)} "
        f"| {p}"
    )


def _emit_progress(msg: str) -> None:
    # stderr so stdout stays clean for piping/logging; always flush for "live" behavior.
    sys.stderr.write(msg)
    sys.stderr.flush()


def _make_doctor(
    *,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    toolchain_manifest_id: str,
    operator_scope: Dict[str, Any],
    input_artifact_ids: List[str],
    inputs: List[Dict[str, Any]],
    file_hash_to_evidence_object_ids: Dict[str, List[str]],
    file_hash_to_paths: Dict[str, List[str]],
    duration_bucket_to_evidence_object_ids: Dict[int, List[str]],
    duration_bucket_to_paths: Dict[int, List[str]],
    evidence_object_id_to_file_hash: Dict[str, str],
    ffprobe_available: bool,
    runtime_bucket_seconds: int,
    episodic_candidate_oids: List[str],
    episodic_candidate_reasons: Dict[str, str],
    episodic_candidate_paths: Dict[str, str],
) -> Callable[[Mapping[str, Any]], Mapping[str, Any]]:

    def doctor(_: Mapping[str, Any]) -> Mapping[str, Any]:
        findings: List[Dict[str, Any]] = []

        # Exact duplicates: authoritative by file_hash.
        dup_hashes = [h for h, ps in file_hash_to_paths.items() if len(ps) > 1]
        for h in sorted(dup_hashes):
            oids = sorted(set(file_hash_to_evidence_object_ids.get(h, [])))
            path_lines = "\n".join(f" - {p}" for p in sorted(file_hash_to_paths[h]))
            findings.append(
                {
                    "finding_code": "DUPLICATE_CONTENT",
                    "severity": "ACTIONABLE",
                    "stop_state": "BLOCKED_HUMAN",
                    "authoritative_refs": oids,
                    "recommended_action": "REVIEW_DUPLICATES",
                    "explanation": (
                        f"Same file_hash detected at multiple paths.\n"
                        f"file_hash: {h}\n"
                        f"paths:\n{path_lines}"
                    ),
                }
            )

        # Runtime candidates: authoritative-derived (ffprobe).
        if ffprobe_available:
            for bucket_sec, oids_any in duration_bucket_to_evidence_object_ids.items():
                oids = sorted(set(oids_any))
                if len(oids) <= 1:
                    continue

                hashes = {evidence_object_id_to_file_hash.get(oid) for oid in oids}
                hashes.discard(None)
                if len(hashes) <= 1:
                    continue

                path_lines = "\n".join(
                    f" - {p}" for p in sorted(duration_bucket_to_paths.get(bucket_sec, []))
                )
                findings.append(
                    {
                        "finding_code": "POSSIBLE_SAME_RUNTIME",
                        "severity": "WARNING",
                        "stop_state": "UNKNOWN_PENDING",
                        "authoritative_refs": oids,
                        "recommended_action": "RUN_IDENTITY_AND_QUALITY_PIPELINE",
                        "explanation": (
                            "Multiple distinct EvidenceObjects fall into the same ffprobe-derived runtime bucket.\n"
                            f"runtime_bucket_seconds: {bucket_sec} (bucket_size={runtime_bucket_seconds})\n"
                            f"paths:\n{path_lines}"
                        ),
                    }
                )

        # Episodic/TV candidate content: authoritative-derived.
        if episodic_candidate_oids:
            lines: List[str] = []
            for oid in sorted(set(episodic_candidate_oids)):
                reason = episodic_candidate_reasons.get(oid, "unknown_reason")
                p = episodic_candidate_paths.get(oid, "unknown_path")
                lines.append(f" - {oid} | {reason} | {p}")

            findings.append(
                {
                    "finding_code": "POSSIBLE_EPISODIC_CONTENT",
                    "severity": "WARNING",
                    "stop_state": "UNKNOWN",
                    "authoritative_refs": sorted(set(episodic_candidate_oids)),
                    "recommended_action": "RUN_IDENTITY_AND_QUALITY_PIPELINE",
                    "explanation": (
                        "One or more files appear to be episodic/TV-like based on ffprobe-derived metadata "
                        "(tags/chapters) and/or multi-file duration clustering (>=3 similar files) and/or a weak "
                        "episode-duration window. This is diagnostic only and does not assert identity.\n"
                        "evidence_object_id | reason | path:\n"
                        + "\n".join(lines)
                    ),
                }
            )

        # Baseline finding required by schema: findings must be non-empty.
        if not findings:
            findings.append(
                {
                    "finding_code": "NO_ISSUES_DETECTED",
                    "severity": "INFO",
                    "stop_state": "RESOLVED",
                    "authoritative_refs": [evidence_snapshot_id],
                    "explanation": "No diagnostic issues detected from authoritative-derived inputs for this scope.",
                }
            )

        report = {
            "schema_id": _DOCTOR_REPORT_SCHEMA_ID,
            "schema_version": "1.0",
            "doctor_report_id": "dr_placeholder",
            "evidence_snapshot_id": evidence_snapshot_id,
            "policy_snapshot_id": policy_snapshot_id,
            "toolchain_manifest_id": toolchain_manifest_id,
            "operator_scope": dict(operator_scope),
            "inputs": list(inputs),
            "findings": findings,
            "determinism": {
                "input_artifact_ids": sorted(input_artifact_ids),
                "model_hash": None,
                "advisory_retrieval_set_id": None,
            },
        }

        built = build_doctor_report(report)
        validate_doctor_report_dict(built)
        return built

    return doctor


def main(argv: List[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        prog="dev_diagnosis_test",
        description="Persist PolicySnapshot + EvidenceSnapshot + EvidenceObjects and run operator diagnostics.",
    )
    parser.add_argument(
        "media_root",
        type=str,
        help="Path to a folder containing movies, TV episodes, or mixed content.",
    )

    # Live progress controls (Konsole-friendly).
    parser.add_argument(
        "--progress",
        dest="progress",
        action="store_true",
        default=True,
        help="Enable live scan progress output to stderr (default: enabled).",
    )
    parser.add_argument(
        "--no-progress",
        dest="progress",
        action="store_false",
        help="Disable live scan progress output.",
    )
    parser.add_argument(
        "--progress-interval",
        type=float,
        default=0.5,
        help="Minimum seconds between progress updates (default: 0.5).",
    )
    parser.add_argument(
        "--progress-every",
        type=int,
        default=1,
        help="Emit progress at most every N files (default: 1).",
    )

    args = parser.parse_args(argv)

    media_root = Path(args.media_root).expanduser().resolve()
    if not media_root.exists() or not media_root.is_dir():
        raise SystemExit(f"media_root must be an existing directory: {media_root}")

    project_root = Path(__file__).resolve().parents[2]
    root_config_dir = project_root / "config"
    root_evidence_dir = project_root / "evidence_store"

    # 1) PolicySnapshot (idempotent)
    policy_rec = persist_policy_snapshot(
        root_config_dir=root_config_dir,
        schema_version="PolicySnapshotSchema:1",
        policy_obj={
            "policy_snapshot_version": "1.0",
            "expected_probes": [],
            "notes": f"dev_diagnosis_test: {media_root}",
        },
    )

    # 2) Extractor provenance (local filesystem scanner)
    extractor_config_bytes = b"dev_diagnosis_test:local_fs:v1"
    extractor = {
        "schema_version": "ExtractorProvenanceSchema:1",
        "extractor_name": "dev_diagnosis_test_local_fs",
        "extractor_binary_hash": "blake3:" + ("0" * 64),
        "extractor_binary_hash_method": "manifest_v1",
        "extractor_config_hash": "blake3:" + blake3_hash(extractor_config_bytes),
    }

    # 3) Enumerate files (deterministic order) and compute hashes
    scan_paths: List[Path] = list(_iter_media_files(media_root))
    if not scan_paths:
        raise SystemExit(f"No video files found under: {media_root}")

    total = len(scan_paths)
    start_ts = time.time()
    last_emit_ts = 0.0
    interval = max(0.0, float(args.progress_interval))
    every = max(1, int(args.progress_every))
    show_progress = bool(args.progress)

    files: List[Tuple[str, int]] = []
    paths: List[Path] = []
    by_hash: Dict[str, List[str]] = {}

    if show_progress:
        _emit_progress(f"Scanning {total} files under: {media_root}\n")

    for idx, p in enumerate(scan_paths, start=1):
        now = time.time()
        if show_progress and (idx == 1 or idx == total or (idx % every == 0 and (now - last_emit_ts) >= interval)):
            _emit_progress(_progress_line(i=idx, total=total, current_path=p, start_ts=start_ts))
            last_emit_ts = now

        file_hash = _blake3_file_streaming(p)
        size = p.stat().st_size
        files.append((file_hash, size))
        paths.append(p)
        by_hash.setdefault(file_hash, []).append(str(p))

    if show_progress:
        _emit_progress("\n")  # end the carriage-return line cleanly

    # 4) EvidenceSnapshot
    snap = persist_evidence_snapshot(
        root_evidence_dir=root_evidence_dir,
        policy_snapshot_id=policy_rec.policy_snapshot_id,
        extractors=[extractor],
        files=files,
    )

    # 5) EvidenceObjects
    evidence_object_ids: List[str] = []
    file_hash_to_evidence_object_ids: Dict[str, List[str]] = {}
    evidence_object_id_to_file_hash: Dict[str, str] = {}

    duration_bucket_to_evidence_object_ids: Dict[int, List[str]] = {}
    duration_bucket_to_paths: Dict[int, List[str]] = {}

    ffprobe_available = shutil.which("ffprobe") is not None
    ffprobe_durations: List[Tuple[str, float, int]] = []

    # For episodic detection derived from ffprobe:
    duration_by_oid: Dict[str, float] = {}
    per_oid_weak_duration_window: Dict[str, str] = {}
    per_oid_tags_reason: Dict[str, str] = {}
    per_oid_chapters_reason: Dict[str, str] = {}

    episodic_candidate_oids: List[str] = []
    episodic_candidate_reasons: Dict[str, str] = {}
    episodic_candidate_paths: Dict[str, str] = {}

    for (file_hash, size), p in zip(files, paths):
        ev = EvidenceObject.build(
            evidence_snapshot_id=snap["evidence_snapshot_id"],
            policy_snapshot_id=policy_rec.policy_snapshot_id,
            file_hash=file_hash,
            extractor_binary_hash=extractor["extractor_binary_hash"],
            extractor_config_hash=extractor["extractor_config_hash"],
            file_size=size,
        )

        persist_evidence_object_immutable(
            evidence_store_root=root_evidence_dir,
            obj=ev,
        )

        evidence_object_ids.append(ev.evidence_object_id)
        file_hash_to_evidence_object_ids.setdefault(file_hash, []).append(ev.evidence_object_id)
        evidence_object_id_to_file_hash[ev.evidence_object_id] = file_hash

        if ffprobe_available:
            probe = _ffprobe_probe(p)

            raw = probe.get("duration_raw")
            sec_round = probe.get("duration_rounded_seconds")
            if isinstance(raw, float) and isinstance(sec_round, int):
                ffprobe_durations.append((str(p), raw, sec_round))
                duration_by_oid[ev.evidence_object_id] = raw

                bucket = _bucket_seconds(raw, _RUNTIME_BUCKET_SECONDS)
                duration_bucket_to_evidence_object_ids.setdefault(bucket, []).append(ev.evidence_object_id)
                duration_bucket_to_paths.setdefault(bucket, []).append(str(p))

                d_ok, d_reason = _duration_is_in_weak_episode_window(raw)
                if d_ok and d_reason is not None:
                    per_oid_weak_duration_window[ev.evidence_object_id] = d_reason

            if bool(probe.get("ok")):
                format_tags = probe.get("format_tags") if isinstance(probe.get("format_tags"), dict) else {}
                stream_tags = probe.get("stream_tags") if isinstance(probe.get("stream_tags"), list) else []
                chapters = probe.get("chapters") if isinstance(probe.get("chapters"), list) else []

                t_ok, t_reason = _tags_indicate_episodic(format_tags, stream_tags)
                c_ok, c_reason = _chapters_indicate_episodic(chapters)

                if t_ok and t_reason is not None:
                    per_oid_tags_reason[ev.evidence_object_id] = t_reason
                if c_ok and c_reason is not None:
                    per_oid_chapters_reason[ev.evidence_object_id] = c_reason

    # Compute cluster-based episodic members across the whole scan.
    cluster_members = _compute_episodic_cluster_members(duration_by_oid)

    # Build deterministic oid->path mapping for explanation only.
    oid_to_path: Dict[str, str] = {}
    for (_, _), p, oid in zip(files, paths, evidence_object_ids):
        oid_to_path[oid] = str(p)

    # Final candidate selection (deterministic):
    # strong: tags OR chapters OR cluster(>=3 members)
    # weak:  weak duration window (single-file hint; helps BONES-style rips)
    all_oids_sorted = sorted(evidence_object_ids)
    for oid in all_oids_sorted:
        strong_reason: Optional[str] = None
        if oid in per_oid_tags_reason:
            strong_reason = per_oid_tags_reason[oid]
        elif oid in per_oid_chapters_reason:
            strong_reason = per_oid_chapters_reason[oid]
        elif oid in cluster_members:
            strong_reason = cluster_members[oid]

        if strong_reason is not None:
            episodic_candidate_oids.append(oid)
            episodic_candidate_reasons[oid] = strong_reason
            episodic_candidate_paths[oid] = oid_to_path.get(oid, "unknown_path")

    # Weak-only candidates (only add if not already strong).
    for oid in all_oids_sorted:
        if oid in episodic_candidate_reasons:
            continue
        if oid in per_oid_weak_duration_window:
            episodic_candidate_oids.append(oid)
            episodic_candidate_reasons[oid] = per_oid_weak_duration_window[oid]
            episodic_candidate_paths[oid] = oid_to_path.get(oid, "unknown_path")

    print("DEV_DIAGNOSIS_TEST_OK")
    print("media_root:", str(media_root))
    print("policy_snapshot_id:", policy_rec.policy_snapshot_id)
    print("evidence_snapshot_id:", snap["evidence_snapshot_id"])
    print("toolchain_manifest_id:", _TOOLCHAIN_MANIFEST_ID)
    print("num_files:", len(files))

    print("ffprobe_available:", bool(ffprobe_available))
    if ffprobe_available:
        print("ffprobe_durations (path | raw_seconds | rounded_seconds):")
        for path_s, raw_s, sec_s in sorted(ffprobe_durations, key=lambda x: x[0]):
            print(f" - {path_s} | {raw_s} | {sec_s}")

        print("episodic_candidates (evidence_object_id | reason | path):")
        for oid in sorted(set(episodic_candidate_oids)):
            print(
                f" - {oid} | {episodic_candidate_reasons.get(oid, 'unknown_reason')} | {episodic_candidate_paths.get(oid, 'unknown_path')}"
            )

    # 6) Operator doctor report
    operator_scope = {
        "schema_id": _OPERATOR_SCOPE_SCHEMA_ID,
        "schema_version": "1.0",
        "identity_scope_ids": ["identity_scope_dev_diagnosis_test"],
        "allowed_issue_types": ["DUPLICATE", "QUALITY_DIVERGENCE"],
    }

    inputs = [
        {"artifact_id": snap["evidence_snapshot_id"], "schema_key": "evidence_snapshot", "authoritative": True},
        {"artifact_id": policy_rec.policy_snapshot_id, "schema_key": "policy_snapshot", "authoritative": True},
    ]
    for oid in sorted(evidence_object_ids):
        inputs.append({"artifact_id": oid, "schema_key": "evidence_object", "authoritative": True})

    doctor = _make_doctor(
        evidence_snapshot_id=snap["evidence_snapshot_id"],
        policy_snapshot_id=policy_rec.policy_snapshot_id,
        toolchain_manifest_id=_TOOLCHAIN_MANIFEST_ID,
        operator_scope=operator_scope,
        input_artifact_ids=[i["artifact_id"] for i in inputs],
        inputs=inputs,
        file_hash_to_evidence_object_ids=file_hash_to_evidence_object_ids,
        file_hash_to_paths=by_hash,
        duration_bucket_to_evidence_object_ids=duration_bucket_to_evidence_object_ids,
        duration_bucket_to_paths=duration_bucket_to_paths,
        evidence_object_id_to_file_hash=evidence_object_id_to_file_hash,
        ffprobe_available=ffprobe_available,
        runtime_bucket_seconds=_RUNTIME_BUCKET_SECONDS,
        episodic_candidate_oids=sorted(set(episodic_candidate_oids)),
        episodic_candidate_reasons=dict(episodic_candidate_reasons),
        episodic_candidate_paths=dict(episodic_candidate_paths),
    )

    report = run_operator(operator_scope=operator_scope, doctor=doctor)
    validate_doctor_report_dict(dict(report))

    report_path = persist_doctor_report(
        evidence_store_root=root_evidence_dir,
        report=report,
    )

    print("doctor_report_id:", report["doctor_report_id"])
    print("doctor_report_path:", str(report_path))
    print("doctor_findings:", len(report["findings"]))

    loaded = json.loads(report_path.read_text(encoding="utf-8"))
    validate_doctor_report_dict(loaded)

    # Deterministic expected finding codes derived from authoritative-derived facts
    expected: List[str] = []

    has_dupes = any(len(ps) > 1 for ps in by_hash.values())
    if has_dupes:
        expected.append("DUPLICATE_CONTENT")

    has_runtime_candidates = False
    if ffprobe_available:
        for bucket_sec, oids_any in duration_bucket_to_evidence_object_ids.items():
            oids = sorted(set(oids_any))
            if len(oids) <= 1:
                continue
            hashes = {evidence_object_id_to_file_hash.get(oid) for oid in oids}
            hashes.discard(None)
            if len(hashes) > 1:
                has_runtime_candidates = True
                break
    if has_runtime_candidates:
        expected.append("POSSIBLE_SAME_RUNTIME")

    if len(set(episodic_candidate_oids)) > 0:
        expected.append("POSSIBLE_EPISODIC_CONTENT")

    if not expected:
        expected.append("NO_ISSUES_DETECTED")

    codes = sorted(f["finding_code"] for f in loaded["findings"])
    assert codes == sorted(expected), (codes, expected)

    print("doctor_findings_verified:", ",".join(codes))


if __name__ == "__main__":
    main()
PY
```

## Block 140, line 17724

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONUNBUFFERED=1 PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.dev_diagnosis_test \
  "/run/media/deck/20_TB/diagnosis_test" \
  2>&1 | tee "/tmp/aletheia_diagnosis_test.log"
```

## Block 141, line 17732

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONUNBUFFERED=1 PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.dev_diagnosis_test \
  "/run/media/deck/20_TB/media_library" \
  2>&1 | tee "/tmp/aletheia_media_library.log"
```

## Block 142, line 17741

```bash
... dev_diagnosis_test "/run/media/deck/20_TB/media_library" --progress-every 10 --progress-interval 0.5 ...
```

