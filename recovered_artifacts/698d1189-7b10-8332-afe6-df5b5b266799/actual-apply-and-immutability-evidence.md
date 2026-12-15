# Historical apply tests, persistence collision and actual move

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9n. AI Operator _ Library Doctor_698d1189-7b10-8332-afe6-df5b5b266799.raw.json` (blob `205ee3012c2e1fd38796c9075be111d60757ceda`); Markdown blob `fc0f6b0612edbd0999c7b2241ef7e1625aebb8f6`. Historical evidence only, not new authorization or runtime certification.

## Source user message `fe6e582a-b9e5-4684-bb59-de9690de7a4e`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path

from aletheia_forensis.safety.build import build_approval_record
from aletheia_forensis.safety.validate import validate_approval_record_strict
from aletheia_forensis.runners.correction_apply import apply_correction_plan_with_approval

REPO = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
EVIDENCE_STORE = REPO / "evidence_store"

MEDIA_ROOT = Path("/run/media/deck/20 TB/diagnosis_test")

PLAN_PATH = Path(
    "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/plans/correction_plans/blake3/"
    "blake3_1ccd270b755401b6b44fadc9b659762e9caa96cb1dd9845c8ec96f672c723e6c.json"
)
DRY_RUN_REPORT_PATH = Path(
    "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/safety_bundle/blake3/"
    "blake3_e3dd234a332b44da0525b9525e38a3f566cf9f07d26316fe1cbad7bd7a9c4b6c.dry_run.json"
)
APPROVAL_REQUEST_PATH = Path(
    "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/safety_bundle/blake3/"
    "blake3_21ccc42d9115e7bfc826dcc23387fd5d5a3205ad10b2c87c3bb6f9499a744495.approval_request.json"
)

FILE_LOCATION_INDEX_ID = "blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df"

def load_json(p: Path) -> dict:
    return json.loads(p.read_text("utf-8"))

plan = load_json(PLAN_PATH)
dry = load_json(DRY_RUN_REPORT_PATH)
req = load_json(APPROVAL_REQUEST_PATH)

plan_id = str(plan.get("plan_id") or "")
dry_id = str(dry.get("artifact_id") or "")
req_id = str(req.get("artifact_id") or "")

if not plan_id.startswith("blake3:"):
    raise SystemExit("plan missing/invalid plan_id")
if not dry_id.startswith("blake3:"):
    raise SystemExit("dry_run_report missing/invalid artifact_id")
if not req_id.startswith("blake3:"):
    raise SystemExit("approval_request missing/invalid artifact_id")

# Load FileLocationIndex object (executor requires it to resolve target instance)
shard = FILE_LOCATION_INDEX_ID.split(":", 1)[1][:2]
IDX_PATH = REPO / "evidence_store" / "location_index" / "blake3" / shard / f"{FILE_LOCATION_INDEX_ID}.json"
idx = load_json(IDX_PATH)

print("STEP: build APPROVED SafetyApprovalRecord (operator-simulated)")
approval = build_approval_record(
    approval_request=req,
    decision="APPROVED",
    decided_by="operator_local",
    decision_reason="DEV_TEST_APPROVAL",
)
validate_approval_record_strict(approval)

# Persist immutable approval record under evidence_store/operator_reports (same immutability rules as other operatorPYint(json.dumps(report, indent=2))ORE,roval(val")─────────────") exists with different bytes")
Traceback (most recent call last):
  File "<stdin>", line 7, in <module>
ImportError: cannot import name 'validate_approval_record_strict' from 'aletheia_forensis.safety.validate' (/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/safety/validate.py)
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `69ffaff7-8ff0-456a-af44-c50add6047f8`

(1)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path

from aletheia_forensis.safety.build import build_approval_record
from aletheia_forensis.safety import validate as safety_validate
from aletheia_forensis.runners.correction_apply import apply_correction_plan_with_approval

REPO = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
EVIDENCE_STORE = REPO / "evidence_store"
MEDIA_ROOT = Path("/run/media/deck/20 TB/diagnosis_test")

PLAN_PATH = Path(
    "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/plans/correction_plans/blake3/"
    "blake3_1ccd270b755401b6b44fadc9b659762e9caa96cb1dd9845c8ec96f672c723e6c.json"
)
DRY_RUN_REPORT_PATH = Path(
    "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/safety_bundle/blake3/"
    "blake3_e3dd234a332b44da0525b9525e38a3f566cf9f07d26316fe1cbad7bd7a9c4b6c.dry_run.json"
)
APPROVAL_REQUEST_PATH = Path(
    "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/safety_bundle/blake3/"
    "blake3_21ccc42d9115e7bfc826dcc23387fd5d5a3205ad10b2c87c3bb6f9499a744495.approval_request.json"
)

FILE_LOCATION_INDEX_ID = "blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df"

def load_json(p: Path) -> dict:
    return json.loads(p.read_text("utf-8"))

def validate_approval_record(obj: dict) -> None:
    fn = getattr(safety_validate, "validate_approval_record_strict", None)
    if callable(fn):
        fn(obj)
        return
    fn = getattr(safety_validate, "validate_safety_artifact", None)
    if callable(fn):
        fn(obj)
        return
    raise RuntimeError("No safety approval record validator available")

plan = load_json(PLAN_PATH)
dry = load_json(DRY_RUN_REPORT_PATH)
req = load_json(APPROVAL_REQUEST_PATH)

plan_id = str(plan.get("plan_id") or "")
dry_id = str(dry.get("artifact_id") or "")
req_id = str(req.get("artifact_id") or "")

if not plan_id.startswith("blake3:"):
    raise SystemExit("plan missing/invalid plan_id")
if not dry_id.startswith("blake3:"):
    raise SystemExit("dry_run_report missing/invalid artifact_id")
if not req_id.startswith("blake3:"):
    raise SystemExit("approval_request missing/invalid artifact_id")

# Load FileLocationIndex object (executor requires it to resolve target instance)
shard = FILE_LOCATION_INDEX_ID.split(":", 1)[1][:2]
IDX_PATH = REPO / "evidence_store" / "location_index" / "blake3" / shard / f"{FILE_LOCATION_INDEX_ID}.json"
PYint(json.dumps(report, indent=2))ORE,roval(val")─────────────") exists with different bytes")
STEP: build APPROVED SafetyApprovalRecord (operator-simulated)
Traceback (most recent call last):
  File "<stdin>", line 64, in <module>
TypeError: build_approval_record() got an unexpected keyword argument 'approval_request'. Did you mean 'approval_request_id'?
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `935137f5-5f54-4672-a2cd-59970656e38a`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import inspect
import json
from pathlib import Path

from aletheia_forensis.safety import validate as safety_validate
from aletheia_forensis.safety import build as safety_build
from aletheia_forensis.runners.correction_apply import apply_correction_plan_with_approval

REPO = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
EVIDENCE_STORE = REPO / "evidence_store"
MEDIA_ROOT = Path("/run/media/deck/20 TB/diagnosis_test")

PLAN_PATH = Path(
    "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/plans/correction_plans/blake3/"
    "blake3_1ccd270b755401b6b44fadc9b659762e9caa96cb1dd9845c8ec96f672c723e6c.json"
)
DRY_RUN_REPORT_PATH = Path(
    "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/safety_bundle/blake3/"
    "blake3_e3dd234a332b44da0525b9525e38a3f566cf9f07d26316fe1cbad7bd7a9c4b6c.dry_run.json"
)
APPROVAL_REQUEST_PATH = Path(
    "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/safety_bundle/blake3/"
    "blake3_21ccc42d9115e7bfc826dcc23387fd5d5a3205ad10b2c87c3bb6f9499a744495.approval_request.json"
)

FILE_LOCATION_INDEX_ID = "blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df"

def load_json(p: Path) -> dict:
    return json.loads(p.read_text("utf-8"))

def validate_approval_record(obj: dict) -> None:
    fn = getattr(safety_validate, "validate_approval_record_strict", None)
    if callable(fn):
        fn(obj)
        return
    fn = getattr(safety_validate, "validate_safety_artifact", None)
    if callable(fn):
        fn(obj)
        return
    raise RuntimeError("No safety approval record validator available")

plan = load_json(PLAN_PATH)
dry = load_json(DRY_RUN_REPORT_PATH)
req = load_json(APPROVAL_REQUEST_PATH)

plan_id = str(plan.get("plan_id") or "")
dry_id = str(dry.get("artifact_id") or "")
req_id = str(req.get("artifact_id") or "")
if not plan_id.startswith("blake3:"):
    raise SystemExit("plan missing/invalid plan_id")
if not dry_id.startswith("blake3:"):
    raise SystemExit("dry_run_report missing/invalid artifact_id")
if not req_id.startswith("blake3:"):
    raise SystemExit("approval_request missing/invalid artifact_id")

# FileLocationIndex object
shard = FILE_LOCATION_INDEX_ID.split(":", 1)[1][:2]
IDX_PATH = REPO / "evidence_store" / "location_index" / "blake3" / shard / f"{FILE_LOCATION_INDEX_ID}.json"
PYint(json.dumps(report, indent=2))ORE,roval(val")─────────────") exists with different bytes"))")
STEP: build APPROVED SafetyApprovalRecord (operator-simulated)
build_approval_record signature: (*, evidence_snapshot_id: 'str', policy_snapshot_id: 'str', approval_request_id: 'str', plan_ids: 'List[str]', decision: 'str', human_identity: 'str', stop_state: 'str', toolchain_manifest_id: 'Optional[str]' = None, notes: 'Optional[str]' = None) -> 'Dict[str, Any]'
Traceback (most recent call last):
  File "<stdin>", line 86, in <module>
TypeError: build_approval_record() missing 5 required keyword-only arguments: 'evidence_snapshot_id', 'policy_snapshot_id', 'plan_ids', 'human_identity', and 'stop_state'
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `037fc284-4554-4675-9f2c-078ba30768f0`

(1)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path

from aletheia_forensis.safety import validate as safety_validate
from aletheia_forensis.safety import build as safety_build
from aletheia_forensis.runners.correction_apply import apply_correction_plan_with_approval

REPO = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
EVIDENCE_STORE = REPO / "evidence_store"
MEDIA_ROOT = Path("/run/media/deck/20 TB/diagnosis_test")

PLAN_PATH = Path(
    "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/plans/correction_plans/blake3/"
    "blake3_1ccd270b755401b6b44fadc9b659762e9caa96cb1dd9845c8ec96f672c723e6c.json"
)
DRY_RUN_REPORT_PATH = Path(
    "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/safety_bundle/blake3/"
    "blake3_e3dd234a332b44da0525b9525e38a3f566cf9f07d26316fe1cbad7bd7a9c4b6c.dry_run.json"
)
APPROVAL_REQUEST_PATH = Path(
    "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/safety_bundle/blake3/"
    "blake3_21ccc42d9115e7bfc826dcc23387fd5d5a3205ad10b2c87c3bb6f9499a744495.approval_request.json"
)

FILE_LOCATION_INDEX_ID = "blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df"

def load_json(p: Path) -> dict:
    return json.loads(p.read_text("utf-8"))

def validate_approval_record(obj: dict) -> None:
    fn = getattr(safety_validate, "validate_approval_record_strict", None)
    if callable(fn):
        fn(obj)
        return
    fn = getattr(safety_validate, "validate_safety_artifact", None)
    if callable(fn):
        fn(obj)
        return
    raise RuntimeError("No safety approval record validator available")

plan = load_json(PLAN_PATH)
dry = load_json(DRY_RUN_REPORT_PATH)
req = load_json(APPROVAL_REQUEST_PATH)

plan_id = str(plan.get("plan_id") or "")
if not plan_id.startswith("blake3:"):
    raise SystemExit("plan missing/invalid plan_id")

# Derive required ids
policy_snapshot_id = str(plan.get("policy_snapshot_id") or "")
evidence_ids = plan.get("evidence_snapshot_ids") or []
if not (isinstance(evidence_ids, list) and evidence_ids and isinstance(evidence_ids[0], str)):
    raise SystemExit("plan missing evidence_snapshot_ids")
evidence_snapshot_id = evidence_ids[0]

toolchain_manifest_id = str(plan.get("toolchain_manifest_id") or "")
if not toolchain_manifest_id.startswith("blake3:"):
    raise SystemExit("plan missing/invalid toolchain_manifest_id")

PYint(json.dumps(report, indent=2))ORE,roval(val")─────────────") exists with different bytes")EX_ID}.json"
STEP: build APPROVED SafetyApprovalRecord (operator-simulated)
approval_record_id: blake3:e93c76288f5c8bc55c959448fbf855b374cefb0b751a7d4b6ce3e33a0c5d5936
approval_record_path: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/operator_reports/blake3_e93c76288f5c8bc55c959448fbf855b374cefb0b751a7d4b6ce3e33a0c5d5936.approval_record.json
────────────────────────────────────────────────────────
STEP: apply_correction_plan_with_approval
Traceback (most recent call last):
  File "/usr/lib/python3.13/pathlib/_local.py", line 722, in mkdir
    os.mkdir(self, mode)
    ~~~~~~~~^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: '/run/media/deck/20 TB/diagnosis_test/__aletheia_quarantine__/redundant/blake3:66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619'

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "<stdin>", line 105, in <module>
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/correction_apply.py", line 309, in apply_correction_plan_with_approval
    dest_abs.parent.mkdir(parents=True, exist_ok=True)
    ~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.13/pathlib/_local.py", line 727, in mkdir
    self.mkdir(mode, parents=False, exist_ok=exist_ok)
    ~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.13/pathlib/_local.py", line 722, in mkdir
    os.mkdir(self, mode)
    ~~~~~~~~^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: '/run/media/deck/20 TB/diagnosis_test/__aletheia_quarantine__/redundant/blake3:66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619'
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `aae70dae-a73a-46a9-a13d-5780ed4091ac`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m pytest -q
............................................................................................................ [ 86%]
.................                                                                                            [100%]
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `06561c53-7e48-447f-be3c-20529476481c`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json, subprocess
from pathlib import Path

REPO = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
PYEXE = REPO / ".venv" / "bin" / "python"

POLICY_ID = "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1"
EVIDENCE_ID = "blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec"
TOOLCHAIN_ID = "blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6"
FILE_LOCATION_INDEX_ID = "blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df"

MEDIA_ROOT = Path("/run/media/deck/20 TB/diagnosis_test")

def run(cmd: list[str]) -> str:
    p = subprocess.run(cmd, text=True, capture_output=True)
    if p.returncode != 0:
        print("STDOUT:\n", p.stdout)
        print("STDERR:\n", p.stderr)
        raise SystemExit(p.returncode)
    return p.stdout

print("STEP: build CorrectionPlan (snapshot runner)")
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
items = plan.get("plan_items") or []
moves = [it for it in items if isinstance(it, dict) and it.get("action_type") == "PROPOSE_MOVE"]
marks = [it for it in items if isinstance(it, dict) and it.get("action_type") == "MARK_REDUNDANT"]
print("plan_id:", plan.get("plan_id"))
print("plan_items:", len(items), "MARK_REDUNDANT:", len(marks), "PROPOSE_MOVE:", len(moves))
print("────────────────────────────────────────────────────────")
if moves:
    for it in moves:
        print("PROPOSE_MOVE source_relative_path:", it.get("source_relative_path"))
        print("PROPOSE_MOVE proposed_path:", it.get("proposed_path"))
print("────────────────────────────────────────────────────────")

print("STEP: persist CorrectionPlan immutably (exact bytes)")
from aletheia_forensis.dupe_mislabel.persist import persist_correction_plan_immutable
plan_path = persist_correction_plan_immutable(
    evidence_store_root=REPO / "evidence_store",
    correction_plan=plan,
)
print("plan_path:", plan_path)

print("STEP: build Safety bundle from CorrectionPlan")
from aletheia_forensis.safety.from_correction_plan import build_safety_bundle_from_correction_plan
bundle = build_safety_bundle_from_correction_plan(
    correction_plan=plan,
    evidence_snapshot_id=EVIDENCE_ID,
    policy_snapshot_id=POLICY_ID,
    toolchain_manifest_id=TOOLCHAIN_ID,
PYint(json.dumps(report, indent=2))ATION_INDEX_ID,port apply_correction_plan_with_approval]}.approval_record.json"_a
STEP: build CorrectionPlan (snapshot runner)
plan_id: blake3:089b843d43ddd7e5b1af930bf0129fa3c797c7416f76ec2fcc4dcf05f353a0a7
plan_items: 2 MARK_REDUNDANT: 1 PROPOSE_MOVE: 1
────────────────────────────────────────────────────────
PROPOSE_MOVE source_relative_path: 10,000 BC_2008_PG-13/10,000 BC_2008_PG-13.mp4
PROPOSE_MOVE proposed_path: __aletheia_quarantine__/redundant/66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619
────────────────────────────────────────────────────────
STEP: persist CorrectionPlan immutably (exact bytes)
plan_path: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/plans/correction_plans/blake3/blake3_089b843d43ddd7e5b1af930bf0129fa3c797c7416f76ec2fcc4dcf05f353a0a7.json
STEP: build Safety bundle from CorrectionPlan
Traceback (most recent call last):
  File "<stdin>", line 64, in <module>
TypeError: 'SafetyBundle' object is not subscriptable
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `2a977a8e-5465-41de-8ea0-0a02e9a0b469`

(1)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json, subprocess
from pathlib import Path

REPO = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
PYEXE = REPO / ".venv" / "bin" / "python"

POLICY_ID = "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1"
EVIDENCE_ID = "blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec"
TOOLCHAIN_ID = "blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6"
FILE_LOCATION_INDEX_ID = "blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df"

def run(cmd: list[str]) -> str:
    p = subprocess.run(cmd, text=True, capture_output=True)
    if p.returncode != 0:
        print("STDOUT:\n", p.stdout)
        print("STDERR:\n", p.stderr)
        raise SystemExit(p.returncode)
    return p.stdout

print("STEP: build CorrectionPlan (snapshot runner)")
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
print("plan_id:", plan.get("plan_id"))
print("plan_items:", len(plan.get("plan_items") or []))
print("────────────────────────────────────────────────────────")

print("STEP: persist CorrectionPlan immutably (exact bytes)")
from aletheia_forensis.dupe_mislabel.persist import persist_correction_plan_immutable
plan_path = persist_correction_plan_immutable(
    evidence_store_root=REPO / "evidence_store",
    correction_plan=plan,
)
print("plan_path:", plan_path)
print("────────────────────────────────────────────────────────")

print("STEP: build Safety bundle from CorrectionPlan")
from aletheia_forensis.safety.from_correction_plan import build_safety_bundle_from_correction_plan
bundle = build_safety_bundle_from_correction_plan(
    correction_plan=plan,
    evidence_snapshot_id=EVIDENCE_ID,
    policy_snapshot_id=POLICY_ID,
    toolchain_manifest_id=TOOLCHAIN_ID,
)

# SafetyBundle is an object/dataclass (not subscriptable)
safety_plan = bundle.safety_plan
dry_run = bundle.dry_run_report
approval_request = bundle.approval_request

print("safety_plan_id:", safety_plan.get("artifact_id"))
print("dry_run_report_id:", dry_run.get("artifact_id"))
PYint("DONE: plan + safety bundle persisted")_request.json" {path}")lake3"
STEP: build CorrectionPlan (snapshot runner)
plan_id: blake3:089b843d43ddd7e5b1af930bf0129fa3c797c7416f76ec2fcc4dcf05f353a0a7
plan_items: 2
────────────────────────────────────────────────────────
STEP: persist CorrectionPlan immutably (exact bytes)
Traceback (most recent call last):
  File "<stdin>", line 39, in <module>
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/persist.py", line 70, in persist_correction_plan_immutable
    raise CorrectionPlanPersistError(
    ...<2 lines>...
    )
aletheia_forensis.dupe_mislabel.persist.CorrectionPlanPersistError: IMMUTABILITY VIOLATION: CorrectionPlan exists with different bytes (plan_id=blake3:089b843d43ddd7e5b1af930bf0129fa3c797c7416f76ec2fcc4dcf05f353a0a7)
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `9e6931dd-5128-424c-96c8-cb633f79f361`

(1)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PLAN_ID="blake3:089b843d43ddd7e5b1af930bf0129fa3c797c7416f76ec2fcc4dcf05f353a0a7" && \
BAD_PATH="evidence_store/plans/correction_plans/blake3/blake3_089b843d43ddd7e5b1af930bf0129fa3c797c7416f76ec2fcc4dcf05f353a0a7.json" && \
QDIR="evidence_store/quarantine/immutability_violations" && \
mkdir -p "$QDIR" && \
if [ -f "$BAD_PATH" ]; then
  echo "FOUND bad persisted plan: $BAD_PATH"
  sha256sum "$BAD_PATH" | sed 's/^/sha256: /'
  mv -v "$BAD_PATH" "$QDIR/$(date -u +%Y%m%dT%H%M%SZ)_$(basename "$BAD_PATH")"
else
  echo "No file at $BAD_PATH (nothing to quarantine)"
fi
FOUND bad persisted plan: evidence_store/plans/correction_plans/blake3/blake3_089b843d43ddd7e5b1af930bf0129fa3c797c7416f76ec2fcc4dcf05f353a0a7.json
sha256: bc63957c2b846ab4851a0dc28a97844da377630db1b5f11ff3dca3504ee2a29d  evidence_store/plans/correction_plans/blake3/blake3_089b843d43ddd7e5b1af930bf0129fa3c797c7416f76ec2fcc4dcf05f353a0a7.json
renamed 'evidence_store/plans/correction_plans/blake3/blake3_089b843d43ddd7e5b1af930bf0129fa3c797c7416f76ec2fcc4dcf05f353a0a7.json' -> 'evidence_store/quarantine/immutability_violations/20260212T012208Z_blake3_089b843d43ddd7e5b1af930bf0129fa3c797c7416f76ec2fcc4dcf05f353a0a7.json'
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `697201ef-2f68-4d17-aafc-a9910c9a77b8`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json, subprocess
from pathlib import Path

REPO = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
PYEXE = REPO / ".venv" / "bin" / "python"

POLICY_ID = "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1"
EVIDENCE_ID = "blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec"
TOOLCHAIN_ID = "blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6"
FILE_LOCATION_INDEX_ID = "blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df"

def run(cmd: list[str]) -> str:
    p = subprocess.run(cmd, text=True, capture_output=True)
    if p.returncode != 0:
        print("STDOUT:\n", p.stdout)
        print("STDERR:\n", p.stderr)
        raise SystemExit(p.returncode)
    return p.stdout

print("STEP: build CorrectionPlan (snapshot runner)")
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
items = plan.get("plan_items") or []
moves = [it for it in items if isinstance(it, dict) and it.get("action_type") == "PROPOSE_MOVE"]
marks = [it for it in items if isinstance(it, dict) and it.get("action_type") == "MARK_REDUNDANT"]

print("plan_id:", plan.get("plan_id"))
print("schema_version:", plan.get("schema_version"))
print("plan_items:", len(items), "MARK_REDUNDANT:", len(marks), "PROPOSE_MOVE:", len(moves))
for it in moves:
    print("PROPOSE_MOVE source_relative_path:", it.get("source_relative_path"))
    print("PROPOSE_MOVE proposed_path:", it.get("proposed_path"))
print("────────────────────────────────────────────────────────")

print("STEP: persist CorrectionPlan immutably (canonical bytes)")
from aletheia_forensis.dupe_mislabel.persist import persist_correction_plan_immutable
plan_path = persist_correction_plan_immutable(
    evidence_store_root=REPO / "evidence_store",
    correction_plan=plan,
)
print("plan_path:", plan_path)
print("────────────────────────────────────────────────────────")

print("STEP: build + persist Safety bundle from CorrectionPlan")
from aletheia_forensis.safety.from_correction_plan import build_safety_bundle_from_correction_plan
from aletheia_forensis.safety.persist import persist_safety_bundle_immutable

bundle = build_safety_bundle_from_correction_plan(
    correction_plan=plan,
    evidence_snapshot_id=EVIDENCE_ID,
    policy_snapshot_id=POLICY_ID,
PYint("DONE: plan + safety bundle persisted (canonical bytes)")fact_id"))
STEP: build CorrectionPlan (snapshot runner)
plan_id: blake3:089b843d43ddd7e5b1af930bf0129fa3c797c7416f76ec2fcc4dcf05f353a0a7
schema_version: CorrectionPlanSchema:2
plan_items: 2 MARK_REDUNDANT: 1 PROPOSE_MOVE: 1
PROPOSE_MOVE source_relative_path: 10,000 BC_2008_PG-13/10,000 BC_2008_PG-13.mp4
PROPOSE_MOVE proposed_path: __aletheia_quarantine__/redundant/66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619
────────────────────────────────────────────────────────
STEP: persist CorrectionPlan immutably (canonical bytes)
plan_path: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/plans/correction_plans/blake3/blake3_089b843d43ddd7e5b1af930bf0129fa3c797c7416f76ec2fcc4dcf05f353a0a7.json
────────────────────────────────────────────────────────
STEP: build + persist Safety bundle from CorrectionPlan
Traceback (most recent call last):
  File "<stdin>", line 56, in <module>
ModuleNotFoundError: No module named 'aletheia_forensis.safety.persist'
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `98103ae8-39ff-4c36-a431-4b34a6c0512c`

(1)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
rg -n "safety_bundle|persist_.*bundle|persist_.*safety|persist_.*approval|persist_.*dry_run" src/aletheia_forensis/safety src/aletheia_forensis/runners src/aletheia_forensis/storage -S
src/aletheia_forensis/safety/from_correction_plan.py
127:def build_safety_bundle_from_correction_plan(
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `36414ab7-2e01-45f3-a0a9-8793118cc0fc`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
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
PYint("approval_request_path:", ar_path)CE_STORE, artifact_id=ar_id, suffix="approval_request", obj=approval_request
SafetyBundle type: <class 'aletheia_forensis.safety.from_correction_plan.SafetyBundle'>
SafetyBundle attrs: ['approval_request', 'dry_run_report', 'safety_plan']
artifact_ids:
 - safety_plan: 
 - dry_run_report: blake3:f50a73e9ab2e3b7e562e4e0f1c81235f69e8df72b31bc158611849d47385fab9
 - approval_request: blake3:b9e60dde5beee367597f1c4b3fd6102886fa438f7f6cfe32fed140301c916e63
Traceback (most recent call last):
  File "<stdin>", line 86, in <module>
  File "<stdin>", line 31, in _persist_immutable
ValueError: invalid artifact_id for safety_plan: ''
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `641940ec-fd6c-4a7f-b55c-394718ed2e3a`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict

from aletheia_forensis.safety.from_correction_plan import build_safety_bundle_from_correction_plan

REPO = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")

PLAN_PATH = Path(
    "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/plans/correction_plans/blake3/"
    "blake3_089b843d43ddd7e5b1af930bf0129fa3c797c7416f76ec2fcc4dcf05f353a0a7.json"
)

POLICY_ID = "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1"
EVIDENCE_ID = "blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec"
TOOLCHAIN_ID = "blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6"

def load_json(p: Path) -> Dict[str, Any]:
    return json.loads(p.read_text("utf-8"))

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

print("safety_plan type:", type(sp))
print("safety_plan keys:", sorted(sp.keys()))
print("safety_plan id-like fields:")
for k in ("artifact_id","safety_plan_id","plan_id","id","approval_request_id","dry_run_report_id"):
    if k in sp:
        print(f" - {k}: {sp.get(k)!r}")

print("dry_run_report artifact_id:", dr.get("artifact_id"))
print("approval_request artifact_id:", ar.get("artifact_id"))

print("────────────────────────────────────────────────────────")
print("SAFETY_PLAN_JSON")
print(json.dumps(sp, indent=2, sort_keys=True))
PY
safety_plan type: <class 'dict'>
safety_plan keys: ['artifact_type', 'evidence_snapshot_id', 'plan_id', 'policy_snapshot_id', 'schema_version', 'toolchain_manifest_id', 'upstream_plan_ids']
safety_plan id-like fields:
 - plan_id: 'blake3:8d0da103d57ac78633cad4b15b6ac80558d48e4940ebc07e49da15d471490125'
dry_run_report artifact_id: blake3:f50a73e9ab2e3b7e562e4e0f1c81235f69e8df72b31bc158611849d47385fab9
approval_request artifact_id: blake3:85d6d8248fe8bbf841a40afe326610a79e301e301a4c96f4eedd6205e55ab582
────────────────────────────────────────────────────────
SAFETY_PLAN_JSON
{
  "artifact_type": "SafetyPlan",
  "evidence_snapshot_id": "blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec",
  "plan_id": "blake3:8d0da103d57ac78633cad4b15b6ac80558d48e4940ebc07e49da15d471490125",
  "policy_snapshot_id": "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1",
  "schema_version": "SafetyPlanSchema:1",
  "toolchain_manifest_id": "blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6",
  "upstream_plan_ids": [
    "blake3:089b843d43ddd7e5b1af930bf0129fa3c797c7416f76ec2fcc4dcf05f353a0a7"
  ]
}
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `1a1317b1-0391-4c16-8313-2ad6664f394a`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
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

PYint("approval_request_path:", ar_path)r, blake3_id=ar_id, suffix="approval_request", obj=ar)
SAFETY_BUNDLE_PERSISTED
safety_plan_id: blake3:8d0da103d57ac78633cad4b15b6ac80558d48e4940ebc07e49da15d471490125
safety_plan_path: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/safety_bundle/blake3/blake3_8d0da103d57ac78633cad4b15b6ac80558d48e4940ebc07e49da15d471490125.safety_plan.json
dry_run_report_id: blake3:f50a73e9ab2e3b7e562e4e0f1c81235f69e8df72b31bc158611849d47385fab9
dry_run_report_path: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/safety_bundle/blake3/blake3_f50a73e9ab2e3b7e562e4e0f1c81235f69e8df72b31bc158611849d47385fab9.dry_run.json
approval_request_id: blake3:f79810a21f2e514e520f7c75f35e06768e2399d89b59177a13ebdee9a11196b1
approval_request_path: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/safety_bundle/blake3/blake3_f79810a21f2e514e520f7c75f35e06768e2399d89b59177a13ebdee9a11196b1.approval_request.json
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `a166bbcd-70a8-4474-b1e4-af6fd8b4348b`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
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
PYint(json.dumps(report, indent=2, sort_keys=True)) {missing} (sig={apply_sig})")not in kwargs] "")se ""validate_saf
PRECHECK_OK: quarantine_base: /run/media/deck/20 TB/diagnosis_test/__aletheia_quarantine__/redundant
STEP: build APPROVED ApprovalRecord (strict)
build_approval_record signature: (*, evidence_snapshot_id: 'str', policy_snapshot_id: 'str', approval_request_id: 'str', plan_ids: 'List[str]', decision: 'str', human_identity: 'str', stop_state: 'str', toolchain_manifest_id: 'Optional[str]' = None, notes: 'Optional[str]' = None) -> 'Dict[str, Any]'
approval_record_id: blake3:69119dd7e9fe616a983a8ffc2827006e33a06f589052122dcf35c7a8d6fc6c14
approval_record_path: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/operator_reports/blake3_69119dd7e9fe616a983a8ffc2827006e33a06f589052122dcf35c7a8d6fc6c14.approval_record.json
────────────────────────────────────────────────────────
STEP: apply_correction_plan_with_approval
apply_correction_plan_with_approval signature: (*, correction_plan: 'Mapping[str, Any]', dry_run_report: 'Mapping[str, Any]', approval_record: 'Mapping[str, Any]', file_location_index: 'Mapping[str, Any]', media_root: 'Path', evidence_store_root: 'Path') -> 'Dict[str, Any]'
Traceback (most recent call last):
  File "<stdin>", line 155, in <module>
TypeError: apply_correction_plan_with_approval() missing 2 required keyword-only arguments: 'dry_run_report' and 'file_location_index'
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `89555ae2-945e-454e-bc5e-4ec1498fde0a`

(1)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict

from aletheia_forensis.runners.correction_apply import apply_correction_plan_with_approval

REPO = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
EVIDENCE_STORE = REPO / "evidence_store"
MEDIA_ROOT = Path("/run/media/deck/20 TB/diagnosis_test")

PLAN_PATH = Path(
    "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/plans/correction_plans/blake3/"
    "blake3_089b843d43ddd7e5b1af930bf0129fa3c797c7416f76ec2fcc4dcf05f353a0a7.json"
)

# From your persisted safety bundle:
DRY_RUN_REPORT_PATH = Path(
    "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/safety_bundle/blake3/"
    "blake3_f50a73e9ab2e3b7e562e4e0f1c81235f69e8df72b31bc158611849d47385fab9.dry_run.json"
)

# From your last run:
APPROVAL_RECORD_PATH = Path(
    "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/operator_reports/"
    "blake3_69119dd7e9fe616a983a8ffc2827006e33a06f589052122dcf35c7a8d6fc6c14.approval_record.json"
)

FILE_LOCATION_INDEX_ID = "blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df"
IDX_PATH = (
    REPO
    / "evidence_store"
    / "location_index"
    / "blake3"
    / FILE_LOCATION_INDEX_ID.split(":", 1)[1][:2]
    / f"{FILE_LOCATION_INDEX_ID}.json"
)

def load_json(p: Path) -> Dict[str, Any]:
    return json.loads(p.read_text("utf-8"))

correction_plan = load_json(PLAN_PATH)
dry_run_report = load_json(DRY_RUN_REPORT_PATH)
approval_record = load_json(APPROVAL_RECORD_PATH)
file_location_index = load_json(IDX_PATH)

print("PLAN_ID:", correction_plan.get("plan_id"))
print("DRY_RUN_ID:", dry_run_report.get("artifact_id"))
print("APPROVAL_ID:", approval_record.get("artifact_id") or approval_record.get("approval_record_id"))
print("FILE_LOCATION_INDEX_ID:", file_location_index.get("file_location_index_id") or FILE_LOCATION_INDEX_ID)
print("────────────────────────────────────────────────────────")

report = apply_correction_plan_with_approval(
    correction_plan=correction_plan,
    dry_run_report=dry_run_report,
    approval_record=approval_record,
    file_location_index=file_location_index,
    media_root=MEDIA_ROOT,
    evidence_store_root=EVIDENCE_STORE,
PYint(json.dumps(report, indent=2, sort_keys=True))
PLAN_ID: blake3:089b843d43ddd7e5b1af930bf0129fa3c797c7416f76ec2fcc4dcf05f353a0a7
DRY_RUN_ID: blake3:f50a73e9ab2e3b7e562e4e0f1c81235f69e8df72b31bc158611849d47385fab9
APPROVAL_ID: blake3:69119dd7e9fe616a983a8ffc2827006e33a06f589052122dcf35c7a8d6fc6c14
FILE_LOCATION_INDEX_ID: blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df
────────────────────────────────────────────────────────
APPLY_REPORT
{
  "applied": [
    {
      "action_type": "PROPOSE_MOVE",
      "from_abs": "/run/media/deck/20 TB/diagnosis_test/10,000 BC_2008_PG-13/10,000 BC_2008_PG-13.mp4",
      "item_id": "blake3:adc95e440526780062702ce47b9c7e15c0d1a5113fa7852a0f622cd100313c76",
      "target_file_id": "blake3:66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619",
      "to_abs": "/run/media/deck/20 TB/diagnosis_test/__aletheia_quarantine__/redundant/66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619/10,000 BC_2008_PG-13.mp4"
    }
  ],
  "approval_record_id": "blake3:69119dd7e9fe616a983a8ffc2827006e33a06f589052122dcf35c7a8d6fc6c14",
  "blockers": [],
  "created_utc": "2026-02-12T01:35:50Z",
  "errors": [],
  "plan_hash": "blake3:089b843d43ddd7e5b1af930bf0129fa3c797c7416f76ec2fcc4dcf05f353a0a7",
  "plan_id": "blake3:089b843d43ddd7e5b1af930bf0129fa3c797c7416f76ec2fcc4dcf05f353a0a7",
  "report_id": "blake3:af4b39d5b3c2a99b95bf588cf2997912c0a033ce64908fa8de93983c58fd0f2f",
  "report_type": "CorrectionApply",
  "schema_version": "OperatorCorrectionApplyReport:1",
  "skipped": [
    {
      "action_type": "MARK_REDUNDANT",
      "item_id": "blake3:95e419d8842e136dc67042eb7f96bc834eb75fc138f7fdd3ff6c25e5e8b6d0dd",
      "reason": "non-executable action_type (dry-run only in this executor)",
      "target_file_id": "blake3:66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619"
    }
  ],
  "status": "APPLIED",
  "stop_state": "RESOLVED"
}
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `c319be9d-2296-4ccf-8124-613f18b530a2`

(deck@steamdeck aletheia-forensis)$ cd "/run/media/deck/20 TB/diagnosis_test" && \
echo "SOURCE exists?" && \
test -f "10,000 BC_2008_PG-13/10,000 BC_2008_PG-13.mp4" && echo "YES (unexpected)" || echo "NO (expected)" && \
echo "DEST exists?" && \
test -f "__aletheia_quarantine__/redundant/66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619/10,000 BC_2008_PG-13.mp4" && echo "YES (expected)" || echo "NO (unexpected)" && \
echo "DEST listing:" && \
ls -lah "__aletheia_quarantine__/redundant/66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619"
SOURCE exists?
NO (expected)
DEST exists?
YES (expected)
DEST listing:
total 1.3G
drwxrwxrwx 1 deck deck 256K Feb 11 18:35  .
drwxrwxrwx 1 deck deck 256K Feb 11 18:35  ..
-rwxrwxrwx 1 deck deck 1.3G Jul  8  2015 '10,000 BC_2008_PG-13.mp4'
(deck@steamdeck diagnosis_test)$ 

---

## Source user message `1f44f99e-ce44-480b-8d49-f537d288de26`

(deck@steamdeck diagnosis_test)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.dev_diagnosis_test "/run/media/deck/20 TB/diagnosis_test"
DEV_DIAGNOSIS_TEST_OK
media_root: /run/media/deck/20 TB/diagnosis_test
policy_snapshot_id: blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1
evidence_snapshot_id: blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec
toolchain_manifest_id: toolchain_dev_diagnosis_test_v1
num_files: 5
ffprobe_available: True
ffprobe_durations (path | raw_seconds | rounded_seconds):
 - /run/media/deck/20 TB/diagnosis_test/10,000 BC (2008)/10,000 BC (2008).mp4 | 6534.998813 | 6535
 - /run/media/deck/20 TB/diagnosis_test/Adjustment Bureau, The (2011)/Adjustment Bureau, The (2011).mkv | 6345.014 | 6345
 - /run/media/deck/20 TB/diagnosis_test/Adjustment_Bureau_The_2011_PG-13/Adjustment_Bureau_The_2011_PG-13.mkv | 6352.006 | 6352
 - /run/media/deck/20 TB/diagnosis_test/BONES_S1_D1_B_Title1(main).mkv | 2656.318 | 2656
 - /run/media/deck/20 TB/diagnosis_test/__aletheia_quarantine__/redundant/66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619/10,000 BC_2008_PG-13.mp4 | 6534.998813 | 6535
episodic_candidates (evidence_object_id | reason | path):
 - blake3:148b7f726bac86ca725581a6a3bf8209c1d5d0640a9c5769a3124f6109498b0c | duration_weak_window:2656.318s | /run/media/deck/20 TB/diagnosis_test/BONES_S1_D1_B_Title1(main).mkv
 - blake3:2614dc6199397e98bac6f348225bc9b49b5f608eacd6d2522fd3a560b9c74b2f | duration_cluster:n=3,rel_tol=0.050,min=6345.014,max=6534.999 | /run/media/deck/20 TB/diagnosis_test/__aletheia_quarantine__/redundant/66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619/10,000 BC_2008_PG-13.mp4
 - blake3:271a89c2e0006348209ffdc403a197524bb46688327612a1a92cf3e9f0ce6a18 | duration_cluster:n=3,rel_tol=0.050,min=6345.014,max=6534.999 | /run/media/deck/20 TB/diagnosis_test/Adjustment_Bureau_The_2011_PG-13/Adjustment_Bureau_The_2011_PG-13.mkv
 - blake3:cad38cda65cabe99d19cf924452bf200f7f92f7fea9cc194ff8a05ae168a54e3 | duration_cluster:n=3,rel_tol=0.050,min=6345.014,max=6534.999 | /run/media/deck/20 TB/diagnosis_test/Adjustment Bureau, The (2011)/Adjustment Bureau, The (2011).mkv
doctor_report_id: dr_af6bbe55de349e464bf66f362fac6326573ad8d5a4e8030e33dc81799c1e863c
doctor_report_path: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/operator_reports/dr_af6bbe55de349e464bf66f362fac6326573ad8d5a4e8030e33dc81799c1e863c.json
doctor_findings: 3
doctor_findings_verified: DUPLICATE_CONTENT,POSSIBLE_EPISODIC_CONTENT,POSSIBLE_SAME_RUNTIME
(deck@steamdeck aletheia-forensis)$ 
