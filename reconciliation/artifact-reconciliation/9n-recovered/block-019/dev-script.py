from __future__ import annotations
import json
from pathlib import Path

REPO = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")

PLAN_PATH = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/plans/correction_plans/blake3/38/blake3_381a3b68042a8f94b0af09169e6f2256bc4ad029f70c6f21a2f885f03026c7ce.json")
FILE_LOCATION_INDEX_ID = "blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df"

plan = json.loads(PLAN_PATH.read_text("utf-8"))
items = plan.get("plan_items") or []
targets = sorted({it.get("target_file_id") for it in items if isinstance(it, dict) and isinstance(it.get("target_file_id"), str)})

if not targets:
    raise SystemExit("No target_file_id found in plan_items")

shard = FILE_LOCATION_INDEX_ID.split(":", 1)[1][:2]
idx_path = REPO / "evidence_store" / "location_index" / "blake3" / shard / f"{FILE_LOCATION_INDEX_ID}.json"
idx = json.loads(idx_path.read_text("utf-8"))

entries = idx.get("entries") or []
m = {}
for e in entries:
    if not isinstance(e, dict):
        continue
    fid = e.get("file_id")
    rels = e.get("relative_paths")
    if isinstance(fid, str) and isinstance(rels, list):
        m[fid] = [x for x in rels if isinstance(x, str) and x]

print("PLAN_PATH:", PLAN_PATH)
print("FILE_LOCATION_INDEX_PATH:", idx_path)
print("targets:", targets)
print("────────────────────────────────────────────────────────")

for fid in targets:
    rels = sorted(m.get(fid, []))
    print("file_id:", fid)
    print("path_count:", len(rels))
    for r in rels:
        print(" -", r)
    print("────────────────────────────────────────────────────────")
