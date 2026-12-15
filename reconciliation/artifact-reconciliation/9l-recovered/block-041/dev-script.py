import json
from pathlib import Path

p = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/correction_dry_run/blake3/blake3_e450b6b4004a512b4a2bd0139b753d7d22b57bbd42760cb3dd46e3cbae9d605e.json")
obj = json.loads(p.read_text(encoding="utf-8"))

keys = ["artifact_id", "stop_state", "would_happen", "approval_request_allowed", "notes"]
print(json.dumps({k: obj.get(k) for k in keys}, indent=2, sort_keys=True))
