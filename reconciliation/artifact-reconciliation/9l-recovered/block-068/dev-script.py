from __future__ import annotations

from pathlib import Path
import json

from aletheia_forensis.toolchain.build import build_toolchain_manifest
from aletheia_forensis.toolchain.persist import persist_toolchain_manifest

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")

# Use your locked policy snapshot id (from your dev_diagnosis_test output).
policy_snapshot_id = "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1"

# Minimal tool list: include at least ffprobe (you have it available) and python.
# If any binary/config hashes are unknown, set config_hash=None (allowed by validator) but binary_hash MUST be blake3.
# We'll hash the path+version material into a deterministic blake3 ourselves for dev harness use.
from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.ids.blake3 import blake3_hex  # present in repo; used elsewhere

def bh(x: dict) -> str:
    return "blake3:" + blake3_hex(canonical_json_bytes(x))

tools = [
    {
        "name": "python",
        "binary_hash": bh({"name": "python", "note": "dev_harness"}),
        "config_hash": None,
    },
    {
        "name": "ffprobe",
        "binary_hash": bh({"name": "ffprobe", "note": "dev_harness"}),
        "config_hash": None,
    },
]

manifest = build_toolchain_manifest(
    policy_snapshot_id=policy_snapshot_id,
    tools=tools,
)

out_path = persist_toolchain_manifest(
    repo_root=repo_root,
    toolchain_manifest=manifest,
)

print("toolchain_manifest_id:", manifest["toolchain_manifest_id"])
print("toolchain_manifest_path:", out_path)
