# User drive-root quarantine mandate, actual source, routing failure and manual flattening

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9n. AI Operator _ Library Doctor_698d1189-7b10-8332-afe6-df5b5b266799.raw.json` (blob `205ee3012c2e1fd38796c9075be111d60757ceda`); Markdown blob `fc0f6b0612edbd0999c7b2241ef7e1625aebb8f6`. Historical evidence only, not new authorization or runtime certification.

## Source user message `4c504560-6391-4636-9260-7c89f15dc63a`

I absolutely WANT this folder to exist OUTSIDE of my library folder. in fact, it should just exist at the root of the 20 TB drive

---

## Source user message `0144eba9-0d4d-4826-b3de-bcfb09d98564`

(deck@steamdeck 20 TB)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.dev_diagnosis_test "/run/media/deck/20 TB/diagnosis_test"
DEV_DIAGNOSIS_TEST_OK
media_root: /run/media/deck/20 TB/diagnosis_test
policy_snapshot_id: blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1
evidence_snapshot_id: blake3:c16c174b2b4a1286706cdfaf83a2a2dc145349858e5e0e015a0cd109a32571e9
toolchain_manifest_id: toolchain_dev_diagnosis_test_v1
num_files: 4
ffprobe_available: True
ffprobe_durations (path | raw_seconds | rounded_seconds):
 - /run/media/deck/20 TB/diagnosis_test/10,000 BC (2008)/10,000 BC (2008).mp4 | 6534.998813 | 6535
 - /run/media/deck/20 TB/diagnosis_test/Adjustment Bureau, The (2011)/Adjustment Bureau, The (2011).mkv | 6345.014 | 6345
 - /run/media/deck/20 TB/diagnosis_test/Adjustment_Bureau_The_2011_PG-13/Adjustment_Bureau_The_2011_PG-13.mkv | 6352.006 | 6352
 - /run/media/deck/20 TB/diagnosis_test/BONES_S1_D1_B_Title1(main).mkv | 2656.318 | 2656
episodic_candidates (evidence_object_id | reason | path):
 - blake3:080b8d76b9f3d0804f90550b18c74d927ca9549400872c839c6b786ab28826f7 | duration_cluster:n=3,rel_tol=0.050,min=6345.014,max=6534.999 | /run/media/deck/20 TB/diagnosis_test/Adjustment Bureau, The (2011)/Adjustment Bureau, The (2011).mkv
 - blake3:2e8cbb55e086161bd1bbada50590951d65617613c36e636b7c8e1276f7e61965 | duration_cluster:n=3,rel_tol=0.050,min=6345.014,max=6534.999 | /run/media/deck/20 TB/diagnosis_test/Adjustment_Bureau_The_2011_PG-13/Adjustment_Bureau_The_2011_PG-13.mkv
 - blake3:5ddefac2768fa937488940b46309981da955725b6c8beb9fdecff429c5628368 | duration_cluster:n=3,rel_tol=0.050,min=6345.014,max=6534.999 | /run/media/deck/20 TB/diagnosis_test/10,000 BC (2008)/10,000 BC (2008).mp4
 - blake3:e33c2a5a59daecdc90dc0be48b9679868fc02a74f4508f3cb021025f730518da | duration_weak_window:2656.318s | /run/media/deck/20 TB/diagnosis_test/BONES_S1_D1_B_Title1(main).mkv
doctor_report_id: dr_24d2ec9ad19da6d49b387e461bee487f1ca72084d325c4c22244b40524a3d5e9
doctor_report_path: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/operator_reports/dr_24d2ec9ad19da6d49b387e461bee487f1ca72084d325c4c22244b40524a3d5e9.json
doctor_findings: 2
doctor_findings_verified: POSSIBLE_EPISODIC_CONTENT,POSSIBLE_SAME_RUNTIME
(deck@steamdeck aletheia-forensis)$ 

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
rg -n "__aletheia_quarantine__|quarantine" src/aletheia_forensis/runners/correction_apply.py src/aletheia_forensis -S && \
echo "────────────────────────────────────────" && \
sed -n '1,260p' src/aletheia_forensis/runners/correction_apply.py && \
echo "────────────────────────────────────────" && \
sed -n '260,520p' src/aletheia_forensis/runners/correction_apply.py
src/aletheia_forensis/runners/dupe_mislabel_snapshot.py
216:            # Executable: move each redundant instance to quarantine
218:            quarantine_dir = f"__aletheia_quarantine__/redundant/{safe}"
232:                        proposed_path=quarantine_dir,
356:            "instance-level redundants => PROPOSE_MOVE to __aletheia_quarantine__/redundant/<file_id_hex>/ "
────────────────────────────────────────
from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Mapping, Optional

import os

from aletheia_forensis.storage.atomic import atomic_write_bytes
from aletheia_forensis.storage.locks import file_lock
from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.ids.primitives import blake3_id

from aletheia_forensis.safety import validate as safety_validate


ACTION_PROPOSE_RENAME = "PROPOSE_RENAME"
ACTION_PROPOSE_MOVE = "PROPOSE_MOVE"

ALLOWED_APPLY_ACTIONS = {ACTION_PROPOSE_RENAME, ACTION_PROPOSE_MOVE}

STOP_RESOLVED = "RESOLVED"
STOP_BLOCKED_HUMAN = "BLOCKED_HUMAN"
STOP_HALT_STRUCTURAL = "HALT_STRUCTURAL"


def _now_utc_iso() -> str:
    return (
        datetime.now(timezone.utc)
        .replace(microsecond=0)
        .isoformat()
        .replace("+00:00", "Z")
    )


def _id_from_obj(obj: Dict[str, Any]) -> str:
    return blake3_id(canonical_json_bytes(obj))


def _validate_safety_approval_record(obj: Dict[str, Any]) -> None:
    fn = getattr(safety_validate, "validate_approval_record_strict", None)
    if callable(fn):
        fn(obj)
        return
    fn = getattr(safety_validate, "validate_safety_artifact", None)
    if callable(fn):
        fn(obj)
        return
    raise RuntimeError("No safety approval record validator available")


def _validate_safety_dry_run_report(obj: Dict[str, Any]) -> None:
    fn = getattr(safety_validate, "validate_dry_run_report_strict", None)
    if callable(fn):
        fn(obj)
        return
    fn = getattr(safety_validate, "validate_safety_artifact", None)
    if callable(fn):
        fn(obj)
        return
    raise RuntimeError("No safety dry-run report validator available")


def _id_to_filename(x: str) -> str:
    return x.replace(":", "_")


def _operator_reports_dir(evidence_store_root: Path) -> Path:
    return evidence_store_root / "operator_reports"


def _persist_operator_report(
    *,
    evidence_store_root: Path,
    report_obj: Dict[str, Any],
    report_id: str,
) -> Path:
    out_dir = _operator_reports_dir(evidence_store_root)
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"{_id_to_filename(report_id)}.json"
    data = canonical_json_bytes(report_obj) + b"\n"

    lock_path = out_path.with_suffix(out_path.suffix + ".lock")
    with file_lock(lock_path):
        if out_path.exists():
            existing = out_path.read_bytes()
            if existing != data:
                raise RuntimeError(
                    "IMMUTABILITY VIOLATION: operator report exists with different bytes"
                )
            return out_path
        atomic_write_bytes(out_path, data)
        return out_path


def _file_location_map(file_location_index: Mapping[str, Any]) -> Dict[str, List[str]]:
    entries = file_location_index.get("entries")
    if not isinstance(entries, list) or not entries:
        raise ValueError("file_location_index.entries missing/invalid")

    out: Dict[str, List[str]] = {}
    for e in entries:
        if not isinstance(e, dict):
            continue
        fid = e.get("file_id")
        rels = e.get("relative_paths")
        if isinstance(fid, str) and fid.startswith("blake3:") and isinstance(rels, list) and rels:
            out[fid] = [str(x) for x in rels if isinstance(x, str) and x]
    return out


def _resolve_current_abs(
    *,
    media_root: Path,
    file_id: str,
    file_map: Dict[str, List[str]],
    source_relative_path: Optional[str],
) -> Optional[Path]:
    """
    Resolve the specific instance to operate on.

    If source_relative_path is provided:
      - MUST match one of the known relative_paths for file_id in FileLocationIndex
      - This prevents arbitrary path injection and enables instance-level targeting.

    Otherwise:
      - Deterministic fallback: first relative path in sorted order for file_id.
    """
    rels = sorted(file_map.get(file_id, []))
    if not rels:
        return None

    if isinstance(source_relative_path, str) and source_relative_path:
        if source_relative_path not in rels:
            raise RuntimeError(
                "SOURCE_RELATIVE_PATH_NOT_IN_LOCATION_INDEX: "
                f"file_id={file_id} source_relative_path={source_relative_path}"
            )
        return (media_root / source_relative_path).resolve()

    return (media_root / rels[0]).resolve()


def _compute_destination(
    *,
    media_root: Path,
    current_abs: Path,
    action_type: str,
    proposed_path: Optional[str],
    proposed_name: Optional[str],
) -> Path:
    dest_dir = current_abs.parent
    dest_name = current_abs.name

    if action_type == ACTION_PROPOSE_MOVE:
        if not proposed_path:
            raise ValueError("PROPOSE_MOVE missing proposed_path")
        dest_dir = (media_root / proposed_path).resolve()

    if action_type == ACTION_PROPOSE_RENAME:
        if not proposed_name:
            raise ValueError("PROPOSE_RENAME missing proposed_name")
        dest_name = proposed_name

    # Allow combined (move+rename) if both are present
    if proposed_path:
        dest_dir = (media_root / proposed_path).resolve()
    if proposed_name:
        dest_name = proposed_name

    return (dest_dir / dest_name).resolve()


def apply_correction_plan_with_approval(
    *,
    correction_plan: Mapping[str, Any],
    dry_run_report: Mapping[str, Any],
    approval_record: Mapping[str, Any],
    file_location_index: Mapping[str, Any],
    media_root: Path,
    evidence_store_root: Path,
) -> Dict[str, Any]:
    """
    Applies rename/move actions from CorrectionPlan ONLY if safety approval allows it.

    Gating:
    - approval_record validates against SafetyApprovalRecordSchema:1
    - decision must be APPROVED
    - correction_plan.plan_id must be in approval_record.plan_ids
    - if dry_run_report exposes approval_request_id, it must equal approval_record.approval_request_id

    Execution:
    - Only PROPOSE_RENAME / PROPOSE_MOVE are executed
    - Collision checks are mandatory
    - Uses os.replace for atomic rename/move
    - Emits an immutable OperatorCorrectionApplyReport to evidence_store_root/operator_reports
    """
    _validate_safety_dry_run_report(dict(dry_run_report))
    _validate_safety_approval_record(dict(approval_record))

    plan_id = str(correction_plan.get("plan_id") or "")
    plan_hash = str(correction_plan.get("plan_hash") or "")
    if not plan_id.startswith("blake3:") or not plan_hash.startswith("blake3:"):
        raise ValueError("correction_plan missing plan_id/plan_hash")

    decision = approval_record.get("decision")
    if decision != "APPROVED":
        report = {
            "schema_version": "OperatorCorrectionApplyReport:1",
            "report_type": "CorrectionApply",
            "created_utc": _now_utc_iso(),
            "plan_id": plan_id,
            "plan_hash": plan_hash,
            "status": "BLOCKED",
            "stop_state": STOP_BLOCKED_HUMAN,
            "blockers": ["BLOCKER_NOT_APPROVED; decision!=APPROVED"],
            "applied": [],
            "skipped": [],
            "errors": [],
        }
        report_id = _id_from_obj({k: v for k, v in report.items() if k != "created_utc"})
        report["report_id"] = report_id
        _persist_operator_report(
            evidence_store_root=evidence_store_root, report_obj=report, report_id=report_id
        )
        return report

    plan_ids = approval_record.get("plan_ids")
    if not (isinstance(plan_ids, list) and plan_ids and all(isinstance(x, str) for x in plan_ids)):
        raise RuntimeError("APPROVAL STRUCTURE ERROR: approval_record.plan_ids missing/invalid")
    if plan_id not in plan_ids:
        raise RuntimeError(
            "APPROVAL BINDING MISMATCH: correction plan_id not present in approval_record.plan_ids"
        )

    # Optional but strong binding if dry_run_report includes approval_request_id
    dry_req = dry_run_report.get("approval_request_id")
    appr_req = approval_record.get("approval_request_id")
    if isinstance(dry_req, str) and dry_req:
        if not isinstance(appr_req, str) or not appr_req:
            raise RuntimeError("APPROVAL BINDING MISSING: approval_record.approval_request_id required")
        if appr_req != dry_req:
            raise RuntimeError(
                "APPROVAL BINDING MISMATCH: approval_request_id differs (dry_run_report vs approval_record)"
            )

    file_map = _file_location_map(file_location_index)

    applied: List[Dict[str, Any]] = []
    skipped: List[Dict[str, Any]] = []
    errors: List[str] = []

    for it in correction_plan.get("plan_items", []) or []:
        if not isinstance(it, dict):
            continue
        action_type = str(it.get("action_type") or "")
        target_file_id = str(it.get("target_file_id") or "")
        item_id = str(it.get("item_id") or "")

        if action_type not in ALLOWED_APPLY_ACTIONS:
────────────────────────────────────────
        if action_type not in ALLOWED_APPLY_ACTIONS:
            skipped.append(
                {
                    "item_id": item_id,
                    "action_type": action_type,
                    "target_file_id": target_file_id,
                    "reason": "non-executable action_type (dry-run only in this executor)",
                }
            )
            continue

        try:
            cur_abs = _resolve_current_abs(
                media_root=media_root,
                file_id=target_file_id,
                file_map=file_map,
                source_relative_path=it.get("source_relative_path"),
            )
        except Exception as e:
            errors.append(f"item_id={item_id}: resolve_current_abs_error: {type(e).__name__}: {e}")
            continue

        if cur_abs is None:
            skipped.append(
                {
                    "item_id": item_id,
                    "action_type": action_type,
                    "target_file_id": target_file_id,
                    "reason": "missing current path mapping in FileLocationIndex",
                }
            )
            continue

        try:
            dest_abs = _compute_destination(
                media_root=media_root,
                current_abs=cur_abs,
                action_type=action_type,
                proposed_path=it.get("proposed_path"),
                proposed_name=it.get("proposed_name"),
            )
        except Exception as e:
            errors.append(f"item_id={item_id}: destination_compute_error: {type(e).__name__}: {e}")
            continue

        if dest_abs.exists() and dest_abs != cur_abs:
            errors.append(f"item_id={item_id}: collision_detected: dest exists: {dest_abs}")
            continue

        dest_abs.parent.mkdir(parents=True, exist_ok=True)

        try:
            os.replace(str(cur_abs), str(dest_abs))
        except Exception as e:
            errors.append(f"item_id={item_id}: os.replace failed: {type(e).__name__}: {e}")
            continue

        applied.append(
            {
                "item_id": item_id,
                "action_type": action_type,
                "target_file_id": target_file_id,
                "from_abs": str(cur_abs),
                "to_abs": str(dest_abs),
            }
        )

    status = "APPLIED" if errors == [] else "PARTIAL"
    stop_state = STOP_RESOLVED if errors == [] else STOP_HALT_STRUCTURAL

    report = {
        "schema_version": "OperatorCorrectionApplyReport:1",
        "report_type": "CorrectionApply",
        "created_utc": _now_utc_iso(),
        "plan_id": plan_id,
        "plan_hash": plan_hash,
        "approval_record_id": str(approval_record.get("artifact_id") or ""),
        "status": status,
        "stop_state": stop_state,
        "blockers": [],
        "applied": applied,
        "skipped": skipped,
        "errors": errors,
    }

    report_id = _id_from_obj({k: v for k, v in report.items() if k != "created_utc"})
    report["report_id"] = report_id
    _persist_operator_report(
        evidence_store_root=evidence_store_root, report_obj=report, report_id=report_id
    )
    return report(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `a0847e24-56e1-4484-b0a4-c44206860e3b`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m pytest -q
............................................................................................................ [ 86%]
.................                                                                                            [100%]
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `33363539-b76e-4c5b-8505-1554fbf8b92b`

(deck@steamdeck aletheia-forensis)$ cd "/run/media/deck/20 TB/diagnosis_test" && \
# 0) Reset the prior run (move file back out of the *library-local* quarantine, if it exists)
if [ -f "__aletheia_quarantine__/redundant/66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619/10,000 BC_2008_PG-13.mp4" ]; then
  mkdir -p "10,000 BC_2008_PG-13"
  mv -v "__aletheia_quarantine__/redundant/66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619/10,000 BC_2008_PG-13.mp4" \
        "10,000 BC_2008_PG-13/10,000 BC_2008_PG-13.mp4"
fi && \
rm -rf "__aletheia_quarantine__" && \
echo "RESET_OK" && \
echo "────────────────────────────────────────────────────────" && \
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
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
PYint("QUARANTINE_ROUTING_OK")st is still under library root. to_abs={to_abs} library_root={library_root}")}")ILE_LO
RESET_OK
────────────────────────────────────────────────────────
PLAN_ID: blake3:ee53a316eb4a0355b9e413d64f53c32648a4412542e9b3dcdc548b6909d5b339
PROPOSE_MOVE proposed_path: __aletheia_quarantine__/redundant/66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619
APPLY_STATUS: PARTIAL
Nothing applied. report={'schema_version': 'OperatorCorrectionApplyReport:1', 'report_type': 'CorrectionApply', 'created_utc': '2026-02-12T01:49:55Z', 'plan_id': 'blake3:ee53a316eb4a0355b9e413d64f53c32648a4412542e9b3dcdc548b6909d5b339', 'plan_hash': 'blake3:ee53a316eb4a0355b9e413d64f53c32648a4412542e9b3dcdc548b6909d5b339', 'approval_record_id': 'blake3:b98e8f9dceca828af7316188566e4f9bf891fb1b54ead30a0546bb311e874f72', 'status': 'PARTIAL', 'stop_state': 'HALT_STRUCTURAL', 'blockers': [], 'applied': [], 'skipped': [{'item_id': 'blake3:d5763b9d4f2b3af9dbee9918a21ab3cfb5aaa99000abf6cfd8fc5d8f051a75d0', 'action_type': 'MARK_REDUNDANT', 'target_file_id': 'blake3:66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619', 'reason': 'non-executable action_type (dry-run only in this executor)'}], 'errors': ["item_id=blake3:6aac5a7bdcad89648604adc879c7f514388d641dd4a36a9ade7298dbb0536784: os.replace failed: FileNotFoundError: [Errno 2] No such file or directory: '/run/media/deck/20 TB/diagnosis_test/10,000 BC_2008_PG-13/10,000 BC_2008_PG-13.mp4' -> '/run/media/deck/20 TB/__aletheia_quarantine__/redundant/66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619/10,000 BC_2008_PG-13.mp4'"], 'report_id': 'blake3:8edaa909d09140eea25f4944a47c499c8b0ab177dd8570c143c9d0c9aaf4bb86'}
(1)(deck@steamdeck aletheia-forensis)$ ls -lah "/run/media/deck/20 TB/__aletheia_quarantine__/redundant/66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619"
total 512K
drwxrwxrwx 1 deck deck 256K Feb 11 18:49 .
drwxrwxrwx 1 deck deck 256K Feb 11 18:49 ..
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `eab0115c-6d3e-4943-8827-0a6cdd6cb34e`

/run/media/deck/20 TB/__aletheia_quarantine__/__aletheia_quarantine__/redundant/66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619/

it exists here

---

## Source user message `80949842-731f-4c47-b5f1-47d56292dbe5`

(deck@steamdeck aletheia-forensis)$ cd "/run/media/deck/20 TB" && \
FID="66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619" && \
NESTED="__aletheia_quarantine__/__aletheia_quarantine__/redundant/$FID" && \
TARGET="__aletheia_quarantine__/redundant/$FID" && \
echo "NESTED: $NESTED" && \
echo "TARGET: $TARGET" && \
mkdir -p "$TARGET" && \
if [ -d "$NESTED" ]; then
  echo "Flattening nested quarantine..." && \
  mv -vn "$NESTED"/* "$TARGET"/ 2>/dev/null || true && \
  rmdir "$NESTED" 2>/dev/null || true && \
  rmdir "__aletheia_quarantine__/__aletheia_quarantine__/redundant" 2>/dev/null || true && \
  rmdir "__aletheia_quarantine__/__aletheia_quarantine__" 2>/dev/null || true
else
  echo "No nested directory found (nothing to flatten)."
fi && \
echo "RESULT:" && \
ls -lah "$TARGET"
NESTED: __aletheia_quarantine__/__aletheia_quarantine__/redundant/66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619
TARGET: __aletheia_quarantine__/redundant/66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619
Flattening nested quarantine...
renamed '__aletheia_quarantine__/__aletheia_quarantine__/redundant/66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619/10,000 BC_2008_PG-13.mp4' -> '__aletheia_quarantine__/redundant/66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619/10,000 BC_2008_PG-13.mp4'
RESULT:
total 1.3G
drwxrwxrwx 1 deck deck 256K Feb 11 18:49  .
drwxrwxrwx 1 deck deck 256K Feb 11 18:49  ..
-rwxrwxrwx 1 deck deck 1.3G Jul  8  2015 '10,000 BC_2008_PG-13.mp4'
(deck@steamdeck 20 TB)$ 

---

## Source user message `40ed2c19-f9ed-4265-a126-c9ca1a568d05`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m pytest -q
............................................................................................................ [ 86%]
.................                                                                                            [100%]
(deck@steamdeck aletheia-forensis)$ 

what the hell is left on this. there was "one more blocker" 15 blockers ago

---

## Source user message `5886c073-c98d-493b-885c-10f97fc0a284`

I really hope this is the "last" thing that needs to be done, I want to run this against my fucking drive and get rid of the shit I don't need... lol ok, 

from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Mapping, Optional

import os

from aletheia_forensis.storage.atomic import atomic_write_bytes
from aletheia_forensis.storage.locks import file_lock
from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.ids.primitives import blake3_id

from aletheia_forensis.safety import validate as safety_validate


ACTION_PROPOSE_RENAME = "PROPOSE_RENAME"
ACTION_PROPOSE_MOVE = "PROPOSE_MOVE"

ALLOWED_APPLY_ACTIONS = {ACTION_PROPOSE_RENAME, ACTION_PROPOSE_MOVE}

STOP_RESOLVED = "RESOLVED"
STOP_BLOCKED_HUMAN = "BLOCKED_HUMAN"
STOP_HALT_STRUCTURAL = "HALT_STRUCTURAL"

# Special routing prefix: if a plan proposes a path under this prefix,
# the executor routes it to the DRIVE ROOT quarantine folder:
#   quarantine_root := media_root.parent / "__aletheia_quarantine__"
QUARANTINE_PREFIX = "__aletheia_quarantine__"


def _now_utc_iso() -> str:
    return (
        datetime.now(timezone.utc)
        .replace(microsecond=0)
        .isoformat()
        .replace("+00:00", "Z")
    )


def _id_from_obj(obj: Dict[str, Any]) -> str:
    return blake3_id(canonical_json_bytes(obj))


def _validate_safety_approval_record(obj: Dict[str, Any]) -> None:
    fn = getattr(safety_validate, "validate_approval_record_strict", None)
    if callable(fn):
        fn(obj)
        return
    fn = getattr(safety_validate, "validate_safety_artifact", None)
    if callable(fn):
        fn(obj)
        return
    raise RuntimeError("No safety approval record validator available")


def _validate_safety_dry_run_report(obj: Dict[str, Any]) -> None:
    fn = getattr(safety_validate, "validate_dry_run_report_strict", None)
    if callable(fn):
        fn(obj)
        return
    fn = getattr(safety_validate, "validate_safety_artifact", None)
    if callable(fn):
        fn(obj)
        return
    raise RuntimeError("No safety dry-run report validator available")


def _id_to_filename(x: str) -> str:
    return x.replace(":", "_")


def _operator_reports_dir(evidence_store_root: Path) -> Path:
    return evidence_store_root / "operator_reports"


def _persist_operator_report(
    *,
    evidence_store_root: Path,
    report_obj: Dict[str, Any],
    report_id: str,
) -> Path:
    out_dir = _operator_reports_dir(evidence_store_root)
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"{_id_to_filename(report_id)}.json"
    data = canonical_json_bytes(report_obj) + b"\n"

    lock_path = out_path.with_suffix(out_path.suffix + ".lock")
    with file_lock(lock_path):
        if out_path.exists():
            existing = out_path.read_bytes()
            if existing != data:
                raise RuntimeError(
                    "IMMUTABILITY VIOLATION: operator report exists with different bytes"
                )
            return out_path
        atomic_write_bytes(out_path, data)
        return out_path


def _file_location_map(file_location_index: Mapping[str, Any]) -> Dict[str, List[str]]:
    entries = file_location_index.get("entries")
    if not isinstance(entries, list) or not entries:
        raise ValueError("file_location_index.entries missing/invalid")

    out: Dict[str, List[str]] = {}
    for e in entries:
        if not isinstance(e, dict):
            continue
        fid = e.get("file_id")
        rels = e.get("relative_paths")
        if isinstance(fid, str) and fid.startswith("blake3:") and isinstance(rels, list) and rels:
            out[fid] = [str(x) for x in rels if isinstance(x, str) and x]
    return out


def _resolve_current_abs(
    *,
    media_root: Path,
    file_id: str,
    file_map: Dict[str, List[str]],
    source_relative_path: Optional[str],
) -> Optional[Path]:
    """
    Resolve the specific instance to operate on.

    If source_relative_path is provided:
      - MUST match one of the known relative_paths for file_id in FileLocationIndex
      - This prevents arbitrary path injection and enables instance-level targeting.

    Otherwise:
      - Deterministic fallback: first relative path in sorted order for file_id.
    """
    rels = sorted(file_map.get(file_id, []))
    if not rels:
        return None

    if isinstance(source_relative_path, str) and source_relative_path:
        if source_relative_path not in rels:
            raise RuntimeError(
                "SOURCE_RELATIVE_PATH_NOT_IN_LOCATION_INDEX: "
                f"file_id={file_id} source_relative_path={source_relative_path}"
            )
        return (media_root / source_relative_path).resolve()

    return (media_root / rels[0]).resolve()


def _quarantine_root_for_media_root(media_root: Path) -> Path:
    # Drive root is the parent directory of the library/media root.
    # Example:
    #   media_root = /run/media/deck/20 TB/Movies
    #   quarantine_root = /run/media/deck/20 TB/__aletheia_quarantine__
    return (media_root.parent / QUARANTINE_PREFIX).resolve()


def _assert_safe_relpath(rel: str) -> None:
    if not isinstance(rel, str) or not rel:
        raise ValueError("invalid empty relpath")
    if rel.startswith(("/", "\\")):
        raise ValueError(f"absolute proposed_path is forbidden: {rel!r}")
    # Basic traversal guard (string form).
    parts = Path(rel).parts
    if any(p == ".." for p in parts):
        raise ValueError(f"path traversal '..' is forbidden in proposed_path: {rel!r}")


def _assert_within_base(*, base: Path, p: Path, what: str) -> None:
    base_r = base.resolve()
    p_r = p.resolve()
    try:
        # Python 3.9+ Path.is_relative_to
        if not p_r.is_relative_to(base_r):  # type: ignore[attr-defined]
            raise RuntimeError(f"{what} escapes base; base={base_r} path={p_r}")
    except AttributeError:
        # Fallback (should not happen on Py3.13)
        base_str = str(base_r).rstrip(os.sep) + os.sep
        if not str(p_r).startswith(base_str):
            raise RuntimeError(f"{what} escapes base; base={base_r} path={p_r}")


def _compute_destination(
    *,
    media_root: Path,
    current_abs: Path,
    action_type: str,
    proposed_path: Optional[str],
    proposed_name: Optional[str],
) -> Path:
    dest_dir = current_abs.parent
    dest_name = current_abs.name

    quarantine_root = _quarantine_root_for_media_root(media_root)

    # MOVE routing:
    # - If proposed_path begins with "__aletheia_quarantine__/", route to drive-root quarantine.
    # - Otherwise, route under media_root.
    if action_type == ACTION_PROPOSE_MOVE:
        if not proposed_path:
            raise ValueError("PROPOSE_MOVE missing proposed_path")
        _assert_safe_relpath(proposed_path)

        if proposed_path == QUARANTINE_PREFIX or proposed_path.startswith(QUARANTINE_PREFIX + "/"):
            # Strip prefix so we don't create __aletheia_quarantine__/__aletheia_quarantine__/...
            rel = proposed_path[len(QUARANTINE_PREFIX) :].lstrip("/")
            if not rel:
                raise ValueError("quarantine proposed_path missing subpath after prefix")
            dest_dir = (quarantine_root / rel).resolve()
            _assert_within_base(base=quarantine_root, p=dest_dir, what="quarantine destination dir")
        else:
            dest_dir = (media_root / proposed_path).resolve()
            _assert_within_base(base=media_root, p=dest_dir, what="media_root destination dir")

    if action_type == ACTION_PROPOSE_RENAME:
        if not proposed_name:
            raise ValueError("PROPOSE_RENAME missing proposed_name")
        dest_name = proposed_name

    # Allow combined (move+rename) if both are present
    if proposed_path:
        _assert_safe_relpath(proposed_path)
        if proposed_path == QUARANTINE_PREFIX or proposed_path.startswith(QUARANTINE_PREFIX + "/"):
            rel = proposed_path[len(QUARANTINE_PREFIX) :].lstrip("/")
            if not rel:
                raise ValueError("quarantine proposed_path missing subpath after prefix")
            dest_dir = (quarantine_root / rel).resolve()
            _assert_within_base(base=quarantine_root, p=dest_dir, what="quarantine destination dir")
        else:
            dest_dir = (media_root / proposed_path).resolve()
            _assert_within_base(base=media_root, p=dest_dir, what="media_root destination dir")

    if proposed_name:
        dest_name = proposed_name

    dest = (dest_dir / dest_name).resolve()

    # Final containment sanity:
    # If dest_dir is under quarantine_root, dest must be too; else under media_root.
    if dest_dir.resolve() == quarantine_root or str(dest_dir.resolve()).startswith(str(quarantine_root) + os.sep):
        _assert_within_base(base=quarantine_root, p=dest, what="quarantine destination path")
    else:
        _assert_within_base(base=media_root, p=dest, what="media_root destination path")

    return dest


def apply_correction_plan_with_approval(
    *,
    correction_plan: Mapping[str, Any],
    dry_run_report: Mapping[str, Any],
    approval_record: Mapping[str, Any],
    file_location_index: Mapping[str, Any],
    media_root: Path,
    evidence_store_root: Path,
) -> Dict[str, Any]:
    """
    Applies rename/move actions from CorrectionPlan ONLY if safety approval allows it.

    Gating:
    - approval_record validates against SafetyApprovalRecordSchema:1
    - decision must be APPROVED
    - correction_plan.plan_id must be in approval_record.plan_ids
    - if dry_run_report exposes approval_request_id, it must equal approval_record.approval_request_id

    Execution:
    - Only PROPOSE_RENAME / PROPOSE_MOVE are executed
    - Collision checks are mandatory
    - Uses os.replace for atomic rename/move
    - Emits an immutable OperatorCorrectionApplyReport to evidence_store_root/operator_reports

    Quarantine routing:
    - If proposed_path starts with "__aletheia_quarantine__/", destination is placed at:
        media_root.parent / "__aletheia_quarantine__" / <rest-of-path>
      (i.e., quarantine exists OUTSIDE the library folder at the drive root.)
    """
    _validate_safety_dry_run_report(dict(dry_run_report))
    _validate_safety_approval_record(dict(approval_record))

    plan_id = str(correction_plan.get("plan_id") or "")
    plan_hash = str(correction_plan.get("plan_hash") or "")
    if not plan_id.startswith("blake3:") or not plan_hash.startswith("blake3:"):
        raise ValueError("correction_plan missing plan_id/plan_hash")

    decision = approval_record.get("decision")
    if decision != "APPROVED":
        report = {
            "schema_version": "OperatorCorrectionApplyReport:1",
            "report_type": "CorrectionApply",
            "created_utc": _now_utc_iso(),
            "plan_id": plan_id,
            "plan_hash": plan_hash,
            "status": "BLOCKED",
            "stop_state": STOP_BLOCKED_HUMAN,
            "blockers": ["BLOCKER_NOT_APPROVED; decision!=APPROVED"],
            "applied": [],
            "skipped": [],
            "errors": [],
        }
        report_id = _id_from_obj({k: v for k, v in report.items() if k != "created_utc"})
        report["report_id"] = report_id
        _persist_operator_report(
            evidence_store_root=evidence_store_root, report_obj=report, report_id=report_id
        )
        return report

    plan_ids = approval_record.get("plan_ids")
    if not (isinstance(plan_ids, list) and plan_ids and all(isinstance(x, str) for x in plan_ids)):
        raise RuntimeError("APPROVAL STRUCTURE ERROR: approval_record.plan_ids missing/invalid")
    if plan_id not in plan_ids:
        raise RuntimeError(
            "APPROVAL BINDING MISMATCH: correction plan_id not present in approval_record.plan_ids"
        )

    # Optional but strong binding if dry_run_report includes approval_request_id
    dry_req = dry_run_report.get("approval_request_id")
    appr_req = approval_record.get("approval_request_id")
    if isinstance(dry_req, str) and dry_req:
        if not isinstance(appr_req, str) or not appr_req:
            raise RuntimeError("APPROVAL BINDING MISSING: approval_record.approval_request_id required")
        if appr_req != dry_req:
            raise RuntimeError(
                "APPROVAL BINDING MISMATCH: approval_request_id differs (dry_run_report vs approval_record)"
            )

    file_map = _file_location_map(file_location_index)

    applied: List[Dict[str, Any]] = []
    skipped: List[Dict[str, Any]] = []
    errors: List[str] = []

    for it in correction_plan.get("plan_items", []) or []:
        if not isinstance(it, dict):
            continue
        action_type = str(it.get("action_type") or "")
        target_file_id = str(it.get("target_file_id") or "")
        item_id = str(it.get("item_id") or "")

        if action_type not in ALLOWED_APPLY_ACTIONS:
            skipped.append(
                {
                    "item_id": item_id,
                    "action_type": action_type,
                    "target_file_id": target_file_id,
                    "reason": "non-executable action_type (dry-run only in this executor)",
                }
            )
            continue

        try:
            cur_abs = _resolve_current_abs(
                media_root=media_root,
                file_id=target_file_id,
                file_map=file_map,
                source_relative_path=it.get("source_relative_path"),
            )
        except Exception as e:
            errors.append(f"item_id={item_id}: resolve_current_abs_error: {type(e).__name__}: {e}")
            continue

        if cur_abs is None:
            skipped.append(
                {
                    "item_id": item_id,
                    "action_type": action_type,
                    "target_file_id": target_file_id,
                    "reason": "missing current path mapping in FileLocationIndex",
                }
            )
            continue

        try:
            dest_abs = _compute_destination(
                media_root=media_root,
                current_abs=cur_abs,
                action_type=action_type,
                proposed_path=it.get("proposed_path"),
                proposed_name=it.get("proposed_name"),
            )
        except Exception as e:
            errors.append(f"item_id={item_id}: destination_compute_error: {type(e).__name__}: {e}")
            continue

        if dest_abs.exists() and dest_abs != cur_abs:
            errors.append(f"item_id={item_id}: collision_detected: dest exists: {dest_abs}")
            continue

        try:
            dest_abs.parent.mkdir(parents=True, exist_ok=True)
        except Exception as e:
            errors.append(f"item_id={item_id}: mkdir failed: {type(e).__name__}: {e}")
            continue

        try:
            os.replace(str(cur_abs), str(dest_abs))
        except Exception as e:
            errors.append(f"item_id={item_id}: os.replace failed: {type(e).__name__}: {e}")
            continue

        applied.append(
            {
                "item_id": item_id,
                "action_type": action_type,
                "target_file_id": target_file_id,
                "from_abs": str(cur_abs),
                "to_abs": str(dest_abs),
            }
        )

    status = "APPLIED" if errors == [] else "PARTIAL"
    stop_state = STOP_RESOLVED if errors == [] else STOP_HALT_STRUCTURAL

    report = {
        "schema_version": "OperatorCorrectionApplyReport:1",
        "report_type": "CorrectionApply",
        "created_utc": _now_utc_iso(),
        "plan_id": plan_id,
        "plan_hash": plan_hash,
        "approval_record_id": str(approval_record.get("artifact_id") or ""),
        "status": status,
        "stop_state": stop_state,
        "blockers": [],
        "applied": applied,
        "skipped": skipped,
        "errors": errors,
    }

    report_id = _id_from_obj({k: v for k, v in report.items() if k != "created_utc"})
    report["report_id"] = report_id
    _persist_operator_report(
        evidence_store_root=evidence_store_root, report_obj=report, report_id=report_id
    )
    return report

---

## Source user message `8d5bdb97-8f26-4e1c-9add-ad33a9508fc3`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m pytest -q
............................................................................................................ [ 82%]
.......................                                                                                      [100%]
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `4cb0c762-3adf-4c4c-9e08-60655197c933`

can I have a folder with nested media folders. so can I have media_library/
     movies/
     tv_shows/
?

---

## Source user message `1767e5da-b435-4e04-977f-36d59e417364`

please give me the command for the tree for my /run/media/deck/20_TB/.  as you can see I renamed my drive and changed some casing issues.

---

## Source user message `36b707cd-f8e6-4e19-ab86-cc84c08dc8d1`

ok, I just want the folders of that tree

---

## Source user message `614b4f28-1d23-49ce-83c5-dae3bdd0bc7e`

ok, WAY too many folders. I'm good with running it against /run/media/deck/20_TB/media_library/
