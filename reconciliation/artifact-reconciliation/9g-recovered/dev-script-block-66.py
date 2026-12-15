from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List
from types import SimpleNamespace

from aletheia_forensis.runners.quality_snapshot import run_quality_snapshot

REPO = Path(".").resolve()
EVIDENCE_STORE = (REPO / "evidence_store").resolve()

POLICY_PATH = REPO / "config/policies/snapshots/blake3/blake3_9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1.json"
EVIDENCE_OBJECT_IDS = [
    "blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811",
    "blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9",
    "blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a",
]

def dict_to_ns(x: Any) -> Any:
    if isinstance(x, dict):
        return SimpleNamespace(**{k: dict_to_ns(v) for k, v in x.items()})
    if isinstance(x, list):
        return [dict_to_ns(v) for v in x]
    return x

def load_json_by_id(root: Path, artifact_id: str) -> Dict[str, Any]:
    matches = list(root.rglob(f"{artifact_id}.json"))
    if not matches:
        raise SystemExit(f"ERROR: could not find JSON for {artifact_id} under {root}")
    matches.sort(key=lambda p: (len(str(p)), str(p)))
    return json.loads(matches[0].read_text(encoding="utf-8"))

if not POLICY_PATH.exists():
    raise SystemExit(f"ERROR: missing policy snapshot file: {POLICY_PATH}")

policy_obj = json.loads(POLICY_PATH.read_text(encoding="utf-8"))

# Load dicts, then wrap to attribute objects expected by quality code.
evidence_dicts: List[Dict[str, Any]] = [load_json_by_id(EVIDENCE_STORE, oid) for oid in EVIDENCE_OBJECT_IDS]
evidence_objects = [dict_to_ns(d) for d in evidence_dicts]

out_paths = run_quality_snapshot(
    root_evidence_dir=EVIDENCE_STORE,
    policy_snapshot=policy_obj,
    evidence_objects=evidence_objects,
)

print("POLICY_SNAPSHOT_PATH:", str(POLICY_PATH))
print("QUALITY_SNAPSHOT_OUTPUTS:")
for p in out_paths:
    print(" -", str(p))
