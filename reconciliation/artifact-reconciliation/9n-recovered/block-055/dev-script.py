from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict

from aletheia_forensis.safety.from_correction_plan import build_safety_bundle_from_correction_plan

REPO = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")

PLAN_PATH = Path(
    "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/plans/correction_plans/blake3/"
    "blake3_089b843d43ddd7e5b1af930bf0129fa3c797c7416f76ec2fcc4dcf05f353a0a7.json"
)

POLICY_ID = "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1"
EVIDENCE_ID = "blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec"
TOOLCHAIN_ID = "blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6"

def load_json(p: Path) -> Dict[str, Any]:
    return json.loads(p.read_text("utf-8"))

plan = load_json(PLAN_PATH)

bundle = build_safety_bundle_from_correction_plan(
    correction_plan=plan,
    evidence_snapshot_id=EVIDENCE_ID,
    policy_snapshot_id=POLICY_ID,
    toolchain_manifest_id=TOOLCHAIN_ID,
)

sp = bundle.safety_plan
dr = bundle.dry_run_report
ar = bundle.approval_request

print("safety_plan type:", type(sp))
print("safety_plan keys:", sorted(sp.keys()))
print("safety_plan id-like fields:")
for k in ("artifact_id","safety_plan_id","plan_id","id","approval_request_id","dry_run_report_id"):
    if k in sp:
        print(f" - {k}: {sp.get(k)!r}")

print("dry_run_report artifact_id:", dr.get("artifact_id"))
print("approval_request artifact_id:", ar.get("artifact_id"))

print("────────────────────────────────────────────────────────")
print("SAFETY_PLAN_JSON")
print(json.dumps(sp, indent=2, sort_keys=True))
