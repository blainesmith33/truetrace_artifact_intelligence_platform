from __future__ import annotations

import json, subprocess
from pathlib import Path

REPO = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
PYEXE = REPO / ".venv" / "bin" / "python"

POLICY_ID = "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1"
EVIDENCE_ID = "blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec"
TOOLCHAIN_ID = "blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6"
FILE_LOCATION_INDEX_ID = "blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df"

MEDIA_ROOT = Path("/run/media/deck/20 TB/diagnosis_test")

def run(cmd: list[str]) -> str:
    p = subprocess.run(cmd, text=True, capture_output=True)
    if p.returncode != 0:
        print("STDOUT:\n", p.stdout)
        print("STDERR:\n", p.stderr)
        raise SystemExit(p.returncode)
    return p.stdout

print("STEP: build CorrectionPlan (snapshot runner)")
cmd = [
    str(PYEXE),
    "-m", "aletheia_forensis.runners.dupe_mislabel_snapshot",
    "--repo-root", str(REPO),
    "--policy-snapshot-id", POLICY_ID,
    "--evidence-snapshot-id", EVIDENCE_ID,
    "--toolchain-manifest-id", TOOLCHAIN_ID,
    "--file-location-index-id", FILE_LOCATION_INDEX_ID,
]
plan = json.loads(run(cmd))
items = plan.get("plan_items") or []
moves = [it for it in items if isinstance(it, dict) and it.get("action_type") == "PROPOSE_MOVE"]
marks = [it for it in items if isinstance(it, dict) and it.get("action_type") == "MARK_REDUNDANT"]
print("plan_id:", plan.get("plan_id"))
print("plan_items:", len(items), "MARK_REDUNDANT:", len(marks), "PROPOSE_MOVE:", len(moves))
print("────────────────────────────────────────────────────────")
if moves:
    for it in moves:
        print("PROPOSE_MOVE source_relative_path:", it.get("source_relative_path"))
        print("PROPOSE_MOVE proposed_path:", it.get("proposed_path"))
print("────────────────────────────────────────────────────────")

print("STEP: persist CorrectionPlan immutably (exact bytes)")
from aletheia_forensis.dupe_mislabel.persist import persist_correction_plan_immutable
plan_path = persist_correction_plan_immutable(
    evidence_store_root=REPO / "evidence_store",
    correction_plan=plan,
)
print("plan_path:", plan_path)

print("STEP: build Safety bundle from CorrectionPlan")
from aletheia_forensis.safety.from_correction_plan import build_safety_bundle_from_correction_plan
bundle = build_safety_bundle_from_correction_plan(
    correction_plan=plan,
    evidence_snapshot_id=EVIDENCE_ID,
    policy_snapshot_id=POLICY_ID,
    toolchain_manifest_id=TOOLCHAIN_ID,
)

safety_plan = bundle["safety_plan"]
dry_run = bundle["dry_run_report"]
approval_request = bundle["approval_request"]

print("safety_plan_id:", safety_plan.get("artifact_id"))
print("dry_run_report_id:", dry_run.get("artifact_id"))
print("approval_request_id:", approval_request.get("artifact_id"))

print("safety_plan_path:", bundle["safety_plan_path"])
print("dry_run_report_path:", bundle["dry_run_report_path"])
print("approval_request_path:", bundle["approval_request_path"])
print("DONE: plan + safety bundle persisted")
print("────────────────────────────────────────────────────────")

print("STEP: build APPROVED SafetyApprovalRecord (operator-simulated)")
from aletheia_forensis.safety.build import build_approval_record
approval = build_approval_record(
    evidence_snapshot_id=EVIDENCE_ID,
    policy_snapshot_id=POLICY_ID,
    approval_request_id=str(approval_request.get("artifact_id") or ""),
    plan_ids=[str(plan.get("plan_id") or "")],
    decision="APPROVED",
    human_identity="operator_local",
    stop_state="RESOLVED",
    toolchain_manifest_id=TOOLCHAIN_ID,
    notes="DEV_TEST_APPROVAL",
)

# Validate if validator exists (repo variants)
from aletheia_forensis.safety import validate as safety_validate
v = getattr(safety_validate, "validate_approval_record_strict", None) or getattr(safety_validate, "validate_safety_artifact", None)
if not callable(v):
    raise SystemExit("No approval record validator found in aletheia_forensis.safety.validate")
v(approval)

# Persist approval record (same pattern used by your previous script)
out_path = REPO / "evidence_store" / "operator_reports" / f"blake3_{approval['artifact_id']}.approval_record.json"
out_path.parent.mkdir(parents=True, exist_ok=True)
b = json.dumps(approval, indent=2, sort_keys=True).encode("utf-8")
if out_path.exists():
    if out_path.read_bytes() != b:
        raise SystemExit(f"approval_record path exists with different bytes: {out_path}")
else:
    out_path.write_bytes(b)

print("approval_record_id:", approval.get("artifact_id"))
print("approval_record_path:", out_path)
print("────────────────────────────────────────────────────────")

print("STEP: apply_correction_plan_with_approval")
from aletheia_forensis.runners.correction_apply import apply_correction_plan_with_approval
report = apply_correction_plan_with_approval(
    repo_root=REPO,
    media_root=MEDIA_ROOT,
    correction_plan=plan,
    approval_record=approval,
    file_location_index_id=FILE_LOCATION_INDEX_ID,
)
print(json.dumps(report, indent=2))
