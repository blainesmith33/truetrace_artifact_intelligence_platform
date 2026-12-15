# src/aletheia_forensis/runners/correction_plan_snapshot.py

from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, Any

from aletheia_forensis.dupe_mislabel.validate import validate_artifact


def _plans_root(evidence_store_root: Path) -> Path:
    return evidence_store_root / "plans" / "correction_plans" / "blake3"


def _write_json_atomic(path: Path, obj: Dict[str, Any]) -> None:
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(obj, indent=2, sort_keys=True), encoding="utf-8")
    tmp.replace(path)


def persist_correction_plan_snapshot(
    *,
    evidence_store_root: Path,
    correction_plan: Dict[str, Any],
) -> Path:
    validate_artifact(correction_plan)

    plan_id = correction_plan["plan_id"]
    out_dir = _plans_root(evidence_store_root)
    out_dir.mkdir(parents=True, exist_ok=True)

    out_path = out_dir / f"{plan_id.replace(':', '_')}.json"
    _write_json_atomic(out_path, correction_plan)
    return out_path


def load_correction_plan_snapshot(
    *,
    evidence_store_root: Path,
    plan_id: str,
) -> Dict[str, Any]:
    path = _plans_root(evidence_store_root) / f"{plan_id.replace(':', '_')}.json"
    if not path.exists():
        raise FileNotFoundError(f"CorrectionPlan not found: {path}")

    obj = json.loads(path.read_text("utf-8"))
    validate_artifact(obj)
    return obj
