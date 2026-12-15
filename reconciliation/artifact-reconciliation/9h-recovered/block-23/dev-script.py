from __future__ import annotations

import json
from pathlib import Path

paths = [
    Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3/blake3:197c622e49d2436ba1b08fffcaeec9ec9080534d2fa0e9282de2d15c6ea2d69b.json"),
    Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3/blake3:c045efcd7972b0362671d0dd3a59becefdd3a0b9e9278511b56141ad144cfe1f.json"),
    Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3/blake3:41a59bbdf43cd77f8a21fab1708f9852fd0811bf0f390a242eea119a774fa549.json"),
]

for p in paths:
    d = json.loads(p.read_text(encoding="utf-8"))
    print("----")
    print("quality_object_id:", d.get("quality_object_id"))
    print("schema_version:", d.get("schema_version"))
    print("evidence_ids:", d.get("evidence_ids"))
    print("evidence_snapshot_id:", d.get("evidence_snapshot_id"))
    print("policy_snapshot_id:", d.get("policy_snapshot_id"))
    print("pq:", d.get("pq"))
    print("ec:", d.get("ec"))
    print("safety_disposition:", d.get("safety_disposition"))
