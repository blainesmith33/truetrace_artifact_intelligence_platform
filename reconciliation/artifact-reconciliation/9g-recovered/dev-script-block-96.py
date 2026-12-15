from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict

REPO = Path(".").resolve()

OLD_POLICY_PATH = REPO / "config/policies/snapshots/blake3/blake3_9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1.json"
if not OLD_POLICY_PATH.exists():
    raise SystemExit(f"ERROR: missing old policy snapshot: {OLD_POLICY_PATH}")

old_obj: Dict[str, Any] = json.loads(OLD_POLICY_PATH.read_text(encoding="utf-8"))

# Ensure policy container exists
policy = old_obj.get("policy")
if not isinstance(policy, dict):
    raise SystemExit("ERROR: old policy snapshot missing dict field 'policy'")

# Add ec_penalties default if missing
policy = dict(policy)
policy.setdefault("ec_penalties", {})  # safe empty mapping
old_obj2 = dict(old_obj)
old_obj2["policy"] = policy

# Try to use the repo’s authoritative builder/persister.
persist_fn = None
build_fn = None

candidates = [
    ("aletheia_forensis.policy.snapshot", "persist_policy_snapshot", "build_policy_snapshot"),
    ("aletheia_forensis.policy.persist", "persist_policy_snapshot", None),
    ("aletheia_forensis.policy.build", None, "build_policy_snapshot"),
    ("aletheia_forensis.policy.build", "persist_policy_snapshot", "build_policy_snapshot"),
]

for mod, persist_name, build_name in candidates:
    try:
        m = __import__(mod, fromlist=["*"])
    except Exception:
        continue
    if persist_name and hasattr(m, persist_name):
        persist_fn = getattr(m, persist_name)
    if build_name and hasattr(m, build_name):
        build_fn = getattr(m, build_name)
    if persist_fn or build_fn:
        break

if persist_fn is None and build_fn is None:
    raise SystemExit(
        "ERROR: could not locate policy snapshot builder/persist functions.\n"
        "Run: rg -n \"def (build|persist)_policy_snapshot\" -S src/aletheia_forensis/policy src/aletheia_forensis\n"
        "and paste the results."
    )

# Build new snapshot (preferred), then persist it.
new_obj = None
if build_fn is not None:
    # Build fn may accept either a dict or structured args; try dict first.
    try:
        new_obj = build_fn(policy=old_obj2["policy"])  # type: ignore
    except TypeError:
        # try passing the whole record
        new_obj = build_fn(policy_snapshot=old_obj2)  # type: ignore
else:
    # If no builder, persistence function might build internally.
    new_obj = old_obj2

if persist_fn is not None:
    try:
        out_path = persist_fn(repo_root=REPO, policy_snapshot=new_obj)  # type: ignore
    except TypeError:
        # alternate signature: (root_config_dir=..., policy_snapshot=...)
        out_path = persist_fn(root_config_dir=REPO / "config", policy_snapshot=new_obj)  # type: ignore

    print("NEW_POLICY_SNAPSHOT_PATH:", str(out_path))
    # Also print the id if present
    try:
        o = json.loads(Path(out_path).read_text(encoding="utf-8"))
        print("NEW_POLICY_SNAPSHOT_ID:", o.get("policy_snapshot_id"))
    except Exception:
        pass
else:
    raise SystemExit("ERROR: found build_policy_snapshot but not persist_policy_snapshot")
