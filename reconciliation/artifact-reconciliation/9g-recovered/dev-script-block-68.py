from __future__ import annotations

import json
from pathlib import Path
from types import SimpleNamespace
from typing import Any, Dict, List

from aletheia_forensis.quality.build import build_quality_object
from aletheia_forensis.quality.persist import persist_quality_object
from aletheia_forensis.quality.schema import QUALITY_SCHEMA_VERSION

REPO = Path(".").resolve()
EVIDENCE_STORE = (REPO / "evidence_store").resolve()

POLICY_PATH = REPO / "config/policies/snapshots/blake3/blake3_9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1.json"
EVIDENCE_OBJECT_IDS = [
    "blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811",
    "blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9",
    "blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a",
]

def load_json_by_id(root: Path, artifact_id: str) -> Dict[str, Any]:
    matches = list(root.rglob(f"{artifact_id}.json"))
    if not matches:
        raise SystemExit(f"ERROR: could not find JSON for {artifact_id} under {root}")
    matches.sort(key=lambda p: (len(str(p)), str(p)))
    return json.loads(matches[0].read_text(encoding="utf-8"))

def dict_to_ns(x: Any) -> Any:
    if isinstance(x, dict):
        return SimpleNamespace(**{k: dict_to_ns(v) for k, v in x.items()})
    if isinstance(x, list):
        return [dict_to_ns(v) for v in x]
    return x

if not POLICY_PATH.exists():
    raise SystemExit(f"ERROR: missing policy snapshot file: {POLICY_PATH}")

policy_snapshot = json.loads(POLICY_PATH.read_text(encoding="utf-8"))
policy_snapshot_id = policy_snapshot.get("policy_snapshot_id")
if not isinstance(policy_snapshot_id, str) or not policy_snapshot_id:
    raise SystemExit("ERROR: policy snapshot missing/invalid policy_snapshot_id")

out_paths: List[Path] = []

for oid in EVIDENCE_OBJECT_IDS:
    ev_dict = load_json_by_id(EVIDENCE_STORE, oid)

    evidence_object_id = ev_dict.get("evidence_object_id")
    evidence_snapshot_id = ev_dict.get("evidence_snapshot_id")
    if not isinstance(evidence_object_id, str) or not evidence_object_id:
        raise SystemExit(f"ERROR: {oid}: missing/invalid evidence_object_id")
    if not isinstance(evidence_snapshot_id, str) or not evidence_snapshot_id:
        raise SystemExit(f"ERROR: {oid}: missing/invalid evidence_snapshot_id")

    # Attribute view for PQ/EC signal extraction.
    ev_obj = dict_to_ns(ev_dict)

    determinism_envelope: Dict[str, Any] = {
        "file_hash": ev_dict.get("file_hash"),
        "extractor_binary_hash": ev_dict.get("extractor_binary_hash"),
        "extractor_config_hash": ev_dict.get("extractor_config_hash"),
        "schema_version": QUALITY_SCHEMA_VERSION,
        "policy_snapshot_id": policy_snapshot_id,
        "evidence_snapshot_id": evidence_snapshot_id,
        "model_hash": None,
        "advisory_retrieval_set_id": None,
    }

    qo = build_quality_object(
        evidence_object=ev_obj,
        evidence_object_id=evidence_object_id,
        evidence_snapshot_id=evidence_snapshot_id,
        policy_snapshot_id=policy_snapshot_id,
        policy_snapshot=policy_snapshot,
        determinism_envelope=determinism_envelope,
    )

    p = persist_quality_object(root_evidence_dir=EVIDENCE_STORE, quality_object=qo)
    out_paths.append(p)

print("POLICY_SNAPSHOT_PATH:", str(POLICY_PATH))
print("QUALITY_OBJECT_PATHS:")
for p in out_paths:
    print(" -", str(p))
