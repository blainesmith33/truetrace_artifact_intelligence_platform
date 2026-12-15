from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict

from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot

REPO = Path(".").resolve()
CONFIG = REPO / "config"
OLD_POLICY_PATH = CONFIG / "policies/snapshots/blake3/blake3_9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1.json"
SCHEMA_VERSION = "PolicySnapshotSchema:1"

old_rec: Dict[str, Any] = json.loads(OLD_POLICY_PATH.read_text(encoding="utf-8"))
policy = old_rec.get("policy")
if not isinstance(policy, dict):
    raise SystemExit("ERROR: old policy snapshot missing dict field 'policy'")

policy = dict(policy)
policy.setdefault("ec_penalties", {})  # REQUIRED for quality/ec

notes = policy.get("notes", "")
policy["notes"] = f"{notes} | derived: add policy.ec_penalties".strip()

rec = persist_policy_snapshot(
    root_config_dir=CONFIG,
    schema_version=SCHEMA_VERSION,
    policy_obj=policy,
)

# The store returns a record; locate by id.
pid = getattr(rec, "policy_snapshot_id", None)
if not isinstance(pid, str) or not pid:
    raise SystemExit("ERROR: persist_policy_snapshot did not expose policy_snapshot_id")

path = CONFIG / "policies/snapshots/blake3" / f"blake3_{pid.split(':',1)[1]}.json"
print("NEW_POLICY_SNAPSHOT_ID:", pid)
print("NEW_POLICY_SNAPSHOT_PATH:", str(path))
print("NOTE: update POLICY_PATH in your runner script to this file.")
