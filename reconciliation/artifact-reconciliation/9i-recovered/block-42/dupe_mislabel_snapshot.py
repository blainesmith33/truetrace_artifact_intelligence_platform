from __future__ import annotations

import argparse
import json
from pathlib import Path
from itertools import combinations
from typing import Dict, List

from aletheia_forensis.dupe_mislabel.duplicate_object import (
    build_duplicate_object,
    TIER_1,
)
from aletheia_forensis.dupe_mislabel.duplicate_cluster import (
    build_duplicate_clusters,
    ClusterBuildPolicy,
)
from aletheia_forensis.dupe_mislabel.correction_plan import (
    build_correction_plan,
    PlanItemInput,
    ACTION_MARK_REDUNDANT,
)
from aletheia_forensis.operator.validate import validate_doctor_report_dict


def _load_json(path: Path) -> Dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _iter_evidence_objects(repo_root: Path) -> List[Dict]:
    root = repo_root / "evidence_store" / "objects" / "blake3"
    objs: List[Dict] = []
    for p in root.rglob("*.json"):
        try:
            obj = _

## User

PLEASE GIVE ME ALL NEW OR EDITED FILES WITH COMMANDS PLEASE

## Assistant

Got it.  
**No explanations. No commentary. Only commands + full files.**

---

## 1️⃣ CREATE NEW RUNNER FILE

### Command
```bash
cat > src/aletheia_forensis/runners/dupe_mislabel_snapshot.py <<'PY'
from __future__ import annotations

import argparse
import json
from pathlib import Path
from itertools import combinations
from typing import Dict, List

from aletheia_forensis.dupe_mislabel.duplicate_object import (
    build_duplicate_object,
    TIER_1,
)
from aletheia_forensis.dupe_mislabel.duplicate_cluster import (
    build_duplicate_clusters,
    ClusterBuildPolicy,
)
from aletheia_forensis.dupe_mislabel.correction_plan import (
    build_correction_plan,
    PlanItemInput,
    ACTION_MARK_REDUNDANT,
)


def _load_json(p: Path) -> Dict:
    return json.loads(p.read_text(encoding="utf-8"))


def _iter_evidence_objects(repo_root: Path) -> List[Dict]:
    root = repo_root / "evidence_store" / "objects" / "blake3"
    out: List[Dict] = []
    for p in root.rglob("*.json"):
        try:
            obj = _load_json(p)
        except Exception:
            continue
        if isinstance(obj, dict) and obj.get("object_type") == "EvidenceObject":
            out.append(obj)
    return out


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

    evs = _iter_evidence_objects(repo_root)

    by_hash: Dict[str, List[Dict]] = {}
    for ev in evs:
        h = ev.get("file_hash")
        if isinstance(h, str):
            by_hash.setdefault(h, []).append(ev)

    duplicate_objects: List[Dict] = []

    for file_hash, objs in by_hash.items():
        if len(objs) < 2:
            continue

        for a, b in combinations(sorted(objs, key=lambda x: x["evidence_object_id"]), 2):
            dup = build_duplicate_object(
                policy_snapshot_id=args.policy_snapshot_id,
                evidence_snapshot_id=args.evidence_snapshot_id,
                toolchain_manifest_id=args.toolchain_manifest_id,
                file_a_id=a["evidence_object_id"],
                file_b_id=b["evidence_object_id"],
                tier=TIER_1,
                file_hash_a=file_hash,
                file_hash_b=file_hash,
                evidence_ids=[args.evidence_snapshot_id],
            )
            duplicate_objects.append(dup)

    clusters = build_duplicate_clusters(
        policy_snapshot_id=args.policy_snapshot_id,
        evidence_snapshot_id=args.evidence_snapshot_id,
        toolchain_manifest_id=args.toolchain_manifest_id,
        duplicate_objects=duplicate_objects,
        policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
    )

    plan_items: List[PlanItemInput] = []

    for c in clusters:
        files = c.get("files", [])
        if len(files) <= 1:
            continue

        canonical = files[0]
        for redundant in files[1:]:
            plan_items.append(
                PlanItemInput(
                    action_type=ACTION_MARK_REDUNDANT,
                    target_file_id=redundant,
                    duplicate_object_ids=c.get("duplicate_object_ids", []),
                    evidence_ids=[args.evidence_snapshot_id],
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

    print(json.dumps(plan, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
PY
