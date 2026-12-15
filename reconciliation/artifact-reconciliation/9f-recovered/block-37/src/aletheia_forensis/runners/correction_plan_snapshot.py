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
