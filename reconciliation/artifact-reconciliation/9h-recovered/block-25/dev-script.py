from __future__ import annotations

import json
from pathlib import Path

from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")

base_policy_id = "blake3:26b3e7bab060152aec0d0f1d33f61d4b14326d035cdb092d5d7b3773ba358e34"
base_path = repo_root / "config/policies/snapshots/blake3" / f"blake3_{base_policy_id.split(':',1)[1]}.json"
base = json.loads(base_path.read_text(encoding="utf-8"))

# Support both shapes (legacy vs record-with-policy)
if isinstance(base, dict) and "policy" in base and isinstance(base["policy"], dict):
    pol = base["policy"]
else:
    pol = base

# Minimal, deterministic EC penalty weights (tune later; goal is to verify mechanism)
pol["ec_penalties"] = {
    "missing_primary_video_stream": 0.40,
    "missing_primary_audio_stream": 0.20,
    "missing_video_decode_error_probe": 0.10,
    "missing_video_corruption_probe": 0.10,
    "missing_audio_decode_error_probe": 0.10,
    "missing_audio_dropout_probe": 0.10,
}

new_id = persist_policy_snapshot(repo_root=repo_root, policy_snapshot=base)
print("base_policy_path:", base_path)
print("new_policy_snapshot_id:", new_id)
