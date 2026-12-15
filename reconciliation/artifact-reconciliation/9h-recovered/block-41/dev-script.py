from __future__ import annotations
import json
from pathlib import Path

p = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3")
# pick newest quality object by mtime
latest = max(p.glob("blake3:*.json"), key=lambda x: x.stat().st_mtime)
d = json.loads(latest.read_text(encoding="utf-8"))

print("latest:", latest)
print("ec:", d.get("ec"))
print("ec_penalties_applied:", d.get("ec_penalties_applied"))
print("ec_reasons:", d.get("ec_reasons"))
