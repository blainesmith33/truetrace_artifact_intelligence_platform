from __future__ import annotations
import json
from pathlib import Path

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
objects_root = repo_root / "evidence_store" / "objects" / "blake3"
snap = "blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec"

def is_ev(o: dict) -> bool:
    if not isinstance(o, dict): return False
    if o.get("object_type") not in (None, "EvidenceObject"): return False
    return "evidence_object_id" in o and "evidence_snapshot_id" in o and (("file_hash" in o) or ("file_id" in o))

evs = []
for p in sorted(objects_root.rglob("*.json")):
    try:
        o = json.loads(p.read_text("utf-8"))
    except Exception:
        continue
    if isinstance(o, dict) and is_ev(o) and o.get("evidence_snapshot_id") == snap:
        evs.append(o)

with_hash = [o for o in evs if isinstance(o.get("file_hash"), str) and o.get("file_hash")]
with_id   = [o for o in evs if isinstance(o.get("file_id"), str) and o.get("file_id")]

print("evidence_objects_for_snapshot:", len(evs))
print("with_file_hash:", len(with_hash))
print("with_file_id:", len(with_id))

# Show the distinct (file_hash or file_id) values to confirm 66ad appears.
vals = sorted({(o.get("file_hash") or o.get("file_id") or "") for o in evs if (o.get("file_hash") or o.get("file_id"))})
print("distinct_primary_ids:", len(vals))
for v in vals:
    print(" -", v)
