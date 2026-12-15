from __future__ import annotations

import json, subprocess
from pathlib import Path

REPO = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
PYEXE = REPO / ".venv" / "bin" / "python"

POLICY_ID = "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1"
EVIDENCE_ID = "blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec"
TOOLCHAIN_ID = "blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6"
FILE_LOCATION_INDEX_ID = "blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df"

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
print("plan_id:", plan.get("plan_id"))
print("plan_items:", len(plan.get("plan_items") or []))
print("────────────────────────────────────────────────────────")

print("STEP: persist CorrectionPlan immutably (exact bytes)")
from aletheia_forensis.dupe_mislabel.persist import persist_correction_plan_immutable
plan_path = persist_correction_plan_immutable(
    evidence_store_root=REPO / "evidence_store",
    correction_plan=plan,
)
print("plan_path:", plan_path)
print("────────────────────────────────────────────────────────")

print("STEP: build Safety bundle from CorrectionPlan")
from aletheia_forensis.safety.from_correction_plan import build_safety_bundle_from_correction_plan
bundle = build_safety_bundle_from_correction_plan(
    correction_plan=plan,
    evidence_snapshot_id=EVIDENCE_ID,
    policy_snapshot_id=POLICY_ID,
    toolchain_manifest_id=TOOLCHAIN_ID,
)

# SafetyBundle is an object/dataclass (not subscriptable)
safety_plan = bundle.safety_plan
dry_run = bundle.dry_run_report
approval_request = bundle.approval_request

print("safety_plan_id:", safety_plan.get("artifact_id"))
print("dry_run_report_id:", dry_run.get("artifact_id"))
print("approval_request_id:", approval_request.get("artifact_id"))

# Persist the three bundle artifacts exactly (idempotent, strict bytes)
out_dir = REPO / "evidence_store" / "reports" / "safety_bundle" / "blake3"
out_dir.mkdir(parents=True, exist_ok=True)

def _write_exact(path: Path, obj: dict) -> None:
    b = json.dumps(obj, indent=2, sort_keys=True).encode("utf-8")
    if path.exists():
        if path.read_bytes() != b:
            raise SystemExit(f"exists with different bytes: {path}")
    else:
        path.write_bytes(b)

sp_id = str(safety_plan.get("artifact_id") or "")
dr_id = str(dry_run.get("artifact_id") or "")
ar_id = str(approval_request.get("artifact_id") or "")

sp_path = out_dir / f"blake3_{sp_id}.safety_plan.json"
dr_path = out_dir / f"blake3_{dr_id}.dry_run.json"
ar_path = out_dir / f"blake3_{ar_id}.approval_request.json"

_write_exact(sp_path, safety_plan)
_write_exact(dr_path, dry_run)
_write_exact(ar_path, approval_request)

print("safety_plan_path:", sp_path)
print("dry_run_report_path:", dr_path)
print("approval_request_path:", ar_path)
print("DONE: plan + safety bundle persisted")
