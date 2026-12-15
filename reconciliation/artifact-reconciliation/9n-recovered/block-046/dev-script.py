from __future__ import annotations

import json
from pathlib import Path

from aletheia_forensis.safety import validate as safety_validate
from aletheia_forensis.safety import build as safety_build
from aletheia_forensis.runners.correction_apply import apply_correction_plan_with_approval

REPO = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
EVIDENCE_STORE = REPO / "evidence_store"
MEDIA_ROOT = Path("/run/media/deck/20 TB/diagnosis_test")

PLAN_PATH = Path(
    "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/plans/correction_plans/blake3/"
    "blake3_1ccd270b755401b6b44fadc9b659762e9caa96cb1dd9845c8ec96f672c723e6c.json"
)
DRY_RUN_REPORT_PATH = Path(
    "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/safety_bundle/blake3/"
    "blake3_e3dd234a332b44da0525b9525e38a3f566cf9f07d26316fe1cbad7bd7a9c4b6c.dry_run.json"
)
APPROVAL_REQUEST_PATH = Path(
    "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/safety_bundle/blake3/"
    "blake3_21ccc42d9115e7bfc826dcc23387fd5d5a3205ad10b2c87c3bb6f9499a744495.approval_request.json"
)

FILE_LOCATION_INDEX_ID = "blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df"

def load_json(p: Path) -> dict:
    return json.loads(p.read_text("utf-8"))

def validate_approval_record(obj: dict) -> None:
    fn = getattr(safety_validate, "validate_approval_record_strict", None)
    if callable(fn):
        fn(obj)
        return
    fn = getattr(safety_validate, "validate_safety_artifact", None)
    if callable(fn):
        fn(obj)
        return
    raise RuntimeError("No safety approval record validator available")

plan = load_json(PLAN_PATH)
dry = load_json(DRY_RUN_REPORT_PATH)
req = load_json(APPROVAL_REQUEST_PATH)

plan_id = str(plan.get("plan_id") or "")
if not plan_id.startswith("blake3:"):
    raise SystemExit("plan missing/invalid plan_id")

# Derive required ids
policy_snapshot_id = str(plan.get("policy_snapshot_id") or "")
evidence_ids = plan.get("evidence_snapshot_ids") or []
if not (isinstance(evidence_ids, list) and evidence_ids and isinstance(evidence_ids[0], str)):
    raise SystemExit("plan missing evidence_snapshot_ids")
evidence_snapshot_id = evidence_ids[0]

toolchain_manifest_id = str(plan.get("toolchain_manifest_id") or "")
if not toolchain_manifest_id.startswith("blake3:"):
    raise SystemExit("plan missing/invalid toolchain_manifest_id")

req_id = str(req.get("artifact_id") or "")
if not req_id.startswith("blake3:"):
    raise SystemExit("approval_request missing/invalid artifact_id")

# Load FileLocationIndex object (executor requires it to resolve a specific instance)
shard = FILE_LOCATION_INDEX_ID.split(":", 1)[1][:2]
IDX_PATH = REPO / "evidence_store" / "location_index" / "blake3" / shard / f"{FILE_LOCATION_INDEX_ID}.json"
idx = load_json(IDX_PATH)

print("STEP: build APPROVED SafetyApprovalRecord (operator-simulated)")
approval = safety_build.build_approval_record(
    evidence_snapshot_id=evidence_snapshot_id,
    policy_snapshot_id=policy_snapshot_id,
    approval_request_id=req_id,
    plan_ids=[plan_id],
    decision="APPROVED",
    human_identity="operator_local",
    stop_state="RESOLVED",
    toolchain_manifest_id=toolchain_manifest_id,
    notes="DEV_TEST_APPROVAL",
)
validate_approval_record(dict(approval))

approval_id = str(approval.get("artifact_id") or "")
if not approval_id.startswith("blake3:"):
    raise SystemExit("approval record missing/invalid artifact_id")

# Persist immutable approval record
out_dir = EVIDENCE_STORE / "operator_reports"
out_dir.mkdir(parents=True, exist_ok=True)
out_path = out_dir / f"{approval_id.replace(':','_')}.approval_record.json"
data = (json.dumps(approval, sort_keys=True, separators=(",", ":")) + "\n").encode("utf-8")
if out_path.exists():
    if out_path.read_bytes() != data:
        raise SystemExit("IMMUTABILITY VIOLATION: approval record exists with different bytes")
else:
    out_path.write_bytes(data)

print("approval_record_id:", approval_id)
print("approval_record_path:", out_path)
print("────────────────────────────────────────────────────────")

print("STEP: apply_correction_plan_with_approval")
report = apply_correction_plan_with_approval(
    correction_plan=plan,
    dry_run_report=dry,
    approval_record=approval,
    file_location_index=idx,
    media_root=MEDIA_ROOT,
    evidence_store_root=EVIDENCE_STORE,
)
print(json.dumps(report, indent=2))
