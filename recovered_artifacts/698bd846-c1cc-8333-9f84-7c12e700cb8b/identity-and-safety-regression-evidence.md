# Historical test failures and actual repaired test result

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9j. AI Operator _ Library Doctor_698bd846-c1cc-8333-9f84-7c12e700cb8b.raw.json` (blob `51c0399149a8112092982a8da11d6c442b763b11`); Markdown blob `572b94a8d83186734ef3b35c4be6826b66d1d86b`. Historical evidence only, not new authorization or runtime certification.

## Source user message `dd510b5b-9f02-4624-91dc-d3240e090a39`

(2)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m pytest -q

====================================================== ERRORS ======================================================
______________________ ERROR collecting src/aletheia_forensis/tests/test_correction_apply.py _______________________
ImportError while importing test module '/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/tests/test_correction_apply.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/usr/lib/python3.13/importlib/__init__.py:88: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src/aletheia_forensis/tests/test_correction_apply.py:6: in <module>
    from aletheia_forensis.runners.correction_dry_run import build_safety_dry_run_report_from_correction_plan
E   ImportError: cannot import name 'build_safety_dry_run_report_from_correction_plan' from 'aletheia_forensis.runners.correction_dry_run' (/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/correction_dry_run.py)
_____________________ ERROR collecting src/aletheia_forensis/tests/test_correction_dry_run.py ______________________
ImportError while importing test module '/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/tests/test_correction_dry_run.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/usr/lib/python3.13/importlib/__init__.py:88: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src/aletheia_forensis/tests/test_correction_dry_run.py:6: in <module>
    from aletheia_forensis.runners.correction_dry_run import build_safety_dry_run_report_from_correction_plan
E   ImportError: cannot import name 'build_safety_dry_run_report_from_correction_plan' from 'aletheia_forensis.runners.correction_dry_run' (/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/correction_dry_run.py)
_________________ ERROR collecting src/aletheia_forensis/tests/test_safety_from_correction_plan.py _________________
ImportError while importing test module '/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/tests/test_safety_from_correction_plan.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/usr/lib/python3.13/importlib/__init__.py:88: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src/aletheia_forensis/tests/test_safety_from_correction_plan.py:4: in <module>
    from aletheia_forensis.safety.from_correction_plan import build_safety_bundle_from_correction_plan
E   ImportError: cannot import name 'build_safety_bundle_from_correction_plan' from 'aletheia_forensis.safety.from_correction_plan' (/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/safety/from_correction_plan.py)
============================================= short test summary info ==============================================
ERROR src/aletheia_forensis/tests/test_correction_apply.py
ERROR src/aletheia_forensis/tests/test_correction_dry_run.py
ERROR src/aletheia_forensis/tests/test_safety_from_correction_plan.py
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!! Interrupted: 3 errors during collection !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
(2)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `5e50e9c6-af33-47cb-b769-c7fd153befb2`

(2)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
set -euo pipefail; \
echo "=== runners/correction_dry_run.py ===" && sed -n '1,260p' src/aletheia_forensis/runners/correction_dry_run.py && \
echo && echo "=== safety/from_correction_plan.py ===" && sed -n '1,260p' src/aletheia_forensis/safety/from_correction_plan.py && \
echo && echo "=== tests/test_correction_apply.py ===" && sed -n '1,240p' src/aletheia_forensis/tests/test_correction_apply.py && \
echo && echo "=== tests/test_correction_dry_run.py ===" && sed -n '1,240p' src/aletheia_forensis/tests/test_correction_dry_run.py && \
echo && echo "=== tests/test_safety_from_correction_plan.py ===" && sed -n '1,240p' src/aletheia_forensis/tests/test_safety_from_correction_plan.py && \
echo && echo "=== quick symbol scan (runners.correction_dry_run) ===" && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
import aletheia_forensis.runners.correction_dry_run as m
names = sorted([n for n in dir(m) if "dry" in n.lower() or "plan" in n.lower() or "safety" in n.lower()])
print("\n".join(names))
PY
=== runners/correction_dry_run.py ===
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Dict

from aletheia_forensis.safety.from_correction_plan import build_dry_run_report
from aletheia_forensis.util.atomic_write import write_json_atomic


def _load_plan(*, repo_root: Path, plan_id: str) -> Dict[str, Any]:
    plans_root = repo_root / "evidence_store" / "plans" / "correction_plans" / "blake3"
    fn = plan_id.replace(":", "_") + ".json"
    p = plans_root / fn
    if not p.exists():
        raise SystemExit(f"ERROR: plan snapshot not found: {p}")
    return json.loads(p.read_text(encoding="utf-8"))


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="python -m aletheia_forensis.runners.correction_dry_run")
    ap.add_argument("--repo-root", required=True)
    ap.add_argument("--plan-id", required=True)
    args = ap.parse_args(argv)

    repo_root = Path(args.repo_root)
    plan = _load_plan(repo_root=repo_root, plan_id=str(args.plan_id))

    report = build_dry_run_report(correction_plan=plan)

    # SafetyDryRunReportSchema:1 uses artifact_id (not report_id).
    artifact_id = str(report.get("artifact_id") or "")
    if not artifact_id:
        raise SystemExit("ERROR: dry run report missing required field: artifact_id")

    out_dir = repo_root / "evidence_store" / "reports" / "correction_dry_run" / "blake3"
    out_dir.mkdir(parents=True, exist_ok=True)

    out_path = out_dir / f"{artifact_id.replace(':', '_')}.json"
    write_json_atomic(out_path, report)

    print(str(out_path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

=== safety/from_correction_plan.py ===
from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Dict, List, Mapping, Sequence

from aletheia_forensis.ids.primitives import blake3_id
from aletheia_forensis.util.canonical_json import canonical_json_bytes

from .validate import validate_safety_artifact


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _id_from_obj(prefix: str, obj: Mapping[str, Any]) -> str:
    payload = (prefix + "\n").encode("utf-8") + canonical_json_bytes(obj) + b"\n"
    return blake3_id(payload)


def build_dry_run_report(*, correction_plan: Mapping[str, Any]) -> Dict[str, Any]:
    """
    Build a Subsystem 5 SafetyDryRunReportSchema:1 artifact from a CorrectionPlanSchema:1.

    Output schema MUST be:
      schema_version == "SafetyDryRunReportSchema:1"
    """
    if not isinstance(correction_plan, Mapping):
        raise TypeError("correction_plan must be a mapping")

    plan_id = correction_plan.get("plan_id")
    if not isinstance(plan_id, str) or not plan_id:
        raise ValueError("correction_plan missing/invalid plan_id")

    policy_snapshot_id = correction_plan.get("policy_snapshot_id")
    if not isinstance(policy_snapshot_id, str) or not policy_snapshot_id:
        raise ValueError("correction_plan missing/invalid policy_snapshot_id")

    toolchain_manifest_id = correction_plan.get("toolchain_manifest_id")
    if not isinstance(toolchain_manifest_id, str) or not toolchain_manifest_id:
        raise ValueError("correction_plan missing/invalid toolchain_manifest_id")

    evidence_snapshot_ids = correction_plan.get("evidence_snapshot_ids")
    if not isinstance(evidence_snapshot_ids, list) or not evidence_snapshot_ids:
        raise ValueError("correction_plan missing/invalid evidence_snapshot_ids")
    if len(evidence_snapshot_ids) != 1:
        raise ValueError("SafetyDryRunReportSchema:1 requires exactly 1 evidence_snapshot_id")
    evidence_snapshot_id = evidence_snapshot_ids[0]
    if not isinstance(evidence_snapshot_id, str) or not evidence_snapshot_id:
        raise ValueError("correction_plan invalid evidence_snapshot_id[0]")

    plan_items = correction_plan.get("plan_items")
    if not isinstance(plan_items, list) or not plan_items:
        # CorrectionPlanSchema:1 already enforces non-empty, but keep hard fail.
        raise ValueError("correction_plan missing/invalid plan_items")

    # would_happen: one step per plan item
    would_happen: List[Dict[str, Any]] = []
    upstream_object_ids: List[str] = []

    for it in plan_items:
        if not isinstance(it, Mapping):
            continue
        action = it.get("action_type")
        target = it.get("target_file_id")
        if isinstance(action, str) and action and isinstance(target, str) and target:
            would_happen.append(
                {
                    "action": action,
                    "target_ids": [target],
                    "reversible": True,
                    "notes": "DRY_RUN_ONLY",
                }
            )

        just = it.get("justification")
        if isinstance(just, Mapping):
            for k in ("duplicate_object_ids", "mislabel_object_ids"):
                xs = just.get(k)
                if isinstance(xs, list):
                    for x in xs:
                        if isinstance(x, str) and x:
                            upstream_object_ids.append(x)

    # Schema requires minItems:1 for would_happen and inputs.upstream_object_ids.
    if not would_happen:
        would_happen = [
            {"action": "NO_OP", "target_ids": [plan_id], "reversible": True, "notes": "NO_VALID_PLAN_ITEMS"}
        ]

    upstream_set = sorted(set(upstream_object_ids))
    if not upstream_set:
        upstream_set = [plan_id]

    dry_run_only = bool(correction_plan.get("dry_run_only") is True)
    requires_subsystem5_approval = bool(correction_plan.get("requires_subsystem5_approval") is True)

    approval_request_allowed = bool(requires_subsystem5_approval and (not dry_run_only))

    core_for_id: Dict[str, Any] = {
        "schema_version": "SafetyDryRunReportSchema:1",
        "artifact_type": "DryRunReport",
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "inputs": {
            "plan_ids": [plan_id],
            "upstream_object_ids": upstream_set,
        },
        "would_happen": would_happen,
        "would_not_happen": ["NO_FILES_MODIFIED_DRY_RUN_ONLY"],
        "cannot_happen": [],
        "stop_state": "RESOLVED",
        "approval_request_allowed": approval_request_allowed,
        "explanation": "Safety dry-run report derived from correction plan (no execution performed).",
    }

    artifact_id = _id_from_obj("SafetyDryRunReport:v1", core_for_id)

    report: Dict[str, Any] = dict(core_for_id)
    report["artifact_id"] = artifact_id
    report["created_utc"] = _now_utc_iso()

    validate_safety_artifact(report)
    return report

=== tests/test_correction_apply.py ===
from __future__ import annotations

from pathlib import Path

from aletheia_forensis.dupe_mislabel.correction_plan import build_correction_plan, PlanItemInput
from aletheia_forensis.runners.correction_dry_run import build_safety_dry_run_report_from_correction_plan
from aletheia_forensis.runners.correction_apply import apply_correction_plan_with_approval


def _write_file(p: Path, data: bytes = b"x") -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(data)


def _approval_record(*, decision: str, approval_request_id: str, plan_id: str) -> dict:
    # Must match SafetyApprovalRecordSchema:1 (strict)
    return {
        "schema_version": "SafetyApprovalRecordSchema:1",
        "artifact_type": "ApprovalRecord",
        "artifact_id": "blake3:" + ("d" if decision != "APPROVED" else "e") * 64,
        "created_utc": "2026-01-01T00:00:00Z",
        "evidence_snapshot_id": "blake3:" + "b" * 64,
        "policy_snapshot_id": "blake3:" + "a" * 64,
        "toolchain_manifest_id": "blake3:" + "c" * 64,
        "approval_request_id": approval_request_id,
        "plan_ids": [plan_id],
        "decision": decision,  # APPROVED | DENIED | ABORTED
        "human_identity": "test-human",
        "stop_state": "RESOLVED",
        "notes": "test",
    }


def test_apply_blocks_without_approval(tmp_path: Path) -> None:
    media_root = tmp_path / "media"
    evidence_store = tmp_path / "evidence_store"

    src_rel = "Movies/A.mkv"
    _write_file(media_root / src_rel, b"aaa")

    cp = build_correction_plan(
        policy_snapshot_id="blake3:" + "a" * 64,
        evidence_snapshot_ids=["blake3:" + "b" * 64],
        toolchain_manifest_id="blake3:" + "c" * 64,
        reversibility_statement="reversible",
        plan_items=[
            PlanItemInput(
                action_type="PROPOSE_RENAME",
                target_file_id="blake3:" + "1" * 64,
                proposed_name="X.mkv",
                evidence_ids=["blake3:" + "2" * 64],
            )
        ],
    )

    fli = {
        "schema_version": "1.0",
        "object_type": "FileLocationIndex",
        "file_location_index_id": "blake3:" + "9" * 64,
        "evidence_snapshot_id": "blake3:" + "b" * 64,
        "policy_snapshot_id": "blake3:" + "a" * 64,
        "toolchain_manifest_id": "blake3:" + "c" * 64,
        "entries": [{"file_id": "blake3:" + "1" * 64, "relative_paths": [src_rel]}],
        "created_utc": "2026-01-01T00:00:00Z",
    }

    dry = build_safety_dry_run_report_from_correction_plan(
        correction_plan=cp,
        file_location_index=fli,
        media_root=media_root,
        evidence_snapshot_id="blake3:" + "b" * 64,
        policy_snapshot_id="blake3:" + "a" * 64,
        toolchain_manifest_id="blake3:" + "c" * 64,
    )

    approval_request_id = str(dry.get("approval_request_id") or ("blake3:" + "f" * 64))
    approval = _approval_record(
        decision="DENIED",
        approval_request_id=approval_request_id,
        plan_id=cp["plan_id"],
    )

    r = apply_correction_plan_with_approval(
        correction_plan=cp,
        dry_run_report=dry,
        approval_record=approval,
        file_location_index=fli,
        media_root=media_root,
        evidence_store_root=evidence_store,
    )

    assert r["status"] == "BLOCKED"
    assert (media_root / "Movies/A.mkv").exists()


def test_apply_rename_when_approved(tmp_path: Path) -> None:
    media_root = tmp_path / "media"
    evidence_store = tmp_path / "evidence_store"

    src_rel = "Movies/A.mkv"
    _write_file(media_root / src_rel, b"aaa")

    cp = build_correction_plan(
        policy_snapshot_id="blake3:" + "a" * 64,
        evidence_snapshot_ids=["blake3:" + "b" * 64],
        toolchain_manifest_id="blake3:" + "c" * 64,
        reversibility_statement="reversible",
        plan_items=[
            PlanItemInput(
                action_type="PROPOSE_RENAME",
                target_file_id="blake3:" + "1" * 64,
                proposed_name="X.mkv",
                evidence_ids=["blake3:" + "2" * 64],
            )
        ],
    )

    fli = {
        "schema_version": "1.0",
        "object_type": "FileLocationIndex",
        "file_location_index_id": "blake3:" + "9" * 64,
        "evidence_snapshot_id": "blake3:" + "b" * 64,
        "policy_snapshot_id": "blake3:" + "a" * 64,
        "toolchain_manifest_id": "blake3:" + "c" * 64,
        "entries": [{"file_id": "blake3:" + "1" * 64, "relative_paths": [src_rel]}],
        "created_utc": "2026-01-01T00:00:00Z",
    }

    dry = build_safety_dry_run_report_from_correction_plan(
        correction_plan=cp,
        file_location_index=fli,
        media_root=media_root,
        evidence_snapshot_id="blake3:" + "b" * 64,
        policy_snapshot_id="blake3:" + "a" * 64,
        toolchain_manifest_id="blake3:" + "c" * 64,
    )

    approval_request_id = str(dry.get("approval_request_id") or ("blake3:" + "f" * 64))
    approval = _approval_record(
        decision="APPROVED",
        approval_request_id=approval_request_id,
        plan_id=cp["plan_id"],
    )

    r = apply_correction_plan_with_approval(
        correction_plan=cp,
        dry_run_report=dry,
        approval_record=approval,
        file_location_index=fli,
        media_root=media_root,
        evidence_store_root=evidence_store,
    )

    assert r["status"] in ("APPLIED", "PARTIAL")
    assert not (media_root / "Movies/A.mkv").exists()
    assert (media_root / "Movies/X.mkv").exists()

=== tests/test_correction_dry_run.py ===
from __future__ import annotations

from pathlib import Path

from aletheia_forensis.dupe_mislabel.correction_plan import build_correction_plan, PlanItemInput
from aletheia_forensis.runners.correction_dry_run import build_safety_dry_run_report_from_correction_plan


def test_dry_run_report_from_correction_plan_smoke(tmp_path: Path) -> None:
    cp = build_correction_plan(
        policy_snapshot_id="blake3:" + "a" * 64,
        evidence_snapshot_ids=["blake3:" + "b" * 64],
        toolchain_manifest_id="blake3:" + "c" * 64,
        reversibility_statement="reversible",
        plan_items=[
            PlanItemInput(
                action_type="PROPOSE_RENAME",
                target_file_id="blake3:" + "1" * 64,
                proposed_name="X.mkv",
                evidence_ids=["blake3:" + "2" * 64],
            )
        ],
    )

    # Minimal FileLocationIndex-like dict matching schema: entries[] (not files{})
    fli = {
        "schema_version": "1.0",
        "object_type": "FileLocationIndex",
        "file_location_index_id": "blake3:" + "9" * 64,
        "evidence_snapshot_id": "blake3:" + "b" * 64,
        "policy_snapshot_id": "blake3:" + "a" * 64,
        "toolchain_manifest_id": "blake3:" + "c" * 64,
        "entries": [
            {
                "file_id": "blake3:" + "1" * 64,
                "relative_paths": ["Movies/A.mkv"],
            }
        ],
        "created_utc": "2026-01-01T00:00:00Z",
    }

    r = build_safety_dry_run_report_from_correction_plan(
        correction_plan=cp,
        file_location_index=fli,
        media_root=tmp_path,
        evidence_snapshot_id="blake3:" + "b" * 64,
        policy_snapshot_id="blake3:" + "a" * 64,
        toolchain_manifest_id="blake3:" + "c" * 64,
    )

    assert r["schema_version"] == "SafetyDryRunReportSchema:1"
    assert r["artifact_type"] == "DryRunReport"
    assert r["artifact_id"].startswith("blake3:")
    assert r["approval_request_allowed"] in (True, False)
    assert isinstance(r["would_happen"], list) and len(r["would_happen"]) >= 1

=== tests/test_safety_from_correction_plan.py ===
from __future__ import annotations

from aletheia_forensis.dupe_mislabel.correction_plan import PlanItemInput, build_correction_plan
from aletheia_forensis.safety.from_correction_plan import build_safety_bundle_from_correction_plan


def test_build_safety_bundle_from_correction_plan() -> None:
    cp = build_correction_plan(
        policy_snapshot_id="blake3:" + "a" * 64,
        evidence_snapshot_ids=["blake3:" + "b" * 64],
        toolchain_manifest_id="blake3:" + "c" * 64,
        reversibility_statement="reversible",
        plan_items=[
            PlanItemInput(
                action_type="PROPOSE_RENAME",
                target_file_id="blake3:" + "1" * 64,
                proposed_name="X.mkv",
                evidence_ids=["blake3:" + "2" * 64],
            ),
            PlanItemInput(
                action_type="PROPOSE_MOVE",
                target_file_id="blake3:" + "3" * 64,
                proposed_path="Movies/Sorted",
                evidence_ids=["blake3:" + "4" * 64],
            ),
        ],
    )

    out = build_safety_bundle_from_correction_plan(
        correction_plan=cp,
        evidence_snapshot_id="blake3:" + "b" * 64,
        policy_snapshot_id="blake3:" + "a" * 64,
        toolchain_manifest_id="blake3:" + "c" * 64,
    )

    assert out.safety_plan["schema_version"] == "SafetyPlanSchema:1"
    assert out.dry_run_report["schema_version"] == "SafetyDryRunReportSchema:1"
    assert out.approval_request["schema_version"] == "SafetyApprovalRequestSchema:1"

    assert out.dry_run_report["stop_state"] == "BLOCKED_HUMAN"
    assert out.approval_request["stop_state"] == "BLOCKED_HUMAN"
    assert out.approval_request["dry_run_report_id"] == out.dry_run_report["artifact_id"]

=== quick symbol scan (runners.correction_dry_run) ===
_load_plan
build_dry_run_report
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `63016f0c-7f66-40f1-82ab-6215c04c0117`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python -m pytest -q
...............................................................................FF........................... [ 86%]
.........F.......                                                                                            [100%]
===================================================== FAILURES =====================================================
______________________________ test_persist_identity_object_idempotent_and_write_once ______________________________

obj = {'citations': [{'evidence_id': 'blake3:6666666666666666666666666666666666666666666666666666666666666666', 'probe_id_or...bbbbbbbbbbbbbbbbbb'}], 'file_id': 'blake3:0000000000000000000000000000000000000000000000000000000000000000', ...}, ...}

    def _optional_schema_validate_identity_object(obj: Mapping[str, Any]) -> None:
        """
        If the repo's schema registry includes the identity_object key, enforce it.
        If it does not, we still enforce identity invariants via validate_identity_object.
        """
        try:
            from aletheia_forensis.schema.validate import validate_schema_strict  # type: ignore
    
            # Convention used by other artifacts: schema keys are short registry names.
>           validate_schema_strict("identity_object", dict(obj))

src/aletheia_forensis/identity/persist.py:65: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

schema_key = 'identity_object'
obj = {'citations': [{'evidence_id': 'blake3:6666666666666666666666666666666666666666666666666666666666666666', 'probe_id_or...bbbbbbbbbbbbbbbbbb'}], 'file_id': 'blake3:0000000000000000000000000000000000000000000000000000000000000000', ...}, ...}

    def validate_schema_strict(schema_key: str, obj: Dict[str, Any]) -> None:
        schema_version = obj.get("schema_version")
        if not isinstance(schema_version, str):
            raise SchemaError("Missing or non-string 'schema_version'")
    
        supported = _SUPPORTED_VERSIONS.get(schema_key)
        if supported is None:
>           raise SchemaError(f"No supported versions configured for '{schema_key}'")
E           aletheia_forensis.schema.validate.SchemaError: No supported versions configured for 'identity_object'

src/aletheia_forensis/schema/validate.py:92: SchemaError

The above exception was the direct cause of the following exception:

tmp_path = PosixPath('/tmp/pytest-of-deck/pytest-7/test_persist_identity_object_i0')

    def test_persist_identity_object_idempotent_and_write_once(tmp_path: Path):
        evidence_store = tmp_path / "evidence_store"
    
        file_id = _fake_id("file")
        policy_snapshot_id = _fake_id("policy")
        evidence_snapshot_id = _fake_id("snap")
    
        material = _minimal_identity_material(
            file_id=file_id,
            policy_snapshot_id=policy_snapshot_id,
            evidence_snapshot_id=evidence_snapshot_id,
        )
        obj = build_identity_object(material)
    
>       p1 = persist_identity_object_immutable(evidence_store_root=evidence_store, identity_object=obj)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src/aletheia_forensis/tests/test_identity_object_persist.py:76: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/identity/persist.py:104: in persist_identity_object_immutable
    _optional_schema_validate_identity_object(validated)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

obj = {'citations': [{'evidence_id': 'blake3:6666666666666666666666666666666666666666666666666666666666666666', 'probe_id_or...bbbbbbbbbbbbbbbbbb'}], 'file_id': 'blake3:0000000000000000000000000000000000000000000000000000000000000000', ...}, ...}

    def _optional_schema_validate_identity_object(obj: Mapping[str, Any]) -> None:
        """
        If the repo's schema registry includes the identity_object key, enforce it.
        If it does not, we still enforce identity invariants via validate_identity_object.
        """
        try:
            from aletheia_forensis.schema.validate import validate_schema_strict  # type: ignore
    
            # Convention used by other artifacts: schema keys are short registry names.
            validate_schema_strict("identity_object", dict(obj))
        except (ModuleNotFoundError, ImportError):
            return
        except Exception as e:
            # Treat any schema failure as a schema error for persistence.
>           raise IdentityPersistenceSchemaError(str(e)) from e
E           aletheia_forensis.identity.persist.IdentityPersistenceSchemaError: No supported versions configured for 'identity_object'

src/aletheia_forensis/identity/persist.py:70: IdentityPersistenceSchemaError
________________________________ test_persist_identity_object_collision_hard_fails _________________________________

obj = {'citations': [{'evidence_id': 'blake3:6666666666666666666666666666666666666666666666666666666666666666', 'probe_id_or...bbbbbbbbbbbbbbbbbb'}], 'file_id': 'blake3:0000000000000000000000000000000000000000000000000000000000000000', ...}, ...}

    def _optional_schema_validate_identity_object(obj: Mapping[str, Any]) -> None:
        """
        If the repo's schema registry includes the identity_object key, enforce it.
        If it does not, we still enforce identity invariants via validate_identity_object.
        """
        try:
            from aletheia_forensis.schema.validate import validate_schema_strict  # type: ignore
    
            # Convention used by other artifacts: schema keys are short registry names.
>           validate_schema_strict("identity_object", dict(obj))

src/aletheia_forensis/identity/persist.py:65: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

schema_key = 'identity_object'
obj = {'citations': [{'evidence_id': 'blake3:6666666666666666666666666666666666666666666666666666666666666666', 'probe_id_or...bbbbbbbbbbbbbbbbbb'}], 'file_id': 'blake3:0000000000000000000000000000000000000000000000000000000000000000', ...}, ...}

    def validate_schema_strict(schema_key: str, obj: Dict[str, Any]) -> None:
        schema_version = obj.get("schema_version")
        if not isinstance(schema_version, str):
            raise SchemaError("Missing or non-string 'schema_version'")
    
        supported = _SUPPORTED_VERSIONS.get(schema_key)
        if supported is None:
>           raise SchemaError(f"No supported versions configured for '{schema_key}'")
E           aletheia_forensis.schema.validate.SchemaError: No supported versions configured for 'identity_object'

src/aletheia_forensis/schema/validate.py:92: SchemaError

The above exception was the direct cause of the following exception:

tmp_path = PosixPath('/tmp/pytest-of-deck/pytest-7/test_persist_identity_object_c0')

    def test_persist_identity_object_collision_hard_fails(tmp_path: Path):
        evidence_store = tmp_path / "evidence_store"
    
        file_id = _fake_id("file")
        policy_snapshot_id = _fake_id("policy")
        evidence_snapshot_id = _fake_id("snap")
    
        material = _minimal_identity_material(
            file_id=file_id,
            policy_snapshot_id=policy_snapshot_id,
            evidence_snapshot_id=evidence_snapshot_id,
        )
        obj = dict(build_identity_object(material))
    
>       p = persist_identity_object_immutable(evidence_store_root=evidence_store, identity_object=obj)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src/aletheia_forensis/tests/test_identity_object_persist.py:98: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/identity/persist.py:104: in persist_identity_object_immutable
    _optional_schema_validate_identity_object(validated)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

obj = {'citations': [{'evidence_id': 'blake3:6666666666666666666666666666666666666666666666666666666666666666', 'probe_id_or...bbbbbbbbbbbbbbbbbb'}], 'file_id': 'blake3:0000000000000000000000000000000000000000000000000000000000000000', ...}, ...}

    def _optional_schema_validate_identity_object(obj: Mapping[str, Any]) -> None:
        """
        If the repo's schema registry includes the identity_object key, enforce it.
        If it does not, we still enforce identity invariants via validate_identity_object.
        """
        try:
            from aletheia_forensis.schema.validate import validate_schema_strict  # type: ignore
    
            # Convention used by other artifacts: schema keys are short registry names.
            validate_schema_strict("identity_object", dict(obj))
        except (ModuleNotFoundError, ImportError):
            return
        except Exception as e:
            # Treat any schema failure as a schema error for persistence.
>           raise IdentityPersistenceSchemaError(str(e)) from e
E           aletheia_forensis.identity.persist.IdentityPersistenceSchemaError: No supported versions configured for 'identity_object'

src/aletheia_forensis/identity/persist.py:70: IdentityPersistenceSchemaError
__________________________________ test_build_safety_bundle_from_correction_plan ___________________________________

obj = {'artifact_id': 'blake3:dd01393fd2a0e5655acb22aae9c05b280c0818e12d0744daf369edb02b31a89a', 'artifact_type': 'Plan', 'c...-11T02:20:59Z', 'evidence_snapshot_id': 'blake3:bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', ...}

    def validate_safety_artifact(obj: Mapping[str, Any]) -> Dict[str, Any]:
        """
        Strict validator for safety artifacts (Subsystem 5d schemas).
    
        IMPORTANT:
          - This MUST NOT route through dupe_mislabel.validate (different schema registry).
          - Hard-fail on unknown schema_version.
        """
        if not isinstance(obj, Mapping):
            raise SafetySchemaError("artifact must be a mapping")
    
        sv = obj.get("schema_version")
        if not isinstance(sv, str) or not sv:
            raise SafetySchemaError("missing/invalid schema_version")
    
        try:
            schema = load_schema(sv)
        except KeyError as e:
            raise SafetySchemaVersionError(f"Unsupported schema_version: {sv}") from e
    
        try:
>           jsonschema.validate(instance=dict(obj), schema=schema)

src/aletheia_forensis/safety/validate.py:39: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

instance = {'artifact_id': 'blake3:dd01393fd2a0e5655acb22aae9c05b280c0818e12d0744daf369edb02b31a89a', 'artifact_type': 'Plan', 'c...-11T02:20:59Z', 'evidence_snapshot_id': 'blake3:bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', ...}
schema = {'$schema': 'https://json-schema.org/draft/2020-12/schema', 'additionalProperties': False, 'properties': {'artifact_ty...['schema_version', 'artifact_type', 'plan_id', 'evidence_snapshot_id', 'policy_snapshot_id', 'upstream_plan_ids'], ...}
cls = <class 'jsonschema.validators.Draft202012Validator'>, args = (), kwargs = {}
validator = Draft202012Validator(schema={'$schema': 'https://json...020-12/schema', 'additionalProperties': False, 'properties': {...tifact_type', 'plan_id', 'evidence_snapshot_id', 'policy_snapshot_id', 'upstream_plan_ids'], ...}, format_checker=None)
error = <ValidationError: "Additional properties are not allowed ('artifact_id', 'created_utc', 'notes', 'plan_ids', 'stop_state' were unexpected)">

    def validate(instance, schema, cls=None, *args, **kwargs):  # noqa: D417
        """
        Validate an instance under the given schema.
    
            >>> validate([2, 3, 4], {"maxItems": 2})
            Traceback (most recent call last):
                ...
            ValidationError: [2, 3, 4] is too long
    
        :func:`~jsonschema.validators.validate` will first verify that the
        provided schema is itself valid, since not doing so can lead to less
        obvious error messages and fail in less obvious or consistent ways.
    
        If you know you have a valid schema already, especially
        if you intend to validate multiple instances with
        the same schema, you likely would prefer using the
        `jsonschema.protocols.Validator.validate` method directly on a
        specific validator (e.g. ``Draft202012Validator.validate``).
    
    
        Arguments:
    
            instance:
    
                The instance to validate
    
            schema:
    
                The schema to validate with
    
            cls (jsonschema.protocols.Validator):
    
                The class that will be used to validate the instance.
    
        If the ``cls`` argument is not provided, two things will happen
        in accordance with the specification. First, if the schema has a
        :kw:`$schema` keyword containing a known meta-schema [#]_ then the
        proper validator will be used. The specification recommends that
        all schemas contain :kw:`$schema` properties for this reason. If no
        :kw:`$schema` property is found, the default validator class is the
        latest released draft.
    
        Any other provided positional and keyword arguments will be passed
        on when instantiating the ``cls``.
    
        Raises:
    
            `jsonschema.exceptions.ValidationError`:
    
                if the instance is invalid
    
            `jsonschema.exceptions.SchemaError`:
    
                if the schema itself is invalid
    
        .. rubric:: Footnotes
        .. [#] known by a validator registered with
            `jsonschema.validators.validates`
    
        """
        if cls is None:
            cls = validator_for(schema)
    
        cls.check_schema(schema)
        validator = cls(schema, *args, **kwargs)
        error = exceptions.best_match(validator.iter_errors(instance))
        if error is not None:
>           raise error
E           jsonschema.exceptions.ValidationError: Additional properties are not allowed ('artifact_id', 'created_utc', 'notes', 'plan_ids', 'stop_state' were unexpected)
E           
E           Failed validating 'additionalProperties' in schema:
E               {'$schema': 'https://json-schema.org/draft/2020-12/schema',
E                'title': 'SafetyPlanSchema:1',
E                'type': 'object',
E                'additionalProperties': False,
E                'required': ['schema_version',
E                             'artifact_type',
E                             'plan_id',
E                             'evidence_snapshot_id',
E                             'policy_snapshot_id',
E                             'upstream_plan_ids'],
E                'properties': {'schema_version': {'const': 'SafetyPlanSchema:1'},
E                               'artifact_type': {'const': 'SafetyPlan'},
E                               'plan_id': {'type': 'string', 'minLength': 10},
E                               'evidence_snapshot_id': {'type': 'string',
E                                                        'minLength': 10},
E                               'policy_snapshot_id': {'type': 'string',
E                                                      'minLength': 10},
E                               'toolchain_manifest_id': {'type': 'string',
E                                                         'minLength': 10},
E                               'upstream_plan_ids': {'type': 'array',
E                                                     'items': {'type': 'string',
E                                                               'minLength': 10},
E                                                     'minItems': 1}}}
E           
E           On instance:
E               {'schema_version': 'SafetyPlanSchema:1',
E                'artifact_type': 'Plan',
E                'evidence_snapshot_id': 'blake3:bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb',
E                'policy_snapshot_id': 'blake3:aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa',
E                'toolchain_manifest_id': 'blake3:cccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc',
E                'plan_ids': ['blake3:0de6f85041aa34900fc348b1da60254233e9497891587857f108b8adf4e1ff21'],
E                'stop_state': 'RESOLVED',
E                'notes': 'Safety plan derived from correction plan (no execution '
E                         'performed).',
E                'artifact_id': 'blake3:dd01393fd2a0e5655acb22aae9c05b280c0818e12d0744daf369edb02b31a89a',
E                'created_utc': '2026-02-11T02:20:59Z'}

.venv/lib/python3.13/site-packages/jsonschema/validators.py:1332: ValidationError

The above exception was the direct cause of the following exception:

    def test_build_safety_bundle_from_correction_plan() -> None:
        cp = build_correction_plan(
            policy_snapshot_id="blake3:" + "a" * 64,
            evidence_snapshot_ids=["blake3:" + "b" * 64],
            toolchain_manifest_id="blake3:" + "c" * 64,
            reversibility_statement="reversible",
            plan_items=[
                PlanItemInput(
                    action_type="PROPOSE_RENAME",
                    target_file_id="blake3:" + "1" * 64,
                    proposed_name="X.mkv",
                    evidence_ids=["blake3:" + "2" * 64],
                ),
                PlanItemInput(
                    action_type="PROPOSE_MOVE",
                    target_file_id="blake3:" + "3" * 64,
                    proposed_path="Movies/Sorted",
                    evidence_ids=["blake3:" + "4" * 64],
                ),
            ],
        )
    
>       out = build_safety_bundle_from_correction_plan(
            correction_plan=cp,
            evidence_snapshot_id="blake3:" + "b" * 64,
            policy_snapshot_id="blake3:" + "a" * 64,
            toolchain_manifest_id="blake3:" + "c" * 64,
        )

src/aletheia_forensis/tests/test_safety_from_correction_plan.py:29: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/safety/from_correction_plan.py:185: in build_safety_bundle_from_correction_plan
    validate_safety_artifact(safety_plan)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

obj = {'artifact_id': 'blake3:dd01393fd2a0e5655acb22aae9c05b280c0818e12d0744daf369edb02b31a89a', 'artifact_type': 'Plan', 'c...-11T02:20:59Z', 'evidence_snapshot_id': 'blake3:bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', ...}

    def validate_safety_artifact(obj: Mapping[str, Any]) -> Dict[str, Any]:
        """
        Strict validator for safety artifacts (Subsystem 5d schemas).
    
        IMPORTANT:
          - This MUST NOT route through dupe_mislabel.validate (different schema registry).
          - Hard-fail on unknown schema_version.
        """
        if not isinstance(obj, Mapping):
            raise SafetySchemaError("artifact must be a mapping")
    
        sv = obj.get("schema_version")
        if not isinstance(sv, str) or not sv:
            raise SafetySchemaError("missing/invalid schema_version")
    
        try:
            schema = load_schema(sv)
        except KeyError as e:
            raise SafetySchemaVersionError(f"Unsupported schema_version: {sv}") from e
    
        try:
            jsonschema.validate(instance=dict(obj), schema=schema)
        except jsonschema.ValidationError as e:
>           raise SafetySchemaError(str(e)) from e
E           aletheia_forensis.safety.validate.SafetySchemaError: Additional properties are not allowed ('artifact_id', 'created_utc', 'notes', 'plan_ids', 'stop_state' were unexpected)
E           
E           Failed validating 'additionalProperties' in schema:
E               {'$schema': 'https://json-schema.org/draft/2020-12/schema',
E                'title': 'SafetyPlanSchema:1',
E                'type': 'object',
E                'additionalProperties': False,
E                'required': ['schema_version',
E                             'artifact_type',
E                             'plan_id',
E                             'evidence_snapshot_id',
E                             'policy_snapshot_id',
E                             'upstream_plan_ids'],
E                'properties': {'schema_version': {'const': 'SafetyPlanSchema:1'},
E                               'artifact_type': {'const': 'SafetyPlan'},
E                               'plan_id': {'type': 'string', 'minLength': 10},
E                               'evidence_snapshot_id': {'type': 'string',
E                                                        'minLength': 10},
E                               'policy_snapshot_id': {'type': 'string',
E                                                      'minLength': 10},
E                               'toolchain_manifest_id': {'type': 'string',
E                                                         'minLength': 10},
E                               'upstream_plan_ids': {'type': 'array',
E                                                     'items': {'type': 'string',
E                                                               'minLength': 10},
E                                                     'minItems': 1}}}
E           
E           On instance:
E               {'schema_version': 'SafetyPlanSchema:1',
E                'artifact_type': 'Plan',
E                'evidence_snapshot_id': 'blake3:bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb',
E                'policy_snapshot_id': 'blake3:aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa',
E                'toolchain_manifest_id': 'blake3:cccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc',
E                'plan_ids': ['blake3:0de6f85041aa34900fc348b1da60254233e9497891587857f108b8adf4e1ff21'],
E                'stop_state': 'RESOLVED',
E                'notes': 'Safety plan derived from correction plan (no execution '
E                         'performed).',
E                'artifact_id': 'blake3:dd01393fd2a0e5655acb22aae9c05b280c0818e12d0744daf369edb02b31a89a',
E                'created_utc': '2026-02-11T02:20:59Z'}

src/aletheia_forensis/safety/validate.py:41: SafetySchemaError
============================================= short test summary info ==============================================
FAILED src/aletheia_forensis/tests/test_identity_object_persist.py::test_persist_identity_object_idempotent_and_write_once - aletheia_forensis.identity.persist.IdentityPersistenceSchemaError: No supported versions configured for 'identi...
FAILED src/aletheia_forensis/tests/test_identity_object_persist.py::test_persist_identity_object_collision_hard_fails - aletheia_forensis.identity.persist.IdentityPersistenceSchemaError: No supported versions configured for 'identi...
FAILED src/aletheia_forensis/tests/test_safety_from_correction_plan.py::test_build_safety_bundle_from_correction_plan - aletheia_forensis.safety.validate.SafetySchemaError: Additional properties are not allowed ('artifact_id', 'cre...
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `fad20f69-9c09-4aed-8e43-462deb75daad`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python -m pytest -q
...............................................................................FF........................... [ 86%]
.........F.......                                                                                            [100%]
===================================================== FAILURES =====================================================
______________________________ test_persist_identity_object_idempotent_and_write_once ______________________________

obj = {'citations': [{'evidence_id': 'blake3:6666666666666666666666666666666666666666666666666666666666666666', 'probe_id_or...bbbbbbbbbbbbbbbbbb'}], 'file_id': 'blake3:0000000000000000000000000000000000000000000000000000000000000000', ...}, ...}

    def _optional_schema_validate_identity_object(obj: Mapping[str, Any]) -> None:
        """
        If the repo's schema registry includes the identity_object key, enforce it.
        If it does not, we still enforce identity invariants via validate_identity_object.
        """
        try:
            from aletheia_forensis.schema.validate import validate_schema_strict  # type: ignore
    
            # Convention used by other artifacts: schema keys are short registry names.
>           validate_schema_strict("identity_object", dict(obj))

src/aletheia_forensis/identity/persist.py:65: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

schema_key = 'identity_object'
obj = {'citations': [{'evidence_id': 'blake3:6666666666666666666666666666666666666666666666666666666666666666', 'probe_id_or...bbbbbbbbbbbbbbbbbb'}], 'file_id': 'blake3:0000000000000000000000000000000000000000000000000000000000000000', ...}, ...}

    def validate_schema_strict(schema_key: str, obj: Dict[str, Any]) -> None:
        schema_version = obj.get("schema_version")
        if not isinstance(schema_version, str):
            raise SchemaError("Missing or non-string 'schema_version'")
    
        supported = _SUPPORTED_VERSIONS.get(schema_key)
        if supported is None:
>           raise SchemaError(f"No supported versions configured for '{schema_key}'")
E           aletheia_forensis.schema.validate.SchemaError: No supported versions configured for 'identity_object'

src/aletheia_forensis/schema/validate.py:92: SchemaError

The above exception was the direct cause of the following exception:

tmp_path = PosixPath('/tmp/pytest-of-deck/pytest-7/test_persist_identity_object_i0')

    def test_persist_identity_object_idempotent_and_write_once(tmp_path: Path):
        evidence_store = tmp_path / "evidence_store"
    
        file_id = _fake_id("file")
        policy_snapshot_id = _fake_id("policy")
        evidence_snapshot_id = _fake_id("snap")
    
        material = _minimal_identity_material(
            file_id=file_id,
            policy_snapshot_id=policy_snapshot_id,
            evidence_snapshot_id=evidence_snapshot_id,
        )
        obj = build_identity_object(material)
    
>       p1 = persist_identity_object_immutable(evidence_store_root=evidence_store, identity_object=obj)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src/aletheia_forensis/tests/test_identity_object_persist.py:76: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/identity/persist.py:104: in persist_identity_object_immutable
    _optional_schema_validate_identity_object(validated)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

obj = {'citations': [{'evidence_id': 'blake3:6666666666666666666666666666666666666666666666666666666666666666', 'probe_id_or...bbbbbbbbbbbbbbbbbb'}], 'file_id': 'blake3:0000000000000000000000000000000000000000000000000000000000000000', ...}, ...}

    def _optional_schema_validate_identity_object(obj: Mapping[str, Any]) -> None:
        """
        If the repo's schema registry includes the identity_object key, enforce it.
        If it does not, we still enforce identity invariants via validate_identity_object.
        """
        try:
            from aletheia_forensis.schema.validate import validate_schema_strict  # type: ignore
    
            # Convention used by other artifacts: schema keys are short registry names.
            validate_schema_strict("identity_object", dict(obj))
        except (ModuleNotFoundError, ImportError):
            return
        except Exception as e:
            # Treat any schema failure as a schema error for persistence.
>           raise IdentityPersistenceSchemaError(str(e)) from e
E           aletheia_forensis.identity.persist.IdentityPersistenceSchemaError: No supported versions configured for 'identity_object'

src/aletheia_forensis/identity/persist.py:70: IdentityPersistenceSchemaError
________________________________ test_persist_identity_object_collision_hard_fails _________________________________

obj = {'citations': [{'evidence_id': 'blake3:6666666666666666666666666666666666666666666666666666666666666666', 'probe_id_or...bbbbbbbbbbbbbbbbbb'}], 'file_id': 'blake3:0000000000000000000000000000000000000000000000000000000000000000', ...}, ...}

    def _optional_schema_validate_identity_object(obj: Mapping[str, Any]) -> None:
        """
        If the repo's schema registry includes the identity_object key, enforce it.
        If it does not, we still enforce identity invariants via validate_identity_object.
        """
        try:
            from aletheia_forensis.schema.validate import validate_schema_strict  # type: ignore
    
            # Convention used by other artifacts: schema keys are short registry names.
>           validate_schema_strict("identity_object", dict(obj))

src/aletheia_forensis/identity/persist.py:65: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

schema_key = 'identity_object'
obj = {'citations': [{'evidence_id': 'blake3:6666666666666666666666666666666666666666666666666666666666666666', 'probe_id_or...bbbbbbbbbbbbbbbbbb'}], 'file_id': 'blake3:0000000000000000000000000000000000000000000000000000000000000000', ...}, ...}

    def validate_schema_strict(schema_key: str, obj: Dict[str, Any]) -> None:
        schema_version = obj.get("schema_version")
        if not isinstance(schema_version, str):
            raise SchemaError("Missing or non-string 'schema_version'")
    
        supported = _SUPPORTED_VERSIONS.get(schema_key)
        if supported is None:
>           raise SchemaError(f"No supported versions configured for '{schema_key}'")
E           aletheia_forensis.schema.validate.SchemaError: No supported versions configured for 'identity_object'

src/aletheia_forensis/schema/validate.py:92: SchemaError

The above exception was the direct cause of the following exception:

tmp_path = PosixPath('/tmp/pytest-of-deck/pytest-7/test_persist_identity_object_c0')

    def test_persist_identity_object_collision_hard_fails(tmp_path: Path):
        evidence_store = tmp_path / "evidence_store"
    
        file_id = _fake_id("file")
        policy_snapshot_id = _fake_id("policy")
        evidence_snapshot_id = _fake_id("snap")
    
        material = _minimal_identity_material(
            file_id=file_id,
            policy_snapshot_id=policy_snapshot_id,
            evidence_snapshot_id=evidence_snapshot_id,
        )
        obj = dict(build_identity_object(material))
    
>       p = persist_identity_object_immutable(evidence_store_root=evidence_store, identity_object=obj)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src/aletheia_forensis/tests/test_identity_object_persist.py:98: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/identity/persist.py:104: in persist_identity_object_immutable
    _optional_schema_validate_identity_object(validated)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

obj = {'citations': [{'evidence_id': 'blake3:6666666666666666666666666666666666666666666666666666666666666666', 'probe_id_or...bbbbbbbbbbbbbbbbbb'}], 'file_id': 'blake3:0000000000000000000000000000000000000000000000000000000000000000', ...}, ...}

    def _optional_schema_validate_identity_object(obj: Mapping[str, Any]) -> None:
        """
        If the repo's schema registry includes the identity_object key, enforce it.
        If it does not, we still enforce identity invariants via validate_identity_object.
        """
        try:
            from aletheia_forensis.schema.validate import validate_schema_strict  # type: ignore
    
            # Convention used by other artifacts: schema keys are short registry names.
            validate_schema_strict("identity_object", dict(obj))
        except (ModuleNotFoundError, ImportError):
            return
        except Exception as e:
            # Treat any schema failure as a schema error for persistence.
>           raise IdentityPersistenceSchemaError(str(e)) from e
E           aletheia_forensis.identity.persist.IdentityPersistenceSchemaError: No supported versions configured for 'identity_object'

src/aletheia_forensis/identity/persist.py:70: IdentityPersistenceSchemaError
__________________________________ test_build_safety_bundle_from_correction_plan ___________________________________

obj = {'artifact_id': 'blake3:dd01393fd2a0e5655acb22aae9c05b280c0818e12d0744daf369edb02b31a89a', 'artifact_type': 'Plan', 'c...-11T02:20:59Z', 'evidence_snapshot_id': 'blake3:bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', ...}

    def validate_safety_artifact(obj: Mapping[str, Any]) -> Dict[str, Any]:
        """
        Strict validator for safety artifacts (Subsystem 5d schemas).
    
        IMPORTANT:
          - This MUST NOT route through dupe_mislabel.validate (different schema registry).
          - Hard-fail on unknown schema_version.
        """
        if not isinstance(obj, Mapping):
            raise SafetySchemaError("artifact must be a mapping")
    
        sv = obj.get("schema_version")
        if not isinstance(sv, str) or not sv:
            raise SafetySchemaError("missing/invalid schema_version")
    
        try:
            schema = load_schema(sv)
        except KeyError as e:
            raise SafetySchemaVersionError(f"Unsupported schema_version: {sv}") from e
    
        try:
>           jsonschema.validate(instance=dict(obj), schema=schema)

src/aletheia_forensis/safety/validate.py:39: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

instance = {'artifact_id': 'blake3:dd01393fd2a0e5655acb22aae9c05b280c0818e12d0744daf369edb02b31a89a', 'artifact_type': 'Plan', 'c...-11T02:20:59Z', 'evidence_snapshot_id': 'blake3:bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', ...}
schema = {'$schema': 'https://json-schema.org/draft/2020-12/schema', 'additionalProperties': False, 'properties': {'artifact_ty...['schema_version', 'artifact_type', 'plan_id', 'evidence_snapshot_id', 'policy_snapshot_id', 'upstream_plan_ids'], ...}
cls = <class 'jsonschema.validators.Draft202012Validator'>, args = (), kwargs = {}
validator = Draft202012Validator(schema={'$schema': 'https://json...020-12/schema', 'additionalProperties': False, 'properties': {...tifact_type', 'plan_id', 'evidence_snapshot_id', 'policy_snapshot_id', 'upstream_plan_ids'], ...}, format_checker=None)
error = <ValidationError: "Additional properties are not allowed ('artifact_id', 'created_utc', 'notes', 'plan_ids', 'stop_state' were unexpected)">

    def validate(instance, schema, cls=None, *args, **kwargs):  # noqa: D417
        """
        Validate an instance under the given schema.
    
            >>> validate([2, 3, 4], {"maxItems": 2})
            Traceback (most recent call last):
                ...
            ValidationError: [2, 3, 4] is too long
    
        :func:`~jsonschema.validators.validate` will first verify that the
        provided schema is itself valid, since not doing so can lead to less
        obvious error messages and fail in less obvious or consistent ways.
    
        If you know you have a valid schema already, especially
        if you intend to validate multiple instances with
        the same schema, you likely would prefer using the
        `jsonschema.protocols.Validator.validate` method directly on a
        specific validator (e.g. ``Draft202012Validator.validate``).
    
    
        Arguments:
    
            instance:
    
                The instance to validate
    
            schema:
    
                The schema to validate with
    
            cls (jsonschema.protocols.Validator):
    
                The class that will be used to validate the instance.
    
        If the ``cls`` argument is not provided, two things will happen
        in accordance with the specification. First, if the schema has a
        :kw:`$schema` keyword containing a known meta-schema [#]_ then the
        proper validator will be used. The specification recommends that
        all schemas contain :kw:`$schema` properties for this reason. If no
        :kw:`$schema` property is found, the default validator class is the
        latest released draft.
    
        Any other provided positional and keyword arguments will be passed
        on when instantiating the ``cls``.
    
        Raises:
    
            `jsonschema.exceptions.ValidationError`:
    
                if the instance is invalid
    
            `jsonschema.exceptions.SchemaError`:
    
                if the schema itself is invalid
    
        .. rubric:: Footnotes
        .. [#] known by a validator registered with
            `jsonschema.validators.validates`
    
        """
        if cls is None:
            cls = validator_for(schema)
    
        cls.check_schema(schema)
        validator = cls(schema, *args, **kwargs)
        error = exceptions.best_match(validator.iter_errors(instance))
        if error is not None:
>           raise error
E           jsonschema.exceptions.ValidationError: Additional properties are not allowed ('artifact_id', 'created_utc', 'notes', 'plan_ids', 'stop_state' were unexpected)
E           
E           Failed validating 'additionalProperties' in schema:
E               {'$schema': 'https://json-schema.org/draft/2020-12/schema',
E                'title': 'SafetyPlanSchema:1',
E                'type': 'object',
E                'additionalProperties': False,
E                'required': ['schema_version',
E                             'artifact_type',
E                             'plan_id',
E                             'evidence_snapshot_id',
E                             'policy_snapshot_id',
E                             'upstream_plan_ids'],
E                'properties': {'schema_version': {'const': 'SafetyPlanSchema:1'},
E                               'artifact_type': {'const': 'SafetyPlan'},
E                               'plan_id': {'type': 'string', 'minLength': 10},
E                               'evidence_snapshot_id': {'type': 'string',
E                                                        'minLength': 10},
E                               'policy_snapshot_id': {'type': 'string',
E                                                      'minLength': 10},
E                               'toolchain_manifest_id': {'type': 'string',
E                                                         'minLength': 10},
E                               'upstream_plan_ids': {'type': 'array',
E                                                     'items': {'type': 'string',
E                                                               'minLength': 10},
E                                                     'minItems': 1}}}
E           
E           On instance:
E               {'schema_version': 'SafetyPlanSchema:1',
E                'artifact_type': 'Plan',
E                'evidence_snapshot_id': 'blake3:bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb',
E                'policy_snapshot_id': 'blake3:aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa',
E                'toolchain_manifest_id': 'blake3:cccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc',
E                'plan_ids': ['blake3:0de6f85041aa34900fc348b1da60254233e9497891587857f108b8adf4e1ff21'],
E                'stop_state': 'RESOLVED',
E                'notes': 'Safety plan derived from correction plan (no execution '
E                         'performed).',
E                'artifact_id': 'blake3:dd01393fd2a0e5655acb22aae9c05b280c0818e12d0744daf369edb02b31a89a',
E                'created_utc': '2026-02-11T02:20:59Z'}

.venv/lib/python3.13/site-packages/jsonschema/validators.py:1332: ValidationError

The above exception was the direct cause of the following exception:

    def test_build_safety_bundle_from_correction_plan() -> None:
        cp = build_correction_plan(
            policy_snapshot_id="blake3:" + "a" * 64,
            evidence_snapshot_ids=["blake3:" + "b" * 64],
            toolchain_manifest_id="blake3:" + "c" * 64,
            reversibility_statement="reversible",
            plan_items=[
                PlanItemInput(
                    action_type="PROPOSE_RENAME",
                    target_file_id="blake3:" + "1" * 64,
                    proposed_name="X.mkv",
                    evidence_ids=["blake3:" + "2" * 64],
                ),
                PlanItemInput(
                    action_type="PROPOSE_MOVE",
                    target_file_id="blake3:" + "3" * 64,
                    proposed_path="Movies/Sorted",
                    evidence_ids=["blake3:" + "4" * 64],
                ),
            ],
        )
    
>       out = build_safety_bundle_from_correction_plan(
            correction_plan=cp,
            evidence_snapshot_id="blake3:" + "b" * 64,
            policy_snapshot_id="blake3:" + "a" * 64,
            toolchain_manifest_id="blake3:" + "c" * 64,
        )

src/aletheia_forensis/tests/test_safety_from_correction_plan.py:29: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/safety/from_correction_plan.py:185: in build_safety_bundle_from_correction_plan
    validate_safety_artifact(safety_plan)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

obj = {'artifact_id': 'blake3:dd01393fd2a0e5655acb22aae9c05b280c0818e12d0744daf369edb02b31a89a', 'artifact_type': 'Plan', 'c...-11T02:20:59Z', 'evidence_snapshot_id': 'blake3:bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', ...}

    def validate_safety_artifact(obj: Mapping[str, Any]) -> Dict[str, Any]:
        """
        Strict validator for safety artifacts (Subsystem 5d schemas).
    
        IMPORTANT:
          - This MUST NOT route through dupe_mislabel.validate (different schema registry).
          - Hard-fail on unknown schema_version.
        """
        if not isinstance(obj, Mapping):
            raise SafetySchemaError("artifact must be a mapping")
    
        sv = obj.get("schema_version")
        if not isinstance(sv, str) or not sv:
            raise SafetySchemaError("missing/invalid schema_version")
    
        try:
            schema = load_schema(sv)
        except KeyError as e:
            raise SafetySchemaVersionError(f"Unsupported schema_version: {sv}") from e
    
        try:
            jsonschema.validate(instance=dict(obj), schema=schema)
        except jsonschema.ValidationError as e:
>           raise SafetySchemaError(str(e)) from e
E           aletheia_forensis.safety.validate.SafetySchemaError: Additional properties are not allowed ('artifact_id', 'created_utc', 'notes', 'plan_ids', 'stop_state' were unexpected)
E           
E           Failed validating 'additionalProperties' in schema:
E               {'$schema': 'https://json-schema.org/draft/2020-12/schema',
E                'title': 'SafetyPlanSchema:1',
E                'type': 'object',
E                'additionalProperties': False,
E                'required': ['schema_version',
E                             'artifact_type',
E                             'plan_id',
E                             'evidence_snapshot_id',
E                             'policy_snapshot_id',
E                             'upstream_plan_ids'],
E                'properties': {'schema_version': {'const': 'SafetyPlanSchema:1'},
E                               'artifact_type': {'const': 'SafetyPlan'},
E                               'plan_id': {'type': 'string', 'minLength': 10},
E                               'evidence_snapshot_id': {'type': 'string',
E                                                        'minLength': 10},
E                               'policy_snapshot_id': {'type': 'string',
E                                                      'minLength': 10},
E                               'toolchain_manifest_id': {'type': 'string',
E                                                         'minLength': 10},
E                               'upstream_plan_ids': {'type': 'array',
E                                                     'items': {'type': 'string',
E                                                               'minLength': 10},
E                                                     'minItems': 1}}}
E           
E           On instance:
E               {'schema_version': 'SafetyPlanSchema:1',
E                'artifact_type': 'Plan',
E                'evidence_snapshot_id': 'blake3:bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb',
E                'policy_snapshot_id': 'blake3:aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa',
E                'toolchain_manifest_id': 'blake3:cccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc',
E                'plan_ids': ['blake3:0de6f85041aa34900fc348b1da60254233e9497891587857f108b8adf4e1ff21'],
E                'stop_state': 'RESOLVED',
E                'notes': 'Safety plan derived from correction plan (no execution '
E                         'performed).',
E                'artifact_id': 'blake3:dd01393fd2a0e5655acb22aae9c05b280c0818e12d0744daf369edb02b31a89a',
E                'created_utc': '2026-02-11T02:20:59Z'}

src/aletheia_forensis/safety/validate.py:41: SafetySchemaError
============================================= short test summary info ==============================================
FAILED src/aletheia_forensis/tests/test_identity_object_persist.py::test_persist_identity_object_idempotent_and_write_once - aletheia_forensis.identity.persist.IdentityPersistenceSchemaError: No supported versions configured for 'identi...
FAILED src/aletheia_forensis/tests/test_identity_object_persist.py::test_persist_identity_object_collision_hard_fails - aletheia_forensis.identity.persist.IdentityPersistenceSchemaError: No supported versions configured for 'identi...
FAILED src/aletheia_forensis/tests/test_safety_from_correction_plan.py::test_build_safety_bundle_from_correction_plan - aletheia_forensis.safety.validate.SafetySchemaError: Additional properties are not allowed ('artifact_id', 'cre...
(1)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && PYTHONPATH=src ./.venv/bin/python -m pytest -q
................................................................................F........................... [ 86%]
.........F.......                                                                                            [100%]
===================================================== FAILURES =====================================================
________________________________ test_persist_identity_object_collision_hard_fails _________________________________

tmp_path = PosixPath('/tmp/pytest-of-deck/pytest-8/test_persist_identity_object_c0')

    def test_persist_identity_object_collision_hard_fails(tmp_path: Path):
        evidence_store = tmp_path / "evidence_store"
    
        file_id = _fake_id("file")
        policy_snapshot_id = _fake_id("policy")
        evidence_snapshot_id = _fake_id("snap")
    
        material = _minimal_identity_material(
            file_id=file_id,
            policy_snapshot_id=policy_snapshot_id,
            evidence_snapshot_id=evidence_snapshot_id,
        )
        obj = dict(build_identity_object(material))
    
        p = persist_identity_object_immutable(evidence_store_root=evidence_store, identity_object=obj)
        assert p.exists()
    
        # Force a same-path, different-bytes write-once collision:
        # Keep identity_object_id the same but mutate a non-id field.
        mutated = dict(obj)
        mutated["identity_id"] = "MUTATED_IDENTITY_GROUP"
    
        with pytest.raises(IdentityPersistenceCollisionError):
>           persist_identity_object_immutable(evidence_store_root=evidence_store, identity_object=mutated)

src/aletheia_forensis/tests/test_identity_object_persist.py:107: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/identity/persist.py:81: in persist_identity_object_immutable
    validated = validate_identity_object(identity_object)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

identity_object = {'citations': [{'evidence_id': 'blake3:6666666666666666666666666666666666666666666666666666666666666666', 'probe_id_or...bbbbbbbbbbbbbbbbbb'}], 'file_id': 'blake3:0000000000000000000000000000000000000000000000000000000000000000', ...}, ...}

    def validate_identity_object(identity_object: Mapping[str, Any]) -> Mapping[str, Any]:
        """
        Validate an IdentityObject artifact and enforce deterministic invariants.
    
        Invariant:
        - identity_object_id MUST equal the deterministic hash of the
          IdentityObject with identity_object_id excluded.
    
        This function:
        - hard-fails on any mismatch
        - does not mutate input
        """
    
        m = _require_mapping(identity_object, what="identity_object")
    
        schema_version = m.get("schema_version")
        if schema_version != IDENTITY_OBJECT_SCHEMA_V1:
            raise UnsupportedSchemaVersionError(
                schema_version=schema_version,
                supported=(IDENTITY_OBJECT_SCHEMA_V1,),
            )
    
        if "identity_object_id" not in m:
            raise IdentityInvariantViolation(
                "IdentityObject missing required field: identity_object_id"
            )
    
        declared_id = m["identity_object_id"]
        if not isinstance(declared_id, str):
            raise IdentityInvariantViolation(
                "identity_object_id must be a string"
            )
    
        # ------------------------------------------------------------------
        # IMPORTANT: identity_object_id is NOT part of its own hash material
        # ------------------------------------------------------------------
        material = copy.deepcopy(m)
        material.pop("identity_object_id")
    
        derived_id = derive_identity_object_id(material)
    
        if declared_id != derived_id:
>           raise IdentityInvariantViolation(
                "identity_object_id does not match derived value"
            )
E           aletheia_forensis.identity.object.IdentityInvariantViolation: identity_object_id does not match derived value

src/aletheia_forensis/identity/object.py:70: IdentityInvariantViolation
__________________________________ test_build_safety_bundle_from_correction_plan ___________________________________

obj = {'approval_request_id': 'blake3:8273a98dbd452750055c41ee7a283b19c9a969477d2c6814f58d9c6d2bed7299', 'artifact_type': 'A...-02-11T02:26:14Z', 'dry_run_report_id': 'blake3:0ccd627eaa767589548c586193446f052c4ccdff6aa6928476426e8813a9c4ef', ...}

    def validate_safety_artifact(obj: Mapping[str, Any]) -> Dict[str, Any]:
        """
        Strict validator for safety artifacts (Subsystem 5d schemas).
    
        IMPORTANT:
          - This MUST NOT route through dupe_mislabel.validate (different schema registry).
          - Hard-fail on unknown schema_version.
        """
        if not isinstance(obj, Mapping):
            raise SafetySchemaError("artifact must be a mapping")
    
        sv = obj.get("schema_version")
        if not isinstance(sv, str) or not sv:
            raise SafetySchemaError("missing/invalid schema_version")
    
        try:
            schema = load_schema(sv)
        except KeyError as e:
            raise SafetySchemaVersionError(f"Unsupported schema_version: {sv}") from e
    
        try:
>           jsonschema.validate(instance=dict(obj), schema=schema)

src/aletheia_forensis/safety/validate.py:39: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

instance = {'approval_request_id': 'blake3:8273a98dbd452750055c41ee7a283b19c9a969477d2c6814f58d9c6d2bed7299', 'artifact_type': 'A...-02-11T02:26:14Z', 'dry_run_report_id': 'blake3:0ccd627eaa767589548c586193446f052c4ccdff6aa6928476426e8813a9c4ef', ...}
schema = {'$schema': 'https://json-schema.org/draft/2020-12/schema', 'additionalProperties': False, 'properties': {'artifact_id...chema_version', 'artifact_type', 'artifact_id', 'created_utc', 'evidence_snapshot_id', 'policy_snapshot_id', ...], ...}
cls = <class 'jsonschema.validators.Draft202012Validator'>, args = (), kwargs = {}
validator = Draft202012Validator(schema={'$schema': 'https://json...020-12/schema', 'additionalProperties': False, 'properties': {...act_type', 'artifact_id', 'created_utc', 'evidence_snapshot_id', 'policy_snapshot_id', ...], ...}, format_checker=None)
error = <ValidationError: "Additional properties are not allowed ('approval_request_id' was unexpected)">

    def validate(instance, schema, cls=None, *args, **kwargs):  # noqa: D417
        """
        Validate an instance under the given schema.
    
            >>> validate([2, 3, 4], {"maxItems": 2})
            Traceback (most recent call last):
                ...
            ValidationError: [2, 3, 4] is too long
    
        :func:`~jsonschema.validators.validate` will first verify that the
        provided schema is itself valid, since not doing so can lead to less
        obvious error messages and fail in less obvious or consistent ways.
    
        If you know you have a valid schema already, especially
        if you intend to validate multiple instances with
        the same schema, you likely would prefer using the
        `jsonschema.protocols.Validator.validate` method directly on a
        specific validator (e.g. ``Draft202012Validator.validate``).
    
    
        Arguments:
    
            instance:
    
                The instance to validate
    
            schema:
    
                The schema to validate with
    
            cls (jsonschema.protocols.Validator):
    
                The class that will be used to validate the instance.
    
        If the ``cls`` argument is not provided, two things will happen
        in accordance with the specification. First, if the schema has a
        :kw:`$schema` keyword containing a known meta-schema [#]_ then the
        proper validator will be used. The specification recommends that
        all schemas contain :kw:`$schema` properties for this reason. If no
        :kw:`$schema` property is found, the default validator class is the
        latest released draft.
    
        Any other provided positional and keyword arguments will be passed
        on when instantiating the ``cls``.
    
        Raises:
    
            `jsonschema.exceptions.ValidationError`:
    
                if the instance is invalid
    
            `jsonschema.exceptions.SchemaError`:
    
                if the schema itself is invalid
    
        .. rubric:: Footnotes
        .. [#] known by a validator registered with
            `jsonschema.validators.validates`
    
        """
        if cls is None:
            cls = validator_for(schema)
    
        cls.check_schema(schema)
        validator = cls(schema, *args, **kwargs)
        error = exceptions.best_match(validator.iter_errors(instance))
        if error is not None:
>           raise error
E           jsonschema.exceptions.ValidationError: Additional properties are not allowed ('approval_request_id' was unexpected)
E           
E           Failed validating 'additionalProperties' in schema:
E               {'$schema': 'https://json-schema.org/draft/2020-12/schema',
E                'title': 'SafetyApprovalRequestSchema:1',
E                'type': 'object',
E                'additionalProperties': False,
E                'required': ['schema_version',
E                             'artifact_type',
E                             'artifact_id',
E                             'created_utc',
E                             'evidence_snapshot_id',
E                             'policy_snapshot_id',
E                             'plan_ids',
E                             'dry_run_report_id',
E                             'stop_state',
E                             'scope_lock'],
E                'properties': {'schema_version': {'const': 'SafetyApprovalRequestSchema:1'},
E                               'artifact_type': {'const': 'ApprovalRequest'},
E                               'artifact_id': {'type': 'string', 'minLength': 10},
E                               'created_utc': {'type': 'string', 'minLength': 10},
E                               'evidence_snapshot_id': {'type': 'string',
E                                                        'minLength': 10},
E                               'policy_snapshot_id': {'type': 'string',
E                                                      'minLength': 10},
E                               'toolchain_manifest_id': {'type': 'string',
E                                                         'minLength': 10},
E                               'plan_ids': {'type': 'array',
E                                            'items': {'type': 'string',
E                                                      'minLength': 10},
E                                            'minItems': 1},
E                               'dry_run_report_id': {'type': 'string',
E                                                     'minLength': 10},
E                               'stop_state': {'const': 'BLOCKED_HUMAN'},
E                               'scope_lock': {'type': 'object',
E                                              'additionalProperties': False,
E                                              'required': ['actions_digest',
E                                                           'non_actions_digest'],
E                                              'properties': {'actions_digest': {'type': 'string',
E                                                                                'minLength': 10},
E                                                             'non_actions_digest': {'type': 'string',
E                                                                                    'minLength': 10}}},
E                               'explanation': {'type': 'string'}}}
E           
E           On instance:
E               {'schema_version': 'SafetyApprovalRequestSchema:1',
E                'artifact_type': 'ApprovalRequest',
E                'evidence_snapshot_id': 'blake3:bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb',
E                'policy_snapshot_id': 'blake3:aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa',
E                'toolchain_manifest_id': 'blake3:cccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc',
E                'dry_run_report_id': 'blake3:0ccd627eaa767589548c586193446f052c4ccdff6aa6928476426e8813a9c4ef',
E                'plan_ids': ['blake3:0de6f85041aa34900fc348b1da60254233e9497891587857f108b8adf4e1ff21'],
E                'stop_state': 'BLOCKED_HUMAN',
E                'approval_request_id': 'blake3:8273a98dbd452750055c41ee7a283b19c9a969477d2c6814f58d9c6d2bed7299',
E                'created_utc': '2026-02-11T02:26:14Z'}

.venv/lib/python3.13/site-packages/jsonschema/validators.py:1332: ValidationError

The above exception was the direct cause of the following exception:

    def test_build_safety_bundle_from_correction_plan() -> None:
        cp = build_correction_plan(
            policy_snapshot_id="blake3:" + "a" * 64,
            evidence_snapshot_ids=["blake3:" + "b" * 64],
            toolchain_manifest_id="blake3:" + "c" * 64,
            reversibility_statement="reversible",
            plan_items=[
                PlanItemInput(
                    action_type="PROPOSE_RENAME",
                    target_file_id="blake3:" + "1" * 64,
                    proposed_name="X.mkv",
                    evidence_ids=["blake3:" + "2" * 64],
                ),
                PlanItemInput(
                    action_type="PROPOSE_MOVE",
                    target_file_id="blake3:" + "3" * 64,
                    proposed_path="Movies/Sorted",
                    evidence_ids=["blake3:" + "4" * 64],
                ),
            ],
        )
    
>       out = build_safety_bundle_from_correction_plan(
            correction_plan=cp,
            evidence_snapshot_id="blake3:" + "b" * 64,
            policy_snapshot_id="blake3:" + "a" * 64,
            toolchain_manifest_id="blake3:" + "c" * 64,
        )

src/aletheia_forensis/tests/test_safety_from_correction_plan.py:29: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/safety/from_correction_plan.py:197: in build_safety_bundle_from_correction_plan
    validate_safety_artifact(approval)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

obj = {'approval_request_id': 'blake3:8273a98dbd452750055c41ee7a283b19c9a969477d2c6814f58d9c6d2bed7299', 'artifact_type': 'A...-02-11T02:26:14Z', 'dry_run_report_id': 'blake3:0ccd627eaa767589548c586193446f052c4ccdff6aa6928476426e8813a9c4ef', ...}

    def validate_safety_artifact(obj: Mapping[str, Any]) -> Dict[str, Any]:
        """
        Strict validator for safety artifacts (Subsystem 5d schemas).
    
        IMPORTANT:
          - This MUST NOT route through dupe_mislabel.validate (different schema registry).
          - Hard-fail on unknown schema_version.
        """
        if not isinstance(obj, Mapping):
            raise SafetySchemaError("artifact must be a mapping")
    
        sv = obj.get("schema_version")
        if not isinstance(sv, str) or not sv:
            raise SafetySchemaError("missing/invalid schema_version")
    
        try:
            schema = load_schema(sv)
        except KeyError as e:
            raise SafetySchemaVersionError(f"Unsupported schema_version: {sv}") from e
    
        try:
            jsonschema.validate(instance=dict(obj), schema=schema)
        except jsonschema.ValidationError as e:
>           raise SafetySchemaError(str(e)) from e
E           aletheia_forensis.safety.validate.SafetySchemaError: Additional properties are not allowed ('approval_request_id' was unexpected)
E           
E           Failed validating 'additionalProperties' in schema:
E               {'$schema': 'https://json-schema.org/draft/2020-12/schema',
E                'title': 'SafetyApprovalRequestSchema:1',
E                'type': 'object',
E                'additionalProperties': False,
E                'required': ['schema_version',
E                             'artifact_type',
E                             'artifact_id',
E                             'created_utc',
E                             'evidence_snapshot_id',
E                             'policy_snapshot_id',
E                             'plan_ids',
E                             'dry_run_report_id',
E                             'stop_state',
E                             'scope_lock'],
E                'properties': {'schema_version': {'const': 'SafetyApprovalRequestSchema:1'},
E                               'artifact_type': {'const': 'ApprovalRequest'},
E                               'artifact_id': {'type': 'string', 'minLength': 10},
E                               'created_utc': {'type': 'string', 'minLength': 10},
E                               'evidence_snapshot_id': {'type': 'string',
E                                                        'minLength': 10},
E                               'policy_snapshot_id': {'type': 'string',
E                                                      'minLength': 10},
E                               'toolchain_manifest_id': {'type': 'string',
E                                                         'minLength': 10},
E                               'plan_ids': {'type': 'array',
E                                            'items': {'type': 'string',
E                                                      'minLength': 10},
E                                            'minItems': 1},
E                               'dry_run_report_id': {'type': 'string',
E                                                     'minLength': 10},
E                               'stop_state': {'const': 'BLOCKED_HUMAN'},
E                               'scope_lock': {'type': 'object',
E                                              'additionalProperties': False,
E                                              'required': ['actions_digest',
E                                                           'non_actions_digest'],
E                                              'properties': {'actions_digest': {'type': 'string',
E                                                                                'minLength': 10},
E                                                             'non_actions_digest': {'type': 'string',
E                                                                                    'minLength': 10}}},
E                               'explanation': {'type': 'string'}}}
E           
E           On instance:
E               {'schema_version': 'SafetyApprovalRequestSchema:1',
E                'artifact_type': 'ApprovalRequest',
E                'evidence_snapshot_id': 'blake3:bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb',
E                'policy_snapshot_id': 'blake3:aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa',
E                'toolchain_manifest_id': 'blake3:cccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc',
E                'dry_run_report_id': 'blake3:0ccd627eaa767589548c586193446f052c4ccdff6aa6928476426e8813a9c4ef',
E                'plan_ids': ['blake3:0de6f85041aa34900fc348b1da60254233e9497891587857f108b8adf4e1ff21'],
E                'stop_state': 'BLOCKED_HUMAN',
E                'approval_request_id': 'blake3:8273a98dbd452750055c41ee7a283b19c9a969477d2c6814f58d9c6d2bed7299',
E                'created_utc': '2026-02-11T02:26:14Z'}

src/aletheia_forensis/safety/validate.py:41: SafetySchemaError
============================================= short test summary info ==============================================
FAILED src/aletheia_forensis/tests/test_identity_object_persist.py::test_persist_identity_object_collision_hard_fails - aletheia_forensis.identity.object.IdentityInvariantViolation: identity_object_id does not match derived value
FAILED src/aletheia_forensis/tests/test_safety_from_correction_plan.py::test_build_safety_bundle_from_correction_plan - aletheia_forensis.safety.validate.SafetySchemaError: Additional properties are not allowed ('approval_request_i...
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `d90dcc00-57a2-49f2-b0c3-fba262619584`

(1)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && PYTHONPATH=src ./.venv/bin/python -m pytest -q
............................................................................................................ [ 86%]
.................                                                                                            [100%]
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `630b6281-a526-443b-ae8f-bd4d9507ee00`

chat 9 is supposed to be making sure that my local ai can scan and repair my drive. I have a test folder that we can run it against. we have NOT addressed this. 9 is not done. and who asked for a chat 9g?
