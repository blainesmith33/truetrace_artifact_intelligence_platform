from __future__ import annotations

import json
from pathlib import Path

p = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/snapshots/blake3/blake3_3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954.json")
snap = json.loads(p.read_text(encoding="utf-8"))

print("path=", p)
print("top_level_keys=", sorted(list(snap.keys())))

candidates = ["evidence_objects", "objects", "items", "evidence", "records", "entries", "snapshot", "payload", "data"]
for k in candidates:
    if k in snap:
        v = snap[k]
        t = type(v).__name__
        n = len(v) if hasattr(v, "__len__") else None
        print(f"{k}: type={t} len={n}")

# Also show whether any top-level values are lists (common pattern)
for k, v in snap.items():
    if isinstance(v, list):
        print(f"LIST_TOPLEVEL {k}: len={len(v)}")
