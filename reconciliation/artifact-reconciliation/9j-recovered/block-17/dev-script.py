from pathlib import Path

from aletheia_forensis.toolchain.build import build_toolchain_manifest
from aletheia_forensis.toolchain.persist import persist_toolchain_manifest

policy_snapshot_id = "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1"

tools = [
    {
        "name": "ffprobe",
        "version_string": "unknown",
        "binary_hash": "blake3:" + ("0" * 64),
        "config_hash": None,
    }
]

m = build_toolchain_manifest(
    policy_snapshot_id=policy_snapshot_id,
    tools=tools,
)

p = persist_toolchain_manifest(
    root_evidence_dir=Path("evidence_store"),
    toolchain_manifest=m,
)

print(m["toolchain_manifest_id"])
print(p.as_posix())
