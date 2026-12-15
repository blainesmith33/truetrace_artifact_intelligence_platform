import json
from pathlib import Path
from aletheia_forensis.safety.from_correction_plan import build_safety_bundle_from_correction_plan

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
plan_path = repo_root / "evidence_store" / "plans" / "correction_plans" / "blake3" / "blake3_e7c60c90346615a716bc99e760927c250273c5aaac70861050b55694ab9a6340.json"
plan = json.loads(plan_path.read_text("utf-8"))
evidence_snapshot_id = plan["evidence_snapshot_ids"][0]

def ids_once():
    b = build_safety_bundle_from_correction_plan(
        correction_plan=plan,
        policy_snapshot_id=plan["policy_snapshot_id"],
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=plan["toolchain_manifest_id"],
    )
    return {
        "safety_plan.plan_id": b.safety_plan.get("plan_id"),
        "dry_run_report.artifact_id": b.dry_run_report.get("artifact_id"),
        "approval_request.artifact_id": b.approval_request.get("artifact_id"),
        "approval_request.created_utc": b.approval_request.get("created_utc"),
        "dry_run_report.created_utc": b.dry_run_report.get("created_utc"),
    }

a = ids_once()
b = ids_once()

print("RUN_A:")
for k in sorted(a.keys()):
    print(" ", k, "=", a[k])
print("RUN_B:")
for k in sorted(b.keys()):
    print(" ", k, "=", b[k])

print("SAME_IDS:",
      a["safety_plan.plan_id"] == b["safety_plan.plan_id"]
      and a["dry_run_report.artifact_id"] == b["dry_run_report.artifact_id"]
      and a["approval_request.artifact_id"] == b["approval_request.artifact_id"])
