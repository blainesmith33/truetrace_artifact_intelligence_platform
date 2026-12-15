from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict

from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot

REPO = Path(".").resolve()
OLD_POLICY_PATH = REPO / "config/policies/snapshots/blake3/blake3_9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1.json"

if not OLD_POLICY_PATH.exists():
    raise SystemExit(f"ERROR: missing old policy snapshot: {OLD_POLICY_PATH}")

old_obj: Dict[str, Any] = json.loads(OLD_POLICY_PATH.read_text(encoding="utf-8"))

policy = old_obj.get("policy")
if not isinstance(policy, dict):
    raise SystemExit("ERROR: old policy snapshot missing dict field 'policy'")

# Add required ec_penalties (empty mapping is fine)
policy = dict(policy)
policy.setdefault("ec_penalties", {})

# Keep the notes, but make it clear this is a derived snapshot
notes = policy.get("notes", "")
policy["notes"] = f"{notes} | derived: add ec_penalties".strip()

# Persist via authoritative store (will assign new policy_snapshot_id + write file)
out_path = persist_policy_snapshot(repo_root=REPO, policy=policy)

print("NEW_POLICY_SNAPSHOT_PATH:", str(out_path))
new_obj = json.loads(Path(out_path).read_text(encoding="utf-8"))
print("NEW_POLICY_SNAPSHOT_ID:", new_obj.get("policy_snapshot_id"))
print("NEW_POLICY_PAYLOAD_HAS_EC_PENALTIES:", "ec_penalties" in (new_obj.get("policy") or {}))
