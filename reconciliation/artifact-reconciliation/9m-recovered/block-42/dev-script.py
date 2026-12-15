import json
from pathlib import Path

from aletheia_forensis.safety.from_correction_plan import build_safety_bundle_from_correction_plan
from aletheia_forensis.util.canonical_json import canonical_json_bytes

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
plan_path = repo_root / "evidence_store" / "plans" / "correction_plans" / "blake3" / "blake3_e7c60c90346615a716bc99e760927c250273c5aaac70861050b55694ab9a6340.json"

plan = json.loads(plan_path.read_text("utf-8"))

bundle = build_safety_bundle_from_correction_plan(
    correction_plan=plan,
    policy_snapshot_id=plan["policy_snapshot_id"],
    toolchain_manifest_id=plan["toolchain_manifest_id"],
)

# Print bundle to stdout (authoritative artifacts)
print(json.dumps(bundle, indent=2))

# Also persist alongside existing safety_bundle artifacts (3 files).
out_dir = repo_root / "evidence_store" / "reports" / "safety_bundle" / "blake3"
out_dir.mkdir(parents=True, exist_ok=True)

for art in bundle:
    aid = art["artifact_id"]
    suffix = {
        "SafetyPlan": ".safety_plan.json",
        "DryRunReport": ".dry_run.json",
        "ApprovalRequest": ".approval_request.json",
    }[art["artifact_type"]]
    p = out_dir / f"{aid}{suffix}"
    p.write_bytes(canonical_json_bytes(art) + b"\n")
    print("WROTE", p)
