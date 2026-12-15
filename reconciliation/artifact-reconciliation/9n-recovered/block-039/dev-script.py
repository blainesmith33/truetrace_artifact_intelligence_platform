from __future__ import annotations

import json
import subprocess
from pathlib import Path

REPO = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
MEDIA_ROOT = Path("/run/media/deck/20 TB/diagnosis_test")

POLICY_ID = "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1"
EVIDENCE_ID = "blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec"
TOOLCHAIN_ID = "blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6"
FILE_LOCATION_INDEX_ID = "blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df"

PY = REPO / ".venv" / "bin" / "python"

def run(cmd: list[str]) -> str:
    p = subprocess.run(cmd, text=True, capture_output=True)
    if p.returncode != 0:
        print("STDOUT:\n", p.stdout)
        print("STDERR:\n", p.stderr)
        raise SystemExit(p.returncode)
    return p.stdout

print("STEP: build CorrectionPlan (snapshot runner)")
cmd = [
    str(PY),
    "-m", "aletheia_forensis.runners.dupe_mislabel_snapshot",
    "--repo-root", str(REPO),
    "--policy-snapshot-id", POLICY_ID,
    "--evidence-snapshot-id", EVIDENCE_ID,
    "--toolchain-manifest-id", TOOLCHAIN_ID,
    "--file-location-index-id", FILE_LOCATION_INDEX_ID,
]
out = run(cmd)
plan = json.loads(out)

items = plan.get("plan_items") or []
moves = [it for it in items if isinstance(it, dict) and it.get("action_type") == "PROPOSE_MOVE"]
marks = [it for it in items if isinstance(it, dict) and it.get("action_type") == "MARK_REDUNDANT"]

print("plan_id:", plan.get("plan_id"))
print("plan_items:", len(items), "MARK_REDUNDANT:", len(marks), "PROPOSE_MOVE:", len(moves))

print("STEP: persist CorrectionPlan immutably (exact bytes)")
from aletheia_forensis.dupe_mislabel.persist import persist_correction_plan_immutable  # type: ignore
plan_path = persist_correction_plan_immutable(
    evidence_store_root=REPO / "evidence_store",
    plan_obj=plan,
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

from aletheia_forensis.storage.atomic import atomic_write_bytes
from aletheia_forensis.util.canonical_json import canonical_json_bytes

out_dir = REPO / "evidence_store" / "reports" / "safety_bundle" / "blake3"
out_dir.mkdir(parents=True, exist_ok=True)

def _write(kind: str, obj: dict) -> Path:
    aid = obj.get("artifact_id") or obj.get("plan_id") or obj.get("plan_hash")
    p = out_dir / f"{str(aid).replace(':','_')}.{kind}.json"
    atomic_write_bytes(p, canonical_json_bytes(obj) + b"\n")
    return p

sp = _write("safety_plan", bundle.safety_plan)
dr = _write("dry_run", bundle.dry_run_report)
ar = _write("approval_request", bundle.approval_request)

print("safety_plan_id:", bundle.safety_plan.get("plan_id"))
print("safety_plan_path:", sp)
print("dry_run_report_id:", bundle.dry_run_report.get("artifact_id"))
print("dry_run_report_path:", dr)
print("approval_request_id:", bundle.approval_request.get("artifact_id"))
print("approval_request_path:", ar)

print("DONE: plan + safety bundle persisted")
