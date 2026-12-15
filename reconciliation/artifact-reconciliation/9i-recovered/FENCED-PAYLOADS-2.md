# Historical matched fences (not current instructions)

## Block 90, line 8595

```bash
ls -1 evidence_store/snapshots/blake3
```

## Block 91, line 8601

```
blake3_477853680ca78942677f1a439ab7d3c0f644e979f0c49380e962f28b545724fa.json
```

## Block 92, line 8607

```
blake3:477853680ca78942677f1a439ab7d3c0f644e979f0c49380e962f28b545724fa
```

## Block 93, line 8615

```bash
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:477853680ca78942677f1a439ab7d3c0f644e979f0c49380e962f28b545724fa \
  --evidence-snapshot-id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe
```

## Block 94, line 8636

```
No duplicate EvidenceObjects detected.
```

## Block 95, line 8675

```
bash: REAL_POLICY_ID: No such file or directory
```

## Block 96, line 8687

```
blake3_477853680ca78942677f1a439ab7d3c0f644e979f0c49380e962f28b545724fa.json
blake3_3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954.json
```

## Block 97, line 8695

```
blake3:477853680ca78942677f1a439ab7d3c0f644e979f0c49380e962f28b545724fa
```

## Block 98, line 8700

```
blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954
```

## Block 99, line 8708

```bash
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:477853680ca78942677f1a439ab7d3c0f644e979f0c49380e962f28b545724fa \
  --evidence-snapshot-id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe
```

## Block 100, line 8726

```
No duplicate EvidenceObjects detected.
```

## Block 101, line 8759

```json
"schema_version": "EvidenceObjectSchema:1"
```

## Block 102, line 8765

```json
"object_type": "EvidenceObject"
```

## Block 103, line 8773

```python
obj.get("schema_version") == "EvidenceObjectSchema:1"
```

## Block 104, line 8794

```bash
cat > src/aletheia_forensis/runners/dupe_mislabel_snapshot.py <<'PY'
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
    objects_root = repo_root / "evidence_store" / "objects" / "blake3"

    evidence_objects: List[Dict[str, Any]] = []

    for p in objects_root.glob("*.json"):
        obj = json.loads(p.read_text("utf-8"))
        if (
            obj.get("object_type") == "EvidenceObject"
            and obj.get("evidence_snapshot_id") == args.evidence_snapshot_id
        ):
            evidence_objects.append(obj)

    if len(evidence_objects) < 2:
        raise SystemExit(
            f"ERROR: evidence_snapshot_id {args.evidence_snapshot_id} "
            f"has {len(evidence_objects)} EvidenceObjects. "
            f"At least 2 are required."
        )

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

    plan_items: List[PlanItemInput] = []

    for dup in duplicate_objects:
        if dup.get("state") != "DUPLICATE":
            continue

        files = dup["files"]
        redundant = files["file_b_id"]

        plan_items.append(
            PlanItemInput(
                action_type=ACTION_MARK_REDUNDANT,
                target_file_id=redundant,
                duplicate_object_ids=[dup["duplicate_object_id"]],
                evidence_ids=[args.evidence_snapshot_id],
            )
        )

    if not plan_items:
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
        reversibility_statement="DRY_RUN_ONLY_LOCAL_DUPLICATE_RESOLUTION",
        dry_run_only=True,
        requires_subsystem5_approval=True,
    )

    json.dump(plan, sys.stdout, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
PY
```

## Block 105, line 8919

```bash
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:477853680ca78942677f1a439ab7d3c0f644e979f0c49380e962f28b545724fa \
  --evidence-snapshot-id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe
```

## Block 106, line 8971

```
evidence_store/objects/blake3/*.json
```

## Block 107, line 8977

```
evidence_store/objects/blake3/ab/blake3_abcd....json
```

## Block 108, line 8985

```python
for p in objects_root.glob("*.json"):
```

## Block 109, line 8997

```python
objects_root.rglob("*.json")
```

## Block 110, line 9009

