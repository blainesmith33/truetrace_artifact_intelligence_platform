# Nonempty correction plan and Safety bundle evidence

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9m. AI Operator _ Library Doctor_698cfce0-8c84-8328-95cb-e16bf456d6d3.raw.json` (blob `6b47200408467c4fa77fca74ccef178996933ba3`); Markdown blob `64f7352064463f520dfd0e940fa9d6e990cf75a5`. Historical evidence only, not new authorization or runtime certification.

## Source user message `61c653f1-a96d-4e3f-9038-4c307c62812b`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1 \
  --evidence-snapshot-id blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec \
  --toolchain-manifest-id blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6 \
  --file-location-index-id blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df
{
  "schema_version": "CorrectionPlanSchema:1",
  "policy_snapshot_id": "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1",
  "evidence_snapshot_ids": [
    "blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec"
  ],
  "toolchain_manifest_id": "blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6",
  "created_timestamp_utc": "2026-02-11T22:33:50Z",
  "dry_run_only": true,
  "requires_subsystem5_approval": true,
  "reversibility_statement": "DRY_RUN_ONLY_DUPLICATE_CLUSTER_RESOLUTION",
  "plan_items": [
    {
      "action_type": "MARK_REDUNDANT",
      "target_file_id": "blake3:66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619",
      "justification": {
        "duplicate_object_ids": [],
        "mislabel_object_ids": [],
        "evidence_ids": [
          "blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec"
        ]
      },
      "preconditions": [],
      "reversal_recipe": "REVERSE_BY_RESTORING_PREVIOUS_PATH_AND_NAME",
      "collision_check": {
        "performed": false,
        "collision_detected": false,
        "details": "NOT_PERFORMED_DRY_RUN_ONLY"
      },
      "item_id": "blake3:95e419d8842e136dc67042eb7f96bc834eb75fc138f7fdd3ff6c25e5e8b6d0dd"
    }
  ],
  "stop_state": "RESOLVED",
  "plan_hash": "blake3:e7c60c90346615a716bc99e760927c250273c5aaac70861050b55694ab9a6340",
  "plan_id": "blake3:e7c60c90346615a716bc99e760927c250273c5aaac70861050b55694ab9a6340"
}
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `945470c9-5570-4027-8762-536b16dc39da`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
rg -n "from_correction_plan|safety_bundle|ApprovalRequest|SafetyPlan|build_approval_request|DryRunReport" \
  src/aletheia_forensis/safety src/aletheia_forensis/runners | head -n 120
src/aletheia_forensis/runners/correction_dry_run.py:8:from aletheia_forensis.safety.from_correction_plan import build_dry_run_report
src/aletheia_forensis/runners/correction_dry_run.py:12:def build_safety_dry_run_report_from_correction_plan(
src/aletheia_forensis/safety/scope_lock.py:35:    - DryRunReport.would_happen
src/aletheia_forensis/safety/scope_lock.py:36:    - DryRunReport.cannot_happen
src/aletheia_forensis/safety/scope_lock.py:55:    - DryRunReport.would_not_happen (normalized)
src/aletheia_forensis/safety/schemas.py:9:SAFETY_APPROVAL_REQUEST_SV = "SafetyApprovalRequestSchema:1"
src/aletheia_forensis/safety/schemas.py:11:SAFETY_PLAN_SV = "SafetyPlanSchema:1"
src/aletheia_forensis/safety/schemas.py:14:SAFETY_DRY_RUN_REPORT_SV = "SafetyDryRunReportSchema:1"
src/aletheia_forensis/safety/schemas.py:18:    SAFETY_APPROVAL_REQUEST_SV: "ApprovalRequestSchema_1.json",
src/aletheia_forensis/safety/schemas.py:23:    # NOTE: the on-disk file is named DryRunReportSchema_1.json, but its schema_version is SafetyDryRunReportSchema:1
src/aletheia_forensis/safety/schemas.py:24:    SAFETY_DRY_RUN_REPORT_SV: "DryRunReportSchema_1.json",
src/aletheia_forensis/safety/evaluator_types.py:18:    - plan (SafetyPlanSchema:1)
src/aletheia_forensis/safety/evaluator_types.py:22:    - inputs (opaque input echo for DryRunReport.inputs)
src/aletheia_forensis/safety/evaluator_types.py:30:    # Canonical, schema-validated SafetyPlan (PlanSchema_1.json)
src/aletheia_forensis/safety/evaluator.py:13:    build_approval_request,
src/aletheia_forensis/safety/evaluator.py:34:    "SafetyPlanSchema:1 contains orchestration IDs only; "
src/aletheia_forensis/safety/evaluator.py:39:    "No executable actions derived by evaluator from SafetyPlanSchema:1 (IDs-only)."
src/aletheia_forensis/safety/evaluator.py:125:    Input SafetyPlanSchema:1 contains only orchestration IDs:
src/aletheia_forensis/safety/evaluator.py:131:      - emits a DryRunReport
src/aletheia_forensis/safety/evaluator.py:180:    # 4) Build DryRunReport (schema-locked shape).
src/aletheia_forensis/safety/evaluator.py:214:    _ = build_approval_request
src/aletheia_forensis/safety/build.py:59:        "schema_version": "SafetyDryRunReportSchema:1",
src/aletheia_forensis/safety/build.py:60:        "artifact_type": "DryRunReport",
src/aletheia_forensis/safety/build.py:80:def build_approval_request(
src/aletheia_forensis/safety/build.py:103:        "schema_version": "SafetyApprovalRequestSchema:1",
src/aletheia_forensis/safety/build.py:104:        "artifact_type": "ApprovalRequest",
src/aletheia_forensis/safety/tests/test_evaluator_structural_halts.py:27:        "schema_version": "SafetyPlanSchema:1",
src/aletheia_forensis/safety/tests/test_evaluator_structural_halts.py:28:        "artifact_type": "SafetyPlan",
src/aletheia_forensis/safety/schemas/ApprovalRequestSchema_1.json:3:  "title": "SafetyApprovalRequestSchema:1",
src/aletheia_forensis/safety/schemas/ApprovalRequestSchema_1.json:19:    "schema_version": { "const": "SafetyApprovalRequestSchema:1" },
src/aletheia_forensis/safety/schemas/ApprovalRequestSchema_1.json:20:    "artifact_type": { "const": "ApprovalRequest" },
src/aletheia_forensis/safety/schemas/DryRunReportSchema_1.json:3:  "title": "SafetyDryRunReportSchema:1",
src/aletheia_forensis/safety/schemas/DryRunReportSchema_1.json:21:    "schema_version": { "const": "SafetyDryRunReportSchema:1" },
src/aletheia_forensis/safety/schemas/DryRunReportSchema_1.json:22:    "artifact_type": { "const": "DryRunReport" },
src/aletheia_forensis/safety/tests/test_evaluator_determinism.py:15:        "schema_version": "SafetyPlanSchema:1",
src/aletheia_forensis/safety/tests/test_evaluator_determinism.py:16:        "artifact_type": "SafetyPlan",
src/aletheia_forensis/safety/schemas/PlanSchema_1.json:3:  "title": "SafetyPlanSchema:1",
src/aletheia_forensis/safety/schemas/PlanSchema_1.json:15:    "schema_version": { "const": "SafetyPlanSchema:1" },
src/aletheia_forensis/safety/schemas/PlanSchema_1.json:16:    "artifact_type": { "const": "SafetyPlan" },
src/aletheia_forensis/safety/tests/test_approval_validation.py:12:        "schema_version": "SafetyApprovalRequestSchema:1",
src/aletheia_forensis/safety/tests/test_approval_validation.py:13:        "artifact_type": "ApprovalRequest",
src/aletheia_forensis/safety/tests/test_approval_validation.py:31:        "schema_version": "SafetyApprovalRequestSchema:1",
src/aletheia_forensis/safety/tests/test_approval_validation.py:32:        "artifact_type": "ApprovalRequest",
src/aletheia_forensis/safety/tests/test_scope_lock_determinism.py:3:    build_approval_request,
src/aletheia_forensis/safety/tests/test_scope_lock_determinism.py:34:    ar1 = build_approval_request(
src/aletheia_forensis/safety/tests/test_scope_lock_determinism.py:41:    ar2 = build_approval_request(
src/aletheia_forensis/safety/tests/test_scope_lock_determinism.py:74:    ar1 = build_approval_request(
src/aletheia_forensis/safety/tests/test_scope_lock_determinism.py:81:    ar2 = build_approval_request(
src/aletheia_forensis/safety/from_correction_plan.py:31:    Build SafetyDryRunReportSchema:1 from CorrectionPlanSchema:1.
src/aletheia_forensis/safety/from_correction_plan.py:52:        raise ValueError("SafetyDryRunReportSchema:1 requires exactly 1 evidence_snapshot_id")
src/aletheia_forensis/safety/from_correction_plan.py:100:        "schema_version": "SafetyDryRunReportSchema:1",
src/aletheia_forensis/safety/from_correction_plan.py:101:        "artifact_type": "DryRunReport",
src/aletheia_forensis/safety/from_correction_plan.py:117:    artifact_id = _id_from_obj("SafetyDryRunReport:v1", core_for_id)
src/aletheia_forensis/safety/from_correction_plan.py:127:def build_safety_bundle_from_correction_plan(
src/aletheia_forensis/safety/from_correction_plan.py:136:      - SafetyPlanSchema:1
src/aletheia_forensis/safety/from_correction_plan.py:137:      - SafetyDryRunReportSchema:1
src/aletheia_forensis/safety/from_correction_plan.py:138:      - SafetyApprovalRequestSchema:1
src/aletheia_forensis/safety/from_correction_plan.py:149:    # ---- SafetyPlanSchema:1 (STRICT) ----
src/aletheia_forensis/safety/from_correction_plan.py:151:        "schema_version": "SafetyPlanSchema:1",
src/aletheia_forensis/safety/from_correction_plan.py:152:        "artifact_type": "SafetyPlan",
src/aletheia_forensis/safety/from_correction_plan.py:154:            "SafetyPlan:v1",
src/aletheia_forensis/safety/from_correction_plan.py:174:    # ---- Scope lock (required by SafetyApprovalRequestSchema:1) ----
src/aletheia_forensis/safety/from_correction_plan.py:194:        "schema_version": "SafetyApprovalRequestSchema:1",
src/aletheia_forensis/safety/from_correction_plan.py:195:        "artifact_type": "ApprovalRequest",
src/aletheia_forensis/safety/from_correction_plan.py:211:    approval_core["artifact_id"] = _id_from_obj("SafetyApprovalRequest:v1", approval_for_id)
src/aletheia_forensis/safety/tests/test_validate.py:12:        "schema_version": "SafetyDryRunReportSchema:1",
src/aletheia_forensis/safety/tests/test_validate.py:13:        "artifact_type": "DryRunReport",
src/aletheia_forensis/safety/tests/test_validate.py:35:        "schema_version": "SafetyApprovalRequestSchema:1",
src/aletheia_forensis/safety/tests/test_validate.py:36:        "artifact_type": "ApprovalRequest",
src/aletheia_forensis/safety/tests/test_validate.py:86:        validate_safety_artifact({"schema_version": "SafetyDryRunReportSchema:999"})
src/aletheia_forensis/safety/tests/test_validate.py:91:        validate_safety_artifact({"artifact_type": "DryRunReport"})
src/aletheia_forensis/safety/tests/test_plan_validation.py:12:        "schema_version": "SafetyPlanSchema:1",
src/aletheia_forensis/safety/tests/test_plan_validation.py:13:        "artifact_type": "SafetyPlan",
src/aletheia_forensis/safety/tests/test_plan_validation.py:24:        "schema_version": "SafetyPlanSchema:1",
src/aletheia_forensis/safety/tests/test_plan_validation.py:25:        "artifact_type": "SafetyPlan",
src/aletheia_forensis/safety/tests/test_evaluator_happy_path.py:13:    SafetyPlanSchema:1 is IDs-only (LOCKED):
src/aletheia_forensis/safety/tests/test_evaluator_happy_path.py:17:    SafetyDryRunReportSchema:1 (LOCKED):
src/aletheia_forensis/safety/tests/test_evaluator_happy_path.py:27:        "schema_version": "SafetyPlanSchema:1",
src/aletheia_forensis/safety/tests/test_evaluator_happy_path.py:28:        "artifact_type": "SafetyPlan",
src/aletheia_forensis/safety/tests/test_evaluator_policy_rejection.py:13:        "schema_version": "SafetyPlanSchema:1",
src/aletheia_forensis/safety/tests/test_evaluator_policy_rejection.py:14:        "artifact_type": "SafetyPlan",
src/aletheia_forensis/safety/tests/test_build_min.py:3:    build_approval_request,
src/aletheia_forensis/safety/tests/test_build_min.py:32:def test_build_approval_request_min():
src/aletheia_forensis/safety/tests/test_build_min.py:49:    r = build_approval_request(
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `f7b4843a-4305-4760-b463-51d004bf6749`

Traceback (most recent call last):
  File "<stdin>", line 10, in <module>
  File "/usr/lib/python3.13/pathlib/_local.py", line 546, in read_text
    return PathBase.read_text(self, encoding, errors, newline)
           ~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.13/pathlib/_abc.py", line 632, in read_text
    with self.open(mode='r', encoding=encoding, errors=errors, newline=newline) as f:
         ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.13/pathlib/_local.py", line 537, in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: '/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/plans/correction_plans/blake3/blake3_e7c60c90346615a716bc99e760927c250273c5aaac70861050b55694ab9a6340.json'
(1)(deck@steamdeck aletheia-forensis)$ 


---

## Source user message `9bdf0508-0dfc-4dd7-8d5f-7e8e7925713e`

(1)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
rg -n --hidden --no-ignore-vcs '"plan_id": "blake3:e7c60c90346615a716bc99e760927c250273c5aaac70861050b55694ab9a6340"' \
  evidence_store/plans/correction_plans/blake3 || true
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `decd646d-5401-468d-9eea-de3e2d7e1082`

(2)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
OUT="$(PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1 \
  --evidence-snapshot-id blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec \
  --toolchain-manifest-id blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6 \
  --file-location-index-id blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df)" && \
PLAN_ID="$(printf '%s\n' "$OUT" | jq -r '.plan_id')" && \
mkdir -p evidence_store/plans/correction_plans/blake3 && \
printf '%s\n' "$OUT" > "evidence_store/plans/correction_plans/blake3/${PLAN_ID/blake3:/blake3_}.json" && \
echo "WROTE evidence_store/plans/correction_plans/blake3/${PLAN_ID/blake3:/blake3_}.json"
WROTE evidence_store/plans/correction_plans/blake3/blake3_e7c60c90346615a716bc99e760927c250273c5aaac70861050b55694ab9a6340.json
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `b7bfbda1-8eea-4c1c-b20c-519009a4831b`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
import json
from pathlib import Path

from aletheia_forensis.safety.from_correction_plan import build_safety_bundle_from_correction_plan
from aletheia_forensis.util.canonical_json import canonical_json_bytes

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
plan_path = repo_root / "evidence_store" / "plans" / "correction_plans" / "blake3" / "blake3_e7c60c90346615a716bc99e760927c250273c5aaac70861050b55694ab9a6340.json"

plan = json.loads(plan_path.read_text("utf-8"))

bundle = build_safety_bundle_from_correction_plan(
    correction_plan=plan,
    policy_snapshot_id=plan["policy_snapshot_id"],
    toolchain_manifest_id=plan["toolchain_manifest_id"],
)

out_dir = repo_root / "evidence_store" / "reports" / "safety_bundle" / "blake3"
out_dir.mkdir(parents=True, exist_ok=True)

for art in bundle:
    aid = art["artifact_id"]
    suffix = {
        "SafetyPlan": ".safety_plan.json",
        "DryRunReport": ".dry_run.json",
        "ApprovalRequest": ".approval_request.json",
    }[art["artifact_type"]]
    p = out_dir / f"{aid}{suffix}"
    p.write_bytes(canonical_json_bytes(art) + b"\n")
    print("WROTE", p)
PY
Traceback (most recent call last):
  File "<stdin>", line 12, in <module>
TypeError: build_safety_bundle_from_correction_plan() missing 1 required keyword-only argument: 'evidence_snapshot_id'
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `582a8569-708f-48ac-9b79-ecf08d1f2a2d`

(1)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
import json
from pathlib import Path

from aletheia_forensis.safety.from_correction_plan import build_safety_bundle_from_correction_plan
from aletheia_forensis.util.canonical_json import canonical_json_bytes

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
plan_path = repo_root / "evidence_store" / "plans" / "correction_plans" / "blake3" / "blake3_e7c60c90346615a716bc99e760927c250273c5aaac70861050b55694ab9a6340.json"

plan = json.loads(plan_path.read_text("utf-8"))
evidence_snapshot_id = plan["evidence_snapshot_ids"][0]

bundle = build_safety_bundle_from_correction_plan(
    correction_plan=plan,
    policy_snapshot_id=plan["policy_snapshot_id"],
    evidence_snapshot_id=evidence_snapshot_id,
    toolchain_manifest_id=plan["toolchain_manifest_id"],
)

out_dir = repo_root / "evidence_store" / "reports" / "safety_bundle" / "blake3"
out_dir.mkdir(parents=True, exist_ok=True)

for art in bundle:
    aid = art["artifact_id"]
    suffix = {
        "SafetyPlan": ".safety_plan.json",
        "DryRunReport": ".dry_run.json",
        "ApprovalRequest": ".approval_request.json",
    }[art["artifact_type"]]
    p = out_dir / f"{aid}{suffix}"
    p.write_bytes(canonical_json_bytes(art) + b"\n")
    print("WROTE", p)
PY
Traceback (most recent call last):
  File "<stdin>", line 23, in <module>
TypeError: 'SafetyBundle' object is not iterable
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `281b4b1c-e026-4a4a-b7ea-6a4af4dc65d0`

TYPE: <class 'aletheia_forensis.safety.from_correction_plan.SafetyBundle'>
DIR:
 - approval_request
 - dry_run_report
 - safety_plan
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `66a06c2a-362e-4bb1-98e9-bbb28f6917ef`

Traceback (most recent call last):
  File "<stdin>", line 30, in <module>
KeyError: 'artifact_id'
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `a6dacb12-368d-4321-906d-0f7baa6e2832`

(1)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
import json
from pathlib import Path

from aletheia_forensis.safety.from_correction_plan import build_safety_bundle_from_correction_plan

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
plan_path = repo_root / "evidence_store" / "plans" / "correction_plans" / "blake3" / "blake3_e7c60c90346615a716bc99e760927c250273c5aaac70861050b55694ab9a6340.json"

plan = json.loads(plan_path.read_text("utf-8"))
evidence_snapshot_id = plan["evidence_snapshot_ids"][0]

bundle = build_safety_bundle_from_correction_plan(
    correction_plan=plan,
    policy_snapshot_id=plan["policy_snapshot_id"],
    evidence_snapshot_id=evidence_snapshot_id,
    toolchain_manifest_id=plan["toolchain_manifest_id"],
)

def show(name, obj):
    print(name, "keys:", ", ".join(sorted(obj.keys())))
    # also print likely id fields if present
    for k in sorted(obj.keys()):
        if k.endswith("_id") or k.endswith("_hash"):
            print(" ", k, "=", obj[k])

show("safety_plan", bundle.safety_plan)
show("dry_run_report", bundle.dry_run_report)
show("approval_request", bundle.approval_request)
PY
safety_plan keys: artifact_type, evidence_snapshot_id, plan_id, policy_snapshot_id, schema_version, toolchain_manifest_id, upstream_plan_ids
  evidence_snapshot_id = blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec
  plan_id = blake3:26930bcf152fe0c2bdead0d65e724394e7599d855d8912c894aeb7b26b2dd819
  policy_snapshot_id = blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1
  toolchain_manifest_id = blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6
dry_run_report keys: approval_request_allowed, artifact_id, artifact_type, cannot_happen, created_utc, evidence_snapshot_id, explanation, inputs, policy_snapshot_id, schema_version, stop_state, toolchain_manifest_id, would_happen, would_not_happen
  artifact_id = blake3:8e8e35173706b2a48279b23c6a97a6cd59b9b19f4aaa5f44c4fda95163121e51
  evidence_snapshot_id = blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec
  policy_snapshot_id = blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1
  toolchain_manifest_id = blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6
approval_request keys: artifact_id, artifact_type, created_utc, dry_run_report_id, evidence_snapshot_id, explanation, plan_ids, policy_snapshot_id, schema_version, scope_lock, stop_state, toolchain_manifest_id
  artifact_id = blake3:e4d49df6f5a226a96472bb7696fd3c85c86605f4098050652181314f4dd0aba2
  dry_run_report_id = blake3:8e8e35173706b2a48279b23c6a97a6cd59b9b19f4aaa5f44c4fda95163121e51
  evidence_snapshot_id = blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec
  policy_snapshot_id = blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1
  toolchain_manifest_id = blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `251080f8-5b6e-42b6-ae39-4d08c8bec849`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
import json
from pathlib import Path

from aletheia_forensis.safety.from_correction_plan import build_safety_bundle_from_correction_plan
from aletheia_forensis.util.canonical_json import canonical_json_bytes

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
plan_path = repo_root / "evidence_store" / "plans" / "correction_plans" / "blake3" / "blake3_e7c60c90346615a716bc99e760927c250273c5aaac70861050b55694ab9a6340.json"

plan = json.loads(plan_path.read_text("utf-8"))
evidence_snapshot_id = plan["evidence_snapshot_ids"][0]

bundle = build_safety_bundle_from_correction_plan(
    correction_plan=plan,
    policy_snapshot_id=plan["policy_snapshot_id"],
    evidence_snapshot_id=evidence_snapshot_id,
    toolchain_manifest_id=plan["toolchain_manifest_id"],
)

out_dir = repo_root / "evidence_store" / "reports" / "safety_bundle" / "blake3"
out_dir.mkdir(parents=True, exist_ok=True)

items = [
    ("SafetyPlan", bundle.safety_plan, "plan_id", ".safety_plan.json"),
    ("DryRunReport", bundle.dry_run_report, "artifact_id", ".dry_run.json"),
    ("ApprovalRequest", bundle.approval_request, "artifact_id", ".approval_request.json"),
]

for name, obj, id_key, suffix in items:
    if id_key not in obj:
        raise KeyError(f"{name} missing {id_key}; keys={sorted(obj.keys())}")
    aid = obj[id_key]
    p = out_dir / f"{aid}{suffix}"
    p.write_bytes(canonical_json_bytes(obj) + b"\n")
    print("WROTE", p)

print("OK")
PY
WROTE /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/safety_bundle/blake3/blake3:26930bcf152fe0c2bdead0d65e724394e7599d855d8912c894aeb7b26b2dd819.safety_plan.json
WROTE /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/safety_bundle/blake3/blake3:8e8e35173706b2a48279b23c6a97a6cd59b9b19f4aaa5f44c4fda95163121e51.dry_run.json
WROTE /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/safety_bundle/blake3/blake3:b0b7b6d8f152665ca6b14e206bafa5af3bf0252c47d25f742c603151b261eb2a.approval_request.json
OK
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `7ba80a0c-9024-4750-8ddd-015954c46b91`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
import json
from pathlib import Path
from aletheia_forensis.safety.from_correction_plan import build_safety_bundle_from_correction_plan

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
plan_path = repo_root / "evidence_store" / "plans" / "correction_plans" / "blake3" / "blake3_e7c60c90346615a716bc99e760927c250273c5aaac70861050b55694ab9a6340.json"
plan = json.loads(plan_path.read_text("utf-8"))
evidence_snapshot_id = plan["evidence_snapshot_ids"][0]

def ids_once():
    b = build_safety_bundle_from_correction_plan(
        correction_plan=plan,
        policy_snapshot_id=plan["policy_snapshot_id"],
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=plan["toolchain_manifest_id"],
    )
    return {
        "safety_plan.plan_id": b.safety_plan.get("plan_id"),
        "dry_run_report.artifact_id": b.dry_run_report.get("artifact_id"),
        "approval_request.artifact_id": b.approval_request.get("artifact_id"),
        "approval_request.created_utc": b.approval_request.get("created_utc"),
        "dry_run_report.created_utc": b.dry_run_report.get("created_utc"),
    }

a = ids_once()
b = ids_once()

print("RUN_A:")
for k in sorted(a.keys()):
    print(" ", k, "=", a[k])
print("RUN_B:")
for k in sorted(b.keys()):
    print(" ", k, "=", b[k])

print("SAME_IDS:",
      a["safety_plan.plan_id"] == b["safety_plan.plan_id"]
      and a["dry_run_report.artifact_id"] == b["dry_run_report.artifact_id"]
      and a["approval_request.artifact_id"] == b["approval_request.artifact_id"])
PY
RUN_A:
  approval_request.artifact_id = blake3:239958fb992416af0a61593a47129c368e06e3170f93a02d8d764c591ac37717
  approval_request.created_utc = 2026-02-11T23:02:15Z
  dry_run_report.artifact_id = blake3:8e8e35173706b2a48279b23c6a97a6cd59b9b19f4aaa5f44c4fda95163121e51
  dry_run_report.created_utc = 2026-02-11T23:02:15Z
  safety_plan.plan_id = blake3:26930bcf152fe0c2bdead0d65e724394e7599d855d8912c894aeb7b26b2dd819
RUN_B:
  approval_request.artifact_id = blake3:239958fb992416af0a61593a47129c368e06e3170f93a02d8d764c591ac37717
  approval_request.created_utc = 2026-02-11T23:02:15Z
  dry_run_report.artifact_id = blake3:8e8e35173706b2a48279b23c6a97a6cd59b9b19f4aaa5f44c4fda95163121e51
  dry_run_report.created_utc = 2026-02-11T23:02:15Z
  safety_plan.plan_id = blake3:26930bcf152fe0c2bdead0d65e724394e7599d855d8912c894aeb7b26b2dd819
SAME_IDS: True
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `7f118ed7-ecd2-4872-837d-a022b59fd7c4`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
ls -1 evidence_store/reports/safety_bundle/blake3 | sort && \
echo "---- APPROVAL_REQUEST FILES (filename -> embedded artifact_id, created_utc) ----" && \
for f in evidence_store/reports/safety_bundle/blake3/*.approval_request.json; do
  echo "FILE: $f"
  jq -r '[.artifact_id, .created_utc, .dry_run_report_id, (.plan_ids|join(","))] | @tsv' "$f"
done
blake3_1a0397371c036d515cee68d9925920e2b90cde00d379db8c6750d9307caaef45.approval_request.json
blake3_219a7e0c46dd3c5fd31f19e37e0336511271029257c87630d4cf31b652f14d93.safety_plan.json
blake3:26930bcf152fe0c2bdead0d65e724394e7599d855d8912c894aeb7b26b2dd819.safety_plan.json
blake3:8e8e35173706b2a48279b23c6a97a6cd59b9b19f4aaa5f44c4fda95163121e51.dry_run.json
blake3_a68c5ee92e17b7dfae8f688163183c4aacdb59b7d351b2670c57221df6c1f1cc.safety_plan.json
blake3_a9f0456ba99883b2163d5d646417a2dbf0d93271441507323e088f2d0dc1999e.dry_run.json
blake3:b0b7b6d8f152665ca6b14e206bafa5af3bf0252c47d25f742c603151b261eb2a.approval_request.json
blake3_bfd55f5eb9c70464cc671bb4bec975df9cde7676ac1d66fd7b7161ed98f036ab.approval_request.json
blake3_d0a3ba60a8dc59d14cacf661f35a50d05fe66380aac906298334561648c6f434.approval_request.json
---- APPROVAL_REQUEST FILES (filename -> embedded artifact_id, created_utc) ----
FILE: evidence_store/reports/safety_bundle/blake3/blake3_1a0397371c036d515cee68d9925920e2b90cde00d379db8c6750d9307caaef45.approval_request.json
blake3:1a0397371c036d515cee68d9925920e2b90cde00d379db8c6750d9307caaef45 2026-02-11T03:17:27Z    blake3:a9f0456ba99883b2163d5d646417a2dbf0d93271441507323e088f2d0dc1999e     blake3:e7e4d926d4fa64245d66d85666be1dc06fe35556e4efcbb6297b630f3d2093c6
FILE: evidence_store/reports/safety_bundle/blake3/blake3:b0b7b6d8f152665ca6b14e206bafa5af3bf0252c47d25f742c603151b261eb2a.approval_request.json
blake3:b0b7b6d8f152665ca6b14e206bafa5af3bf0252c47d25f742c603151b261eb2a 2026-02-11T22:58:53Z    blake3:8e8e35173706b2a48279b23c6a97a6cd59b9b19f4aaa5f44c4fda95163121e51     blake3:e7c60c90346615a716bc99e760927c250273c5aaac70861050b55694ab9a6340
FILE: evidence_store/reports/safety_bundle/blake3/blake3_bfd55f5eb9c70464cc671bb4bec975df9cde7676ac1d66fd7b7161ed98f036ab.approval_request.json
blake3:bfd55f5eb9c70464cc671bb4bec975df9cde7676ac1d66fd7b7161ed98f036ab 2026-02-11T03:20:30Z    blake3:a9f0456ba99883b2163d5d646417a2dbf0d93271441507323e088f2d0dc1999e     blake3:e7e4d926d4fa64245d66d85666be1dc06fe35556e4efcbb6297b630f3d2093c6
FILE: evidence_store/reports/safety_bundle/blake3/blake3_d0a3ba60a8dc59d14cacf661f35a50d05fe66380aac906298334561648c6f434.approval_request.json
blake3:d0a3ba60a8dc59d14cacf661f35a50d05fe66380aac906298334561648c6f434 2026-02-11T02:49:33Z    blake3:66e3bea3c7864e4448c0a3691cf9e5bc33b9eef288eaec8444498991c0f39b94     blake3:ab753515e62b8292c24f4874ea10ecad908ff37795266471815ab006ca8a0d7f
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `cfef1ba2-40ff-488e-88ac-cad1ff9c24d3`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
rg -n "python -m aletheia_forensis\.runners\.|def main\(argv" src/aletheia_forensis/runners | head -n 120 && \
echo "----" && \
ls -1 src/aletheia_forensis/runners | sort
src/aletheia_forensis/runners/correction_dry_run.py:56:def main(argv: list[str] | None = None) -> int:
src/aletheia_forensis/runners/correction_dry_run.py:57:    ap = argparse.ArgumentParser(prog="python -m aletheia_forensis.runners.correction_dry_run")
src/aletheia_forensis/runners/quality_snapshot.py:130:def main(argv: list[str] | None = None) -> int:
src/aletheia_forensis/runners/quality_snapshot.py:131:    ap = argparse.ArgumentParser(prog="python -m aletheia_forensis.runners.quality_snapshot")
src/aletheia_forensis/runners/operator_reports.py:54:        prog="python -m aletheia_forensis.runners.operator_reports",
src/aletheia_forensis/runners/operator_reports.py:70:def main(argv: list[str] | None = None) -> int:
src/aletheia_forensis/runners/dupe_mislabel_snapshot.py:112:def main(argv: list[str] | None = None) -> int:
src/aletheia_forensis/runners/dupe_mislabel_snapshot.py:113:    ap = argparse.ArgumentParser(prog="python -m aletheia_forensis.runners.dupe_mislabel_snapshot")
src/aletheia_forensis/runners/correction_plan_snapshot.py:56:        prog="python -m aletheia_forensis.runners.correction_plan_snapshot",
src/aletheia_forensis/runners/correction_plan_snapshot.py:81:def main(argv: list[str] | None = None) -> int:
src/aletheia_forensis/runners/doctor_report_cli.py:14:        prog="python -m aletheia_forensis.runners.doctor_report_cli",
src/aletheia_forensis/runners/doctor_report_cli.py:50:def main(argv: list[str] | None = None) -> int:
----
correction_apply.py
correction_dry_run.py
correction_plan_snapshot.py
doctor_report_cli.py
dupe_mislabel_snapshot.py
__init__.py
operator_reports.py
__pycache__
quality_snapshot.py
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `0919228e-5d5a-44fd-90f0-adc54f82c9a4`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.correction_dry_run --help
usage: python -m aletheia_forensis.runners.correction_dry_run [-h] --repo-root REPO_ROOT --plan-id PLAN_ID

options:
  -h, --help            show this help message and exit
  --repo-root REPO_ROOT
  --plan-id PLAN_ID
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `e43712e2-b190-4d4e-98df-b084ee63d4cb`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --plan-id blake3:e7c60c90346615a716bc99e760927c250273c5aaac70861050b55694ab9a6340
/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/correction_dry_run/blake3/blake3_8e8e35173706b2a48279b23c6a97a6cd59b9b19f4aaa5f44c4fda95163121e51.json
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `1bd7bb12-5b38-4f54-b515-399d4c176f02`

e35173706b2a48279b23c6a97a6cd59b9b19f4aaa5f44c4fda95163121e51.json
artifact_id:    blake3:8e8e35173706b2a48279b23c6a97a6cd59b9b19f4aaa5f44c4fda95163121e51
schema_version: SafetyDryRunReportSchema:1
stop_state:     RESOLVED
approval_request_allowed:       false
policy_snapshot_id:     blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1
evidence_snapshot_id:   blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec
toolchain_manifest_id:  blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6
would_happen_count:     1
cannot_happen_count:    0
would_not_happen_count: 1
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `51abac6e-5e9f-421e-84be-69bb2152e924`

(deck@steamdeck aletheia-forensis)$ jq -r '
  "explanation:\n" + (.explanation // "MISSING") + "\n",
  "---- WOULD_HAPPEN ----",
  (.would_happen[] | @json),
  "---- WOULD_NOT_HAPPEN ----",
  (.would_not_happen[] | @json),
  "---- CANNOT_HAPPEN ----",
  (.cannot_happen[] | @json)
' /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/correction_dry_run/blake3/blake3_8e8e35173706b2a48279b23c6a97a6cd59b9b19f4aaa5f44c4fda95163121e51.json
explanation:
Safety dry-run report derived from correction plan (no execution performed).

---- WOULD_HAPPEN ----
{"action":"MARK_REDUNDANT","notes":"DRY_RUN_ONLY","reversible":true,"target_ids":["blake3:66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619"]}
---- WOULD_NOT_HAPPEN ----
"NO_FILES_MODIFIED_DRY_RUN_ONLY"
---- CANNOT_HAPPEN ----
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `1bf2e701-42b9-4656-a85f-deb9c393efe0`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.correction_plan_snapshot --help
usage: python -m aletheia_forensis.runners.correction_plan_snapshot [-h] {persist,load} ...

Persist/load CorrectionPlan snapshots in evidence_store.

positional arguments:
  {persist,load}
    persist       Persist a CorrectionPlan JSON into evidence_store
    load          Load a CorrectionPlan JSON from evidence_store by plan_id

options:
  -h, --help      show this help message and exit
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `e8b8efb1-1b54-498f-b169-a7bf353c9e29`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
rg -n "approval_request_allowed|dry_run_only" \
  src/aletheia_forensis/safety/from_correction_plan.py \
  src/aletheia_forensis/safety/evaluator.py \
  src/aletheia_forensis/runners/correction_dry_run.py
src/aletheia_forensis/safety/from_correction_plan.py
95:    dry_run_only = bool(correction_plan.get("dry_run_only") is True)
97:    approval_request_allowed = bool(requires_subsystem5_approval and (not dry_run_only))
113:        "approval_request_allowed": approval_request_allowed,

src/aletheia_forensis/safety/evaluator.py
206:        approval_request_allowed=False,
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `5fb0c527-5462-4e07-adaa-de57391c5384`

what all is left. this feels endless?

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PLAN_IN="evidence_store/plans/correction_plans/blake3/blake3_e7c60c90346615a716bc99e760927c250273c5aaac70861050b55694ab9a6340.json" && \
PLAN_TMP="/tmp/correction_plan_nondry.json" && \
jq '.dry_run_only=false' "$PLAN_IN" > "$PLAN_TMP" && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.correction_plan_snapshot persist \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --plan-json "$PLAN_TMP"
usage: python -m aletheia_forensis.runners.correction_plan_snapshot persist [-h]
                                                                            --evidence-store-root EVIDENCE_STORE_ROOT
                                                                            --plan-json PLAN_JSON
python -m aletheia_forensis.runners.correction_plan_snapshot persist: error: the following arguments are required: --evidence-store-root
(2)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `c287988f-2905-4e73-9bc5-0b592467e94e`

(2)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PLAN_IN="evidence_store/plans/correction_plans/blake3/blake3_e7c60c90346615a716bc99e760927c250273c5aaac70861050b55694ab9a6340.json" && \
PLAN_TMP="/tmp/correction_plan_nondry.json" && \
jq '.dry_run_only=false' "$PLAN_IN" > "$PLAN_TMP" && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.correction_plan_snapshot persist \
  --evidence-store-root /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store \
  --plan-json "$PLAN_TMP"
ERROR: dry_run_only: True was expected
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `2958c631-1ec4-488c-9c8e-a79fec0a3e49`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
rg -n "dry_run_only" src/aletheia_forensis/dupe_mislabel schemas src/aletheia_forensis/dupe_mislabel/schemas src/aletheia_forensis/dupe_mislabel/correction_plan.py 2>/dev/null || true
src/aletheia_forensis/dupe_mislabel/correction_plan.py
64:    dry_run_only: bool = True,
69:    - dry_run_only MUST be true (hard-fail if false)
75:    if dry_run_only is not True:
76:        raise CorrectionPlanError("Violation: dry_run_only must be true")
137:        "dry_run_only": True,

src/aletheia_forensis/dupe_mislabel/correction_plan.py
64:    dry_run_only: bool = True,
69:    - dry_run_only MUST be true (hard-fail if false)
75:    if dry_run_only is not True:
76:        raise CorrectionPlanError("Violation: dry_run_only must be true")
137:        "dry_run_only": True,

src/aletheia_forensis/dupe_mislabel/schemas/correction_plan.schema.json
15:    "dry_run_only",
53:    "dry_run_only": {

src/aletheia_forensis/dupe_mislabel/schemas/correction_plan.schema.json
15:    "dry_run_only",
53:    "dry_run_only": {
(deck@steamdeck aletheia-forensis)$ 
