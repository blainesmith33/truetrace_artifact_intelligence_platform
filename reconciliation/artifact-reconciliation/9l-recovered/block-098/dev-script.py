from __future__ import annotations
import json
from pathlib import Path

repo_root = Path(".").resolve()
evidence_snapshot_id = "blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec"
objects_root = repo_root / "evidence_store" / "objects" / "blake3"

evs = []
for p in sorted(objects_root.rglob("*.json"), key=lambda p: p.as_posix()):
    try:
        o = json.loads(p.read_text("utf-8"))
    except Exception:
        continue
    if not isinstance(o, dict):
        continue
    if o.get("evidence_snapshot_id") != evidence_snapshot_id:
        continue
    if o.get("object_type") not in (None, "EvidenceObject"):
        continue
    if "evidence_object_id" not in o:
        continue
    evs.append((p, o))

evs.sort(key=lambda t: (t[1].get("file_hash",""), t[1].get("evidence_object_id","")))

print("EVIDENCE_OBJECTS:", len(evs))
for p, o in evs:
    print("\nFILE:", p)
    print("  evidence_object_id:", o.get("evidence_object_id"))
    print("  file_hash:", o.get("file_hash"))
    print("  file_size:", o.get("file_size"))
