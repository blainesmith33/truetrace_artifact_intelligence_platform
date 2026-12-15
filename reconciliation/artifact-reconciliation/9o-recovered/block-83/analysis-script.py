from __future__ import annotations
import json
from pathlib import Path

report_path = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json")
report = json.loads(report_path.read_text(encoding="utf-8"))

epis = [f for f in report.get("findings", []) if f.get("finding_code") == "POSSIBLE_EPISODIC_CONTENT"]
print("EPISODIC_FINDINGS:", len(epis))
if not epis:
    raise SystemExit(0)

f0 = epis[0]
refs = f0.get("authoritative_refs", [])
print("EPISODIC_REF_COUNT:", len(refs))

# Show first 25 refs
for oid in refs[:25]:
    print(" -", oid)

# Optional: quick sanity — does the explanation contain many lines?
expl = f0.get("explanation", "")
if isinstance(expl, str):
    lines = expl.splitlines()
    print("EXPLANATION_LINES:", len(lines))
