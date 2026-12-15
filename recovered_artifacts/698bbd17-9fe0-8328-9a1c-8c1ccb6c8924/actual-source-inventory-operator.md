# Actual developer harness and operator source inspections

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9i. AI Operator _ Library Doctor_698bbd17-9fe0-8328-9a1c-8c1ccb6c8924.raw.json` (blob `17d340c1ffafed6b17bfe215d24f9b1241fdaa5d`); Markdown blob `7ffea1f3fd3c8173d45a06c4be4340eccc2d2922`. Historical evidence only, not new authorization or runtime certification.

## Source user message `193fc5fa-e877-4105-9b1e-3444ccbe9083`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,260p' fix_operator.UNSAFE_DISABLED.py
.
# fix_operator.py

import os
import shutil
from pathlib import Path
from typing import List

# Path where the fixes will be applied
MEDIA_ROOT = Path("/run/media/deck/20 TB/diagnosis_test/")  # Replace with your media root

# Quarantine folder for duplicates
QUARANTINE_FOLDER = MEDIA_ROOT / "quarantine"
QUARANTINE_FOLDER.mkdir(parents=True, exist_ok=True)

# Function to rename misnamed files (example)
def rename_misnamed_files(file_path: Path, new_name: str) -> None:
    new_file_path = file_path.parent / new_name
    if not new_file_path.exists():
        file_path.rename(new_file_path)
        print(f"Renamed: {file_path} -> {new_file_path}")
    else:
        print(f"Skipping rename, file already exists: {new_file_path}")

# Function to move duplicate files to quarantine
def move_to_quarantine(file_path: Path) -> None:
    shutil.move(str(file_path), str(QUARANTINE_FOLDER / file_path.name))
    print(f"Moved duplicate to quarantine: {file_path}")

# Main fix operator: scanning, identifying issues, and applying fixes
def fix_library(media_root: Path) -> None:
    for dirpath, _, filenames in os.walk(media_root):
        for filename in filenames:
            file_path = Path(dirpath) / filename
            
            # Example check: if file is misnamed
            if "BAD_NAME" in filename:  # You can refine this logic
                new_name = filename.replace("BAD_NAME", "CORRECT_NAME")
                rename_misnamed_files(file_path, new_name)

            # Example check: if file is a duplicate (same hash check logic can be expanded)
            if filename in os.listdir(QUARANTINE_FOLDER):  # Simplified check, you can add better duplicate logic
                move_to_quarantine(file_path)

            # Organize files into movie/episode directories based on their name
            if "Season" in filename:  # Simplified, replace with a more sophisticated check
                season_folder = media_root / "Seasons" / "Season_1"  # Example, adjust accordingly
                season_folder.mkdir(parents=True, exist_ok=True)
                shutil.move(str(file_path), str(season_folder / file_path.name))
                print(f"Moved to season folder: {file_path} -> {season_folder / file_path.name}")
                
# Run the fixing operation
fix_library(MEDIA_ROOT)
bash: .: filename argument required
.: usage: . filename [arguments]
(2)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `e9addfd9-797a-4c90-a239-3050867b2bf6`

(2)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
rg -n --hidden --no-ignore -S "dev_movies_test|dev_diagnosis_test|quality_snapshot|correction_plan|doctor|operator|dry_run|apply" src/aletheia_forensis | head -n 120
src/aletheia_forensis/quality/ec.py:77:    def apply(code: str, condition: bool) -> None:
src/aletheia_forensis/quality/ec.py:105:    apply("missing_primary_video_stream", video is None)
src/aletheia_forensis/quality/ec.py:108:        apply("missing_video_decode_error_probe", get_attr(video, "decode_errors") is None)
src/aletheia_forensis/quality/ec.py:109:        apply("missing_video_corruption_probe", get_attr(video, "corruption_detected") is None)
src/aletheia_forensis/quality/ec.py:111:    apply("missing_primary_audio_stream", audio is None)
src/aletheia_forensis/quality/ec.py:114:        apply("missing_audio_decode_error_probe", get_attr(audio, "decode_errors") is None)
src/aletheia_forensis/quality/ec.py:115:        apply("missing_audio_dropout_probe", get_attr(audio, "dropouts_detected") is None)
src/aletheia_forensis/identity/build.py:35:    - apply policy logic
src/aletheia_forensis/runners/correction_dry_run.py:39:        fn = getattr(safety_validate, "validate_dry_run_report_strict", None)
src/aletheia_forensis/runners/correction_dry_run.py:54:def _collect_upstream_object_ids(correction_plan: Mapping[str, Any]) -> List[str]:
src/aletheia_forensis/runners/correction_dry_run.py:56:    for it in correction_plan.get("plan_items", []) or []:
src/aletheia_forensis/runners/correction_dry_run.py:69:        pid = str(correction_plan.get("plan_id") or "")
src/aletheia_forensis/runners/correction_dry_run.py:129:def build_safety_dry_run_report_from_correction_plan(
src/aletheia_forensis/runners/correction_dry_run.py:131:    correction_plan: Mapping[str, Any],
src/aletheia_forensis/runners/correction_dry_run.py:144:    plan_id = str(correction_plan.get("plan_id") or "")
src/aletheia_forensis/runners/correction_dry_run.py:146:        raise ValueError("correction_plan.plan_id missing/invalid")
src/aletheia_forensis/runners/correction_dry_run.py:165:    for it in correction_plan.get("plan_items", []) or []:
src/aletheia_forensis/runners/correction_dry_run.py:217:    upstream_object_ids = _collect_upstream_object_ids(correction_plan)
src/aletheia_forensis/runners/quality_snapshot.py:11:def run_quality_snapshot(
src/aletheia_forensis/runners/quality_snapshot.py:25:      we call it that way (this is what test_quality_snapshot_runner monkeypatches).
src/aletheia_forensis/runners/quality_snapshot.py:135:    ap = argparse.ArgumentParser(prog="python -m aletheia_forensis.runners.quality_snapshot")
src/aletheia_forensis/runners/quality_snapshot.py:189:        out_paths = run_quality_snapshot(
src/aletheia_forensis/runners/quality_snapshot.py:201:        print(f"QUALITY_SNAPSHOT_ERROR: {e}", file=sys.stderr)
src/aletheia_forensis/runners/correction_plan_snapshot.py:6:from aletheia_forensis.dupe_mislabel.persist import persist_correction_plan_immutable
src/aletheia_forensis/runners/correction_plan_snapshot.py:9:def persist_correction_plan_snapshot(
src/aletheia_forensis/runners/correction_plan_snapshot.py:12:    correction_plan: Dict[str, Any],
src/aletheia_forensis/runners/correction_plan_snapshot.py:18:      <evidence_store_root>/plans/correction_plans/blake3/<plan_id>.json
src/aletheia_forensis/runners/correction_plan_snapshot.py:20:    return persist_correction_plan_immutable(
src/aletheia_forensis/runners/correction_plan_snapshot.py:22:        correction_plan=correction_plan,
src/aletheia_forensis/runners/operator_reports.py:10:class OperatorReportPersistError(RuntimeError):
src/aletheia_forensis/runners/operator_reports.py:24:def persist_doctor_report(
src/aletheia_forensis/runners/operator_reports.py:30:    Persist a DoctorReport JSON artifact under:
src/aletheia_forensis/runners/operator_reports.py:31:      <evidence_store_root>/operator_reports/<doctor_report_id>.json
src/aletheia_forensis/runners/operator_reports.py:34:    - This is intentionally outside operator/ to preserve operator IO-free import boundary.
src/aletheia_forensis/runners/operator_reports.py:37:    rid = report.get("doctor_report_id")
src/aletheia_forensis/runners/operator_reports.py:39:        raise OperatorReportPersistError("DoctorReport missing doctor_report_id")
src/aletheia_forensis/runners/operator_reports.py:41:    out_dir = evidence_store_root / "operator_reports"
src/aletheia_forensis/safety/schemas/ApprovalRequestSchema_1.json:14:    "dry_run_report_id",
src/aletheia_forensis/safety/schemas/ApprovalRequestSchema_1.json:33:    "dry_run_report_id": { "type": "string", "minLength": 10 },
src/aletheia_forensis/runners/correction_apply.py:20:ALLOWED_APPLY_ACTIONS = {ACTION_PROPOSE_RENAME, ACTION_PROPOSE_MOVE}
src/aletheia_forensis/runners/correction_apply.py:52:def _validate_safety_dry_run_report(obj: Dict[str, Any]) -> None:
src/aletheia_forensis/runners/correction_apply.py:53:    fn = getattr(safety_validate, "validate_dry_run_report_strict", None)
src/aletheia_forensis/runners/correction_apply.py:68:def _operator_reports_dir(evidence_store_root: Path) -> Path:
src/aletheia_forensis/runners/correction_apply.py:69:    return evidence_store_root / "operator_reports"
src/aletheia_forensis/runners/correction_apply.py:72:def _persist_operator_report(
src/aletheia_forensis/runners/correction_apply.py:78:    out_dir = _operator_reports_dir(evidence_store_root)
src/aletheia_forensis/runners/correction_apply.py:89:                    "IMMUTABILITY VIOLATION: operator report exists with different bytes"
src/aletheia_forensis/runners/correction_apply.py:154:def apply_correction_plan_with_approval(
src/aletheia_forensis/runners/correction_apply.py:156:    correction_plan: Mapping[str, Any],
src/aletheia_forensis/runners/correction_apply.py:157:    dry_run_report: Mapping[str, Any],
src/aletheia_forensis/runners/correction_apply.py:169:    - correction_plan.plan_id must be in approval_record.plan_ids
src/aletheia_forensis/runners/correction_apply.py:170:    - if dry_run_report exposes approval_request_id, it must equal approval_record.approval_request_id
src/aletheia_forensis/runners/correction_apply.py:176:    - Emits an immutable OperatorCorrectionApplyReport to evidence_store_root/operator_reports
src/aletheia_forensis/runners/correction_apply.py:178:    _validate_safety_dry_run_report(dict(dry_run_report))
src/aletheia_forensis/runners/correction_apply.py:181:    plan_id = str(correction_plan.get("plan_id") or "")
src/aletheia_forensis/runners/correction_apply.py:182:    plan_hash = str(correction_plan.get("plan_hash") or "")
src/aletheia_forensis/runners/correction_apply.py:184:        raise ValueError("correction_plan missing plan_id/plan_hash")
src/aletheia_forensis/runners/correction_apply.py:189:            "schema_version": "OperatorCorrectionApplyReport:1",
src/aletheia_forensis/runners/correction_apply.py:190:            "report_type": "CorrectionApply",
src/aletheia_forensis/runners/correction_apply.py:203:        _persist_operator_report(
src/aletheia_forensis/runners/correction_apply.py:214:    # Optional but strong binding if dry_run_report includes approval_request_id
src/aletheia_forensis/runners/correction_apply.py:215:    dry_req = dry_run_report.get("approval_request_id")
src/aletheia_forensis/runners/correction_apply.py:221:            raise RuntimeError("APPROVAL BINDING MISMATCH: approval_request_id differs (dry_run_report vs approval_record)")
src/aletheia_forensis/runners/correction_apply.py:229:    for it in correction_plan.get("plan_items", []) or []:
src/aletheia_forensis/runners/correction_apply.py:236:        if action_type not in ALLOWED_APPLY_ACTIONS:
src/aletheia_forensis/runners/correction_apply.py:297:        "schema_version": "OperatorCorrectionApplyReport:1",
src/aletheia_forensis/runners/correction_apply.py:298:        "report_type": "CorrectionApply",
src/aletheia_forensis/runners/correction_apply.py:313:    _persist_operator_report(
src/aletheia_forensis/safety/from_correction_plan.py:61:    dry_run_report: Dict[str, Any]
src/aletheia_forensis/safety/from_correction_plan.py:76:def build_safety_bundle_from_correction_plan(
src/aletheia_forensis/safety/from_correction_plan.py:78:    correction_plan: Dict[str, Any],
src/aletheia_forensis/safety/from_correction_plan.py:83:    if correction_plan.get("schema_version") != "CorrectionPlanSchema:1":
src/aletheia_forensis/safety/from_correction_plan.py:84:        raise ValueError("correction_plan must be CorrectionPlanSchema:1")
src/aletheia_forensis/safety/from_correction_plan.py:86:    upstream_plan_id = correction_plan.get("plan_id")
src/aletheia_forensis/safety/from_correction_plan.py:88:        raise ValueError("correction_plan.plan_id missing/invalid")
src/aletheia_forensis/safety/from_correction_plan.py:105:    plan_items = correction_plan.get("plan_items", [])
src/aletheia_forensis/safety/from_correction_plan.py:107:        raise ValueError("correction_plan.plan_items missing/invalid")
src/aletheia_forensis/safety/from_correction_plan.py:127:        raise ValueError("No valid plan steps derived from correction_plan.plan_items")
src/aletheia_forensis/safety/from_correction_plan.py:145:    dry_run_core: Dict[str, Any] = {
src/aletheia_forensis/safety/from_correction_plan.py:165:    dry_run_for_id = dict(dry_run_core)
src/aletheia_forensis/safety/from_correction_plan.py:166:    dry_run_for_id.pop("created_utc", None)
src/aletheia_forensis/safety/from_correction_plan.py:167:    dry_run_for_id.pop("artifact_id", None)
src/aletheia_forensis/safety/from_correction_plan.py:168:    dry_run_id = _id_from_obj(dry_run_for_id)
src/aletheia_forensis/safety/from_correction_plan.py:169:    dry_run_core["artifact_id"] = dry_run_id
src/aletheia_forensis/safety/from_correction_plan.py:170:    _validate_safety(dry_run_core)
src/aletheia_forensis/safety/from_correction_plan.py:185:        "dry_run_report_id": dry_run_id,
src/aletheia_forensis/safety/from_correction_plan.py:200:        dry_run_report=dry_run_core,
src/aletheia_forensis/safety/build.py:45:def build_dry_run_report(
src/aletheia_forensis/safety/build.py:85:    dry_run_report: Dict[str, Any],
src/aletheia_forensis/safety/build.py:95:            dry_run_report=dry_run_report,
src/aletheia_forensis/safety/build.py:98:            dry_run_report=dry_run_report,
src/aletheia_forensis/safety/build.py:108:        "dry_run_report_id": dry_run_report["artifact_id"],
src/aletheia_forensis/safety/evaluator_types.py:43:    kind: Literal["DRY_RUN"]
src/aletheia_forensis/safety/evaluator_types.py:44:    dry_run_report: JsonDict
src/aletheia_forensis/safety/__init__.py:7:    build_dry_run_report,
src/aletheia_forensis/safety/__init__.py:21:    "build_dry_run_report",
src/aletheia_forensis/dupe_mislabel/schemas/correction_plan.schema.json:15:    "dry_run_only",
src/aletheia_forensis/dupe_mislabel/schemas/correction_plan.schema.json:39:    "dry_run_only": { "const": true },
src/aletheia_forensis/tests/test_correction_apply.py:5:from aletheia_forensis.dupe_mislabel.correction_plan import build_correction_plan, PlanItemInput
src/aletheia_forensis/tests/test_correction_apply.py:6:from aletheia_forensis.runners.correction_dry_run import build_safety_dry_run_report_from_correction_plan
src/aletheia_forensis/tests/test_correction_apply.py:7:from aletheia_forensis.runners.correction_apply import apply_correction_plan_with_approval
src/aletheia_forensis/tests/test_correction_apply.py:34:def test_apply_blocks_without_approval(tmp_path: Path) -> None:
src/aletheia_forensis/tests/test_correction_apply.py:41:    cp = build_correction_plan(
src/aletheia_forensis/tests/test_correction_apply.py:67:    dry = build_safety_dry_run_report_from_correction_plan(
src/aletheia_forensis/tests/test_correction_apply.py:68:        correction_plan=cp,
src/aletheia_forensis/tests/test_correction_apply.py:83:    r = apply_correction_plan_with_approval(
src/aletheia_forensis/tests/test_correction_apply.py:84:        correction_plan=cp,
src/aletheia_forensis/tests/test_correction_apply.py:85:        dry_run_report=dry,
src/aletheia_forensis/tests/test_correction_apply.py:96:def test_apply_rename_when_approved(tmp_path: Path) -> None:
src/aletheia_forensis/tests/test_correction_apply.py:103:    cp = build_correction_plan(
src/aletheia_forensis/tests/test_correction_apply.py:129:    dry = build_safety_dry_run_report_from_correction_plan(
src/aletheia_forensis/tests/test_correction_apply.py:130:        correction_plan=cp,
src/aletheia_forensis/tests/test_correction_apply.py:145:    r = apply_correction_plan_with_approval(
src/aletheia_forensis/tests/test_correction_apply.py:146:        correction_plan=cp,
src/aletheia_forensis/tests/test_correction_apply.py:147:        dry_run_report=dry,
src/aletheia_forensis/safety/evaluator.py:14:    build_dry_run_report,
src/aletheia_forensis/safety/evaluator.py:21:    validate_dry_run_report_strict,
src/aletheia_forensis/safety/evaluator.py:197:    dry_run = build_dry_run_report(
src/aletheia_forensis/safety/evaluator.py:209:    validate_dry_run_report_strict(dry_run)
src/aletheia_forensis/safety/evaluator.py:219:        kind="DRY_RUN",
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `88ff5207-2c5b-40e7-a587-ed3603da7efa`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,260p' src/aletheia_forensis/runners/quality_snapshot.py
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, Iterable, List
import argparse
import inspect
import json
import sys


def run_quality_snapshot(
    *,
    root_evidence_dir: Path,
    policy_snapshot: Any,
    evidence_objects: Iterable[Any],
) -> List[Path]:
    """
    Snapshot-level Quality runner (non-authoritative orchestration).

    CRITICAL: This runner stays permissive for dev harnesses/tests.
    It adapts to the current build_quality_object signature instead of enforcing
    a single strict input shape.

    - If build_quality_object only accepts (policy_snapshot, evidence_object) (legacy),
      we call it that way (this is what test_quality_snapshot_runner monkeypatches).
    - If it requires the newer explicit-id/determinism args, we provide them from
      dict-like EvidenceObjects and dict-like PolicySnapshot records.
    """
    from aletheia_forensis.quality.build import build_quality_object  # type: ignore
    from aletheia_forensis.quality.persist import persist_quality_object  # type: ignore
    from aletheia_forensis.quality.schema import QUALITY_SCHEMA_VERSION  # type: ignore

    sig = inspect.signature(build_quality_object)
    params = set(sig.parameters.keys())

    out: List[Path] = []

    for ev in evidence_objects:
        kwargs: Dict[str, Any] = {
            "policy_snapshot": policy_snapshot,
            "evidence_object": ev,
        }

        needs_new = any(
            k in params
            for k in (
                "evidence_object_id",
                "evidence_snapshot_id",
                "policy_snapshot_id",
                "determinism_envelope",
            )
        )

        if needs_new:
            if not isinstance(policy_snapshot, dict):
                raise ValueError(
                    "quality.build.build_quality_object requires dict policy_snapshot with policy_snapshot_id"
                )
            policy_snapshot_id = policy_snapshot.get("policy_snapshot_id")
            if not isinstance(policy_snapshot_id, str) or not policy_snapshot_id:
                raise ValueError("policy_snapshot missing/invalid 'policy_snapshot_id'")

            if not isinstance(ev, dict):
                raise ValueError("quality.build.build_quality_object requires dict evidence_object with ids")

            evidence_object_id = ev.get("evidence_object_id")
            evidence_snapshot_id = ev.get("evidence_snapshot_id")
            if not isinstance(evidence_object_id, str) or not evidence_object_id:
                raise ValueError("evidence_object missing/invalid 'evidence_object_id'")
            if not isinstance(evidence_snapshot_id, str) or not evidence_snapshot_id:
                raise ValueError("evidence_object missing/invalid 'evidence_snapshot_id'")

            determinism_envelope: Dict[str, Any] = {
                "file_hash": ev.get("file_hash"),
                "extractor_binary_hash": ev.get("extractor_binary_hash"),
                "extractor_config_hash": ev.get("extractor_config_hash"),
                "schema_version": QUALITY_SCHEMA_VERSION,
                "policy_snapshot_id": policy_snapshot_id,
                "evidence_snapshot_id": evidence_snapshot_id,
                "model_hash": None,
                "advisory_retrieval_set_id": None,
            }

            if "evidence_object_id" in params:
                kwargs["evidence_object_id"] = evidence_object_id
            if "evidence_snapshot_id" in params:
                kwargs["evidence_snapshot_id"] = evidence_snapshot_id
            if "policy_snapshot_id" in params:
                kwargs["policy_snapshot_id"] = policy_snapshot_id
            if "determinism_envelope" in params:
                kwargs["determinism_envelope"] = determinism_envelope

        qo = build_quality_object(**kwargs)
        p = persist_quality_object(root_evidence_dir=root_evidence_dir, quality_object=qo)
        out.append(p)

    return out


def _id_to_filename(x: str) -> str:
    return x.replace(":", "_")


def _load_json(path: Path) -> dict:
    obj = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(obj, dict):
        raise ValueError(f"Expected JSON object at {path}")
    return obj


def _policy_snapshot_path(repo_root: Path, policy_snapshot_id: str) -> Path:
    hexv = policy_snapshot_id.split(":", 1)[1]
    return repo_root / "config" / "policies" / "snapshots" / "blake3" / f"blake3_{hexv}.json"


def _evidence_snapshot_path(repo_root: Path, evidence_snapshot_id: str) -> Path:
    hexv = evidence_snapshot_id.split(":", 1)[1]
    return repo_root / "evidence_store" / "snapshots" / "blake3" / f"blake3_{hexv}.json"


def _iter_evidence_objects(repo_root: Path) -> Iterable[dict]:
    root = repo_root / "evidence_store" / "objects" / "blake3"
    if not root.exists():
        return []
    for p in root.rglob("*.json"):
        try:
            obj = json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            continue
        if isinstance(obj, dict):
            yield obj


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="python -m aletheia_forensis.runners.quality_snapshot")
    ap.add_argument("root_evidence_dir", help="Target root directory for persisted QualityObjects")
    ap.add_argument("--repo-root", required=True, help="Repo root containing config/ and evidence_store/")
    ap.add_argument("--policy-snapshot-id", required=True, help="Policy snapshot id (e.g. blake3:<hex>)")
    ap.add_argument("--evidence-snapshot-id", required=True, help="Evidence snapshot id (e.g. blake3:<hex>)")
    ap.add_argument("--print-paths", action="store_true", help="Print persisted paths (one per line)")
    args = ap.parse_args(argv)

    repo_root = Path(args.repo_root)
    out_root = Path(args.root_evidence_dir)

    policy_snapshot_id = args.policy_snapshot_id
    evidence_snapshot_id = args.evidence_snapshot_id

    try:
        policy_path = _policy_snapshot_path(repo_root, policy_snapshot_id)
        snap_path = _evidence_snapshot_path(repo_root, evidence_snapshot_id)

        policy_record = _load_json(policy_path)
        snap_record = _load_json(snap_path)

        # Sanity check: enforce requested IDs match file contents
        if policy_record.get("policy_snapshot_id") != policy_snapshot_id:
            raise ValueError("policy snapshot id mismatch (file content does not match requested id)")
        if snap_record.get("evidence_snapshot_id") != evidence_snapshot_id:
            raise ValueError("evidence snapshot id mismatch (file content does not match requested id)")

        # EvidenceSnapshotSchema:1 has: files: [{file_id, byte_size}, ...]
        files = snap_record.get("files")
        if not isinstance(files, list):
            raise ValueError("evidence snapshot missing/invalid 'files' list")
        file_hashes = set()
        for f in files:
            if isinstance(f, dict):
                fid = f.get("file_id")
                if isinstance(fid, str) and fid:
                    file_hashes.add(fid)

        if not file_hashes:
            raise ValueError("evidence snapshot has no file_ids")

        matched: list[dict] = []
        for ev in _iter_evidence_objects(repo_root):
            if ev.get("object_type") != "EvidenceObject":
                continue
            if ev.get("evidence_snapshot_id") != evidence_snapshot_id:
                continue
            if ev.get("file_hash") not in file_hashes:
                continue
            matched.append(ev)

        if not matched:
            raise ValueError("No matching EvidenceObjects found for evidence_snapshot_id + file set")

        out_paths = run_quality_snapshot(
            root_evidence_dir=out_root,
            policy_snapshot=policy_record,
            evidence_objects=matched,
        )

        if args.print_paths:
            for p in out_paths:
                print(str(p))

        return 0
    except Exception as e:
        print(f"QUALITY_SNAPSHOT_ERROR: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `c7bf58f3-1972-4f10-8ecd-555c62e7d1de`

    raise SystemExit(main())(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \                          cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,260p' src/aletheia_forensis/dev_diagnosis_test.py
# src/aletheia_forensis/dev_diagnosis_test.py

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
from pathlib import Path
from typing import Any, Callable, Dict, Iterable, List, Mapping, Optional, Tuple

from blake3 import blake3

from aletheia_forensis.core.hashing import blake3_hash
from aletheia_forensis.evidence.object import EvidenceObject, persist_evidence_object_immutable
from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot
from aletheia_forensis.operator.build import build_doctor_report
from aletheia_forensis.operator.runner import run_operator
from aletheia_forensis.operator.validate import validate_doctor_report_dict
from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot
from aletheia_forensis.runners.operator_reports import persist_doctor_report


_VIDEO_EXTS = {
    ".mkv",
    ".mp4",
    ".avi",
    ".mov",
    ".m4v",
    ".wmv",
    ".flv",
    ".webm",
}

_TOOLCHAIN_MANIFEST_ID = "toolchain_dev_diagnosis_test_v1"

_OPERATOR_SCOPE_SCHEMA_ID = "https://aletheia-forensis/schemas/operator/OperatorScopeSchema_1.json"
_DOCTOR_REPORT_SCHEMA_ID = "https://aletheia-forensis/schemas/operator/DoctorReportSchema_1.json"

# Runtime bucketing for candidate grouping (seconds).
_RUNTIME_BUCKET_SECONDS = 10

# Weak episodic duration heuristic window (seconds).
# Diagnostic-only; does NOT assert identity.
_EPISODIC_WEAK_MIN_SECONDS = 18 * 60   # 18 minutes
_EPISODIC_WEAK_MAX_SECONDS = 90 * 60   # 90 minutes

# Episodic cluster heuristic:
# IMPORTANT HARDENING:
#  - Require >=3 files in a tight duration band to treat cluster as episodic-like.
#    This avoids false positives where a movie exists in two quality variants (common case).
#  - This still catches mini-series disc rips like your "V" case (3 disks).
_EPISODIC_CLUSTER_MIN_FILES = 3
_EPISODIC_CLUSTER_REL_TOL = 0.05  # 5%
_EPISODIC_CLUSTER_MIN_SECONDS = 10 * 60   # ignore tiny clips
_EPISODIC_CLUSTER_MAX_SECONDS = 12 * 60 * 60  # ignore absurd concatenations


def _iter_media_files(root: Path) -> Iterable[Path]:
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames.sort()
        filenames.sort()
        for fn in filenames:
            p = Path(dirpath) / fn
            if p.suffix.lower() in _VIDEO_EXTS:
                yield p


def _blake3_file_streaming(path: Path, chunk_size: int = 1024 * 1024) -> str:
    h = blake3()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(chunk_size), b""):
            h.update(chunk)
    return f"blake3:{h.hexdigest()}"


def _bucket_seconds(raw_seconds: float, bucket: int) -> int:
    # Deterministic "round half up" bucketing (avoid Python's ties-to-even round()).
    if bucket <= 0:
        raise ValueError("bucket must be > 0")
    if raw_seconds < 0:
        # durations should not be negative; keep deterministic behavior anyway
        q = raw_seconds / float(bucket)
        return int(q - 0.5) * bucket
    q = raw_seconds / float(bucket)
    return int(q + 0.5) * bucket


def _ffprobe_probe(path: Path) -> Dict[str, Any]:
    """
    Authoritative-derived probe (bytes -> ffprobe).
    Returns a dict with:
      - ok: bool
      - duration_raw: float|None
      - duration_rounded_seconds: int|None
      - format_tags: dict[str,str]
      - stream_tags: list[dict[str,str]]
      - chapters: list[dict]  (as returned by ffprobe)
      - errors: list[str]     (descriptive telemetry only)
    """
    cmd = [
        "ffprobe",
        "-v",
        "error",
        "-print_format",
        "json",
        "-show_format",
        "-show_streams",
        "-show_chapters",
        str(path),
    ]

    try:
        proc = subprocess.run(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
            text=True,
        )
    except FileNotFoundError:
        return {
            "ok": False,
            "duration_raw": None,
            "duration_rounded_seconds": None,
            "format_tags": {},
            "stream_tags": [],
            "chapters": [],
            "errors": ["ffprobe_not_found"],
        }

    if proc.returncode != 0:
        return {
            "ok": False,
            "duration_raw": None,
            "duration_rounded_seconds": None,
            "format_tags": {},
            "stream_tags": [],
            "chapters": [],
            "errors": ["ffprobe_returncode_nonzero"],
        }

    try:
        payload = json.loads(proc.stdout)
    except Exception:
        return {
            "ok": False,
            "duration_raw": None,
            "duration_rounded_seconds": None,
            "format_tags": {},
            "stream_tags": [],
            "chapters": [],
            "errors": ["ffprobe_json_parse_failed"],
        }

    fmt = payload.get("format")
    if not isinstance(fmt, dict):
        fmt = {}

    # duration
    duration_raw: Optional[float]
    duration_rounded_seconds: Optional[int]
    try:
        duration_raw = float(fmt.get("duration"))
        if duration_raw <= 0:
            duration_raw = None
    except Exception:
        duration_raw = None

    if duration_raw is None:
        duration_rounded_seconds = None
    else:
        duration_rounded_seconds = int(round(duration_raw))

    # tags
    format_tags: Dict[str, str] = {}
    tags = fmt.get("tags")
    if isinstance(tags, dict):
        for k, v in tags.items():
            if isinstance(k, str) and v is not None:
                format_tags[k] = str(v)

    stream_tags: List[Dict[str, str]] = []
    streams = payload.get("streams")
    if isinstance(streams, list):
        for s in streams:
            if not isinstance(s, dict):
                continue
            st = s.get("tags")
            if isinstance(st, dict):
                out: Dict[str, str] = {}
                for k, v in st.items():
                    if isinstance(k, str) and v is not None:
                        out[k] = str(v)
                if out:
                    stream_tags.append(out)

    chapters = payload.get("chapters")
    if not isinstance(chapters, list):
        chapters = []

    return {
        "ok": True,
        "duration_raw": duration_raw,
        "duration_rounded_seconds": duration_rounded_seconds,
        "format_tags": format_tags,
        "stream_tags": stream_tags,
        "chapters": chapters,
        "errors": [],
    }


def _tags_indicate_episodic(format_tags: Dict[str, str], stream_tags: List[Dict[str, str]]) -> Tuple[bool, Optional[str]]:
    """
    Conservative: only return True on explicit season/episode-style markers.
    """
    episodic_keys = {
        "season",
        "season_number",
        "episode",
        "episode_id",
        "episode_sort",
        "episode_number",
        "tvseason",
        "tvepisode",
        "tvepisodeid",
        "tvshow",
        "show",
        "series",
    }

    def _check_tag_dict(d: Dict[str, str]) -> Optional[str]:
        for k in d.keys():
            kl = k.strip().lower()
            if kl in episodic_keys:
                return f"tag_key:{k}"
        # accept "s01e02" in tag values (very conservative)
        for k, v in d.items():
            if not isinstance(v, str):
                continue
            vl = v.lower()
            for i in range(0, max(0, len(vl) - 5)):
                chunk = vl[i : i + 6]
                if (
                    len(chunk) == 6
                    and chunk[0] == "s"
                    and chunk[3] == "e"
                    and chunk[1:3].isdigit()
                    and chunk[4:6].isdigit()
                ):
                    return f"tag_value_sxxeyy:{k}"
        return None

    r = _check_tag_dict(format_tags)
    if r is not None:
        return True, r

    for st in stream_tags:
        r = _check_tag_dict(st)
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `e61f48d0-45f0-46c0-8981-eb8bb5a6a054`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '260,560p' src/aletheia_forensis/dev_diagnosis_test.py
        r = _check_tag_dict(st)
        if r is not None:
            return True, r

    return False, None


def _chapters_indicate_episodic(chapters: List[Dict[str, Any]]) -> Tuple[bool, Optional[str]]:
    """
    Conservative heuristic:
      - If there are a small number of long chapters of similar duration, treat as episodic candidate.
      - Targets multi-episode-in-one-file cases while avoiding movies with many short chapters.
    """
    n = len(chapters)
    if n < 2:
        return False, None

    if n > 12:
        return False, None

    durs: List[float] = []
    for ch in chapters:
        if not isinstance(ch, dict):
            continue
        try:
            st = float(ch.get("start_time"))
            et = float(ch.get("end_time"))
        except Exception:
            continue
        dur = et - st
        if dur > 0:
            durs.append(dur)

    if len(durs) < 2:
        return False, None

    long = [d for d in durs if d >= 15 * 60]
    if len(long) < 2:
        return False, None

    long_sorted = sorted(long)
    mn = long_sorted[0]
    mx = long_sorted[-1]
    if mn <= 0:
        return False, None

    if (mx / mn) > 1.5:
        return False, None

    return True, f"chapters_long_similar:n={n},long={len(long)},min={mn:.1f},max={mx:.1f}"


def _duration_is_in_weak_episode_window(duration_raw: Optional[float]) -> Tuple[bool, Optional[str]]:
    """
    Weak single-file heuristic: typical TV episode duration window.
    """
    if duration_raw is None:
        return False, None
    if duration_raw < _EPISODIC_WEAK_MIN_SECONDS:
        return False, None
    if duration_raw > _EPISODIC_WEAK_MAX_SECONDS:
        return False, None
    return True, f"duration_weak_window:{duration_raw:.3f}s"


def _compute_episodic_cluster_members(duration_by_oid: Dict[str, float]) -> Dict[str, str]:
    """
    Returns mapping oid -> reason for oids that appear to be part of an "episodic cluster".

    Definition:
      - Consider only durations within [_EPISODIC_CLUSTER_MIN_SECONDS, _EPISODIC_CLUSTER_MAX_SECONDS]
      - Sort durations.
      - Any window of size >= _EPISODIC_CLUSTER_MIN_FILES where max <= min*(1+tol)
        marks all members in that window as cluster members.
    Deterministic.
    """
    items: List[Tuple[float, str]] = []
    for oid, dur in duration_by_oid.items():
        if dur is None:
            continue
        if dur < _EPISODIC_CLUSTER_MIN_SECONDS:
            continue
        if dur > _EPISODIC_CLUSTER_MAX_SECONDS:
            continue
        items.append((float(dur), oid))

    items.sort(key=lambda x: (x[0], x[1]))

    out: Dict[str, str] = {}
    n = len(items)
    tol = _EPISODIC_CLUSTER_REL_TOL

    j = 0
    for i in range(n):
        if j < i:
            j = i
        base = items[i][0]
        if base <= 0:
            continue

        max_allowed = base * (1.0 + tol)
        while j < n and items[j][0] <= max_allowed:
            j += 1

        window = items[i:j]
        if len(window) >= _EPISODIC_CLUSTER_MIN_FILES:
            dmin = window[0][0]
            dmax = window[-1][0]
            reason = f"duration_cluster:n={len(window)},rel_tol={tol:.3f},min={dmin:.3f},max={dmax:.3f}"
            for _, oid in window:
                out.setdefault(oid, reason)

    return out


def _make_doctor(
    *,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    toolchain_manifest_id: str,
    operator_scope: Dict[str, Any],
    input_artifact_ids: List[str],
    inputs: List[Dict[str, Any]],
    file_hash_to_evidence_object_ids: Dict[str, List[str]],
    file_hash_to_paths: Dict[str, List[str]],
    duration_bucket_to_evidence_object_ids: Dict[int, List[str]],
    duration_bucket_to_paths: Dict[int, List[str]],
    evidence_object_id_to_file_hash: Dict[str, str],
    ffprobe_available: bool,
    runtime_bucket_seconds: int,
    episodic_candidate_oids: List[str],
    episodic_candidate_reasons: Dict[str, str],
    episodic_candidate_paths: Dict[str, str],
) -> Callable[[Mapping[str, Any]], Mapping[str, Any]]:

    def doctor(_: Mapping[str, Any]) -> Mapping[str, Any]:
        findings: List[Dict[str, Any]] = []

        # Exact duplicates: authoritative by file_hash.
        dup_hashes = [h for h, ps in file_hash_to_paths.items() if len(ps) > 1]
        for h in sorted(dup_hashes):
            oids = sorted(set(file_hash_to_evidence_object_ids.get(h, [])))
            path_lines = "\n".join(f" - {p}" for p in sorted(file_hash_to_paths[h]))
            findings.append(
                {
                    "finding_code": "DUPLICATE_CONTENT",
                    "severity": "ACTIONABLE",
                    "stop_state": "BLOCKED_HUMAN",
                    "authoritative_refs": oids,
                    "recommended_action": "REVIEW_DUPLICATES",
                    "explanation": (
                        f"Same file_hash detected at multiple paths.\n"
                        f"file_hash: {h}\n"
                        f"paths:\n{path_lines}"
                    ),
                }
            )

        # Runtime candidates: authoritative-derived (ffprobe).
        if ffprobe_available:
            for bucket_sec, oids_any in duration_bucket_to_evidence_object_ids.items():
                oids = sorted(set(oids_any))
                if len(oids) <= 1:
                    continue

                hashes = {evidence_object_id_to_file_hash.get(oid) for oid in oids}
                hashes.discard(None)
                if len(hashes) <= 1:
                    continue

                path_lines = "\n".join(
                    f" - {p}" for p in sorted(duration_bucket_to_paths.get(bucket_sec, []))
                )
                findings.append(
                    {
                        "finding_code": "POSSIBLE_SAME_RUNTIME",
                        "severity": "WARNING",
                        "stop_state": "UNKNOWN_PENDING",
                        "authoritative_refs": oids,
                        "recommended_action": "RUN_IDENTITY_AND_QUALITY_PIPELINE",
                        "explanation": (
                            "Multiple distinct EvidenceObjects fall into the same ffprobe-derived runtime bucket.\n"
                            f"runtime_bucket_seconds: {bucket_sec} (bucket_size={runtime_bucket_seconds})\n"
                            f"paths:\n{path_lines}"
                        ),
                    }
                )

        # Episodic/TV candidate content: authoritative-derived.
        if episodic_candidate_oids:
            lines: List[str] = []
            for oid in sorted(set(episodic_candidate_oids)):
                reason = episodic_candidate_reasons.get(oid, "unknown_reason")
                p = episodic_candidate_paths.get(oid, "unknown_path")
                lines.append(f" - {oid} | {reason} | {p}")

            findings.append(
                {
                    "finding_code": "POSSIBLE_EPISODIC_CONTENT",
                    "severity": "WARNING",
                    "stop_state": "UNKNOWN",
                    "authoritative_refs": sorted(set(episodic_candidate_oids)),
                    "recommended_action": "RUN_IDENTITY_AND_QUALITY_PIPELINE",
                    "explanation": (
                        "One or more files appear to be episodic/TV-like based on ffprobe-derived metadata "
                        "(tags/chapters) and/or multi-file duration clustering (>=3 similar files) and/or a weak "
                        "episode-duration window. This is diagnostic only and does not assert identity.\n"
                        "evidence_object_id | reason | path:\n"
                        + "\n".join(lines)
                    ),
                }
            )

        # Baseline finding required by schema: findings must be non-empty.
        if not findings:
            findings.append(
                {
                    "finding_code": "NO_ISSUES_DETECTED",
                    "severity": "INFO",
                    "stop_state": "RESOLVED",
                    "authoritative_refs": [evidence_snapshot_id],
                    "explanation": "No diagnostic issues detected from authoritative-derived inputs for this scope.",
                }
            )

        report = {
            "schema_id": _DOCTOR_REPORT_SCHEMA_ID,
            "schema_version": "1.0",
            "doctor_report_id": "dr_placeholder",
            "evidence_snapshot_id": evidence_snapshot_id,
            "policy_snapshot_id": policy_snapshot_id,
            "toolchain_manifest_id": toolchain_manifest_id,
            "operator_scope": dict(operator_scope),
            "inputs": list(inputs),
            "findings": findings,
            "determinism": {
                "input_artifact_ids": sorted(input_artifact_ids),
                "model_hash": None,
                "advisory_retrieval_set_id": None,
            },
        }

        built = build_doctor_report(report)
        validate_doctor_report_dict(built)
        return built

    return doctor


def main(argv: List[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        prog="dev_diagnosis_test",
        description="Persist PolicySnapshot + EvidenceSnapshot + EvidenceObjects and run operator diagnostics.",
    )
    parser.add_argument(
        "media_root",
        type=str,
        help="Path to a small test folder containing movies, TV episodes, or mixed content.",
    )
    args = parser.parse_args(argv)

    media_root = Path(args.media_root).expanduser().resolve()
    if not media_root.exists() or not media_root.is_dir():
        raise SystemExit(f"media_root must be an existing directory: {media_root}")

    project_root = Path(__file__).resolve().parents[2]
    root_config_dir = project_root / "config"
    root_evidence_dir = project_root / "evidence_store"

    # 1) PolicySnapshot (idempotent)
    policy_rec = persist_policy_snapshot(
        root_config_dir=root_config_dir,
        schema_version="PolicySnapshotSchema:1",
        policy_obj={
            "policy_snapshot_version": "1.0",
            "expected_probes": [],
            "notes": f"dev_diagnosis_test: {media_root}",
        },
    )

    # 2) Extractor provenance (local filesystem scanner)
    extractor_config_bytes = b"dev_diagnosis_test:local_fs:v1"
    extractor = {
        "schema_version": "ExtractorProvenanceSchema:1",
        "extractor_name": "dev_diagnosis_test_local_fs",
        "extractor_binary_hash": "blake3:" + ("0" * 64),
        "extractor_binary_hash_method": "manifest_v1",
        "extractor_config_hash": "blake3:" + blake3_hash(extractor_config_bytes),
    }

    # 3) Enumerate files and compute hashes
    files: List[Tuple[str, int]] = []
    paths: List[Path] = []
    by_hash: Dict[str, List[str]] = {}

    for p in _iter_media_files(media_root):
        file_hash = _blake3_file_streaming(p)
        size = p.stat().st_size
        files.append((file_hash, size))
        paths.append(p)
        by_hash.setdefault(file_hash, []).append(str(p))
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `4ac7a4c9-7177-42e2-9803-ebf6f8425ba9`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '560,920p' src/aletheia_forensis/dev_diagnosis_test.py
        by_hash.setdefault(file_hash, []).append(str(p))

    if not files:
        raise SystemExit(f"No video files found under: {media_root}")

    # 4) EvidenceSnapshot
    snap = persist_evidence_snapshot(
        root_evidence_dir=root_evidence_dir,
        policy_snapshot_id=policy_rec.policy_snapshot_id,
        extractors=[extractor],
        files=files,
    )

    # 5) EvidenceObjects
    evidence_object_ids: List[str] = []
    file_hash_to_evidence_object_ids: Dict[str, List[str]] = {}
    evidence_object_id_to_file_hash: Dict[str, str] = {}

    duration_bucket_to_evidence_object_ids: Dict[int, List[str]] = {}
    duration_bucket_to_paths: Dict[int, List[str]] = {}

    ffprobe_available = shutil.which("ffprobe") is not None
    ffprobe_durations: List[Tuple[str, float, int]] = []

    # For episodic detection derived from ffprobe:
    duration_by_oid: Dict[str, float] = {}
    per_oid_weak_duration_window: Dict[str, str] = {}
    per_oid_tags_reason: Dict[str, str] = {}
    per_oid_chapters_reason: Dict[str, str] = {}

    episodic_candidate_oids: List[str] = []
    episodic_candidate_reasons: Dict[str, str] = {}
    episodic_candidate_paths: Dict[str, str] = {}

    for (file_hash, size), p in zip(files, paths):
        ev = EvidenceObject.build(
            evidence_snapshot_id=snap["evidence_snapshot_id"],
            policy_snapshot_id=policy_rec.policy_snapshot_id,
            file_hash=file_hash,
            extractor_binary_hash=extractor["extractor_binary_hash"],
            extractor_config_hash=extractor["extractor_config_hash"],
            file_size=size,
        )

        persist_evidence_object_immutable(
            evidence_store_root=root_evidence_dir,
            obj=ev,
        )

        evidence_object_ids.append(ev.evidence_object_id)
        file_hash_to_evidence_object_ids.setdefault(file_hash, []).append(ev.evidence_object_id)
        evidence_object_id_to_file_hash[ev.evidence_object_id] = file_hash

        if ffprobe_available:
            probe = _ffprobe_probe(p)

            raw = probe.get("duration_raw")
            sec_round = probe.get("duration_rounded_seconds")
            if isinstance(raw, float) and isinstance(sec_round, int):
                ffprobe_durations.append((str(p), raw, sec_round))
                duration_by_oid[ev.evidence_object_id] = raw

                bucket = _bucket_seconds(raw, _RUNTIME_BUCKET_SECONDS)
                duration_bucket_to_evidence_object_ids.setdefault(bucket, []).append(ev.evidence_object_id)
                duration_bucket_to_paths.setdefault(bucket, []).append(str(p))

                d_ok, d_reason = _duration_is_in_weak_episode_window(raw)
                if d_ok and d_reason is not None:
                    per_oid_weak_duration_window[ev.evidence_object_id] = d_reason

            if bool(probe.get("ok")):
                format_tags = probe.get("format_tags") if isinstance(probe.get("format_tags"), dict) else {}
                stream_tags = probe.get("stream_tags") if isinstance(probe.get("stream_tags"), list) else []
                chapters = probe.get("chapters") if isinstance(probe.get("chapters"), list) else []

                t_ok, t_reason = _tags_indicate_episodic(format_tags, stream_tags)
                c_ok, c_reason = _chapters_indicate_episodic(chapters)

                if t_ok and t_reason is not None:
                    per_oid_tags_reason[ev.evidence_object_id] = t_reason
                if c_ok and c_reason is not None:
                    per_oid_chapters_reason[ev.evidence_object_id] = c_reason

    # Compute cluster-based episodic members across the whole scan.
    cluster_members = _compute_episodic_cluster_members(duration_by_oid)

    # Build deterministic oid->path mapping for explanation only.
    oid_to_path: Dict[str, str] = {}
    for (_, _), p, oid in zip(files, paths, evidence_object_ids):
        oid_to_path[oid] = str(p)

    # Final candidate selection (deterministic):
    # strong: tags OR chapters OR cluster(>=3 members)
    # weak:  weak duration window (single-file hint; helps BONES-style rips)
    all_oids_sorted = sorted(evidence_object_ids)
    for oid in all_oids_sorted:
        strong_reason: Optional[str] = None
        if oid in per_oid_tags_reason:
            strong_reason = per_oid_tags_reason[oid]
        elif oid in per_oid_chapters_reason:
            strong_reason = per_oid_chapters_reason[oid]
        elif oid in cluster_members:
            strong_reason = cluster_members[oid]

        if strong_reason is not None:
            episodic_candidate_oids.append(oid)
            episodic_candidate_reasons[oid] = strong_reason
            episodic_candidate_paths[oid] = oid_to_path.get(oid, "unknown_path")

    # Weak-only candidates (only add if not already strong).
    for oid in all_oids_sorted:
        if oid in episodic_candidate_reasons:
            continue
        if oid in per_oid_weak_duration_window:
            episodic_candidate_oids.append(oid)
            episodic_candidate_reasons[oid] = per_oid_weak_duration_window[oid]
            episodic_candidate_paths[oid] = oid_to_path.get(oid, "unknown_path")

    print("DEV_DIAGNOSIS_TEST_OK")
    print("media_root:", str(media_root))
    print("policy_snapshot_id:", policy_rec.policy_snapshot_id)
    print("evidence_snapshot_id:", snap["evidence_snapshot_id"])
    print("toolchain_manifest_id:", _TOOLCHAIN_MANIFEST_ID)
    print("num_files:", len(files))

    print("ffprobe_available:", bool(ffprobe_available))
    if ffprobe_available:
        print("ffprobe_durations (path | raw_seconds | rounded_seconds):")
        for path_s, raw_s, sec_s in sorted(ffprobe_durations, key=lambda x: x[0]):
            print(f" - {path_s} | {raw_s} | {sec_s}")

        print("episodic_candidates (evidence_object_id | reason | path):")
        for oid in sorted(set(episodic_candidate_oids)):
            print(
                f" - {oid} | {episodic_candidate_reasons.get(oid, 'unknown_reason')} | {episodic_candidate_paths.get(oid, 'unknown_path')}"
            )

    # 6) Operator doctor report
    operator_scope = {
        "schema_id": _OPERATOR_SCOPE_SCHEMA_ID,
        "schema_version": "1.0",
        "identity_scope_ids": ["identity_scope_dev_diagnosis_test"],
        "allowed_issue_types": ["DUPLICATE", "QUALITY_DIVERGENCE"],
    }

    inputs = [
        {"artifact_id": snap["evidence_snapshot_id"], "schema_key": "evidence_snapshot", "authoritative": True},
        {"artifact_id": policy_rec.policy_snapshot_id, "schema_key": "policy_snapshot", "authoritative": True},
    ]
    for oid in sorted(evidence_object_ids):
        inputs.append({"artifact_id": oid, "schema_key": "evidence_object", "authoritative": True})

    doctor = _make_doctor(
        evidence_snapshot_id=snap["evidence_snapshot_id"],
        policy_snapshot_id=policy_rec.policy_snapshot_id,
        toolchain_manifest_id=_TOOLCHAIN_MANIFEST_ID,
        operator_scope=operator_scope,
        input_artifact_ids=[i["artifact_id"] for i in inputs],
        inputs=inputs,
        file_hash_to_evidence_object_ids=file_hash_to_evidence_object_ids,
        file_hash_to_paths=by_hash,
        duration_bucket_to_evidence_object_ids=duration_bucket_to_evidence_object_ids,
        duration_bucket_to_paths=duration_bucket_to_paths,
        evidence_object_id_to_file_hash=evidence_object_id_to_file_hash,
        ffprobe_available=ffprobe_available,
        runtime_bucket_seconds=_RUNTIME_BUCKET_SECONDS,
        episodic_candidate_oids=sorted(set(episodic_candidate_oids)),
        episodic_candidate_reasons=dict(episodic_candidate_reasons),
        episodic_candidate_paths=dict(episodic_candidate_paths),
    )

    report = run_operator(operator_scope=operator_scope, doctor=doctor)
    validate_doctor_report_dict(dict(report))

    report_path = persist_doctor_report(
        evidence_store_root=root_evidence_dir,
        report=report,
    )

    print("doctor_report_id:", report["doctor_report_id"])
    print("doctor_report_path:", str(report_path))
    print("doctor_findings:", len(report["findings"]))

    loaded = json.loads(report_path.read_text(encoding="utf-8"))
    validate_doctor_report_dict(loaded)

    # Deterministic expected finding codes derived from authoritative-derived facts
    expected: List[str] = []

    has_dupes = any(len(ps) > 1 for ps in by_hash.values())
    if has_dupes:
        expected.append("DUPLICATE_CONTENT")

    has_runtime_candidates = False
    if ffprobe_available:
        for bucket_sec, oids_any in duration_bucket_to_evidence_object_ids.items():
            oids = sorted(set(oids_any))
            if len(oids) <= 1:
                continue
            hashes = {evidence_object_id_to_file_hash.get(oid) for oid in oids}
            hashes.discard(None)
            if len(hashes) > 1:
                has_runtime_candidates = True
                break
    if has_runtime_candidates:
        expected.append("POSSIBLE_SAME_RUNTIME")

    if len(set(episodic_candidate_oids)) > 0:
        expected.append("POSSIBLE_EPISODIC_CONTENT")

    if not expected:
        expected.append("NO_ISSUES_DETECTED")

    codes = sorted(f["finding_code"] for f in loaded["findings"])
    assert codes == sorted(expected), (codes, expected)

    print("doctor_findings_verified:", ",".join(codes))


if __name__ == "__main__":
    main()
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `0e051da5-7b2f-4399-96f3-b57a0d6a9c79`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,260p' src/aletheia_forensis/operator/runner.py
# src/aletheia_forensis/operator/runner.py

from __future__ import annotations

from typing import Any, Callable, Dict, Mapping, Optional


class OperatorRunnerError(RuntimeError):
    """
    Raised when operator execution is invoked incorrectly or violates runner contract.
    """
    pass


# A "Doctor" is a pure function from an OperatorScope-like mapping to an output mapping.
# The runner does NOT do IO and does NOT assume any concrete output schema here.
DoctorFn = Callable[[Mapping[str, Any]], Mapping[str, Any]]


def run_operator(
    *,
    operator_scope: Mapping[str, Any],
    doctor: DoctorFn,
    advisory_packet: Optional[Mapping[str, Any]] = None,
) -> Dict[str, Any]:
    """
    Operator runtime seam (IO-FREE).

    This module exists to provide a stable import path:
      aletheia_forensis.operator.runner

    Contract:
    - No filesystem access (enforced by operator import-boundary tests elsewhere)
    - Deterministic: the runner is deterministic iff `doctor` is deterministic
    - No authority leakage: advisory input is passed through for explanation only;
      authoritative decisions must be driven by authoritative artifacts, not advisory

    Inputs:
    - operator_scope: validated OperatorScope-like mapping (validation is performed
      by the caller or by higher-level orchestration; this runner stays narrow)
    - doctor: callable implementing "diagnose -> report" logic (pure, no IO)
    - advisory_packet: optional advisory context for explanation only

    Output:
    - dict: a JSON-serializable mapping (the concrete schema is defined in Subsystem 9b)
    """
    if not isinstance(operator_scope, Mapping):
        raise OperatorRunnerError("operator_scope must be a mapping")

    if not callable(doctor):
        raise OperatorRunnerError("doctor must be callable")

    # advisory_packet is intentionally optional and passthrough.
    # DO NOT require it; advisory must never be authoritative.
    if advisory_packet is not None and not isinstance(advisory_packet, Mapping):
        raise OperatorRunnerError("advisory_packet must be a mapping when provided")

    # Delegate to doctor (pure, IO-free by subsystem design)
    out = doctor(operator_scope)

    if not isinstance(out, Mapping):
        raise OperatorRunnerError("doctor must return a mapping")

    # Return a plain dict copy to avoid callers receiving a view/proxy object.
    result: Dict[str, Any] = dict(out)

    # Attach advisory for explanation only (if present). This does not affect decisions.
    if advisory_packet is not None:
        # Keep the key name explicit and stable.
        result.setdefault("advisory", dict(advisory_packet))

    return result
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `51177eac-4ef2-47bb-a58d-d380c8bf6e43`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,260p' src/aletheia_forensis/dupe_mislabel/correction_plan.py
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Sequence

from .ids import blake3_id_from_obj
from .validate import validate_artifact


ACTION_PROPOSE_RENAME = "PROPOSE_RENAME"
ACTION_PROPOSE_MOVE = "PROPOSE_MOVE"
ACTION_MARK_REDUNDANT = "MARK_REDUNDANT"
ACTION_GROUP_UNDER_CANONICAL = "GROUP_UNDER_CANONICAL"

_ALLOWED_ACTIONS = {
    ACTION_PROPOSE_RENAME,
    ACTION_PROPOSE_MOVE,
    ACTION_MARK_REDUNDANT,
    ACTION_GROUP_UNDER_CANONICAL,
}

_FORBIDDEN_ACTIONS = {
    "DELETE",
    "OVERWRITE",
    "TRANSCODE",
    "REMUX",
    "MUTATE_METADATA",
}

STOP_STATE_RESOLVED = "RESOLVED"


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


@dataclass(frozen=True)
class PlanItemInput:
    action_type: str
    target_file_id: str
    proposed_path: Optional[str] = None
    proposed_name: Optional[str] = None
    duplicate_object_ids: Optional[Sequence[str]] = None
    mislabel_object_ids: Optional[Sequence[str]] = None
    evidence_ids: Optional[Sequence[str]] = None
    preconditions: Optional[Sequence[str]] = None

    # Schema wants reversal_recipe as a string
    reversal_recipe: str = "REVERSE_BY_RESTORING_PREVIOUS_PATH_AND_NAME"


class CorrectionPlanError(ValueError):
    pass


def build_correction_plan(
    *,
    policy_snapshot_id: str,
    evidence_snapshot_ids: Sequence[str],
    toolchain_manifest_id: str,
    plan_items: Sequence[PlanItemInput],
    reversibility_statement: str,
    dry_run_only: bool = True,
    requires_subsystem5_approval: bool = True,
) -> Dict[str, Any]:
    """
    LOCKED enforcement:
    - dry_run_only MUST be true (hard-fail if false)
    - requires_subsystem5_approval MUST be true (hard-fail if false)
    - Forbidden operations MUST hard-fail
    - Deterministic plan_hash from canonical content
    """

    if dry_run_only is not True:
        raise CorrectionPlanError("Violation: dry_run_only must be true")
    if requires_subsystem5_approval is not True:
        raise CorrectionPlanError("Violation: requires_subsystem5_approval must be true")
    if not reversibility_statement:
        raise CorrectionPlanError("Missing reversibility_statement")

    built_items: List[Dict[str, Any]] = []

    for pi in plan_items:
        if pi.action_type in _FORBIDDEN_ACTIONS:
            raise CorrectionPlanError(f"Forbidden action_type: {pi.action_type}")
        if pi.action_type not in _ALLOWED_ACTIONS:
            raise CorrectionPlanError(f"Unsupported action_type: {pi.action_type}")

        if pi.action_type in (ACTION_PROPOSE_RENAME, ACTION_PROPOSE_MOVE):
            if (pi.proposed_path is None) and (pi.proposed_name is None):
                raise CorrectionPlanError(
                    f"{pi.action_type} requires proposed_path and/or proposed_name"
                )

        item_core: Dict[str, Any] = {
            "action_type": pi.action_type,
            "target_file_id": pi.target_file_id,
            "justification": {
                "duplicate_object_ids": sorted(set(pi.duplicate_object_ids or [])),
                "mislabel_object_ids": sorted(set(pi.mislabel_object_ids or [])),
                "evidence_ids": sorted(set(pi.evidence_ids or [])),
            },
            "preconditions": list(pi.preconditions or []),

            # Schema requires reversal_recipe as a string
            "reversal_recipe": pi.reversal_recipe,

            # Schema requires collision_check object with performed/collision_detected/details
            # For this subsystem: we DO NOT touch filesystem, so checks are "not performed".
            "collision_check": {
                "performed": False,
                "collision_detected": False,
                "details": "NOT_PERFORMED_DRY_RUN_ONLY",
            },
        }

        # Omit optional fields entirely when not present (schema does not allow null)
        if pi.proposed_path is not None:
            item_core["proposed_path"] = pi.proposed_path
        if pi.proposed_name is not None:
            item_core["proposed_name"] = pi.proposed_name

        item_id = blake3_id_from_obj(item_core)
        item = dict(item_core)
        item["item_id"] = item_id
        built_items.append(item)

    built_items.sort(key=lambda x: x["item_id"])

    core_for_hash: Dict[str, Any] = {
        "schema_version": "CorrectionPlanSchema:1",
        "policy_snapshot_id": policy_snapshot_id,
        "evidence_snapshot_ids": sorted(set(evidence_snapshot_ids)),
        "toolchain_manifest_id": toolchain_manifest_id,
        "created_timestamp_utc": _now_utc_iso(),
        "dry_run_only": True,
        "requires_subsystem5_approval": True,
        "reversibility_statement": reversibility_statement,
        "plan_items": built_items,
        "stop_state": STOP_STATE_RESOLVED,
    }

    # Deterministic IDs from canonical core (minus timestamp — but timestamp is inside core now).
    # We must keep determinism: therefore plan_hash must NOT depend on created_timestamp_utc.
    # We compute the hash from a timestamp-free canonical object.
    core_for_hash_id = dict(core_for_hash)
    core_for_hash_id.pop("created_timestamp_utc", None)

    plan_hash = blake3_id_from_obj(core_for_hash_id)

    obj = dict(core_for_hash)
    obj["plan_hash"] = plan_hash
    obj["plan_id"] = plan_hash

    validate_artifact(obj)
    return obj

__all__ = [
    "PlanItemInput",
    "CorrectionPlanError",
    "build_correction_plan",
    "ACTION_PROPOSE_RENAME",
    "ACTION_PROPOSE_MOVE",
    "ACTION_MARK_REDUNDANT",
    "ACTION_GROUP_UNDER_CANONICAL",
]
(deck@steamdeck aletheia-forensis)$ 

I also fucking feel like I've pasted this file SEVERAL FUCKING TIMES. I'm not pasting it again

---

## Source user message `14f3c26c-dbda-4e1f-992c-a770b1f85f7b`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
rg -n --hidden --no-ignore -S "build_correction_plan\\(|PlanItemInput\\(" src/aletheia_forensis | head -n 120
src/aletheia_forensis/tests/test_correction_apply.py:41:    cp = build_correction_plan(
src/aletheia_forensis/tests/test_correction_apply.py:47:            PlanItemInput(
src/aletheia_forensis/tests/test_correction_apply.py:103:    cp = build_correction_plan(
src/aletheia_forensis/tests/test_correction_apply.py:109:            PlanItemInput(
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan_persist.py:10:    plan = build_correction_plan(
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan_persist.py:16:            PlanItemInput(
src/aletheia_forensis/tests/test_safety_from_correction_plan.py:8:    cp = build_correction_plan(
src/aletheia_forensis/tests/test_safety_from_correction_plan.py:14:            PlanItemInput(
src/aletheia_forensis/tests/test_safety_from_correction_plan.py:20:            PlanItemInput(
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py:16:        build_correction_plan(
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py:30:        build_correction_plan(
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py:46:        build_correction_plan(
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py:51:                PlanItemInput(
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py:70:        PlanItemInput(
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py:75:        PlanItemInput(
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py:83:    a = build_correction_plan(
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py:90:    b = build_correction_plan(
src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py:38:    pi = PlanItemInput(
src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py:45:        build_correction_plan(
src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py:57:    pi = PlanItemInput(
src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py:64:        build_correction_plan(
src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py:76:    pi = PlanItemInput(
src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py:82:        build_correction_plan(
src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py:94:    pi = PlanItemInput(
src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py:100:        build_correction_plan(
src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py:112:    pi = PlanItemInput(
src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py:118:        build_correction_plan(
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan_invariants.py:26:        PlanItemInput(
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan_invariants.py:31:        PlanItemInput(
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan_invariants.py:39:    plan = build_correction_plan(
src/aletheia_forensis/dupe_mislabel/correction_plan.py:57:def build_correction_plan(
src/aletheia_forensis/tests/test_dupe_mislabel_integration_pipeline.py:68:        PlanItemInput(
src/aletheia_forensis/tests/test_dupe_mislabel_integration_pipeline.py:76:    plan_1 = build_correction_plan(
src/aletheia_forensis/tests/test_dupe_mislabel_integration_pipeline.py:85:    plan_2 = build_correction_plan(
src/aletheia_forensis/tests/test_correction_dry_run.py:10:    cp = build_correction_plan(
src/aletheia_forensis/tests/test_correction_dry_run.py:16:            PlanItemInput(
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `a18dc7b6-8b68-4c13-b2f3-e63942f4dc28`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,260p' src/aletheia_forensis/tests/test_dupe_mislabel_integration_pipeline.py
from aletheia_forensis.dupe_mislabel.duplicate_cluster import (
    build_duplicate_clusters,
    ClusterBuildPolicy,
    TIER_1,
    STATE_DUP,
)
from aletheia_forensis.dupe_mislabel.correction_plan import (
    build_correction_plan,
    PlanItemInput,
    ACTION_MARK_REDUNDANT,
)


_HEX = "0123456789abcdef"


def _fake_id(seed: str) -> str:
    """
    Schemas require ^blake3:[0-9a-f]{64}$.
    Deterministically map arbitrary seed strings onto hex-only ids.
    """
    idx = sum(ord(c) for c in seed) % 16
    ch = _HEX[idx]
    return "blake3:" + (ch * 64)


def test_integration_clusters_then_correction_plan_deterministic_under_reordering():
    policy_snapshot_id = _fake_id("policy")
    toolchain_manifest_id = _fake_id("toolchain")
    evidence_snapshot_id = _fake_id("evidence")

    a = _fake_id("a")
    b = _fake_id("b")

    dup_edge = {
        "duplicate_object_id": _fake_id("d"),
        "tier": TIER_1,
        "state": STATE_DUP,
        "files": {"file_a_id": a, "file_b_id": b},
    }

    clusters_1 = build_duplicate_clusters(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
        duplicate_objects=[dup_edge],
        policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
    )
    clusters_2 = build_duplicate_clusters(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
        duplicate_objects=[{**dup_edge, "files": {"file_a_id": b, "file_b_id": a}}],
        policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
    )

    assert len(clusters_1) == 1
    assert len(clusters_2) == 1

    c1 = clusters_1[0]
    c2 = clusters_2[0]

    # Deterministic cluster identity irrespective of endpoint order.
    assert c1["duplicate_cluster_id"] == c2["duplicate_cluster_id"]
    assert c1["files"] == c2["files"]

    plan_items = [
        PlanItemInput(
            action_type=ACTION_MARK_REDUNDANT,
            target_file_id=b,
            duplicate_object_ids=[dup_edge["duplicate_object_id"]],
            evidence_ids=[evidence_snapshot_id],
        )
    ]

    plan_1 = build_correction_plan(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_ids=[evidence_snapshot_id],
        toolchain_manifest_id=toolchain_manifest_id,
        plan_items=plan_items,
        reversibility_statement="DRY_RUN_ONLY_REVERSIBLE",
        dry_run_only=True,
        requires_subsystem5_approval=True,
    )
    plan_2 = build_correction_plan(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_ids=[evidence_snapshot_id],
        toolchain_manifest_id=toolchain_manifest_id,
        plan_items=plan_items,
        reversibility_statement="DRY_RUN_ONLY_REVERSIBLE",
        dry_run_only=True,
        requires_subsystem5_approval=True,
    )

    # plan_id == plan_hash, both deterministic from timestamp-free canonical core
    assert plan_1["plan_id"] == plan_1["plan_hash"]
    assert plan_2["plan_id"] == plan_2["plan_hash"]
    assert plan_1["plan_hash"] == plan_2["plan_hash"]

    assert plan_1["dry_run_only"] is True
    assert plan_1["requires_subsystem5_approval"] is True
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `6c53fc51-b159-4597-8548-d6336b6f94cf`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,260p' src/aletheia_forensis/dupe_mislabel/duplicate_object.py
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Sequence, Tuple

from aletheia_forensis.schema.validate import validate_schema_strict

from .ids import blake3_id_from_obj


# ─────────────────────────────────────────────
# Locked enums (as strings)
# ─────────────────────────────────────────────

TIER_1 = "TIER_1_BYTE_IDENTICAL"
TIER_2 = "TIER_2_STREAM_IDENTICAL"
TIER_3 = "TIER_3_CONTENT_EQUIVALENT"

STATE_DUP = "DUPLICATE"
STATE_NOT = "NOT_DUPLICATE"
STATE_UNK = "UNKNOWN"

CONF_HIGH = "HIGH"
CONF_MED = "MEDIUM"
CONF_LOW = "LOW"
CONF_NONE = "NONE"

SCOPE_VALID = "SCOPE_VALID"
SCOPE_INV_ID = "SCOPE_INVALID_IDENTITY_NOT_RESOLVED"
SCOPE_INV_CUT = "SCOPE_INVALID_CUT_UNDEFINED"
SCOPE_INV_POL = "SCOPE_INVALID_POLICY_MISMATCH"

STOP_RESOLVED = "RESOLVED"
STOP_UNKNOWN = "UNKNOWN"


# ─────────────────────────────────────────────
# Requirement labels (design does not define strings; labels must be stable)
# ─────────────────────────────────────────────

REQ_T1_HASH_A = "REQ_TIER1_FILE_HASH_A_PRESENT"
REQ_T1_HASH_B = "REQ_TIER1_FILE_HASH_B_PRESENT"

REQ_T2_VHASH_A = "REQ_TIER2_VIDEO_HASH_A_PRESENT"
REQ_T2_VHASH_B = "REQ_TIER2_VIDEO_HASH_B_PRESENT"
REQ_T2_AHASH_A = "REQ_TIER2_AUDIO_HASH_A_PRESENT"
REQ_T2_AHASH_B = "REQ_TIER2_AUDIO_HASH_B_PRESENT"

REQ_T3_ID_RESOLVED = "REQ_TIER3_IDENTITY_RESOLVED_BOTH"
REQ_T3_SAME_CANON = "REQ_TIER3_SAME_CANONICAL_IDENTITY"
REQ_T3_NO_CONFLICT = "REQ_TIER3_NO_AUTHORITATIVE_CONFLICTS"
REQ_T3_RUNTIME_TOL = "REQ_TIER3_RUNTIME_WITHIN_TOLERANCE"
REQ_T3_SIGNALS = "REQ_TIER3_INDEPENDENT_SIGNALS_MET"


# ─────────────────────────────────────────────
# Tier 3 input contract (no heuristics; caller provides policy-evaluated booleans)
# ─────────────────────────────────────────────

@dataclass(frozen=True)
class Tier3Inputs:
    """
    Tier 3 requires ALL of:
      - identity stop-state = RESOLVED for both files
      - same canonical identity (title/year/cut)
      - no authoritative conflicts
      - runtime within policy-defined tolerance
      - N independent local signals (policy-defined), from distinct classes

    This builder does NOT invent those signals or policies.
    It only consumes already-evaluated booleans.
    """
    identity_resolved_both: bool
    same_canonical_identity: bool
    no_authoritative_conflicts: bool
    runtime_within_tolerance: bool
    independent_signals_met: bool


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def derive_identity_scope(
    *,
    identity_object_id: Optional[str],
    cut_descriptor_id: Optional[str],
    policy_lineage_compatible: bool,
) -> Tuple[Optional[str], str, List[str]]:
    """
    identity_scope_key = HASH(identity_object_id || cut_descriptor_id)
    Only valid when:
      - policy_lineage_compatible is true
      - identity_object_id present
      - cut_descriptor_id present
    Otherwise identity_scope_key is None and status indicates why.

    Returns:
      (identity_scope_key, identity_scope_status, blockers)
    """
    blockers: List[str] = []

    if not policy_lineage_compatible:
        return None, SCOPE_INV_POL, ["POLICY_LINEAGE_INCOMPATIBLE"]

    if identity_object_id is None or not isinstance(identity_object_id, str) or not identity_object_id:
        return None, SCOPE_INV_ID, ["IDENTITY_OBJECT_ID_MISSING_OR_INVALID"]

    if cut_descriptor_id is None or not isinstance(cut_descriptor_id, str) or not cut_descriptor_id:
        return None, SCOPE_INV_CUT, ["CUT_DESCRIPTOR_ID_MISSING_OR_INVALID"]

    # Deterministic scope key derivation.
    identity_scope_key = blake3_id_from_obj(
        {"identity_object_id": identity_object_id, "cut_descriptor_id": cut_descriptor_id}
    )
    return identity_scope_key, SCOPE_VALID, blockers


def build_duplicate_object(
    *,
    policy_snapshot_id: str,
    evidence_snapshot_id: str,
    toolchain_manifest_id: str,
    file_a_id: str,
    file_b_id: str,
    tier: str,
    file_hash_a: Optional[str] = None,
    file_hash_b: Optional[str] = None,
    video_stream_hash_a: Optional[str] = None,
    video_stream_hash_b: Optional[str] = None,
    audio_stream_hash_a: Optional[str] = None,
    audio_stream_hash_b: Optional[str] = None,
    tier3: Optional[Tier3Inputs] = None,
    identity_stop_state_a: str = "UNKNOWN",
    identity_stop_state_b: str = "UNKNOWN",
    identity_object_id: Optional[str] = None,
    cut_descriptor_id: Optional[str] = None,
    policy_lineage_compatible: bool = True,
    evidence_ids: Optional[Sequence[str]] = None,
) -> Dict[str, Any]:
    """
    Deterministically build a DuplicateObject artifact.

    This builder:
      - consumes authoritative-derived signals from upstream subsystems
      - enforces the locked Tier 1/2/3 requirement logic
      - outputs a schema-valid DuplicateObjectSchema:1 payload
    """
    # Normalize file ordering for determinism.
    fa, fb = sorted([str(file_a_id), str(file_b_id)])

    satisfied: List[str] = []
    missing: List[str] = []
    failed: List[str] = []
    blockers: List[str] = []
    ev_ids = sorted({str(x) for x in (evidence_ids or []) if isinstance(x, str) and x})

    # Scope derivation is deterministic and optional.
    identity_scope_key, identity_scope_status, scope_blockers = derive_identity_scope(
        identity_object_id=identity_object_id,
        cut_descriptor_id=cut_descriptor_id,
        policy_lineage_compatible=policy_lineage_compatible,
    )
    blockers.extend(scope_blockers)

    # Requirement evaluation by tier.
    state = STATE_UNK
    confidence = CONF_NONE

    if tier == TIER_1:
        # Need file hashes present for both.
        if not file_hash_a:
            missing.append(REQ_T1_HASH_A)
        else:
            satisfied.append(REQ_T1_HASH_A)

        if not file_hash_b:
            missing.append(REQ_T1_HASH_B)
        else:
            satisfied.append(REQ_T1_HASH_B)

        if not missing:
            if str(file_hash_a) == str(file_hash_b):
                state = STATE_DUP
                confidence = CONF_HIGH
            else:
                state = STATE_NOT
                confidence = CONF_HIGH

    elif tier == TIER_2:
        # Need both video and audio stream hashes.
        if not video_stream_hash_a:
            missing.append(REQ_T2_VHASH_A)
        else:
            satisfied.append(REQ_T2_VHASH_A)

        if not video_stream_hash_b:
            missing.append(REQ_T2_VHASH_B)
        else:
            satisfied.append(REQ_T2_VHASH_B)

        if not audio_stream_hash_a:
            missing.append(REQ_T2_AHASH_A)
        else:
            satisfied.append(REQ_T2_AHASH_A)

        if not audio_stream_hash_b:
            missing.append(REQ_T2_AHASH_B)
        else:
            satisfied.append(REQ_T2_AHASH_B)

        if not missing:
            if str(video_stream_hash_a) == str(video_stream_hash_b) and str(audio_stream_hash_a) == str(audio_stream_hash_b):
                state = STATE_DUP
                confidence = CONF_HIGH
            else:
                state = STATE_NOT
                confidence = CONF_HIGH

    elif tier == TIER_3:
        # Tier 3 requires caller-provided policy-evaluated booleans.
        if tier3 is None:
            missing.extend(
                [
                    REQ_T3_ID_RESOLVED,
                    REQ_T3_SAME_CANON,
                    REQ_T3_NO_CONFLICT,
                    REQ_T3_RUNTIME_TOL,
                    REQ_T3_SIGNALS,
                ]
            )
        else:
            if tier3.identity_resolved_both:
                satisfied.append(REQ_T3_ID_RESOLVED)
            else:
                failed.append(REQ_T3_ID_RESOLVED)

            if tier3.same_canonical_identity:
                satisfied.append(REQ_T3_SAME_CANON)
            else:
                failed.append(REQ_T3_SAME_CANON)

            if tier3.no_authoritative_conflicts:
                satisfied.append(REQ_T3_NO_CONFLICT)
            else:
                failed.append(REQ_T3_NO_CONFLICT)

            if tier3.runtime_within_tolerance:
                satisfied.append(REQ_T3_RUNTIME_TOL)
            else:
                failed.append(REQ_T3_RUNTIME_TOL)

            if tier3.independent_signals_met:
                satisfied.append(REQ_T3_SIGNALS)
            else:
                failed.append(REQ_T3_SIGNALS)

            if not failed:
                state = STATE_DUP
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `99a56dd5-fe82-4a52-8c78-d037af69891f`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '260,520p' src/aletheia_forensis/dupe_mislabel/duplicate_object.py
                state = STATE_DUP
                confidence = CONF_MED
            else:
                # Tier 3 failing any requirement does not imply NOT_DUPLICATE; remain UNKNOWN.
                state = STATE_UNK
                confidence = CONF_NONE

        # Ensure upstream identity stop-states are acknowledged (even though tier3 provides booleans).
        if identity_stop_state_a != STOP_RESOLVED or identity_stop_state_b != STOP_RESOLVED:
            blockers.append("TIER3_IDENTITY_NOT_RESOLVED_UPSTREAM")

    else:
        raise ValueError(f"Unsupported tier: {tier!r}")

    # Stop-state compliance (locked list exists; mapping is deterministic here)
    stop_state = STOP_UNKNOWN if state == STATE_UNK else STOP_RESOLVED

    # Build artifact core (exclude timestamp from ID material to preserve determinism)
    core_for_id = {
        "schema_version": "DuplicateObjectSchema:1",
        "policy_snapshot_id": policy_snapshot_id,
        "evidence_snapshot_id": evidence_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "files": {"file_a_id": fa, "file_b_id": fb},
        "tier": tier,
        "state": state,
        "requirements": {"satisfied": satisfied, "missing": missing, "failed": failed},
        "evidence_ids": ev_ids,
        "identity_scope": {"identity_scope_key": identity_scope_key, "identity_scope_status": identity_scope_status},
        "blockers": blockers,
        "confidence": confidence,
        "stop_state": stop_state,
    }

    duplicate_object_id = blake3_id_from_obj(core_for_id)

    obj: Dict[str, Any] = dict(core_for_id)
    obj["duplicate_object_id"] = duplicate_object_id
    obj["evaluation_timestamp_utc"] = _now_utc_iso()

    # Schema validate (explicit schema key)
    validate_schema_strict("duplicate_object", obj)
    return obj
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `dbf2e514-9794-4b57-a8d5-f9c15b00dcde`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
rg -n --hidden --no-ignore -S "build_duplicate_object\\(|DuplicateObjectSchema:1" src/aletheia_forensis | head -n 120
src/aletheia_forensis/schema/validate.py:57:    "duplicate_object": {"DuplicateObjectSchema:1"},
src/aletheia_forensis/dupe_mislabel/schemas/duplicate_object.schema.json:3:  "$id": "DuplicateObjectSchema:1",
src/aletheia_forensis/dupe_mislabel/schemas/duplicate_object.schema.json:4:  "title": "DuplicateObjectSchema:1",
src/aletheia_forensis/dupe_mislabel/schemas/duplicate_object.schema.json:25:    "schema_version": { "const": "DuplicateObjectSchema:1" },
src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py:60:    We ONLY enforce validate_artifact when the caller claims it is a DuplicateObjectSchema:1.
src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py:65:    if sv == "DuplicateObjectSchema:1":
src/aletheia_forensis/dupe_mislabel/duplicate_object.py:120:def build_duplicate_object(
src/aletheia_forensis/dupe_mislabel/duplicate_object.py:148:      - outputs a schema-valid DuplicateObjectSchema:1 payload
src/aletheia_forensis/dupe_mislabel/duplicate_object.py:279:        "schema_version": "DuplicateObjectSchema:1",
src/aletheia_forensis/dupe_mislabel/validate.py:20:    "DuplicateObjectSchema:1": "duplicate_object.schema.json",
src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py:28:    ab = build_duplicate_object(
src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py:33:    bc = build_duplicate_object(
src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py:59:    ab = build_duplicate_object(
src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py:65:    bc = build_duplicate_object(
src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py:93:    c12 = build_duplicate_object(
src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py:99:    c34 = build_duplicate_object(
src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py:106:    bridge = build_duplicate_object(
src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py:146:    ab = build_duplicate_object(
src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py:151:    bc = build_duplicate_object(
src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py:156:    ac_not = build_duplicate_object(
src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_object.py:21:    obj = build_duplicate_object(
src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_object.py:37:    obj = build_duplicate_object(
src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_object.py:52:    obj = build_duplicate_object(
src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_object.py:68:    obj = build_duplicate_object(
src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_object.py:85:    obj = build_duplicate_object(
src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_object.py:102:    obj = build_duplicate_object(
src/aletheia_forensis/tests/test_dupe_mislabel_validate_strict.py:36:        "schema_version": "DuplicateObjectSchema:1",
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `fbc4c57e-5d5f-4ad3-ba86-3e392674373e`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,220p' src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Dict, Iterable, List, Optional, Sequence, Set, Tuple

from .validate import validate_artifact
from .ids import blake3_id_from_obj

# Tier enums (must match DuplicateObject)
TIER_1 = "TIER_1_BYTE_IDENTICAL"
TIER_2 = "TIER_2_STREAM_IDENTICAL"
TIER_3 = "TIER_3_CONTENT_EQUIVALENT"

STATE_DUP = "DUPLICATE"
STATE_NOT = "NOT_DUPLICATE"
STATE_UNK = "UNKNOWN"

# Cluster enums (locked)
CLUSTER_CONFIRMED = "DUPLICATE_CLUSTER_CONFIRMED"
CLUSTER_POSSIBLE = "DUPLICATE_CLUSTER_POSSIBLE"
CLUSTER_UNKNOWN = "UNKNOWN"

BASIS_T1 = "TIER_1_ALL"
BASIS_T2 = "TIER_2_ALL"
BASIS_T3 = "TIER_3_SUPPORTED"
BASIS_MIXED = "MIXED"

# Identity scope status (must match schema)
SCOPE_VALID = "SCOPE_VALID"
SCOPE_INV_ID = "SCOPE_INVALID_IDENTITY_NOT_RESOLVED"
SCOPE_INV_CUT = "SCOPE_INVALID_CUT_UNDEFINED"
SCOPE_INV_POL = "SCOPE_INVALID_POLICY_MISMATCH"

STOP_RESOLVED = "RESOLVED"
STOP_UNKNOWN = "UNKNOWN"

CONF_HIGH = "HIGH"
CONF_MED = "MEDIUM"
CONF_NONE = "NONE"


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _sorted_pair(a: str, b: str) -> Tuple[str, str]:
    return (a, b) if a <= b else (b, a)


def _is_str_id(x: Any) -> bool:
    return isinstance(x, str) and bool(x)


def _maybe_validate_duplicate_object_edge(obj: Dict[str, Any]) -> None:
    """
    IMPORTANT: build_duplicate_clusters is intentionally defensive.

    Tests and integration callers sometimes pass minimal edge dicts without schema_version.
    We ONLY enforce validate_artifact when the caller claims it is a DuplicateObjectSchema:1.
    """
    sv = obj.get("schema_version")
    if sv is None:
        return
    if sv == "DuplicateObjectSchema:1":
        validate_artifact(obj)
        return
    # If a schema_version is present but unknown, treat as invalid input.
    # This is consistent with strict schema gates.
    validate_artifact(obj)  # will hard-fail


class _DSU:
    def __init__(self) -> None:
        self.parent: dict[str, str] = {}
        self.rank: dict[str, int] = {}

    def add(self, x: str) -> None:
        if x not in self.parent:
            self.parent[x] = x
            self.rank[x] = 0

    def find(self, x: str) -> str:
        self.add(x)
        p = self.parent[x]
        if p != x:
            self.parent[x] = self.find(p)
        return self.parent[x]

    def union(self, a: str, b: str) -> None:
        ra = self.find(a)
        rb = self.find(b)
        if ra == rb:
            return
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1

    def groups(self) -> dict[str, List[str]]:
        out: dict[str, List[str]] = {}
        for x in list(self.parent.keys()):
            r = self.find(x)
            out.setdefault(r, []).append(x)
        for k in out:
            out[k].sort()
        return out


@dataclass(frozen=True)
class ClusterBuildPolicy:
    """
    Policy inputs needed for locked behavior.
    - Tier 3 transitivity is forbidden unless explicitly allowed.
    """
    allow_tier3_transitivity: bool = False


def _basis_for_tiers(tiers: Set[str]) -> str:
    if tiers.issubset({TIER_1}):
        return BASIS_T1
    if tiers.issubset({TIER_1, TIER_2}):
        return BASIS_T2
    if tiers.issubset({TIER_3}):
        return BASIS_T3
    return BASIS_MIXED


def build_duplicate_clusters(
    *,
    policy_snapshot_id: str,
    evidence_snapshot_id: str,
    toolchain_manifest_id: str,
    duplicate_objects: Sequence[Dict[str, Any]],
    policy: ClusterBuildPolicy,
) -> List[Dict[str, Any]]:
    """
    Deterministically construct DuplicateClusters from DuplicateObject edges.

    Strategy:
    1) Build confirmed components using DUPLICATE edges from Tier 1 and Tier 2 (Tier 2+).
       - Tier 1 strictly transitive.
       - Tier 2 transitive when all edges are Tier 2+ (Tier 1 counts as Tier 2+).
    2) Handle Tier 3 edges:
       - If allow_tier3_transitivity: Tier 3 DUPLICATE edges also union components.
       - Else: Tier 3 edges can:
         a) augment an existing confirmed component if both endpoints are inside it (basis becomes MIXED)
         b) propose a POSSIBLE cluster bridging two confirmed components (basis=TIER_3_SUPPORTED)
         c) if identity scope invalid on the Tier 3 edge: emit UNKNOWN pair-cluster with blockers
    3) Conflicts/contradictions: any NOT_DUPLICATE (Tier 1/2/3) between members of a cluster ⇒ cluster UNKNOWN.

    Note: This function is defensive: it ignores edges missing valid file ids without crashing.
    """

    # Normalize and split edges
    dup_edges: List[Dict[str, Any]] = []
    not_edges: List[Tuple[str, str, str]] = []

    for obj in duplicate_objects:
        if not isinstance(obj, dict):
            continue

        # Validate only if schema_version claims a known artifact
        _maybe_validate_duplicate_object_edge(obj)

        files = obj.get("files")
        if not isinstance(files, dict):
            continue
        fa = files.get("file_a_id")
        fb = files.get("file_b_id")
        if not _is_str_id(fa) or not _is_str_id(fb):
            continue

        tier = obj.get("tier")
        state = obj.get("state")
        if tier not in (TIER_1, TIER_2, TIER_3):
            continue
        if state not in (STATE_DUP, STATE_NOT, STATE_UNK):
            continue

        doid = str(obj.get("duplicate_object_id") or "")
        if not doid:
            continue

        a, b = _sorted_pair(str(fa), str(fb))

        if state == STATE_NOT:
            not_edges.append((a, b, doid))
            continue

        if state == STATE_DUP:
            # preserve full edge for Tier3 scope handling, etc.
            dup_edges.append(obj)
            continue

        # STATE_UNK edges do not participate in clustering

    # DSU for base confirmed edges (Tier1/Tier2, and Tier3 if allowed)
    dsu = _DSU()

    def _union_edge(edge: Dict[str, Any]) -> None:
        f = edge["files"]
        a, b = _sorted_pair(f["file_a_id"], f["file_b_id"])
        dsu.union(a, b)

    # Union Tier 1 & Tier 2 DUP edges
    for e in dup_edges:
        if e.get("tier") in (TIER_1, TIER_2):
            _union_edge(e)

    # Optional Tier 3 transitivity union
    if policy.allow_tier3_transitivity:
        for e in dup_edges:
            if e.get("tier") == TIER_3 and e.get("state") == STATE_DUP:
                _union_edge(e)

    # Build file->root map and group lists
    file_to_root: dict[str, str] = {}
    for e in dup_edges:
(deck@steamdeck aletheia-forensis)$ 
