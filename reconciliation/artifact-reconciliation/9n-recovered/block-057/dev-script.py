from __future__ import annotations

import json
import inspect
from pathlib import Path
from typing import Any, Dict

from aletheia_forensis.safety import build as safety_build
from aletheia_forensis.safety import validate as safety_validate
from aletheia_forensis.runners import correction_apply as ca

REPO = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
EVIDENCE_STORE = REPO / "evidence_store"
MEDIA_ROOT = Path("/run/media/deck/20 TB/diagnosis_test")

# Your persisted plan + approval_request (from the last successful bundle persist)
PLAN_PATH = Path(
    "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/plans/correction_plans/blake3/"
    "blake3_089b843d43ddd7e5b1af930bf0129fa3c797c7416f76ec2fcc4dcf05f353a0a7.json"
)
APPROVAL_REQUEST_PATH = Path(
    "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/safety_bundle/blake3/"
    "blake3_f79810a21f2e514e520f7c75f35e06768e2399d89b59177a13ebdee9a11196b1.approval_request.json"
)

# Critical for instance-targeting of PROPOSE_MOVE items
FILE_LOCATION_INDEX_ID = "blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df"

def load_json(p: Path) -> Dict[str, Any]:
    return json.loads(p.read_text("utf-8"))

def canonical_bytes(obj: Any) -> bytes:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")

def persist_operator_report_immutable(*, evidence_store_root: Path, artifact_id: str, suffix: str, obj: Dict[str, Any]) -> Path:
    outdir = evidence_store_root / "operator_reports"
    outdir.mkdir(parents=True, exist_ok=True)

    if not (isinstance(artifact_id, str) and artifact_id.startswith("blake3:")):
        raise ValueError(f"invalid artifact_id for {suffix}: {artifact_id!r}")

    hex64 = artifact_id.split(":", 1)[1]
    outpath = outdir / f"blake3_{hex64}.{suffix}.json"

    b = canonical_bytes(obj)
    if outpath.exists():
        existing = outpath.read_bytes()
        if existing != b:
            raise RuntimeError(f"IMMUTABILITY VIOLATION: {suffix} exists with different bytes: {outpath}")
        return outpath

    outpath.write_bytes(b)
    return outpath

def validate_approval_record(obj: Dict[str, Any]) -> None:
    fn = getattr(safety_validate, "validate_approval_record_strict", None)
    if callable(fn):
        fn(obj)
        return
    fn = getattr(safety_validate, "validate_safety_artifact", None)
    if callable(fn):
        fn(obj)
        return
    raise RuntimeError("No approval record validator found (expected validate_approval_record_strict or validate_safety_artifact)")

plan = load_json(PLAN_PATH)
req = load_json(APPROVAL_REQUEST_PATH)

plan_id = str(plan.get("plan_id") or "")
policy_snapshot_id = str(plan.get("policy_snapshot_id") or "")
evidence_ids = plan.get("evidence_snapshot_ids") or []
evidence_snapshot_id = str(evidence_ids[0]) if (isinstance(evidence_ids, list) and evidence_ids) else ""
toolchain_manifest_id = str(plan.get("toolchain_manifest_id") or "")
approval_request_id = str(req.get("artifact_id") or "")

for name, v in [
    ("plan_id", plan_id),
    ("policy_snapshot_id", policy_snapshot_id),
    ("evidence_snapshot_id", evidence_snapshot_id),
    ("toolchain_manifest_id", toolchain_manifest_id),
    ("approval_request_id", approval_request_id),
]:
    if not (isinstance(v, str) and v.startswith("blake3:")):
        raise SystemExit(f"missing/invalid {name}: {v!r}")

# Pre-flight: ensure destination base is creatable (this is where you previously failed)
quarantine_base = MEDIA_ROOT / "__aletheia_quarantine__" / "redundant"
quarantine_base.mkdir(parents=True, exist_ok=True)
print("PRECHECK_OK: quarantine_base:", quarantine_base)

print("STEP: build APPROVED ApprovalRecord (strict)")
build_sig = inspect.signature(safety_build.build_approval_record)
print("build_approval_record signature:", build_sig)

approval = safety_build.build_approval_record(
    evidence_snapshot_id=evidence_snapshot_id,
    policy_snapshot_id=policy_snapshot_id,
    approval_request_id=approval_request_id,
    plan_ids=[plan_id],
    decision="APPROVED",
    human_identity="operator_local",
    stop_state="RESOLVED",
    toolchain_manifest_id=toolchain_manifest_id,
    notes="DEV_TEST_APPROVAL",
)

validate_approval_record(approval)

approval_artifact_id = str(approval.get("artifact_id") or approval.get("approval_record_id") or "")
if not approval_artifact_id.startswith("blake3:"):
    raise SystemExit(f"approval record missing id field: keys={sorted(approval.keys())}")

approval_path = persist_operator_report_immutable(
    evidence_store_root=EVIDENCE_STORE,
    artifact_id=approval_artifact_id,
    suffix="approval_record",
    obj=approval,
)
print("approval_record_id:", approval_artifact_id)
print("approval_record_path:", approval_path)
print("────────────────────────────────────────────────────────")

print("STEP: apply_correction_plan_with_approval")
apply_fn = ca.apply_correction_plan_with_approval
apply_sig = inspect.signature(apply_fn)
print("apply_correction_plan_with_approval signature:", apply_sig)

params = set(apply_sig.parameters.keys())
kwargs: Dict[str, Any] = {}

# Required-ish common parameters
if "media_root" in params:
    kwargs["media_root"] = MEDIA_ROOT
if "evidence_store_root" in params:
    kwargs["evidence_store_root"] = EVIDENCE_STORE
if "correction_plan" in params:
    kwargs["correction_plan"] = plan
if "plan" in params:
    kwargs["plan"] = plan
if "approval_record" in params:
    kwargs["approval_record"] = approval
if "approval" in params:
    kwargs["approval"] = approval

# Ensure instance resolution is available if the runner supports it
if "file_location_index_id" in params:
    kwargs["file_location_index_id"] = FILE_LOCATION_INDEX_ID
if "repo_root" in params:
    kwargs["repo_root"] = REPO

missing = [k for k in ("media_root", "evidence_store_root") if k in params and k not in kwargs]
if missing:
    raise SystemExit(f"apply missing required args: {missing} (sig={apply_sig})")

report = apply_fn(**kwargs)

print("APPLY_REPORT")
print(json.dumps(report, indent=2, sort_keys=True))
