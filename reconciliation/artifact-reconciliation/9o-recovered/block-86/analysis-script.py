from __future__ import annotations
import json
from pathlib import Path

report_path = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json")
out_path = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/work/episodic_candidates_paths.txt")

report = json.loads(report_path.read_text(encoding="utf-8"))
epis = [f for f in report.get("findings", []) if f.get("finding_code") == "POSSIBLE_EPISODIC_CONTENT"]
if not epis:
    out_path.write_text("", encoding="utf-8")
    print("WROTE:", out_path, "(no episodic finding)")
    raise SystemExit(0)

expl = epis[0].get("explanation", "")
paths = []
if isinstance(expl, str):
    for line in expl.splitlines():
        # explanation lines look like: " - <oid> | <reason> | <path>"
        if line.startswith(" - ") and " | " in line:
            parts = line[3:].split(" | ")
            if len(parts) == 3:
                paths.append(parts[2])

paths = sorted(set(paths))
out_path.write_text("\n".join(paths) + "\n", encoding="utf-8")
print("WROTE:", out_path)
print("EPISODIC_PATHS:", len(paths))
