from __future__ import annotations

import json
from pathlib import Path

REPO = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
STORE = REPO / "evidence_store"

def is_toolchain_manifest(o: object) -> bool:
    return isinstance(o, dict) and o.get("schema_version") in ("ToolchainManifestSchema:1", "ToolchainManifestSchema_1")

cands: list[Path] = []
for root in [STORE / "artifacts", STORE / "objects", STORE / "snapshots"]:
    if root.exists():
        cands.extend([p for p in root.rglob("*.json") if p.is_file()])

# newest-first
cands.sort(key=lambda p: p.stat().st_mtime, reverse=True)

for p in cands:
    try:
        o = json.loads(p.read_text("utf-8"))
    except Exception:
        continue
    if is_toolchain_manifest(o):
        tid = str(o.get("toolchain_manifest_id") or o.get("artifact_id") or "")
        print("TOOLCHAIN_MANIFEST_FOUND")
        print("path:", p)
        print("toolchain_manifest_id:", tid)
        raise SystemExit(0)

print("TOOLCHAIN_MANIFEST_NOT_FOUND")
raise SystemExit(2)
