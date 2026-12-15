from __future__ import annotations

import json, subprocess
from pathlib import Path
from typing import Any, Dict

from aletheia_forensis.safety.from_correction_plan import build_safety_bundle_from_correction_plan
from aletheia_forensis.safety import build as safety_build
from aletheia_forensis.runners.correction_apply import apply_correction_plan_with_approval

REPO = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
EVIDENCE_STORE = REPO / "evidence_store"
MEDIA_ROOT = Path("/run/media/deck/20 TB/diagnosis_test")

POLICY_ID = "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1"
EVIDENCE_ID = "blake3:c16c174b2b4a1286706cdfaf83a2a2dc145349858e5e0e015a0cd109a32571e9"
TOOLCHAIN_ID = "blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6"
FILE_LOCATION_INDEX_ID = "blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df"

PYEXE = REPO / ".venv" / "bin" / "python"

def run(cmd: list[str]) -> str:
    p = subprocess.run(cmd, text=True, capture_output=True)
    if p.returncode != 0:
        print("STDOUT:\n", p.stdout)
        print("STDERR:\n", p.stderr)
        raise SystemExit(p.returncode)
    return p.stdout

def load_json(p: Path) -> Dict[str, Any]:
    return json.loads(p.read_text("utf-8"))

# 1) Build CorrectionPlan via snapshot runner (must propose __aletheia_quarantine__/...)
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
plan_id = str(plan.get("plan_id") or "")
print("PLAN_ID:", plan_id)

moves = [it for it in (plan.get("plan_items") or []) if isinstance(it, dict) and it.get("action_type") == "PROPOSE_MOVE"]
if not moves:
    raise SystemExit("No PROPOSE_MOVE in plan; cannot test quarantine routing.")
print("PROPOSE_MOVE proposed_path:", moves[0].get("proposed_path"))

# 2) Build safety bundle objects (in-memory)
bundle = build_safety_bundle_from_correction_plan(
    correction_plan=plan,
    evidence_snapshot_id=EVIDENCE_ID,
    policy_snapshot_id=POLICY_ID,
    toolchain_manifest_id=TOOLCHAIN_ID,
)
dry_run = bundle.dry_run_report
approval_request = bundle.approval_request

# 3) Build an APPROVED approval record (operator-simulated)
approval_record = safety_build.build_approval_record(
    evidence_snapshot_id=EVIDENCE_ID,
    policy_snapshot_id=POLICY_ID,
    approval_request_id=str(approval_request.get("artifact_id") or ""),
    plan_ids=[plan_id],
    decision="APPROVED",
    human_identity="operator_local",
    stop_state="RESOLVED",
    toolchain_manifest_id=TOOLCHAIN_ID,
    notes="DEV_TEST_APPROVAL",
)

# 4) Load FileLocationIndex for instance targeting
idx_path = (
    REPO / "evidence_store" / "location_index" / "blake3" / FILE_LOCATION_INDEX_ID.split(":", 1)[1][:2] / f"{FILE_LOCATION_INDEX_ID}.json"
)
file_location_index = load_json(idx_path)

# 5) Apply
report = apply_correction_plan_with_approval(
    correction_plan=plan,
    dry_run_report=dry_run,
    approval_record=approval_record,
    file_location_index=file_location_index,
    media_root=MEDIA_ROOT,
    evidence_store_root=EVIDENCE_STORE,
)
print("APPLY_STATUS:", report.get("status"))
applied = report.get("applied") or []
if not applied:
    raise SystemExit(f"Nothing applied. report={report!r}")

to_abs = applied[0]["to_abs"]
print("TO_ABS:", to_abs)

# 6) Hard assertion: destination must be at drive root, not inside the library root
drive_root = str(MEDIA_ROOT.parent.resolve())
library_root = str(MEDIA_ROOT.resolve())
if not to_abs.startswith(drive_root + "/__aletheia_quarantine__/"):
    raise SystemExit(f"BAD: dest is not under drive root quarantine. to_abs={to_abs} drive_root={drive_root}")
if to_abs.startswith(library_root + "/__aletheia_quarantine__/"):
    raise SystemExit(f"BAD: dest is still under library root. to_abs={to_abs} library_root={library_root}")

print("QUARANTINE_ROUTING_OK")
