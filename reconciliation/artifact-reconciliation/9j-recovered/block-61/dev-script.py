import json
from pathlib import Path

from aletheia_forensis.safety.from_correction_plan import build_safety_bundle_from_correction_plan
from aletheia_forensis.util.atomic_write import write_json_atomic

plan_path = Path("evidence_store/plans/correction_plans/blake3/blake3_ab753515e62b8292c24f4874ea10ecad908ff37795266471815ab006ca8a0d7f.json")
cp = json.loads(plan_path.read_text(encoding="utf-8"))

# Use the plan’s own binding (authoritative) — don’t override.
out = build_safety_bundle_from_correction_plan(
    correction_plan=cp,
    evidence_snapshot_id=cp["evidence_snapshot_ids"][0],
    policy_snapshot_id=cp["policy_snapshot_id"],
    toolchain_manifest_id=cp["toolchain_manifest_id"],
)

# Persist to a simple, explicit location (small writes).
root = Path("evidence_store") / "reports" / "safety_bundle" / "blake3"
root.mkdir(parents=True, exist_ok=True)

safety_plan_id = out.safety_plan["plan_id"]
dry_id = out.dry_run_report["artifact_id"]
approval_id = out.approval_request["artifact_id"]

p_plan = root / f"{safety_plan_id.replace(':','_')}.safety_plan.json"
p_dry  = root / f"{dry_id.replace(':','_')}.dry_run.json"
p_appr = root / f"{approval_id.replace(':','_')}.approval_request.json"

write_json_atomic(p_plan, out.safety_plan)
write_json_atomic(p_dry, out.dry_run_report)
write_json_atomic(p_appr, out.approval_request)

print("SAFETY_PLAN_ID=", safety_plan_id)
print("DRY_RUN_REPORT_ID=", dry_id)
print("APPROVAL_REQUEST_ID=", approval_id)
print("WROTE=", str(p_plan))
print("WROTE=", str(p_dry))
print("WROTE=", str(p_appr))
