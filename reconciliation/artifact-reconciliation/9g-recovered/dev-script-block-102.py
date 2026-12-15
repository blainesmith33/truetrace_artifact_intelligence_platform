from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict

from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot

REPO = Path(".").resolve()
CONFIG = REPO / "config"

OLD_POLICY_PATH = CONFIG / "policies/snapshots/blake3/blake3_9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1.json"
SCHEMA_VERSION = "PolicySnapshotSchema:1"

if not OLD_POLICY_PATH.exists():
    raise SystemExit(f"ERROR: missing old policy snapshot: {OLD_POLICY_PATH}")

old_rec: Dict[str, Any] = json.loads(OLD_POLICY_PATH.read_text(encoding="utf-8"))
policy = old_rec.get("policy")
if not isinstance(policy, dict):
    raise SystemExit("ERROR: old policy snapshot missing dict field 'policy'")

policy = dict(policy)
policy.setdefault("ec_penalties", {})

notes = policy.get("notes", "")
policy["notes"] = f"{notes} | derived: add ec_penalties".strip()

rec = persist_policy_snapshot(
    root_config_dir=CONFIG,
    schema_version=SCHEMA_VERSION,
    policy_obj=policy,
)

# rec may be a dataclass-like record; try common access patterns.
out_path = getattr(rec, "path", None) or getattr(rec, "policy_snapshot_path", None)
policy_snapshot_id = getattr(rec, "policy_snapshot_id", None)

print("NEW_POLICY_SNAPSHOT_ID:", policy_snapshot_id)
print("NEW_POLICY_SNAPSHOT_PATH:", out_path)

# If path wasn’t exposed, locate by id (best-effort).
if out_path is None and isinstance(policy_snapshot_id, str) and policy_snapshot_id:
    snaps = list((CONFIG / "policies/snapshots").rglob(f"{policy_snapshot_id.replace(':','_')}.json")) + \
            list((CONFIG / "policies/snapshots").rglob(f"{policy_snapshot_id}.json"))
    if snaps:
        print("FOUND_POLICY_SNAPSHOT_PATH:", str(sorted(snaps)[0]))
