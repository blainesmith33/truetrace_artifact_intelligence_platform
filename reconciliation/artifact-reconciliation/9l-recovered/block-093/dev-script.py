from __future__ import annotations
import json
from pathlib import Path

evidence_snapshot_id = "blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec"
repo_root = Path(".").resolve()
store = repo_root / "evidence_store"

hits = []
for p in sorted(store.rglob("*.json"), key=lambda p: p.as_posix()):
    try:
        o = json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        continue
    if isinstance(o, dict) and o.get("evidence_snapshot_id") == evidence_snapshot_id:
        hits.append((p, o))

print("EVIDENCE_SNAPSHOT_ID:", evidence_snapshot_id)
print("MATCHING_FILES:", len(hits))
for p, o in hits[:80]:
    keys = sorted(list(o.keys()))
    print("\nFILE:", p)
    print("  schema_version:", o.get("schema_version"))
    print("  object_type:", o.get("object_type"))
    # show obvious IDs if present
    for k in ("duplicate_object_id","duplicate_cluster_id","mislabel_object_id","plan_id","artifact_id"):
        if k in o:
            print(f"  {k}:", o.get(k))
    print("  keys:", keys[:40], ("...(+%d)" % (len(keys)-40) if len(keys) > 40 else ""))
