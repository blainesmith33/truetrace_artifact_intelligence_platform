from __future__ import annotations

import json
from pathlib import Path

report_path = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json")
out_path = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/work/duplicate_filehash_groups.txt")

report = json.loads(report_path.read_text(encoding="utf-8"))

dupes = [f for f in report.get("findings", []) if f.get("finding_code") == "DUPLICATE_CONTENT"]

def extract_file_hash_and_paths(expl: str) -> tuple[str | None, list[str]]:
    # explanation format in dev_diagnosis_test:
    # "Same file_hash detected at multiple paths.\nfile_hash: <hash>\npaths:\n - <p1>\n - <p2>..."
    h = None
    paths: list[str] = []
    for line in expl.splitlines():
        line = line.rstrip("\n")
        if line.startswith("file_hash:"):
            h = line.split("file_hash:", 1)[1].strip()
        elif line.startswith(" - "):
            paths.append(line[3:])
    return h, paths

lines: list[str] = []
for f in dupes:
    expl = f.get("explanation", "")
    if not isinstance(expl, str):
        continue
    h, paths = extract_file_hash_and_paths(expl)
    if not h or len(paths) < 2:
        continue
    lines.append(f"{h} :: {len(paths)} paths")
    for p in sorted(paths):
        lines.append(f"  - {p}")
    lines.append("")

out_path.parent.mkdir(parents=True, exist_ok=True)
out_path.write_text("\n".join(lines), encoding="utf-8")

print("WROTE:", out_path)
print("DUP_GROUPS:", len(dupes))
