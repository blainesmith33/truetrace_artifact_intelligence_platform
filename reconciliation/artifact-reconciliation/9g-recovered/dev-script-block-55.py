from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, Any, List

from aletheia_forensis.runners.quality_snapshot import run_quality_snapshot

EVIDENCE_STORE = Path("evidence_store").resolve()

policy_snapshot_id = "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1"
evidence_object_ids = [
    "blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811",
    "blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9",
    "blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a",
]

def load_json_by_id(root: Path, artifact_id: str) -> Dict[str, Any]:
    # Robust: find "<artifact_id>.json" anywhere under the evidence store.
    matches = list(root.rglob(f"{artifact_id}.json"))
    if not matches:
        raise SystemExit(f"ERROR: could not find JSON for {artifact_id} under {root}")
    if len(matches) > 1:
        # Deterministic pick: shortest path, then lexicographic
        matches.sort(key=lambda p: (len(str(p)), str(p)))
    p = matches[0]
    return json.loads(p.read_text(encoding="utf-8"))

# PolicySnapshot is persisted under repo config, not evidence_store, so search repo root.
repo_root = Path(".").resolve()
policy_matches = list(repo_root.rglob(f"{policy_snapshot_id}.json"))
if not policy_matches:
    raise SystemExit(f"ERROR: could not find PolicySnapshot JSON for {policy_snapshot_id} under {repo_root}")
policy_matches.sort(key=lambda p: (len(str(p)), str(p)))
policy_path = policy_matches[0]
policy_obj = json.loads(policy_path.read_text(encoding="utf-8"))

evidence_objects: List[Dict[str, Any]] = []
for oid in evidence_object_ids:
    evidence_objects.append(load_json_by_id(EVIDENCE_STORE, oid))

out_paths = run_quality_snapshot(
    root_evidence_dir=EVIDENCE_STORE,
    policy_snapshot=policy_obj,
    evidence_objects=evidence_objects,
)

print("POLICY_SNAPSHOT_PATH:", str(policy_path))
print("QUALITY_SNAPSHOT_OUTPUTS:")
for p in out_paths:
    print(" -", str(p))
