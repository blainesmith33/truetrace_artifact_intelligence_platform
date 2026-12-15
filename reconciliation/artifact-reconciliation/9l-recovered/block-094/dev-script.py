from __future__ import annotations
import json
from pathlib import Path
from collections import Counter, defaultdict

repo_root = Path(".").resolve()
root = repo_root / "evidence_store" / "objects"

# Look for any dupe/mislabel artifacts anywhere in evidence_store/objects (all snapshots)
schema_prefixes = (
    "DuplicateObjectSchema:",
    "DuplicateClusterSchema:",
    "MislabelObjectSchema:",
)
wanted_object_types = {"DuplicateObject", "DuplicateCluster", "MislabelObject"}

counts_schema = Counter()
counts_objtype = Counter()
examples = defaultdict(list)

for p in sorted(root.rglob("*.json"), key=lambda p: p.as_posix()):
    try:
        o = json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        continue
    if not isinstance(o, dict):
        continue

    sv = o.get("schema_version")
    ot = o.get("object_type")

    if isinstance(sv, str) and sv.startswith(schema_prefixes):
        counts_schema[sv] += 1
        if len(examples[f"sv:{sv}"]) < 5:
            examples[f"sv:{sv}"].append((p, o.get("evidence_snapshot_id"), ot))

    if ot in wanted_object_types:
        counts_objtype[ot] += 1
        if len(examples[f"ot:{ot}"]) < 5:
            examples[f"ot:{ot}"].append((p, o.get("evidence_snapshot_id"), o.get("schema_version")))

print("OBJECTS_ROOT:", root)
print("\nCOUNTS_BY_SCHEMA_VERSION:", dict(counts_schema))
print("COUNTS_BY_OBJECT_TYPE:", dict(counts_objtype))

for k in sorted(examples.keys()):
    print(f"\nEXAMPLES {k}:")
    for p, esid, other in examples[k]:
        print(" -", p)
        print("   evidence_snapshot_id:", esid)
        print("   other:", other)
