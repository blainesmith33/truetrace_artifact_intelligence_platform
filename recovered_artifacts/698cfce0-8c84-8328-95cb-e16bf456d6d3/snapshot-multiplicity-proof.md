# Actual snapshot and file identity evidence

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9m. AI Operator _ Library Doctor_698cfce0-8c84-8328-95cb-e16bf456d6d3.raw.json` (blob `6b47200408467c4fa77fca74ccef178996933ba3`); Markdown blob `64f7352064463f520dfd0e940fa9d6e990cf75a5`. Historical evidence only, not new authorization or runtime certification.

## Source user message `1ca77753-4e93-47e4-acd5-c3bc78cc5379`

(deck@steamdeck aletheia-forensis)$ jq '.evidence_objects[].file_path' \
/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/snapshots/blake3/blake3_38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec.json
jq: error (at /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/snapshots/blake3/blake3_38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec.json:1): Cannot iterate over null (null)
(5)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `6b0b2354-5c64-4c21-95f6-390bc494206f`

(5)(deck@steamdeck aletheia-forensis)$ jq -r 'keys[]' \
/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/snapshots/blake3/blake3_38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec.json
created_utc
evidence_snapshot_id
extractors
files
policy_snapshot_id
schema_version
stop_state
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `9da7bfbd-c0b3-48c8-970f-4eec7de86b0b`

(1)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \ PYTHONPATH=src ./.venv/bin/python - <<'PY' from pathlib import Path from blake3 import blake3 a = Path("/run/media/deck/20 TB/diagnosis_test/10,000 BC (2008)/10,000 BC (2008).mp4") b = Path("/run/media/deck/20 TB/diagnosis_test/10,000 BC_2008_PG-13/10,000 BC_2008_PG-13.mp4") def digest(p: Path) -> str: h = blake3() with p.open("rb") as f: for chunk in iter(lambda: f.read(1024 * 1024), b""): h.update(chunk) return h.hexdigest() da = digest(a) db = digest(b) print("A:", a.stat().st_size, da) print("B:", b.stat().st_size, db) print("BYTE_IDENTICAL:", da == db) PY A: 1359887223 66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619 B: 1359887223 66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619 BYTE_IDENTICAL: True (deck@steamdeck aletheia-forensis)$

THEY ARE IDENTICAL can we move on?

---

## Source user message `f2db1857-eeab-4bec-93f9-f13dbc3c34cc`

(deck@steamdeck aletheia-forensis)$ jq -r '
  .files[]
  | select(.file_path == "/run/media/deck/20 TB/diagnosis_test/10,000 BC (2008)/10,000 BC (2008).mp4"
        or .file_path == "/run/media/deck/20 TB/diagnosis_test/10,000 BC_2008_PG-13/10,000 BC_2008_PG-13.mp4")
  | [.file_path, (.file_hash // "MISSING_file_hash"), (.size_bytes // "MISSING_size_bytes")]
  | @tsv
' /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/snapshots/blake3/blake3_38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec.json
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `dcd5b625-2555-4332-b3ec-7d3f06c3ec30`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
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

## Source user message `200b34f3-e6c7-4d04-83db-c8451ebac748`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.dupe_mislabel_snapshot \
"/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/snapshots/blake3/blake3_38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec.json"
usage: python -m aletheia_forensis.runners.dupe_mislabel_snapshot [-h] --repo-root REPO_ROOT
                                                                  --policy-snapshot-id POLICY_SNAPSHOT_ID
                                                                  --evidence-snapshot-id EVIDENCE_SNAPSHOT_ID
                                                                  --toolchain-manifest-id TOOLCHAIN_MANIFEST_ID
python -m aletheia_forensis.runners.dupe_mislabel_snapshot: error: the following arguments are required: --repo-root, --policy-snapshot-id, --evidence-snapshot-id, --toolchain-manifest-id
(2)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `94bd9cef-340f-4fb0-8ae2-e5489c237ef6`

(2)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1 \
  --evidence-snapshot-id blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec \
  --toolchain-manifest-id toolchain_dev_diagnosis_test_v1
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
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/dupe_mislabel_snapshot.py", line 275, in <module>
    raise SystemExit(main())
                     ~~~~^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/dupe_mislabel_snapshot.py", line 160, in main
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

## Source user message `99c3e874-d983-4ed0-bc8e-1d979cf51c0c`

(1)(deck@steamdeck aletheia-forensis)$ jq -r '.toolchain_manifest_id' \
/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3/blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6.json
blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `ff567929-f863-46f5-b6d3-43a8095d4b63`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1 \
  --evidence-snapshot-id blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec \
  --toolchain-manifest-id blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6
{
  "schema_version": "CorrectionPlanSchema:1",
  "policy_snapshot_id": "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1",
  "evidence_snapshot_ids": [
    "blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec"
  ],
  "toolchain_manifest_id": "blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6",
  "created_timestamp_utc": "2026-02-11T22:13:28Z",
  "dry_run_only": true,
  "requires_subsystem5_approval": true,
  "reversibility_statement": "NO_OP_NO_TIER1_TIER2_DUPLICATE_CLUSTERS",
  "plan_items": [],
  "stop_state": "RESOLVED",
  "plan_hash": "blake3:40fd61884e56aeeb912314aabc1c77e94493b37c012a2ec61d59c8166fd70c87",
  "plan_id": "blake3:40fd61884e56aeeb912314aabc1c77e94493b37c012a2ec61d59c8166fd70c87"
}
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `406ecb7c-e148-4e88-88e1-0d50e834a87e`

(deck@steamdeck aletheia-forensis)$ jq -r '
  .files[]
  | select(.file_path == "/run/media/deck/20 TB/diagnosis_test/10,000 BC (2008)/10,000 BC (2008).mp4"
        or .file_path == "/run/media/deck/20 TB/diagnosis_test/10,000 BC_2008_PG-13/10,000 BC_2008_PG-13.mp4")
  | [.file_path, (.file_hash // "MISSING_file_hash"), (.size_bytes // "MISSING_size_bytes")]
  | @tsv
' /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/snapshots/blake3/blake3_38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec.json
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `a11f4a45-3209-49f6-bde1-f1e667f63051`

(deck@steamdeck aletheia-forensis)$ jq -r '.files[].file_path' \
/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/snapshots/blake3/blake3_38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec.json \
| grep -F "10,000 BC" || true
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `6738359f-4459-411c-b94a-1ab7a0f855dc`

(deck@steamdeck aletheia-forensis)$ jq '.files[0]' \
/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/snapshots/blake3/blake3_38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec.json
{
  "byte_size": 2519904003,
  "file_id": "blake3:0e93f49dfb7e26782375298744b11fc3f1c5b2d87341d90b590866de87981c59"
}
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `c98d50ef-95b1-4d1e-ad8b-561f971d0cb2`

(deck@steamdeck aletheia-forensis)$ jq -r '.files[].file_id' \
/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/snapshots/blake3/blake3_38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec.json
blake3:0e93f49dfb7e26782375298744b11fc3f1c5b2d87341d90b590866de87981c59
blake3:66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619
blake3:66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619
blake3:6c2cb421dd80ea54c83e8a5a493f51ff06cb006e196cf243598711489506c34f
blake3:7edd53f70f1b5a2126496a02669cfc6df3f1822df47b8ee94bfbf13360a240f8
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `1e80edbb-66a7-49bd-a18e-60c97a404f9f`

(deck@steamdeck aletheia-forensis)$ jq '.' \
/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3/blake3:66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619.json
jq: error: Could not open file /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3/blake3:66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619.json: No such file or directory
(2)(deck@steamdeck aletheia-forensis)$ 


---

## Source user message `d24c1f47-ae61-484d-abf3-97cbbbaec036`

(2)(deck@steamdeck aletheia-forensis)$ find /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3 \
  -type f -name '*66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619.json'
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `0f20dd87-a38b-4b3a-bea2-b51bf4183d93`

(deck@steamdeck aletheia-forensis)$ find /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3 \
  -type f -name '*0e93f49dfb7e26782375298744b11fc3f1c5b2d87341d90b590866de87981c59.json'
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `94d352dc-f563-4e1e-b320-976392b3e808`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
rg -n --hidden --no-ignore-vcs "file_id" src/aletheia_forensis/evidence src/aletheia_forensis/core src/aletheia_forensis/runners | head -n 80
src/aletheia_forensis/evidence/file_location_index.py:33:    for file_id, paths in file_paths.items():
src/aletheia_forensis/evidence/file_location_index.py:42:        entries.append({"file_id": file_id, "relative_paths": rels})
src/aletheia_forensis/evidence/file_location_index.py:45:    entries.sort(key=lambda e: e["file_id"])
src/aletheia_forensis/runners/quality_snapshot.py:158:        # EvidenceSnapshotSchema:1 has: files: [{file_id, byte_size}, ...]
src/aletheia_forensis/runners/quality_snapshot.py:165:                fid = f.get("file_id")
src/aletheia_forensis/runners/quality_snapshot.py:170:            raise ValueError("evidence snapshot has no file_ids")
src/aletheia_forensis/evidence/snapshot.py:84:    for file_id, byte_size in files:
src/aletheia_forensis/evidence/snapshot.py:85:        _validate_id(file_id, "file_id")
src/aletheia_forensis/evidence/snapshot.py:88:        out.append({"file_id": file_id, "byte_size": byte_size})
src/aletheia_forensis/evidence/snapshot.py:90:    out.sort(key=lambda x: x["file_id"])
src/aletheia_forensis/evidence/snapshot.py:106:        "files": [{"file_id":"blake3:<hex>","byte_size":int}...] (sorted by file_id)
src/aletheia_forensis/evidence/snapshot.py:202:                files=((f["file_id"], f["byte_size"]) for f in existing["files"]),
src/aletheia_forensis/runners/dupe_mislabel_snapshot.py:35:    if ("file_hash" not in obj) and ("file_id" not in obj):
src/aletheia_forensis/runners/dupe_mislabel_snapshot.py:40:def _file_id_from_evidence_obj(obj: Dict[str, Any]) -> str:
src/aletheia_forensis/runners/dupe_mislabel_snapshot.py:43:    if "file_id" in obj and isinstance(obj["file_id"], str) and obj["file_id"]:
src/aletheia_forensis/runners/dupe_mislabel_snapshot.py:44:        return obj["file_id"]
src/aletheia_forensis/runners/dupe_mislabel_snapshot.py:45:    raise KeyError("EvidenceObject missing file_hash/file_id")
src/aletheia_forensis/runners/dupe_mislabel_snapshot.py:114:            str(o.get("file_hash") or o.get("file_id") or ""),
src/aletheia_forensis/runners/dupe_mislabel_snapshot.py:139:        fid = _file_id_from_evidence_obj(ev)
src/aletheia_forensis/runners/dupe_mislabel_snapshot.py:144:                "file_id": fid,
src/aletheia_forensis/runners/dupe_mislabel_snapshot.py:164:                        file_a_id=a["file_id"],
src/aletheia_forensis/runners/dupe_mislabel_snapshot.py:165:                        file_b_id=b["file_id"],
src/aletheia_forensis/runners/dupe_mislabel_snapshot.py:183:                        file_a_id=a["file_id"],
src/aletheia_forensis/runners/dupe_mislabel_snapshot.py:184:                        file_b_id=b["file_id"],
src/aletheia_forensis/runners/dupe_mislabel_snapshot.py:222:    # Deterministically choose redundants: in each confirmed cluster, keep first file_id, mark rest redundant.
src/aletheia_forensis/runners/dupe_mislabel_snapshot.py:240:                    target_file_id=r,
src/aletheia_forensis/evidence/location_index.py:30:def _validate_file_id(file_id: str) -> None:
src/aletheia_forensis/evidence/location_index.py:31:    if not (isinstance(file_id, str) and file_id.startswith("blake3:") and len(file_id) >= 10):
src/aletheia_forensis/evidence/location_index.py:32:        raise FileLocationIndexError(f"invalid file_id: {file_id!r}")
src/aletheia_forensis/evidence/location_index.py:73:    Snapshot-bound mapping from file_id -> observed relative path(s).
src/aletheia_forensis/evidence/location_index.py:81:    - entries sorted by file_id; relative_paths sorted/deduped.
src/aletheia_forensis/evidence/location_index.py:85:    for file_id, rels in locations.items():
src/aletheia_forensis/evidence/location_index.py:86:        _validate_file_id(file_id)
src/aletheia_forensis/evidence/location_index.py:88:            raise FileLocationIndexError(f"locations[{file_id!r}] must be a non-empty sequence")
src/aletheia_forensis/evidence/location_index.py:95:        entries.append({"file_id": file_id, "relative_paths": norm})
src/aletheia_forensis/evidence/location_index.py:100:    entries.sort(key=lambda e: e["file_id"])
src/aletheia_forensis/runners/correction_apply.py:105:        fid = e.get("file_id")
src/aletheia_forensis/runners/correction_apply.py:115:    file_id: str,
src/aletheia_forensis/runners/correction_apply.py:118:    rels = sorted(file_map.get(file_id, []))
src/aletheia_forensis/runners/correction_apply.py:233:        target_file_id = str(it.get("target_file_id") or "")
src/aletheia_forensis/runners/correction_apply.py:241:                    "target_file_id": target_file_id,
src/aletheia_forensis/runners/correction_apply.py:247:        cur_abs = _resolve_current_abs(media_root=media_root, file_id=target_file_id, file_map=file_map)
src/aletheia_forensis/runners/correction_apply.py:253:                    "target_file_id": target_file_id,
src/aletheia_forensis/runners/correction_apply.py:287:                "target_file_id": target_file_id,
(deck@steamdeck aletheia-forensis)$ 
