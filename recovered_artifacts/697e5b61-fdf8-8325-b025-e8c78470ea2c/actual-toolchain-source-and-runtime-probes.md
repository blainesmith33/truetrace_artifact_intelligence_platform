# User supplied actual tree/import/source and ToolchainManifest runtime probes

Historical source recovery, 2026-12-15. Raw: `TrueTrace/Aletheia Forensis b_ The Reel Forensics Engine – Project Index_697e5b61-fdf8-8325-b025-e8c78470ea2c.raw.json` (blob `f2a22740674ddd441b38b0634c16a8a7921464be`); Markdown blob `8dbb37cf2a8f3003b11a54cac8d24519d685c9d4`. Historical evidence only, not new authorization or runtime certification.

## Source user message `3f720dee-d9a7-4885-a773-30eb05c247c7`

(deck@steamdeck aletheia-forensis)$ # if you use pyproject entrypoints
cat pyproject.toml | sed -n '1,220p' | rg -n "scripts|entry-points|console_scripts" -n

# look for a dedicated cli module
find src/aletheia_forensis -maxdepth 3 -type f \( -iname "*cli*.py" -o -iname "*main*.py" -o -iname "*orchestrator*.py" -o -iname "*pipeline*.py" \) -print
cat: pyproject.toml: No such file or directory
src/aletheia_forensis/tests/test_dupe_mislabel_integration_pipeline.py
(deck@steamdeck aletheia-forensis)$ # list runners
find src/aletheia_forensis -maxdepth 2 -type f -path "*/runners/*" -print

# search for a module that imports multiple subsystems
rg -n "from aletheia_forensis\.(evidence|identity|quality|dupe_mislabel)" src/aletheia_forensis
src/aletheia_forensis/runners/__init__.py
src/aletheia_forensis/runners/quality_snapshot.py
src/aletheia_forensis/dev_smoke.py
8:from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot
10:from aletheia_forensis.evidence.object import EvidenceObject, persist_evidence_object_immutable
11:from aletheia_forensis.evidence.gap import EvidenceGap, persist_evidence_gap_immutable

