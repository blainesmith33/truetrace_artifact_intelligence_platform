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
