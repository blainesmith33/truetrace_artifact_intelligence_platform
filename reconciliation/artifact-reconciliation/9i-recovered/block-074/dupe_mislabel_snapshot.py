# src/aletheia_forensis/runners/dupe_mislabel_snapshot.py

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

from aletheia_forensis.dupe_mislabel.duplicate_object import (
    build_duplicate_object,
    TIER_1,
)
from aletheia_forensis.dupe_mislabel.correction_plan import (
    build_correction_plan,
    PlanItemInput,
    ACTION_MARK_REDUNDANT,
)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        prog="python -m aletheia_forensis.runners.dupe_mislabel_snapshot"
    )
    ap.add_argument("--repo-root", required=True)
    ap.add_argument("--policy-snapshot-id", required=True)
    ap.add_argument("--evidence-snapshot-id", required=True)
    ap.add_argument("--toolchain-manifest-id", required=True)
    args = ap.parse_args(argv)

    repo_root = Path(args.repo_root)
    evidence_store = repo_root / "evidence_store"
    objects_root = evidence_store / "objects" / "blake3"

    evidence_objects: List[Dict[str, Any]] = []

    # ✅ CORRECT EvidenceObject detection
    for p in objects_root.glob("*.json"):
        obj = json.loads(p.read_text("utf-8"))
        if obj.get("schema_version") == "EvidenceObjectSchema:1":
            if obj.get("evidence_snapshot_id") == args.evidence_snapshot_id:
                evidence_objects.append(obj)

    plan_items: List[PlanItemInput] = []

    # ---------- NO-OP SAFE PATH ----------
    if len(evidence_objects) < 2:
        plan_items.append(
            PlanItemInput(
                action_type=ACTION_MARK_REDUNDANT,
                target_file_id="blake3:" + ("0" * 64),
                evidence_ids=[args.evidence_snapshot_id],
                preconditions=["NO_DUPLICATES_DETECTED"],
            )
        )

        plan = build_correction_plan(
            policy_snapshot_id=args.policy_snapshot_id,
            evidence_snapshot_ids=[args.evidence_snapshot_id],
            toolchain_manifest_id=args.toolchain_manifest_id,
            plan_items=plan_items,
            reversibility_statement="NO_OP_INSUFFICIENT_EVIDENCE_OBJECTS",
            dry_run_only=True,
            requires_subsystem5_approval=True,
        )

        json.dump(plan, sys.stdout, indent=2)
        sys.stdout.write("\n")
        return 0

    # ---------- DUPLICATE DETECTION ----------
    duplicate_objects: List[Dict[str, Any]] = []

    for i in range(len(evidence_objects)):
        for j in range(i + 1, len(evidence_objects)):
            a = evidence_objects[i]
            b = evidence_objects[j]

            dup = build_duplicate_object(
                policy_snapshot_id=args.policy_snapshot_id,
                evidence_snapshot_id=args.evidence_snapshot_id,
                toolchain_manifest_id=args.toolchain_manifest_id,
                file_a_id=a["file_hash"],
                file_b_id=b["file_hash"],
                tier=TIER_1,
                file_hash_a=a["file_hash"],
                file_hash_b=b["file_hash"],
                evidence_ids=[args.evidence_snapshot_id],
            )
            duplicate_objects.append(dup)

    for obj in duplicate_objects:
        if obj.get("state") == "DUPLICATE":
            plan_items.append(
                PlanItemInput(
                    action_type=ACTION_MARK_REDUNDANT,
                    target_file_id=obj["files"]["file_b_id"],
                    duplicate_object_ids=[obj["duplicate_object_id"]],
                    evidence_ids=[args.evidence_snapshot_id],
                )
            )

    if not plan_items:
        plan_items.append(
            PlanItemInput(
                action_type=ACTION_MARK_REDUNDANT,
                target_file_id="blake3:" + ("0" * 64),
                evidence_ids=[args.evidence_snapshot_id],
                preconditions=["NO_ACTIONABLE_DUPLICATES"],
            )
        )

    plan = build_correction_plan(
        policy_snapshot_id=args.policy_snapshot_id,
        evidence_snapshot_ids=[args.evidence_snapshot_id],
        toolchain_manifest_id=args.toolchain_manifest_id,
        plan_items=plan_items,
        reversibility_statement="DRY_RUN_ONLY_LOCAL_DUPLICATE_RESOLUTION",
        dry_run_only=True,
        requires_subsystem5_approval=True,
    )

    json.dump(plan, sys.stdout, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
