from __future__ import annotations

import json
from pathlib import Path

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
snap_path = repo_root / "evidence_store/snapshots/blake3/blake3_3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954.json"
snap = json.loads(snap_path.read_text(encoding="utf-8"))

file_ids = [f["file_id"] for f in snap["files"]]
print("file_ids=", file_ids)

objects_root = repo_root / "evidence_store/objects/blake3"

for fid in file_ids:
    # fid is expected to be like "blake3:<hex>"
    if not isinstance(fid, str) or ":" not in fid:
        print(f"UNEXPECTED file_id={fid!r}")
        continue
    algo, hexv = fid.split(":", 1)
    # objects are sharded; search by filename match to avoid assuming shard scheme
    matches = list(objects_root.rglob(f"{algo}:{hexv}.json"))
    print(f"{fid} matches={len(matches)}")
    for m in matches:
        print("  ", m)
