from __future__ import annotations

import json
import subprocess
from pathlib import Path
from typing import Any, Dict

from aletheia_forensis.storage.atomic import atomic_write_bytes
from aletheia_forensis.storage.locks import file_lock
from aletheia_forensis.util.canonical_json import canonical_json_bytes

from aletheia_forensis.safety.from_correction_plan import build_safety_bundle_from_correction_plan
from aletheia_forensis.safety.validate import validate_safety_artifact
from aletheia_forensis.dupe_mislabel.validate import validate_artifact as validate_correction_plan


REPO = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
STORE = REPO / "evidence_store"

POLICY_ID = "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1"
EVIDENCE_ID = "blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec"
TOOLCHAIN_ID = "blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6"
FILE_LOC_INDEX_ID = "blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df"


def _id_to_filename(x: str) -> str:
    return x.replace(":", "_")


def _persist_immutable_json(path: Path, obj: Dict[str, Any]) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    data = canonical_json_bytes(obj) + b"\n"
    lock_path = path.with_suffix(path.suffix + ".lock")
    with file_lock(lock_path):
        if path.exists():
            existing = path.read_bytes()
            if existing != data:
                raise RuntimeError(f"IMMUTABILITY VIOLATION: {path} exists with different bytes")
            return path
        atomic_write_bytes(path, data)
        return path


def _correction_plan_path(plan_id: str) -> Path:
    if not plan_id.startswith("blake3:"):
        raise ValueError("plan_id invalid")
    shard = plan_id.split(":", 1)[1][:2]
    # existing convention in evidence_store/plans/correction_plans: blake3_<hex>.json
    return STORE / "plans" / "correction_plans" / "blake3" / shard / f"{_id_to_filename(plan_id)}.json"


def _safety_bundle_dir() -> Path:
    return STORE / "reports" / "safety_bundle" / "blake3"


def _run_dupe_mislabel_snapshot() -> Dict[str, Any]:
    cmd = [
        str(REPO / ".venv" / "bin" / "python"),
        "-m",
        "aletheia_forensis.runners.dupe_mislabel_snapshot",
        "--repo-root", str(REPO),
        "--policy-snapshot-id", POLICY_ID,
        "--evidence-snapshot-id", EVIDENCE_ID,
        "--toolchain-manifest-id", TOOLCHAIN_ID,
        "--file-location-index-id", FILE_LOC_INDEX_ID,
    ]
    p = subprocess.run(cmd, text=True, capture_output=True)
    if p.returncode != 0:
        raise RuntimeError(p.stderr.strip() or "dupe_mislabel_snapshot failed")
    plan = json.loads(p.stdout)
    if not isinstance(plan, dict):
        raise TypeError("plan is not a dict")
    validate_correction_plan(plan)
    return plan


print("STEP: build CorrectionPlan (snapshot runner)")
plan = _run_dupe_mislabel_snapshot()
plan_id = str(plan.get("plan_id") or "")
print("plan_id:", plan_id)

items = plan.get("plan_items") or []
marks = [it for it in items if isinstance(it, dict) and it.get("action_type") == "MARK_REDUNDANT"]
moves = [it for it in items if isinstance(it, dict) and it.get("action_type") == "PROPOSE_MOVE"]
print("plan_items:", len(items), "MARK_REDUNDANT:", len(marks), "PROPOSE_MOVE:", len(moves))

print("STEP: persist CorrectionPlan immutably (exact bytes)")
plan_path = _persist_immutable_json(_correction_plan_path(plan_id), plan)
print("plan_path:", plan_path)

print("STEP: build Safety bundle from CorrectionPlan")
bundle = build_safety_bundle_from_correction_plan(
    correction_plan=plan,
    evidence_snapshot_id=EVIDENCE_ID,
    policy_snapshot_id=POLICY_ID,
    toolchain_manifest_id=TOOLCHAIN_ID,
)

# Validate (strict) and persist all three safety artifacts
for name, obj, suffix in [
    ("safety_plan", bundle.safety_plan, "safety_plan.json"),
    ("dry_run_report", bundle.dry_run_report, "dry_run.json"),
    ("approval_request", bundle.approval_request, "approval_request.json"),
]:
    validate_safety_artifact(obj)
    aid = str(obj.get("artifact_id") or obj.get("plan_id") or "")
    if not aid:
        raise RuntimeError(f"{name} missing artifact_id/plan_id")
    out = _safety_bundle_dir() / f"{_id_to_filename(aid)}.{suffix}"
    _persist_immutable_json(out, obj)
    print(f"{name}_id:", aid)
    print(f"{name}_path:", out)

print("DONE: plan + safety bundle persisted")
