from __future__ import annotations
import json
from pathlib import Path
from collections import Counter

root = Path("evidence_store/objects/blake3")
paths = sorted([p for p in root.rglob("*.json") if p.is_file()], key=lambda p: p.as_posix())

def is_probable_evidence(o: object) -> bool:
    if not isinstance(o, dict):
        return False
    if "evidence_object_id" not in o:
        return False
    if "evidence_snapshot_id" not in o:
        return False
    if ("file_hash" not in o) and ("file_id" not in o):
        return False
    return True

snap = Counter()
examples = []
total_json = 0
total_evidence = 0

for p in paths:
    try:
        o = json.loads(p.read_text("utf-8"))
    except Exception:
        continue
    total_json += 1
    if is_probable_evidence(o):
        total_evidence += 1
        sid = o.get("evidence_snapshot_id")
        snap[str(sid)] += 1
        if len(examples) < 8:
            examples.append((p.as_posix(), o.get("evidence_object_id"), o.get("file_hash") or o.get("file_id"), sid))

print("total_json_files:", total_json)
print("probable_evidence_objects:", total_evidence)
print("snapshot_id_counts:")
for k, v in snap.most_common():
    print(" ", k, v)
print("examples:")
for e in examples:
    print(" ", e)
