from __future__ import annotations

from pathlib import Path
from blake3 import blake3

from aletheia_forensis.toolchain.build import build_toolchain_manifest
from aletheia_forensis.toolchain.persist import persist_toolchain_manifest

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
evidence_store_root = repo_root / "evidence_store"

policy_snapshot_id = "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1"

def bh(tag: str) -> str:
    return "blake3:" + blake3(tag.encode("utf-8")).hexdigest()

tools = [
    {"name": "python",  "binary_hash": bh("python:dev_harness"),  "config_hash": None},
    {"name": "ffprobe", "binary_hash": bh("ffprobe:dev_harness"), "config_hash": None},
]

manifest = build_toolchain_manifest(
    policy_snapshot_id=policy_snapshot_id,
    tools=tools,
)

out_path = persist_toolchain_manifest(
    evidence_store_root=evidence_store_root,
    toolchain_manifest=manifest,
)

print("toolchain_manifest_id:", manifest["toolchain_manifest_id"])
print("toolchain_manifest_path:", str(out_path))