```bash
cat > src/aletheia_forensis/runners/dupe_mislabel_snapshot.py <<'PY'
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
    objects_root = repo_root / "evidence_store" / "objects" / "blake3"

    evidence_objects: List[Dict[str, Any]] = []

    for p in objects_root.rglob("*.json"):
        obj = json.loads(p.read_text("utf-8"))
        if (
            obj.get("object_type") == "EvidenceObject"
            and obj.get("evidence_snapshot_id") == args.evidence_snapshot_id
        ):
            evidence_objects.append(obj)

    if len(evidence_objects) < 2:
        raise SystemExit(
            f"ERROR: evidence_snapshot_id {args.evidence_snapshot_id} "
            f"has {len(evidence_objects)} EvidenceObjects. "
            f"At least 2 are required."
        )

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

    plan_items: List[PlanItemInput] = []

    for dup in duplicate_objects:
        if dup.get("state") != "DUPLICATE":
            continue

        files = dup["files"]
        redundant = files["file_b_id"]

        plan_items.append(
            PlanItemInput(
                action_type=ACTION_MARK_REDUNDANT,
                target_file_id=redundant,
                duplicate_object_ids=[dup["duplicate_object_id"]],
                evidence_ids=[args.evidence_snapshot_id],
            )
        )

    if not plan_items:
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
        reversibility_statement="DRY_RUN_ONLY_LOCAL_DUPLICATE_RESOLUTION",
        dry_run_only=True,
        requires_subsystem5_approval=True,
    )

    json.dump(plan, sys.stdout, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
PY
```

## Block 111, line 9134

```bash
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:477853680ca78942677f1a439ab7d3c0f644e979f0c49380e962f28b545724fa \
  --evidence-snapshot-id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe
```

## Block 112, line 9220

```bash
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:477853680ca78942677f1a439ab7d3c0f644e979f0c49380e962f28b545724fa \
  --evidence-snapshot-id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe \
| PYTHONPATH=src .venv/bin/python - <<'PY'
import json, sys
from pathlib import Path
from aletheia_forensis.runners.correction_plan_snapshot import persist_correction_plan_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
evidence_store_root = repo_root / "evidence_store"

plan = json.load(sys.stdin)

out = persist_correction_plan_snapshot(
    evidence_store_root=evidence_store_root,
    correction_plan=plan,
)

print(out)
PY
```

## Block 113, line 9250

```
evidence_store/plans/correction_plans/blake3/blake3_<hash>.json
```

## Block 114, line 9319

```bash
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:477853680ca78942677f1a439ab7d3c0f644e979f0c49380e962f28b545724fa \
  --evidence-snapshot-id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe \
  > /tmp/correction_plan.json
```

## Block 115, line 9331

```bash
jq . /tmp/correction_plan.json
```

## Block 116, line 9339

```bash
PYTHONPATH=src .venv/bin/python - <<'PY'
import json
from pathlib import Path
from aletheia_forensis.runners.correction_plan_snapshot import persist_correction_plan_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
evidence_store_root = repo_root / "evidence_store"

plan = json.loads(Path("/tmp/correction_plan.json").read_text())

out = persist_correction_plan_snapshot(
    evidence_store_root=evidence_store_root,
    correction_plan=plan,
)

print("CORRECTION_PLAN_SNAPSHOT_PATH:", out)
PY
```

## Block 117, line 9365

```
CORRECTION_PLAN_SNAPSHOT_PATH: evidence_store/plans/correction_plans/blake3/blake3_<hash>.json
```

## Block 118, line 9429

```bash
PYTHONPATH=src .venv/bin/python - <<'PY'
import json
from pathlib import Path
from aletheia_forensis.runners.correction_plan_snapshot import (
    persist_correction_plan_snapshot
)

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
evidence_store_root = repo_root / "evidence_store"

plan = json.loads(Path("/tmp/correction_plan.json").read_text())

out = persist_correction_plan_snapshot(
    evidence_store_root=evidence_store_root,
    correction_plan=plan,
)

print("CORRECTION_PLAN_SNAPSHOT_PATH:", out)
PY
```

## Block 119, line 9453

```
CORRECTION_PLAN_SNAPSHOT_PATH: evidence_store/snapshots/blake3/blake3_<hash>.json
```

## Block 120, line 9459

```bash
ls -1 evidence_store/snapshots/blake3 | tail -n 5
```

## Block 121, line 9500

```
evidence_store/plans/correction_plans/blake3/
blake3_5582c4a8f020d5473474bbb7c0064c16f440589667f1ec5729d828b7e9d41c80.json
```

## Block 122, line 9564

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.evidence_snapshot \
  --media-root "/run/media/deck/20 TB/diagnosis_test" \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe
