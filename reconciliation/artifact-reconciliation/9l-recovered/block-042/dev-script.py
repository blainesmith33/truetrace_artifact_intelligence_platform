import json
from pathlib import Path
from collections import Counter

repo = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
objects_root = repo / "evidence_store" / "objects" / "blake3"
evidence_snapshot_id = "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954"

objs = []
for p in sorted(objects_root.rglob("*.json"), key=lambda x: x.as_posix()):
    try:
        o = json.loads(p.read_text("utf-8"))
    except Exception:
        continue
    if isinstance(o, dict) and o.get("evidence_snapshot_id") == evidence_snapshot_id and "evidence_object_id" in o:
        objs.append(o)

ids = []
for o in objs:
    fid = o.get("file_hash") or o.get("file_id")
    if isinstance(fid, str):
        ids.append(fid)

print("evidence_objects_in_snapshot:", len(objs))
c = Counter(ids)
dupes = [(k,v) for k,v in c.items() if v >= 2]
print("distinct_file_ids:", len(c))
print("tier1_duplicate_file_ids:", len(dupes))
if dupes:
    print("duplicates:")
    for k,v in sorted(dupes, key=lambda kv: (-kv[1], kv[0]))[:20]:
        print(" ", v, k)
