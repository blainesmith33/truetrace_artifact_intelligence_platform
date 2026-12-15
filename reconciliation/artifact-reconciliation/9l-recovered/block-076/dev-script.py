from __future__ import annotations

from pathlib import Path
from blake3 import blake3

from aletheia_forensis.toolchain.build import build_toolchain_manifest
from aletheia_forensis.toolchain.persist import persist_toolchain_manifest

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
root_evidence_dir = repo_root / "evidence_store"

policy_snapshot_id = "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1"

def bh(tag: str) -> str:
    # Deterministic dev harness binary hash (schema requires blake3:<64hex>)
    return "blake3:" + blake3(tag.encode("utf-8")).hexdigest()

tools = [
    {"name": "python",  "binary_hash": bh("python:dev_harness"),  "config_hash": None},
    {"name": "ffprobe", "binary_hash": bh("ffprobe:dev_harness"), "config_hash": None},
]

manifest = build_toolchain_manifest(policy_snapshot_id=policy_snapshot_id, tools=tools)
out_path = persist_toolchain_manifest(root_evidence_dir=root_evidence_dir, toolchain_manifest=manifest)

print(manifest["toolchain_manifest_id"])
print(str(out_path))
