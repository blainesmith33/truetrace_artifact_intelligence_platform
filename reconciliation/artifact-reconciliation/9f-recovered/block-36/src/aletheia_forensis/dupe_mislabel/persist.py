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
