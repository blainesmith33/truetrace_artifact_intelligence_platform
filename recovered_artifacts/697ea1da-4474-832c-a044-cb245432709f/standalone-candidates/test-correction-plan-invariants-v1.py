# Historical test artifact — src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan_invariants.py

Conversation: 4c (697ea1da-4474-832c-a044-cb245432709f)
Raw JSON message ID: 2b8417f1-d9e4-4098-89fa-0a7f9d01000d
Payload ordinal: 8
Original path: src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan_invariants.py

Historical test candidate; not executed in the current canonical repository.

from aletheia_forensis.dupe_mislabel.correction_plan import (
    build_correction_plan,
    PlanItemInput,
    ACTION_PROPOSE_MOVE,
    ACTION_MARK_REDUNDANT,
)
from aletheia_forensis.dupe_mislabel.ids import blake3_id_from_obj


_HEX = "0123456789abcdef"


def _fake_id(seed: str) -> str:
    idx = sum(ord(c) for c in seed) % 16
    ch = _HEX[idx]
    return "blake3:" + (ch * 64)


def test_plan_item_ids_deterministic_and_sorted():
    policy_snapshot_id = _fake_id("policy")
    toolchain_manifest_id = _fake_id("toolchain")
    e1 = _fake_id("e1")
    e2 = _fake_id("e2")

    items = [
        PlanItemInput(
            action_type=ACTION_MARK_REDUNDANT,
            target_file_id=_fake_id("b"),
            evidence_ids=[e2, e1],  # intentionally unsorted
        ),
        PlanItemInput(
            action_type=ACTION_PROPOSE_MOVE,
            target_file_id=_fake_id("a"),
            proposed_path="movies/whatever.mkv",
            evidence_ids=[e1],
        ),
    ]

    plan = build_correction_plan(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_ids=[e2, e1],  # intentionally unsorted
        toolchain_manifest_id=toolchain_manifest_id,
        plan_items=items,
        reversibility_statement="DRY_RUN_ONLY_REVERSIBLE",
        dry_run_only=True,
        requires_subsystem5_approval=True,
    )

    plan_items = plan["plan_items"]
    ids = [pi["item_id"] for pi in plan_items]
    assert ids == sorted(ids)

    for pi in plan_items:
        core = dict(pi)
        core.pop("item_id", None)
        assert blake3_id_from_obj(core) == pi["item_id"]
