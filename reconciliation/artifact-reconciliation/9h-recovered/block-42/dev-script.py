from __future__ import annotations

import json
from pathlib import Path
from datetime import datetime, timezone

from aletheia_forensis.runners.quality_snapshot import run_quality_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
persist_root = repo_root / "evidence_store"

policy_snapshot_id = "blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9"
evidence_snapshot_id = "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954"

policy_path = repo_root / "config/policies/snapshots/blake3" / f"blake3_{policy_snapshot_id.split(':',1)[1]}.json"
snap_path = repo_root / "evidence_store/snapshots/blake3" / f"blake3_{evidence_snapshot_id.split(':',1)[1]}.json"

policy = json.loads(policy_path.read_text(encoding="utf-8"))
snap = json.loads(snap_path.read_text(encoding="utf-8"))
file_hashes = {f["file_id"] for f in snap["files"]}

objects_root = repo_root / "evidence_store/objects/blake3"
evidence_objects = []
for p in objects_root.rglob("*.json"):
    obj = json.loads(p.read_text(encoding="utf-8"))
    if not isinstance(obj, dict):
        continue
    if obj.get("object_type") != "EvidenceObject":
        continue
    if obj.get("evidence_snapshot_id") != evidence_snapshot_id:
        continue
    if obj.get("file_hash") not in file_hashes:
        continue
    evidence_objects.append(obj)

t0 = datetime.now(timezone.utc).timestamp()

out_paths = run_quality_snapshot(
    root_evidence_dir=persist_root,
    policy_snapshot=policy,
    evidence_objects=evidence_objects,
)

print(f"persisted_quality_objects={len(out_paths)}")

# show ONLY files created/updated after this run started
for p in sorted(out_paths, key=lambda x: x.stat().st_mtime, reverse=True):
    if p.stat().st_mtime < t0:
        continue
    d = json.loads(p.read_text(encoding="utf-8"))
    print("----")
    print("path:", p)
    print("quality_object_id:", d.get("quality_object_id"))
    print("ec:", d.get("ec"))
    print("ec_penalties_applied:", d.get("ec_penalties_applied"))
    print("ec_reasons:", d.get("ec_reasons"))
