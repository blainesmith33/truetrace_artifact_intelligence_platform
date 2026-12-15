from __future__ import annotations

import json
from pathlib import Path

from aletheia_forensis.runners.quality_snapshot import run_quality_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")

# Inputs (authoritative from chat 9h)
media_root = Path("/run/media/deck/20 TB/diagnosis_test")
policy_snapshot_id = "blake3:26b3e7bab060152aec0d0f1d33f61d4b14326d035cdb092d5d7b3773ba358e34"
evidence_snapshot_id = "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954"

policy_path = repo_root / "config/policies/snapshots/blake3" / f"blake3_{policy_snapshot_id.split(':',1)[1]}.json"
evidence_snapshot_path = repo_root / "evidence_store/snapshots/blake3" / f"blake3_{evidence_snapshot_id.split(':',1)[1]}.json"

policy = json.loads(policy_path.read_text(encoding="utf-8"))
snap = json.loads(evidence_snapshot_path.read_text(encoding="utf-8"))

# Be tolerant about the container field name for the evidence list
evidence_objects = (
    snap.get("evidence_objects")
    or snap.get("objects")
    or snap.get("items")
    or []
)

print(f"policy_path={policy_path}")
print(f"evidence_snapshot_path={evidence_snapshot_path}")
print(f"evidence_object_count={len(evidence_objects)}")

out_paths = run_quality_snapshot(
    root_evidence_dir=media_root,
    policy_snapshot=policy,
    evidence_objects=evidence_objects,
)

print(f"persisted_quality_objects={len(out_paths)}")
for p in out_paths:
    print(p)
