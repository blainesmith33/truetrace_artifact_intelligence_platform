from __future__ import annotations

import json
import subprocess
from pathlib import Path

REPO = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
MEDIA_ROOT = Path("/run/media/deck/20 TB/diagnosis_test").resolve()
LOGS = REPO / "logs" / "sessions"
EVIDENCE_STORE = REPO / "evidence_store"

def _latest_log(prefix: str) -> Path:
    cands = sorted(LOGS.glob(f"{prefix}*.out.log"), key=lambda p: p.stat().st_mtime, reverse=True)
    if not cands:
        raise SystemExit(f"missing logs: {LOGS}/{prefix}*.out.log")
    return cands[0]

def _extract_ids(text: str) -> tuple[str,str,str]:
    pol = None
    ev = None
    tc = None
    for line in text.splitlines():
        line = line.strip()
        if line.startswith("policy_snapshot_id:"):
            pol = line.split(":", 1)[1].strip()
        if line.startswith("evidence_snapshot_id:"):
            ev = line.split(":", 1)[1].strip()
        if line.startswith("toolchain_manifest_id:"):
            tc = line.split(":", 1)[1].strip()
    if not pol or not ev:
        raise SystemExit("could not extract policy_snapshot_id/evidence_snapshot_id from latest dev_diagnosis_test log")
    # toolchain_manifest_id may or may not be printed; if missing, we must discover by running toolchain builder.
    return pol, ev, (tc or "")

def _latest_file_location_index_id() -> str:
    root = EVIDENCE_STORE / "location_index" / "blake3"
    if not root.exists():
        return ""
    paths = sorted(root.rglob("blake3:*.json"), key=lambda p: p.stat().st_mtime, reverse=True)
    if not paths:
        return ""
    return paths[0].stem  # filename without .json

# 1) pull ids from latest dev_diagnosis_test log
log_path = _latest_log("run_library_") if any(LOGS.glob("run_library_*.out.log")) else _latest_log("quality_persist_optionB_")
txt = log_path.read_text("utf-8", errors="replace")
policy_id, evidence_id, toolchain_id = _extract_ids(txt)

# 2) if toolchain_manifest_id missing in logs, load latest persisted manifest from evidence_store if present
if not toolchain_id:
    man_root = EVIDENCE_STORE / "artifacts" / "blake3"
    cands = sorted(man_root.rglob("*.json"), key=lambda p: p.stat().st_mtime, reverse=True)
    for p in cands[:200]:
        try:
            o = json.loads(p.read_text("utf-8"))
        except Exception:
            continue
        if isinstance(o, dict) and o.get("schema_version") == "ToolchainManifestSchema:1":
            toolchain_id = str(o.get("toolchain_manifest_id") or "")
            if toolchain_id.startswith("blake3:"):
                break
if not toolchain_id:
    raise SystemExit("toolchain_manifest_id not found in logs or artifacts; paste your latest dev_diagnosis_test output and I’ll bind to it explicitly.")

# 3) pick latest file_location_index_id (best-effort; optional)
fli = _latest_file_location_index_id()

cmd = [
    str(REPO / ".venv" / "bin" / "python"),
    "-m",
    "aletheia_forensis.runners.dupe_mislabel_snapshot",
    "--repo-root", str(REPO),
    "--policy-snapshot-id", policy_id,
    "--evidence-snapshot-id", evidence_id,
    "--toolchain-manifest-id", toolchain_id,
]
if fli:
    cmd += ["--file-location-index-id", fli]

print("DUPE_MISLABEL_SNAPSHOT_RUN")
print(f"media_root (note): {MEDIA_ROOT}")
print(f"policy_snapshot_id: {policy_id}")
print(f"evidence_snapshot_id: {evidence_id}")
print(f"toolchain_manifest_id: {toolchain_id}")
print(f"file_location_index_id: {fli or 'NONE'}")
print("cmd:", " ".join(cmd))
print("────────────────────────────────────────────────────────")

p = subprocess.run(cmd, text=True, capture_output=True)
if p.returncode != 0:
    print(p.stderr)
    raise SystemExit(p.returncode)

plan = json.loads(p.stdout)
items = plan.get("plan_items") or []
moves = [it for it in items if isinstance(it, dict) and it.get("action_type") == "PROPOSE_MOVE"]
marks = [it for it in items if isinstance(it, dict) and it.get("action_type") == "MARK_REDUNDANT"]

print(json.dumps(plan, indent=2))
print("────────────────────────────────────────────────────────")
print(f"plan_id: {plan.get('plan_id')}")
print(f"plan_items: {len(items)}")
print(f"PROPOSE_MOVE items: {len(moves)}")
print(f"MARK_REDUNDANT items: {len(marks)}")
if moves:
    print("sample PROPOSE_MOVE proposed_path values:")
    for it in moves[:10]:
        print(" -", it.get("proposed_path"))
