from __future__ import annotations

import json
from pathlib import Path
from collections import Counter

from aletheia_forensis.dupe_mislabel.duplicate_object import build_duplicate_object, TIER_1
from aletheia_forensis.dupe_mislabel.duplicate_cluster import build_duplicate_clusters, ClusterBuildPolicy

repo_root = Path(".").resolve()
objects_root = repo_root / "evidence_store" / "objects" / "blake3"

policy_snapshot_id = "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1"
evidence_snapshot_id = "blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec"
toolchain_manifest_id = "blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6"

def load_all():
    out = []
    for p in sorted(objects_root.rglob("*.json"), key=lambda p: p.as_posix()):
        try:
            o = json.loads(p.read_text("utf-8"))
        except Exception:
            continue
        if isinstance(o, dict):
            out.append((p, o))
    return out

def is_ev(o: dict) -> bool:
    if o.get("evidence_snapshot_id") != evidence_snapshot_id:
        return False
    if o.get("object_type") not in (None, "EvidenceObject"):
        return False
    if "evidence_object_id" not in o:
        return False
    fh = o.get("file_hash")
    return isinstance(fh, str) and fh

all_objs = load_all()
evs = [o for _, o in all_objs if is_ev(o)]

evs = sorted(evs, key=lambda o: (o.get("file_hash",""), o.get("evidence_object_id","")))

print("EVIDENCE_OBJECTS:", len(evs))
fh_counts = Counter([o.get("file_hash") for o in evs])
dupe_fhs = sorted([fh for fh,c in fh_counts.items() if isinstance(fh,str) and c > 1])
print("DUPLICATE_FILE_HASHES_FOUND:", len(dupe_fhs))
for fh in dupe_fhs[:20]:
    print(" -", fh, "count=", fh_counts[fh])

# Build Tier1 dup objects for every pair
dup_objects = []
for i in range(len(evs)):
    for j in range(i+1, len(evs)):
        a = evs[i]; b = evs[j]
        dup_objects.append(
            build_duplicate_object(
                policy_snapshot_id=policy_snapshot_id,
                evidence_snapshot_id=evidence_snapshot_id,
                toolchain_manifest_id=toolchain_manifest_id,
                file_a_id=str(a["file_hash"]),
                file_b_id=str(b["file_hash"]),
                tier=TIER_1,
                file_hash_a=str(a["file_hash"]),
                file_hash_b=str(b["file_hash"]),
                identity_stop_state_a="UNKNOWN",
                identity_stop_state_b="UNKNOWN",
                policy_lineage_compatible=True,
                evidence_ids=[evidence_snapshot_id],
            )
        )

print("\nTIER1_DUP_OBJECTS:", len(dup_objects))
counts = Counter([(o.get("tier"), o.get("state"), o.get("stop_state")) for o in dup_objects])
for k,v in sorted(counts.items(), key=lambda kv: (-kv[1], str(kv[0]))):
    print(" ", k, "=>", v)

# Show the ones that are DUPLICATE
t1_dups = [o for o in dup_objects if o.get("state") == "DUPLICATE"]
print("\nTIER1_STATE_DUPLICATE:", len(t1_dups))
for o in sorted(t1_dups, key=lambda x: x.get("duplicate_object_id",""))[:20]:
    print(" - dup_id=", o.get("duplicate_object_id"),
          "files=", o.get("files"),
          "conf=", o.get("confidence"),
          "stop=", o.get("stop_state"),
          "req=", o.get("requirements"))

# Cluster them
clusters = build_duplicate_clusters(
    policy_snapshot_id=policy_snapshot_id,
    evidence_snapshot_id=evidence_snapshot_id,
    toolchain_manifest_id=toolchain_manifest_id,
    duplicate_objects=dup_objects,
    policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
)

print("\nCLUSTERS:", len(clusters))
c_counts = Counter([c.get("cluster_state") for c in clusters])
print("CLUSTER_STATE_COUNTS:", dict(c_counts))

for c in sorted(clusters, key=lambda x: x.get("duplicate_cluster_id",""))[:25]:
    print(" - cluster_id=", c.get("duplicate_cluster_id"),
          "state=", c.get("cluster_state"),
          "basis=", c.get("basis"),
          "files=", c.get("files"),
          "supporting_ids=", len(c.get("supporting_duplicate_object_ids") or []),
          "stop=", c.get("stop_state"))