src/aletheia_forensis/identity/build.py
6:from aletheia_forensis.identity.ids import (
10:from aletheia_forensis.identity.object import (
14:from aletheia_forensis.identity.ids import InvalidObjectError

src/aletheia_forensis/identity/object.py
6:from aletheia_forensis.identity.ids import (

src/aletheia_forensis/runners/quality_snapshot.py
28:    from aletheia_forensis.quality.build import build_quality_object  # type: ignore
29:    from aletheia_forensis.quality.persist import persist_quality_object  # type: ignore

src/aletheia_forensis/dev_smoke_quality.py
3:from aletheia_forensis.quality.build import build_quality_object
4:from aletheia_forensis.quality.schema import QUALITY_SCHEMA_VERSION

src/aletheia_forensis/tests/test_dupe_mislabel_requirements_stop_states.py
1:from aletheia_forensis.dupe_mislabel.duplicate_cluster import (

src/aletheia_forensis/tests/test_dupe_mislabel_ids.py
1:from aletheia_forensis.dupe_mislabel.ids import blake3_id_from_obj

src/aletheia_forensis/tests/test_dupe_mislabel_invariants_fuzzerlite.py
4:from aletheia_forensis.dupe_mislabel.duplicate_cluster import (
20:from aletheia_forensis.dupe_mislabel.ids import blake3_id_from_obj

src/aletheia_forensis/tests/test_identity_object_invariants.py
4:from aletheia_forensis.identity.object import (
8:from aletheia_forensis.identity.ids import (

src/aletheia_forensis/tests/test_dupe_mislabel_integration_pipeline.py
1:from aletheia_forensis.dupe_mislabel.duplicate_cluster import (
7:from aletheia_forensis.dupe_mislabel.correction_plan import (

src/aletheia_forensis/tests/test_quality_object_schema_v1.py
3:from aletheia_forensis.quality.build import build_quality_object
4:from aletheia_forensis.quality.validate import validate_quality_object_strict
5:from aletheia_forensis.quality.schema import QUALITY_SCHEMA_VERSION

src/aletheia_forensis/tests/test_quality_pq_unknown_minimum_evidence.py
3:from aletheia_forensis.quality.pq import derive_pq
4:from aletheia_forensis.quality.enums import PQLevel

src/aletheia_forensis/tests/test_quality_compare_min.py
3:from aletheia_forensis.quality.compare import ComparableQuality, compare_quality
4:from aletheia_forensis.quality.enums import PQLevel, ComparisonOutcome

src/aletheia_forensis/tests/test_evidence_snapshot_persist_min.py
4:from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot

src/aletheia_forensis/tests/test_evidence_object.py
3:from aletheia_forensis.evidence.object import EvidenceObject, persist_evidence_object_immutable

src/aletheia_forensis/tests/test_evidence_gap.py
3:from aletheia_forensis.evidence.gap import EvidenceGap, persist_evidence_gap_immutable

src/aletheia_forensis/tests/test_dupe_mislabel_validate_strict.py
1:from aletheia_forensis.dupe_mislabel.validate import (

src/aletheia_forensis/tests/test_quality_persist.py
8:from aletheia_forensis.quality.persist import (

src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py
1:from aletheia_forensis.dupe_mislabel.duplicate_object import (
8:from aletheia_forensis.dupe_mislabel.duplicate_cluster import (

src/aletheia_forensis/tests/test_quality_build_min.py
3:from aletheia_forensis.quality.build import build_quality_object
4:from aletheia_forensis.quality.enums import PQLevel, SafetyDisposition
5:from aletheia_forensis.quality.errors import PolicyPenaltyConfigError

src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_object.py
1:from aletheia_forensis.dupe_mislabel.duplicate_object import (

src/aletheia_forensis/tests/test_quality_pq_monotonicity.py
5:from aletheia_forensis.quality.pq import derive_pq
6:from aletheia_forensis.quality.enums import PQLevel
7:from aletheia_forensis.quality.errors import PQMonotonicityViolation

src/aletheia_forensis/tests/test_identity_object_build.py
4:from aletheia_forensis.identity.build import build_identity_object
5:from aletheia_forensis.identity.object import (
9:from aletheia_forensis.identity.ids import IDENTITY_OBJECT_SCHEMA_V1

src/aletheia_forensis/tests/test_quality_compare_build_min.py
3:from aletheia_forensis.quality.compare_build import compare_quality_objects
4:from aletheia_forensis.quality.enums import PQLevel, SafetyDisposition, ComparisonOutcome
5:from aletheia_forensis.quality.object import QualityObject
6:from aletheia_forensis.quality.schema import QUALITY_SCHEMA_VERSION

src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan_invariants.py
1:from aletheia_forensis.dupe_mislabel.correction_plan import (
7:from aletheia_forensis.dupe_mislabel.ids import blake3_id_from_obj

src/aletheia_forensis/tests/test_dupe_mislabel_schema_required_fields.py
3:from aletheia_forensis.dupe_mislabel.validate import validate_artifact

src/aletheia_forensis/tests/test_evidence_snapshot_min.py
3:from aletheia_forensis.evidence.snapshot import (

src/aletheia_forensis/tests/test_identity_ids.py
5:from aletheia_forensis.identity.ids import (

src/aletheia_forensis/tests/test_dupe_mislabel_tier3_hardening.py
1:from aletheia_forensis.dupe_mislabel.duplicate_cluster import (

src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py
1:from aletheia_forensis.dupe_mislabel.correction_plan import (

src/aletheia_forensis/tests/test_dupe_mislabel_canonical.py
1:from aletheia_forensis.dupe_mislabel.canonical import canonical_json_bytes

src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py
3:from aletheia_forensis.dupe_mislabel.validate import validate_artifact
4:from aletheia_forensis.dupe_mislabel.duplicate_cluster import (
10:from aletheia_forensis.dupe_mislabel.correction_plan import (

src/aletheia_forensis/tests/test_quality_ec_min.py
5:from aletheia_forensis.quality.ec import compute_ec
6:from aletheia_forensis.quality.errors import PolicyPenaltyConfigError

src/aletheia_forensis/tests/test_dupe_mislabel_determinism_shuffle.py
4:from aletheia_forensis.dupe_mislabel.duplicate_cluster import (
(deck@steamdeck aletheia-forensis)$ # is there a manifest object/schema/persist module?
rg -n "ToolchainManifest|toolchain_manifest_id|manifest_id" src/aletheia_forensis

# do all persist funcs require it explicitly?
rg -n "def persist_.*\(.*toolchain_manifest_id" -S src/aletheia_forensis

# spot-check that persist hard-fails without it (no optional / default)
rg -n "toolchain_manifest_id.*(Optional|None|default|= None)" -S src/aletheia_forensis
src/aletheia_forensis/dupe_mislabel/schemas/duplicate_object.schema.json
12:    "toolchain_manifest_id",
30:    "toolchain_manifest_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

src/aletheia_forensis/dupe_mislabel/mislabel_object.py
100:    toolchain_manifest_id: str,
214:        "toolchain_manifest_id": toolchain_manifest_id,

src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py
102:    toolchain_manifest_id: str,
235:            "toolchain_manifest_id": toolchain_manifest_id,

src/aletheia_forensis/dupe_mislabel/schemas/correction_plan.schema.json
13:    "toolchain_manifest_id",
35:    "toolchain_manifest_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

src/aletheia_forensis/dupe_mislabel/duplicate_object.py
136:    toolchain_manifest_id: str,
288:        "toolchain_manifest_id": toolchain_manifest_id,

src/aletheia_forensis/dupe_mislabel/schemas/duplicate_cluster.schema.json
12:    "toolchain_manifest_id",
32:    "toolchain_manifest_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

src/aletheia_forensis/dupe_mislabel/correction_plan.py
61:    toolchain_manifest_id: str,
135:        "toolchain_manifest_id": toolchain_manifest_id,

src/aletheia_forensis/dupe_mislabel/schemas/mislabel_object.schema.json
12:    "toolchain_manifest_id",
30:    "toolchain_manifest_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

src/aletheia_forensis/tests/test_dupe_mislabel_requirements_stop_states.py
46:        toolchain_manifest_id=_fake_id("toolchain"),
86:        toolchain_manifest_id=_fake_id("toolchain"),

src/aletheia_forensis/tests/test_dupe_mislabel_invariants_fuzzerlite.py
53:    toolchain_manifest_id = _fake_id("toolchain")
66:        toolchain_manifest_id=toolchain_manifest_id,
77:    toolchain_manifest_id = _fake_id("toolchain")
90:        toolchain_manifest_id=toolchain_manifest_id,
103:    toolchain_manifest_id = _fake_id("toolchain")
116:        toolchain_manifest_id=toolchain_manifest_id,
135:    toolchain_manifest_id = _fake_id("toolchain")
169:            toolchain_manifest_id=toolchain_manifest_id,

src/aletheia_forensis/tests/test_dupe_mislabel_integration_pipeline.py
29:    toolchain_manifest_id = _fake_id("toolchain")
45:        toolchain_manifest_id=toolchain_manifest_id,
52:        toolchain_manifest_id=toolchain_manifest_id,
79:        toolchain_manifest_id=toolchain_manifest_id,
88:        toolchain_manifest_id=toolchain_manifest_id,

src/aletheia_forensis/tests/test_dupe_mislabel_validate_strict.py
40:        "toolchain_manifest_id": _fake_id("t"),

src/aletheia_forensis/tests/test_dupe_mislabel_schema_required_fields.py
16:        "toolchain_manifest_id": "blake3:" + ("2" * 64),

src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py
19:            toolchain_manifest_id=_fake_id("t"),
33:            toolchain_manifest_id=_fake_id("t"),
49:            toolchain_manifest_id=_fake_id("t"),
86:        toolchain_manifest_id=t,
93:        toolchain_manifest_id=t,

src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_object.py
24:        toolchain_manifest_id=_fake_id("t"),
40:        toolchain_manifest_id=_fake_id("t"),
55:        toolchain_manifest_id=_fake_id("t"),
71:        toolchain_manifest_id=_fake_id("t"),
88:        toolchain_manifest_id=_fake_id("t"),
105:        toolchain_manifest_id=_fake_id("t"),

src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py
29:        policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
34:        policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
42:        toolchain_manifest_id=t,
60:        policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
66:        policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
75:        toolchain_manifest_id=t,
94:        policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
100:        policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
107:        policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
126:        toolchain_manifest_id=t,
147:        policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
152:        policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
157:        policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
166:        toolchain_manifest_id=t,

src/aletheia_forensis/tests/test_dupe_mislabel_tier3_hardening.py
43:    toolchain_manifest_id = _fake_id("toolchain")
64:        toolchain_manifest_id=toolchain_manifest_id,
77:        toolchain_manifest_id=toolchain_manifest_id,
95:    toolchain_manifest_id = _fake_id("toolchain")
118:        toolchain_manifest_id=toolchain_manifest_id,
144:    toolchain_manifest_id = _fake_id("toolchain")
166:        toolchain_manifest_id=toolchain_manifest_id,

src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py
48:            toolchain_manifest_id=_fake_id("t"),
67:            toolchain_manifest_id=_fake_id("t"),
85:            toolchain_manifest_id=_fake_id("t"),
103:            toolchain_manifest_id=_fake_id("t"),
121:            toolchain_manifest_id=_fake_id("t"),
143:        toolchain_manifest_id=_fake_id("t"),

src/aletheia_forensis/tests/test_dupe_mislabel_determinism_shuffle.py
73:    toolchain_manifest_id = _fake_id("toolchain")
122:        toolchain_manifest_id=toolchain_manifest_id,
137:            toolchain_manifest_id=toolchain_manifest_id,
147:    toolchain_manifest_id = _fake_id("toolchain")
175:        toolchain_manifest_id=toolchain_manifest_id,
189:            toolchain_manifest_id=toolchain_manifest_id,

src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan_invariants.py
21:    toolchain_manifest_id = _fake_id("toolchain")
42:        toolchain_manifest_id=toolchain_manifest_id,
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `da1eb41e-3022-4a30-84e6-76509ae94cac`

(1)(deck@steamdeck aletheia-forensis)$ ls -la
find . -maxdepth 2 -type f -iname "setup.py" -o -iname "setup.cfg" -o -iname "pyproject.toml"
total 40
drwxr-xr-x 9 deck deck 4096 Jan 27 16:58 .
drwxr-xr-x 8 deck deck 4096 Jan 24 11:48 ..
drwxr-xr-x 3 deck deck 4096 Jan 24 12:00 config
drwxr-xr-x 8 deck deck 4096 Jan 31 08:10 evidence_store
drwxr-xr-x 3 deck deck 4096 Jan 24 11:55 logs
drwxr-xr-x 3 deck deck 4096 Jan 27 16:53 .pytest_cache
-rw-r--r-- 1 deck deck   79 Jan 27 16:58 pytest.ini
drwxr-xr-x 3 deck deck 4096 Jan 26 16:58 src
drwxr-xr-x 5 deck deck 4096 Jan 26 17:55 .venv
drwxr-xr-x 3 deck deck 4096 Jan 24 11:52 work
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `57897de8-fb44-4991-b48e-fae2fd8c7124`

(deck@steamdeck aletheia-forensis)$ rg -n "toolchain_manifest" src/aletheia_forensis | head -n 50
find src/aletheia_forensis -maxdepth 2 -type d -iname "toolchain*" -print
src/aletheia_forensis/dupe_mislabel/schemas/duplicate_object.schema.json:12:    "toolchain_manifest_id",
src/aletheia_forensis/dupe_mislabel/schemas/duplicate_object.schema.json:30:    "toolchain_manifest_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
src/aletheia_forensis/dupe_mislabel/schemas/correction_plan.schema.json:13:    "toolchain_manifest_id",
src/aletheia_forensis/dupe_mislabel/schemas/correction_plan.schema.json:35:    "toolchain_manifest_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
src/aletheia_forensis/dupe_mislabel/schemas/duplicate_cluster.schema.json:12:    "toolchain_manifest_id",
src/aletheia_forensis/dupe_mislabel/schemas/duplicate_cluster.schema.json:32:    "toolchain_manifest_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
src/aletheia_forensis/dupe_mislabel/schemas/mislabel_object.schema.json:12:    "toolchain_manifest_id",
src/aletheia_forensis/dupe_mislabel/schemas/mislabel_object.schema.json:30:    "toolchain_manifest_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py:102:    toolchain_manifest_id: str,
src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py:235:            "toolchain_manifest_id": toolchain_manifest_id,
src/aletheia_forensis/dupe_mislabel/duplicate_object.py:136:    toolchain_manifest_id: str,
src/aletheia_forensis/dupe_mislabel/duplicate_object.py:288:        "toolchain_manifest_id": toolchain_manifest_id,
src/aletheia_forensis/dupe_mislabel/mislabel_object.py:100:    toolchain_manifest_id: str,
src/aletheia_forensis/dupe_mislabel/mislabel_object.py:214:        "toolchain_manifest_id": toolchain_manifest_id,
src/aletheia_forensis/dupe_mislabel/correction_plan.py:61:    toolchain_manifest_id: str,
src/aletheia_forensis/dupe_mislabel/correction_plan.py:135:        "toolchain_manifest_id": toolchain_manifest_id,
src/aletheia_forensis/tests/test_dupe_mislabel_requirements_stop_states.py:46:        toolchain_manifest_id=_fake_id("toolchain"),
src/aletheia_forensis/tests/test_dupe_mislabel_requirements_stop_states.py:86:        toolchain_manifest_id=_fake_id("toolchain"),
src/aletheia_forensis/tests/test_dupe_mislabel_validate_strict.py:40:        "toolchain_manifest_id": _fake_id("t"),
src/aletheia_forensis/tests/test_dupe_mislabel_schema_required_fields.py:16:        "toolchain_manifest_id": "blake3:" + ("2" * 64),
src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py:29:        policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py:34:        policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py:42:        toolchain_manifest_id=t,
src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py:60:        policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py:66:        policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py:75:        toolchain_manifest_id=t,
src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py:94:        policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py:100:        policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py:107:        policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py:126:        toolchain_manifest_id=t,
src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py:147:        policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py:152:        policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py:157:        policy_snapshot_id=p, evidence_snapshot_id=e, toolchain_manifest_id=t,
src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py:166:        toolchain_manifest_id=t,
src/aletheia_forensis/tests/test_dupe_mislabel_integration_pipeline.py:29:    toolchain_manifest_id = _fake_id("toolchain")
src/aletheia_forensis/tests/test_dupe_mislabel_integration_pipeline.py:45:        toolchain_manifest_id=toolchain_manifest_id,
src/aletheia_forensis/tests/test_dupe_mislabel_integration_pipeline.py:52:        toolchain_manifest_id=toolchain_manifest_id,
src/aletheia_forensis/tests/test_dupe_mislabel_integration_pipeline.py:79:        toolchain_manifest_id=toolchain_manifest_id,
src/aletheia_forensis/tests/test_dupe_mislabel_integration_pipeline.py:88:        toolchain_manifest_id=toolchain_manifest_id,
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py:19:            toolchain_manifest_id=_fake_id("t"),
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py:33:            toolchain_manifest_id=_fake_id("t"),
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py:49:            toolchain_manifest_id=_fake_id("t"),
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py:86:        toolchain_manifest_id=t,
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py:93:        toolchain_manifest_id=t,
src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_object.py:24:        toolchain_manifest_id=_fake_id("t"),
src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_object.py:40:        toolchain_manifest_id=_fake_id("t"),
src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_object.py:55:        toolchain_manifest_id=_fake_id("t"),
src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_object.py:71:        toolchain_manifest_id=_fake_id("t"),
src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_object.py:88:        toolchain_manifest_id=_fake_id("t"),
src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_object.py:105:        toolchain_manifest_id=_fake_id("t"),
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `3b114fd0-0795-464b-8c60-504b7189da5a`

(deck@steamdeck aletheia-forensis)$ rg -n "canonical_json_bytes|blake3_id_from_obj" src/aletheia_forensis | head -n 50
rg -n "schema_version.*Schema:1|SCHEMA_VERSION" src/aletheia_forensis | head -n 50
src/aletheia_forensis/core/serialization.py:7:def canonical_json_bytes(obj: Any) -> bytes:
src/aletheia_forensis/dupe_mislabel/ids.py:7:from .canonical import canonical_json_bytes
src/aletheia_forensis/dupe_mislabel/ids.py:18:def blake3_id_from_obj(obj: Any) -> str:
src/aletheia_forensis/dupe_mislabel/ids.py:22:    data = canonical_json_bytes(obj)
src/aletheia_forensis/quality/persist.py:27:def _canonical_json_bytes(obj: Any) -> bytes:
src/aletheia_forensis/quality/persist.py:135:    payload_bytes = _canonical_json_bytes(quality_object)
src/aletheia_forensis/dupe_mislabel/mislabel_object.py:8:from .ids import blake3_id_from_obj
src/aletheia_forensis/dupe_mislabel/mislabel_object.py:240:    mislabel_object_id = blake3_id_from_obj(core_for_id)
src/aletheia_forensis/quality/object.py:8:from aletheia_forensis.core.serialization import canonical_json_bytes
src/aletheia_forensis/quality/object.py:72:        canonical_bytes = canonical_json_bytes(self._canonical_dict())
src/aletheia_forensis/dupe_mislabel/correction_plan.py:7:from .ids import blake3_id_from_obj
src/aletheia_forensis/dupe_mislabel/correction_plan.py:124:        item_id = blake3_id_from_obj(item_core)
src/aletheia_forensis/dupe_mislabel/correction_plan.py:150:    plan_hash = blake3_id_from_obj(core_for_hash_id)
src/aletheia_forensis/dupe_mislabel/indentity_scope.py:6:from .ids import blake3_id_from_obj
src/aletheia_forensis/dupe_mislabel/indentity_scope.py:75:    scope_key = blake3_id_from_obj(
src/aletheia_forensis/dupe_mislabel/canonical.py:11:def canonical_json_bytes(obj: Any) -> bytes:
src/aletheia_forensis/tests/test_dupe_mislabel_ids.py:1:from aletheia_forensis.dupe_mislabel.ids import blake3_id_from_obj
src/aletheia_forensis/tests/test_dupe_mislabel_ids.py:4:def test_blake3_id_from_obj_is_deterministic_for_equivalent_objects():
src/aletheia_forensis/tests/test_dupe_mislabel_ids.py:8:    ida = blake3_id_from_obj(a)
src/aletheia_forensis/tests/test_dupe_mislabel_ids.py:9:    idb = blake3_id_from_obj(b)
src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py:8:from .ids import blake3_id_from_obj
src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py:272:        cluster_id = blake3_id_from_obj(core)
src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py:324:                cluster_id = blake3_id_from_obj(core)
src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py:346:                new_id = blake3_id_from_obj(core)
src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py:383:            cluster_id = blake3_id_from_obj(core)
src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py:415:        new_id = blake3_id_from_obj(core)
src/aletheia_forensis/tests/test_ids_primitives.py:6:from aletheia_forensis.util.canonical_json import canonical_json_bytes
src/aletheia_forensis/tests/test_ids_primitives.py:12:    cj = canonical_json_bytes(policy)
src/aletheia_forensis/tests/test_ids_primitives.py:22:    payload = b"ExtractorConfig:v1\n" + canonical_json_bytes(cfg) + b"\n"
src/aletheia_forensis/tests/test_ids_primitives.py:29:    payload = b"ExtractorManifest:v1\n" + canonical_json_bytes(manifest) + b"\n"
src/aletheia_forensis/dupe_mislabel/duplicate_object.py:7:from .ids import blake3_id_from_obj
src/aletheia_forensis/dupe_mislabel/duplicate_object.py:126:    scope_key = blake3_id_from_obj(
src/aletheia_forensis/dupe_mislabel/duplicate_object.py:300:    duplicate_object_id = blake3_id_from_obj(core_for_id)
src/aletheia_forensis/tests/test_exstractor_config.py:4:from aletheia_forensis.util.canonical_json import canonical_json_bytes
src/aletheia_forensis/tests/test_exstractor_config.py:11:    payload = b"ExtractorConfig:v1\n" + canonical_json_bytes(obj) + b"\n"
src/aletheia_forensis/identity/ids.py:49:def _canonical_json_bytes(obj: Any) -> bytes:
src/aletheia_forensis/identity/ids.py:91:    material = _canonical_json_bytes(m)
src/aletheia_forensis/identity/ids.py:103:    material = _canonical_json_bytes(m)
src/aletheia_forensis/evidence/gap.py:11:from aletheia_forensis.util.canonical_json import canonical_json_bytes
src/aletheia_forensis/evidence/gap.py:57:        gap_id = blake3_id(canonical_json_bytes(material))
src/aletheia_forensis/evidence/gap.py:92:    data = canonical_json_bytes(gap.to_dict())
src/aletheia_forensis/tests/test_dupe_mislabel_canonical.py:1:from aletheia_forensis.dupe_mislabel.canonical import canonical_json_bytes
src/aletheia_forensis/tests/test_dupe_mislabel_canonical.py:4:def test_canonical_json_bytes_is_deterministic_for_dict_key_order():
src/aletheia_forensis/tests/test_dupe_mislabel_canonical.py:8:    ba = canonical_json_bytes(a)
src/aletheia_forensis/tests/test_dupe_mislabel_canonical.py:9:    bb = canonical_json_bytes(b)
src/aletheia_forensis/tests/test_dupe_mislabel_canonical.py:15:def test_canonical_json_bytes_preserves_list_order():
src/aletheia_forensis/tests/test_dupe_mislabel_canonical.py:18:    assert canonical_json_bytes(a) != canonical_json_bytes(b)
src/aletheia_forensis/tests/test_dupe_mislabel_canonical.py:21:def test_canonical_json_bytes_rejects_nan():
src/aletheia_forensis/tests/test_dupe_mislabel_canonical.py:23:        canonical_json_bytes({"x": float("nan")})
src/aletheia_forensis/policy/snapshot_store.py:10:from aletheia_forensis.util.canonical_json import canonical_json_bytes
src/aletheia_forensis/dev_smoke.py:27:        schema_version="PolicySnapshotSchema:1",
src/aletheia_forensis/dev_smoke.py:33:        "schema_version": "ExtractorProvenanceSchema:1",
src/aletheia_forensis/dupe_mislabel/schemas/duplicate_object.schema.json:25:    "schema_version": { "const": "DuplicateObjectSchema:1" },
src/aletheia_forensis/dupe_mislabel/schemas/correction_plan.schema.json:22:    "schema_version": { "const": "CorrectionPlanSchema:1" },
src/aletheia_forensis/provenance/extractor_config.py:8:SUPPORTED_EXTRACTOR_CONFIG_SCHEMA_VERSIONS = {"ExtractorConfigSchema:1"}
src/aletheia_forensis/provenance/extractor_config.py:22:        "schema_version": "ExtractorConfigSchema:1",
src/aletheia_forensis/provenance/extractor_config.py:45:        if sv not in SUPPORTED_EXTRACTOR_CONFIG_SCHEMA_VERSIONS:
src/aletheia_forensis/quality/build.py:9:from .schema import QUALITY_SCHEMA_VERSION
src/aletheia_forensis/quality/build.py:45:        schema_version=QUALITY_SCHEMA_VERSION,
src/aletheia_forensis/quality/schema.py:1:QUALITY_SCHEMA_VERSION = "QualityObjectSchema:1"
src/aletheia_forensis/dupe_mislabel/schemas/duplicate_cluster.schema.json:27:    "schema_version": { "const": "DuplicateClusterSchema:1" },
src/aletheia_forensis/provenance/extractor_provenance.py:8:SUPPORTED_EXTRACTOR_PROVENANCE_SCHEMA_VERSIONS = {"ExtractorProvenanceSchema:1"}
src/aletheia_forensis/provenance/extractor_provenance.py:33:        "schema_version": "ExtractorProvenanceSchema:1",
src/aletheia_forensis/provenance/extractor_provenance.py:61:        if sv not in SUPPORTED_EXTRACTOR_PROVENANCE_SCHEMA_VERSIONS:
src/aletheia_forensis/provenance/extractor_provenance.py:110:        schema_version: str = "ExtractorProvenanceSchema:1",
src/aletheia_forensis/provenance/extractor_provenance.py:117:        if schema_version not in SUPPORTED_EXTRACTOR_PROVENANCE_SCHEMA_VERSIONS:
src/aletheia_forensis/quality/errors.py:12:    code = "SCHEMA_VERSION_UNSUPPORTED"
src/aletheia_forensis/quality/object.py:10:from .schema import QUALITY_SCHEMA_VERSION
src/aletheia_forensis/quality/object.py:35:        if schema_version != QUALITY_SCHEMA_VERSION:
src/aletheia_forensis/dupe_mislabel/schemas/mislabel_object.schema.json:25:    "schema_version": { "const": "MislabelObjectSchema:1" },
src/aletheia_forensis/dupe_mislabel/mislabel_object.py:211:        "schema_version": "MislabelObjectSchema:1",
src/aletheia_forensis/dupe_mislabel/validate.py:69:    if schema_version == "CorrectionPlanSchema:1":
src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py:232:            "schema_version": "DuplicateClusterSchema:1",
src/aletheia_forensis/dupe_mislabel/correction_plan.py:132:        "schema_version": "CorrectionPlanSchema:1",
src/aletheia_forensis/dupe_mislabel/duplicate_object.py:285:        "schema_version": "DuplicateObjectSchema:1",
src/aletheia_forensis/tests/test_ids_primitives.py:21:    cfg = {"schema_version": "ExtractorConfigSchema:1", "settings": {}}
src/aletheia_forensis/tests/test_quality_object_schema_v1.py:5:from aletheia_forensis.quality.schema import QUALITY_SCHEMA_VERSION
src/aletheia_forensis/tests/test_quality_object_schema_v1.py:66:        "schema_version": QUALITY_SCHEMA_VERSION,
src/aletheia_forensis/dev_smoke_quality.py:4:from aletheia_forensis.quality.schema import QUALITY_SCHEMA_VERSION
src/aletheia_forensis/dev_smoke_quality.py:60:        "schema_version": QUALITY_SCHEMA_VERSION,
src/aletheia_forensis/identity/ids.py:17:SUPPORTED_IDENTITY_OBJECT_SCHEMA_VERSIONS = {IDENTITY_OBJECT_SCHEMA_V1}
src/aletheia_forensis/identity/ids.py:18:SUPPORTED_CUT_DESCRIPTOR_SCHEMA_VERSIONS = {CUT_DESCRIPTOR_SCHEMA_V1}
src/aletheia_forensis/identity/ids.py:89:    _require_schema_version(m, supported=SUPPORTED_CUT_DESCRIPTOR_SCHEMA_VERSIONS, what="cut_descriptor")
src/aletheia_forensis/identity/ids.py:101:    _require_schema_version(m, supported=SUPPORTED_IDENTITY_OBJECT_SCHEMA_VERSIONS, what="identity_object")
src/aletheia_forensis/evidence/gap.py:13:SCHEMA_VERSION = "1.0"
src/aletheia_forensis/evidence/gap.py:49:            "schema_version": SCHEMA_VERSION,
src/aletheia_forensis/evidence/gap.py:60:            schema_version=SCHEMA_VERSION,
src/aletheia_forensis/tests/test_extractor_provenance.py:8:    cfg = ExtractorConfig(schema_version="ExtractorConfigSchema:1", settings={})
src/aletheia_forensis/tests/test_extractor_provenance.py:19:    cfg = ExtractorConfig(schema_version="ExtractorConfigSchema:1", settings={})
src/aletheia_forensis/tests/test_exstractor_config.py:8:    cfg = ExtractorConfig(schema_version="ExtractorConfigSchema:1", settings={})
src/aletheia_forensis/evidence/snapshot.py:54:        if e["schema_version"] != "ExtractorProvenanceSchema:1":
src/aletheia_forensis/evidence/snapshot.py:209:                    "schema_version": "EvidenceSnapshotSchema:1",
src/aletheia_forensis/evidence/snapshot.py:226:            "schema_version": "EvidenceSnapshotSchema:1",
src/aletheia_forensis/policy/snapshot_store.py:16:SUPPORTED_POLICY_SCHEMA_VERSIONS = {"PolicySnapshotSchema:1"}
src/aletheia_forensis/policy/snapshot_store.py:56:    if schema_version not in SUPPORTED_POLICY_SCHEMA_VERSIONS:
src/aletheia_forensis/tests/test_dupe_mislabel_schema_required_fields.py:9:        validate_artifact({"schema_version": "DuplicateClusterSchema:1"})
src/aletheia_forensis/tests/test_dupe_mislabel_schema_required_fields.py:13:        "schema_version": "DuplicateClusterSchema:1",
src/aletheia_forensis/tests/test_dupe_mislabel_schema_required_fields.py:36:        validate_artifact({"schema_version": "CorrectionPlanSchema:1"})
src/aletheia_forensis/evidence/object.py:15:SCHEMA_VERSION = "1.0"
src/aletheia_forensis/evidence/object.py:60:            "schema_version": SCHEMA_VERSION,
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `edda2867-3c18-42b6-b9cc-c442141deb01`

(deck@steamdeck aletheia-forensis)$ rg -n "platform_fingerprint|uname|platform\.|os\.uname|sys\.version|binary_hash|version_string" src/aletheia_forensis | head -n 80
src/aletheia_forensis/dev_smoke.py:35:        "extractor_binary_hash": "blake3:" + ("1" * 64),
src/aletheia_forensis/dev_smoke.py:36:        "extractor_binary_hash_method": "manifest_v1",
src/aletheia_forensis/dev_smoke.py:61:        extractor_binary_hash=extractor["extractor_binary_hash"],
src/aletheia_forensis/provenance/extractor_provenance.py:35:        "extractor_binary_hash": "blake3:<hex>",
src/aletheia_forensis/provenance/extractor_provenance.py:36:        "extractor_binary_hash_method": "executable_bytes|manifest_v1|wheel_bytes",
src/aletheia_forensis/provenance/extractor_provenance.py:42:    extractor_binary_hash: str
src/aletheia_forensis/provenance/extractor_provenance.py:43:    extractor_binary_hash_method: BinaryHashMethod
src/aletheia_forensis/provenance/extractor_provenance.py:50:            "extractor_binary_hash": self.extractor_binary_hash,
src/aletheia_forensis/provenance/extractor_provenance.py:51:            "extractor_binary_hash_method": self.extractor_binary_hash_method,
src/aletheia_forensis/provenance/extractor_provenance.py:66:            "extractor_binary_hash",
src/aletheia_forensis/provenance/extractor_provenance.py:67:            "extractor_binary_hash_method",
src/aletheia_forensis/provenance/extractor_provenance.py:79:        bh = obj["extractor_binary_hash"]
src/aletheia_forensis/provenance/extractor_provenance.py:81:            raise ExtractorProvenanceError("extractor_binary_hash must be 'blake3:<hex>'")
src/aletheia_forensis/provenance/extractor_provenance.py:83:        method = obj["extractor_binary_hash_method"]
src/aletheia_forensis/provenance/extractor_provenance.py:85:            raise ExtractorProvenanceError("extractor_binary_hash_method is invalid")
src/aletheia_forensis/provenance/extractor_provenance.py:97:            extractor_binary_hash=obj["extractor_binary_hash"],
src/aletheia_forensis/provenance/extractor_provenance.py:98:            extractor_binary_hash_method=obj["extractor_binary_hash_method"],
src/aletheia_forensis/provenance/extractor_provenance.py:107:        extractor_binary_hash: str,
src/aletheia_forensis/provenance/extractor_provenance.py:108:        extractor_binary_hash_method: BinaryHashMethod,
src/aletheia_forensis/provenance/extractor_provenance.py:123:        if not (isinstance(extractor_binary_hash, str) and extractor_binary_hash.startswith("blake3:")):
src/aletheia_forensis/provenance/extractor_provenance.py:124:            raise ExtractorProvenanceError("extractor_binary_hash must be 'blake3:<hex>'")
src/aletheia_forensis/provenance/extractor_provenance.py:126:        if extractor_binary_hash_method not in ("executable_bytes", "manifest_v1", "wheel_bytes"):
src/aletheia_forensis/provenance/extractor_provenance.py:127:            raise ExtractorProvenanceError("extractor_binary_hash_method is invalid")
src/aletheia_forensis/provenance/extractor_provenance.py:132:            extractor_binary_hash=extractor_binary_hash,
src/aletheia_forensis/provenance/extractor_provenance.py:133:            extractor_binary_hash_method=extractor_binary_hash_method,
src/aletheia_forensis/schema/schemas/identity_object.schema.json:171:            "required": ["binary_hash", "config_hash"],
src/aletheia_forensis/schema/schemas/identity_object.schema.json:173:              "binary_hash": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
src/aletheia_forensis/evidence/object.py:29:    extractor_binary_hash: str
src/aletheia_forensis/evidence/object.py:42:            "extractor_binary_hash": self.extractor_binary_hash,
src/aletheia_forensis/evidence/object.py:55:        extractor_binary_hash: str,
src/aletheia_forensis/evidence/object.py:65:            "extractor_binary_hash": extractor_binary_hash,
src/aletheia_forensis/evidence/object.py:79:        extractor_binary_hash: str,
src/aletheia_forensis/evidence/object.py:87:            extractor_binary_hash=extractor_binary_hash,
src/aletheia_forensis/evidence/object.py:101:            extractor_binary_hash=extractor_binary_hash,
src/aletheia_forensis/tests/test_ids_primitives.py:4:    compute_extractor_manifest_binary_hash,
src/aletheia_forensis/tests/test_ids_primitives.py:31:    assert compute_extractor_manifest_binary_hash(manifest) == expected
src/aletheia_forensis/ids/primitives.py:64:def compute_executable_binary_hash(exe_path: Path, *, chunk_size: int = 1024 * 1024) -> str:
src/aletheia_forensis/ids/primitives.py:67:      extractor_binary_hash = blake3(executable_bytes) as "blake3:<hex>"
src/aletheia_forensis/ids/primitives.py:107:def compute_extractor_manifest_binary_hash(manifest_obj: Any) -> str:
src/aletheia_forensis/ids/primitives.py:110:      extractor_binary_hash = blake3("ExtractorManifest:v1\\n" + canonical_json(manifest) + "\\n")
src/aletheia_forensis/dev_smoke_quality.py:63:        "extractor_binary_hash": _fake_id("b"),
src/aletheia_forensis/schema/schemas/evidence_object.schema.json:14:    "extractor_binary_hash",
src/aletheia_forensis/schema/schemas/evidence_object.schema.json:41:    "extractor_binary_hash": {
src/aletheia_forensis/evidence/snapshot.py:47:            "extractor_binary_hash",
src/aletheia_forensis/evidence/snapshot.py:48:            "extractor_binary_hash_method",
src/aletheia_forensis/evidence/snapshot.py:60:        _validate_id(e["extractor_binary_hash"], "extractor_binary_hash")
src/aletheia_forensis/evidence/snapshot.py:63:        method = e["extractor_binary_hash_method"]
src/aletheia_forensis/evidence/snapshot.py:65:            raise EvidenceSnapshotError("extractor_binary_hash_method invalid")
src/aletheia_forensis/evidence/snapshot.py:72:                "extractor_binary_hash": e["extractor_binary_hash"],
src/aletheia_forensis/evidence/snapshot.py:73:                "extractor_binary_hash_method": method,
src/aletheia_forensis/tests/test_identity_object_invariants.py:46:                    "binary_hash": _fake_id("f"),
src/aletheia_forensis/tests/test_identity_object_schema.py:49:                {"binary_hash": "blake3:" + "f" * 64, "config_hash": "blake3:" + "0" * 64}
src/aletheia_forensis/tests/test_identity_object_schema.py:92:            "extractors": [{"binary_hash": "blake3:" + "f" * 64, "config_hash": "blake3:" + "0" * 64}],
src/aletheia_forensis/tests/test_identity_object_schema.py:129:            "extractors": [{"binary_hash": "blake3:" + "f" * 64, "config_hash": "blake3:" + "0" * 64}],
src/aletheia_forensis/tests/test_identity_object_schema.py:166:            "extractors": [{"binary_hash": "blake3:" + "f" * 64, "config_hash": "blake3:" + "0" * 64}],
src/aletheia_forensis/tests/test_quality_compare_build_min.py:14:        "extractor_binary_hash": "blake3:" + ("b" * 64),
src/aletheia_forensis/tests/test_extractor_provenance.py:11:        extractor_binary_hash="blake3:" + "0" * 64,
src/aletheia_forensis/tests/test_extractor_provenance.py:12:        extractor_binary_hash_method="executable_bytes",
src/aletheia_forensis/tests/test_extractor_provenance.py:23:            extractor_binary_hash="blake3:" + "0" * 64,
src/aletheia_forensis/tests/test_extractor_provenance.py:24:            extractor_binary_hash_method="executable_bytes",
src/aletheia_forensis/tests/test_evidence_snapshot_min.py:18:        "extractor_binary_hash": _fake_id("0"),
src/aletheia_forensis/tests/test_evidence_snapshot_min.py:19:        "extractor_binary_hash_method": "executable_bytes",
src/aletheia_forensis/tests/test_evidence_snapshot_min.py:25:        "extractor_binary_hash": _fake_id("1"),
src/aletheia_forensis/tests/test_evidence_snapshot_min.py:26:        "extractor_binary_hash_method": "executable_bytes",
src/aletheia_forensis/tests/test_identity_ids.py:85:            "extractors": [{"binary_hash": _fake_id("f"), "config_hash": _fake_id("0")}],
src/aletheia_forensis/tests/test_identity_ids.py:126:            "extractors": [{"binary_hash": _fake_id("f"), "config_hash": _fake_id("0")}],
src/aletheia_forensis/tests/test_identity_ids.py:149:            "extractors": [{"config_hash": _fake_id("0"), "binary_hash": _fake_id("f")}],
src/aletheia_forensis/tests/test_identity_ids.py:197:            "extractors": [{"binary_hash": _fake_id("f"), "config_hash": _fake_id("0")}],
src/aletheia_forensis/tests/test_identity_object_build.py:43:                    "binary_hash": _fake_id("f"),
src/aletheia_forensis/tests/test_primitives.py:7:    compute_extractor_manifest_binary_hash,
src/aletheia_forensis/tests/test_primitives.py:28:    mh = compute_extractor_manifest_binary_hash(manifest)
src/aletheia_forensis/tests/test_quality_object_schema_v1.py:69:        "extractor_binary_hash": _fake_id("b"),
src/aletheia_forensis/tests/test_quality_build_min.py:51:        "extractor_binary_hash": "blake3:" + ("b" * 64),
src/aletheia_forensis/tests/test_evidence_object.py:11:        extractor_binary_hash="blake3:" + ("d" * 64),
src/aletheia_forensis/tests/test_evidence_object.py:19:        extractor_binary_hash="blake3:" + ("d" * 64),
src/aletheia_forensis/tests/test_evidence_object.py:32:        extractor_binary_hash="blake3:" + ("d" * 64),
src/aletheia_forensis/tests/test_evidence_snapshot_persist_min.py:15:        "extractor_binary_hash": _fake_id("0"),
src/aletheia_forensis/tests/test_evidence_snapshot_persist_min.py:16:        "extractor_binary_hash_method": "executable_bytes",
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `c98513f0-86be-42b9-aa05-a0a7cb0e2fcb`

(deck@steamdeck aletheia-forensis)$ sed -n '1,220p' src/aletheia_forensis/ids/primitives.py
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable, Tuple
import os

import blake3

from aletheia_forensis.util.canonical_json import canonical_json_bytes

BLAKE3_PREFIX = "blake3:"


def blake3_id(data: bytes) -> str:
    """
    Return a canonical, prefixed blake3 identifier string: "blake3:<hex>".
    """
    return f"{BLAKE3_PREFIX}{blake3.blake3(data).hexdigest()}"


def compute_file_id(path: Path, *, chunk_size: int = 1024 * 1024) -> Tuple[str, int]:
    """
    Locked definition:
      file_id == file_hash (authoritative)
      file_id = "blake3:" + hex(blake3(file_bytes))

    Returns: (file_id, byte_size)
    """
    h = blake3.blake3()
    size = 0

    with path.open("rb") as f:
        while True:
            chunk = f.read(chunk_size)
            if not chunk:
                break
            size += len(chunk)
            h.update(chunk)

    return f"{BLAKE3_PREFIX}{h.hexdigest()}", size


def compute_policy_snapshot_id(policy_obj: Any) -> str:
    """
    Locked definition:
      policy_snapshot_id = blake3("PolicySnapshot:v1\\n" + canonical_json(policy) + "\\n")
      as "blake3:<hex>"
    """
    payload = b"PolicySnapshot:v1\n" + canonical_json_bytes(policy_obj) + b"\n"
    return blake3_id(payload)


def compute_extractor_config_hash(config_obj: Any) -> str:
    """
    Locked definition:
      extractor_config_hash = blake3("ExtractorConfig:v1\\n" + canonical_json(config) + "\\n")
      as "blake3:<hex>"
    """
    payload = b"ExtractorConfig:v1\n" + canonical_json_bytes(config_obj) + b"\n"
    return blake3_id(payload)


def compute_executable_binary_hash(exe_path: Path, *, chunk_size: int = 1024 * 1024) -> str:
    """
    Locked definition (external tools):
      extractor_binary_hash = blake3(executable_bytes) as "blake3:<hex>"
    """
    h = blake3.blake3()
    with exe_path.open("rb") as f:
        while True:
            chunk = f.read(chunk_size)
            if not chunk:
                break
            h.update(chunk)
    return f"{BLAKE3_PREFIX}{h.hexdigest()}"


@dataclass(frozen=True)
class ManifestFileEntry:
    path: str  # repo-relative POSIX path (deterministic)
    hash: str  # "blake3:<hex>"


def compute_extractor_manifest(root: Path, files: Iterable[Path]) -> dict:
    """
    Locked fallback (Phase 2):
      manifest = {"files":[{"path": "...", "hash":"blake3:..."}, ...]}
    Rules:
      - path is repo-relative to root
      - path uses POSIX separators
      - entries sorted lexicographically by path
    """
    root = root.resolve()
    entries: list[ManifestFileEntry] = []

    for p in files:
        rp = p.resolve()
        rel = rp.relative_to(root).as_posix()
        fid, _size = compute_file_id(rp)
        entries.append(ManifestFileEntry(path=rel, hash=fid))

    entries.sort(key=lambda e: e.path)
    return {"files": [{"path": e.path, "hash": e.hash} for e in entries]}


def compute_extractor_manifest_binary_hash(manifest_obj: Any) -> str:
    """
    Locked fallback:
      extractor_binary_hash = blake3("ExtractorManifest:v1\\n" + canonical_json(manifest) + "\\n")
      as "blake3:<hex>"
    """
    payload = b"ExtractorManifest:v1\n" + canonical_json_bytes(manifest_obj) + b"\n"
    return blake3_id(payload)


def list_repo_files(root: Path, *, include_suffixes: Tuple[str, ...] = (".py",)) -> list[Path]:
    """
    Deterministic file listing helper for manifest hashing (Phase 2).
    - deterministic walk order
    - deterministic output ordering
    """
    root = root.resolve()
    out: list[Path] = []

    for dirpath, dirnames, filenames in os.walk(root):
        dirnames.sort()
        filenames.sort()
        for fn in filenames:
            p = Path(dirpath) / fn
            if include_suffixes and p.suffix not in include_suffixes:
                continue
            out.append(p)

    out.sort(key=lambda p: p.resolve().relative_to(root).as_posix())
    return out
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `074a0cd1-faad-4512-b631-3b8cd6fa142d`

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable, Tuple
import os

import blake3

from aletheia_forensis.util.canonical_json import canonical_json_bytes

BLAKE3_PREFIX = "blake3:"


def blake3_id(data: bytes) -> str:
    """
    Return a canonical, prefixed blake3 identifier string: "blake3:<hex>".
    """
    return f"{BLAKE3_PREFIX}{blake3.blake3(data).hexdigest()}"


def compute_file_id(path: Path, *, chunk_size: int = 1024 * 1024) -> Tuple[str, int]:
    """
    Locked definition:
      file_id == file_hash (authoritative)
      file_id = "blake3:" + hex(blake3(file_bytes))

    Returns: (file_id, byte_size)
    """
    h = blake3.blake3()
    size = 0

    with path.open("rb") as f:
        while True:
            chunk = f.read(chunk_size)
            if not chunk:
                break
            size += len(chunk)
            h.update(chunk)

    return f"{BLAKE3_PREFIX}{h.hexdigest()}", size


def compute_policy_snapshot_id(policy_obj: Any) -> str:
    """
    Locked definition:
      policy_snapshot_id = blake3("PolicySnapshot:v1\\n" + canonical_json(policy) + "\\n")
      as "blake3:<hex>"
    """
    payload = b"PolicySnapshot:v1\n" + canonical_json_bytes(policy_obj) + b"\n"
    return blake3_id(payload)


def compute_extractor_config_hash(config_obj: Any) -> str:
    """
    Locked definition:
      extractor_config_hash = blake3("ExtractorConfig:v1\\n" + canonical_json(config) + "\\n")
      as "blake3:<hex>"
    """
    payload = b"ExtractorConfig:v1\n" + canonical_json_bytes(config_obj) + b"\n"
    return blake3_id(payload)


def compute_executable_binary_hash(exe_path: Path, *, chunk_size: int = 1024 * 1024) -> str:
    """
    Locked definition (external tools):
      extractor_binary_hash = blake3(executable_bytes) as "blake3:<hex>"
    """
    h = blake3.blake3()
    with exe_path.open("rb") as f:
        while True:
            chunk = f.read(chunk_size)
            if not chunk:
                break
            h.update(chunk)
    return f"{BLAKE3_PREFIX}{h.hexdigest()}"


@dataclass(frozen=True)
class ManifestFileEntry:
    path: str  # repo-relative POSIX path (deterministic)
    hash: str  # "blake3:<hex>"


def compute_extractor_manifest(root: Path, files: Iterable[Path]) -> dict:
    """
    Locked fallback (Phase 2):
      manifest = {"files":[{"path": "...", "hash":"blake3:..."}, ...]}
    Rules:
      - path is repo-relative to root
      - path uses POSIX separators
      - entries sorted lexicographically by path
    """
    root = root.resolve()
    entries: list[ManifestFileEntry] = []

    for p in files:
        rp = p.resolve()
        rel = rp.relative_to(root).as_posix()
        fid, _size = compute_file_id(rp)
        entries.append(ManifestFileEntry(path=rel, hash=fid))

    entries.sort(key=lambda e: e.path)
    return {"files": [{"path": e.path, "hash": e.hash} for e in entries]}


def compute_extractor_manifest_binary_hash(manifest_obj: Any) -> str:
    """
    Locked fallback:
      extractor_binary_hash = blake3("ExtractorManifest:v1\\n" + canonical_json(manifest) + "\\n")
      as "blake3:<hex>"
    """
    payload = b"ExtractorManifest:v1\n" + canonical_json_bytes(manifest_obj) + b"\n"
    return blake3_id(payload)


def list_repo_files(root: Path, *, include_suffixes: Tuple[str, ...] = (".py",)) -> list[Path]:
    """
    Deterministic file listing helper for manifest hashing (Phase 2).
    - deterministic walk order
    - deterministic output ordering
    """
    root = root.resolve()
    out: list[Path] = []

    for dirpath, dirnames, filenames in os.walk(root):
        dirnames.sort()
        filenames.sort()
        for fn in filenames:
            p = Path(dirpath) / fn
            if include_suffixes and p.suffix not in include_suffixes:
                continue
            out.append(p)

    out.sort(key=lambda p: p.resolve().relative_to(root).as_posix())
    return out

please fix and give me a full replacement

---

## Source user message `f9d63e25-ba02-48bc-a6b3-2b7d4c568286`

(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/python -m pytest -q
............................................................................................................ [100%]
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `c32131dd-0cca-414e-b930-b479956560eb`

I HAVE created all these files

---

## Source user message `c2136f37-916c-46c4-8c15-098d6339f6af`

(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/python -m pytest -q
............................................................................................................ [100%]
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `2497bb43-0025-4b69-964c-eec5c0a55692`

(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/python -m pytest -q
............................................................................................................ [ 95%]
.FFF.                                                                                                        [100%]
===================================================== FAILURES =====================================================
____________________________ test_toolchain_manifest_persist_write_once_and_idempotent _____________________________

obj = {'created_utc': '2026-01-31T00:00:00Z', 'platform_fingerprint': {'arch': 'x86_64', 'kernel': 'k', 'os': 'Linux'}, 'pol...:pppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppp', 'schema_version': 'ToolchainManifestSchema:1', ...}

    def validate_toolchain_manifest_strict(obj: Dict[str, Any]) -> None:
        """
        Strict validation:
        - unknown schema_version hard-fails
        - JSON Schema validation enforced
        - required IDs must match blake3:<hex> pattern
        """
        if not isinstance(obj, dict):
            raise ToolchainManifestValidationError("ToolchainManifest must be a dict")
    
        sv = obj.get("schema_version")
        if sv not in SUPPORTED_TOOLCHAIN_MANIFEST_SCHEMA_VERSIONS:
            raise ToolchainManifestValidationError(f"Unsupported schema_version: {sv!r}")
    
        schema = _load_schema()
        try:
>           jsonschema.validate(instance=obj, schema=schema)

src/aletheia_forensis/toolchain/validate.py:59: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

instance = {'created_utc': '2026-01-31T00:00:00Z', 'platform_fingerprint': {'arch': 'x86_64', 'kernel': 'k', 'os': 'Linux'}, 'pol...:pppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppp', 'schema_version': 'ToolchainManifestSchema:1', ...}
schema = {'$schema': 'https://json-schema.org/draft/2020-12/schema', 'additionalProperties': False, 'properties': {'created_utc...['schema_version', 'toolchain_manifest_id', 'created_utc', 'platform_fingerprint', 'tools', 'policy_snapshot_id'], ...}
cls = <class 'jsonschema.validators.Draft202012Validator'>, args = (), kwargs = {}
validator = Draft202012Validator(schema={'$schema': 'https://json...020-12/schema', 'additionalProperties': False, 'properties': {...olchain_manifest_id', 'created_utc', 'platform_fingerprint', 'tools', 'policy_snapshot_id'], ...}, format_checker=None)
error = <ValidationError: "'blake3:pppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppp' does not match '^blake3:[0-9a-f]{64}$'">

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
E           jsonschema.exceptions.ValidationError: 'blake3:pppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppp' does not match '^blake3:[0-9a-f]{64}$'
E           
E           Failed validating 'pattern' in schema['properties']['policy_snapshot_id']:
E               {'type': 'string', 'pattern': '^blake3:[0-9a-f]{64}$'}
E           
E           On instance['policy_snapshot_id']:
E               'blake3:pppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppp'

.venv/lib/python3.13/site-packages/jsonschema/validators.py:1332: ValidationError

The above exception was the direct cause of the following exception:

    def test_toolchain_manifest_persist_write_once_and_idempotent():
        m = build_toolchain_manifest(
            policy_snapshot_id=_fake_id("p"),
            tools=[{"name": "ffprobe", "version_string": "1", "binary_hash": _fake_id("b"), "config_hash": None}],
            platform_fp={"os": "Linux", "kernel": "k", "arch": "x86_64"},
            created_utc="2026-01-31T00:00:00Z",
        )
    
        with tempfile.TemporaryDirectory() as td:
            root = Path(td) / "evidence_store"
>           p1 = persist_toolchain_manifest(root_evidence_dir=root, toolchain_manifest=m)
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src/aletheia_forensis/tests/test_toolchain_manifest_persist.py:26: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/toolchain/persist.py:34: in persist_toolchain_manifest
    validate_toolchain_manifest_strict(toolchain_manifest)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

obj = {'created_utc': '2026-01-31T00:00:00Z', 'platform_fingerprint': {'arch': 'x86_64', 'kernel': 'k', 'os': 'Linux'}, 'pol...:pppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppp', 'schema_version': 'ToolchainManifestSchema:1', ...}

    def validate_toolchain_manifest_strict(obj: Dict[str, Any]) -> None:
        """
        Strict validation:
        - unknown schema_version hard-fails
        - JSON Schema validation enforced
        - required IDs must match blake3:<hex> pattern
        """
        if not isinstance(obj, dict):
            raise ToolchainManifestValidationError("ToolchainManifest must be a dict")
    
        sv = obj.get("schema_version")
        if sv not in SUPPORTED_TOOLCHAIN_MANIFEST_SCHEMA_VERSIONS:
            raise ToolchainManifestValidationError(f"Unsupported schema_version: {sv!r}")
    
        schema = _load_schema()
        try:
            jsonschema.validate(instance=obj, schema=schema)
        except jsonschema.ValidationError as e:
>           raise ToolchainManifestValidationError(str(e)) from e
E           aletheia_forensis.toolchain.validate.ToolchainManifestValidationError: 'blake3:pppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppp' does not match '^blake3:[0-9a-f]{64}$'
E           
E           Failed validating 'pattern' in schema['properties']['policy_snapshot_id']:
E               {'type': 'string', 'pattern': '^blake3:[0-9a-f]{64}$'}
E           
E           On instance['policy_snapshot_id']:
E               'blake3:pppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppp'

src/aletheia_forensis/toolchain/validate.py:61: ToolchainManifestValidationError
_______________________ test_toolchain_manifest_persist_collision_different_bytes_hard_fails _______________________

obj = {'created_utc': '2026-01-31T00:00:00Z', 'platform_fingerprint': {'arch': 'x86_64', 'kernel': 'k', 'os': 'Linux'}, 'pol...:pppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppp', 'schema_version': 'ToolchainManifestSchema:1', ...}

    def validate_toolchain_manifest_strict(obj: Dict[str, Any]) -> None:
        """
        Strict validation:
        - unknown schema_version hard-fails
        - JSON Schema validation enforced
        - required IDs must match blake3:<hex> pattern
        """
        if not isinstance(obj, dict):
            raise ToolchainManifestValidationError("ToolchainManifest must be a dict")
    
        sv = obj.get("schema_version")
        if sv not in SUPPORTED_TOOLCHAIN_MANIFEST_SCHEMA_VERSIONS:
            raise ToolchainManifestValidationError(f"Unsupported schema_version: {sv!r}")
    
        schema = _load_schema()
        try:
>           jsonschema.validate(instance=obj, schema=schema)

src/aletheia_forensis/toolchain/validate.py:59: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

instance = {'created_utc': '2026-01-31T00:00:00Z', 'platform_fingerprint': {'arch': 'x86_64', 'kernel': 'k', 'os': 'Linux'}, 'pol...:pppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppp', 'schema_version': 'ToolchainManifestSchema:1', ...}
schema = {'$schema': 'https://json-schema.org/draft/2020-12/schema', 'additionalProperties': False, 'properties': {'created_utc...['schema_version', 'toolchain_manifest_id', 'created_utc', 'platform_fingerprint', 'tools', 'policy_snapshot_id'], ...}
cls = <class 'jsonschema.validators.Draft202012Validator'>, args = (), kwargs = {}
validator = Draft202012Validator(schema={'$schema': 'https://json...020-12/schema', 'additionalProperties': False, 'properties': {...olchain_manifest_id', 'created_utc', 'platform_fingerprint', 'tools', 'policy_snapshot_id'], ...}, format_checker=None)
error = <ValidationError: "'blake3:pppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppp' does not match '^blake3:[0-9a-f]{64}$'">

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
E           jsonschema.exceptions.ValidationError: 'blake3:pppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppp' does not match '^blake3:[0-9a-f]{64}$'
E           
E           Failed validating 'pattern' in schema['properties']['policy_snapshot_id']:
E               {'type': 'string', 'pattern': '^blake3:[0-9a-f]{64}$'}
E           
E           On instance['policy_snapshot_id']:
E               'blake3:pppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppp'

.venv/lib/python3.13/site-packages/jsonschema/validators.py:1332: ValidationError

The above exception was the direct cause of the following exception:

    def test_toolchain_manifest_persist_collision_different_bytes_hard_fails():
        m1 = build_toolchain_manifest(
            policy_snapshot_id=_fake_id("p"),
            tools=[{"name": "ffprobe", "version_string": "1", "binary_hash": _fake_id("b"), "config_hash": None}],
            platform_fp={"os": "Linux", "kernel": "k", "arch": "x86_64"},
            created_utc="2026-01-31T00:00:00Z",
        )
    
        # Same core => same ID, but different created_utc => different bytes => collision.
        m2 = dict(m1)
        m2["created_utc"] = "2026-01-31T00:00:01Z"
    
        with tempfile.TemporaryDirectory() as td:
            root = Path(td) / "evidence_store"
>           persist_toolchain_manifest(root_evidence_dir=root, toolchain_manifest=m1)

src/aletheia_forensis/tests/test_toolchain_manifest_persist.py:46: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/toolchain/persist.py:34: in persist_toolchain_manifest
    validate_toolchain_manifest_strict(toolchain_manifest)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

obj = {'created_utc': '2026-01-31T00:00:00Z', 'platform_fingerprint': {'arch': 'x86_64', 'kernel': 'k', 'os': 'Linux'}, 'pol...:pppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppp', 'schema_version': 'ToolchainManifestSchema:1', ...}

    def validate_toolchain_manifest_strict(obj: Dict[str, Any]) -> None:
        """
        Strict validation:
        - unknown schema_version hard-fails
        - JSON Schema validation enforced
        - required IDs must match blake3:<hex> pattern
        """
        if not isinstance(obj, dict):
            raise ToolchainManifestValidationError("ToolchainManifest must be a dict")
    
        sv = obj.get("schema_version")
        if sv not in SUPPORTED_TOOLCHAIN_MANIFEST_SCHEMA_VERSIONS:
            raise ToolchainManifestValidationError(f"Unsupported schema_version: {sv!r}")
    
        schema = _load_schema()
        try:
            jsonschema.validate(instance=obj, schema=schema)
        except jsonschema.ValidationError as e:
>           raise ToolchainManifestValidationError(str(e)) from e
E           aletheia_forensis.toolchain.validate.ToolchainManifestValidationError: 'blake3:pppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppp' does not match '^blake3:[0-9a-f]{64}$'
E           
E           Failed validating 'pattern' in schema['properties']['policy_snapshot_id']:
E               {'type': 'string', 'pattern': '^blake3:[0-9a-f]{64}$'}
E           
E           On instance['policy_snapshot_id']:
E               'blake3:pppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppp'

src/aletheia_forensis/toolchain/validate.py:61: ToolchainManifestValidationError
__________________________ test_toolchain_manifest_strict_validate_accepts_valid_manifest __________________________

obj = {'created_utc': '2026-01-31T00:00:00Z', 'platform_fingerprint': {'arch': 'x86_64', 'kernel': 'k', 'os': 'Linux'}, 'pol...:pppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppp', 'schema_version': 'ToolchainManifestSchema:1', ...}

    def validate_toolchain_manifest_strict(obj: Dict[str, Any]) -> None:
        """
        Strict validation:
        - unknown schema_version hard-fails
        - JSON Schema validation enforced
        - required IDs must match blake3:<hex> pattern
        """
        if not isinstance(obj, dict):
            raise ToolchainManifestValidationError("ToolchainManifest must be a dict")
    
        sv = obj.get("schema_version")
        if sv not in SUPPORTED_TOOLCHAIN_MANIFEST_SCHEMA_VERSIONS:
            raise ToolchainManifestValidationError(f"Unsupported schema_version: {sv!r}")
    
        schema = _load_schema()
        try:
>           jsonschema.validate(instance=obj, schema=schema)

src/aletheia_forensis/toolchain/validate.py:59: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

instance = {'created_utc': '2026-01-31T00:00:00Z', 'platform_fingerprint': {'arch': 'x86_64', 'kernel': 'k', 'os': 'Linux'}, 'pol...:pppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppp', 'schema_version': 'ToolchainManifestSchema:1', ...}
schema = {'$schema': 'https://json-schema.org/draft/2020-12/schema', 'additionalProperties': False, 'properties': {'created_utc...['schema_version', 'toolchain_manifest_id', 'created_utc', 'platform_fingerprint', 'tools', 'policy_snapshot_id'], ...}
cls = <class 'jsonschema.validators.Draft202012Validator'>, args = (), kwargs = {}
validator = Draft202012Validator(schema={'$schema': 'https://json...020-12/schema', 'additionalProperties': False, 'properties': {...olchain_manifest_id', 'created_utc', 'platform_fingerprint', 'tools', 'policy_snapshot_id'], ...}, format_checker=None)
error = <ValidationError: "'blake3:pppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppp' does not match '^blake3:[0-9a-f]{64}$'">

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
E           jsonschema.exceptions.ValidationError: 'blake3:pppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppp' does not match '^blake3:[0-9a-f]{64}$'
E           
E           Failed validating 'pattern' in schema['properties']['policy_snapshot_id']:
E               {'type': 'string', 'pattern': '^blake3:[0-9a-f]{64}$'}
E           
E           On instance['policy_snapshot_id']:
E               'blake3:pppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppp'

.venv/lib/python3.13/site-packages/jsonschema/validators.py:1332: ValidationError

The above exception was the direct cause of the following exception:

    def test_toolchain_manifest_strict_validate_accepts_valid_manifest():
        m = build_toolchain_manifest(
            policy_snapshot_id=_fake_id("p"),
            tools=[{"name": "ffprobe", "version_string": "1", "binary_hash": _fake_id("b"), "config_hash": None}],
            platform_fp={"os": "Linux", "kernel": "k", "arch": "x86_64"},
            created_utc="2026-01-31T00:00:00Z",
        )
>       validate_toolchain_manifest_strict(m)

src/aletheia_forensis/tests/test_toolchain_manifest_schema_v1.py:20: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

obj = {'created_utc': '2026-01-31T00:00:00Z', 'platform_fingerprint': {'arch': 'x86_64', 'kernel': 'k', 'os': 'Linux'}, 'pol...:pppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppp', 'schema_version': 'ToolchainManifestSchema:1', ...}

    def validate_toolchain_manifest_strict(obj: Dict[str, Any]) -> None:
        """
        Strict validation:
        - unknown schema_version hard-fails
        - JSON Schema validation enforced
        - required IDs must match blake3:<hex> pattern
        """
        if not isinstance(obj, dict):
            raise ToolchainManifestValidationError("ToolchainManifest must be a dict")
    
        sv = obj.get("schema_version")
        if sv not in SUPPORTED_TOOLCHAIN_MANIFEST_SCHEMA_VERSIONS:
            raise ToolchainManifestValidationError(f"Unsupported schema_version: {sv!r}")
    
        schema = _load_schema()
        try:
            jsonschema.validate(instance=obj, schema=schema)
        except jsonschema.ValidationError as e:
>           raise ToolchainManifestValidationError(str(e)) from e
E           aletheia_forensis.toolchain.validate.ToolchainManifestValidationError: 'blake3:pppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppp' does not match '^blake3:[0-9a-f]{64}$'
E           
E           Failed validating 'pattern' in schema['properties']['policy_snapshot_id']:
E               {'type': 'string', 'pattern': '^blake3:[0-9a-f]{64}$'}
E           
E           On instance['policy_snapshot_id']:
E               'blake3:pppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppp'

src/aletheia_forensis/toolchain/validate.py:61: ToolchainManifestValidationError
============================================= short test summary info ==============================================
FAILED src/aletheia_forensis/tests/test_toolchain_manifest_persist.py::test_toolchain_manifest_persist_write_once_and_idempotent - aletheia_forensis.toolchain.validate.ToolchainManifestValidationError: 'blake3:pppppppppppppppppppppppppppppppp...
FAILED src/aletheia_forensis/tests/test_toolchain_manifest_persist.py::test_toolchain_manifest_persist_collision_different_bytes_hard_fails - aletheia_forensis.toolchain.validate.ToolchainManifestValidationError: 'blake3:pppppppppppppppppppppppppppppppp...
FAILED src/aletheia_forensis/tests/test_toolchain_manifest_schema_v1.py::test_toolchain_manifest_strict_validate_accepts_valid_manifest - aletheia_forensis.toolchain.validate.ToolchainManifestValidationError: 'blake3:pppppppppppppppppppppppppppppppp...
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `47beacdd-1d50-4e9d-a943-45ffb26fabbd`

(1)(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/python -m pytest -q
............................................................................................................ [ 94%]
......                                                                                                       [100%]
(deck@steamdeck aletheia-forensis)$ 