```

## Block 123, line 9582

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python - <<'PY'
import json
from pathlib import Path

snap = "<NEW_EVIDENCE_SNAPSHOT_ID>"
root = Path("evidence_store/objects/blake3")

count = 0
for p in root.glob("*.json"):
    obj = json.loads(p.read_text())
    if obj.get("schema_version") == "EvidenceObjectSchema:1" and obj.get("evidence_snapshot_id") == snap:
        count += 1

print("EVIDENCE OBJECT COUNT:", count)
PY
```

## Block 124, line 9603

```
EVIDENCE OBJECT COUNT: 2+
```

## Block 125, line 9615

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:477853680ca78942677f1a439ab7d3c0f644e979f0c49380e962f28b545724fa \
  --evidence-snapshot-id <NEW_EVIDENCE_SNAPSHOT_ID> \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe \
  > /tmp/correction_plan.json
```

## Block 126, line 9630

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python - <<'PY'
import json
from pathlib import Path
from aletheia_forensis.runners.correction_plan_snapshot import persist_correction_plan_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
evidence_store_root = repo_root / "evidence_store"

plan = json.loads(Path("/tmp/correction_plan.json").read_text())

out = persist_correction_plan_snapshot(
    evidence_store_root=evidence_store_root,
    correction_plan=plan,
)

print("CORRECTION_PLAN_SNAPSHOT_PATH:", out)
PY
```

## Block 127, line 9684

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.evidence_snapshot \
  --media-root "/run/media/deck/20 TB/diagnosis_test" \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe
```

## Block 128, line 9696

```bash
--media-root /run/media/deck/20\ TB/diagnosis_test
```

## Block 129, line 9704

```bash
ls "/run/media/deck/20 TB/diagnosis_test"
```

## Block 130, line 9736

```
aletheia_forensis.runners.evidence_snapshot
```

## Block 131, line 9749

```
aletheia_forensis.runners.quality_snapshot
```

## Block 132, line 9759

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.quality_snapshot \
  "/run/media/deck/20 TB/diagnosis_test"
```

## Block 133, line 9774

```
evidence_snapshot_id: blake3:...
```

## Block 134, line 9801

```
blake3:XXXXXXXX…
```

## Block 135, line 9847

```
aletheia_forensis.runners.evidence_snapshot
```

## Block 136, line 9857

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.evidence_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe \
  "/run/media/deck/20 TB/diagnosis_test"
```

## Block 137, line 9874

```
evidence_snapshot_id: blake3:XXXXXXXXXXXXXXXX...
```

## Block 138, line 9886

```bash
python -m aletheia_forensis.runners.quality_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id <REAL_POLICY_ID> \
  --evidence-snapshot-id <EVIDENCE_SNAPSHOT_ID> \
  "/run/media/deck/20 TB/diagnosis_test"
```

## Block 139, line 9901

```
blake3:…
```

## Block 140, line 9945

```
/run/media/deck/20 TB/diagnosis_test
```

## Block 141, line 9951

```bash
aletheia_forensis.dev_diagnosis_test
```

## Block 142, line 9963

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.dev_diagnosis_test \
  "/run/media/deck/20 TB/diagnosis_test"
```

## Block 143, line 9982

```
evidence_snapshot_id: blake3:...
```

## Block 144, line 10033

```
toolchain_manifest_id: toolchain_dev_diagnosis_test_v1
```

## Block 145, line 10043

```
blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe
```

## Block 146, line 10055

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1 \
  --evidence-snapshot-id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe
```

## Block 147, line 10073

```bash
PYTHONPATH=src .venv/bin/python - <<'PY'
import json, sys
from pathlib import Path
from aletheia_forensis.runners.correction_plan_snapshot import persist_correction_plan_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
evidence_store_root = repo_root / "evidence_store"

plan = json.load(sys.stdin)

out = persist_correction_plan_snapshot(
    evidence_store_root=evidence_store_root,
    correction_plan=plan,
)

print(out)
PY
```

## Block 148, line 10162

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1 \
  --evidence-snapshot-id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe \
| PYTHONPATH=src .venv/bin/python - <<'PY'
import json, sys
from pathlib import Path
from aletheia_forensis.runners.correction_plan_snapshot import persist_correction_plan_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
evidence_store_root = repo_root / "evidence_store"

plan = json.load(sys.stdin)

out = persist_correction_plan_snapshot(
    evidence_store_root=evidence_store_root,
    correction_plan=plan,
)

print("CORRECTION_PLAN_SNAPSHOT_PATH:", out)
PY
```

