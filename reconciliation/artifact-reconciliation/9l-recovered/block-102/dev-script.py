from __future__ import annotations
import json
from pathlib import Path

repo_root = Path(".").resolve()
evidence_snapshot_id = "blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec"
snap_path = repo_root / "evidence_store" / "snapshots" / "blake3" / ("blake3_" + evidence_snapshot_id.split(":",1)[1] + ".json")
snap = json.loads(snap_path.read_text("utf-8"))

print("SNAPSHOT_FILE_COUNT:", len(snap.get("files") or []))
for f in (snap.get("files") or []):
    if isinstance(f, dict):
        print(" - file_id:", f.get("file_id"), "byte_size:", f.get("byte_size"))
