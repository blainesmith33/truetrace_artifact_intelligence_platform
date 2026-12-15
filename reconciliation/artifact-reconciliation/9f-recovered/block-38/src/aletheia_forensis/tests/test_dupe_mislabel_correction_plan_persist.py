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
