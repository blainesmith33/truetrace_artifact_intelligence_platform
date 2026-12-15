from __future__ import annotations

import json
from pathlib import Path

p = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3/blake3:0667b774a90b8f30b2cd6133e2609290563ba4f82f865a8ee6d826ea261b23fa.json")
d = json.loads(p.read_text(encoding="utf-8"))

print("path:", p)
print("quality_object_id:", d.get("quality_object_id"))
print("policy_snapshot_id:", d.get("policy_snapshot_id"))
print("evidence_snapshot_id:", d.get("evidence_snapshot_id"))
print("evidence_ids:", d.get("evidence_ids"))
print("pq:", d.get("pq"))
print("ec:", d.get("ec"))

env = d.get("determinism_envelope") or {}
print("determinism_envelope.policy_snapshot_id:", env.get("policy_snapshot_id"))

# Optional diagnostics if present
print("penalties_applied:", d.get("penalties_applied"))
print("reasons:", d.get("reasons"))
print("signals:", d.get("signals"))
