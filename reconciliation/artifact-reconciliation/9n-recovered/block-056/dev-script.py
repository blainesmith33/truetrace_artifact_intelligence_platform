from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict

from aletheia_forensis.safety.from_correction_plan import build_safety_bundle_from_correction_plan

REPO = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
EVIDENCE_STORE = REPO / "evidence_store"

PLAN_PATH = Path(
    "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/plans/correction_plans/blake3/"
    "blake3_089b843d43ddd7e5b1af930bf0129fa3c797c7416f76ec2fcc4dcf05f353a0a7.json"
)

POLICY_ID = "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1"
EVIDENCE_ID = "blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec"
TOOLCHAIN_ID = "blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6"

def load_json(p: Path) -> Dict[str, Any]:
    return json.loads(p.read_text("utf-8"))

def canonical_bytes(obj: Any) -> bytes:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")

def persist_immutable(*, outdir: Path, blake3_id: str, suffix: str, obj: Dict[str, Any]) -> Path:
    if not (isinstance(blake3_id, str) and blake3_id.startswith("blake3:")):
        raise ValueError(f"invalid blake3 id for {suffix}: {blake3_id!r}")
    hex64 = blake3_id.split(":", 1)[1]
    outdir.mkdir(parents=True, exist_ok=True)
    outpath = outdir / f"blake3_{hex64}.{suffix}.json"

    b = canonical_bytes(obj)
    if outpath.exists():
        existing = outpath.read_bytes()
        if existing != b:
            raise RuntimeError(f"IMMUTABILITY VIOLATION: {suffix} exists with different bytes: {outpath}")
        return outpath

    outpath.write_bytes(b)
    return outpath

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

# NOTE: SafetyPlan uses plan_id (not artifact_id).
sp_id = str(sp.get("plan_id") or "")
dr_id = str(dr.get("artifact_id") or "")
ar_id = str(ar.get("artifact_id") or "")

outdir = EVIDENCE_STORE / "reports" / "safety_bundle" / "blake3"

sp_path = persist_immutable(outdir=outdir, blake3_id=sp_id, suffix="safety_plan", obj=sp)
dr_path = persist_immutable(outdir=outdir, blake3_id=dr_id, suffix="dry_run", obj=dr)
ar_path = persist_immutable(outdir=outdir, blake3_id=ar_id, suffix="approval_request", obj=ar)

print("SAFETY_BUNDLE_PERSISTED")
print("safety_plan_id:", sp_id)
print("safety_plan_path:", sp_path)
print("dry_run_report_id:", dr_id)
print("dry_run_report_path:", dr_path)
print("approval_request_id:", ar_id)
print("approval_request_path:", ar_path)
