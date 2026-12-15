import json
from pathlib import Path

from aletheia_forensis.safety.build import build_approval_record
from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.runners.correction_apply import apply_correction_plan_with_approval

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
evidence_store_root = repo_root / "evidence_store"
media_root = Path("/run/media/deck/20 TB/diagnosis_test")

# Inputs you already produced
plan_path = evidence_store_root / "plans" / "correction_plans" / "blake3" / "blake3_e7c60c90346615a716bc99e760927c250273c5aaac70861050b55694ab9a6340.json"
dry_run_path = evidence_store_root / "reports" / "correction_dry_run" / "blake3" / "blake3_8e8e35173706b2a48279b23c6a97a6cd59b9b19f4aaa5f44c4fda95163121e51.json"
approval_request_path = evidence_store_root / "reports" / "safety_bundle" / "blake3" / "blake3:b0b7b6d8f152665ca6b14e206bafa5af3bf0252c47d25f742c603151b261eb2a.approval_request.json"
file_location_index_path = evidence_store_root / "location_index" / "blake3" / "85" / "blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df.json"

plan = json.loads(plan_path.read_text("utf-8"))
dry = json.loads(dry_run_path.read_text("utf-8"))
req = json.loads(approval_request_path.read_text("utf-8"))
loc = json.loads(file_location_index_path.read_text("utf-8"))

# Build a schema-valid approval record (this is the human “yes”)
approval_record = build_approval_record(
    evidence_snapshot_id=req["evidence_snapshot_id"],
    policy_snapshot_id=req["policy_snapshot_id"],
    approval_request_id=req["artifact_id"],
    plan_ids=req["plan_ids"],
    decision="APPROVED",
    human_identity="LOCAL_OPERATOR:deck@steamdeck",
    stop_state="RESOLVED",
    toolchain_manifest_id=req.get("toolchain_manifest_id"),
    notes="ApprovalRecord generated for executor wiring test (expect SKIP for MARK_REDUNDANT).",
)

out_dir = evidence_store_root / "reports" / "safety_bundle" / "blake3"
out_dir.mkdir(parents=True, exist_ok=True)
approval_record_path = out_dir / f"{approval_record['artifact_id']}.approval_record.json"
approval_record_path.write_bytes(canonical_json_bytes(approval_record) + b"\n")

print("WROTE_APPROVAL_RECORD", approval_record_path)

# Apply (will execute only PROPOSE_RENAME/PROPOSE_MOVE; MARK_REDUNDANT will be skipped)
report = apply_correction_plan_with_approval(
    correction_plan=plan,
    dry_run_report=dry,
    approval_record=approval_record,
    file_location_index=loc,
    media_root=media_root,
    evidence_store_root=evidence_store_root,
)

print("APPLY_REPORT_ID", report.get("report_id"))
print("APPLY_STATUS", report.get("status"))
print("APPLY_STOP_STATE", report.get("stop_state"))
print("APPLIED_COUNT", len(report.get("applied") or []))
print("SKIPPED_COUNT", len(report.get("skipped") or []))
print("ERRORS_COUNT", len(report.get("errors") or []))
