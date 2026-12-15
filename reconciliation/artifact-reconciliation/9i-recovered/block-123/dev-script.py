import json
from pathlib import Path

snap = "<NEW_EVIDENCE_SNAPSHOT_ID>"
root = Path("evidence_store/objects/blake3")

count = 0
for p in root.glob("*.json"):
    obj = json.loads(p.read_text())
    if obj.get("schema_version") == "EvidenceObjectSchema:1" and obj.get("evidence_snapshot_id") == snap:
        count += 1

print("EVIDENCE OBJECT COUNT:", count)
