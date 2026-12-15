from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict

from aletheia_forensis.runners.correction_apply import apply_correction_plan_with_approval

REPO = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
EVIDENCE_STORE = REPO / "evidence_store"
MEDIA_ROOT = Path("/run/media/deck/20 TB/diagnosis_test")

PLAN_PATH = Path(
    "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/plans/correction_plans/blake3/"
    "blake3_089b843d43ddd7e5b1af930bf0129fa3c797c7416f76ec2fcc4dcf05f353a0a7.json"
)

# From your persisted safety bundle:
DRY_RUN_REPORT_PATH = Path(
    "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/safety_bundle/blake3/"
    "blake3_f50a73e9ab2e3b7e562e4e0f1c81235f69e8df72b31bc158611849d47385fab9.dry_run.json"
)

# From your last run:
APPROVAL_RECORD_PATH = Path(
    "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/operator_reports/"
    "blake3_69119dd7e9fe616a983a8ffc2827006e33a06f589052122dcf35c7a8d6fc6c14.approval_record.json"
)

FILE_LOCATION_INDEX_ID = "blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df"
IDX_PATH = (
    REPO
    / "evidence_store"
    / "location_index"
    / "blake3"
    / FILE_LOCATION_INDEX_ID.split(":", 1)[1][:2]
    / f"{FILE_LOCATION_INDEX_ID}.json"
)

def load_json(p: Path) -> Dict[str, Any]:
    return json.loads(p.read_text("utf-8"))

correction_plan = load_json(PLAN_PATH)
dry_run_report = load_json(DRY_RUN_REPORT_PATH)
approval_record = load_json(APPROVAL_RECORD_PATH)
file_location_index = load_json(IDX_PATH)

print("PLAN_ID:", correction_plan.get("plan_id"))
print("DRY_RUN_ID:", dry_run_report.get("artifact_id"))
print("APPROVAL_ID:", approval_record.get("artifact_id") or approval_record.get("approval_record_id"))
print("FILE_LOCATION_INDEX_ID:", file_location_index.get("file_location_index_id") or FILE_LOCATION_INDEX_ID)
print("────────────────────────────────────────────────────────")

report = apply_correction_plan_with_approval(
    correction_plan=correction_plan,
    dry_run_report=dry_run_report,
    approval_record=approval_record,
    file_location_index=file_location_index,
    media_root=MEDIA_ROOT,
    evidence_store_root=EVIDENCE_STORE,
)

print("APPLY_REPORT")
print(json.dumps(report, indent=2, sort_keys=True))
