import json
from pathlib import Path

from aletheia_forensis.safety.from_correction_plan import build_safety_bundle_from_correction_plan
from aletheia_forensis.util.canonical_json import canonical_json_bytes

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
plan_path = repo_root / "evidence_store" / "plans" / "correction_plans" / "blake3" / "blake3_e7c60c90346615a716bc99e760927c250273c5aaac70861050b55694ab9a6340.json"

plan = json.loads(plan_path.read_text("utf-8"))
evidence_snapshot_id = plan["evidence_snapshot_ids"][0]

bundle = build_safety_bundle_from_correction_plan(
    correction_plan=plan,
    policy_snapshot_id=plan["policy_snapshot_id"],
    evidence_snapshot_id=evidence_snapshot_id,
    toolchain_manifest_id=plan["toolchain_manifest_id"],
)

out_dir = repo_root / "evidence_store" / "reports" / "safety_bundle" / "blake3"
out_dir.mkdir(parents=True, exist_ok=True)

items = [
    ("SafetyPlan", bundle.safety_plan, "plan_id", ".safety_plan.json"),
    ("DryRunReport", bundle.dry_run_report, "artifact_id", ".dry_run.json"),
    ("ApprovalRequest", bundle.approval_request, "artifact_id", ".approval_request.json"),
]

for name, obj, id_key, suffix in items:
    if id_key not in obj:
        raise KeyError(f"{name} missing {id_key}; keys={sorted(obj.keys())}")
    aid = obj[id_key]
    p = out_dir / f"{aid}{suffix}"
    p.write_bytes(canonical_json_bytes(obj) + b"\n")
    print("WROTE", p)

print("OK")
