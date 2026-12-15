import json
from pathlib import Path

from aletheia_forensis.safety.from_correction_plan import build_safety_bundle_from_correction_plan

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

def show(name, obj):
    print(name, "keys:", ", ".join(sorted(obj.keys())))
    # also print likely id fields if present
    for k in sorted(obj.keys()):
        if k.endswith("_id") or k.endswith("_hash"):
            print(" ", k, "=", obj[k])

show("safety_plan", bundle.safety_plan)
show("dry_run_report", bundle.dry_run_report)
show("approval_request", bundle.approval_request)
