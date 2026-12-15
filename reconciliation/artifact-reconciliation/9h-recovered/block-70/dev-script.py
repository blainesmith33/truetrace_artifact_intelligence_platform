from __future__ import annotations
import json
from pathlib import Path

for p in sorted(Path(".").glob("blake3_*.json")):
    d = json.loads(p.read_text(encoding="utf-8"))
    print("----", p.name)
    print("quality_object_id:", d.get("quality_object_id"))
    print("evidence_ids:", d.get("evidence_ids"))
    print("policy_snapshot_id:", d.get("policy_snapshot_id"))
    print("evidence_snapshot_id:", d.get("evidence_snapshot_id"))
    print("pq:", d.get("pq"), "ec:", d.get("ec"))
    print("ec_penalties_applied:", d.get("ec_penalties_applied"))
    print("ec_reasons:", d.get("ec_reasons"))
