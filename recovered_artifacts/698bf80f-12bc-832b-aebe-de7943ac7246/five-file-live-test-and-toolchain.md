# Five-file live regression and toolchain derivation

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9l. AI Operator _ Library Doctor_698bf80f-12bc-832b-aebe-de7943ac7246.raw.json` (blob `8d77689cb1e0adb2de8c662fd965b2178a3b408b`); Markdown blob `c18f035c710d4db945a8e32af40363b0d8140bfa`. Historical evidence only, not new authorization or runtime certification.

## Source user message `c7dc7abf-46d8-428c-a4d9-34d37cce7cfc`

well, now this is a proper test with identical hashes and different quality and episodic misname

---

## Source user message `fdbb8cb4-6038-442a-b71f-6e87ac280907`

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

## Source user message `b729e9d3-89de-4e97-a934-0b734f96eb17`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis pipeline \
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
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/__main__.py", line 7, in <module>
    raise SystemExit(main())
                     ~~~~^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/cli.py", line 174, in main
    return _run_pipeline(
        repo_root=Path(ns.repo_root),
    ...<2 lines>...
        toolchain_manifest_id=str(ns.toolchain_manifest_id),
    )
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/cli.py", line 99, in _run_pipeline
    rc = dm.main(
        [
    ...<8 lines>...
        ]
    )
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

## Source user message `d64ef4dc-20d7-42c4-9c2a-b4285e0cc4ae`

(1)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
rg -n "toolchain|ToolchainManifest|manifest_id|build_.*manifest|persist_.*manifest" src/aletheia_forensis/toolchain src/aletheia_forensis | head -n 200
src/aletheia_forensis/cli.py:50:    sp_pipe.add_argument("--toolchain-manifest-id", required=True)
src/aletheia_forensis/cli.py:90:def _run_pipeline(*, repo_root: Path, policy_snapshot_id: str, evidence_snapshot_id: str, toolchain_manifest_id: str) -> int:
src/aletheia_forensis/cli.py:107:                "--toolchain-manifest-id",
src/aletheia_forensis/cli.py:108:                toolchain_manifest_id,
src/aletheia_forensis/cli.py:178:            toolchain_manifest_id=str(ns.toolchain_manifest_id),
src/aletheia_forensis/dev_file_location_index.py:93:    toolchain_manifest_id: str,
src/aletheia_forensis/dev_file_location_index.py:106:        "toolchain_manifest_id": toolchain_manifest_id,
src/aletheia_forensis/dev_file_location_index.py:145:    ap.add_argument("--toolchain-manifest-id", type=str, required=True)
src/aletheia_forensis/dev_file_location_index.py:161:        toolchain_manifest_id=args.toolchain_manifest_id,
src/aletheia_forensis/runners/correction_dry_run.py:19:    toolchain_manifest_id: str,
src/aletheia_forensis/runners/correction_dry_run.py:38:        ("toolchain_manifest_id", toolchain_manifest_id),
src/aletheia_forensis/runners/dupe_mislabel_snapshot.py:96:    ap.add_argument("--toolchain-manifest-id", required=True)
src/aletheia_forensis/runners/dupe_mislabel_snapshot.py:124:            toolchain_manifest_id=args.toolchain_manifest_id,
src/aletheia_forensis/runners/dupe_mislabel_snapshot.py:163:                        toolchain_manifest_id=args.toolchain_manifest_id,
src/aletheia_forensis/runners/dupe_mislabel_snapshot.py:182:                        toolchain_manifest_id=args.toolchain_manifest_id,
src/aletheia_forensis/runners/dupe_mislabel_snapshot.py:201:        toolchain_manifest_id=args.toolchain_manifest_id,
src/aletheia_forensis/runners/dupe_mislabel_snapshot.py:213:            toolchain_manifest_id=args.toolchain_manifest_id,
src/aletheia_forensis/runners/dupe_mislabel_snapshot.py:252:            toolchain_manifest_id=args.toolchain_manifest_id,
src/aletheia_forensis/runners/dupe_mislabel_snapshot.py:264:        toolchain_manifest_id=args.toolchain_manifest_id,
src/aletheia_forensis/toolchain/schemas/toolchain_manifest.schema.json:3:  "title": "ToolchainManifestSchema",
src/aletheia_forensis/toolchain/schemas/toolchain_manifest.schema.json:8:    "toolchain_manifest_id",
src/aletheia_forensis/toolchain/schemas/toolchain_manifest.schema.json:15:    "schema_version": { "const": "ToolchainManifestSchema:1" },
src/aletheia_forensis/toolchain/schemas/toolchain_manifest.schema.json:17:    "toolchain_manifest_id": {
src/aletheia_forensis/toolchain/schemas/toolchain_manifest.schema.json:3:  "title": "ToolchainManifestSchema",
src/aletheia_forensis/toolchain/schemas/toolchain_manifest.schema.json:8:    "toolchain_manifest_id",
src/aletheia_forensis/toolchain/schemas/toolchain_manifest.schema.json:15:    "schema_version": { "const": "ToolchainManifestSchema:1" },
src/aletheia_forensis/toolchain/schemas/toolchain_manifest.schema.json:17:    "toolchain_manifest_id": {
src/aletheia_forensis/toolchain/persist.py:7:from aletheia_forensis.ids.primitives import compute_toolchain_manifest_id
src/aletheia_forensis/toolchain/persist.py:9:from aletheia_forensis.toolchain.build import toolchain_manifest_core_for_id
src/aletheia_forensis/toolchain/persist.py:10:from aletheia_forensis.toolchain.validate import validate_toolchain_manifest_strict, ToolchainManifestValidationError
src/aletheia_forensis/toolchain/persist.py:13:class ToolchainManifestPersistError(RuntimeError):
src/aletheia_forensis/toolchain/persist.py:17:def persist_toolchain_manifest(
src/aletheia_forensis/toolchain/persist.py:20:    toolchain_manifest: Dict[str, Any],
src/aletheia_forensis/toolchain/persist.py:27:    - Requires stored toolchain_manifest_id matches recomputed ID
src/aletheia_forensis/toolchain/persist.py:29:        evidence_store/objects/blake3/<toolchain_manifest_id>.json
src/aletheia_forensis/toolchain/persist.py:34:    validate_toolchain_manifest_strict(toolchain_manifest)
src/aletheia_forensis/toolchain/persist.py:37:    core = toolchain_manifest_core_for_id(
src/aletheia_forensis/toolchain/persist.py:38:        policy_snapshot_id=toolchain_manifest["policy_snapshot_id"],
src/aletheia_forensis/toolchain/persist.py:39:        platform_fp=toolchain_manifest["platform_fingerprint"],
src/aletheia_forensis/toolchain/persist.py:40:        tools=toolchain_manifest["tools"],
src/aletheia_forensis/toolchain/persist.py:41:        schema_version=toolchain_manifest["schema_version"],
src/aletheia_forensis/toolchain/persist.py:43:    recomputed = compute_toolchain_manifest_id(core)
src/aletheia_forensis/toolchain/persist.py:44:    claimed = toolchain_manifest["toolchain_manifest_id"]
src/aletheia_forensis/toolchain/persist.py:46:        raise ToolchainManifestPersistError(
src/aletheia_forensis/toolchain/persist.py:50:    payload_bytes = canonical_json_bytes(toolchain_manifest)
src/aletheia_forensis/toolchain/persist.py:60:        raise ToolchainManifestPersistError(
src/aletheia_forensis/toolchain/persist.py:7:from aletheia_forensis.ids.primitives import compute_toolchain_manifest_id
src/aletheia_forensis/toolchain/persist.py:9:from aletheia_forensis.toolchain.build import toolchain_manifest_core_for_id
src/aletheia_forensis/toolchain/persist.py:10:from aletheia_forensis.toolchain.validate import validate_toolchain_manifest_strict, ToolchainManifestValidationError
src/aletheia_forensis/toolchain/persist.py:13:class ToolchainManifestPersistError(RuntimeError):
src/aletheia_forensis/toolchain/persist.py:17:def persist_toolchain_manifest(
src/aletheia_forensis/toolchain/persist.py:20:    toolchain_manifest: Dict[str, Any],
src/aletheia_forensis/toolchain/persist.py:27:    - Requires stored toolchain_manifest_id matches recomputed ID
src/aletheia_forensis/toolchain/persist.py:29:        evidence_store/objects/blake3/<toolchain_manifest_id>.json
src/aletheia_forensis/toolchain/persist.py:34:    validate_toolchain_manifest_strict(toolchain_manifest)
src/aletheia_forensis/toolchain/persist.py:37:    core = toolchain_manifest_core_for_id(
src/aletheia_forensis/toolchain/persist.py:38:        policy_snapshot_id=toolchain_manifest["policy_snapshot_id"],
src/aletheia_forensis/toolchain/persist.py:39:        platform_fp=toolchain_manifest["platform_fingerprint"],
src/aletheia_forensis/toolchain/persist.py:40:        tools=toolchain_manifest["tools"],
src/aletheia_forensis/toolchain/persist.py:41:        schema_version=toolchain_manifest["schema_version"],
src/aletheia_forensis/toolchain/persist.py:43:    recomputed = compute_toolchain_manifest_id(core)
src/aletheia_forensis/toolchain/persist.py:44:    claimed = toolchain_manifest["toolchain_manifest_id"]
src/aletheia_forensis/toolchain/persist.py:46:        raise ToolchainManifestPersistError(
src/aletheia_forensis/toolchain/persist.py:50:    payload_bytes = canonical_json_bytes(toolchain_manifest)
src/aletheia_forensis/toolchain/persist.py:60:        raise ToolchainManifestPersistError(
src/aletheia_forensis/toolchain/build.py:6:from aletheia_forensis.ids.primitives import compute_toolchain_manifest_id
src/aletheia_forensis/toolchain/build.py:7:from aletheia_forensis.toolchain.schema import TOOLCHAIN_MANIFEST_SCHEMA_VERSION
src/aletheia_forensis/toolchain/build.py:8:from aletheia_forensis.toolchain.platform import platform_fingerprint
src/aletheia_forensis/toolchain/build.py:21:def toolchain_manifest_core_for_id(
src/aletheia_forensis/toolchain/build.py:41:def build_toolchain_manifest(
src/aletheia_forensis/toolchain/build.py:50:    Build a ToolchainManifest dict.
src/aletheia_forensis/toolchain/build.py:54:    - toolchain_manifest_id is derived from core material using typed payload hashing.
src/aletheia_forensis/toolchain/build.py:61:    core = toolchain_manifest_core_for_id(
src/aletheia_forensis/toolchain/build.py:67:    toolchain_manifest_id = compute_toolchain_manifest_id(core)
src/aletheia_forensis/toolchain/build.py:73:            "toolchain_manifest_id": toolchain_manifest_id,
src/aletheia_forensis/toolchain/build.py:6:from aletheia_forensis.ids.primitives import compute_toolchain_manifest_id
src/aletheia_forensis/toolchain/build.py:7:from aletheia_forensis.toolchain.schema import TOOLCHAIN_MANIFEST_SCHEMA_VERSION
src/aletheia_forensis/toolchain/build.py:8:from aletheia_forensis.toolchain.platform import platform_fingerprint
src/aletheia_forensis/toolchain/build.py:21:def toolchain_manifest_core_for_id(
src/aletheia_forensis/toolchain/build.py:41:def build_toolchain_manifest(
src/aletheia_forensis/toolchain/build.py:50:    Build a ToolchainManifest dict.
src/aletheia_forensis/toolchain/build.py:54:    - toolchain_manifest_id is derived from core material using typed payload hashing.
src/aletheia_forensis/toolchain/build.py:61:    core = toolchain_manifest_core_for_id(
src/aletheia_forensis/toolchain/build.py:67:    toolchain_manifest_id = compute_toolchain_manifest_id(core)
src/aletheia_forensis/toolchain/build.py:73:            "toolchain_manifest_id": toolchain_manifest_id,
src/aletheia_forensis/schema/schemas/file_location_index.schema.json:12:    "toolchain_manifest_id",
src/aletheia_forensis/schema/schemas/file_location_index.schema.json:27:    "toolchain_manifest_id": { "type": "string", "minLength": 10 },
src/aletheia_forensis/toolchain/schema.py:3:TOOLCHAIN_MANIFEST_SCHEMA_VERSION = "ToolchainManifestSchema:1"
src/aletheia_forensis/toolchain/schema.py:3:TOOLCHAIN_MANIFEST_SCHEMA_VERSION = "ToolchainManifestSchema:1"
src/aletheia_forensis/archive/schemas/CatalogOutputSchema_1.json:9:    "toolchain_manifest_id",
src/aletheia_forensis/archive/schemas/CatalogOutputSchema_1.json:25:    "toolchain_manifest_id": {
src/aletheia_forensis/toolchain/__init__.py:8:from .build import build_toolchain_manifest, toolchain_manifest_core_for_id
src/aletheia_forensis/toolchain/__init__.py:9:from .validate import validate_toolchain_manifest_strict
src/aletheia_forensis/toolchain/__init__.py:10:from .persist import persist_toolchain_manifest
src/aletheia_forensis/toolchain/__init__.py:16:    "toolchain_manifest_core_for_id",
src/aletheia_forensis/toolchain/__init__.py:17:    "build_toolchain_manifest",
src/aletheia_forensis/toolchain/__init__.py:18:    "validate_toolchain_manifest_strict",
src/aletheia_forensis/toolchain/__init__.py:19:    "persist_toolchain_manifest",
src/aletheia_forensis/toolchain/__init__.py:8:from .build import build_toolchain_manifest, toolchain_manifest_core_for_id
src/aletheia_forensis/toolchain/__init__.py:9:from .validate import validate_toolchain_manifest_strict
src/aletheia_forensis/toolchain/__init__.py:10:from .persist import persist_toolchain_manifest
src/aletheia_forensis/toolchain/__init__.py:16:    "toolchain_manifest_core_for_id",
src/aletheia_forensis/toolchain/__init__.py:17:    "build_toolchain_manifest",
src/aletheia_forensis/toolchain/__init__.py:18:    "validate_toolchain_manifest_strict",
src/aletheia_forensis/toolchain/__init__.py:19:    "persist_toolchain_manifest",
src/aletheia_forensis/archive/schemas/UnresolvedItemEntrySchema_1.json:9:    "toolchain_manifest_id",
src/aletheia_forensis/archive/schemas/UnresolvedItemEntrySchema_1.json:25:    "toolchain_manifest_id": {
src/aletheia_forensis/archive/schemas/ArchiveEntrySchema_1.json:9:    "toolchain_manifest_id",
src/aletheia_forensis/archive/schemas/ArchiveEntrySchema_1.json:24:    "toolchain_manifest_id": {
src/aletheia_forensis/dev_diagnosis_test.py:36:_TOOLCHAIN_MANIFEST_ID = "toolchain_dev_diagnosis_test_v1"
src/aletheia_forensis/dev_diagnosis_test.py:379:    toolchain_manifest_id: str,
src/aletheia_forensis/dev_diagnosis_test.py:491:            "toolchain_manifest_id": toolchain_manifest_id,
src/aletheia_forensis/dev_diagnosis_test.py:682:    print("toolchain_manifest_id:", _TOOLCHAIN_MANIFEST_ID)
src/aletheia_forensis/dev_diagnosis_test.py:715:        toolchain_manifest_id=_TOOLCHAIN_MANIFEST_ID,
src/aletheia_forensis/archive/schemas/ArchiveListSchema_1.json:9:    "toolchain_manifest_id",
src/aletheia_forensis/archive/schemas/ArchiveListSchema_1.json:24:    "toolchain_manifest_id": {
src/aletheia_forensis/archive/schemas/ArchiveListSchema_1.json:37:          "toolchain_manifest_id"
src/aletheia_forensis/archive/schemas/ArchiveListSchema_1.json:60:          "toolchain_manifest_id": {
src/aletheia_forensis/archive/schemas/UnresolvedListSchema_1.json:9:    "toolchain_manifest_id",
src/aletheia_forensis/archive/schemas/UnresolvedListSchema_1.json:24:    "toolchain_manifest_id": {
src/aletheia_forensis/archive/schemas/UnresolvedListSchema_1.json:38:          "toolchain_manifest_id"
src/aletheia_forensis/archive/schemas/UnresolvedListSchema_1.json:76:          "toolchain_manifest_id": {
src/aletheia_forensis/ids/primitives.py:64:def compute_toolchain_manifest_id(manifest_core: Any) -> str:
src/aletheia_forensis/ids/primitives.py:67:      toolchain_manifest_id = blake3("ToolchainManifest:v1\\n" + canonical_json(core) + "\\n")
src/aletheia_forensis/ids/primitives.py:74:    payload = b"ToolchainManifest:v1\n" + canonical_json_bytes(manifest_core) + b"\n"
src/aletheia_forensis/tests/test_dupe_mislabel_requirements_stop_states.py:46:        toolchain_manifest_id=_fake_id("toolchain"),
src/aletheia_forensis/tests/test_dupe_mislabel_requirements_stop_states.py:86:        toolchain_manifest_id=_fake_id("toolchain"),
src/aletheia_forensis/archive/build.py:19:  and toolchain_manifest_id
src/aletheia_forensis/archive/build.py:54:    toolchain_manifest_id: str
src/aletheia_forensis/archive/build.py:69:            "toolchain_manifest_id": self.toolchain_manifest_id,
src/aletheia_forensis/archive/build.py:97:    toolchain_manifest_id: str,
src/aletheia_forensis/archive/build.py:138:                        "toolchain_manifest_id": toolchain_manifest_id,
src/aletheia_forensis/archive/build.py:149:                            toolchain_manifest_id=toolchain_manifest_id,
src/aletheia_forensis/archive/build.py:163:                toolchain_manifest_id=toolchain_manifest_id,
src/aletheia_forensis/archive/build.py:180:                toolchain_manifest_id=toolchain_manifest_id,
src/aletheia_forensis/toolchain/validate.py:11:from aletheia_forensis.toolchain.schema import SUPPORTED_TOOLCHAIN_MANIFEST_SCHEMA_VERSIONS
src/aletheia_forensis/toolchain/validate.py:16:class ToolchainManifestValidationError(ValueError):
src/aletheia_forensis/toolchain/validate.py:34:    schema_path = here / "schemas" / "toolchain_manifest.schema.json"
src/aletheia_forensis/toolchain/validate.py:36:        raise ToolchainManifestValidationError(f"Missing schema file: {schema_path}")
src/aletheia_forensis/toolchain/validate.py:43:def validate_toolchain_manifest_strict(obj: Dict[str, Any]) -> None:
src/aletheia_forensis/toolchain/validate.py:51:        raise ToolchainManifestValidationError("ToolchainManifest must be a dict")
src/aletheia_forensis/toolchain/validate.py:55:        raise ToolchainManifestValidationError(f"Unsupported schema_version: {sv!r}")
src/aletheia_forensis/toolchain/validate.py:61:        raise ToolchainManifestValidationError(str(e)) from e
src/aletheia_forensis/toolchain/validate.py:63:    tid = obj.get("toolchain_manifest_id")
src/aletheia_forensis/toolchain/validate.py:65:        raise ToolchainManifestValidationError("toolchain_manifest_id must be 'blake3:<hex>'")
src/aletheia_forensis/toolchain/validate.py:69:        raise ToolchainManifestValidationError("policy_snapshot_id must be 'blake3:<hex>'")
src/aletheia_forensis/toolchain/validate.py:75:        raise ToolchainManifestValidationError("tools must be a list")
src/aletheia_forensis/toolchain/validate.py:78:            raise ToolchainManifestValidationError("tools entries must be objects")
src/aletheia_forensis/toolchain/validate.py:81:            raise ToolchainManifestValidationError("tools[].binary_hash must be 'blake3:<hex>'")
src/aletheia_forensis/toolchain/validate.py:84:            raise ToolchainManifestValidationError("tools[].config_hash must be 'blake3:<hex>' or null")
src/aletheia_forensis/toolchain/validate.py:11:from aletheia_forensis.toolchain.schema import SUPPORTED_TOOLCHAIN_MANIFEST_SCHEMA_VERSIONS
src/aletheia_forensis/toolchain/validate.py:16:class ToolchainManifestValidationError(ValueError):
src/aletheia_forensis/toolchain/validate.py:34:    schema_path = here / "schemas" / "toolchain_manifest.schema.json"
src/aletheia_forensis/toolchain/validate.py:36:        raise ToolchainManifestValidationError(f"Missing schema file: {schema_path}")
src/aletheia_forensis/toolchain/validate.py:43:def validate_toolchain_manifest_strict(obj: Dict[str, Any]) -> None:
src/aletheia_forensis/toolchain/validate.py:51:        raise ToolchainManifestValidationError("ToolchainManifest must be a dict")
src/aletheia_forensis/toolchain/validate.py:55:        raise ToolchainManifestValidationError(f"Unsupported schema_version: {sv!r}")
src/aletheia_forensis/toolchain/validate.py:61:        raise ToolchainManifestValidationError(str(e)) from e
src/aletheia_forensis/toolchain/validate.py:63:    tid = obj.get("toolchain_manifest_id")
src/aletheia_forensis/toolchain/validate.py:65:        raise ToolchainManifestValidationError("toolchain_manifest_id must be 'blake3:<hex>'")
src/aletheia_forensis/toolchain/validate.py:69:        raise ToolchainManifestValidationError("policy_snapshot_id must be 'blake3:<hex>'")
src/aletheia_forensis/toolchain/validate.py:75:        raise ToolchainManifestValidationError("tools must be a list")
src/aletheia_forensis/toolchain/validate.py:78:            raise ToolchainManifestValidationError("tools entries must be objects")
src/aletheia_forensis/toolchain/validate.py:81:            raise ToolchainManifestValidationError("tools[].binary_hash must be 'blake3:<hex>'")
src/aletheia_forensis/toolchain/validate.py:84:            raise ToolchainManifestValidationError("tools[].config_hash must be 'blake3:<hex>' or null")
src/aletheia_forensis/archive/assemble.py:38:    toolchain_manifest_id: str,
src/aletheia_forensis/archive/assemble.py:40:    # Enforce snapshot + toolchain binding on resolved entries
src/aletheia_forensis/archive/assemble.py:46:        if e.toolchain_manifest_id != toolchain_manifest_id:
src/aletheia_forensis/archive/assemble.py:47:            raise ValueError("ArchiveEntry toolchain_manifest_id mismatch")
src/aletheia_forensis/archive/assemble.py:49:    # Enforce snapshot + toolchain binding on unresolved entries
src/aletheia_forensis/archive/assemble.py:55:        if e.toolchain_manifest_id != toolchain_manifest_id:
src/aletheia_forensis/archive/assemble.py:56:            raise ValueError("UnresolvedItemEntry toolchain_manifest_id mismatch")
src/aletheia_forensis/archive/assemble.py:65:        toolchain_manifest_id=toolchain_manifest_id,
src/aletheia_forensis/archive/assemble.py:73:        toolchain_manifest_id=toolchain_manifest_id,
src/aletheia_forensis/archive/assemble.py:81:        toolchain_manifest_id=toolchain_manifest_id,
src/aletheia_forensis/tests/test_correction_apply.py:24:        "toolchain_manifest_id": "blake3:" + "c" * 64,
src/aletheia_forensis/tests/test_correction_apply.py:44:        toolchain_manifest_id="blake3:" + "c" * 64,
src/aletheia_forensis/tests/test_correction_apply.py:62:        "toolchain_manifest_id": "blake3:" + "c" * 64,
src/aletheia_forensis/tests/test_correction_apply.py:73:        toolchain_manifest_id="blake3:" + "c" * 64,
src/aletheia_forensis/tests/test_correction_apply.py:106:        toolchain_manifest_id="blake3:" + "c" * 64,
src/aletheia_forensis/tests/test_correction_apply.py:124:        "toolchain_manifest_id": "blake3:" + "c" * 64,
src/aletheia_forensis/tests/test_correction_apply.py:135:        toolchain_manifest_id="blake3:" + "c" * 64,
src/aletheia_forensis/tests/test_dupe_mislabel_invariants_fuzzerlite.py:53:    toolchain_manifest_id = _fake_id("toolchain")
src/aletheia_forensis/tests/test_dupe_mislabel_invariants_fuzzerlite.py:66:        toolchain_manifest_id=toolchain_manifest_id,
src/aletheia_forensis/tests/test_dupe_mislabel_invariants_fuzzerlite.py:77:    toolchain_manifest_id = _fake_id("toolchain")
src/aletheia_forensis/tests/test_dupe_mislabel_invariants_fuzzerlite.py:90:        toolchain_manifest_id=toolchain_manifest_id,
src/aletheia_forensis/tests/test_dupe_mislabel_invariants_fuzzerlite.py:103:    toolchain_manifest_id = _fake_id("toolchain")
src/aletheia_forensis/tests/test_dupe_mislabel_invariants_fuzzerlite.py:116:        toolchain_manifest_id=toolchain_manifest_id,
src/aletheia_forensis/tests/test_dupe_mislabel_invariants_fuzzerlite.py:135:    toolchain_manifest_id = _fake_id("toolchain")
src/aletheia_forensis/tests/test_dupe_mislabel_invariants_fuzzerlite.py:169:            toolchain_manifest_id=toolchain_manifest_id,
src/aletheia_forensis/tests/test_toolchain_manifest_id.py:3:from aletheia_forensis.ids.primitives import compute_toolchain_manifest_id
src/aletheia_forensis/tests/test_toolchain_manifest_id.py:12:def test_toolchain_manifest_id_is_deterministic_for_equivalent_objects():
src/aletheia_forensis/tests/test_toolchain_manifest_id.py:14:        "schema_version": "ToolchainManifestSchema:1",
src/aletheia_forensis/tests/test_toolchain_manifest_id.py:25:    assert compute_toolchain_manifest_id(core_a) == compute_toolchain_manifest_id(core_b)
src/aletheia_forensis/tests/test_toolchain_manifest_id.py:28:def test_toolchain_manifest_id_changes_if_created_utc_is_included_in_core():
src/aletheia_forensis/tests/test_toolchain_manifest_id.py:30:        "schema_version": "ToolchainManifestSchema:1",
src/aletheia_forensis/tests/test_toolchain_manifest_id.py:38:    base = compute_toolchain_manifest_id(core)
src/aletheia_forensis/tests/test_toolchain_manifest_id.py:42:    assert compute_toolchain_manifest_id(core_with_ts) != base
src/aletheia_forensis/archive/presentation.py:14:- toolchain_manifest_id propagated for persisted artifact graph completeness
src/aletheia_forensis/archive/presentation.py:38:    toolchain_manifest_id: str
(deck@steamdeck aletheia-forensis)$ 

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
find src/aletheia_forensis/toolchain -maxdepth 3 -type f -name "*.py" -print | sort
src/aletheia_forensis/toolchain/build.py
src/aletheia_forensis/toolchain/__init__.py
src/aletheia_forensis/toolchain/manifest.py
src/aletheia_forensis/toolchain/persist.py
src/aletheia_forensis/toolchain/platform.py
src/aletheia_forensis/toolchain/schema.py
src/aletheia_forensis/toolchain/validate.py
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `f44ef3eb-ba0c-41f2-a5ca-186b9b2071fb`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

from pathlib import Path
import json

from aletheia_forensis.toolchain.build import build_toolchain_manifest
from aletheia_forensis.toolchain.persist import persist_toolchain_manifest

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")

# Use your locked policy snapshot id (from your dev_diagnosis_test output).
policy_snapshot_id = "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1"

# Minimal tool list: include at least ffprobe (you have it available) and python.
# If any binary/config hashes are unknown, set config_hash=None (allowed by validator) but binary_hash MUST be blake3.
# We'll hash the path+version material into a deterministic blake3 ourselves for dev harness use.
from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.ids.blake3 import blake3_hex  # present in repo; used elsewhere

def bh(x: dict) -> str:
    return "blake3:" + blake3_hex(canonical_json_bytes(x))

tools = [
    {
        "name": "python",
        "binary_hash": bh({"name": "python", "note": "dev_harness"}),
        "config_hash": None,
    },
    {
        "name": "ffprobe",
        "binary_hash": bh({"name": "ffprobe", "note": "dev_harness"}),
        "config_hash": None,
    },
]

manifest = build_toolchain_manifest(
    policy_snapshot_id=policy_snapshot_id,
    tools=tools,
)

out_path = persist_toolchain_manifest(
    repo_root=repo_root,
    toolchain_manifest=manifest,
)

print("toolchain_manifest_id:", manifest["toolchain_manifest_id"])
print("toolchain_manifest_path:", out_path)
PY
Traceback (most recent call last):
  File "<stdin>", line 18, in <module>
ModuleNotFoundError: No module named 'aletheia_forensis.ids.blake3'
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `fcff490a-edac-45b8-a1c4-daadbea9cbad`

(1)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
rg -n "def blake3_hex\\b|blake3_hex\\b|import blake3\\b|from blake3\\b|canonical_json_bytes\\b" src/aletheia_forensis/ids src/aletheia_forensis/util src/aletheia_forensis | head -n 200
src/aletheia_forensis/ids/primitives.py:8:import blake3
src/aletheia_forensis/ids/primitives.py:10:from aletheia_forensis.util.canonical_json import canonical_json_bytes
src/aletheia_forensis/ids/primitives.py:50:    payload = b"PolicySnapshot:v1\n" + canonical_json_bytes(policy_obj) + b"\n"
src/aletheia_forensis/ids/primitives.py:60:    payload = b"ExtractorConfig:v1\n" + canonical_json_bytes(config_obj) + b"\n"
src/aletheia_forensis/ids/primitives.py:72:      - Canonicalization is performed via `canonical_json_bytes`.
src/aletheia_forensis/ids/primitives.py:74:    payload = b"ToolchainManifest:v1\n" + canonical_json_bytes(manifest_core) + b"\n"
src/aletheia_forensis/ids/primitives.py:127:    payload = b"ExtractorManifest:v1\n" + canonical_json_bytes(manifest_obj) + b"\n"
src/aletheia_forensis/quality/persist.py:39:def _canonical_json_bytes(obj: Any) -> bytes:
src/aletheia_forensis/quality/persist.py:150:    payload_bytes = _canonical_json_bytes(quality_object)
src/aletheia_forensis/quality/object.py:8:from aletheia_forensis.core.serialization import canonical_json_bytes
src/aletheia_forensis/quality/object.py:86:        canonical_bytes = canonical_json_bytes(self._canonical_dict())
src/aletheia_forensis/runners/operator_reports.py:10:from aletheia_forensis.util.canonical_json import canonical_json_bytes
src/aletheia_forensis/runners/operator_reports.py:47:    data = canonical_json_bytes(dict(report)) + b"\n"
src/aletheia_forensis/runners/correction_apply.py:11:from aletheia_forensis.util.canonical_json import canonical_json_bytes
src/aletheia_forensis/runners/correction_apply.py:37:    return blake3_id(canonical_json_bytes(obj))
src/aletheia_forensis/runners/correction_apply.py:81:    data = canonical_json_bytes(report_obj) + b"\n"
src/aletheia_forensis/ids/primitives.py:8:import blake3
src/aletheia_forensis/ids/primitives.py:10:from aletheia_forensis.util.canonical_json import canonical_json_bytes
src/aletheia_forensis/ids/primitives.py:50:    payload = b"PolicySnapshot:v1\n" + canonical_json_bytes(policy_obj) + b"\n"
src/aletheia_forensis/ids/primitives.py:60:    payload = b"ExtractorConfig:v1\n" + canonical_json_bytes(config_obj) + b"\n"
src/aletheia_forensis/ids/primitives.py:72:      - Canonicalization is performed via `canonical_json_bytes`.
src/aletheia_forensis/ids/primitives.py:74:    payload = b"ToolchainManifest:v1\n" + canonical_json_bytes(manifest_core) + b"\n"
src/aletheia_forensis/ids/primitives.py:127:    payload = b"ExtractorManifest:v1\n" + canonical_json_bytes(manifest_obj) + b"\n"
src/aletheia_forensis/util/canonical_json.py:55:    - UTF-8 safe (via canonical_json_bytes)
src/aletheia_forensis/util/canonical_json.py:76:def canonical_json_bytes(data: Any) -> bytes:
src/aletheia_forensis/archive/ids.py:17:from blake3 import blake3
src/aletheia_forensis/archive/ids.py:19:from aletheia_forensis.util.canonical_json import canonical_json_bytes
src/aletheia_forensis/archive/ids.py:23:    data = canonical_json_bytes(payload)
src/aletheia_forensis/toolchain/persist.py:6:from aletheia_forensis.util.canonical_json import canonical_json_bytes
src/aletheia_forensis/toolchain/persist.py:50:    payload_bytes = canonical_json_bytes(toolchain_manifest)
src/aletheia_forensis/evidence/file_location_index.py:13:from aletheia_forensis.util.canonical_json import canonical_json_bytes
src/aletheia_forensis/evidence/file_location_index.py:94:        file_location_index_id = blake3_id(canonical_json_bytes(id_material))
src/aletheia_forensis/evidence/file_location_index.py:131:    data = canonical_json_bytes(index.to_dict())
src/aletheia_forensis/evidence/file_location_index.py:148:            if canonical_json_bytes(have_core) != canonical_json_bytes(want_core):
src/aletheia_forensis/tests/test_ids_primitives.py:6:from aletheia_forensis.util.canonical_json import canonical_json_bytes
src/aletheia_forensis/tests/test_ids_primitives.py:7:import blake3
src/aletheia_forensis/tests/test_ids_primitives.py:12:    cj = canonical_json_bytes(policy)
src/aletheia_forensis/tests/test_ids_primitives.py:22:    payload = b"ExtractorConfig:v1\n" + canonical_json_bytes(cfg) + b"\n"
src/aletheia_forensis/tests/test_ids_primitives.py:29:    payload = b"ExtractorManifest:v1\n" + canonical_json_bytes(manifest) + b"\n"
src/aletheia_forensis/advisory/ids.py:14:from blake3 import blake3
src/aletheia_forensis/advisory/ids.py:17:def _blake3_hex(data: bytes) -> str:
src/aletheia_forensis/advisory/ids.py:51:    return _blake3_hex(canonical_json.encode("utf-8"))
src/aletheia_forensis/identity/ids.py:7:from blake3 import blake3
src/aletheia_forensis/identity/ids.py:49:def _canonical_json_bytes(obj: Any) -> bytes:
src/aletheia_forensis/identity/ids.py:91:    material = _canonical_json_bytes(m)
src/aletheia_forensis/identity/ids.py:103:    material = _canonical_json_bytes(m)
src/aletheia_forensis/evidence/gap.py:11:from aletheia_forensis.util.canonical_json import canonical_json_bytes
src/aletheia_forensis/evidence/gap.py:57:        gap_id = blake3_id(canonical_json_bytes(material))
src/aletheia_forensis/evidence/gap.py:92:    data = canonical_json_bytes(gap.to_dict())
src/aletheia_forensis/advisory/retrieval_binding.py:14:from blake3 import blake3
src/aletheia_forensis/identity/persist.py:7:from aletheia_forensis.util.canonical_json import canonical_json_bytes
src/aletheia_forensis/identity/persist.py:94:    payload = canonical_json_bytes(dict(identity_object))
src/aletheia_forensis/identity/persist.py:118:    payload2 = canonical_json_bytes(dict(validated))
src/aletheia_forensis/evidence/location_index.py:10:from aletheia_forensis.util.canonical_json import canonical_json_bytes
src/aletheia_forensis/evidence/location_index.py:60:    import blake3 as _blake3
src/aletheia_forensis/evidence/location_index.py:61:    payload = b"FileLocationIndex:v1\n" + canonical_json_bytes(material) + b"\n"
src/aletheia_forensis/evidence/location_index.py:140:    data = canonical_json_bytes(obj) + b"\n"
src/aletheia_forensis/evidence/object.py:9:from aletheia_forensis.ids.primitives import blake3_id as blake3_hex
src/aletheia_forensis/evidence/object.py:13:from aletheia_forensis.util.canonical_json import canonical_json_bytes
src/aletheia_forensis/evidence/object.py:92:        evidence_object_id = blake3_hex(canonical_json_bytes(material))
src/aletheia_forensis/evidence/object.py:129:    data = canonical_json_bytes(obj.to_dict())
src/aletheia_forensis/tests/test_exstractor_config.py:1:import blake3
src/aletheia_forensis/tests/test_exstractor_config.py:4:from aletheia_forensis.util.canonical_json import canonical_json_bytes
src/aletheia_forensis/tests/test_exstractor_config.py:11:    payload = b"ExtractorConfig:v1\n" + canonical_json_bytes(obj) + b"\n"
src/aletheia_forensis/evidence/snapshot.py:6:from aletheia_forensis.util.canonical_json import canonical_json_bytes
src/aletheia_forensis/evidence/snapshot.py:131:    payload = b"EvidenceSnapshot:v1\n" + canonical_json_bytes(manifest_obj) + b"\n"
src/aletheia_forensis/evidence/snapshot.py:133:    import blake3 as _blake3
src/aletheia_forensis/evidence/snapshot.py:207:            canonical = canonical_json_bytes(
src/aletheia_forensis/evidence/snapshot.py:234:        atomic_write_bytes(out_path, canonical_json_bytes(record) + b"\n")
src/aletheia_forensis/tests/test_dupe_mislabel_canonical.py:1:from aletheia_forensis.dupe_mislabel.canonical import canonical_json_bytes
src/aletheia_forensis/tests/test_dupe_mislabel_canonical.py:8:    ba = canonical_json_bytes(a)
src/aletheia_forensis/tests/test_dupe_mislabel_canonical.py:9:    bb = canonical_json_bytes(b)
src/aletheia_forensis/tests/test_dupe_mislabel_canonical.py:18:    assert canonical_json_bytes(a) != canonical_json_bytes(b)
src/aletheia_forensis/tests/test_dupe_mislabel_canonical.py:23:        canonical_json_bytes({"x": float("nan")})
src/aletheia_forensis/dev_diagnosis_test.py:13:from blake3 import blake3
src/aletheia_forensis/core/serialization.py:7:def canonical_json_bytes(obj: Any) -> bytes:
src/aletheia_forensis/core/hashing.py:3:from blake3 import blake3
src/aletheia_forensis/util/canonical_json.py:55:    - UTF-8 safe (via canonical_json_bytes)
src/aletheia_forensis/util/canonical_json.py:76:def canonical_json_bytes(data: Any) -> bytes:
src/aletheia_forensis/tests/test_evidence_snapshot_min.py:1:import blake3
src/aletheia_forensis/tests/test_evidence_snapshot_min.py:7:from aletheia_forensis.util.canonical_json import canonical_json_bytes
src/aletheia_forensis/tests/test_evidence_snapshot_min.py:47:    cj = canonical_json_bytes(m1)
src/aletheia_forensis/operator/ids.py:6:from aletheia_forensis.util.canonical_json import canonical_json_bytes
src/aletheia_forensis/operator/ids.py:14:    digest = blake3_hash(canonical_json_bytes(canonical_payload))
src/aletheia_forensis/operator/ids.py:19:    digest = blake3_hash(canonical_json_bytes(canonical_payload))
src/aletheia_forensis/safety/ids.py:6:from aletheia_forensis.util.canonical_json import canonical_json_bytes
src/aletheia_forensis/safety/ids.py:13:    ID = "blake3:" + blake3_hash(canonical_json_bytes(payload))
src/aletheia_forensis/safety/ids.py:21:    data = canonical_json_bytes(payload)
src/aletheia_forensis/advisory/retrieval_ids.py:11:from blake3 import blake3
src/aletheia_forensis/advisory/retrieval_ids.py:14:def _blake3_hex(data: bytes) -> str:
src/aletheia_forensis/advisory/retrieval_ids.py:61:    return _blake3_hex(canonical.encode("utf-8"))
src/aletheia_forensis/advisory/retrieval_validate.py:14:from blake3 import blake3
src/aletheia_forensis/advisory/retrieval_validate.py:27:def _blake3_hex(data: bytes) -> str:
src/aletheia_forensis/advisory/retrieval_validate.py:170:        expected_hash = _blake3_hex(excerpt_text.encode("utf-8"))
src/aletheia_forensis/tests/test_primitives.py:9:from aletheia_forensis.util.canonical_json import canonical_json_bytes
src/aletheia_forensis/tests/test_primitives.py:14:    cid = canonical_json_bytes(policy)
src/aletheia_forensis/tests/test_primitives.py:22:    import blake3
src/aletheia_forensis/tests/test_primitives.py:30:    import blake3
src/aletheia_forensis/tests/test_primitives.py:31:    payload = b"ExtractorManifest:v1\n" + canonical_json_bytes(manifest) + b"\n"
src/aletheia_forensis/advisory/tests/test_cli.py:7:from blake3 import blake3
src/aletheia_forensis/advisory/tests/test_cli.py:50:def _blake3_hex(data: bytes) -> str:
src/aletheia_forensis/advisory/tests/test_cli.py:55:    excerpt_hash = _blake3_hex(excerpt_text.encode("utf-8"))
src/aletheia_forensis/safety/from_correction_plan.py:8:from aletheia_forensis.util.canonical_json import canonical_json_bytes
src/aletheia_forensis/safety/from_correction_plan.py:18:    payload = (prefix + "\n").encode("utf-8") + canonical_json_bytes(obj) + b"\n"
src/aletheia_forensis/advisory/tests/test_retrieval_set.py:2:from blake3 import blake3
src/aletheia_forensis/advisory/tests/test_retrieval_set.py:15:def _blake3_hex(data: bytes) -> str:
src/aletheia_forensis/advisory/tests/test_retrieval_set.py:20:    excerpt_hash = _blake3_hex(excerpt_text.encode("utf-8"))
src/aletheia_forensis/advisory/tests/test_retrieval_set.py:64:def test_excerpt_hash_must_be_valid_blake3_hex():
src/aletheia_forensis/advisory/tests/test_schema_immutability.py:14:from blake3 import blake3
src/aletheia_forensis/policy/snapshot_store.py:10:from aletheia_forensis.util.canonical_json import canonical_json_bytes
src/aletheia_forensis/policy/snapshot_store.py:88:                canonical_json_bytes(
src/aletheia_forensis/policy/snapshot_store.py:118:        record_bytes = canonical_json_bytes(record_obj) + b"\n"
src/aletheia_forensis/dupe_mislabel/ids.py:5:import blake3
src/aletheia_forensis/dupe_mislabel/ids.py:7:from .canonical import canonical_json_bytes
src/aletheia_forensis/dupe_mislabel/ids.py:22:    data = canonical_json_bytes(obj)
src/aletheia_forensis/dupe_mislabel/persist.py:9:from aletheia_forensis.util.canonical_json import canonical_json_bytes
src/aletheia_forensis/dupe_mislabel/persist.py:52:    data = canonical_json_bytes(correction_plan) + b"\n"
src/aletheia_forensis/dupe_mislabel/persist.py:65:            canonical_existing = canonical_json_bytes(existing) + b"\n"
src/aletheia_forensis/dupe_mislabel/canonical.py:11:def canonical_json_bytes(obj: Any) -> bytes:
src/aletheia_forensis/safety/scope_lock.py:6:from aletheia_forensis.util.canonical_json import canonical_json_bytes
src/aletheia_forensis/safety/scope_lock.py:44:    return "blake3:" + blake3_hash(canonical_json_bytes(payload))
src/aletheia_forensis/safety/scope_lock.py:63:    return "blake3:" + blake3_hash(canonical_json_bytes(payload))
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `cf169bd4-440d-40f7-82b3-e40c0fb63c27`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

from pathlib import Path
from blake3 import blake3

from aletheia_forensis.toolchain.build import build_toolchain_manifest
from aletheia_forensis.toolchain.persist import persist_toolchain_manifest

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
policy_snapshot_id = "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1"

def bh(tag: str) -> str:
    # Deterministic dev harness binary hash (schema requires blake3:<64hex>)
    return "blake3:" + blake3(tag.encode("utf-8")).hexdigest()

tools = [
    {"name": "python",  "binary_hash": bh("python:dev_harness"),  "config_hash": None},
    {"name": "ffprobe", "binary_hash": bh("ffprobe:dev_harness"), "config_hash": None},
]

manifest = build_toolchain_manifest(policy_snapshot_id=policy_snapshot_id, tools=tools)
out_path = persist_toolchain_manifest(repo_root=repo_root, toolchain_manifest=manifest)

print("toolchain_manifest_id:", manifest["toolchain_manifest_id"])
print("toolchain_manifest_path:", str(out_path))
PY
Traceback (most recent call last):
  File "<stdin>", line 22, in <module>
TypeError: persist_toolchain_manifest() got an unexpected keyword argument 'repo_root'
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `7584ed66-972e-4cdf-921b-579eab294e79`

(1)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

from pathlib import Path
from blake3 import blake3

from aletheia_forensis.toolchain.build import build_toolchain_manifest
from aletheia_forensis.toolchain.persist import persist_toolchain_manifest

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
evidence_store_root = repo_root / "evidence_store"

policy_snapshot_id = "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1"

def bh(tag: str) -> str:
    return "blake3:" + blake3(tag.encode("utf-8")).hexdigest()

tools = [
    {"name": "python",  "binary_hash": bh("python:dev_harness"),  "config_hash": None},
    {"name": "ffprobe", "binary_hash": bh("ffprobe:dev_harness"), "config_hash": None},
]

manifest = build_toolchain_manifest(
    policy_snapshot_id=policy_snapshot_id,
    tools=tools,
)

out_path = persist_toolchain_manifest(
    evidence_store_root=evidence_store_root,
    toolchain_manifest=manifest,
)

print("toolchain_manifest_id:", manifest["toolchain_manifest_id"])
print("toolchain_manifest_path:", str(out_path))
PY
Traceback (most recent call last):
  File "<stdin>", line 27, in <module>
TypeError: persist_toolchain_manifest() got an unexpected keyword argument 'evidence_store_root'
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `17173a6e-ec50-4a4f-9131-728af91c19af`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

from pathlib import Path
from blake3 import blake3

from aletheia_forensis.toolchain.build import build_toolchain_manifest
from aletheia_forensis.toolchain.persist import persist_toolchain_manifest

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
objects_root = repo_root / "evidence_store" / "objects" / "blake3"

policy_snapshot_id = "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1"

def bh(tag: str) -> str:
    return "blake3:" + blake3(tag.encode("utf-8")).hexdigest()

tools = [
    {"name": "python",  "binary_hash": bh("python:dev_harness"),  "config_hash": None},
    {"name": "ffprobe", "binary_hash": bh("ffprobe:dev_harness"), "config_hash": None},
]

manifest = build_toolchain_manifest(
    policy_snapshot_id=policy_snapshot_id,
    tools=tools,
)

out_path = persist_toolchain_manifest(
    objects_root,
    manifest,
)

print("toolchain_manifest_id:", manifest["toolchain_manifest_id"])
print("toolchain_manifest_path:", str(out_path))
PY
Traceback (most recent call last):
  File "<stdin>", line 27, in <module>
TypeError: persist_toolchain_manifest() takes 0 positional arguments but 2 were given
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `bc0b8076-8d3e-453b-9d60-d9d1fdc0b074`

(1)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import inspect
import aletheia_forensis.toolchain.persist as p

print("persist module:", p.__file__)
print("persist_toolchain_manifest repr:", p.persist_toolchain_manifest)
print("signature:", inspect.signature(p.persist_toolchain_manifest))
print("\nsource:\n")
print(inspect.getsource(p.persist_toolchain_manifest))
PY
persist module: /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/toolchain/persist.py
persist_toolchain_manifest repr: <function persist_toolchain_manifest at 0x7fea9c603740>
signature: (*, root_evidence_dir: 'Path', toolchain_manifest: 'Dict[str, Any]') -> 'Path'

source:

def persist_toolchain_manifest(
    *,
    root_evidence_dir: Path,
    toolchain_manifest: Dict[str, Any],
) -> Path:
    """
    Write-once, idempotent persistence.

    - Validates strict schema
    - Recomputes deterministic ID from core material (excluding created_utc)
    - Requires stored toolchain_manifest_id matches recomputed ID
    - Stores as canonical JSON bytes under:
        evidence_store/objects/blake3/<toolchain_manifest_id>.json
    - If file exists:
        - same bytes => OK (idempotent)
        - different bytes => HARD FAIL (collision)
    """
    validate_toolchain_manifest_strict(toolchain_manifest)

    # Build deterministic core for ID recomputation; exclude created_utc and id itself.
    core = toolchain_manifest_core_for_id(
        policy_snapshot_id=toolchain_manifest["policy_snapshot_id"],
        platform_fp=toolchain_manifest["platform_fingerprint"],
        tools=toolchain_manifest["tools"],
        schema_version=toolchain_manifest["schema_version"],
    )
    recomputed = compute_toolchain_manifest_id(core)
    claimed = toolchain_manifest["toolchain_manifest_id"]
    if recomputed != claimed:
        raise ToolchainManifestPersistError(
            f"Determinism mismatch: recomputed id {recomputed} != claimed id {claimed}"
        )

    payload_bytes = canonical_json_bytes(toolchain_manifest)

    out_dir = Path(root_evidence_dir) / "objects" / "blake3"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"{claimed}.json"

    if out_path.exists():
        existing = out_path.read_bytes()
        if existing == payload_bytes:
            return out_path
        raise ToolchainManifestPersistError(
            f"Collision: {out_path} exists with different bytes for id {claimed}"
        )

    # Atomic-ish: write temp then rename.
    tmp = out_path.with_suffix(out_path.suffix + ".tmp")
    tmp.write_bytes(payload_bytes)
    tmp.replace(out_path)
    return out_path

(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `6a373423-5c9f-4455-a6a8-b06dab6fa0d1`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

from pathlib import Path
from blake3 import blake3

from aletheia_forensis.toolchain.build import build_toolchain_manifest
from aletheia_forensis.toolchain.persist import persist_toolchain_manifest

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
root_evidence_dir = repo_root / "evidence_store"

policy_snapshot_id = "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1"

def bh(tag: str) -> str:
    # Deterministic dev harness binary hash (schema requires blake3:<64hex>)
    return "blake3:" + blake3(tag.encode("utf-8")).hexdigest()

tools = [
    {"name": "python",  "binary_hash": bh("python:dev_harness"),  "config_hash": None},
    {"name": "ffprobe", "binary_hash": bh("ffprobe:dev_harness"), "config_hash": None},
]

manifest = build_toolchain_manifest(policy_snapshot_id=policy_snapshot_id, tools=tools)
out_path = persist_toolchain_manifest(root_evidence_dir=root_evidence_dir, toolchain_manifest=manifest)

print(manifest["toolchain_manifest_id"])
print(str(out_path))
PY
Traceback (most recent call last):
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/toolchain/validate.py", line 59, in validate_toolchain_manifest_strict
    jsonschema.validate(instance=obj, schema=schema)
    ~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/.venv/lib/python3.13/site-packages/jsonschema/validators.py", line 1332, in validate
    raise error
jsonschema.exceptions.ValidationError: 'version_string' is a required property

Failed validating 'required' in schema['properties']['tools']['items']:
    {'type': 'object',
     'additionalProperties': False,
     'required': ['name', 'version_string', 'binary_hash'],
     'properties': {'name': {'type': 'string', 'minLength': 1},
                    'version_string': {'type': 'string', 'minLength': 1},
                    'binary_hash': {'type': 'string',
                                    'pattern': '^blake3:[0-9a-f]{64}$'},
                    'config_hash': {'type': ['string', 'null'],
                                    'pattern': '^blake3:[0-9a-f]{64}$'}}}

On instance['tools'][1]:
    {'name': 'python',
     'binary_hash': 'blake3:b1152e841162d1fffb0e458fa2b80f6922d06b92eb5e832f572f74e7ccd97df8',
     'config_hash': None}

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "<stdin>", line 24, in <module>
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/toolchain/persist.py", line 34, in persist_toolchain_manifest
    validate_toolchain_manifest_strict(toolchain_manifest)
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/toolchain/validate.py", line 61, in validate_toolchain_manifest_strict
    raise ToolchainManifestValidationError(str(e)) from e
aletheia_forensis.toolchain.validate.ToolchainManifestValidationError: 'version_string' is a required property

Failed validating 'required' in schema['properties']['tools']['items']:
    {'type': 'object',
     'additionalProperties': False,
     'required': ['name', 'version_string', 'binary_hash'],
     'properties': {'name': {'type': 'string', 'minLength': 1},
                    'version_string': {'type': 'string', 'minLength': 1},
                    'binary_hash': {'type': 'string',
                                    'pattern': '^blake3:[0-9a-f]{64}$'},
                    'config_hash': {'type': ['string', 'null'],
                                    'pattern': '^blake3:[0-9a-f]{64}$'}}}

On instance['tools'][1]:
    {'name': 'python',
     'binary_hash': 'blake3:b1152e841162d1fffb0e458fa2b80f6922d06b92eb5e832f572f74e7ccd97df8',
     'config_hash': None}
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `ffe45261-afa3-4b46-958f-dc757932839a`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from pathlib import Path
import subprocess
from blake3 import blake3

from aletheia_forensis.toolchain.build import build_toolchain_manifest
from aletheia_forensis.toolchain.persist import persist_toolchain_manifest

repo_root = Path(".").resolve()
root_evidence_dir = repo_root / "evidence_store"

policy_snapshot_id = "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1"

def version(cmd):
    return subprocess.check_output(cmd, stderr=subprocess.STDOUT).decode().strip()

def bh(tag: str) -> str:
    return "blake3:" + blake3(tag.encode()).hexdigest()

python_version = version(["python3", "--version"])
ffprobe_version = version(["ffprobe", "-version"]).splitlines()[0]

tools = [
    {
        "name": "python",
        "version_string": python_version,
        "binary_hash": bh("python:"+python_version),
        "config_hash": None,
    },
    {
        "name": "ffprobe",
        "version_string": ffprobe_version,
        "binary_hash": bh("ffprobe:"+ffprobe_version),
        "config_hash": None,
    },
]

manifest = build_toolchain_manifest(
    policy_snapshot_id=policy_snapshot_id,
    tools=tools,
)

out = persist_toolchain_manifest(
    root_evidence_dir=root_evidence_dir,
    toolchain_manifest=manifest,
)

print("toolchain_manifest_id:", manifest["toolchain_manifest_id"])
print("persisted_at:", out)
PY
toolchain_manifest_id: blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6
persisted_at: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3/blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6.json
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `ab55ab98-ef02-4de4-a36e-35f238ded7a4`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis pipeline \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1 \
  --evidence-snapshot-id blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec \
  --toolchain-manifest-id blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6
{
  "dry_run_report_path": "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/correction_dry_run/blake3/blake3_1392044912ef04d96bc526d64cec70203192cf692755fc714bdbb804a098dabd.json",
  "plan_id": "blake3:40fd61884e56aeeb912314aabc1c77e94493b37c012a2ec61d59c8166fd70c87",
  "plan_path": "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/plans/correction_plans/blake3/blake3_40fd61884e56aeeb912314aabc1c77e94493b37c012a2ec61d59c8166fd70c87.json"
}
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `cf5c1d51-cde6-4a32-928e-b1e1f7aaee55`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
python3 - <<'PY'
import json
from pathlib import Path

plan_path = Path("evidence_store/plans/correction_plans/blake3/blake3_40fd61884e56aeeb912314aabc1c77e94493b37c012a2ec61d59c8166fd70c87.json")
dry_path  = Path("evidence_store/reports/correction_dry_run/blake3/blake3_1392044912ef04d96bc526d64cec70203192cf692755fc714bdbb804a098dabd.json")

plan = json.loads(plan_path.read_text(encoding="utf-8"))
dry  = json.loads(dry_path.read_text(encoding="utf-8"))

print("PLAN")
print("  plan_id:", plan.get("plan_id"))
pis = plan.get("plan_items") or []
print("  plan_items_len:", len(pis))
for i, it in enumerate(pis[:25], 1):
    print(f"  item{i}: action_type={it.get('action_type')} target_file_id={it.get('target_file_id')}"
          f" dup_ids={len(it.get('duplicate_object_ids') or [])} mislabel_ids={len(it.get('mislabel_object_ids') or [])}")

print("\nDRY RUN")
print("  artifact_id:", dry.get("artifact_id"))
print("  stop_state:", dry.get("stop_state"))
print("  approval_request_allowed:", dry.get("approval_request_allowed"))
wh = dry.get("would_happen") or []
print("  would_happen_len:", len(wh))
for i, a in enumerate(wh[:25], 1):
    print(f"  act{i}: action={a.get('action')} reversible={a.get('reversible')} targets={len(a.get('target_ids') or [])}"
          f" notes={a.get('notes')}")
PY
PLAN
  plan_id: blake3:40fd61884e56aeeb912314aabc1c77e94493b37c012a2ec61d59c8166fd70c87
  plan_items_len: 0

DRY RUN
  artifact_id: blake3:1392044912ef04d96bc526d64cec70203192cf692755fc714bdbb804a098dabd
  stop_state: RESOLVED
  approval_request_allowed: False
  would_happen_len: 1
  act1: action=NO_OP reversible=True targets=1 notes=NO_VALID_PLAN_ITEMS
(deck@steamdeck aletheia-forensis)$ 