## Block 149, line 10191

```
evidence_store/plans/correction_plans/blake3/blake3_<hash>.json
```

## Block 150, line 10203

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1 \
  --evidence-snapshot-id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe \
> /tmp/correction_plan.json
```

## Block 151, line 10216

```bash
PYTHONPATH=src .venv/bin/python - <<'PY'
import json
from pathlib import Path
from aletheia_forensis.runners.correction_plan_snapshot import persist_correction_plan_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
evidence_store_root = repo_root / "evidence_store"

plan = json.loads(Path("/tmp/correction_plan.json").read_text())

out = persist_correction_plan_snapshot(
    evidence_store_root=evidence_store_root,
    correction_plan=plan,
)

print("CORRECTION_PLAN_SNAPSHOT_PATH:", out)
PY
```

## Block 152, line 10332

```
/tmp/correction_plan.json
```

## Block 153, line 10343

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python - <<'PY'
import json
from pathlib import Path
from aletheia_forensis.runners.correction_plan_snapshot import persist_correction_plan_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
evidence_store_root = repo_root / "evidence_store"

plan_path = Path("/tmp/correction_plan.json")
assert plan_path.exists(), "missing /tmp/correction_plan.json"

plan = json.loads(plan_path.read_text())

out = persist_correction_plan_snapshot(
    evidence_store_root=evidence_store_root,
    correction_plan=plan,
)

print("CORRECTION_PLAN_SNAPSHOT_PATH:", out)
PY
```

## Block 154, line 10371

```
CORRECTION_PLAN_SNAPSHOT_PATH:
.../evidence_store/plans/correction_plans/blake3/blake3_<hash>.json
```

## Block 155, line 10441

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.quality_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1 \
  --evidence-snapshot-id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 \
  "/run/media/deck/20 TB/diagnosis_test"
```

## Block 156, line 10457

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1 \
  --evidence-snapshot-id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe \
  > /tmp/correction_plan_real.json
```

## Block 157, line 10472

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python - <<'PY'
import json
from pathlib import Path
from aletheia_forensis.runners.correction_plan_snapshot import persist_correction_plan_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
evidence_store_root = repo_root / "evidence_store"

plan = json.loads(Path("/tmp/correction_plan_real.json").read_text())

out = persist_correction_plan_snapshot(
    evidence_store_root=evidence_store_root,
    correction_plan=plan,
)

print(out)
PY
```

## Block 158, line 10538

```bash
jq '.plan_items | length' \
  evidence_store/plans/correction_plans/blake3/blake3_c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5.json
```

## Block 159, line 10549

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --plan-id blake3:c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5
```

## Block 160, line 10567

```bash
ls -lt evidence_store/reports/correction_dry_run | head
```

## Block 161, line 10655

```bash
cat > src/aletheia_forensis/runners/correction_dry_run.py <<'PY'
# src/aletheia_forensis/runners/correction_dry_run.py

from __future__ import annotations

import argparse
import json
from pathlib import Path

from aletheia_forensis.runners.correction_plan_snapshot import (
    load_correction_plan_snapshot,
)
from aletheia_forensis.safety.from_correction_plan import (
    build_dry_run_report,
)
from aletheia_forensis.safety.validate import validate_dry_run_report
from aletheia_forensis.util.json_io import write_json_atomic


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        prog="python -m aletheia_forensis.runners.correction_dry_run"
    )
    ap.add_argument("--repo-root", required=True)
    ap.add_argument("--plan-id", required=True)
    args = ap.parse_args(argv)

    repo_root = Path(args.repo_root)
    evidence_store = repo_root / "evidence_store"

    # ─────────────────────────────────────────────
    # Load plan
    # ─────────────────────────────────────────────
    plan = load_correction_plan_snapshot(
        evidence_store_root=evidence_store,
        plan_id=args.plan_id,
    )

    # ─────────────────────────────────────────────
    # Build dry-run report (NO IO side-effects)
    # ─────────────────────────────────────────────
    report = build_dry_run_report(
        correction_plan=plan,
        evidence_store_root=evidence_store,
    )

    validate_dry_run_report(report)

    # ─────────────────────────────────────────────
    # Persist report
    # ─────────────────────────────────────────────
    out_dir = evidence_store / "reports" / "correction_dry_run"
    out_dir.mkdir(parents=True, exist_ok=True)

    report_id = report["dry_run_report_id"]
    out_path = out_dir / f"{report_id}.json"

    write_json_atomic(out_path, report)

    print(str(out_path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
PY
```

