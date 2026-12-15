from __future__ import annotations

import json
from pathlib import Path

from aletheia_forensis.safety.from_correction_plan import build_safety_bundle_from_correction_plan

repo = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
plans_dir = repo / "evidence_store/plans/correction_plans/blake3"

# newest plan by mtime
plan_path = sorted(plans_dir.glob("blake3_*.json"), key=lambda p: p.stat().st_mtime, reverse=True)[0]
plan = json.loads(plan_path.read_text(encoding="utf-8"))

bundle = build_safety_bundle_from_correction_plan(
    correction_plan=plan,
    evidence_snapshot_id="blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954",
    policy_snapshot_id="blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1",
    toolchain_manifest_id="blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe",
)

out_dir = repo / "evidence_store/reports/safety_bundle/blake3"
out_dir.mkdir(parents=True, exist_ok=True)

dry_id = bundle.dry_run_report["artifact_id"].split(":", 1)[1]
sp_id  = bundle.safety_plan["plan_id"].split(":", 1)[1]
apr_id = bundle.approval_request["artifact_id"].split(":", 1)[1]

dry_path = out_dir / f"blake3_{dry_id}.dry_run.json"
sp_path  = out_dir / f"blake3_{sp_id}.safety_plan.json"
apr_path = out_dir / f"blake3_{apr_id}.approval_request.json"

dry_path.write_text(json.dumps(bundle.dry_run_report, indent=2) + "\n", encoding="utf-8")
sp_path.write_text(json.dumps(bundle.safety_plan, indent=2) + "\n", encoding="utf-8")
apr_path.write_text(json.dumps(bundle.approval_request, indent=2) + "\n", encoding="utf-8")

print("INPUT_PLAN_PATH:", plan_path)
print("WROTE_DRY_RUN:", dry_path)
print("WROTE_SAFETY_PLAN:", sp_path)
print("WROTE_APPROVAL_REQUEST:", apr_path)
