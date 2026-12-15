from __future__ import annotations

import json
from pathlib import Path
from collections import Counter

# Existing doctor report (no re-scan)
report_path = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json")

out_path = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/work/dev_diagnosis_summary.json")

report = json.loads(report_path.read_text(encoding="utf-8"))

findings = report.get("findings", [])

codes = [f.get("finding_code") for f in findings if isinstance(f.get("finding_code"), str)]
counter = Counter(codes)

summary = {
    "schema": "dev_diagnosis_summary_v1",
    "doctor_report_id": report.get("doctor_report_id"),
    "evidence_snapshot_id": report.get("evidence_snapshot_id"),
    "policy_snapshot_id": report.get("policy_snapshot_id"),
    "total_findings": len(findings),
    "finding_categories": sorted(set(codes)),
    "counts_by_category": dict(sorted(counter.items())),
}

out_path.parent.mkdir(parents=True, exist_ok=True)
out_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")

print("WROTE:", out_path)
print("TOTAL_FINDINGS:", summary["total_findings"])
print("COUNTS_BY_CATEGORY:", summary["counts_by_category"])
