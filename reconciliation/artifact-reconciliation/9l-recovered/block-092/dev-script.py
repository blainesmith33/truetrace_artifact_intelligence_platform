import json
from pathlib import Path
from collections import Counter, defaultdict

repo_root = Path(".").resolve()
evidence_snapshot_id = "blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec"

root = repo_root / "evidence_store" / "objects" / "blake3"

wanted_types = {
    "DuplicateObject",
    "DuplicateCluster",
    "MislabelObject",
    "CorrectionPlan",
    "SafetyDryRunReport",
}

counts = Counter()
by_type = defaultdict(list)

for p in sorted(root.rglob("*.json"), key=lambda p: p.as_posix()):
    try:
        o = json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        continue
    if not isinstance(o, dict):
        continue
    if o.get("evidence_snapshot_id") != evidence_snapshot_id:
        continue

    ot = o.get("object_type")
    if ot not in wanted_types:
        continue

    counts[ot] += 1
    by_type[ot].append(o)

print("EVIDENCE_SNAPSHOT_ID:", evidence_snapshot_id)
print("COUNTS:", dict(counts))

def show(items, keys):
    for o in items[:25]:
        line = []
        for k in keys:
            v = o.get(k)
            line.append(f"{k}={v}")
        print(" - " + " ".join(line))

if by_type["DuplicateObject"]:
    print("\nDUPLICATE_OBJECTS (first 25):")
    show(
        sorted(by_type["DuplicateObject"], key=lambda x: x.get("duplicate_object_id","")) ,
        ["duplicate_object_id","tier","state","confidence","stop_state","identity_scope"]
    )

if by_type["DuplicateCluster"]:
    print("\nDUPLICATE_CLUSTERS (first 25):")
    show(
        sorted(by_type["DuplicateCluster"], key=lambda x: x.get("duplicate_cluster_id","")),
        ["duplicate_cluster_id","cluster_state","basis","confidence","stop_state"]
    )

if by_type["MislabelObject"]:
    print("\nMISLABEL_OBJECTS (first 25):")
    show(
        sorted(by_type["MislabelObject"], key=lambda x: x.get("mislabel_object_id","")),
        ["mislabel_object_id","confidence","stop_state"]
    )
