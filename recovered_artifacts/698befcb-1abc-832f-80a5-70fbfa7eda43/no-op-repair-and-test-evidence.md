# No-op correction and historical tests

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9k. AI Operator _ Library Doctor_698befcb-1abc-832f-80a5-70fbfa7eda43.raw.json` (blob `26889e38ec76564cc2e0e2a13cac34046911aca0`); Markdown blob `47fc6516c1b69c8e13ffe17b3f767a31477f16e6`. Historical evidence only, not new authorization or runtime certification.

## Source user message `6414d6b3-895a-4b16-aa2d-5e521e16fac5`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && python3 - <<'PY'
from __future__ import annotations
from pathlib import Path
import json
import re

repo = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")

schema_path = repo / "src/aletheia_forensis/dupe_mislabel/schemas/correction_plan.schema.json"
runner_path = repo / "src/aletheia_forensis/runners/dupe_mislabel_snapshot.py"

# --- 1) Update schema: plan_items minItems 1 -> 0 (allow empty no-op plans) ---
schema = json.loads(schema_path.read_text(encoding="utf-8"))
plan_items = schema["properties"]["plan_items"]
if plan_items.get("minItems", None) != 1:
    raise SystemExit(f"Unexpected schema plan_items.minItems={plan_items.get('minItems')}; expected 1")
plan_items["minItems"] = 0
schema_path.write_text(json.dumps(schema, indent=2, sort_keys=False) + "\n", encoding="utf-8")
print("UPDATED:", schema_path, "plan_items.minItems=0")

# --- 2) Update runner: remove dummy zero-id constant + _build_noop_plan,
#       and emit an empty plan when evidence is insufficient or no duplicates found. ---
s = runner_path.read_text(encoding="utf-8")

# Remove DUMMY_ZERO_FILE_ID constant line
s2 = re.sub(r'^DUMMY_ZERO_FILE_ID\s*=\s*"blake3:"\s*\+\s*\("0"\s*\*\s*64\)\s*\n\n', "", s, flags=re.M)

# Remove _build_noop_plan function block entirely
s2 = re.sub(
    r'\n\ndef _build_noop_plan\([\s\S]*?\n\)\n\n',
    "\n\n",
    s2,
    flags=re.M,
)

# Replace the two call sites that used _build_noop_plan(...) with build_correction_plan(..., plan_items=[], ...)
def replace_noop_block(text: str) -> str:
    # There are two identical patterns: plan = _build_noop_plan(...); print(json.dumps(plan...)); return 0
    pattern = re.compile(
        r'plan\s*=\s*_build_noop_plan\(\s*[\s\S]*?\)\s*\n\s*print\(json\.dumps\(plan,\s*indent=2\)\)\s*\n\s*return\s+0',
        re.M
    )
    repl = (
        'plan = build_correction_plan(\n'
        '            policy_snapshot_id=args.policy_snapshot_id,\n'
        '            evidence_snapshot_ids=[args.evidence_snapshot_id],\n'
        '            toolchain_manifest_id=args.toolchain_manifest_id,\n'
        '            plan_items=[],\n'
        '            dry_run_only=True,\n'
        '            requires_subsystem5_approval=True,\n'
        '            reversibility_statement="NO_OP_NO_TIER1_DUPLICATES_DETECTED",\n'
        '        )\n'
        '        print(json.dumps(plan, indent=2))\n'
        '        return 0'
    )
    out, n = pattern.subn(repl, text)
    if n != 2:
        raise SystemExit(f"Expected to replace 2 noop blocks; replaced {n}")
    return out

s2 = replace_noop_block(s2)

PYint("DONE")D:", runner_path, "removed dummy zero-id noop plan; emits empty plan_items")
UPDATED: /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/schemas/correction_plan.schema.json plan_items.minItems=0
Failed to remove dummy noop plan machinery completely
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `29f5b395-baed-4577-a845-d9f5860acbb5`

(1)(deck@steamdeck aletheia-forensis)$ cat > /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/dupe_mislabel_snapshot.py <<'PY'
# src/aletheia_forensis/runners/dupe_mislabel_snapshot.py
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Dict, List

from aletheia_forensis.dupe_mislabel.duplicate_object import (
    TIER_1,
    build_duplicate_object,
)
from aletheia_forensis.dupe_mislabel.correction_plan import (
    ACTION_MARK_REDUNDANT,
    PlanItemInput,
    build_correction_plan,
)


def _is_probable_evidence_object(obj: Dict[str, Any]) -> bool:
    # We cannot rely on object_type (your objects have it NULL / absent).
    # So: EvidenceObjects reliably contain an evidence_object_id AND a file_hash (or file_id).
    if not isinstance(obj, dict):
        return False
    if "evidence_object_id" not in obj:
        return False
    if "evidence_snapshot_id" not in obj:
        return False
    if ("file_hash" not in obj) and ("file_id" not in obj):
        return False
    return True


def _file_id_from_evidence_obj(obj: Dict[str, Any]) -> str:
    # Locked convention elsewhere: file_id == file_hash (blake3:...)
    if "file_hash" in obj and isinstance(obj["file_hash"], str):
        return obj["file_hash"]
    if "file_id" in obj and isinstance(obj["file_id"], str):
        return obj["file_id"]
    raise KeyError("EvidenceObject missing file_hash/file_id")


def _load_objects(objects_root: Path) -> List[Dict[str, Any]]:
    """
    Load all JSON objects under the EvidenceObject store root.

    CRITICAL:
    EvidenceObjects are sharded under subdirectories (e.g. bl/), so discovery MUST be recursive.
    Determinism: iterate paths in sorted order.
    """
    out: List[Dict[str, Any]] = []
    if not objects_root.exists():
        return out

    # Deterministic recursive scan (supports sharded directories like bl/).
    paths = sorted(
        (p for p in objects_root.rglob("*.json") if p.is_file()),
        key=lambda p: p.as_posix(),
    )

    for p in paths:
PY  raise SystemExit(main())ndent=2))RUN_ONLY_LOCAL_DUPLICATE_RESOLUTION",empty plan_items._items.minItems=0).
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `bbecb87d-e929-43e5-8cad-2707dd21bca0`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && PYTHONPATH=src ./.venv/bin/python -m pytest -q
............................................................................................................ [ 86%]
.................                                                                                            [100%]
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `853287ad-2bd2-42a3-867f-e0af7d57f4d1`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root "/home/deck/ai-computer-diagnostician/aletheia-forensis" \
  --policy-snapshot-id "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1" \
  --evidence-snapshot-id "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954" \
  --toolchain-manifest-id "blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe" | sed -n '1,120p'
{
  "schema_version": "CorrectionPlanSchema:1",
  "policy_snapshot_id": "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1",
  "evidence_snapshot_ids": [
    "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954"
  ],
  "toolchain_manifest_id": "blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe",
  "created_timestamp_utc": "2026-02-11T03:06:54Z",
  "dry_run_only": true,
  "requires_subsystem5_approval": true,
  "reversibility_statement": "NO_OP_NO_TIER1_DUPLICATES_DETECTED",
  "plan_items": [],
  "stop_state": "RESOLVED",
  "plan_hash": "blake3:e7e4d926d4fa64245d66d85666be1dc06fe35556e4efcbb6297b630f3d2093c6",
  "plan_id": "blake3:e7e4d926d4fa64245d66d85666be1dc06fe35556e4efcbb6297b630f3d2093c6"
}
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `bc352322-56e6-46bb-94a2-dcc72877ea41`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && PYTHONPATH=src ./.venv/bin/python - <<'PY'
import json
from aletheia_forensis.safety.from_correction_plan import build_dry_run_report

plan = {
  "schema_version": "CorrectionPlanSchema:1",
  "policy_snapshot_id": "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1",
  "evidence_snapshot_ids": [
    "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954"
  ],
  "toolchain_manifest_id": "blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe",
  "created_timestamp_utc": "2026-02-11T03:06:54Z",
  "dry_run_only": True,
  "requires_subsystem5_approval": True,
  "reversibility_statement": "NO_OP_NO_TIER1_DUPLICATES_DETECTED",
  "plan_items": [],
  "stop_state": "RESOLVED",
  "plan_hash": "blake3:e7e4d926d4fa64245d66d85666be1dc06fe35556e4efcbb6297b630f3d2093c6",
  "plan_id": "blake3:e7e4d926d4fa64245d66d85666be1dc06fe35556e4efcbb6297b630f3d2093c6"
}

dry = build_dry_run_report(correction_plan=plan)
print(json.dumps(dry, indent=2))
PY | sed -n '1,200p'
> 

---

## Source user message `ea95c47f-b5d8-43db-bb2d-5c152a90cce6`

(130)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && PYTHONPATH=src ./.venv/bin/python - <<'PY' | sed -n '1,200p'
import json
from aletheia_forensis.safety.from_correction_plan import build_dry_run_report

plan = {
  "schema_version": "CorrectionPlanSchema:1",
  "policy_snapshot_id": "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1",
  "evidence_snapshot_ids": [
    "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954"
  ],
  "toolchain_manifest_id": "blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe",
  "created_timestamp_utc": "2026-02-11T03:06:54Z",
  "dry_run_only": True,
  "requires_subsystem5_approval": True,
  "reversibility_statement": "NO_OP_NO_TIER1_DUPLICATES_DETECTED",
  "plan_items": [],
  "stop_state": "RESOLVED",
  "plan_hash": "blake3:e7e4d926d4fa64245d66d85666be1dc06fe35556e4efcbb6297b630f3d2093c6",
  "plan_id": "blake3:e7e4d926d4fa64245d66d85666be1dc06fe35556e4efcbb6297b630f3d2093c6"
}

dry = build_dry_run_report(correction_plan=plan)
print(json.dumps(dry, indent=2))
PY
Traceback (most recent call last):
  File "<stdin>", line 21, in <module>
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/safety/from_correction_plan.py", line 59, in build_dry_run_report
    raise ValueError("correction_plan missing/invalid plan_items")
ValueError: correction_plan missing/invalid plan_items
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `8fa5ad13-1b82-4362-83cd-a990f01292a6`

(deck@steamdeck aletheia-forensis)$ python3 - <<'PY'
from __future__ import annotations
from pathlib import Path

p = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/safety/from_correction_plan.py")
s = p.read_text(encoding="utf-8")

old = '    plan_items = correction_plan.get("plan_items")\n    if not isinstance(plan_items, list) or not plan_items:\n        raise ValueError("correction_plan missing/invalid plan_items")\n'
new = '    plan_items = correction_plan.get("plan_items")\n    if not isinstance(plan_items, list):\n        raise ValueError("correction_plan missing/invalid plan_items")\n'
if old not in s:
    raise SystemExit("Expected plan_items validation block not found; refusing to edit blindly.")
p.write_text(s.replace(old, new), encoding="utf-8")
print("UPDATED:", str(p))
PY
UPDATED: /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/safety/from_correction_plan.py
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `d697e9e2-e971-4bcf-a90c-e43be15304ac`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && PYTHONPATH=src ./.venv/bin/python -m pytest -q
............................................................................................................ [ 86%]
.................                                                                                            [100%]
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `6887a575-6d3f-4706-b32a-6c345ee89a90`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && PYTHONPATH=src ./.venv/bin/python - <<'PY' | sed -n '1,200p'
import json
from aletheia_forensis.safety.from_correction_plan import build_dry_run_report

plan = {
  "schema_version": "CorrectionPlanSchema:1",
  "policy_snapshot_id": "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1",
  "evidence_snapshot_ids": [
    "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954"
  ],
  "toolchain_manifest_id": "blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe",
  "created_timestamp_utc": "2026-02-11T03:06:54Z",
  "dry_run_only": True,
  "requires_subsystem5_approval": True,
  "reversibility_statement": "NO_OP_NO_TIER1_DUPLICATES_DETECTED",
  "plan_items": [],
  "stop_state": "RESOLVED",
  "plan_hash": "blake3:e7e4d926d4fa64245d66d85666be1dc06fe35556e4efcbb6297b630f3d2093c6",
  "plan_id": "blake3:e7e4d926d4fa64245d66d85666be1dc06fe35556e4efcbb6297b630f3d2093c6"
}

dry = build_dry_run_report(correction_plan=plan)
print(json.dumps(dry, indent=2))
PY
{
  "schema_version": "SafetyDryRunReportSchema:1",
  "artifact_type": "DryRunReport",
  "evidence_snapshot_id": "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954",
  "policy_snapshot_id": "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1",
  "toolchain_manifest_id": "blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe",
  "inputs": {
    "plan_ids": [
      "blake3:e7e4d926d4fa64245d66d85666be1dc06fe35556e4efcbb6297b630f3d2093c6"
    ],
    "upstream_object_ids": [
      "blake3:e7e4d926d4fa64245d66d85666be1dc06fe35556e4efcbb6297b630f3d2093c6"
    ]
  },
  "would_happen": [
    {
      "action": "NO_OP",
      "target_ids": [
        "blake3:e7e4d926d4fa64245d66d85666be1dc06fe35556e4efcbb6297b630f3d2093c6"
      ],
      "reversible": true,
      "notes": "NO_VALID_PLAN_ITEMS"
    }
  ],
  "would_not_happen": [
    "NO_FILES_MODIFIED_DRY_RUN_ONLY"
  ],
  "cannot_happen": [],
  "stop_state": "RESOLVED",
  "approval_request_allowed": false,
  "explanation": "Safety dry-run report derived from correction plan (no execution performed).",
  "artifact_id": "blake3:a9f0456ba99883b2163d5d646417a2dbf0d93271441507323e088f2d0dc1999e",
  "created_utc": "2026-02-11T03:10:09Z"
}
(deck@steamdeck aletheia-forensis)$ 