## Block 162, line 10736

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --plan-id blake3:c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5
```

## Block 163, line 10746

```
/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/correction_dry_run/dr_xxxxx.json
```

## Block 164, line 10754

```bash
ls -lt evidence_store/reports/correction_dry_run | head
jq . evidence_store/reports/correction_dry_run/*.json
```

## Block 165, line 10836

```bash
cat > src/aletheia_forensis/runners/correction_plan_snapshot.py <<'PY'
# src/aletheia_forensis/runners/correction_plan_snapshot.py

from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, Any

from aletheia_forensis.util.json_io import write_json_atomic
from aletheia_forensis.dupe_mislabel.validate import validate_artifact


def _plans_root(evidence_store_root: Path) -> Path:
    return evidence_store_root / "plans" / "correction_plans" / "blake3"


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
    write_json_atomic(out_path, correction_plan)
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
PY
```

## Block 166, line 10891

```python
from aletheia_forensis.runners.correction_plan_snapshot import (
    load_correction_plan_snapshot,
)
```

## Block 167, line 10903

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --plan-id blake3:c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5
```

## Block 168, line 10913

```
/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/correction_dry_run/dr_XXXXXXXX.json
```

## Block 169, line 10921

```bash
ls -lt evidence_store/reports/correction_dry_run
jq . evidence_store/reports/correction_dry_run/*.json
```

## Block 170, line 10973

```
ModuleNotFoundError: No module named 'aletheia_forensis.util.json_io'
```

## Block 171, line 10999

```bash
cat > src/aletheia_forensis/runners/correction_plan_snapshot.py <<'PY'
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
PY
```

## Block 172, line 11057

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --plan-id blake3:c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5
```

## Block 173, line 11069

```bash
ls -lt evidence_store/reports/correction_dry_run
jq . evidence_store/reports/correction_dry_run/*.json
```

## Block 174, line 11118

```
ImportError: cannot import name 'build_dry_run_report'
from aletheia_forensis.safety.from_correction_plan
```

## Block 175, line 11125

```python
from aletheia_forensis.safety.from_correction_plan import build_dry_run_report
```

## Block 176, line 11164

```bash
cat > src/aletheia_forensis/safety/from_correction_plan.py <<'PY'
# src/aletheia_forensis/safety/from_correction_plan.py

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Dict, List

from aletheia_forensis.dupe_mislabel.validate import validate_artifact


def _now_utc_iso() -> str:
    return (
        datetime.now(timezone.utc)
        .replace(microsecond=0)
        .isoformat()
        .replace("+00:00", "Z")
    )


def build_dry_run_report(
    *,
    correction_plan: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Build a DryRunReport from a CorrectionPlan.

    LOCKED BEHAVIOR:
    - NO filesystem mutation
    - NO approval bypass
    - Each plan item is marked NOT_APPLIED
    - Deterministic except timestamp
    """

    validate_artifact(correction_plan)

    items: List[Dict[str, Any]] = []
    for pi in correction_plan["plan_items"]:
        items.append(
            {
                "item_id": pi["item_id"],
                "action_type": pi["action_type"],
                "target_file_id": pi["target_file_id"],
                "applied": False,
                "reason": "DRY_RUN_ONLY",
            }
        )

    report: Dict[str, Any] = {
        "schema_version": "DryRunReportSchema:1",
        "plan_id": correction_plan["plan_id"],
        "policy_snapshot_id": correction_plan["policy_snapshot_id"],
        "evidence_snapshot_ids": correction_plan["evidence_snapshot_ids"],
        "toolchain_manifest_id": correction_plan["toolchain_manifest_id"],
        "created_timestamp_utc": _now_utc_iso(),
        "results": items,
        "stop_state": "RESOLVED",
    }

    validate_artifact(report)
    return report
PY
```

## Block 177, line 11233

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --plan-id blake3:c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5
```

## Block 178, line 11245

```bash
ls -lt evidence_store/reports/correction_dry_run
jq . evidence_store/reports/correction_dry_run/*.json
```

## Block 179, line 11296

```
ImportError: cannot import name 'validate_dry_run_report'
from aletheia_forensis.safety.validate
```

