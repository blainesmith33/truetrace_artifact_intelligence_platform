from __future__ import annotations

import json
from dataclasses import is_dataclass, asdict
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

def _canonical_bytes(obj: Any) -> bytes:
    # Stable bytes for immutability check (matches repo style: sorted keys, no whitespace)
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")

def _persist_immutable(*, root: Path, artifact_id: str, suffix: str, obj: Dict[str, Any]) -> Path:
    if not (isinstance(artifact_id, str) and artifact_id.startswith("blake3:")):
        raise ValueError(f"invalid artifact_id for {suffix}: {artifact_id!r}")

    outdir = root / "reports" / "safety_bundle" / "blake3"
    outdir.mkdir(parents=True, exist_ok=True)

    # Match existing on-disk convention you already have:
    # evidence_store/reports/safety_bundle/blake3/blake3_<hex>.<suffix>.json
    hex64 = artifact_id.split(":", 1)[1]
    outpath = outdir / f"blake3_{hex64}.{suffix}.json"

    b = _canonical_bytes(obj)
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

print("SafetyBundle type:", type(bundle))
print("SafetyBundle attrs:", [a for a in dir(bundle) if not a.startswith('_')])

# Extract dict artifacts from the bundle (covers dataclass + plain-object styles)
if is_dataclass(bundle):
    bd = asdict(bundle)
else:
    bd = {k: getattr(bundle, k) for k in ("safety_plan","dry_run_report","approval_request") if hasattr(bundle, k)}

safety_plan = bd.get("safety_plan")
dry_run = bd.get("dry_run_report")
approval_request = bd.get("approval_request")

for name, obj in (("safety_plan", safety_plan), ("dry_run_report", dry_run), ("approval_request", approval_request)):
    if not isinstance(obj, dict):
        raise SystemExit(f"Bundle missing {name} dict; got {type(obj)}")

sp_id = str(safety_plan.get("artifact_id") or "")
dr_id = str(dry_run.get("artifact_id") or "")
ar_id = str(approval_request.get("artifact_id") or "")

print("artifact_ids:")
print(" - safety_plan:", sp_id)
print(" - dry_run_report:", dr_id)
print(" - approval_request:", ar_id)

sp_path = _persist_immutable(root=EVIDENCE_STORE, artifact_id=sp_id, suffix="safety_plan", obj=safety_plan)
dr_path = _persist_immutable(root=EVIDENCE_STORE, artifact_id=dr_id, suffix="dry_run", obj=dry_run)
ar_path = _persist_immutable(root=EVIDENCE_STORE, artifact_id=ar_id, suffix="approval_request", obj=approval_request)

print("PERSIST_OK")
print("safety_plan_path:", sp_path)
print("dry_run_report_path:", dr_path)
print("approval_request_path:", ar_path)
