from __future__ import annotations

import inspect
import json
from pathlib import Path
from typing import Any, Dict

from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot

REPO = Path(".").resolve()
OLD_POLICY_PATH = REPO / "config/policies/snapshots/blake3/blake3_9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1.json"

print("persist_policy_snapshot:", persist_policy_snapshot)
print("sig:", inspect.signature(persist_policy_snapshot))
print("file:", inspect.getsourcefile(persist_policy_snapshot))

if not OLD_POLICY_PATH.exists():
    raise SystemExit(f"ERROR: missing old policy snapshot: {OLD_POLICY_PATH}")

old_obj: Dict[str, Any] = json.loads(OLD_POLICY_PATH.read_text(encoding="utf-8"))
policy = old_obj.get("policy")
if not isinstance(policy, dict):
    raise SystemExit("ERROR: old policy snapshot missing dict field 'policy'")

policy = dict(policy)
policy.setdefault("ec_penalties", {})
notes = policy.get("notes", "")
policy["notes"] = f"{notes} | derived: add ec_penalties".strip()

sig = inspect.signature(persist_policy_snapshot)
params = set(sig.parameters.keys())

kwargs: Dict[str, Any] = {}

# Find the repo/config root parameter name used by THIS implementation.
root_param_candidates = [
    "repo_root", "repo", "root",
    "config_root", "config_dir", "config_path",
    "policy_root", "policy_store_root",
]
root_param = next((p for p in root_param_candidates if p in params), None)
if root_param is not None:
    kwargs[root_param] = REPO

# Policy payload parameter name
policy_param_candidates = ["policy", "policy_dict", "policy_obj", "policy_record"]
policy_param = next((p for p in policy_param_candidates if p in params), None)
if policy_param is None:
    raise SystemExit(f"ERROR: cannot find policy parameter in signature: {sorted(params)}")
kwargs[policy_param] = policy

out_path = persist_policy_snapshot(**kwargs)

print("NEW_POLICY_SNAPSHOT_PATH:", str(out_path))
new_obj = json.loads(Path(out_path).read_text(encoding="utf-8"))
print("NEW_POLICY_SNAPSHOT_ID:", new_obj.get("policy_snapshot_id"))
print("NEW_POLICY_PAYLOAD_HAS_EC_PENALTIES:", "ec_penalties" in (new_obj.get("policy") or {}))
