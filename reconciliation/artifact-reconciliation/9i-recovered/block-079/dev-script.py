import json
from pathlib import Path

root = Path("evidence_store/objects/blake3")
snap = "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954"

count = 0
for p in root.glob("*.json"):
    obj = json.loads(p.read_text())
    if obj.get("schema_version") == "EvidenceObjectSchema:1" and obj.get("evidence_snapshot_id") == snap:
        count += 1

print("EVIDENCE OBJECT COUNT:", count)
