from pathlib import Path
import subprocess
from blake3 import blake3

from aletheia_forensis.toolchain.build import build_toolchain_manifest
from aletheia_forensis.toolchain.persist import persist_toolchain_manifest

repo_root = Path(".").resolve()
root_evidence_dir = repo_root / "evidence_store"

policy_snapshot_id = "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1"

def version(cmd):
    return subprocess.check_output(cmd, stderr=subprocess.STDOUT).decode().strip()

def bh(tag: str) -> str:
    return "blake3:" + blake3(tag.encode()).hexdigest()

python_version = version(["python3", "--version"])
ffprobe_version = version(["ffprobe", "-version"]).splitlines()[0]

tools = [
    {
        "name": "python",
        "version_string": python_version,
        "binary_hash": bh("python:"+python_version),
        "config_hash": None,
    },
    {
        "name": "ffprobe",
        "version_string": ffprobe_version,
        "binary_hash": bh("ffprobe:"+ffprobe_version),
        "config_hash": None,
    },
]

manifest = build_toolchain_manifest(
    policy_snapshot_id=policy_snapshot_id,
    tools=tools,
)

out = persist_toolchain_manifest(
    root_evidence_dir=root_evidence_dir,
    toolchain_manifest=manifest,
)

print("toolchain_manifest_id:", manifest["toolchain_manifest_id"])
print("persisted_at:", out)
