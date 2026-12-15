from __future__ import annotations

import json
import subprocess
from pathlib import Path

REPO = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")

POLICY_ID = "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1"
EVIDENCE_ID = "blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec"
TOOLCHAIN_ID = "blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6"
FILE_LOC_INDEX_ID = "blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df"

cmd = [
    str(REPO / ".venv" / "bin" / "python"),
    "-m",
    "aletheia_forensis.runners.dupe_mislabel_snapshot",
    "--repo-root", str(REPO),
    "--policy-snapshot-id", POLICY_ID,
    "--evidence-snapshot-id", EVIDENCE_ID,
    "--toolchain-manifest-id", TOOLCHAIN_ID,
    "--file-location-index-id", FILE_LOC_INDEX_ID,
]

print("DUPE_MISLABEL_SNAPSHOT_CMD")
print(" ".join(cmd))
print("────────────────────────────────────────────────────────")

p = subprocess.run(cmd, text=True, capture_output=True)
if p.returncode != 0:
    print(p.stderr)
    raise SystemExit(p.returncode)

plan = json.loads(p.stdout)
items = plan.get("plan_items") or []
moves = [it for it in items if isinstance(it, dict) and it.get("action_type") == "PROPOSE_MOVE"]
marks = [it for it in items if isinstance(it, dict) and it.get("action_type") == "MARK_REDUNDANT"]

print(json.dumps(plan, indent=2))
print("────────────────────────────────────────────────────────")
print("plan_id:", plan.get("plan_id"))
print("plan_items:", len(items))
print("PROPOSE_MOVE:", len(moves))
print("MARK_REDUNDANT:", len(marks))
if moves:
    print("PROPOSE_MOVE proposed_path values:")
    for it in moves:
        print(" -", it.get("proposed_path"))
