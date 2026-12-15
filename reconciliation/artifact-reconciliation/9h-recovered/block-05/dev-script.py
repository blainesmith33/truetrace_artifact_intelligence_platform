from __future__ import annotations

import json
from pathlib import Path

p = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/snapshots/blake3/blake3_3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954.json")
snap = json.loads(p.read_text(encoding="utf-8"))
files = snap["files"]

print(f"files_count={len(files)}")
for i, f in enumerate(files):
    if not isinstance(f, dict):
        print(f"[{i}] NON_DICT type={type(f).__name__}")
        continue
    keys = sorted(list(f.keys()))
    print(f"[{i}] keys={keys}")
    for k in ("evidence_object_id","object_id","file_hash","path","relpath","abs_path","extractor_binary_hash","extractor_config_hash","evidence_snapshot_id"):
        if k in f:
            print(f"    {k}={f[k]}")
