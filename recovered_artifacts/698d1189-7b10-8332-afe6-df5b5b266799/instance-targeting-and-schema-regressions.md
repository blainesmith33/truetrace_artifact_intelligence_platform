# Instance-targeting plans and schema compatibility evidence

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9n. AI Operator _ Library Doctor_698d1189-7b10-8332-afe6-df5b5b266799.raw.json` (blob `205ee3012c2e1fd38796c9075be111d60757ceda`); Markdown blob `fc0f6b0612edbd0999c7b2241ef7e1625aebb8f6`. Historical evidence only, not new authorization or runtime certification.

## Source user message `9064a3d2-fddf-41ac-b07b-e2ead486bbbb`

PY      print(" -", it.get("proposed_path")) values:")─────────")ction_type") == "MARK_REDUNDANT"]diagnosis_test out
could not extract policy_snapshot_id/evidence_snapshot_id from latest dev_diagnosis_test log
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `9313ac80-0351-4c2d-839e-0b82b81b4800`

(1)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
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
 - /run/media/deck/20 TB/diagnosis_test/10,000 BC_2008_PG-13/10,000 BC_2008_PG-13.mp4 | 6534.998813 | 6535
 - /run/media/deck/20 TB/diagnosis_test/Adjustment Bureau, The (2011)/Adjustment Bureau, The (2011).mkv | 6345.014 | 6345
 - /run/media/deck/20 TB/diagnosis_test/Adjustment_Bureau_The_2011_PG-13/Adjustment_Bureau_The_2011_PG-13.mkv | 6352.006 | 6352
 - /run/media/deck/20 TB/diagnosis_test/BONES_S1_D1_B_Title1(main).mkv | 2656.318 | 2656
episodic_candidates (evidence_object_id | reason | path):
 - blake3:148b7f726bac86ca725581a6a3bf8209c1d5d0640a9c5769a3124f6109498b0c | duration_weak_window:2656.318s | /run/media/deck/20 TB/diagnosis_test/BONES_S1_D1_B_Title1(main).mkv
 - blake3:2614dc6199397e98bac6f348225bc9b49b5f608eacd6d2522fd3a560b9c74b2f | duration_cluster:n=3,rel_tol=0.050,min=6345.014,max=6534.999 | /run/media/deck/20 TB/diagnosis_test/10,000 BC_2008_PG-13/10,000 BC_2008_PG-13.mp4
 - blake3:271a89c2e0006348209ffdc403a197524bb46688327612a1a92cf3e9f0ce6a18 | duration_cluster:n=3,rel_tol=0.050,min=6345.014,max=6534.999 | /run/media/deck/20 TB/diagnosis_test/Adjustment_Bureau_The_2011_PG-13/Adjustment_Bureau_The_2011_PG-13.mkv
 - blake3:cad38cda65cabe99d19cf924452bf200f7f92f7fea9cc194ff8a05ae168a54e3 | duration_cluster:n=3,rel_tol=0.050,min=6345.014,max=6534.999 | /run/media/deck/20 TB/diagnosis_test/Adjustment Bureau, The (2011)/Adjustment Bureau, The (2011).mkv
doctor_report_id: dr_af6bbe55de349e464bf66f362fac6326573ad8d5a4e8030e33dc81799c1e863c
doctor_report_path: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/operator_reports/dr_af6bbe55de349e464bf66f362fac6326573ad8d5a4e8030e33dc81799c1e863c.json
doctor_findings: 3
doctor_findings_verified: DUPLICATE_CONTENT,POSSIBLE_EPISODIC_CONTENT,POSSIBLE_SAME_RUNTIME
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `54b6ef23-7072-4d37-ae70-ff2037bb0918`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path

REPO = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
EVIDENCE_STORE = REPO / "evidence_store"

POLICY_ID = "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1"
EVIDENCE_ID = "blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec"
TOOLCHAIN_ID = "toolchain_dev_diagnosis_test_v1"

def latest_file_location_index_id() -> str:
    root = EVIDENCE_STORE / "location_index" / "blake3"
    if not root.exists():
        return ""
    paths = sorted(root.rglob("blake3:*.json"), key=lambda p: p.stat().st_mtime, reverse=True)
    if not paths:
        return ""
    return paths[0].stem  # drop .json

fli = latest_file_location_index_id()

cmd = [
    str(REPO / ".venv" / "bin" / "python"),
    "-m",
    "aletheia_forensis.runners.dupe_mislabel_snapshot",
    "--repo-root", str(REPO),
    "--policy-snapshot-id", POLICY_ID,
    "--evidence-snapshot-id", EVIDENCE_ID,
    "--toolchain-manifest-id", TOOLCHAIN_ID,
]
if fli:
    cmd += ["--file-location-index-id", fli]

print("DUPE_MISLABEL_SNAPSHOT_CMD")
print(" ".join(cmd))
print("file_location_index_id:", fli or "NONE")
print("────────────────────────────────────────────────────────")

import subprocess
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
print("plan_id:", plan.get("plan_id"))
print("plan_items:", len(items))
print("PROPOSE_MOVE:", len(moves))
print("MARK_REDUNDANT:", len(marks))
if moves:
    print("sample PROPOSE_MOVE proposed_path:")
    for it in moves[:10]:
PY      print(" -", it.get("proposed_path"))
DUPE_MISLABEL_SNAPSHOT_CMD
/home/deck/ai-computer-diagnostician/aletheia-forensis/.venv/bin/python -m aletheia_forensis.runners.dupe_mislabel_snapshot --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis --policy-snapshot-id blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1 --evidence-snapshot-id blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec --toolchain-manifest-id toolchain_dev_diagnosis_test_v1 --file-location-index-id blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df
file_location_index_id: blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df
────────────────────────────────────────────────────────
Traceback (most recent call last):
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/schema/validate.py", line 98, in validate_schema_strict
    jsonschema.validate(instance=obj, schema=schema)
    ~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/.venv/lib/python3.13/site-packages/jsonschema/validators.py", line 1332, in validate
    raise error
jsonschema.exceptions.ValidationError: 'toolchain_dev_diagnosis_test_v1' does not match '^blake3:[0-9a-f]{64}$'

Failed validating 'pattern' in schema['properties']['toolchain_manifest_id']:
    {'type': 'string', 'pattern': '^blake3:[0-9a-f]{64}$'}

On instance['toolchain_manifest_id']:
    'toolchain_dev_diagnosis_test_v1'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "<frozen runpy>", line 198, in _run_module_as_main
  File "<frozen runpy>", line 88, in _run_code
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/dupe_mislabel_snapshot.py", line 361, in <module>
    raise SystemExit(main())
                     ~~~~^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/dupe_mislabel_snapshot.py", line 247, in main
    build_duplicate_object(
    ~~~~~~~~~~~~~~~~~~~~~~^
        policy_snapshot_id=args.policy_snapshot_id,
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    ...<10 lines>...
        evidence_ids=[args.evidence_snapshot_id],
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/duplicate_object.py", line 301, in build_duplicate_object
    validate_schema_strict("duplicate_object", obj)
    ~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/schema/validate.py", line 100, in validate_schema_strict
    raise SchemaError(str(e)) from e
aletheia_forensis.schema.validate.SchemaError: 'toolchain_dev_diagnosis_test_v1' does not match '^blake3:[0-9a-f]{64}$'

Failed validating 'pattern' in schema['properties']['toolchain_manifest_id']:
    {'type': 'string', 'pattern': '^blake3:[0-9a-f]{64}$'}

On instance['toolchain_manifest_id']:
    'toolchain_dev_diagnosis_test_v1'

(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `c7587589-b3fa-49cf-bc01-f51364f2ab32`

TOOLCHAIN_MANIFEST_FOUND
path: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3/blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6.json
toolchain_manifest_id: blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `a5cbe982-0ed0-4f40-a937-fbec643d2a7d`

DUPE_MISLABEL_SNAPSHOT_CMD
/home/deck/ai-computer-diagnostician/aletheia-forensis/.venv/bin/python -m aletheia_forensis.runners.dupe_mislabel_snapshot --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis --policy-snapshot-id blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1 --evidence-snapshot-id blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec --toolchain-manifest-id blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6 --file-location-index-id blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df
────────────────────────────────────────────────────────
{
  "schema_version": "CorrectionPlanSchema:1",
  "policy_snapshot_id": "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1",
  "evidence_snapshot_ids": [
    "blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec"
  ],
  "toolchain_manifest_id": "blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6",
  "created_timestamp_utc": "2026-02-12T00:28:35Z",
  "dry_run_only": true,
  "requires_subsystem5_approval": true,
  "reversibility_statement": "DRY_RUN_ONLY_DUPLICATE_CLUSTER_RESOLUTION; cluster redundants => PROPOSE_MOVE to quarantine; instance-level redundants remain informational (MARK_REDUNDANT)",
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
  "plan_hash": "blake3:381a3b68042a8f94b0af09169e6f2256bc4ad029f70c6f21a2f885f03026c7ce",
  "plan_id": "blake3:381a3b68042a8f94b0af09169e6f2256bc4ad029f70c6f21a2f885f03026c7ce"
}
────────────────────────────────────────────────────────
plan_id: blake3:381a3b68042a8f94b0af09169e6f2256bc4ad029f70c6f21a2f885f03026c7ce
plan_items: 1
PROPOSE_MOVE: 0
MARK_REDUNDANT: 1
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `5c91d4cd-bff1-444a-8477-bad219807139`

    cmd = [
        str(REPO / ".venv" / "bin" / "python"),
        "-m",
        "aletheia_forensis.runners.dupe_mislabel_snapshot",
        "--repo-root", str(REPO),
PYint("DONE: plan + safety bundle persisted")lename(aid)}.{suffix}".json"),VE:", len(moves))VE"]"]
STEP: build CorrectionPlan (snapshot runner)
plan_id: blake3:381a3b68042a8f94b0af09169e6f2256bc4ad029f70c6f21a2f885f03026c7ce
plan_items: 1 MARK_REDUNDANT: 1 PROPOSE_MOVE: 0
STEP: persist CorrectionPlan immutably (exact bytes)
plan_path: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/plans/correction_plans/blake3/38/blake3_381a3b68042a8f94b0af09169e6f2256bc4ad029f70c6f21a2f885f03026c7ce.json
STEP: build Safety bundle from CorrectionPlan
safety_plan_id: blake3:c1b6bc1fbc722a94e8367a97c5a91c824a5d03e4f7cad6b0e7c7ed468cc218e4
safety_plan_path: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/safety_bundle/blake3/blake3_c1b6bc1fbc722a94e8367a97c5a91c824a5d03e4f7cad6b0e7c7ed468cc218e4.safety_plan.json
dry_run_report_id: blake3:4bb0631fe8d08409bdabf1f7fd202d19501b18c23006fbdf03444c63711044ae
dry_run_report_path: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/safety_bundle/blake3/blake3_4bb0631fe8d08409bdabf1f7fd202d19501b18c23006fbdf03444c63711044ae.dry_run.json
approval_request_id: blake3:5ae1f1aeff5ec4903de9ef4539f5282072118672888c60047b9c8793054caddf
approval_request_path: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/safety_bundle/blake3/blake3_5ae1f1aeff5ec4903de9ef4539f5282072118672888c60047b9c8793054caddf.approval_request.json
DONE: plan + safety bundle persisted
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `2811862f-9ec5-4686-9927-56a708000953`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations
import json
from pathlib import Path

REPO = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")

PLAN_PATH = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/plans/correction_plans/blake3/38/blake3_381a3b68042a8f94b0af09169e6f2256bc4ad029f70c6f21a2f885f03026c7ce.json")
FILE_LOCATION_INDEX_ID = "blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df"

plan = json.loads(PLAN_PATH.read_text("utf-8"))
items = plan.get("plan_items") or []
targets = sorted({it.get("target_file_id") for it in items if isinstance(it, dict) and isinstance(it.get("target_file_id"), str)})

if not targets:
    raise SystemExit("No target_file_id found in plan_items")

shard = FILE_LOCATION_INDEX_ID.split(":", 1)[1][:2]
idx_path = REPO / "evidence_store" / "location_index" / "blake3" / shard / f"{FILE_LOCATION_INDEX_ID}.json"
idx = json.loads(idx_path.read_text("utf-8"))

entries = idx.get("entries") or []
m = {}
for e in entries:
    if not isinstance(e, dict):
        continue
    fid = e.get("file_id")
    rels = e.get("relative_paths")
    if isinstance(fid, str) and isinstance(rels, list):
        m[fid] = [x for x in rels if isinstance(x, str) and x]

print("PLAN_PATH:", PLAN_PATH)
print("FILE_LOCATION_INDEX_PATH:", idx_path)
print("targets:", targets)
print("────────────────────────────────────────────────────────")

for fid in targets:
    rels = sorted(m.get(fid, []))
    print("file_id:", fid)
    print("path_count:", len(rels))
    for r in rels:
        print(" -", r)
    print("────────────────────────────────────────────────────────")
PY
PLAN_PATH: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/plans/correction_plans/blake3/38/blake3_381a3b68042a8f94b0af09169e6f2256bc4ad029f70c6f21a2f885f03026c7ce.json
FILE_LOCATION_INDEX_PATH: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/location_index/blake3/85/blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df.json
targets: ['blake3:66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619']
────────────────────────────────────────────────────────
file_id: blake3:66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619
path_count: 2
 - 10,000 BC (2008)/10,000 BC (2008).mp4
 - 10,000 BC_2008_PG-13/10,000 BC_2008_PG-13.mp4
────────────────────────────────────────────────────────
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `a387821f-2812-429b-a716-cd5f9ea4d69b`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m pytest -q
............................................................................................................ [ 86%]
.................                                                                                            [100%]
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `5e934a98-e02f-4fbe-888d-3191de1d1686`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json, subprocess
from pathlib import Path

REPO = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")

POLICY_ID = "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1"
EVIDENCE_ID = "blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec"
TOOLCHAIN_ID = "blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6"
FILE_LOCATION_INDEX_ID = "blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df"

cmd = [
    str(REPO / ".venv" / "bin" / "python"),
    "-m", "aletheia_forensis.runners.dupe_mislabel_snapshot",
    "--repo-root", str(REPO),
    "--policy-snapshot-id", POLICY_ID,
    "--evidence-snapshot-id", EVIDENCE_ID,
    "--toolchain-manifest-id", TOOLCHAIN_ID,
    "--file-location-index-id", FILE_LOCATION_INDEX_ID,
]

print("DUPE_MISLABEL_SNAPSHOT_CMD")
print(" ".join(cmd))
print("────────────────────────────────────────────────────────")

p = subprocess.run(cmd, text=True, capture_output=True)
if p.returncode != 0:
    print(p.stderr)
    raise SystemExit(p.returncode)

plan = json.loads(p.stdout)
items = plan.get("plan_items") or []
moves = [it for it in items if isinstance(it, dict) and it.get("action_type") == "PROPOSE_MOVE"]

print("schema_version:", plan.get("schema_version"))
print("plan_id:", plan.get("plan_id"))
print("plan_items:", len(items))
print("PROPOSE_MOVE:", len(moves))
print("────────────────────────────────────────────────────────")

for it in moves:
    print("item_id:", it.get("item_id"))
    print("target_file_id:", it.get("target_file_id"))
    print("source_relative_path:", it.get("source_relative_path"))
    print("proposed_path:", it.get("proposed_path"))
    print("proposed_name:", it.get("proposed_name"))
    print("────────────────────────────────────────────────────────")

print(json.dumps(plan, indent=2))
PY
DUPE_MISLABEL_SNAPSHOT_CMD
/home/deck/ai-computer-diagnostician/aletheia-forensis/.venv/bin/python -m aletheia_forensis.runners.dupe_mislabel_snapshot --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis --policy-snapshot-id blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1 --evidence-snapshot-id blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec --toolchain-manifest-id blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6 --file-location-index-id blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df
────────────────────────────────────────────────────────
Traceback (most recent call last):
  File "<frozen runpy>", line 198, in _run_module_as_main
  File "<frozen runpy>", line 88, in _run_code
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/dupe_mislabel_snapshot.py", line 353, in <module>
    raise SystemExit(main())
                     ~~~~^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/dupe_mislabel_snapshot.py", line 335, in main
    plan = build_correction_plan(
        policy_snapshot_id=args.policy_snapshot_id,
    ...<9 lines>...
        ),
    )
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/correction_plan.py", line 170, in build_correction_plan
    validate_artifact(obj)
    ~~~~~~~~~~~~~~~~~^^^^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/validate.py", line 61, in validate_artifact
    loaded = _load_schema(schema_version)
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/validate.py", line 36, in _load_schema
    raise SchemaVersionError(f"Unsupported schema_version: {schema_version}")
aletheia_forensis.dupe_mislabel.validate.SchemaVersionError: Unsupported schema_version: CorrectionPlanSchema:2

(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `4889d2de-9b2b-411a-acf1-445c3ea5273c`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1 \
  --evidence-snapshot-id blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec \
  --toolchain-manifest-id blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6 \
  --file-location-index-id blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df
Traceback (most recent call last):
  File "<frozen runpy>", line 198, in _run_module_as_main
  File "<frozen runpy>", line 88, in _run_code
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/dupe_mislabel_snapshot.py", line 353, in <module>
    raise SystemExit(main())
                     ~~~~^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/dupe_mislabel_snapshot.py", line 335, in main
    plan = build_correction_plan(
        policy_snapshot_id=args.policy_snapshot_id,
    ...<9 lines>...
        ),
    )
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/correction_plan.py", line 170, in build_correction_plan
    validate_artifact(obj)
    ~~~~~~~~~~~~~~~~~^^^^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/validate.py", line 61, in validate_artifact
    loaded = _load_schema(schema_version)
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/validate.py", line 36, in _load_schema
    raise SchemaVersionError(f"Unsupported schema_version: {schema_version}")
aletheia_forensis.dupe_mislabel.validate.SchemaVersionError: Unsupported schema_version: CorrectionPlanSchema:2
(1)(deck@steamdeck aletheia-forensis)$ 


---

## Source user message `c495e62a-f1be-4278-be80-3540f8c6ac5f`

(deck@steamdeck aletheia-forensis)$ python3 - <<'PY'
from pathlib import Path
p = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/validate.py")
s = p.read_text("utf-8")
print("HAS_V2 =", ("CorrectionPlanSchema:2" in s))
PY
HAS_V2 = True
(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1 \
  --evidence-snapshot-id blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec \
  --toolchain-manifest-id blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6 \
  --file-location-index-id blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df
Traceback (most recent call last):
  File "<frozen runpy>", line 198, in _run_module_as_main
  File "<frozen runpy>", line 88, in _run_code
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/dupe_mislabel_snapshot.py", line 353, in <module>
    raise SystemExit(main())
                     ~~~~^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/dupe_mislabel_snapshot.py", line 288, in main
    clusters = build_duplicate_clusters(
        policy_snapshot_id=args.policy_snapshot_id,
    ...<3 lines>...
        policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
    )
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py", line 165, in build_duplicate_clusters
    _maybe_validate_duplicate_object_edge(obj)
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py", line 66, in _maybe_validate_duplicate_object_edge
    validate_artifact(obj)
    ~~~~~~~~~~~~~~~~~^^^^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/validate.py", line 48, in validate_artifact
    schema = _load_schema(schema_version)
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/validate.py", line 31, in _load_schema
    raise SchemaVersionError(f"Unsupported schema_version: {schema_version}")
aletheia_forensis.dupe_mislabel.validate.SchemaVersionError: Unsupported schema_version: DuplicateObjectSchema:1
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `c14fb5c8-5e70-49da-9122-9cb5b4b98e9a`

(1)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1 \
  --evidence-snapshot-id blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec \
  --toolchain-manifest-id blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6 \
  --file-location-index-id blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df
{
  "schema_version": "CorrectionPlanSchema:2",
  "policy_snapshot_id": "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1",
  "evidence_snapshot_ids": [
    "blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec"
  ],
  "toolchain_manifest_id": "blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6",
  "created_timestamp_utc": "2026-02-12T00:55:10Z",
  "dry_run_only": true,
  "requires_subsystem5_approval": true,
  "reversibility_statement": "DRY_RUN_ONLY_DUPLICATE_CLUSTER_RESOLUTION; instance-level redundants => PROPOSE_MOVE to __aletheia_quarantine__/redundant/<file_id>/ with source_relative_path for safe instance targeting",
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
    },
    {
      "action_type": "PROPOSE_MOVE",
      "target_file_id": "blake3:66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619",
      "justification": {
        "duplicate_object_ids": [],
        "mislabel_object_ids": [],
        "evidence_ids": [
          "blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec"
        ]
      },
      "preconditions": [
        "EXECUTOR_REQUIRES_FILE_LOCATION_INDEX_ID",
        "MOVE_IS_REVERSIBLE_BY_RESTORING_PREVIOUS_REL_PATH"
      ],
      "reversal_recipe": "REVERSE_BY_RESTORING_PREVIOUS_PATH_AND_NAME",
      "collision_check": {
        "performed": false,
        "collision_detected": false,
        "details": "NOT_PERFORMED_DRY_RUN_ONLY"
      },
      "source_relative_path": "10,000 BC_2008_PG-13/10,000 BC_2008_PG-13.mp4",
      "proposed_path": "__aletheia_quarantine__/redundant/blake3:66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619",
      "item_id": "blake3:b33d9d3cf3d73ab2bd2dc0d9257a9dcd8162b41fc6d71b9abc83ec8bb2f3bb55"
    }
  ],
  "stop_state": "RESOLVED",
  "plan_hash": "blake3:1ccd270b755401b6b44fadc9b659762e9caa96cb1dd9845c8ec96f672c723e6c",
  "plan_id": "blake3:1ccd270b755401b6b44fadc9b659762e9caa96cb1dd9845c8ec96f672c723e6c"
}
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `d97c1ba6-c7f5-4295-a4b3-be2011e6ce8c`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m pytest -q

====================================================== ERRORS ======================================================
________________ ERROR collecting src/aletheia_forensis/tests/test_dupe_mislabel_validate_strict.py ________________
ImportError while importing test module '/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/tests/test_dupe_mislabel_validate_strict.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/usr/lib/python3.13/importlib/__init__.py:88: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src/aletheia_forensis/tests/test_dupe_mislabel_validate_strict.py:1: in <module>
    from aletheia_forensis.dupe_mislabel.validate import (
E   ImportError: cannot import name 'SchemaValidationError' from 'aletheia_forensis.dupe_mislabel.validate' (/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/validate.py)
============================================= short test summary info ==============================================
ERROR src/aletheia_forensis/tests/test_dupe_mislabel_validate_strict.py
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
(2)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `75a30310-67aa-4895-9f05-84748e7e522d`

(2)(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src ./.venv/bin/python -m pytest -q
FFF............FFF.............F............................................................................ [ 86%]
.........F.......                                                                                            [100%]
===================================================== FAILURES =====================================================
________________________________________ test_apply_blocks_without_approval ________________________________________

tmp_path = PosixPath('/tmp/pytest-of-deck/pytest-2/test_apply_blocks_without_appr0')

    def test_apply_blocks_without_approval(tmp_path: Path) -> None:
        media_root = tmp_path / "media"
        evidence_store = tmp_path / "evidence_store"
    
        src_rel = "Movies/A.mkv"
        _write_file(media_root / src_rel, b"aaa")
    
>       cp = build_correction_plan(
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

src/aletheia_forensis/tests/test_correction_apply.py:41: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/dupe_mislabel/correction_plan.py:170: in build_correction_plan
    validate_artifact(obj)
src/aletheia_forensis/dupe_mislabel/validate.py:91: in validate_artifact
    schema = _load_schema(schema_version)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

schema_version = 'CorrectionPlanSchema:1'

    def _load_schema(schema_version: str) -> Dict[str, Any]:
        loaded = _index_schemas().get(schema_version)
        if loaded is None:
>           raise SchemaVersionError(f"Unsupported schema_version: {schema_version}")
E           aletheia_forensis.dupe_mislabel.validate.SchemaVersionError: Unsupported schema_version: CorrectionPlanSchema:1

src/aletheia_forensis/dupe_mislabel/validate.py:75: SchemaVersionError
_________________________________________ test_apply_rename_when_approved __________________________________________

tmp_path = PosixPath('/tmp/pytest-of-deck/pytest-2/test_apply_rename_when_approve0')

    def test_apply_rename_when_approved(tmp_path: Path) -> None:
        media_root = tmp_path / "media"
        evidence_store = tmp_path / "evidence_store"
    
        src_rel = "Movies/A.mkv"
        _write_file(media_root / src_rel, b"aaa")
    
>       cp = build_correction_plan(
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

src/aletheia_forensis/tests/test_correction_apply.py:103: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/dupe_mislabel/correction_plan.py:170: in build_correction_plan
    validate_artifact(obj)
src/aletheia_forensis/dupe_mislabel/validate.py:91: in validate_artifact
    schema = _load_schema(schema_version)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

schema_version = 'CorrectionPlanSchema:1'

    def _load_schema(schema_version: str) -> Dict[str, Any]:
        loaded = _index_schemas().get(schema_version)
        if loaded is None:
>           raise SchemaVersionError(f"Unsupported schema_version: {schema_version}")
E           aletheia_forensis.dupe_mislabel.validate.SchemaVersionError: Unsupported schema_version: CorrectionPlanSchema:1

src/aletheia_forensis/dupe_mislabel/validate.py:75: SchemaVersionError
__________________________________ test_dry_run_report_from_correction_plan_smoke __________________________________

tmp_path = PosixPath('/tmp/pytest-of-deck/pytest-2/test_dry_run_report_from_corre0')

    def test_dry_run_report_from_correction_plan_smoke(tmp_path: Path) -> None:
>       cp = build_correction_plan(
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

src/aletheia_forensis/tests/test_correction_dry_run.py:10: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/dupe_mislabel/correction_plan.py:170: in build_correction_plan
    validate_artifact(obj)
src/aletheia_forensis/dupe_mislabel/validate.py:91: in validate_artifact
    schema = _load_schema(schema_version)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

schema_version = 'CorrectionPlanSchema:1'

    def _load_schema(schema_version: str) -> Dict[str, Any]:
        loaded = _index_schemas().get(schema_version)
        if loaded is None:
>           raise SchemaVersionError(f"Unsupported schema_version: {schema_version}")
E           aletheia_forensis.dupe_mislabel.validate.SchemaVersionError: Unsupported schema_version: CorrectionPlanSchema:1

src/aletheia_forensis/dupe_mislabel/validate.py:75: SchemaVersionError
_________________________________ test_plan_hash_is_deterministic_and_items_sorted _________________________________

    def test_plan_hash_is_deterministic_and_items_sorted():
        p = _fake_id("p")
        e1 = _fake_id("e1")
        e2 = _fake_id("e2")
        t = _fake_id("t")
    
        items = [
            PlanItemInput(
                action_type="MARK_REDUNDANT",
                target_file_id=_fake_id("fileB"),
                duplicate_object_ids=[_fake_id("d2"), _fake_id("d1")],
            ),
            PlanItemInput(
                action_type="PROPOSE_RENAME",
                target_file_id=_fake_id("fileA"),
                proposed_name="Movie (2001) [Theatrical].mkv",
                mislabel_object_ids=[_fake_id("m1")],
            ),
        ]
    
>       a = build_correction_plan(
            policy_snapshot_id=p,
            evidence_snapshot_ids=[e2, e1],  # intentionally unsorted
            toolchain_manifest_id=t,
            plan_items=items,
            reversibility_statement="All actions are reversible by restoring prior names/paths.",
        )

src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py:83: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/dupe_mislabel/correction_plan.py:170: in build_correction_plan
    validate_artifact(obj)
src/aletheia_forensis/dupe_mislabel/validate.py:91: in validate_artifact
    schema = _load_schema(schema_version)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

schema_version = 'CorrectionPlanSchema:1'

    def _load_schema(schema_version: str) -> Dict[str, Any]:
        loaded = _index_schemas().get(schema_version)
        if loaded is None:
>           raise SchemaVersionError(f"Unsupported schema_version: {schema_version}")
E           aletheia_forensis.dupe_mislabel.validate.SchemaVersionError: Unsupported schema_version: CorrectionPlanSchema:1

src/aletheia_forensis/dupe_mislabel/validate.py:75: SchemaVersionError
___________________________________ test_plan_item_ids_deterministic_and_sorted ____________________________________

    def test_plan_item_ids_deterministic_and_sorted():
        policy_snapshot_id = _fake_id("policy")
        toolchain_manifest_id = _fake_id("toolchain")
        e1 = _fake_id("e1")
        e2 = _fake_id("e2")
    
        items = [
            PlanItemInput(
                action_type=ACTION_MARK_REDUNDANT,
                target_file_id=_fake_id("b"),
                evidence_ids=[e2, e1],  # intentionally unsorted
            ),
            PlanItemInput(
                action_type=ACTION_PROPOSE_MOVE,
                target_file_id=_fake_id("a"),
                proposed_path="movies/whatever.mkv",
                evidence_ids=[e1],
            ),
        ]
    
>       plan = build_correction_plan(
            policy_snapshot_id=policy_snapshot_id,
            evidence_snapshot_ids=[e2, e1],  # intentionally unsorted
            toolchain_manifest_id=toolchain_manifest_id,
            plan_items=items,
            reversibility_statement="DRY_RUN_ONLY_REVERSIBLE",
            dry_run_only=True,
            requires_subsystem5_approval=True,
        )

src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan_invariants.py:39: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/dupe_mislabel/correction_plan.py:170: in build_correction_plan
    validate_artifact(obj)
src/aletheia_forensis/dupe_mislabel/validate.py:91: in validate_artifact
    schema = _load_schema(schema_version)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

schema_version = 'CorrectionPlanSchema:1'

    def _load_schema(schema_version: str) -> Dict[str, Any]:
        loaded = _index_schemas().get(schema_version)
        if loaded is None:
>           raise SchemaVersionError(f"Unsupported schema_version: {schema_version}")
E           aletheia_forensis.dupe_mislabel.validate.SchemaVersionError: Unsupported schema_version: CorrectionPlanSchema:1

src/aletheia_forensis/dupe_mislabel/validate.py:75: SchemaVersionError
________________________________ test_persist_correction_plan_immutable_idempotent _________________________________

tmp_path = PosixPath('/tmp/pytest-of-deck/pytest-2/test_persist_correction_plan_i0')

    def test_persist_correction_plan_immutable_idempotent(tmp_path: Path) -> None:
>       plan = build_correction_plan(
            policy_snapshot_id="blake3:" + "a" * 64,
            evidence_snapshot_ids=["blake3:" + "b" * 64],
            toolchain_manifest_id="blake3:" + "c" * 64,
            reversibility_statement="All actions are reversible by restoring previous path/name.",
            plan_items=[
                PlanItemInput(
                    action_type="PROPOSE_RENAME",
                    target_file_id="blake3:" + "1" * 64,
                    proposed_name="Movie (2020).mkv",
                    duplicate_object_ids=["blake3:" + "2" * 64],
                    evidence_ids=["blake3:" + "3" * 64],
                )
            ],
        )

src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan_persist.py:10: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/dupe_mislabel/correction_plan.py:170: in build_correction_plan
    validate_artifact(obj)
src/aletheia_forensis/dupe_mislabel/validate.py:91: in validate_artifact
    schema = _load_schema(schema_version)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

schema_version = 'CorrectionPlanSchema:1'

    def _load_schema(schema_version: str) -> Dict[str, Any]:
        loaded = _index_schemas().get(schema_version)
        if loaded is None:
>           raise SchemaVersionError(f"Unsupported schema_version: {schema_version}")
E           aletheia_forensis.dupe_mislabel.validate.SchemaVersionError: Unsupported schema_version: CorrectionPlanSchema:1

src/aletheia_forensis/dupe_mislabel/validate.py:75: SchemaVersionError
__________________ test_integration_clusters_then_correction_plan_deterministic_under_reordering ___________________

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
    
>       plan_1 = build_correction_plan(
            policy_snapshot_id=policy_snapshot_id,
            evidence_snapshot_ids=[evidence_snapshot_id],
            toolchain_manifest_id=toolchain_manifest_id,
            plan_items=plan_items,
            reversibility_statement="DRY_RUN_ONLY_REVERSIBLE",
            dry_run_only=True,
            requires_subsystem5_approval=True,
        )

src/aletheia_forensis/tests/test_dupe_mislabel_integration_pipeline.py:76: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/dupe_mislabel/correction_plan.py:170: in build_correction_plan
    validate_artifact(obj)
src/aletheia_forensis/dupe_mislabel/validate.py:91: in validate_artifact
    schema = _load_schema(schema_version)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

schema_version = 'CorrectionPlanSchema:1'

    def _load_schema(schema_version: str) -> Dict[str, Any]:
        loaded = _index_schemas().get(schema_version)
        if loaded is None:
>           raise SchemaVersionError(f"Unsupported schema_version: {schema_version}")
E           aletheia_forensis.dupe_mislabel.validate.SchemaVersionError: Unsupported schema_version: CorrectionPlanSchema:1

src/aletheia_forensis/dupe_mislabel/validate.py:75: SchemaVersionError
__________________________________ test_build_safety_bundle_from_correction_plan ___________________________________

    def test_build_safety_bundle_from_correction_plan() -> None:
>       cp = build_correction_plan(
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

src/aletheia_forensis/tests/test_safety_from_correction_plan.py:8: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/dupe_mislabel/correction_plan.py:170: in build_correction_plan
    validate_artifact(obj)
src/aletheia_forensis/dupe_mislabel/validate.py:91: in validate_artifact
    schema = _load_schema(schema_version)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

schema_version = 'CorrectionPlanSchema:1'

    def _load_schema(schema_version: str) -> Dict[str, Any]:
        loaded = _index_schemas().get(schema_version)
        if loaded is None:
>           raise SchemaVersionError(f"Unsupported schema_version: {schema_version}")
E           aletheia_forensis.dupe_mislabel.validate.SchemaVersionError: Unsupported schema_version: CorrectionPlanSchema:1

src/aletheia_forensis/dupe_mislabel/validate.py:75: SchemaVersionError
============================================= short test summary info ==============================================
FAILED src/aletheia_forensis/tests/test_correction_apply.py::test_apply_blocks_without_approval - aletheia_forensis.dupe_mislabel.validate.SchemaVersionError: Unsupported schema_version: CorrectionPlanSchema:1
FAILED src/aletheia_forensis/tests/test_correction_apply.py::test_apply_rename_when_approved - aletheia_forensis.dupe_mislabel.validate.SchemaVersionError: Unsupported schema_version: CorrectionPlanSchema:1
FAILED src/aletheia_forensis/tests/test_correction_dry_run.py::test_dry_run_report_from_correction_plan_smoke - aletheia_forensis.dupe_mislabel.validate.SchemaVersionError: Unsupported schema_version: CorrectionPlanSchema:1
FAILED src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py::test_plan_hash_is_deterministic_and_items_sorted - aletheia_forensis.dupe_mislabel.validate.SchemaVersionError: Unsupported schema_version: CorrectionPlanSchema:1
FAILED src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan_invariants.py::test_plan_item_ids_deterministic_and_sorted - aletheia_forensis.dupe_mislabel.validate.SchemaVersionError: Unsupported schema_version: CorrectionPlanSchema:1
FAILED src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan_persist.py::test_persist_correction_plan_immutable_idempotent - aletheia_forensis.dupe_mislabel.validate.SchemaVersionError: Unsupported schema_version: CorrectionPlanSchema:1
FAILED src/aletheia_forensis/tests/test_dupe_mislabel_integration_pipeline.py::test_integration_clusters_then_correction_plan_deterministic_under_reordering - aletheia_forensis.dupe_mislabel.validate.SchemaVersionError: Unsupported schema_version: CorrectionPlanSchema:1
FAILED src/aletheia_forensis/tests/test_safety_from_correction_plan.py::test_build_safety_bundle_from_correction_plan - aletheia_forensis.dupe_mislabel.validate.SchemaVersionError: Unsupported schema_version: CorrectionPlanSchema:1
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `e62aae40-1fb5-4c4c-bc2d-2fddeee9eb9a`

PYTHONPATH=src ./.venv/bin/python -m pytest -q{64}$"
............................................................................................................ [ 86%]
.................                                                                                            [100%]
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `b4ad9e04-12eb-407b-95e9-c310e4e4aa17`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
import subprocess
from pathlib import Path

REPO = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
MEDIA_ROOT = Path("/run/media/deck/20 TB/diagnosis_test")

POLICY_ID = "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1"
EVIDENCE_ID = "blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec"
TOOLCHAIN_ID = "blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6"
FILE_LOCATION_INDEX_ID = "blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df"

PY = REPO / ".venv" / "bin" / "python"

def run(cmd: list[str]) -> str:
    p = subprocess.run(cmd, text=True, capture_output=True)
    if p.returncode != 0:
        print("STDOUT:\n", p.stdout)
        print("STDERR:\n", p.stderr)
        raise SystemExit(p.returncode)
    return p.stdout

print("STEP: build CorrectionPlan (snapshot runner)")
cmd = [
    str(PY),
    "-m", "aletheia_forensis.runners.dupe_mislabel_snapshot",
    "--repo-root", str(REPO),
    "--policy-snapshot-id", POLICY_ID,
    "--evidence-snapshot-id", EVIDENCE_ID,
    "--toolchain-manifest-id", TOOLCHAIN_ID,
    "--file-location-index-id", FILE_LOCATION_INDEX_ID,
]
out = run(cmd)
plan = json.loads(out)

items = plan.get("plan_items") or []
moves = [it for it in items if isinstance(it, dict) and it.get("action_type") == "PROPOSE_MOVE"]
marks = [it for it in items if isinstance(it, dict) and it.get("action_type") == "MARK_REDUNDANT"]

print("plan_id:", plan.get("plan_id"))
print("plan_items:", len(items), "MARK_REDUNDANT:", len(marks), "PROPOSE_MOVE:", len(moves))

print("STEP: persist CorrectionPlan immutably (exact bytes)")
from aletheia_forensis.dupe_mislabel.persist import persist_correction_plan_immutable  # type: ignore
plan_path = persist_correction_plan_immutable(
    evidence_store_root=REPO / "evidence_store",
    plan_obj=plan,
)
print("plan_path:", plan_path)

print("STEP: build Safety bundle from CorrectionPlan")
from aletheia_forensis.safety.from_correction_plan import build_safety_bundle_from_correction_plan

bundle = build_safety_bundle_from_correction_plan(
    correction_plan=plan,
    evidence_snapshot_id=EVIDENCE_ID,
    policy_snapshot_id=POLICY_ID,
    toolchain_manifest_id=TOOLCHAIN_ID,
PYint("DONE: plan + safety bundle persisted")_request.get("artifact_id"))ash")
STEP: build CorrectionPlan (snapshot runner)
plan_id: blake3:1ccd270b755401b6b44fadc9b659762e9caa96cb1dd9845c8ec96f672c723e6c
plan_items: 2 MARK_REDUNDANT: 1 PROPOSE_MOVE: 1
STEP: persist CorrectionPlan immutably (exact bytes)
Traceback (most recent call last):
  File "<stdin>", line 47, in <module>
TypeError: persist_correction_plan_immutable() got an unexpected keyword argument 'plan_obj'
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `bc351422-ba49-4305-afba-d721c2d14c4b`

(1)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import inspect
import json
import subprocess
from pathlib import Path

REPO = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")

POLICY_ID = "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1"
EVIDENCE_ID = "blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec"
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

# ---- build plan (v2) ----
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

print("STEP: build CorrectionPlan (snapshot runner)")
print("plan_id:", plan.get("plan_id"))
print("plan_items:", len(items), "MARK_REDUNDANT:", len(marks), "PROPOSE_MOVE:", len(moves))
print("────────────────────────────────────────────────────────")

# ---- persist plan, adapting to actual signature ----
from aletheia_forensis.dupe_mislabel import persist as dm_persist

fn = dm_persist.persist_correction_plan_immutable
sig = inspect.signature(fn)
print("STEP: persist CorrectionPlan immutably (exact bytes)")
print("persist_correction_plan_immutable signature:", sig)

params = set(sig.parameters.keys())

kwargs = {}
# common param names across the repo style
if "evidence_store_root" in params:
    kwargs["evidence_store_root"] = REPO / "evidence_store"
else:
PYint("DONE: plan + safety bundle persisted")_request.get("artifact_id"))ash")from_correction_planted)")
STEP: build CorrectionPlan (snapshot runner)
plan_id: blake3:1ccd270b755401b6b44fadc9b659762e9caa96cb1dd9845c8ec96f672c723e6c
plan_items: 2 MARK_REDUNDANT: 1 PROPOSE_MOVE: 1
────────────────────────────────────────────────────────
STEP: persist CorrectionPlan immutably (exact bytes)
persist_correction_plan_immutable signature: (*, evidence_store_root: 'Path', correction_plan: 'Dict[str, Any]') -> 'Path'
plan_path: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/plans/correction_plans/blake3/blake3_1ccd270b755401b6b44fadc9b659762e9caa96cb1dd9845c8ec96f672c723e6c.json
────────────────────────────────────────────────────────
STEP: build Safety bundle from CorrectionPlan
safety_plan_id: blake3:7eb94cbdb17816267f99086666c11c67575a71dbc16ff48f7a8740a807abcf27
safety_plan_path: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/safety_bundle/blake3/blake3_7eb94cbdb17816267f99086666c11c67575a71dbc16ff48f7a8740a807abcf27.safety_plan.json
dry_run_report_id: blake3:e3dd234a332b44da0525b9525e38a3f566cf9f07d26316fe1cbad7bd7a9c4b6c
dry_run_report_path: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/safety_bundle/blake3/blake3_e3dd234a332b44da0525b9525e38a3f566cf9f07d26316fe1cbad7bd7a9c4b6c.dry_run.json
approval_request_id: blake3:21ccc42d9115e7bfc826dcc23387fd5d5a3205ad10b2c87c3bb6f9499a744495
approval_request_path: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/safety_bundle/blake3/blake3_21ccc42d9115e7bfc826dcc23387fd5d5a3205ad10b2c87c3bb6f9499a744495.approval_request.json
DONE: plan + safety bundle persisted
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `16a07748-a5e7-4c53-a786-b1d62a0b95bd`

(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src ./.venv/bin/python -m pytest -q
............................................................................................................ [ 86%]
.................                                                                                            [100%]
(deck@steamdeck aletheia-forensis)$ 
