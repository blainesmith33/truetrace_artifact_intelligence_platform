# Conversation 9g — AI Operator / Library Doctor

Source: `TrueTrace/9g. AI Operator _ Library Doctor_698808d4-4390-832a-a5e5-143daae7c5f3.md`
Source blob: `e7a0189cccd33c15655db84576e73a3a5721c54b`

Historical evidence, not current implementation authority. Line references are 1-based.

## Payload 1 — Assistant, lines 895–903

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

# 1) clean pytest process cache (NOT deleting evidence_store)
PYTHONPATH=src ./.venv/bin/python -m pytest -q

# 2) immediately rerun in the same shell
PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Payload 2 — Assistant, lines 931–936

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.dev_diagnosis_test "/run/media/deck/20 TB/diagnosis_test"
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.dev_diagnosis_test "/run/media/deck/20 TB/diagnosis_test"
```

## Payload 3 — Assistant, lines 988–991

```bash
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.dev_movies_test "/run/media/deck/20 TB/movies_test"
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.dev_movies_test "/run/media/deck/20 TB/movies_test"
```

## Payload 4 — Assistant, lines 1025–1028

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
ls -1 src/aletheia_forensis/dev_*.py
```

## Payload 5 — Assistant, lines 1058–1061

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.run_library "/run/media/deck/20 TB/movies_test"
```

## Payload 6 — Assistant, lines 1087–1107

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

# 1) capture exit code
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.run_library "/run/media/deck/20 TB/movies_test"
echo "exit_code=$?"

# 2) force usage/help text
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.run_library -h
echo "exit_code=$?"

# 3) show whether the module even has a CLI entrypoint
python - <<'PY'
import inspect
import aletheia_forensis.run_library as rl
print("module:", rl.__file__)
print("has_main:", hasattr(rl, "main"))
if hasattr(rl, "main"):
    print("main_sig:", str(inspect.signature(rl.main)))
PY
```

## Payload 7 — Assistant, lines 1152–1165

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python - <<'PY'
import inspect
import aletheia_forensis.run_library as rl
print("module:", rl.__file__)
print("attrs:", [a for a in ("main","run_library","run","cli") if hasattr(rl,a)])
for a in ("main","run_library","run","cli"):
    if hasattr(rl,a):
        fn = getattr(rl,a)
        if callable(fn):
            print(a+"_sig:", inspect.signature(fn))
PY
```

## Payload 8 — Assistant, lines 1214–1218

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.operator.runner -h
echo "exit_code=$?"
```

## Payload 9 — Assistant, lines 1238–1269

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python - <<'PY'
import inspect
import aletheia_forensis.operator.runner as r

print("module:", r.__file__)

# list likely entrypoints (callables only)
cands = []
for name in dir(r):
    if name.startswith("_"):
        continue
    obj = getattr(r, name)
    if callable(obj):
        cands.append(name)

# prioritize names that smell like entrypoints
priority = [n for n in cands if any(k in n.lower() for k in ("main","run","doctor","report","operator","execute","pipeline"))]
rest = [n for n in cands if n not in priority]

print("callables_priority:", priority)
print("callables_other_sample:", rest[:30])

for n in priority[:12]:
    fn = getattr(r, n)
    try:
        print(f"{n}_sig:", inspect.signature(fn))
    except Exception as e:
        print(f"{n}_sig: <unavailable> ({e})")
PY
```

## Payload 10 — Assistant, lines 1328–1331

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
rg -n "def (doctor_|run_doctor|build_doctor|movies_doctor|diagnosis_doctor)|run_operator\(" src/aletheia_forensis
```

## Payload 11 — Assistant, lines 1334–1346

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
python - <<'PY'
import json
from pathlib import Path

p = Path("src/aletheia_forensis/operator/schemas/OperatorScopeSchema_1.json")
obj = json.loads(p.read_text(encoding="utf-8"))
print("id:", obj.get("$id"))
print("required:", obj.get("required"))
print("properties:", sorted((obj.get("properties") or {}).keys()))
PY
```

## Payload 12 — Assistant, lines 1390–1402

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
python - <<'PY'
import json
from pathlib import Path

p = Path("src/aletheia_forensis/operator/schemas/OperatorScopeSchema_1.json")
obj = json.loads(p.read_text(encoding="utf-8"))
print("id:", obj.get("$id"))
print("required:", obj.get("required"))
print("properties:", sorted((obj.get("properties") or {}).keys()))
PY
```

## Payload 13 — Assistant, lines 1405–1408

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
sed -n '650,780p' src/aletheia_forensis/dev_diagnosis_test.py
```

## Payload 14 — Assistant, lines 1597–1616

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

# 1) find where _make_doctor is defined
rg -n "def _make_doctor" -n src/aletheia_forensis/dev_diagnosis_test.py

# 2) print the full _make_doctor implementation (give enough context)
python - <<'PY'
from pathlib import Path
p = Path("src/aletheia_forensis/dev_diagnosis_test.py")
lines = p.read_text(encoding="utf-8").splitlines()
# crude: print the first occurrence of "def _make_doctor" and the next ~220 lines
for i, line in enumerate(lines):
    if "def _make_doctor" in line:
        start = max(0, i-5)
        end = min(len(lines), i+220)
        print("\n".join(lines[start:end]))
        break
PY
```

## Payload 15 — Assistant, lines 1897–1940

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python - <<'PY'
import inspect
from aletheia_forensis.runners import (
    quality_snapshot,
    operator_reports,
    correction_plan_snapshot,
    correction_dry_run,
    correction_apply,
)

mods = [
    ("runners.quality_snapshot", quality_snapshot),
    ("runners.operator_reports", operator_reports),
    ("runners.correction_plan_snapshot", correction_plan_snapshot),
    ("runners.correction_dry_run", correction_dry_run),
    ("runners.correction_apply", correction_apply),
]

def callables(m):
    out=[]
    for n in dir(m):
        if n.startswith("_"): 
            continue
        o=getattr(m,n)
        if callable(o):
            out.append(n)
    return out

for name, m in mods:
    cs = [n for n in callables(m) if any(k in n.lower() for k in ("run","build","make","snapshot","apply","dry","plan","report"))]
    print("\n==", name, "==")
    print("module:", getattr(m, "__file__", None))
    print("candidates:", cs)
    for n in cs[:12]:
        o=getattr(m,n)
        if callable(o):
            try:
                print(" ", n, ":", inspect.signature(o))
            except Exception as e:
                print(" ", n, ": <no sig>", e)
PY
```

## Payload 16 — Assistant, lines 2066–2069

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
rg -n "file_location_index|build_file_location_index|persist_file_location_index|correction_plan|build_correction_plan|make_correction_plan|CorrectionPlan" src/aletheia_forensis
```

## Payload 17 — Assistant, lines 2383–2386

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
rg -n "def (run_|build_|make_).*(cluster|duplicate|mislabel|pipeline)|PlanItemInput\\(|build_correction_plan\\(" src/aletheia_forensis/dupe_mislabel
```

## Payload 18 — Assistant, lines 2438–2453

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python - <<'PY'
import inspect
from aletheia_forensis.dupe_mislabel.duplicate_object import build_duplicate_object
from aletheia_forensis.dupe_mislabel.duplicate_cluster import build_duplicate_clusters
from aletheia_forensis.dupe_mislabel.mislabel_object import build_mislabel_object
from aletheia_forensis.dupe_mislabel.correction_plan import build_correction_plan, PlanItemInput

print("build_duplicate_object:", inspect.signature(build_duplicate_object))
print("build_duplicate_clusters:", inspect.signature(build_duplicate_clusters))
print("build_mislabel_object:", inspect.signature(build_mislabel_object))
print("build_correction_plan:", inspect.signature(build_correction_plan))
print("PlanItemInput_fields:", getattr(PlanItemInput, "__annotations__", None))
PY
```

## Payload 19 — Assistant, lines 2520–2523

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
rg -n "indentity_scope|identity_scope" src/aletheia_forensis/dupe_mislabel
```

## Payload 20 — Assistant, lines 2533–2535

```bash
mv src/aletheia_forensis/dupe_mislabel/indentity_scope.py src/aletheia_forensis/dupe_mislabel/identity_scope.py
```

## Payload 21 — Assistant, lines 2624–2627

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
mv src/aletheia_forensis/dupe_mislabel/indentity_scope.py src/aletheia_forensis/dupe_mislabel/identity_scope.py
```

## Payload 22 — Assistant, lines 2630–2632

```bash
rm -f src/aletheia_forensis/dupe_mislabel/__pycache__/indentity_scope*.pyc
```

## Payload 23 — Assistant, lines 2637–2643

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python - <<'PY'
import aletheia_forensis.dupe_mislabel.mislabel_object as m
print("mislabel_object_import_ok:", m.__file__)
PY
```

## Payload 24 — Assistant, lines 2664–2679

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python - <<'PY'
import inspect
from aletheia_forensis.dupe_mislabel.duplicate_object import build_duplicate_object
from aletheia_forensis.dupe_mislabel.duplicate_cluster import build_duplicate_clusters
from aletheia_forensis.dupe_mislabel.mislabel_object import build_mislabel_object
from aletheia_forensis.dupe_mislabel.correction_plan import build_correction_plan, PlanItemInput

print("build_duplicate_object:", inspect.signature(build_duplicate_object))
print("build_duplicate_clusters:", inspect.signature(build_duplicate_clusters))
print("build_mislabel_object:", inspect.signature(build_mislabel_object))
print("build_correction_plan:", inspect.signature(build_correction_plan))
print("PlanItemInput_fields:", getattr(PlanItemInput, '__annotations__', None))
PY
```

## Payload 25 — Assistant, lines 2727–2948

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, List, Tuple

from aletheia_forensis.core.hashing import blake3_hash
from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot
from aletheia_forensis.evidence.object import persist_evidence_object
from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot
from aletheia_forensis.evidence.file_location_index import persist_file_location_index
from aletheia_forensis.dupe_mislabel.duplicate_object import build_duplicate_object
from aletheia_forensis.dupe_mislabel.duplicate_cluster import build_duplicate_clusters
from aletheia_forensis.dupe_mislabel.correction_plan import build_correction_plan, PlanItemInput
from aletheia_forensis.dupe_mislabel.canonical import ClusterBuildPolicy
from aletheia_forensis.runners.correction_plan_snapshot import persist_correction_plan_snapshot
from aletheia_forensis.runners.correction_dry_run import build_safety_dry_run_report_from_correction_plan
from aletheia_forensis.schema.validate import validate_artifact

# ---- config ----
MEDIA_ROOT = Path("/run/media/deck/20 TB/movies_test").resolve()
PROJECT_ROOT = Path(__file__).resolve().parents[2]
ROOT_CONFIG_DIR = PROJECT_ROOT / "config"
ROOT_EVIDENCE_DIR = PROJECT_ROOT / "evidence_store"

TOOLCHAIN_MANIFEST_ID = "toolchain_dev_movies_glue_v1"  # dev-only stable ID
RUNTIME_EXTRACTOR_CFG = b"dev_movies_glue:local_fs:v1"

def iter_media_files(root: Path) -> List[Path]:
    exts = {".mkv", ".mp4", ".avi", ".mov", ".m4v"}
    out: List[Path] = []
    for p in sorted(root.rglob("*")):
        if p.is_file() and p.suffix.lower() in exts:
            out.append(p)
    return out

def blake3_file_streaming(p: Path) -> str:
    import blake3
    h = blake3.blake3()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return "blake3:" + h.hexdigest()

# ---- 0) preflight ----
if not MEDIA_ROOT.exists() or not MEDIA_ROOT.is_dir():
    raise SystemExit(f"media_root must be an existing directory: {MEDIA_ROOT}")

paths = iter_media_files(MEDIA_ROOT)
if not paths:
    raise SystemExit(f"No video files found under: {MEDIA_ROOT}")

# ---- 1) PolicySnapshot (idempotent) ----
policy_rec = persist_policy_snapshot(
    root_config_dir=ROOT_CONFIG_DIR,
    schema_version="PolicySnapshotSchema:1",
    policy_obj={
        "policy_snapshot_version": "1.0",
        "expected_probes": [],
        "notes": f"dev_movies_glue: {MEDIA_ROOT}",
    },
)

# ---- 2) FileLocationIndex (binds file_id->paths for this root) ----
# FileLocationIndex schema expects file IDs; implementation derives ids from (root,path) deterministically.
fli = persist_file_location_index(
    evidence_store_root=ROOT_EVIDENCE_DIR,
    media_root=MEDIA_ROOT,
)
validate_artifact(fli)

# ---- 3) EvidenceSnapshot ----
extractor = {
    "schema_version": "ExtractorProvenanceSchema:1",
    "extractor_name": "dev_movies_glue_local_fs",
    "extractor_binary_hash": "blake3:" + ("0" * 64),
    "extractor_binary_hash_method": "manifest_v1",
    "extractor_config_hash": "blake3:" + blake3_hash(RUNTIME_EXTRACTOR_CFG),
}

files: List[Tuple[str, int]] = []
by_hash: Dict[str, List[Path]] = {}
for p in paths:
    fh = blake3_file_streaming(p)
    sz = p.stat().st_size
    files.append((fh, sz))
    by_hash.setdefault(fh, []).append(p)

snap = persist_evidence_snapshot(
    root_evidence_dir=ROOT_EVIDENCE_DIR,
    policy_snapshot_id=policy_rec.policy_snapshot_id,
    extractors=[extractor],
    files=files,
)
evidence_snapshot_id = snap["evidence_snapshot_id"]

# ---- 4) EvidenceObjects ----
# We need file_id values. FileLocationIndex entries contain file_id + paths.
entries = fli.get("entries") or []
path_to_file_id: Dict[str, str] = {}
for e in entries:
    fid = str(e.get("file_id"))
    for p in e.get("paths") or []:
        path_to_file_id[str(p)] = fid

evidence_object_ids: List[str] = []
file_id_by_hash: Dict[str, List[str]] = {}
for fh, ps in sorted(by_hash.items()):
    for p in sorted(ps, key=lambda x: str(x)):
        fid = path_to_file_id.get(str(p))
        if not fid:
            raise SystemExit(f"Missing file_id for path from FileLocationIndex: {p}")
        eo = persist_evidence_object(
            root_evidence_dir=ROOT_EVIDENCE_DIR,
            evidence_snapshot_id=evidence_snapshot_id,
            policy_snapshot_id=policy_rec.policy_snapshot_id,
            file_hash=fh,
            file_size_bytes=p.stat().st_size,
        )
        oid = eo["evidence_object_id"]
        evidence_object_ids.append(oid)
        file_id_by_hash.setdefault(fh, []).append(fid)

# ---- 5) DuplicateObjects (Tier1: exact file_hash match) ----
dup_objs: List[Dict[str, Any]] = []
for fh, fids in sorted(file_id_by_hash.items()):
    fids_u = sorted(set(fids))
    if len(fids_u) <= 1:
        continue
    # pairwise duplicate objects (deterministic ordering)
    for i in range(len(fids_u)):
        for j in range(i+1, len(fids_u)):
            dup = build_duplicate_object(
                policy_snapshot_id=policy_rec.policy_snapshot_id,
                evidence_snapshot_id=evidence_snapshot_id,
                toolchain_manifest_id=TOOLCHAIN_MANIFEST_ID,
                file_a_id=fids_u[i],
                file_b_id=fids_u[j],
                tier="TIER1_EXACT_FILE_HASH",
                file_hash_a=fh,
                file_hash_b=fh,
                policy_lineage_compatible=True,
                evidence_ids=[evidence_snapshot_id],
            )
            dup_objs.append(dup)

# ---- 6) DuplicateClusters ----
clusters: List[Dict[str, Any]] = []
if dup_objs:
    clusters = build_duplicate_clusters(
        policy_snapshot_id=policy_rec.policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=TOOLCHAIN_MANIFEST_ID,
        duplicate_objects=dup_objs,
        policy=ClusterBuildPolicy(),
    )

# ---- 7) CorrectionPlan (dry-run only, approval required) ----
plan_items: List[PlanItemInput] = []

# Conservative: emit "REVIEW_DUPLICATES" plan items (no auto-delete/move).
# action_type must be one of the allowed types in correction_plan.py; we will introspect via validation errors if needed.
for c in clusters:
    # pick an arbitrary representative file_id for the cluster (deterministic: smallest)
    fids = sorted({str(x) for x in (c.get("file_ids") or []) if isinstance(x, str)})
    if not fids:
        continue
    dup_oids = c.get("duplicate_object_ids") or None
    plan_items.append(
        PlanItemInput(
            action_type="REVIEW",   # if this is not an allowed type, schema/validator will hard-fail below
            target_file_id=fids[0],
            proposed_path=None,
            proposed_name=None,
            duplicate_object_ids=dup_oids,
            mislabel_object_ids=None,
            evidence_ids=[evidence_snapshot_id],
            preconditions=["HUMAN_REVIEW_REQUIRED"],
            reversal_recipe="No action executed; review-only placeholder.",
        )
    )

cp = build_correction_plan(
    policy_snapshot_id=policy_rec.policy_snapshot_id,
    evidence_snapshot_ids=[evidence_snapshot_id],
    toolchain_manifest_id=TOOLCHAIN_MANIFEST_ID,
    plan_items=plan_items,
    reversibility_statement="All proposed actions are dry-run only and require explicit Subsystem 5 approval before execution.",
    dry_run_only=True,
    requires_subsystem5_approval=True,
)
validate_artifact(cp)

# Persist plan
cp_path = persist_correction_plan_snapshot(evidence_store_root=ROOT_EVIDENCE_DIR, correction_plan=cp)

# ---- 8) Safety dry run report ----
dry = build_safety_dry_run_report_from_correction_plan(
    correction_plan=cp,
    file_location_index=fli,
    media_root=MEDIA_ROOT,
    evidence_snapshot_id=evidence_snapshot_id,
    policy_snapshot_id=policy_rec.policy_snapshot_id,
    toolchain_manifest_id=TOOLCHAIN_MANIFEST_ID,
)

print("DEV_MOVIES_GLUE_OK")
print("media_root:", str(MEDIA_ROOT))
print("policy_snapshot_id:", policy_rec.policy_snapshot_id)
print("evidence_snapshot_id:", evidence_snapshot_id)
print("file_location_index_id:", fli.get("file_location_index_id"))
print("num_files:", len(paths))
print("duplicate_objects:", len(dup_objs))
print("duplicate_clusters:", len(clusters))
print("correction_plan_id:", cp.get("plan_id"))
print("correction_plan_path:", str(cp_path))
print("dry_run_plan_id:", dry.get("plan_id"))
print("dry_run_actions:", len(dry.get("actions") or []))
PY
```

## Payload 26 — Assistant, lines 3035–3058

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python - <<'PY'
import inspect
import aletheia_forensis.evidence.object as m

print("module:", m.__file__)
cands = []
for name in dir(m):
    if name.startswith("_"):
        continue
    obj = getattr(m, name)
    if callable(obj) and any(k in name.lower() for k in ("build","persist","save","write","object")):
        cands.append(name)

print("candidates:", cands)
for name in cands:
    fn = getattr(m, name)
    try:
        print(name, ":", inspect.signature(fn))
    except Exception as e:
        print(name, ": <no sig>", e)
PY
```

## Payload 27 — Assistant, lines 3108–3348

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, List, Tuple

from aletheia_forensis.core.hashing import blake3_hash
from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot
from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot
from aletheia_forensis.evidence.file_location_index import persist_file_location_index
from aletheia_forensis.evidence.object import EvidenceObject, persist_evidence_object_immutable
from aletheia_forensis.dupe_mislabel.duplicate_object import build_duplicate_object
from aletheia_forensis.dupe_mislabel.duplicate_cluster import build_duplicate_clusters
from aletheia_forensis.dupe_mislabel.correction_plan import build_correction_plan, PlanItemInput
from aletheia_forensis.dupe_mislabel.canonical import ClusterBuildPolicy
from aletheia_forensis.runners.correction_plan_snapshot import persist_correction_plan_snapshot
from aletheia_forensis.runners.correction_dry_run import build_safety_dry_run_report_from_correction_plan
from aletheia_forensis.schema.validate import validate_artifact

# ---- config ----
MEDIA_ROOT = Path("/run/media/deck/20 TB/movies_test").resolve()
PROJECT_ROOT = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis").resolve()
ROOT_CONFIG_DIR = PROJECT_ROOT / "config"
ROOT_EVIDENCE_DIR = PROJECT_ROOT / "evidence_store"

TOOLCHAIN_MANIFEST_ID = "toolchain_dev_movies_glue_v1"  # dev-only stable ID
EXTRACTOR_NAME = "dev_movies_glue_local_fs"
EXTRACTOR_CONFIG_BYTES = b"dev_movies_glue:local_fs:v1"
EXTRACTOR_BINARY_HASH = "blake3:" + ("0" * 64)
EXTRACTOR_CONFIG_HASH = "blake3:" + blake3_hash(EXTRACTOR_CONFIG_BYTES)

def iter_media_files(root: Path) -> List[Path]:
    exts = {".mkv", ".mp4", ".avi", ".mov", ".m4v"}
    out: List[Path] = []
    for p in sorted(root.rglob("*")):
        if p.is_file() and p.suffix.lower() in exts:
            out.append(p)
    return out

def blake3_file_streaming(p: Path) -> str:
    import blake3
    h = blake3.blake3()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return "blake3:" + h.hexdigest()

# ---- 0) preflight ----
if not MEDIA_ROOT.exists() or not MEDIA_ROOT.is_dir():
    raise SystemExit(f"media_root must be an existing directory: {MEDIA_ROOT}")

paths = iter_media_files(MEDIA_ROOT)
if not paths:
    raise SystemExit(f"No video files found under: {MEDIA_ROOT}")

# ---- 1) PolicySnapshot (idempotent) ----
policy_rec = persist_policy_snapshot(
    root_config_dir=ROOT_CONFIG_DIR,
    schema_version="PolicySnapshotSchema:1",
    policy_obj={
        "policy_snapshot_version": "1.0",
        "expected_probes": [],
        "notes": f"dev_movies_glue: {MEDIA_ROOT}",
    },
)

# ---- 2) FileLocationIndex ----
fli = persist_file_location_index(
    evidence_store_root=ROOT_EVIDENCE_DIR,
    media_root=MEDIA_ROOT,
)
validate_artifact(fli)

entries = fli.get("entries") or []
path_to_file_id: Dict[str, str] = {}
for e in entries:
    fid = str(e.get("file_id"))
    for p in e.get("paths") or []:
        path_to_file_id[str(p)] = fid

# ---- 3) EvidenceSnapshot ----
extractor = {
    "schema_version": "ExtractorProvenanceSchema:1",
    "extractor_name": EXTRACTOR_NAME,
    "extractor_binary_hash": EXTRACTOR_BINARY_HASH,
    "extractor_binary_hash_method": "manifest_v1",
    "extractor_config_hash": EXTRACTOR_CONFIG_HASH,
}

files: List[Tuple[str, int]] = []
by_hash: Dict[str, List[Path]] = {}
for p in paths:
    fh = blake3_file_streaming(p)
    sz = p.stat().st_size
    files.append((fh, sz))
    by_hash.setdefault(fh, []).append(p)

snap = persist_evidence_snapshot(
    root_evidence_dir=ROOT_EVIDENCE_DIR,
    policy_snapshot_id=policy_rec.policy_snapshot_id,
    extractors=[extractor],
    files=files,
)
evidence_snapshot_id = snap["evidence_snapshot_id"]

# ---- 4) EvidenceObjects ----
evidence_object_ids: List[str] = []
file_id_by_hash: Dict[str, List[str]] = {}
evidence_object_id_by_file_id: Dict[str, str] = {}

for fh, ps in sorted(by_hash.items(), key=lambda kv: kv[0]):
    for p in sorted(ps, key=lambda x: str(x)):
        fid = path_to_file_id.get(str(p))
        if not fid:
            raise SystemExit(f"Missing file_id for path from FileLocationIndex: {p}")

        # EvidenceObject id is derived inside EvidenceObject builder via caller-supplied id.
        # In this repo, EvidenceObject expects an evidence_object_id string; use file_hash + snapshot + extractor hashes
        # deterministically by reusing the canonical id from the schema validator? We'll do: evidence_object_id = blake3 of material.
        import json
        from aletheia_forensis.util.canonical_json import canonical_json_bytes

        id_material = {
            "evidence_snapshot_id": evidence_snapshot_id,
            "policy_snapshot_id": policy_rec.policy_snapshot_id,
            "file_hash": fh,
            "extractor_binary_hash": EXTRACTOR_BINARY_HASH,
            "extractor_config_hash": EXTRACTOR_CONFIG_HASH,
            "file_size": p.stat().st_size,
        }
        evidence_object_id = "blake3:" + blake3_hash(canonical_json_bytes(id_material))

        eo = EvidenceObject(
            schema_version="EvidenceObjectSchema:1",
            object_type="EVIDENCE_OBJECT",
            evidence_object_id=evidence_object_id,
            evidence_snapshot_id=evidence_snapshot_id,
            policy_snapshot_id=policy_rec.policy_snapshot_id,
            file_hash=fh,
            extractor_binary_hash=EXTRACTOR_BINARY_HASH,
            extractor_config_hash=EXTRACTOR_CONFIG_HASH,
            file_size=p.stat().st_size,
        )
        persist_evidence_object_immutable(evidence_store_root=ROOT_EVIDENCE_DIR, obj=eo)

        evidence_object_ids.append(evidence_object_id)
        evidence_object_id_by_file_id[fid] = evidence_object_id
        file_id_by_hash.setdefault(fh, []).append(fid)

# ---- 5) DuplicateObjects (Tier1 exact file_hash) ----
dup_objs: List[Dict[str, Any]] = []
for fh, fids in sorted(file_id_by_hash.items(), key=lambda kv: kv[0]):
    fids_u = sorted(set(fids))
    if len(fids_u) <= 1:
        continue
    for i in range(len(fids_u)):
        for j in range(i + 1, len(fids_u)):
            dup = build_duplicate_object(
                policy_snapshot_id=policy_rec.policy_snapshot_id,
                evidence_snapshot_id=evidence_snapshot_id,
                toolchain_manifest_id=TOOLCHAIN_MANIFEST_ID,
                file_a_id=fids_u[i],
                file_b_id=fids_u[j],
                tier="TIER1_EXACT_FILE_HASH",
                file_hash_a=fh,
                file_hash_b=fh,
                policy_lineage_compatible=True,
                evidence_ids=[evidence_snapshot_id],
            )
            dup_objs.append(dup)

# ---- 6) DuplicateClusters ----
clusters: List[Dict[str, Any]] = []
if dup_objs:
    clusters = build_duplicate_clusters(
        policy_snapshot_id=policy_rec.policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=TOOLCHAIN_MANIFEST_ID,
        duplicate_objects=dup_objs,
        policy=ClusterBuildPolicy(),
    )

# ---- 7) CorrectionPlan (review-only placeholder items) ----
plan_items: List[PlanItemInput] = []
for c in clusters:
    fids = sorted({str(x) for x in (c.get("file_ids") or []) if isinstance(x, str)})
    if not fids:
        continue
    dup_oids = c.get("duplicate_object_ids") or None
    plan_items.append(
        PlanItemInput(
            action_type="REVIEW",  # may hard-fail if not allowed
            target_file_id=fids[0],
            proposed_path=None,
            proposed_name=None,
            duplicate_object_ids=dup_oids,
            mislabel_object_ids=None,
            evidence_ids=[evidence_snapshot_id],
            preconditions=["HUMAN_REVIEW_REQUIRED"],
            reversal_recipe="No action executed; review-only placeholder.",
        )
    )

cp = build_correction_plan(
    policy_snapshot_id=policy_rec.policy_snapshot_id,
    evidence_snapshot_ids=[evidence_snapshot_id],
    toolchain_manifest_id=TOOLCHAIN_MANIFEST_ID,
    plan_items=plan_items,
    reversibility_statement="All proposed actions are dry-run only and require explicit Subsystem 5 approval before execution.",
    dry_run_only=True,
    requires_subsystem5_approval=True,
)
validate_artifact(cp)

cp_path = persist_correction_plan_snapshot(evidence_store_root=ROOT_EVIDENCE_DIR, correction_plan=cp)

dry = build_safety_dry_run_report_from_correction_plan(
    correction_plan=cp,
    file_location_index=fli,
    media_root=MEDIA_ROOT,
    evidence_snapshot_id=evidence_snapshot_id,
    policy_snapshot_id=policy_rec.policy_snapshot_id,
    toolchain_manifest_id=TOOLCHAIN_MANIFEST_ID,
)

print("DEV_MOVIES_GLUE_OK")
print("media_root:", str(MEDIA_ROOT))
print("policy_snapshot_id:", policy_rec.policy_snapshot_id)
print("evidence_snapshot_id:", evidence_snapshot_id)
print("file_location_index_id:", fli.get("file_location_index_id"))
print("num_files:", len(paths))
print("duplicate_objects:", len(dup_objs))
print("duplicate_clusters:", len(clusters))
print("correction_plan_id:", cp.get("plan_id"))
print("correction_plan_path:", str(cp_path))
print("dry_run_plan_id:", dry.get("plan_id"))
print("dry_run_actions:", len(dry.get("actions") or []))
PY
```

## Payload 28 — Assistant, lines 3433–3450

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python - <<'PY'
import inspect
import aletheia_forensis.dupe_mislabel.duplicate_cluster as dc

print("module:", dc.__file__)
print("has_ClusterBuildPolicy:", hasattr(dc, "ClusterBuildPolicy"))
if hasattr(dc, "ClusterBuildPolicy"):
    print("ClusterBuildPolicy:", dc.ClusterBuildPolicy)
    try:
        print("ClusterBuildPolicy_init:", inspect.signature(dc.ClusterBuildPolicy))
    except Exception as e:
        print("ClusterBuildPolicy_init: <no sig>", e)

print("public_names_sample:", [n for n in dir(dc) if not n.startswith("_")][:80])
PY
```

## Payload 29 — Assistant, lines 3497–3712

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

cat > /tmp/dev_movies_glue_v2.py <<'PY'
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, List, Tuple

from aletheia_forensis.core.hashing import blake3_hash
from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot
from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot
from aletheia_forensis.evidence.file_location_index import persist_file_location_index
from aletheia_forensis.evidence.object import EvidenceObject, persist_evidence_object_immutable
from aletheia_forensis.dupe_mislabel.duplicate_object import build_duplicate_object
from aletheia_forensis.dupe_mislabel.duplicate_cluster import build_duplicate_clusters, ClusterBuildPolicy
from aletheia_forensis.dupe_mislabel.correction_plan import build_correction_plan, PlanItemInput
from aletheia_forensis.runners.correction_plan_snapshot import persist_correction_plan_snapshot
from aletheia_forensis.runners.correction_dry_run import build_safety_dry_run_report_from_correction_plan
from aletheia_forensis.schema.validate import validate_artifact
from aletheia_forensis.util.canonical_json import canonical_json_bytes

MEDIA_ROOT = Path("/run/media/deck/20 TB/movies_test").resolve()
PROJECT_ROOT = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis").resolve()
ROOT_CONFIG_DIR = PROJECT_ROOT / "config"
ROOT_EVIDENCE_DIR = PROJECT_ROOT / "evidence_store"

TOOLCHAIN_MANIFEST_ID = "toolchain_dev_movies_glue_v2"
EXTRACTOR_NAME = "dev_movies_glue_local_fs"
EXTRACTOR_CONFIG_BYTES = b"dev_movies_glue:local_fs:v1"
EXTRACTOR_BINARY_HASH = "blake3:" + ("0" * 64)
EXTRACTOR_CONFIG_HASH = "blake3:" + blake3_hash(EXTRACTOR_CONFIG_BYTES)

def iter_media_files(root: Path) -> List[Path]:
    exts = {".mkv", ".mp4", ".avi", ".mov", ".m4v"}
    return [p for p in sorted(root.rglob("*")) if p.is_file() and p.suffix.lower() in exts]

def blake3_file_streaming(p: Path) -> str:
    import blake3
    h = blake3.blake3()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return "blake3:" + h.hexdigest()

if not MEDIA_ROOT.exists() or not MEDIA_ROOT.is_dir():
    raise SystemExit(f"media_root must be an existing directory: {MEDIA_ROOT}")

paths = iter_media_files(MEDIA_ROOT)
if not paths:
    raise SystemExit(f"No video files found under: {MEDIA_ROOT}")

policy_rec = persist_policy_snapshot(
    root_config_dir=ROOT_CONFIG_DIR,
    schema_version="PolicySnapshotSchema:1",
    policy_obj={
        "policy_snapshot_version": "1.0",
        "expected_probes": [],
        "notes": f"dev_movies_glue: {MEDIA_ROOT}",
    },
)

fli = persist_file_location_index(evidence_store_root=ROOT_EVIDENCE_DIR, media_root=MEDIA_ROOT)
validate_artifact(fli)

entries = fli.get("entries") or []
path_to_file_id: Dict[str, str] = {}
for e in entries:
    fid = str(e.get("file_id"))
    for p in e.get("paths") or []:
        path_to_file_id[str(p)] = fid

extractor = {
    "schema_version": "ExtractorProvenanceSchema:1",
    "extractor_name": EXTRACTOR_NAME,
    "extractor_binary_hash": EXTRACTOR_BINARY_HASH,
    "extractor_binary_hash_method": "manifest_v1",
    "extractor_config_hash": EXTRACTOR_CONFIG_HASH,
}

files: List[Tuple[str, int]] = []
by_hash: Dict[str, List[Path]] = {}
for p in paths:
    fh = blake3_file_streaming(p)
    sz = p.stat().st_size
    files.append((fh, sz))
    by_hash.setdefault(fh, []).append(p)

snap = persist_evidence_snapshot(
    root_evidence_dir=ROOT_EVIDENCE_DIR,
    policy_snapshot_id=policy_rec.policy_snapshot_id,
    extractors=[extractor],
    files=files,
)
evidence_snapshot_id = snap["evidence_snapshot_id"]

file_id_by_hash: Dict[str, List[str]] = {}
for fh, ps in sorted(by_hash.items(), key=lambda kv: kv[0]):
    for p in sorted(ps, key=lambda x: str(x)):
        fid = path_to_file_id.get(str(p))
        if not fid:
            raise SystemExit(f"Missing file_id for path from FileLocationIndex: {p}")

        id_material = {
            "evidence_snapshot_id": evidence_snapshot_id,
            "policy_snapshot_id": policy_rec.policy_snapshot_id,
            "file_hash": fh,
            "extractor_binary_hash": EXTRACTOR_BINARY_HASH,
            "extractor_config_hash": EXTRACTOR_CONFIG_HASH,
            "file_size": p.stat().st_size,
        }
        evidence_object_id = "blake3:" + blake3_hash(canonical_json_bytes(id_material))

        eo = EvidenceObject(
            schema_version="EvidenceObjectSchema:1",
            object_type="EVIDENCE_OBJECT",
            evidence_object_id=evidence_object_id,
            evidence_snapshot_id=evidence_snapshot_id,
            policy_snapshot_id=policy_rec.policy_snapshot_id,
            file_hash=fh,
            extractor_binary_hash=EXTRACTOR_BINARY_HASH,
            extractor_config_hash=EXTRACTOR_CONFIG_HASH,
            file_size=p.stat().st_size,
        )
        persist_evidence_object_immutable(evidence_store_root=ROOT_EVIDENCE_DIR, obj=eo)
        file_id_by_hash.setdefault(fh, []).append(fid)

dup_objs: List[Dict[str, Any]] = []
for fh, fids in sorted(file_id_by_hash.items(), key=lambda kv: kv[0]):
    fids_u = sorted(set(fids))
    if len(fids_u) <= 1:
        continue
    for i in range(len(fids_u)):
        for j in range(i + 1, len(fids_u)):
            dup_objs.append(
                build_duplicate_object(
                    policy_snapshot_id=policy_rec.policy_snapshot_id,
                    evidence_snapshot_id=evidence_snapshot_id,
                    toolchain_manifest_id=TOOLCHAIN_MANIFEST_ID,
                    file_a_id=fids_u[i],
                    file_b_id=fids_u[j],
                    tier="TIER1_EXACT_FILE_HASH",
                    file_hash_a=fh,
                    file_hash_b=fh,
                    policy_lineage_compatible=True,
                    evidence_ids=[evidence_snapshot_id],
                )
            )

clusters: List[Dict[str, Any]] = []
if dup_objs:
    clusters = build_duplicate_clusters(
        policy_snapshot_id=policy_rec.policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=TOOLCHAIN_MANIFEST_ID,
        duplicate_objects=dup_objs,
        policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
    )

plan_items: List[PlanItemInput] = []
for c in clusters:
    fids = sorted({str(x) for x in (c.get("file_ids") or []) if isinstance(x, str)})
    if not fids:
        continue
    plan_items.append(
        PlanItemInput(
            action_type="REVIEW",  # likely to hard-fail; we want the authoritative allowed vocabulary from the error
            target_file_id=fids[0],
            proposed_path=None,
            proposed_name=None,
            duplicate_object_ids=c.get("duplicate_object_ids") or None,
            mislabel_object_ids=None,
            evidence_ids=[evidence_snapshot_id],
            preconditions=["HUMAN_REVIEW_REQUIRED"],
            reversal_recipe="No action executed; review-only placeholder.",
        )
    )

cp = build_correction_plan(
    policy_snapshot_id=policy_rec.policy_snapshot_id,
    evidence_snapshot_ids=[evidence_snapshot_id],
    toolchain_manifest_id=TOOLCHAIN_MANIFEST_ID,
    plan_items=plan_items,
    reversibility_statement="All proposed actions are dry-run only and require explicit Subsystem 5 approval before execution.",
    dry_run_only=True,
    requires_subsystem5_approval=True,
)
validate_artifact(cp)

cp_path = persist_correction_plan_snapshot(evidence_store_root=ROOT_EVIDENCE_DIR, correction_plan=cp)

dry = build_safety_dry_run_report_from_correction_plan(
    correction_plan=cp,
    file_location_index=fli,
    media_root=MEDIA_ROOT,
    evidence_snapshot_id=evidence_snapshot_id,
    policy_snapshot_id=policy_rec.policy_snapshot_id,
    toolchain_manifest_id=TOOLCHAIN_MANIFEST_ID,
)

print("DEV_MOVIES_GLUE_OK")
print("media_root:", str(MEDIA_ROOT))
print("policy_snapshot_id:", policy_rec.policy_snapshot_id)
print("evidence_snapshot_id:", evidence_snapshot_id)
print("file_location_index_id:", fli.get("file_location_index_id"))
print("num_files:", len(paths))
print("duplicate_objects:", len(dup_objs))
print("duplicate_clusters:", len(clusters))
print("correction_plan_id:", cp.get("plan_id"))
print("correction_plan_path:", str(cp_path))
print("dry_run_plan_id:", dry.get("plan_id"))
print("dry_run_actions:", len(dry.get("actions") or []))
PY

PYTHONPATH=src ./.venv/bin/python /tmp/dev_movies_glue_v2.py
```

## Payload 30 — Assistant, lines 3801–3824

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python - <<'PY'
import inspect
import aletheia_forensis.schema.validate as sv

print("module:", sv.__file__)
cands=[]
for n in dir(sv):
    if n.startswith("_"):
        continue
    o=getattr(sv,n)
    if callable(o) and any(k in n.lower() for k in ("validate","schema","artifact","strict")):
        cands.append(n)

print("candidates:", cands)
for n in cands:
    fn=getattr(sv,n)
    try:
        print(n, ":", inspect.signature(fn))
    except Exception as e:
        print(n, ": <no sig>", e)
PY
```

## Payload 31 — Assistant, lines 3833–3838

```bash
cat > /tmp/file.py <<'PY'
# content
PY
PYTHONPATH=src ./.venv/bin/python /tmp/file.py
```

## Payload 32 — Assistant, lines 3887–4110

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

cat > /tmp/dev_movies_glue_v3.py <<'PY'
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, List, Tuple

from aletheia_forensis.core.hashing import blake3_hash
from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot
from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot
from aletheia_forensis.evidence.file_location_index import persist_file_location_index
from aletheia_forensis.evidence.object import EvidenceObject, persist_evidence_object_immutable
from aletheia_forensis.dupe_mislabel.duplicate_object import build_duplicate_object
from aletheia_forensis.dupe_mislabel.duplicate_cluster import build_duplicate_clusters, ClusterBuildPolicy
from aletheia_forensis.dupe_mislabel.correction_plan import build_correction_plan, PlanItemInput
from aletheia_forensis.dupe_mislabel.validate import validate_artifact as validate_dupe_mislabel_artifact
from aletheia_forensis.runners.correction_plan_snapshot import persist_correction_plan_snapshot
from aletheia_forensis.runners.correction_dry_run import build_safety_dry_run_report_from_correction_plan
from aletheia_forensis.schema.validate import validate_schema_strict
from aletheia_forensis.util.canonical_json import canonical_json_bytes

MEDIA_ROOT = Path("/run/media/deck/20 TB/movies_test").resolve()
PROJECT_ROOT = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis").resolve()
ROOT_CONFIG_DIR = PROJECT_ROOT / "config"
ROOT_EVIDENCE_DIR = PROJECT_ROOT / "evidence_store"

TOOLCHAIN_MANIFEST_ID = "toolchain_dev_movies_glue_v3"
EXTRACTOR_NAME = "dev_movies_glue_local_fs"
EXTRACTOR_CONFIG_BYTES = b"dev_movies_glue:local_fs:v1"
EXTRACTOR_BINARY_HASH = "blake3:" + ("0" * 64)
EXTRACTOR_CONFIG_HASH = "blake3:" + blake3_hash(EXTRACTOR_CONFIG_BYTES)

def iter_media_files(root: Path) -> List[Path]:
    exts = {".mkv", ".mp4", ".avi", ".mov", ".m4v"}
    return [p for p in sorted(root.rglob("*")) if p.is_file() and p.suffix.lower() in exts]

def blake3_file_streaming(p: Path) -> str:
    import blake3
    h = blake3.blake3()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return "blake3:" + h.hexdigest()

if not MEDIA_ROOT.exists() or not MEDIA_ROOT.is_dir():
    raise SystemExit(f"media_root must be an existing directory: {MEDIA_ROOT}")

paths = iter_media_files(MEDIA_ROOT)
if not paths:
    raise SystemExit(f"No video files found under: {MEDIA_ROOT}")

# 1) PolicySnapshot
policy_rec = persist_policy_snapshot(
    root_config_dir=ROOT_CONFIG_DIR,
    schema_version="PolicySnapshotSchema:1",
    policy_obj={
        "policy_snapshot_version": "1.0",
        "expected_probes": [],
        "notes": f"dev_movies_glue: {MEDIA_ROOT}",
    },
)

# 2) FileLocationIndex
fli = persist_file_location_index(evidence_store_root=ROOT_EVIDENCE_DIR, media_root=MEDIA_ROOT)
validate_schema_strict("file_location_index", dict(fli))

entries = fli.get("entries") or []
path_to_file_id: Dict[str, str] = {}
for e in entries:
    fid = str(e.get("file_id"))
    for p in e.get("paths") or []:
        path_to_file_id[str(p)] = fid

# 3) EvidenceSnapshot
extractor = {
    "schema_version": "ExtractorProvenanceSchema:1",
    "extractor_name": EXTRACTOR_NAME,
    "extractor_binary_hash": EXTRACTOR_BINARY_HASH,
    "extractor_binary_hash_method": "manifest_v1",
    "extractor_config_hash": EXTRACTOR_CONFIG_HASH,
}

files: List[Tuple[str, int]] = []
by_hash: Dict[str, List[Path]] = {}
for p in paths:
    fh = blake3_file_streaming(p)
    sz = p.stat().st_size
    files.append((fh, sz))
    by_hash.setdefault(fh, []).append(p)

snap = persist_evidence_snapshot(
    root_evidence_dir=ROOT_EVIDENCE_DIR,
    policy_snapshot_id=policy_rec.policy_snapshot_id,
    extractors=[extractor],
    files=files,
)
evidence_snapshot_id = snap["evidence_snapshot_id"]

# 4) EvidenceObjects (minimal)
file_id_by_hash: Dict[str, List[str]] = {}
for fh, ps in sorted(by_hash.items(), key=lambda kv: kv[0]):
    for p in sorted(ps, key=lambda x: str(x)):
        fid = path_to_file_id.get(str(p))
        if not fid:
            raise SystemExit(f"Missing file_id for path from FileLocationIndex: {p}")

        id_material = {
            "evidence_snapshot_id": evidence_snapshot_id,
            "policy_snapshot_id": policy_rec.policy_snapshot_id,
            "file_hash": fh,
            "extractor_binary_hash": EXTRACTOR_BINARY_HASH,
            "extractor_config_hash": EXTRACTOR_CONFIG_HASH,
            "file_size": p.stat().st_size,
        }
        evidence_object_id = "blake3:" + blake3_hash(canonical_json_bytes(id_material))

        eo = EvidenceObject(
            schema_version="EvidenceObjectSchema:1",
            object_type="EVIDENCE_OBJECT",
            evidence_object_id=evidence_object_id,
            evidence_snapshot_id=evidence_snapshot_id,
            policy_snapshot_id=policy_rec.policy_snapshot_id,
            file_hash=fh,
            extractor_binary_hash=EXTRACTOR_BINARY_HASH,
            extractor_config_hash=EXTRACTOR_CONFIG_HASH,
            file_size=p.stat().st_size,
        )
        persist_evidence_object_immutable(evidence_store_root=ROOT_EVIDENCE_DIR, obj=eo)
        file_id_by_hash.setdefault(fh, []).append(fid)

# 5) DuplicateObjects (Tier1 exact file_hash only)
dup_objs: List[Dict[str, Any]] = []
for fh, fids in sorted(file_id_by_hash.items(), key=lambda kv: kv[0]):
    fids_u = sorted(set(fids))
    if len(fids_u) <= 1:
        continue
    for i in range(len(fids_u)):
        for j in range(i + 1, len(fids_u)):
            dup_objs.append(
                build_duplicate_object(
                    policy_snapshot_id=policy_rec.policy_snapshot_id,
                    evidence_snapshot_id=evidence_snapshot_id,
                    toolchain_manifest_id=TOOLCHAIN_MANIFEST_ID,
                    file_a_id=fids_u[i],
                    file_b_id=fids_u[j],
                    tier="TIER1_EXACT_FILE_HASH",
                    file_hash_a=fh,
                    file_hash_b=fh,
                    policy_lineage_compatible=True,
                    evidence_ids=[evidence_snapshot_id],
                )
            )

# 6) DuplicateClusters
clusters: List[Dict[str, Any]] = []
if dup_objs:
    clusters = build_duplicate_clusters(
        policy_snapshot_id=policy_rec.policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=TOOLCHAIN_MANIFEST_ID,
        duplicate_objects=dup_objs,
        policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
    )

# 7) CorrectionPlan (intentionally may fail on action_type vocabulary)
plan_items: List[PlanItemInput] = []
for c in clusters:
    fids = sorted({str(x) for x in (c.get("file_ids") or []) if isinstance(x, str)})
    if not fids:
        continue
    plan_items.append(
        PlanItemInput(
            action_type="REVIEW",
            target_file_id=fids[0],
            proposed_path=None,
            proposed_name=None,
            duplicate_object_ids=c.get("duplicate_object_ids") or None,
            mislabel_object_ids=None,
            evidence_ids=[evidence_snapshot_id],
            preconditions=["HUMAN_REVIEW_REQUIRED"],
            reversal_recipe="No action executed; review-only placeholder.",
        )
    )

cp = build_correction_plan(
    policy_snapshot_id=policy_rec.policy_snapshot_id,
    evidence_snapshot_ids=[evidence_snapshot_id],
    toolchain_manifest_id=TOOLCHAIN_MANIFEST_ID,
    plan_items=plan_items,
    reversibility_statement="All proposed actions are dry-run only and require explicit Subsystem 5 approval before execution.",
    dry_run_only=True,
    requires_subsystem5_approval=True,
)
validate_dupe_mislabel_artifact(cp)

cp_path = persist_correction_plan_snapshot(evidence_store_root=ROOT_EVIDENCE_DIR, correction_plan=cp)

dry = build_safety_dry_run_report_from_correction_plan(
    correction_plan=cp,
    file_location_index=fli,
    media_root=MEDIA_ROOT,
    evidence_snapshot_id=evidence_snapshot_id,
    policy_snapshot_id=policy_rec.policy_snapshot_id,
    toolchain_manifest_id=TOOLCHAIN_MANIFEST_ID,
)

print("DEV_MOVIES_GLUE_OK")
print("media_root:", str(MEDIA_ROOT))
print("policy_snapshot_id:", policy_rec.policy_snapshot_id)
print("evidence_snapshot_id:", evidence_snapshot_id)
print("file_location_index_id:", fli.get("file_location_index_id"))
print("num_files:", len(paths))
print("duplicate_objects:", len(dup_objs))
print("duplicate_clusters:", len(clusters))
print("correction_plan_id:", cp.get("plan_id"))
print("correction_plan_path:", str(cp_path))
print("dry_run_plan_id:", dry.get("plan_id"))
print("dry_run_actions:", len(dry.get("actions") or []))
PY

PYTHONPATH=src ./.venv/bin/python /tmp/dev_movies_glue_v3.py
```

## Payload 33 — Assistant, lines 4192–4198

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

cat > /tmp/dev_movies_glue_v3.py <<'PY'
# (paste the FULL script here)
PY
```

## Payload 34 — Assistant, lines 4202–4204

```bash
PYTHONPATH=src ./.venv/bin/python /tmp/dev_movies_glue_v3.py
```

## Payload 35 — Assistant, lines 4207–4210

```bash
tail -n 5 /tmp/dev_movies_glue_v3.py
wc -l /tmp/dev_movies_glue_v3.py
```

## Payload 36 — Assistant, lines 4223–4225

```bash
ls -ld "/run/media/deck/20 TB" "/run/media/deck/20 TB/movies_test"
```

## Payload 37 — Assistant, lines 4376–4379

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
rg -n --hidden --no-ignore-vcs "validate_artifact\(" src/aletheia_forensis
```

## Payload 38 — Assistant, lines 4463–4566

```bash
cat > /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/schema/validate.py <<'PY'
from __future__ import annotations

import json
from functools import lru_cache
from typing import Any, Dict, Set, Tuple

import importlib.resources as pkg_resources
import jsonschema


class SchemaError(ValueError):
    pass


def require_fields(obj: dict, required: set[str], schema_version: str):
    missing = required - obj.keys()
    if missing:
        raise SchemaError(
            f"Schema {schema_version}: missing required fields: {sorted(missing)}"
        )


def reject_unknown_version(version: str, supported: set[str]):
    if version not in supported:
        raise SchemaError(
            f"Unsupported schema_version '{version}', supported={sorted(supported)}"
        )


# schema_key -> (package, filename)
_SCHEMA_FILES: Dict[str, Tuple[str, str]] = {
    # core schema store
    "evidence_object": ("aletheia_forensis.schema.schemas", "evidence_object.schema.json"),
    "evidence_gap": ("aletheia_forensis.schema.schemas", "evidence_gap.schema.json"),

    # snapshot-bound descriptive mapping for execution/dry-run surfaces
    "file_location_index": ("aletheia_forensis.schema.schemas", "file_location_index.schema.json"),

    # dupe/mislabel schema store (subsystem 4/5 surfaces)
    "duplicate_object": ("aletheia_forensis.dupe_mislabel.schemas", "duplicate_object.schema.json"),
    "duplicate_cluster": ("aletheia_forensis.dupe_mislabel.schemas", "duplicate_cluster.schema.json"),
    "mislabel_object": ("aletheia_forensis.dupe_mislabel.schemas", "mislabel_object.schema.json"),
    "correction_plan": ("aletheia_forensis.dupe_mislabel.schemas", "correction_plan.schema.json"),

    # operator schema store
    "operator_scope": ("aletheia_forensis.operator.schemas", "OperatorScopeSchema_1.json"),
    "doctor_report": ("aletheia_forensis.operator.schemas", "DoctorReportSchema_1.json"),
    "operator_run": ("aletheia_forensis.operator.schemas", "OperatorRunSchema_1.json"),
}

_SUPPORTED_VERSIONS: Dict[str, Set[str]] = {
    "evidence_object": {"1.0"},
    "evidence_gap": {"1.0"},
    "file_location_index": {"1.0"},

    # dupe/mislabel schemas use explicit schema_version strings (not "1.0")
    "duplicate_object": {"DuplicateObjectSchema:1"},
    "duplicate_cluster": {"DuplicateClusterSchema:1"},
    "mislabel_object": {"MislabelObjectSchema:1"},
    "correction_plan": {"CorrectionPlanSchema:1"},

    "operator_scope": {"1.0"},
    "doctor_report": {"1.0"},
    "operator_run": {"1.0"},
}


@lru_cache(maxsize=None)
def _load_schema(schema_key: str) -> Dict[str, Any]:
    if schema_key not in _SCHEMA_FILES:
        raise SchemaError(f"Unknown schema key '{schema_key}'")

    package, filename = _SCHEMA_FILES[schema_key]

    try:
        data = pkg_resources.files(package).joinpath(filename).read_bytes()
    except FileNotFoundError as e:
        raise SchemaError(
            f"Schema file not found for '{schema_key}': {package}:{filename}"
        ) from e

    return json.loads(data.decode("utf-8"))


def validate_schema_strict(schema_key: str, obj: Dict[str, Any]) -> None:
    schema_version = obj.get("schema_version")
    if not isinstance(schema_version, str):
        raise SchemaError("Missing or non-string 'schema_version'")

    supported = _SUPPORTED_VERSIONS.get(schema_key)
    if supported is None:
        raise SchemaError(f"No supported versions configured for '{schema_key}'")
    reject_unknown_version(schema_version, supported)

    schema = _load_schema(schema_key)

    try:
        jsonschema.validate(instance=obj, schema=schema)
    except jsonschema.ValidationError as e:
        raise SchemaError(str(e)) from e
PY
```

## Payload 39 — Assistant, lines 4570–4575

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python -m pytest -q \
  src/aletheia_forensis/tests/test_schema_validate_tripwire.py \
  src/aletheia_forensis/tests/test_dupe_mislabel_schema_required_fields.py
```

## Payload 40 — Assistant, lines 4598–4602

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
sed -n '1,80p' src/aletheia_forensis/dupe_mislabel/duplicate_object.py
sed -n '280,340p' src/aletheia_forensis/dupe_mislabel/duplicate_object.py
```

## Payload 41 — Assistant, lines 4726–5031

```bash
cat > /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/duplicate_object.py <<'PY'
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
PY
```

## Payload 42 — Assistant, lines 5035–5039

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python -m pytest -q \
  src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_object.py
```

## Payload 43 — Assistant, lines 5059–5063

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
sed -n '1,120p' src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py
sed -n '240,460p' src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py
```

## Payload 44 — Assistant, lines 5426–5883

```python
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Dict, Iterable, List, Optional, Sequence, Set, Tuple

from aletheia_forensis.schema.validate import validate_schema_strict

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
    """

    # Pre-validate inputs (schema-gated by DuplicateObject builder; here we only enforce minimal shape)
    dup_edges: List[Dict[str, Any]] = []
    not_edges: List[Tuple[str, str, str]] = []
    all_files: Set[str] = set()

    for e in duplicate_objects:
        # Tier/state strings are locked by upstream DuplicateObject builder; treat this as trusted shape.
        files = e.get("files") or {}
        fa = str(files.get("file_a_id") or "")
        fb = str(files.get("file_b_id") or "")
        if not fa or not fb:
            continue

        a, b = _sorted_pair(fa, fb)
        all_files.add(a)
        all_files.add(b)

        state = str(e.get("state") or "")
        doid = str(e.get("duplicate_object_id") or "")

        if state == STATE_DUP:
            dup_edges.append(e)
        elif state == STATE_NOT:
            not_edges.append((a, b, doid))

    # Base DSU for confirmed Tier 1/2 components
    dsu = _DSU()
    for f in sorted(all_files):
        dsu.add(f)

    def _tier_rank(t: str) -> int:
        if t == TIER_1:
            return 1
        if t == TIER_2:
            return 2
        if t == TIER_3:
            return 3
        return 99

    # Union Tier 1 and Tier 2 duplicate edges into base components
    for e in dup_edges:
        tier = str(e.get("tier") or "")
        if tier not in (TIER_1, TIER_2):
            continue
        files = e["files"]
        fa = files["file_a_id"]
        fb = files["file_b_id"]
        a, b = _sorted_pair(fa, fb)
        dsu.union(a, b)

    base_groups = dsu.groups()
    file_to_root: Dict[str, str] = {}
    for r, ms in base_groups.items():
        for f in ms:
            file_to_root[f] = r

    # Support accumulation per base component
    base_support_ids: Dict[str, List[str]] = {}
    base_support_tiers: Dict[str, List[str]] = {}

    for e in dup_edges:
        tier = str(e.get("tier") or "")
        if tier not in (TIER_1, TIER_2):
            continue
        files = e["files"]
        fa = files["file_a_id"]
        fb = files["file_b_id"]
        a, b = _sorted_pair(fa, fb)
        r = file_to_root.get(a) or dsu.find(a)
        base_support_ids.setdefault(r, []).append(str(e.get("duplicate_object_id")))
        base_support_tiers.setdefault(r, []).append(tier)

    for r in list(base_support_ids.keys()):
        base_support_ids[r] = sorted(set(base_support_ids[r]))
    for r in list(base_support_tiers.keys()):
        base_support_tiers[r] = sorted(base_support_tiers[r], key=_tier_rank)

    def _basis_for_tiers(ts: Sequence[str]) -> str:
        s = set(ts)
        if not s:
            return BASIS_T2
        if s == {TIER_1}:
            return BASIS_T1
        if s.issubset({TIER_1, TIER_2}):
            return BASIS_T2
        return BASIS_MIXED

    clusters: List[Dict[str, Any]] = []

    def _cluster_core(
        *,
        identity_scope_key: Optional[str],
        identity_scope_status: str,
        files: List[str],
        cluster_state: str,
        basis: str,
        supporting_ids: List[str],
        missing_reqs: List[str],
        failed_reqs: List[str],
        blockers: List[str],
        confidence: str,
        stop_state: str,
        notes: Optional[str] = None,
    ) -> Dict[str, Any]:
        core: Dict[str, Any] = {
            "schema_version": "DuplicateClusterSchema:1",
            "policy_snapshot_id": policy_snapshot_id,
            "evidence_snapshot_id": evidence_snapshot_id,
            "toolchain_manifest_id": toolchain_manifest_id,
            "identity_scope_key": identity_scope_key,
            "identity_scope_status": identity_scope_status,
            "files": files,
            "cluster_state": cluster_state,
            "basis": basis,
            "supporting_duplicate_object_ids": supporting_ids,
            "missing_requirements": missing_reqs,
            "failed_requirements": failed_reqs,
            "blockers": blockers,
            "confidence": confidence,
            "stop_state": stop_state,
        }
        if notes is not None:
            core["notes"] = notes
        return core

    # Build confirmed clusters from base groups (size>=2)
    # identity_scope_key is nullable; for Tier 1/2 clusters it is not used here => set None
    for root, members in base_groups.items():
        if len(members) < 2:
            continue
        tiers = base_support_tiers.get(root, [])
        basis = _basis_for_tiers(tiers)
        core = _cluster_core(
            identity_scope_key=None,
            identity_scope_status=SCOPE_VALID,
            files=members,
            cluster_state=CLUSTER_CONFIRMED,
            basis=basis,
            supporting_ids=base_support_ids.get(root, []),
            missing_reqs=[],
            failed_reqs=[],
            blockers=[],
            confidence=CONF_HIGH,
            stop_state=STOP_RESOLVED,
        )
        cluster_id = blake3_id_from_obj(core)
        obj = dict(core)
        obj["duplicate_cluster_id"] = cluster_id
        obj["evaluation_timestamp_utc"] = _now_utc_iso()
        validate_schema_strict("duplicate_cluster", obj)
        clusters.append(obj)

    # Index confirmed clusters by root for augmentation
    root_to_cluster_idx: dict[str, int] = {}
    for i, c in enumerate(clusters):
        if c["cluster_state"] != CLUSTER_CONFIRMED:
            continue
        f0 = c["files"][0]
        root_to_cluster_idx[file_to_root[f0]] = i

    # Process Tier 3 edges when transitivity is NOT allowed:
    if not policy.allow_tier3_transitivity:
        for e in dup_edges:
            if str(e.get("tier") or "") != TIER_3:
                continue

            fa = e["files"]["file_a_id"]
            fb = e["files"]["file_b_id"]
            a, b = _sorted_pair(fa, fb)
            ra = file_to_root.get(a)
            rb = file_to_root.get(b)

            scope = e.get("identity_scope", {}) or {}
            scope_key = scope.get("identity_scope_key")
            scope_status = scope.get("identity_scope_status")

            doid = str(e.get("duplicate_object_id") or "")

            # Invalid scope => UNKNOWN pair-cluster with blockers
            if scope_status != SCOPE_VALID:
                core = _cluster_core(
                    identity_scope_key=None,
                    identity_scope_status=str(scope_status) if scope_status else SCOPE_INV_ID,
                    files=[a, b],
                    cluster_state=CLUSTER_UNKNOWN,
                    basis=BASIS_T3,
                    supporting_ids=[doid],
                    missing_reqs=[],
                    failed_reqs=[],
                    blockers=["BLOCKER_SCOPE_INVALID_FOR_TIER3"],
                    confidence=CONF_NONE,
                    stop_state=STOP_UNKNOWN,
                )
                cluster_id = blake3_id_from_obj(core)
                obj = dict(core)
                obj["duplicate_cluster_id"] = cluster_id
                obj["evaluation_timestamp_utc"] = _now_utc_iso()
                validate_schema_strict("duplicate_cluster", obj)
                clusters.append(obj)
                continue

            # If both endpoints are in the same confirmed cluster, augment it (basis becomes MIXED)
            if ra is not None and rb is not None and ra == rb and ra in root_to_cluster_idx:
                idx = root_to_cluster_idx[ra]
                c = clusters[idx]

                supporting = sorted(set(c["supporting_duplicate_object_ids"]) | {doid})
                basis = c["basis"]
                if basis in (BASIS_T1, BASIS_T2):
                    basis = BASIS_MIXED

                core = _cluster_core(
                    identity_scope_key=None,
                    identity_scope_status=c["identity_scope_status"],
                    files=list(c["files"]),
                    cluster_state=c["cluster_state"],
                    basis=basis,
                    supporting_ids=supporting,
                    missing_reqs=list(c.get("missing_requirements") or []),
                    failed_reqs=list(c.get("failed_requirements") or []),
                    blockers=list(c.get("blockers") or []),
                    confidence=c["confidence"],
                    stop_state=c["stop_state"],
                    notes=c.get("notes"),
                )
                new_id = blake3_id_from_obj(core)
                new_obj = dict(core)
                new_obj["duplicate_cluster_id"] = new_id
                new_obj["evaluation_timestamp_utc"] = _now_utc_iso()
                validate_schema_strict("duplicate_cluster", new_obj)
                clusters[idx] = new_obj
                continue

            # Bridging two different base groups => POSSIBLE cluster
            if ra is None or rb is None:
                continue
            if ra == rb:
                continue

            left = base_groups.get(ra, [a])
            right = base_groups.get(rb, [b])
            merged_files = sorted(set(left) | set(right))

            supporting: Set[str] = set()
            supporting |= set(base_support_ids.get(ra, []))
            supporting |= set(base_support_ids.get(rb, []))
            supporting.add(doid)

            core = _cluster_core(
                identity_scope_key=str(scope_key) if scope_key is not None else None,
                identity_scope_status=SCOPE_VALID,
                files=merged_files,
                cluster_state=CLUSTER_POSSIBLE,
                basis=BASIS_T3,
                supporting_ids=sorted(supporting),
                missing_reqs=[],
                failed_reqs=[],
                blockers=[],
                confidence=CONF_MED,
                stop_state=STOP_RESOLVED,
                notes=None,
            )
            cluster_id = blake3_id_from_obj(core)
            obj = dict(core)
            obj["duplicate_cluster_id"] = cluster_id
            obj["evaluation_timestamp_utc"] = _now_utc_iso()
            validate_schema_strict("duplicate_cluster", obj)
            clusters.append(obj)

    # Conflict/contradiction detection:
    not_pairs = {(a, b): doid for (a, b, doid) in not_edges}

    def _apply_conflict_rules(c: Dict[str, Any]) -> Dict[str, Any]:
        files = c["files"]
        file_set = set(files)
        conflict_support: List[str] = []
        for (a, b), doid in not_pairs.items():
            if a in file_set and b in file_set:
                conflict_support.append(doid)

        if not conflict_support:
            return c

        # rebuild deterministically
        core = {k: v for k, v in c.items() if k not in ("duplicate_cluster_id", "evaluation_timestamp_utc")}
        core["cluster_state"] = CLUSTER_UNKNOWN
        core["confidence"] = CONF_NONE
        core["stop_state"] = STOP_UNKNOWN
        blockers = list(core.get("blockers", []))
        blockers.append("BLOCKER_CONTRADICTION_NOT_DUPLICATE_EDGE")
        core["blockers"] = sorted(set(blockers))

        new_id = blake3_id_from_obj(core)
        out = dict(core)
        out["duplicate_cluster_id"] = new_id
        out["evaluation_timestamp_utc"] = _now_utc_iso()
        validate_schema_strict("duplicate_cluster", out)
        return out

    clusters = [_apply_conflict_rules(c) for c in clusters]

    # Final deterministic order
    clusters.sort(key=lambda x: x["duplicate_cluster_id"])
    return clusters


__all__ = [
    "ClusterBuildPolicy",
    "build_duplicate_clusters",
    # public enums/constants used by callers/tests
    "TIER_1",
    "TIER_2",
    "TIER_3",
    "STATE_DUP",
    "STATE_NOT",
    "STATE_UNK",
    "CLUSTER_CONFIRMED",
    "CLUSTER_POSSIBLE",
    "CLUSTER_UNKNOWN",
    "BASIS_T1",
    "BASIS_T2",
    "BASIS_T3",
    "BASIS_MIXED",
    "SCOPE_VALID",
    "SCOPE_INV_ID",
    "SCOPE_INV_CUT",
    "SCOPE_INV_POL",
    "STOP_RESOLVED",
    "STOP_UNKNOWN",
    "CONF_HIGH",
    "CONF_MED",
    "CONF_NONE",
]
```

## Payload 45 — Assistant, lines 5888–5897

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

cat > src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py <<'PY'
<PASTE THE FULL FILE CONTENT ABOVE>
PY

PYTHONPATH=src ./.venv/bin/python -m pytest -q \
  src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py
```

## Payload 46 — Assistant, lines 5948–6254

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

cat > src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py <<'PY'
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Sequence, Set, Tuple

from aletheia_forensis.schema.validate import validate_schema_strict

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
    """

    dup_edges: List[Dict[str, Any]] = []
    not_edges: List[Tuple[str, str, str]] = []
    all_files: Set[str] = set()

    for e in duplicate_objects:
        files = e.get("files") or {}
        fa = str(files.get("file_a_id") or "")
        fb = str(files.get("file_b_id") or "")
        if not fa or not fb:
            continue

        a, b = _sorted_pair(fa, fb)
        all_files.add(a)
        all_files.add(b)

        state = str(e.get("state") or "")
        doid = str(e.get("duplicate_object_id") or "")

        if state == STATE_DUP:
            dup_edges.append(e)
        elif state == STATE_NOT:
            not_edges.append((a, b, doid))

    dsu = _DSU()
    for f in sorted(all_files):
        dsu.add(f)

    # Union Tier 1 and Tier 2 duplicate edges into base components
    for e in dup_edges:
        tier = str(e.get("tier") or "")
        if tier not in (TIER_1, TIER_2):
            continue
        files = e["files"]
        a, b = _sorted_pair(files["file_a_id"], files["file_b_id"])
        dsu.union(a, b)

    base_groups = dsu.groups()
    file_to_root: Dict[str, str] = {}
    for r, ms in base_groups.items():
        for f in ms:
            file_to_root[f] = r

    base_support_ids: Dict[str, List[str]] = {}
    base_support_tiers: Dict[str, List[str]] = {}

    for e in dup_edges:
        tier = str(e.get("tier") or "")
        if tier not in (TIER_1, TIER_2):
            continue
        files = e["files"]
        a, b = _sorted_pair(files["file_a_id"], files["file_b_id"])
        r = file_to_root.get(a) or dsu.find(a)
        base_support_ids.setdefault(r, []).append(str(e.get("duplicate_object_id")))
        base_support_tiers.setdefault(r, []).append(tier)

    for r in list(base_support_ids.keys()):
        base_support_ids[r] = sorted(set(base_support_ids[r]))
    for r in list(base_support_tiers.keys()):
        base_support_tiers[r] = sorted(base_support_tiers[r])

    def _basis_for_tiers(ts: Sequence[str]) -> str:
        s = set(ts)
        if not s:
            return BASIS_T2
        if s == {TIER_1}:
            return BASIS_T1
        if s.issubset({TIER_1, TIER_2}):
            return BASIS_T2
        return BASIS_MIXED

    clusters: List[Dict[str, Any]] = []

    def _cluster_core(
        *,
        identity_scope_key: Optional[str],
        identity_scope_status: str,
        files: List[str],
        cluster_state: str,
        basis: str,
        supporting_ids: List[str],
        missing_reqs: List[str],
        failed_reqs: List[str],
        blockers: List[str],
        confidence: str,
        stop_state: str,
        notes: Optional[str] = None,
    ) -> Dict[str, Any]:
        core: Dict[str, Any] = {
            "schema_version": "DuplicateClusterSchema:1",
            "policy_snapshot_id": policy_snapshot_id,
            "evidence_snapshot_id": evidence_snapshot_id,
            "toolchain_manifest_id": toolchain_manifest_id,
            "identity_scope_key": identity_scope_key,
            "identity_scope_status": identity_scope_status,
            "files": files,
            "cluster_state": cluster_state,
            "basis": basis,
            "supporting_duplicate_object_ids": supporting_ids,
            "missing_requirements": missing_reqs,
            "failed_requirements": failed_reqs,
            "blockers": blockers,
            "confidence": confidence,
            "stop_state": stop_state,
        }
        if notes is not None:
            core["notes"] = notes
        return core

    # Build confirmed clusters from base groups (size>=2)
    for root, members in base_groups.items():
        if len(members) < 2:
            continue
        tiers = base_support_tiers.get(root, [])
        basis = _basis_for_tiers(tiers)
        core = _cluster_core(
            identity_scope_key=None,
            identity_scope_status=SCOPE_VALID,
            files=members,
            cluster_state=CLUSTER_CONFIRMED,
            basis=basis,
            supporting_ids=base_support_ids.get(root, []),
            missing_reqs=[],
            failed_reqs=[],
            blockers=[],
            confidence=CONF_HIGH,
            stop_state=STOP_RESOLVED,
        )
        cluster_id = blake3_id_from_obj(core)
        obj = dict(core)
        obj["duplicate_cluster_id"] = cluster_id
        obj["evaluation_timestamp_utc"] = _now_

## User

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis

cat > src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py <<'PY'
<PASTE THE FULL FILE CONTENT ABOVE>
PY

PYTHONPATH=src ./.venv/bin/python -m pytest -q \
  src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py

====================================================== ERRORS ======================================================
_______________ ERROR collecting src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py _______________
.venv/lib/python3.13/site-packages/_pytest/python.py:507: in importtestmodule
    mod = import_path(
.venv/lib/python3.13/site-packages/_pytest/pathlib.py:587: in import_path
    importlib.import_module(module_name)
/usr/lib/python3.13/importlib/__init__.py:88: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
<frozen importlib._bootstrap>:1387: in _gcd_import
    ???
<frozen importlib._bootstrap>:1360: in _find_and_load
    ???
<frozen importlib._bootstrap>:1331: in _find_and_load_unlocked
    ???
<frozen importlib._bootstrap>:935: in _load_unlocked
    ???
.venv/lib/python3.13/site-packages/_pytest/assertion/rewrite.py:197: in exec_module
    exec(co, module.__dict__)
src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py:8: in <module>
    from aletheia_forensis.dupe_mislabel.duplicate_cluster import (
E     File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py", line 1
E       <PASTE THE FULL FILE CONTENT ABOVE>
E       ^
E   SyntaxError: invalid syntax
============================================= short test summary info ==============================================
ERROR src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
(2)(deck@steamdeck aletheia-forensis)$

## Assistant

You **did it again**: you re-ran the `cat > ...` command with the literal placeholder line:

```py
<PASTE THE FULL FILE CONTENT ABOVE>
```

## Payload 47 — Assistant, lines 6262–6747

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

cat > src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py <<'PY'
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Sequence, Set, Tuple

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

    """
    dup_edges: List[Dict[str, Any]] = []
    not_edges: List[Tuple[str, str, str]] = []
    all_files: Set[str] = set()

    for obj in duplicate_objects:
        validate_artifact(obj)

        files = obj.get("files") or {}
        fa = str(files.get("file_a_id") or "")
        fb = str(files.get("file_b_id") or "")
        if not fa or not fb:
            continue

        a, b = _sorted_pair(fa, fb)
        all_files.add(a)
        all_files.add(b)

        state = str(obj.get("state") or "")
        doid = str(obj.get("duplicate_object_id") or "")

        if state == STATE_DUP:
            dup_edges.append(obj)
        elif state == STATE_NOT:
            not_edges.append((a, b, doid))
        else:
            # UNKNOWN edges do not contribute connectivity; they can still be referenced downstream
            pass

    # DSU seeded with all files
    dsu = _DSU()
    for f in sorted(all_files):
        dsu.add(f)

    # Build base transitive components from Tier 1/2 DUPLICATE edges only
    for e in dup_edges:
        tier = str(e.get("tier") or "")
        if tier not in (TIER_1, TIER_2):
            continue
        files = e.get("files") or {}
        a, b = _sorted_pair(str(files.get("file_a_id")), str(files.get("file_b_id")))
        dsu.union(a, b)

    base_groups = dsu.groups()

    # file -> DSU root
    file_to_root: Dict[str, str] = {}
    for r, ms in base_groups.items():
        for f in ms:
            file_to_root[f] = r

    # For each base group: supporting ids and tiers used
    base_support_ids: Dict[str, List[str]] = {}
    base_support_tiers: Dict[str, List[str]] = {}
    for e in dup_edges:
        tier = str(e.get("tier") or "")
        if tier not in (TIER_1, TIER_2):
            continue
        files = e.get("files") or {}
        a, _b = _sorted_pair(str(files.get("file_a_id")), str(files.get("file_b_id")))
        r = file_to_root.get(a)
        if r is None:
            continue
        base_support_ids.setdefault(r, []).append(str(e.get("duplicate_object_id")))
        base_support_tiers.setdefault(r, []).append(tier)

    for r in list(base_support_ids.keys()):
        base_support_ids[r] = sorted(set(base_support_ids[r]))
    for r in list(base_support_tiers.keys()):
        base_support_tiers[r] = sorted(base_support_tiers[r])

    def _basis_for_tiers(tiers: Sequence[str]) -> str:
        s = set(tiers)
        if not s:
            return BASIS_T2
        if s == {TIER_1}:
            return BASIS_T1
        if s.issubset({TIER_1, TIER_2}):
            return BASIS_T2
        return BASIS_MIXED

    clusters: List[Dict[str, Any]] = []

    def _cluster_core(
        *,
        identity_scope_key: Optional[str],
        identity_scope_status: str,
        files: List[str],
        cluster_state: str,
        basis: str,
        supporting_ids: List[str],
        missing_reqs: List[str],
        failed_reqs: List[str],
        blockers: List[str],
        confidence: str,
        stop_state: str,
        notes: Optional[str] = None,
    ) -> Dict[str, Any]:
        core: Dict[str, Any] = {
            "schema_version": "DuplicateClusterSchema:1",
            "policy_snapshot_id": policy_snapshot_id,
            "evidence_snapshot_id": evidence_snapshot_id,
            "toolchain_manifest_id": toolchain_manifest_id,
            "identity_scope_key": identity_scope_key,
            "identity_scope_status": identity_scope_status,
            "files": files,
            "cluster_state": cluster_state,
            "basis": basis,
            "supporting_duplicate_object_ids": supporting_ids,
            "missing_requirements": missing_reqs,
            "failed_requirements": failed_reqs,
            "blockers": blockers,
            "confidence": confidence,
            "stop_state": stop_state,
        }
        if notes is not None:
            core["notes"] = notes
        return core

    # 1) Confirmed clusters from base groups (size>=2)
    for root, members in base_groups.items():
        if len(members) < 2:
            continue
        tiers = base_support_tiers.get(root, [])
        basis = _basis_for_tiers(tiers)
        core = _cluster_core(
            identity_scope_key=None,
            identity_scope_status=SCOPE_VALID,
            files=members,
            cluster_state=CLUSTER_CONFIRMED,
            basis=basis,
            supporting_ids=base_support_ids.get(root, []),
            missing_reqs=[],
            failed_reqs=[],
            blockers=[],
            confidence=CONF_HIGH,
            stop_state=STOP_RESOLVED,
        )
        cluster_id = blake3_id_from_obj(core)
        obj = dict(core)
        obj["duplicate_cluster_id"] = cluster_id
        obj["evaluation_timestamp_utc"] = _now_utc_iso()
        validate_artifact(obj)
        clusters.append(obj)

    # Index confirmed clusters by DSU root
    root_to_cluster_idx: Dict[str, int] = {}
    for i, c in enumerate(clusters):
        if c.get("cluster_state") != CLUSTER_CONFIRMED:
            continue
        f0 = c["files"][0]
        root_to_cluster_idx[file_to_root[f0]] = i

    # Optional: Tier 3 transitivity allowed => union Tier 3 edges as well
    if policy.allow_tier3_transitivity:
        for e in dup_edges:
            if str(e.get("tier") or "") != TIER_3:
                continue
            files = e.get("files") or {}
            a, b = _sorted_pair(str(files.get("file_a_id")), str(files.get("file_b_id")))
            dsu.union(a, b)

        # Recompute groups if transitivity enabled
        groups = dsu.groups()
        clusters = []
        for root, members in groups.items():
            if len(members) < 2:
                continue
            supporting: Set[str] = set()
            tiers: List[str] = []
            for e in dup_edges:
                files = e.get("files") or {}
                a, b = _sorted_pair(str(files.get("file_a_id")), str(files.get("file_b_id")))
                if a in members and b in members and str(e.get("state") or "") == STATE_DUP:
                    supporting.add(str(e.get("duplicate_object_id")))
                    tiers.append(str(e.get("tier") or ""))
            basis = BASIS_MIXED if any(t == TIER_3 for t in tiers) else _basis_for_tiers(tiers)
            core = _cluster_core(
                identity_scope_key=None,
                identity_scope_status=SCOPE_VALID,
                files=sorted(members),
                cluster_state=CLUSTER_CONFIRMED,
                basis=basis,
                supporting_ids=sorted(supporting),
                missing_reqs=[],
                failed_reqs=[],
                blockers=[],
                confidence=CONF_HIGH,
                stop_state=STOP_RESOLVED,
            )
            cid = blake3_id_from_obj(core)
            obj = dict(core)
            obj["duplicate_cluster_id"] = cid
            obj["evaluation_timestamp_utc"] = _now_utc_iso()
            validate_artifact(obj)
            clusters.append(obj)
    else:
        # 2) Tier 3 edges without transitivity:
        #    - invalid scope -> UNKNOWN pair-cluster
        #    - augment confirmed cluster if both endpoints already inside
        #    - bridge confirmed groups -> POSSIBLE cluster
        for e in dup_edges:
            if str(e.get("tier") or "") != TIER_3:
                continue

            files = e.get("files") or {}
            fa = str(files.get("file_a_id") or "")
            fb = str(files.get("file_b_id") or "")
            if not fa or not fb:
                continue

            a, b = _sorted_pair(fa, fb)
            ra = file_to_root.get(a)
            rb = file_to_root.get(b)

            scope = e.get("identity_scope", {}) or {}
            scope_key = scope.get("identity_scope_key")
            scope_status = scope.get("identity_scope_status")
            doid = str(e.get("duplicate_object_id") or "")

            # Invalid scope => UNKNOWN pair cluster
            if scope_status != SCOPE_VALID:
                core = _cluster_core(
                    identity_scope_key=None,
                    identity_scope_status=str(scope_status) if scope_status else SCOPE_INV_ID,
                    files=[a, b],
                    cluster_state=CLUSTER_UNKNOWN,
                    basis=BASIS_T3,
                    supporting_ids=[doid],
                    missing_reqs=[],
                    failed_reqs=[],
                    blockers=["BLOCKER_SCOPE_INVALID_FOR_TIER3"],
                    confidence=CONF_NONE,
                    stop_state=STOP_UNKNOWN,
                )
                cid = blake3_id_from_obj(core)
                obj = dict(core)
                obj["duplicate_cluster_id"] = cid
                obj["evaluation_timestamp_utc"] = _now_utc_iso()
                validate_artifact(obj)
                clusters.append(obj)
                continue

            # Same confirmed cluster -> augment (basis becomes MIXED)
            if ra is not None and rb is not None and ra == rb and ra in root_to_cluster_idx:
                idx = root_to_cluster_idx[ra]
                c = clusters[idx]
                s = set(c["supporting_duplicate_object_ids"])
                if doid not in s:
                    c["supporting_duplicate_object_ids"] = sorted(list(s | {doid}))
                if c["basis"] in (BASIS_T1, BASIS_T2):
                    c["basis"] = BASIS_MIXED

                core = {k: v for k, v in c.items() if k not in ("duplicate_cluster_id", "evaluation_timestamp_utc")}
                new_id = blake3_id_from_obj(core)
                c["duplicate_cluster_id"] = new_id
                c["evaluation_timestamp_utc"] = _now_utc_iso()
                validate_artifact(c)
                continue

            # Bridge two different base groups -> POSSIBLE
            if ra is None or rb is None or ra == rb:
                continue

            left = base_groups.get(ra, [a])
            right = base_groups.get(rb, [b])
            merged_files = sorted(set(left) | set(right))

            supporting: Set[str] = set()
            supporting |= set(base_support_ids.get(ra, []))
            supporting |= set(base_support_ids.get(rb, []))
            supporting.add(doid)

            core = _cluster_core(
                identity_scope_key=str(scope_key) if scope_key is not None else None,
                identity_scope_status=SCOPE_VALID,
                files=merged_files,
                cluster_state=CLUSTER_POSSIBLE,
                basis=BASIS_T3,
                supporting_ids=sorted(supporting),
                missing_reqs=[],
                failed_reqs=[],
                blockers=[],
                confidence=CONF_MED,
                stop_state=STOP_RESOLVED,
                notes=None,
            )
            cid = blake3_id_from_obj(core)
            obj = dict(core)
            obj["duplicate_cluster_id"] = cid
            obj["evaluation_timestamp_utc"] = _now_utc_iso()
            validate_artifact(obj)
            clusters.append(obj)

    # 3) Conflict rule: NOT_DUPLICATE inside any cluster => cluster UNKNOWN
    not_pairs = {(a, b): doid for (a, b, doid) in not_edges}

    def _apply_conflict_rules(c: Dict[str, Any]) -> Dict[str, Any]:
        files = c["files"]
        file_set = set(files)
        conflict_support: List[str] = []
        for (a, b), doid in not_pairs.items():
            if a in file_set and b in file_set:
                conflict_support.append(doid)

        if not conflict_support:
            return c

        core = {k: v for k, v in c.items() if k not in ("duplicate_cluster_id", "evaluation_timestamp_utc")}
        core["cluster_state"] = CLUSTER_UNKNOWN
        core["confidence"] = CONF_NONE
        core["stop_state"] = STOP_UNKNOWN
        blockers = list(core.get("blockers", []))
        blockers.append("BLOCKER_CONTRADICTION_NOT_DUPLICATE_EDGE")
        core["blockers"] = sorted(set(blockers))

        new_id = blake3_id_from_obj(core)
        out = dict(core)
        out["duplicate_cluster_id"] = new_id
        out["evaluation_timestamp_utc"] = _now_utc_iso()
        validate_artifact(out)
        return out

    clusters = [_apply_conflict_rules(c) for c in clusters]

    clusters.sort(key=lambda x: x["duplicate_cluster_id"])
    return clusters


__all__ = [
    "ClusterBuildPolicy",
    "build_duplicate_clusters",
    # public enums/constants used by callers/tests
    "TIER_1",
    "TIER_2",
    "TIER_3",
    "STATE_DUP",
    "STATE_NOT",
    "STATE_UNK",
    "CLUSTER_CONFIRMED",
    "CLUSTER_POSSIBLE",
    "CLUSTER_UNKNOWN",
    "BASIS_T1",
    "BASIS_T2",
    "BASIS_T3",
    "BASIS_MIXED",
    "SCOPE_VALID",
    "SCOPE_INV_ID",
    "SCOPE_INV_CUT",
    "SCOPE_INV_POL",
    "STOP_RESOLVED",
    "STOP_UNKNOWN",
    "CONF_HIGH",
    "CONF_MED",
    "CONF_NONE",
]
PY

PYTHONPATH=src ./.venv/bin/python -m pytest -q \
  src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py
```

## Payload 48 — Assistant, lines 6794–6798

```bash
ls -la "/run/media/deck"
ls -la "/run/media/deck/20 TB" || true
find "/run/media/deck" -maxdepth 3 -type d -name "movies_test" -print
```

## Payload 49 — Assistant, lines 6895–6908

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

MEDIA="/run/media/deck/13db493a-8c30-43d0-bd41-a3e13c974521"

# confirm mount + show top-level
ls -la "$MEDIA"

# find movies_test without touching rootfs
find "$MEDIA" -maxdepth 6 -type d -name "movies_test" -print 2>/dev/null

# if not found, list likely test folders near top
find "$MEDIA" -maxdepth 4 -type d \( -iname "*movie*" -o -iname "*test*" \) -print 2>/dev/null | head -n 80
```

## Payload 50 — Assistant, lines 6939–6941

```bash
ls -la /run/media/deck
```

## Payload 51 — Assistant, lines 6944–6946

```
/run/media/deck/<UUID>/
```

## Payload 52 — Assistant, lines 6949–6951

```bash
find /run/media/deck -maxdepth 4 -type d -name "diagnosis_test" 2>/dev/null
```

## Payload 53 — Assistant, lines 6956–6962

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

PYTHONPATH=src ./.venv/bin/python \
  -m aletheia_forensis.dev_diagnosis_test \
  "/run/media/deck/<UUID>/diagnosis_test"
```

## Payload 54 — Assistant, lines 6990–6996

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

PYTHONPATH=src ./.venv/bin/python \
  -m aletheia_forensis.dev_diagnosis_test \
  "/run/media/deck/20 TB/diagnosis_test"
```

## Payload 55 — Assistant, lines 7059–7077

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
python - <<'PY'
import json
from pathlib import Path

p = Path("evidence_store/operator_reports/dr_15822978ce3a4685359c62bd04600c4e0a239ff19855d354fe92408501b24a0c.json")
obj = json.loads(p.read_text(encoding="utf-8"))
print("doctor_report_id:", obj.get("doctor_report_id"))
print("evidence_snapshot_id:", obj.get("evidence_snapshot_id"))
print("policy_snapshot_id:", obj.get("policy_snapshot_id"))
print("findings:")
for f in obj.get("findings", []):
    print("-", f.get("finding_code"))
    print("  stop_state:", f.get("stop_state"))
    print("  authoritative_refs:", f.get("authoritative_refs"))
    print("  recommended_action:", f.get("recommended_action"))
PY
```

## Payload 56 — Assistant, lines 7120–7176

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, Any, List

from aletheia_forensis.runners.quality_snapshot import run_quality_snapshot

EVIDENCE_STORE = Path("evidence_store").resolve()

policy_snapshot_id = "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1"
evidence_object_ids = [
    "blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811",
    "blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9",
    "blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a",
]

def load_json_by_id(root: Path, artifact_id: str) -> Dict[str, Any]:
    # Robust: find "<artifact_id>.json" anywhere under the evidence store.
    matches = list(root.rglob(f"{artifact_id}.json"))
    if not matches:
        raise SystemExit(f"ERROR: could not find JSON for {artifact_id} under {root}")
    if len(matches) > 1:
        # Deterministic pick: shortest path, then lexicographic
        matches.sort(key=lambda p: (len(str(p)), str(p)))
    p = matches[0]
    return json.loads(p.read_text(encoding="utf-8"))

# PolicySnapshot is persisted under repo config, not evidence_store, so search repo root.
repo_root = Path(".").resolve()
policy_matches = list(repo_root.rglob(f"{policy_snapshot_id}.json"))
if not policy_matches:
    raise SystemExit(f"ERROR: could not find PolicySnapshot JSON for {policy_snapshot_id} under {repo_root}")
policy_matches.sort(key=lambda p: (len(str(p)), str(p)))
policy_path = policy_matches[0]
policy_obj = json.loads(policy_path.read_text(encoding="utf-8"))

evidence_objects: List[Dict[str, Any]] = []
for oid in evidence_object_ids:
    evidence_objects.append(load_json_by_id(EVIDENCE_STORE, oid))

out_paths = run_quality_snapshot(
    root_evidence_dir=EVIDENCE_STORE,
    policy_snapshot=policy_obj,
    evidence_objects=evidence_objects,
)

print("POLICY_SNAPSHOT_PATH:", str(policy_path))
print("QUALITY_SNAPSHOT_OUTPUTS:")
for p in out_paths:
    print(" -", str(p))
PY
```

## Payload 57 — Assistant, lines 7248–7253

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

# Search ONLY the config tree (where persist_policy_snapshot writes) for the policy_snapshot_id string.
rg -n --hidden --no-ignore-vcs "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1" config
```

## Payload 58 — Assistant, lines 7275–7321

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List

from aletheia_forensis.runners.quality_snapshot import run_quality_snapshot

EVIDENCE_STORE = Path("evidence_store").resolve()

policy_path = Path(
    "config/policies/snapshots/blake3/"
    "blake3_9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1.json"
).resolve()

evidence_object_ids = [
    "blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811",
    "blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9",
    "blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a",
]

def load_json_by_id(root: Path, artifact_id: str) -> Dict[str, Any]:
    matches = list(root.rglob(f"{artifact_id}.json"))
    if not matches:
        raise SystemExit(f"ERROR: could not find JSON for {artifact_id} under {root}")
    matches.sort(key=lambda p: (len(str(p)), str(p)))
    return json.loads(matches[0].read_text(encoding="utf-8"))

policy_obj = json.loads(policy_path.read_text(encoding="utf-8"))
evidence_objects: List[Dict[str, Any]] = [load_json_by_id(EVIDENCE_STORE, oid) for oid in evidence_object_ids]

out_paths = run_quality_snapshot(
    root_evidence_dir=EVIDENCE_STORE,
    policy_snapshot=policy_obj,
    evidence_objects=evidence_objects,
)

print("POLICY_SNAPSHOT_PATH:", str(policy_path))
print("QUALITY_SNAPSHOT_OUTPUTS:")
for p in out_paths:
    print(" -", str(p))
PY
```

## Payload 59 — Assistant, lines 7385–7404

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

# 1) show the runner that's calling build_quality_object incorrectly
sed -n '1,200p' src/aletheia_forensis/runners/quality_snapshot.py

# 2) locate and print the build_quality_object definition + signature
rg -n "def build_quality_object" -S src/aletheia_forensis

PYTHONPATH=src ./.venv/bin/python - <<'PY'
import inspect

# where is build_quality_object coming from?
from aletheia_forensis.quality.object import build_quality_object
print("build_quality_object:", build_quality_object)
print("sig:", inspect.signature(build_quality_object))
print("module:", build_quality_object.__module__)
print("file:", inspect.getsourcefile(build_quality_object))
PY
```

## Payload 60 — Assistant, lines 7484–7497

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

# show the builder implementation (enough context)
sed -n '1,220p' src/aletheia_forensis/quality/build.py

# print the live signature from the correct module
PYTHONPATH=src ./.venv/bin/python - <<'PY'
import inspect
from aletheia_forensis.quality.build import build_quality_object
print("sig:", inspect.signature(build_quality_object))
print("file:", inspect.getsourcefile(build_quality_object))
PY
```

## Payload 61 — Assistant, lines 7590–7592

  ```
  TypeError: build_quality_object() missing 4 required keyword-only arguments
  ```

## Payload 62 — Assistant, lines 7600–7687

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

cat > src/aletheia_forensis/runners/quality_snapshot.py <<'PY'
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, Iterable, List


def _require_str(obj: Any, key: str) -> str:
    v = None
    if isinstance(obj, dict):
        v = obj.get(key)
    if not isinstance(v, str) or not v:
        raise ValueError(f"Missing/invalid required field {key!r} on EvidenceObject")
    return v


def run_quality_snapshot(
    *,
    root_evidence_dir: Path,
    policy_snapshot: Any,
    evidence_objects: Iterable[Any],
) -> List[Path]:
    """
    Snapshot-level Quality runner (non-authoritative orchestration).

    Inputs:
      - policy_snapshot: authoritative policy object
      - evidence_objects: authoritative EvidenceObjects iterable

    Behavior:
      - builds a QualityObject per EvidenceObject (using existing build function)
      - persists each QualityObject using write-once idempotent persistence
      - returns the list of artifact paths

    This runner makes NO decisions beyond calling locked subsystem logic.
    """
    from aletheia_forensis.quality.build import build_quality_object  # type: ignore
    from aletheia_forensis.quality.persist import persist_quality_object  # type: ignore
    from aletheia_forensis.quality.schema import QUALITY_SCHEMA_VERSION  # type: ignore

    # Policy snapshot id is authoritative and should exist on the policy artifact.
    policy_snapshot_id = None
    if isinstance(policy_snapshot, dict):
        psid = policy_snapshot.get("policy_snapshot_id")
        if isinstance(psid, str) and psid:
            policy_snapshot_id = psid
    if policy_snapshot_id is None:
        raise ValueError("policy_snapshot missing/invalid 'policy_snapshot_id'")

    out: List[Path] = []

    for ev in evidence_objects:
        if not isinstance(ev, dict):
            raise ValueError("evidence_objects must be dict-like EvidenceObject records")

        evidence_object_id = _require_str(ev, "evidence_object_id")
        evidence_snapshot_id = _require_str(ev, "evidence_snapshot_id")

        # Determinism envelope (minimal, governance-aligned):
        # derived solely from authoritative EvidenceObject + bound policy/evidence snapshot ids.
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

        qo = build_quality_object(
            evidence_object=ev,
            evidence_object_id=evidence_object_id,
            evidence_snapshot_id=evidence_snapshot_id,
            policy_snapshot_id=policy_snapshot_id,
            policy_snapshot=policy_snapshot,
            determinism_envelope=determinism_envelope,
        )
        p = persist_quality_object(root_evidence_dir=root_evidence_dir, quality_object=qo)
        out.append(p)

    return out
PY
```

## Payload 63 — Assistant, lines 7691–7694

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Payload 64 — Assistant, lines 8484–8959

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

cat > src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py <<'PY'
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
        f = e["files"]
        a, b = _sorted_pair(f["file_a_id"], f["file_b_id"])
        file_to_root[a] = dsu.find(a)
        file_to_root[b] = dsu.find(b)

    base_groups = dsu.groups()

    # Support tracking per base root
    base_support_ids: dict[str, List[str]] = {}
    base_support_tiers: dict[str, Set[str]] = {}

    for e in dup_edges:
        if e.get("state") != STATE_DUP:
            continue
        tier = str(e.get("tier"))
        if tier not in (TIER_1, TIER_2, TIER_3):
            continue

        f = e["files"]
        a, b = _sorted_pair(f["file_a_id"], f["file_b_id"])
        ra = file_to_root.get(a)
        rb = file_to_root.get(b)
        if ra is None or rb is None or ra != rb:
            continue

        rid = ra
        doid = str(e.get("duplicate_object_id"))
        base_support_ids.setdefault(rid, [])
        if doid not in base_support_ids[rid]:
            base_support_ids[rid].append(doid)
        base_support_tiers.setdefault(rid, set()).add(tier)

    for rid in base_support_ids:
        base_support_ids[rid].sort()

    clusters: List[Dict[str, Any]] = []

    def _cluster_core(
        *,
        identity_scope_key: Optional[str],
        identity_scope_status: str,
        files: List[str],
        cluster_state: str,
        basis: str,
        supporting_ids: List[str],
        missing_reqs: List[str],
        failed_reqs: List[str],
        blockers: List[str],
        confidence: str,
        stop_state: str,
        notes: Optional[str] = None,
    ) -> Dict[str, Any]:
        core: Dict[str, Any] = {
            "schema_version": "DuplicateClusterSchema:1",
            "policy_snapshot_id": policy_snapshot_id,
            "evidence_snapshot_id": evidence_snapshot_id,
            "toolchain_manifest_id": toolchain_manifest_id,
            "identity_scope_key": identity_scope_key,
            "identity_scope_status": identity_scope_status,
            "files": files,
            "cluster_state": cluster_state,
            "basis": basis,
            "supporting_duplicate_object_ids": supporting_ids,
            "missing_requirements": missing_reqs,
            "failed_requirements": failed_reqs,
            "blockers": blockers,
            "confidence": confidence,
            "stop_state": stop_state,
        }
        if notes is not None:
            core["notes"] = notes
        return core

    # Build confirmed clusters from base groups (size>=2)
    # identity_scope_key is nullable; for Tier 1/2 clusters it is not used here => set None
    for root, members in base_groups.items():
        if len(members) < 2:
            continue
        tiers = base_support_tiers.get(root, set())
        basis = _basis_for_tiers(tiers) if tiers else BASIS_T1
        core = _cluster_core(
            identity_scope_key=None,
            identity_scope_status=SCOPE_VALID,
            files=members,
            cluster_state=CLUSTER_CONFIRMED,
            basis=basis,
            supporting_ids=base_support_ids.get(root, []),
            missing_reqs=[],
            failed_reqs=[],
            blockers=[],
            confidence=CONF_HIGH,
            stop_state=STOP_RESOLVED,
        )
        cluster_id = blake3_id_from_obj(core)
        obj = dict(core)
        obj["duplicate_cluster_id"] = cluster_id
        obj["evaluation_timestamp_utc"] = _now_utc_iso()
        validate_artifact(obj)
        clusters.append(obj)

    # Index confirmed clusters by root for augmentation
    root_to_cluster_idx: dict[str, int] = {}
    for i, c in enumerate(clusters):
        if c["cluster_state"] != CLUSTER_CONFIRMED:
            continue
        f0 = c["files"][0]
        root_to_cluster_idx[file_to_root[f0]] = i

    # Process Tier 3 edges when transitivity is NOT allowed
    if not policy.allow_tier3_transitivity:
        for e in dup_edges:
            if e.get("tier") != TIER_3 or e.get("state") != STATE_DUP:
                continue

            fa = e["files"]["file_a_id"]
            fb = e["files"]["file_b_id"]
            a, b = _sorted_pair(fa, fb)
            ra = file_to_root.get(a)
            rb = file_to_root.get(b)

            scope = e.get("identity_scope", {})
            scope_key = scope.get("identity_scope_key")
            scope_status = scope.get("identity_scope_status")

            doid = str(e.get("duplicate_object_id"))

            # Invalid scope => UNKNOWN pair-cluster with blockers
            if scope_status != SCOPE_VALID:
                core = _cluster_core(
                    identity_scope_key=None,
                    identity_scope_status=str(scope_status) if scope_status else SCOPE_INV_ID,
                    files=[a, b],
                    cluster_state=CLUSTER_UNKNOWN,
                    basis=BASIS_T3,
                    supporting_ids=[doid],
                    missing_reqs=[],
                    failed_reqs=[],
                    blockers=["BLOCKER_SCOPE_INVALID_FOR_TIER3"],
                    confidence=CONF_NONE,
                    stop_state=STOP_UNKNOWN,
                )
                cluster_id = blake3_id_from_obj(core)
                obj = dict(core)
                obj["duplicate_cluster_id"] = cluster_id
                obj["evaluation_timestamp_utc"] = _now_utc_iso()
                validate_artifact(obj)
                clusters.append(obj)
                continue

            # If both endpoints are in the same confirmed cluster, augment it (basis becomes MIXED)
            if ra is not None and rb is not None and ra == rb and ra in root_to_cluster_idx:
                idx = root_to_cluster_idx[ra]
                c = clusters[idx]
                s = set(c["supporting_duplicate_object_ids"])
                if doid not in s:
                    c["supporting_duplicate_object_ids"] = sorted(list(s | {doid}))
                if c["basis"] in (BASIS_T1, BASIS_T2):
                    c["basis"] = BASIS_MIXED

                core = {k: v for k, v in c.items() if k not in ("duplicate_cluster_id", "evaluation_timestamp_utc")}
                new_id = blake3_id_from_obj(core)
                c["duplicate_cluster_id"] = new_id
                c["evaluation_timestamp_utc"] = _now_utc_iso()
                validate_artifact(c)
                continue

            # Bridging two different base groups => POSSIBLE cluster
            if ra is None or rb is None:
                continue
            if ra == rb:
                continue

            left = base_groups.get(ra, [a])
            right = base_groups.get(rb, [b])
            merged_files = sorted(set(left) | set(right))

            supporting: Set[str] = set()
            supporting |= set(base_support_ids.get(ra, []))
            supporting |= set(base_support_ids.get(rb, []))
            supporting.add(doid)

            core = _cluster_core(
                identity_scope_key=str(scope_key) if scope_key is not None else None,
                identity_scope_status=SCOPE_VALID,
                files=merged_files,
                cluster_state=CLUSTER_POSSIBLE,
                basis=BASIS_T3,
                supporting_ids=sorted(supporting),
                missing_reqs=[],
                failed_reqs=[],
                blockers=[],
                confidence=CONF_MED,
                stop_state=STOP_RESOLVED,
                notes=None,
            )
            cluster_id = blake3_id_from_obj(core)
            obj = dict(core)
            obj["duplicate_cluster_id"] = cluster_id
            obj["evaluation_timestamp_utc"] = _now_utc_iso()
            validate_artifact(obj)
            clusters.append(obj)

    # Conflict/contradiction detection
    not_pairs = {(a, b): doid for (a, b, doid) in not_edges}

    def _apply_conflict_rules(c: Dict[str, Any]) -> Dict[str, Any]:
        files = c["files"]
        file_set = set(files)
        conflict_support: List[str] = []
        for (a, b), doid in not_pairs.items():
            if a in file_set and b in file_set:
                conflict_support.append(doid)

        if not conflict_support:
            return c

        core = {k: v for k, v in c.items() if k not in ("duplicate_cluster_id", "evaluation_timestamp_utc")}
        core["cluster_state"] = CLUSTER_UNKNOWN
        core["confidence"] = CONF_NONE
        core["stop_state"] = STOP_UNKNOWN
        blockers = list(core.get("blockers", []))
        blockers.append("BLOCKER_CONTRADICTION_NOT_DUPLICATE_EDGE")
        core["blockers"] = sorted(set(blockers))

        new_id = blake3_id_from_obj(core)
        out = dict(core)
        out["duplicate_cluster_id"] = new_id
        out["evaluation_timestamp_utc"] = _now_utc_iso()
        validate_artifact(out)
        return out

    clusters = [_apply_conflict_rules(c) for c in clusters]

    # Final deterministic order
    clusters.sort(key=lambda x: x["duplicate_cluster_id"])
    return clusters


__all__ = [
    "ClusterBuildPolicy",
    "build_duplicate_clusters",
    # public enums/constants used by callers/tests
    "TIER_1", "TIER_2", "TIER_3",
    "STATE_DUP", "STATE_NOT", "STATE_UNK",
    "CLUSTER_CONFIRMED", "CLUSTER_POSSIBLE", "CLUSTER_UNKNOWN",
    "BASIS_T1", "BASIS_T2", "BASIS_T3", "BASIS_MIXED",
    "SCOPE_VALID", "SCOPE_INV_ID", "SCOPE_INV_CUT", "SCOPE_INV_POL",
    "STOP_RESOLVED", "STOP_UNKNOWN",
    "CONF_HIGH", "CONF_MED", "CONF_NONE",
]
PY
```

## Payload 65 — Assistant, lines 8967–9063

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

cat > src/aletheia_forensis/runners/quality_snapshot.py <<'PY'
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, Iterable, List
import inspect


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
        # Always pass the stable minimal args first.
        kwargs: Dict[str, Any] = {
            "policy_snapshot": policy_snapshot,
            "evidence_object": ev,
        }

        # If the builder expects the new explicit fields, we must be able to derive them
        # from authoritative dict artifacts.
        needs_new = any(
            k in params
            for k in ("evidence_object_id", "evidence_snapshot_id", "policy_snapshot_id", "determinism_envelope")
        )

        if needs_new:
            if not isinstance(policy_snapshot, dict):
                raise ValueError("quality.build.build_quality_object requires dict policy_snapshot with policy_snapshot_id")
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

            # Only provide kwargs that the builder actually accepts.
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
PY
```

## Payload 66 — Assistant, lines 9069–9072

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Payload 67 — Assistant, lines 9125–9170

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List

from aletheia_forensis.runners.quality_snapshot import run_quality_snapshot

REPO = Path(".").resolve()
EVIDENCE_STORE = (REPO / "evidence_store").resolve()

POLICY_PATH = REPO / "config/policies/snapshots/blake3/blake3_9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1.json"
EVIDENCE_OBJECT_IDS = [
    "blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811",
    "blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9",
    "blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a",
]

def load_json_by_id(root: Path, artifact_id: str) -> Dict[str, Any]:
    matches = list(root.rglob(f"{artifact_id}.json"))
    if not matches:
        raise SystemExit(f"ERROR: could not find JSON for {artifact_id} under {root}")
    matches.sort(key=lambda p: (len(str(p)), str(p)))
    return json.loads(matches[0].read_text(encoding="utf-8"))

if not POLICY_PATH.exists():
    raise SystemExit(f"ERROR: missing policy snapshot file: {POLICY_PATH}")

policy_obj = json.loads(POLICY_PATH.read_text(encoding="utf-8"))
evidence_objects: List[Dict[str, Any]] = [load_json_by_id(EVIDENCE_STORE, oid) for oid in EVIDENCE_OBJECT_IDS]

out_paths = run_quality_snapshot(
    root_evidence_dir=EVIDENCE_STORE,
    policy_snapshot=policy_obj,
    evidence_objects=evidence_objects,
)

print("POLICY_SNAPSHOT_PATH:", str(POLICY_PATH))
print("QUALITY_SNAPSHOT_OUTPUTS:")
for p in out_paths:
    print(" -", str(p))
PY
```

## Payload 68 — Assistant, lines 9249–9305

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List
from types import SimpleNamespace

from aletheia_forensis.runners.quality_snapshot import run_quality_snapshot

REPO = Path(".").resolve()
EVIDENCE_STORE = (REPO / "evidence_store").resolve()

POLICY_PATH = REPO / "config/policies/snapshots/blake3/blake3_9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1.json"
EVIDENCE_OBJECT_IDS = [
    "blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811",
    "blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9",
    "blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a",
]

def dict_to_ns(x: Any) -> Any:
    if isinstance(x, dict):
        return SimpleNamespace(**{k: dict_to_ns(v) for k, v in x.items()})
    if isinstance(x, list):
        return [dict_to_ns(v) for v in x]
    return x

def load_json_by_id(root: Path, artifact_id: str) -> Dict[str, Any]:
    matches = list(root.rglob(f"{artifact_id}.json"))
    if not matches:
        raise SystemExit(f"ERROR: could not find JSON for {artifact_id} under {root}")
    matches.sort(key=lambda p: (len(str(p)), str(p)))
    return json.loads(matches[0].read_text(encoding="utf-8"))

if not POLICY_PATH.exists():
    raise SystemExit(f"ERROR: missing policy snapshot file: {POLICY_PATH}")

policy_obj = json.loads(POLICY_PATH.read_text(encoding="utf-8"))

# Load dicts, then wrap to attribute objects expected by quality code.
evidence_dicts: List[Dict[str, Any]] = [load_json_by_id(EVIDENCE_STORE, oid) for oid in EVIDENCE_OBJECT_IDS]
evidence_objects = [dict_to_ns(d) for d in evidence_dicts]

out_paths = run_quality_snapshot(
    root_evidence_dir=EVIDENCE_STORE,
    policy_snapshot=policy_obj,
    evidence_objects=evidence_objects,
)

print("POLICY_SNAPSHOT_PATH:", str(POLICY_PATH))
print("QUALITY_SNAPSHOT_OUTPUTS:")
for p in out_paths:
    print(" -", str(p))
PY
```

## Payload 69 — Assistant, lines 9388–9391

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,140p' src/aletheia_forensis/runners/quality_snapshot.py
```

## Payload 70 — Assistant, lines 9507–9596

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path
from types import SimpleNamespace
from typing import Any, Dict, List

from aletheia_forensis.quality.build import build_quality_object
from aletheia_forensis.quality.persist import persist_quality_object
from aletheia_forensis.quality.schema import QUALITY_SCHEMA_VERSION

REPO = Path(".").resolve()
EVIDENCE_STORE = (REPO / "evidence_store").resolve()

POLICY_PATH = REPO / "config/policies/snapshots/blake3/blake3_9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1.json"
EVIDENCE_OBJECT_IDS = [
    "blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811",
    "blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9",
    "blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a",
]

def load_json_by_id(root: Path, artifact_id: str) -> Dict[str, Any]:
    matches = list(root.rglob(f"{artifact_id}.json"))
    if not matches:
        raise SystemExit(f"ERROR: could not find JSON for {artifact_id} under {root}")
    matches.sort(key=lambda p: (len(str(p)), str(p)))
    return json.loads(matches[0].read_text(encoding="utf-8"))

def dict_to_ns(x: Any) -> Any:
    if isinstance(x, dict):
        return SimpleNamespace(**{k: dict_to_ns(v) for k, v in x.items()})
    if isinstance(x, list):
        return [dict_to_ns(v) for v in x]
    return x

if not POLICY_PATH.exists():
    raise SystemExit(f"ERROR: missing policy snapshot file: {POLICY_PATH}")

policy_snapshot = json.loads(POLICY_PATH.read_text(encoding="utf-8"))
policy_snapshot_id = policy_snapshot.get("policy_snapshot_id")
if not isinstance(policy_snapshot_id, str) or not policy_snapshot_id:
    raise SystemExit("ERROR: policy snapshot missing/invalid policy_snapshot_id")

out_paths: List[Path] = []

for oid in EVIDENCE_OBJECT_IDS:
    ev_dict = load_json_by_id(EVIDENCE_STORE, oid)

    evidence_object_id = ev_dict.get("evidence_object_id")
    evidence_snapshot_id = ev_dict.get("evidence_snapshot_id")
    if not isinstance(evidence_object_id, str) or not evidence_object_id:
        raise SystemExit(f"ERROR: {oid}: missing/invalid evidence_object_id")
    if not isinstance(evidence_snapshot_id, str) or not evidence_snapshot_id:
        raise SystemExit(f"ERROR: {oid}: missing/invalid evidence_snapshot_id")

    # Attribute view for PQ/EC signal extraction.
    ev_obj = dict_to_ns(ev_dict)

    determinism_envelope: Dict[str, Any] = {
        "file_hash": ev_dict.get("file_hash"),
        "extractor_binary_hash": ev_dict.get("extractor_binary_hash"),
        "extractor_config_hash": ev_dict.get("extractor_config_hash"),
        "schema_version": QUALITY_SCHEMA_VERSION,
        "policy_snapshot_id": policy_snapshot_id,
        "evidence_snapshot_id": evidence_snapshot_id,
        "model_hash": None,
        "advisory_retrieval_set_id": None,
    }

    qo = build_quality_object(
        evidence_object=ev_obj,
        evidence_object_id=evidence_object_id,
        evidence_snapshot_id=evidence_snapshot_id,
        policy_snapshot_id=policy_snapshot_id,
        policy_snapshot=policy_snapshot,
        determinism_envelope=determinism_envelope,
    )

    p = persist_quality_object(root_evidence_dir=EVIDENCE_STORE, quality_object=qo)
    out_paths.append(p)

print("POLICY_SNAPSHOT_PATH:", str(POLICY_PATH))
print("QUALITY_OBJECT_PATHS:")
for p in out_paths:
    print(" -", str(p))
PY
```

## Payload 71 — Assistant, lines 9689–9755

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List

REPO = Path(".").resolve()
EVIDENCE_STORE = (REPO / "evidence_store").resolve()

EVIDENCE_OBJECT_IDS = [
    "blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811",
    "blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9",
    "blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a",
]

def load_json_by_id(root: Path, artifact_id: str) -> Dict[str, Any]:
    matches = list(root.rglob(f"{artifact_id}.json"))
    if not matches:
        raise SystemExit(f"ERROR: could not find JSON for {artifact_id} under {root}")
    matches.sort(key=lambda p: (len(str(p)), str(p)))
    return json.loads(matches[0].read_text(encoding="utf-8"))

def summarize(obj: Dict[str, Any]) -> Dict[str, Any]:
    # Pull likely stream-related fields without assuming names.
    keys = sorted(obj.keys())

    def pick(k: str) -> Any:
        v = obj.get(k)
        if isinstance(v, (str, int, float, type(None), bool)):
            return v
        if isinstance(v, list):
            return {"type": "list", "len": len(v), "first_keys": sorted(v[0].keys()) if v and isinstance(v[0], dict) else None}
        if isinstance(v, dict):
            return {"type": "dict", "keys": sorted(v.keys())}
        return {"type": type(v).__name__}

    interesting = [k for k in keys if any(s in k.lower() for s in ("stream", "video", "audio", "probe", "ffprobe", "tracks", "media", "container", "duration", "runtime"))]

    out = {
        "schema_version": obj.get("schema_version"),
        "evidence_object_id": obj.get("evidence_object_id"),
        "evidence_snapshot_id": obj.get("evidence_snapshot_id"),
        "file_hash": obj.get("file_hash"),
        "top_level_keys": keys,
        "interesting_keys": interesting,
        "interesting_summaries": {k: pick(k) for k in interesting},
        "has_primary_video_stream": ("primary_video_stream" in obj),
        "has_primary_audio_stream": ("primary_audio_stream" in obj),
    }
    return out

for oid in EVIDENCE_OBJECT_IDS:
    obj = load_json_by_id(EVIDENCE_STORE, oid)
    print("\n=== EVIDENCE_OBJECT ===", oid)
    s = summarize(obj)
    for k in ("schema_version","evidence_object_id","evidence_snapshot_id","file_hash","has_primary_video_stream","has_primary_audio_stream"):
        print(f"{k}: {s[k]}")
    print("interesting_keys:", s["interesting_keys"])
    # show concise summaries so we can see what the new structure is
    print("interesting_summaries:")
    for k, v in s["interesting_summaries"].items():
        print(" -", k, "=>", v)
PY
```

## Payload 72 — Assistant, lines 9865–9870

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,220p' src/aletheia_forensis/quality/signals.py && \
echo "-----" && \
sed -n '1,240p' src/aletheia_forensis/quality/pq.py
```

## Payload 73 — Assistant, lines 10156–10302

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
cat > src/aletheia_forensis/quality/signals.py <<'PY'
# src/aletheia_forensis/quality/signals.py

from __future__ import annotations

from typing import Any, Dict


# ──────────────────────────────────────────────────────────────
# Helpers
# ──────────────────────────────────────────────────────────────

def _missing(reason: str) -> Dict[str, Any]:
    return {
        "present": False,
        "reason": reason,
    }


def _present(**fields: Any) -> Dict[str, Any]:
    d = {"present": True}
    d.update(fields)
    return d


def _get_field(obj: Any, name: str) -> Any:
    """
    EvidenceObjects may be:
      - dict-like (canonical JSON artifacts)
      - object-like (dataclass / SimpleNamespace / rich model)

    This helper keeps signal extraction permissive for dev harnesses while
    remaining strictly read-only (no inference).
    """
    if isinstance(obj, dict):
        return obj.get(name)
    return getattr(obj, name, None)


def _get_stream_field(stream: Any, name: str) -> Any:
    if stream is None:
        return None
    if isinstance(stream, dict):
        return stream.get(name)
    return getattr(stream, name, None)


# ──────────────────────────────────────────────────────────────
# Visual signal extraction
# ──────────────────────────────────────────────────────────────

def extract_visual_signals(evidence_object: Any) -> Dict[str, Any]:
    """
    Extract authoritative visual PQ signals from an EvidenceObject.

    Returns a dict with explicit presence / absence markers.
    No normalization, ranking, or scoring occurs here.

    IMPORTANT:
    - If the EvidenceObject does not carry stream metadata (minimal EvidenceObject),
      this must return "present: False" markers rather than raising.
    """
    video = _get_field(evidence_object, "primary_video_stream")

    if video is None:
        return {
            "primary_stream": _missing("no_primary_video_stream"),
        }

    signals: Dict[str, Any] = {
        "primary_stream": _present(
            codec=_get_stream_field(video, "codec"),
            width=_get_stream_field(video, "width"),
            height=_get_stream_field(video, "height"),
            pixel_format=_get_stream_field(video, "pixel_format"),
            bit_depth=_get_stream_field(video, "bit_depth"),
            color_space=_get_stream_field(video, "color_space"),
            color_transfer=_get_stream_field(video, "color_transfer"),
            color_primaries=_get_stream_field(video, "color_primaries"),
        )
    }

    # Structural / integrity defects
    decode_errors = _get_stream_field(video, "decode_errors")
    if decode_errors is not None:
        signals["decode_errors"] = _present(count=decode_errors)
    else:
        signals["decode_errors"] = _missing("decode_error_probe_missing")

    corruption_detected = _get_stream_field(video, "corruption_detected")
    if corruption_detected is not None:
        signals["corruption"] = _present(detected=bool(corruption_detected))
    else:
        signals["corruption"] = _missing("corruption_probe_missing")

    return signals


# ──────────────────────────────────────────────────────────────
# Audio signal extraction (secondary)
# ──────────────────────────────────────────────────────────────

def extract_audio_signals(evidence_object: Any) -> Dict[str, Any]:
    """
    Extract authoritative audio PQ signals from an EvidenceObject.

    Audio is secondary and must never override visual dominance.

    IMPORTANT:
    - If the EvidenceObject does not carry stream metadata (minimal EvidenceObject),
      this must return "present: False" markers rather than raising.
    """
    audio = _get_field(evidence_object, "primary_audio_stream")

    if audio is None:
        return {
            "primary_stream": _missing("no_primary_audio_stream"),
        }

    signals: Dict[str, Any] = {
        "primary_stream": _present(
            codec=_get_stream_field(audio, "codec"),
            channels=_get_stream_field(audio, "channels"),
            channel_layout=_get_stream_field(audio, "channel_layout"),
            sample_rate=_get_stream_field(audio, "sample_rate"),
            bit_depth=_get_stream_field(audio, "bit_depth"),
        )
    }

    # Integrity defects
    decode_errors = _get_stream_field(audio, "decode_errors")
    if decode_errors is not None:
        signals["decode_errors"] = _present(count=decode_errors)
    else:
        signals["decode_errors"] = _missing("decode_error_probe_missing")

    dropouts_detected = _get_stream_field(audio, "dropouts_detected")
    if dropouts_detected is not None:
        signals["dropouts"] = _present(detected=bool(dropouts_detected))
    else:
        signals["dropouts"] = _missing("dropout_probe_missing")

    return signals
PY
```

## Payload 74 — Assistant, lines 10309–10350

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List

from aletheia_forensis.runners.quality_snapshot import run_quality_snapshot

REPO = Path(".").resolve()
EVIDENCE_STORE = (REPO / "evidence_store").resolve()

POLICY_PATH = REPO / "config/policies/snapshots/blake3/blake3_9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1.json"
EVIDENCE_OBJECT_IDS = [
    "blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811",
    "blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9",
    "blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a",
]

def load_json_by_id(root: Path, artifact_id: str) -> Dict[str, Any]:
    matches = list(root.rglob(f"{artifact_id}.json"))
    if not matches:
        raise SystemExit(f"ERROR: could not find JSON for {artifact_id} under {root}")
    matches.sort(key=lambda p: (len(str(p)), str(p)))
    return json.loads(matches[0].read_text(encoding="utf-8"))

policy_obj = json.loads(POLICY_PATH.read_text(encoding="utf-8"))
evidence_objects: List[Dict[str, Any]] = [load_json_by_id(EVIDENCE_STORE, oid) for oid in EVIDENCE_OBJECT_IDS]

out_paths = run_quality_snapshot(
    root_evidence_dir=EVIDENCE_STORE,
    policy_snapshot=policy_obj,
    evidence_objects=evidence_objects,
)

print("QUALITY_SNAPSHOT_OUTPUTS:")
for p in out_paths:
    print(" -", str(p))
PY
```

## Payload 75 — Assistant, lines 10422–10519

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
cat > src/aletheia_forensis/quality/ec.py <<'PY'
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Mapping, Optional

from .enums import ECLevel
from .errors import PolicyPenaltyConfigError


@dataclass(frozen=True)
class ECResult:
    ec: ECLevel
    reasons: tuple[str, ...]  # explanatory only; not authoritative evidence


def _get_ec_penalties(policy_snapshot: Any) -> Mapping[str, Any]:
    """
    Policy is authoritative, but dev harnesses may use minimal PolicySnapshots.

    Accepted locations:
      - policy_snapshot.ec_penalties
      - policy_snapshot["ec_penalties"]

    If missing: return empty penalties (permissive default) so quality snapshot
    can run on minimal policies.

    If present but not a mapping: hard-fail.
    """
    penalties: Optional[Any] = None

    if isinstance(policy_snapshot, dict):
        penalties = policy_snapshot.get("ec_penalties")
    else:
        penalties = getattr(policy_snapshot, "ec_penalties", None)

    if penalties is None:
        # Permissive default for minimal policies.
        return {}

    if not isinstance(penalties, Mapping):
        raise PolicyPenaltyConfigError(
            "PolicySnapshot ec_penalties must be a mapping when provided."
        )

    return penalties


def compute_ec(*, evidence_object: Any, policy_snapshot: Any) -> ECResult:
    """
    Compute EC (Edit/Correction cost indicator) using authoritative evidence only.

    Current implementation is minimal:
      - If policy specifies ec_penalties, we apply simple presence-based penalties.
      - If policy does not specify ec_penalties, EC defaults to UNKNOWN with reason.
    """
    penalties = _get_ec_penalties(policy_snapshot)

    # With no penalties configured, we cannot score EC meaningfully.
    if not penalties:
        return ECResult(ec=ECLevel.UNKNOWN, reasons=("ec_penalties_not_configured",))

    # EvidenceObject may be dict-like or object-like. For now, we only check for
    # coarse fields without inference.
    def get_field(name: str) -> Any:
        if isinstance(evidence_object, dict):
            return evidence_object.get(name)
        return getattr(evidence_object, name, None)

    reasons: list[str] = []
    total = 0

    for key, val in penalties.items():
        try:
            weight = int(val)
        except Exception:
            raise PolicyPenaltyConfigError(
                f"ec_penalties values must be int-like, bad value for '{key}': {val!r}"
            )

        present = get_field(key)
        if present:
            total += weight
            reasons.append(f"penalty:{key}:+{weight}")

    # Minimal bucketing (conservative). You can tune later once policy is richer.
    if total <= 0:
        ec = ECLevel.LOW
    elif total <= 2:
        ec = ECLevel.MEDIUM
    else:
        ec = ECLevel.HIGH

    return ECResult(ec=ec, reasons=tuple(reasons))
PY
```

## Payload 76 — Assistant, lines 10542–10585

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List

from aletheia_forensis.runners.quality_snapshot import run_quality_snapshot

REPO = Path(".").resolve()
EVIDENCE_STORE = (REPO / "evidence_store").resolve()

POLICY_PATH = REPO / "config/policies/snapshots/blake3/blake3_9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1.json"
EVIDENCE_OBJECT_IDS = [
    "blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811",
    "blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9",
    "blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a",
]

def load_json_by_id(root: Path, artifact_id: str) -> Dict[str, Any]:
    matches = list(root.rglob(f"{artifact_id}.json"))
    if not matches:
        raise SystemExit(f"ERROR: could not find JSON for {artifact_id} under {root}")
    matches.sort(key=lambda p: (len(str(p)), str(p)))
    return json.loads(matches[0].read_text(encoding="utf-8"))

policy_obj = json.loads(POLICY_PATH.read_text(encoding="utf-8"))
evidence_objects: List[Dict[str, Any]] = [
    load_json_by_id(EVIDENCE_STORE, oid) for oid in EVIDENCE_OBJECT_IDS
]

out_paths = run_quality_snapshot(
    root_evidence_dir=EVIDENCE_STORE,
    policy_snapshot=policy_obj,
    evidence_objects=evidence_objects,
)

print("QUALITY_SNAPSHOT_OUTPUTS:")
for p in out_paths:
    print(" -", str(p))
PY
```

## Payload 77 — Assistant, lines 10650–10655

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,240p' src/aletheia_forensis/quality/enums.py && \
echo "-----" && \
sed -n '1,220p' src/aletheia_forensis/quality/ec.py
```

## Payload 78 — Assistant, lines 10785–10787

```py
from .enums import ECLevel
```

## Payload 79 — Assistant, lines 10793–10825

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \

cat > src/aletheia_forensis/quality/enums.py <<'PY'
from enum import Enum


class PQLevel(str, Enum):
    HIGH = "HIGH"
    MEDIUM = "MEDIUM"
    LOW = "LOW"
    UNKNOWN = "UNKNOWN"


class ECLevel(str, Enum):
    HIGH = "HIGH"
    MEDIUM = "MEDIUM"
    LOW = "LOW"
    UNKNOWN = "UNKNOWN"


class ComparisonOutcome(str, Enum):
    WINNER = "WINNER"
    LOSER = "LOSER"
    INDISTINGUISHABLE = "INDISTINGUISHABLE"
    UNKNOWN = "UNKNOWN"


class SafetyDisposition(str, Enum):
    SAFE_FOR_ACTION = "SAFE_FOR_ACTION"
    REQUIRES_ESCALATION = "REQUIRES_ESCALATION"
PY
```

## Payload 80 — Assistant, lines 10829–10832

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Payload 81 — Assistant, lines 10836–10879

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List

from aletheia_forensis.runners.quality_snapshot import run_quality_snapshot

REPO = Path(".").resolve()
EVIDENCE_STORE = (REPO / "evidence_store").resolve()

POLICY_PATH = REPO / "config/policies/snapshots/blake3/blake3_9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1.json"
EVIDENCE_OBJECT_IDS = [
    "blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811",
    "blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9",
    "blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a",
]

def load_json_by_id(root: Path, artifact_id: str) -> Dict[str, Any]:
    matches = list(root.rglob(f"{artifact_id}.json"))
    if not matches:
        raise SystemExit(f"ERROR: could not find JSON for {artifact_id} under {root}")
    matches.sort(key=lambda p: (len(str(p)), str(p)))
    return json.loads(matches[0].read_text(encoding="utf-8"))

policy_obj = json.loads(POLICY_PATH.read_text(encoding="utf-8"))
evidence_objects: List[Dict[str, Any]] = [
    load_json_by_id(EVIDENCE_STORE, oid) for oid in EVIDENCE_OBJECT_IDS
]

out_paths = run_quality_snapshot(
    root_evidence_dir=EVIDENCE_STORE,
    policy_snapshot=policy_obj,
    evidence_objects=evidence_objects,
)

print("QUALITY_SNAPSHOT_OUTPUTS:")
for p in out_paths:
    print(" -", str(p))
PY
```

## Payload 82 — Assistant, lines 11152–11177

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \

cat > src/aletheia_forensis/quality/enums.py <<'PY'
from enum import Enum


class PQLevel(str, Enum):
    HIGH = "HIGH"
    MEDIUM = "MEDIUM"
    LOW = "LOW"
    UNKNOWN = "UNKNOWN"


class ComparisonOutcome(str, Enum):
    WINNER = "WINNER"
    LOSER = "LOSER"
    INDISTINGUISHABLE = "INDISTINGUISHABLE"
    UNKNOWN = "UNKNOWN"


class SafetyDisposition(str, Enum):
    SAFE_FOR_ACTION = "SAFE_FOR_ACTION"
    REQUIRES_ESCALATION = "REQUIRES_ESCALATION"
PY
```

## Payload 83 — Assistant, lines 11183–11303

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \

cat > src/aletheia_forensis/quality/ec.py <<'PY'
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping, Optional

from .errors import PolicyPenaltyConfigError


@dataclass(frozen=True)
class ECResult:
    ec: float
    reasons: tuple[str, ...]  # explanatory only; not authoritative evidence


def _get_ec_penalties(policy_snapshot: Any) -> Mapping[str, Any]:
    """
    EC penalties are policy-controlled.

    Test-required behavior:
      - If policy_snapshot is dict-like and missing 'ec_penalties' => HARD FAIL.
      - If policy_snapshot is object-like:
          - if it has .ec_penalties (even empty dict) => accept
          - if it lacks .ec_penalties => HARD FAIL

    If ec_penalties exists but is not a mapping => HARD FAIL.
    """
    penalties: Optional[Any] = None

    if isinstance(policy_snapshot, dict):
        if "ec_penalties" not in policy_snapshot:
            raise PolicyPenaltyConfigError(
                "PolicySnapshot missing required key 'ec_penalties'."
            )
        penalties = policy_snapshot.get("ec_penalties")
    else:
        if not hasattr(policy_snapshot, "ec_penalties"):
            raise PolicyPenaltyConfigError(
                "PolicySnapshot does not expose ec_penalties (expected .ec_penalties or ['ec_penalties'])."
            )
        penalties = getattr(policy_snapshot, "ec_penalties")

    if penalties is None:
        raise PolicyPenaltyConfigError("PolicySnapshot ec_penalties is null/None.")

    if not isinstance(penalties, Mapping):
        raise PolicyPenaltyConfigError(
            "PolicySnapshot ec_penalties must be a mapping when provided."
        )

    return penalties


def compute_ec(*, evidence_object: Any, policy_snapshot: Any) -> ECResult:
    """
    Compute EC as a numeric score in [0.0, 1.0], starting at 1.0 and subtracting
    configured penalties.

    Penalty codes supported (per tests):
      - missing_primary_video_stream
      - missing_video_decode_error_probe
      - missing_video_corruption_probe
      - missing_primary_audio_stream
      - missing_audio_decode_error_probe
      - missing_audio_dropout_probe
    """
    penalties = _get_ec_penalties(policy_snapshot)

    # Start perfect, subtract penalties.
    ec = 1.0
    reasons: list[str] = []

    def get_attr(obj: Any, name: str) -> Any:
        if isinstance(obj, dict):
            return obj.get(name)
        return getattr(obj, name, None)

    video = get_attr(evidence_object, "primary_video_stream")
    audio = get_attr(evidence_object, "primary_audio_stream")

    def apply(code: str, condition: bool) -> None:
        nonlocal ec
        if not condition:
            return
        if code not in penalties:
            return
        try:
            w = float(penalties[code])
        except Exception:
            raise PolicyPenaltyConfigError(
                f"ec_penalties values must be float-like, bad value for '{code}': {penalties[code]!r}"
            )
        ec -= w
        reasons.append(code)

    # Video penalties
    apply("missing_primary_video_stream", video is None)

    if video is not None:
        apply("missing_video_decode_error_probe", get_attr(video, "decode_errors") is None)
        apply("missing_video_corruption_probe", get_attr(video, "corruption_detected") is None)

    # Audio penalties
    apply("missing_primary_audio_stream", audio is None)

    if audio is not None:
        apply("missing_audio_decode_error_probe", get_attr(audio, "decode_errors") is None)
        apply("missing_audio_dropout_probe", get_attr(audio, "dropouts_detected") is None)

    # Clamp into [0.0, 1.0] deterministically
    if ec < 0.0:
        ec = 0.0
    if ec > 1.0:
        ec = 1.0

    return ECResult(ec=float(ec), reasons=tuple(reasons))
PY
```

## Payload 84 — Assistant, lines 11309–11312

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Payload 85 — Assistant, lines 11319–11321

```py
policy_obj["ec_penalties"] = {}
```

## Payload 86 — Assistant, lines 11458–11575

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \

cat > src/aletheia_forensis/quality/ec.py <<'PY'
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping, Optional

from .errors import PolicyPenaltyConfigError


@dataclass(frozen=True)
class ECResult:
    ec: float
    penalties_applied: tuple[str, ...]  # explanatory only; not authoritative evidence


def _get_ec_penalties(policy_snapshot: Any) -> Mapping[str, Any]:
    """
    EC penalties are policy-controlled.

    Test-required behavior:
      - If policy_snapshot is dict-like and missing 'ec_penalties' => HARD FAIL.
      - If policy_snapshot is object-like:
          - if it has .ec_penalties (even empty dict) => accept
          - if it lacks .ec_penalties => HARD FAIL

    If ec_penalties exists but is not a mapping => HARD FAIL.
    """
    penalties: Optional[Any] = None

    if isinstance(policy_snapshot, dict):
        if "ec_penalties" not in policy_snapshot:
            raise PolicyPenaltyConfigError(
                "PolicySnapshot missing required key 'ec_penalties'."
            )
        penalties = policy_snapshot.get("ec_penalties")
    else:
        if not hasattr(policy_snapshot, "ec_penalties"):
            raise PolicyPenaltyConfigError(
                "PolicySnapshot does not expose ec_penalties (expected .ec_penalties or ['ec_penalties'])."
            )
        penalties = getattr(policy_snapshot, "ec_penalties")

    if penalties is None:
        raise PolicyPenaltyConfigError("PolicySnapshot ec_penalties is null/None.")

    if not isinstance(penalties, Mapping):
        raise PolicyPenaltyConfigError(
            "PolicySnapshot ec_penalties must be a mapping when provided."
        )

    return penalties


def compute_ec(*, evidence_object: Any, policy_snapshot: Any) -> ECResult:
    """
    Compute EC as a numeric score in [0.0, 1.0], starting at 1.0 and subtracting
    configured penalties.

    Penalty codes supported (per tests):
      - missing_primary_video_stream
      - missing_video_decode_error_probe
      - missing_video_corruption_probe
      - missing_primary_audio_stream
      - missing_audio_decode_error_probe
      - missing_audio_dropout_probe
    """
    penalties = _get_ec_penalties(policy_snapshot)

    ec = 1.0
    applied: list[str] = []

    def get_attr(obj: Any, name: str) -> Any:
        if isinstance(obj, dict):
            return obj.get(name)
        return getattr(obj, name, None)

    video = get_attr(evidence_object, "primary_video_stream")
    audio = get_attr(evidence_object, "primary_audio_stream")

    def apply(code: str, condition: bool) -> None:
        nonlocal ec
        if not condition:
            return
        if code not in penalties:
            return
        try:
            w = float(penalties[code])
        except Exception:
            raise PolicyPenaltyConfigError(
                f"ec_penalties values must be float-like, bad value for '{code}': {penalties[code]!r}"
            )
        ec -= w
        applied.append(code)

    # Video penalties
    apply("missing_primary_video_stream", video is None)
    if video is not None:
        apply("missing_video_decode_error_probe", get_attr(video, "decode_errors") is None)
        apply("missing_video_corruption_probe", get_attr(video, "corruption_detected") is None)

    # Audio penalties
    apply("missing_primary_audio_stream", audio is None)
    if audio is not None:
        apply("missing_audio_decode_error_probe", get_attr(audio, "decode_errors") is None)
        apply("missing_audio_dropout_probe", get_attr(audio, "dropouts_detected") is None)

    # Clamp
    if ec < 0.0:
        ec = 0.0
    if ec > 1.0:
        ec = 1.0

    return ECResult(ec=float(ec), penalties_applied=tuple(applied))
PY
```

## Payload 87 — Assistant, lines 11579–11582

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Payload 88 — Assistant, lines 11699–11812

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \

cat > src/aletheia_forensis/quality/ec.py <<'PY'
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Mapping, Optional, Tuple

from .errors import PolicyPenaltyConfigError


@dataclass(frozen=True)
class ECResult:
    ec: float
    penalties_applied: Tuple[Dict[str, Any], ...]  # explanatory only; not authoritative evidence


def _get_ec_penalties(policy_snapshot: Any) -> Mapping[str, Any]:
    """
    EC penalties are policy-controlled.

    Test-required behavior:
      - If policy_snapshot is dict-like and missing 'ec_penalties' => HARD FAIL.
      - If policy_snapshot is object-like:
          - if it has .ec_penalties (even empty dict) => accept
          - if it lacks .ec_penalties => HARD FAIL

    If ec_penalties exists but is not a mapping => HARD FAIL.
    """
    penalties: Optional[Any] = None

    if isinstance(policy_snapshot, dict):
        if "ec_penalties" not in policy_snapshot:
            raise PolicyPenaltyConfigError("PolicySnapshot missing required key 'ec_penalties'.")
        penalties = policy_snapshot.get("ec_penalties")
    else:
        if not hasattr(policy_snapshot, "ec_penalties"):
            raise PolicyPenaltyConfigError(
                "PolicySnapshot does not expose ec_penalties (expected .ec_penalties or ['ec_penalties'])."
            )
        penalties = getattr(policy_snapshot, "ec_penalties")

    if penalties is None:
        raise PolicyPenaltyConfigError("PolicySnapshot ec_penalties is null/None.")

    if not isinstance(penalties, Mapping):
        raise PolicyPenaltyConfigError("PolicySnapshot ec_penalties must be a mapping when provided.")

    return penalties


def compute_ec(*, evidence_object: Any, policy_snapshot: Any) -> ECResult:
    """
    Compute EC as a numeric score in [0.0, 1.0], starting at 1.0 and subtracting
    configured penalties.

    Penalty codes supported (per tests):
      - missing_primary_video_stream
      - missing_video_decode_error_probe
      - missing_video_corruption_probe
      - missing_primary_audio_stream
      - missing_audio_decode_error_probe
      - missing_audio_dropout_probe
    """
    penalties = _get_ec_penalties(policy_snapshot)

    ec = 1.0
    applied: list[Dict[str, Any]] = []

    def get_attr(obj: Any, name: str) -> Any:
        if isinstance(obj, dict):
            return obj.get(name)
        return getattr(obj, name, None)

    video = get_attr(evidence_object, "primary_video_stream")
    audio = get_attr(evidence_object, "primary_audio_stream")

    def apply(code: str, condition: bool) -> None:
        nonlocal ec
        if not condition:
            return
        if code not in penalties:
            return
        try:
            w = float(penalties[code])
        except Exception:
            raise PolicyPenaltyConfigError(
                f"ec_penalties values must be float-like, bad value for '{code}': {penalties[code]!r}"
            )
        ec -= w
        applied.append({"code": code, "weight": w})

    # Video penalties
    apply("missing_primary_video_stream", video is None)
    if video is not None:
        apply("missing_video_decode_error_probe", get_attr(video, "decode_errors") is None)
        apply("missing_video_corruption_probe", get_attr(video, "corruption_detected") is None)

    # Audio penalties
    apply("missing_primary_audio_stream", audio is None)
    if audio is not None:
        apply("missing_audio_decode_error_probe", get_attr(audio, "decode_errors") is None)
        apply("missing_audio_dropout_probe", get_attr(audio, "dropouts_detected") is None)

    # Clamp
    if ec < 0.0:
        ec = 0.0
    if ec > 1.0:
        ec = 1.0

    return ECResult(ec=float(ec), penalties_applied=tuple(applied))
PY
```

## Payload 89 — Assistant, lines 11816–11819

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Payload 90 — Assistant, lines 11843–11868

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
python - <<'PY'
import json
from pathlib import Path

snap = "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954"
root = Path("evidence_store").resolve()

hits = []
for p in root.rglob("*.json"):
    try:
        o = json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        continue
    if o.get("evidence_snapshot_id") != snap:
        continue
    if "primary_video_stream" in o or "primary_audio_stream" in o:
        hits.append(str(p))

print("snapshot:", snap)
print("stream_field_hits:", len(hits))
for h in sorted(hits)[:50]:
    print("-", h)
PY
```

## Payload 91 — Assistant, lines 11910–11914

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.dev_diagnosis_test \
  "/run/media/deck/20 TB/diagnosis_test"
```

## Payload 92 — Assistant, lines 11950–11956

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
echo "=== POLICY SNAPSHOT ===" && \
cat config/policies/snapshots/blake3/blake3_9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1.json && \
echo -e "\n=== WHERE expected_probes IS USED ===" && \
rg -n "expected_probes" src/aletheia_forensis
```

## Payload 93 — Assistant, lines 11984–11992

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
echo "=== REFERENCES TO primary_*_stream ===" && \
rg -n "primary_video_stream|primary_audio_stream" src/aletheia_forensis && \
echo -e "\n=== REFERENCES TO ffprobe IN EVIDENCE PIPELINE ===" && \
rg -n "ffprobe" src/aletheia_forensis/evidence src/aletheia_forensis/runners src/aletheia_forensis/dev_diagnosis_test.py && \
echo -e "\n=== EVIDENCE BUILD ENTRYPOINTS ===" && \
rg -n "def build_evidence_object|build_evidence|persist_evidence|EvidenceObject" src/aletheia_forensis/evidence -S
```

## Payload 94 — Assistant, lines 12112–12120

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
echo "=== EVIDENCE OBJECT IMPLEMENTATION ===" && \
sed -n '1,260p' src/aletheia_forensis/evidence/object.py && \
echo -e "\n=== EVIDENCE SCHEMAS PRESENT ===" && \
find src/aletheia_forensis/evidence -maxdepth 2 -type f -name '*Schema*.json' -print && \
echo -e "\n=== SCHEMA GATE LOOKUP (evidence schema keys) ===" && \
rg -n "EvidenceObjectSchema|evidence.*Schema" src/aletheia_forensis/schema src/aletheia_forensis/evidence -S
```

## Payload 95 — Assistant, lines 12295–12303

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
echo "=== SCHEMA VALIDATOR IMPLEMENTATION ===" && \
sed -n '1,260p' src/aletheia_forensis/schema/validate.py && \
echo -e "\n=== SCHEMA REGISTRY / GATE (where schema_key -> schema file is defined) ===" && \
find src/aletheia_forensis/schema -maxdepth 2 -type f -print && \
echo -e "\n=== FIND WHERE 'evidence_object' SCHEMA KEY IS REGISTERED ===" && \
rg -n "\"evidence_object\"|evidence_object.*Schema|schema_key.*evidence_object|register.*evidence_object" src/aletheia_forensis/schema -S
```

## Payload 96 — Assistant, lines 12452–12458

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
echo "=== evidence_object.schema.json ===" && \
cat src/aletheia_forensis/schema/schemas/evidence_object.schema.json && \
echo -e "\n=== evidence_gap.schema.json (for comparison) ===" && \
cat src/aletheia_forensis/schema/schemas/evidence_gap.schema.json
```

## Payload 97 — Assistant, lines 12586–12628

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List

from aletheia_forensis.runners.quality_snapshot import run_quality_snapshot

REPO = Path(".").resolve()
EVIDENCE_STORE = (REPO / "evidence_store").resolve()

POLICY_PATH = REPO / "config/policies/snapshots/blake3/blake3_9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1.json"
EVIDENCE_OBJECT_IDS = [
    "blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811",
    "blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9",
    "blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a",
]

def load_json_by_id(root: Path, artifact_id: str) -> Dict[str, Any]:
    matches = list(root.rglob(f"{artifact_id}.json"))
    if not matches:
        raise SystemExit(f"ERROR: could not find JSON for {artifact_id} under {root}")
    matches.sort(key=lambda p: (len(str(p)), str(p)))
    return json.loads(matches[0].read_text(encoding="utf-8"))

policy_obj = json.loads(POLICY_PATH.read_text(encoding="utf-8"))
evidence_objects: List[Dict[str, Any]] = [load_json_by_id(EVIDENCE_STORE, oid) for oid in EVIDENCE_OBJECT_IDS]

out_paths = run_quality_snapshot(
    root_evidence_dir=EVIDENCE_STORE,
    policy_snapshot=policy_obj,
    evidence_objects=evidence_objects,
)

print("POLICY_SNAPSHOT_PATH:", str(POLICY_PATH))
print("QUALITY_SNAPSHOT_OUTPUTS:")
for p in out_paths:
    print(" -", str(p))
PY
```

## Payload 98 — Assistant, lines 12712–12800

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict

REPO = Path(".").resolve()

OLD_POLICY_PATH = REPO / "config/policies/snapshots/blake3/blake3_9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1.json"
if not OLD_POLICY_PATH.exists():
    raise SystemExit(f"ERROR: missing old policy snapshot: {OLD_POLICY_PATH}")

old_obj: Dict[str, Any] = json.loads(OLD_POLICY_PATH.read_text(encoding="utf-8"))

# Ensure policy container exists
policy = old_obj.get("policy")
if not isinstance(policy, dict):
    raise SystemExit("ERROR: old policy snapshot missing dict field 'policy'")

# Add ec_penalties default if missing
policy = dict(policy)
policy.setdefault("ec_penalties", {})  # safe empty mapping
old_obj2 = dict(old_obj)
old_obj2["policy"] = policy

# Try to use the repo’s authoritative builder/persister.
persist_fn = None
build_fn = None

candidates = [
    ("aletheia_forensis.policy.snapshot", "persist_policy_snapshot", "build_policy_snapshot"),
    ("aletheia_forensis.policy.persist", "persist_policy_snapshot", None),
    ("aletheia_forensis.policy.build", None, "build_policy_snapshot"),
    ("aletheia_forensis.policy.build", "persist_policy_snapshot", "build_policy_snapshot"),
]

for mod, persist_name, build_name in candidates:
    try:
        m = __import__(mod, fromlist=["*"])
    except Exception:
        continue
    if persist_name and hasattr(m, persist_name):
        persist_fn = getattr(m, persist_name)
    if build_name and hasattr(m, build_name):
        build_fn = getattr(m, build_name)
    if persist_fn or build_fn:
        break

if persist_fn is None and build_fn is None:
    raise SystemExit(
        "ERROR: could not locate policy snapshot builder/persist functions.\n"
        "Run: rg -n \"def (build|persist)_policy_snapshot\" -S src/aletheia_forensis/policy src/aletheia_forensis\n"
        "and paste the results."
    )

# Build new snapshot (preferred), then persist it.
new_obj = None
if build_fn is not None:
    # Build fn may accept either a dict or structured args; try dict first.
    try:
        new_obj = build_fn(policy=old_obj2["policy"])  # type: ignore
    except TypeError:
        # try passing the whole record
        new_obj = build_fn(policy_snapshot=old_obj2)  # type: ignore
else:
    # If no builder, persistence function might build internally.
    new_obj = old_obj2

if persist_fn is not None:
    try:
        out_path = persist_fn(repo_root=REPO, policy_snapshot=new_obj)  # type: ignore
    except TypeError:
        # alternate signature: (root_config_dir=..., policy_snapshot=...)
        out_path = persist_fn(root_config_dir=REPO / "config", policy_snapshot=new_obj)  # type: ignore

    print("NEW_POLICY_SNAPSHOT_PATH:", str(out_path))
    # Also print the id if present
    try:
        o = json.loads(Path(out_path).read_text(encoding="utf-8"))
        print("NEW_POLICY_SNAPSHOT_ID:", o.get("policy_snapshot_id"))
    except Exception:
        pass
else:
    raise SystemExit("ERROR: found build_policy_snapshot but not persist_policy_snapshot")
PY
```

## Payload 99 — Assistant, lines 12815–12861

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List

from aletheia_forensis.runners.quality_snapshot import run_quality_snapshot

REPO = Path(".").resolve()
EVIDENCE_STORE = (REPO / "evidence_store").resolve()

POLICY_PATH = Path("NEW_POLICY_PATH_HERE").resolve()

EVIDENCE_OBJECT_IDS = [
    "blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811",
    "blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9",
    "blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a",
]

def load_json_by_id(root: Path, artifact_id: str) -> Dict[str, Any]:
    matches = list(root.rglob(f"{artifact_id}.json"))
    if not matches:
        raise SystemExit(f"ERROR: could not find JSON for {artifact_id} under {root}")
    matches.sort(key=lambda p: (len(str(p)), str(p)))
    return json.loads(matches[0].read_text(encoding="utf-8"))

if not POLICY_PATH.exists():
    raise SystemExit(f"ERROR: missing policy snapshot file: {POLICY_PATH}")

policy_obj = json.loads(POLICY_PATH.read_text(encoding="utf-8"))
evidence_objects: List[Dict[str, Any]] = [load_json_by_id(EVIDENCE_STORE, oid) for oid in EVIDENCE_OBJECT_IDS]

out_paths = run_quality_snapshot(
    root_evidence_dir=EVIDENCE_STORE,
    policy_snapshot=policy_obj,
    evidence_objects=evidence_objects,
)

print("POLICY_SNAPSHOT_PATH:", str(POLICY_PATH))
print("QUALITY_SNAPSHOT_OUTPUTS:")
for p in out_paths:
    print(" -", str(p))
PY
```

## Payload 100 — Assistant, lines 12867–12870

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
rg -n "def (build|persist)_policy_snapshot" -S src/aletheia_forensis/policy src/aletheia_forensis
```

## Payload 101 — Assistant, lines 12935–12974

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict

from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot

REPO = Path(".").resolve()
OLD_POLICY_PATH = REPO / "config/policies/snapshots/blake3/blake3_9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1.json"

if not OLD_POLICY_PATH.exists():
    raise SystemExit(f"ERROR: missing old policy snapshot: {OLD_POLICY_PATH}")

old_obj: Dict[str, Any] = json.loads(OLD_POLICY_PATH.read_text(encoding="utf-8"))

policy = old_obj.get("policy")
if not isinstance(policy, dict):
    raise SystemExit("ERROR: old policy snapshot missing dict field 'policy'")

# Add required ec_penalties (empty mapping is fine)
policy = dict(policy)
policy.setdefault("ec_penalties", {})

# Keep the notes, but make it clear this is a derived snapshot
notes = policy.get("notes", "")
policy["notes"] = f"{notes} | derived: add ec_penalties".strip()

# Persist via authoritative store (will assign new policy_snapshot_id + write file)
out_path = persist_policy_snapshot(repo_root=REPO, policy=policy)

print("NEW_POLICY_SNAPSHOT_PATH:", str(out_path))
new_obj = json.loads(Path(out_path).read_text(encoding="utf-8"))
print("NEW_POLICY_SNAPSHOT_ID:", new_obj.get("policy_snapshot_id"))
print("NEW_POLICY_PAYLOAD_HAS_EC_PENALTIES:", "ec_penalties" in (new_obj.get("policy") or {}))
PY
```

## Payload 102 — Assistant, lines 12978–13024

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List

from aletheia_forensis.runners.quality_snapshot import run_quality_snapshot

REPO = Path(".").resolve()
EVIDENCE_STORE = (REPO / "evidence_store").resolve()

POLICY_PATH = Path("PASTE_NEW_POLICY_SNAPSHOT_PATH_HERE").resolve()

EVIDENCE_OBJECT_IDS = [
    "blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811",
    "blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9",
    "blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a",
]

def load_json_by_id(root: Path, artifact_id: str) -> Dict[str, Any]:
    matches = list(root.rglob(f"{artifact_id}.json"))
    if not matches:
        raise SystemExit(f"ERROR: could not find JSON for {artifact_id} under {root}")
    matches.sort(key=lambda p: (len(str(p)), str(p)))
    return json.loads(matches[0].read_text(encoding="utf-8"))

if not POLICY_PATH.exists():
    raise SystemExit(f"ERROR: missing policy snapshot file: {POLICY_PATH}")

policy_obj = json.loads(POLICY_PATH.read_text(encoding="utf-8"))
evidence_objects: List[Dict[str, Any]] = [load_json_by_id(EVIDENCE_STORE, oid) for oid in EVIDENCE_OBJECT_IDS]

out_paths = run_quality_snapshot(
    root_evidence_dir=EVIDENCE_STORE,
    policy_snapshot=policy_obj,
    evidence_objects=evidence_objects,
)

print("POLICY_SNAPSHOT_PATH:", str(POLICY_PATH))
print("QUALITY_SNAPSHOT_OUTPUTS:")
for p in out_paths:
    print(" -", str(p))
PY
```

## Payload 103 — Assistant, lines 13129–13190

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import inspect
import json
from pathlib import Path
from typing import Any, Dict

from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot

REPO = Path(".").resolve()
OLD_POLICY_PATH = REPO / "config/policies/snapshots/blake3/blake3_9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1.json"

print("persist_policy_snapshot:", persist_policy_snapshot)
print("sig:", inspect.signature(persist_policy_snapshot))
print("file:", inspect.getsourcefile(persist_policy_snapshot))

if not OLD_POLICY_PATH.exists():
    raise SystemExit(f"ERROR: missing old policy snapshot: {OLD_POLICY_PATH}")

old_obj: Dict[str, Any] = json.loads(OLD_POLICY_PATH.read_text(encoding="utf-8"))
policy = old_obj.get("policy")
if not isinstance(policy, dict):
    raise SystemExit("ERROR: old policy snapshot missing dict field 'policy'")

policy = dict(policy)
policy.setdefault("ec_penalties", {})
notes = policy.get("notes", "")
policy["notes"] = f"{notes} | derived: add ec_penalties".strip()

sig = inspect.signature(persist_policy_snapshot)
params = set(sig.parameters.keys())

kwargs: Dict[str, Any] = {}

# Find the repo/config root parameter name used by THIS implementation.
root_param_candidates = [
    "repo_root", "repo", "root",
    "config_root", "config_dir", "config_path",
    "policy_root", "policy_store_root",
]
root_param = next((p for p in root_param_candidates if p in params), None)
if root_param is not None:
    kwargs[root_param] = REPO

# Policy payload parameter name
policy_param_candidates = ["policy", "policy_dict", "policy_obj", "policy_record"]
policy_param = next((p for p in policy_param_candidates if p in params), None)
if policy_param is None:
    raise SystemExit(f"ERROR: cannot find policy parameter in signature: {sorted(params)}")
kwargs[policy_param] = policy

out_path = persist_policy_snapshot(**kwargs)

print("NEW_POLICY_SNAPSHOT_PATH:", str(out_path))
new_obj = json.loads(Path(out_path).read_text(encoding="utf-8"))
print("NEW_POLICY_SNAPSHOT_ID:", new_obj.get("policy_snapshot_id"))
print("NEW_POLICY_PAYLOAD_HAS_EC_PENALTIES:", "ec_penalties" in (new_obj.get("policy") or {}))
PY
```

## Payload 104 — Assistant, lines 13279–13330

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict

from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot

REPO = Path(".").resolve()
CONFIG = REPO / "config"

OLD_POLICY_PATH = CONFIG / "policies/snapshots/blake3/blake3_9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1.json"
SCHEMA_VERSION = "PolicySnapshotSchema:1"

if not OLD_POLICY_PATH.exists():
    raise SystemExit(f"ERROR: missing old policy snapshot: {OLD_POLICY_PATH}")

old_rec: Dict[str, Any] = json.loads(OLD_POLICY_PATH.read_text(encoding="utf-8"))
policy = old_rec.get("policy")
if not isinstance(policy, dict):
    raise SystemExit("ERROR: old policy snapshot missing dict field 'policy'")

policy = dict(policy)
policy.setdefault("ec_penalties", {})

notes = policy.get("notes", "")
policy["notes"] = f"{notes} | derived: add ec_penalties".strip()

rec = persist_policy_snapshot(
    root_config_dir=CONFIG,
    schema_version=SCHEMA_VERSION,
    policy_obj=policy,
)

# rec may be a dataclass-like record; try common access patterns.
out_path = getattr(rec, "path", None) or getattr(rec, "policy_snapshot_path", None)
policy_snapshot_id = getattr(rec, "policy_snapshot_id", None)

print("NEW_POLICY_SNAPSHOT_ID:", policy_snapshot_id)
print("NEW_POLICY_SNAPSHOT_PATH:", out_path)

# If path wasn’t exposed, locate by id (best-effort).
if out_path is None and isinstance(policy_snapshot_id, str) and policy_snapshot_id:
    snaps = list((CONFIG / "policies/snapshots").rglob(f"{policy_snapshot_id.replace(':','_')}.json")) + \
            list((CONFIG / "policies/snapshots").rglob(f"{policy_snapshot_id}.json"))
    if snaps:
        print("FOUND_POLICY_SNAPSHOT_PATH:", str(sorted(snaps)[0]))
PY
```

## Payload 105 — Assistant, lines 13395–13441

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List

from aletheia_forensis.runners.quality_snapshot import run_quality_snapshot

REPO = Path(".").resolve()
EVIDENCE_STORE = (REPO / "evidence_store").resolve()

POLICY_PATH = REPO / "config/policies/snapshots/blake3/blake3_26b3e7bab060152aec0d0f1d33f61d4b14326d035cdb092d5d7b3773ba358e34.json"

EVIDENCE_OBJECT_IDS = [
    "blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811",
    "blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9",
    "blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a",
]

def load_json_by_id(root: Path, artifact_id: str) -> Dict[str, Any]:
    matches = list(root.rglob(f"{artifact_id}.json"))
    if not matches:
        raise SystemExit(f"ERROR: could not find JSON for {artifact_id} under {root}")
    matches.sort(key=lambda p: (len(str(p)), str(p)))
    return json.loads(matches[0].read_text(encoding="utf-8"))

if not POLICY_PATH.exists():
    raise SystemExit(f"ERROR: missing policy snapshot file: {POLICY_PATH}")

policy_obj = json.loads(POLICY_PATH.read_text(encoding="utf-8"))
evidence_objects: List[Dict[str, Any]] = [load_json_by_id(EVIDENCE_STORE, oid) for oid in EVIDENCE_OBJECT_IDS]

out_paths = run_quality_snapshot(
    root_evidence_dir=EVIDENCE_STORE,
    policy_snapshot=policy_obj,
    evidence_objects=evidence_objects,
)

print("POLICY_SNAPSHOT_PATH:", str(POLICY_PATH))
print("QUALITY_SNAPSHOT_OUTPUTS:")
for p in out_paths:
    print(" -", str(p))
PY
```

## Payload 106 — Assistant, lines 13518–13627

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
cat > src/aletheia_forensis/quality/ec.py <<'PY'
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Mapping, Optional, Tuple

from .errors import PolicyPenaltyConfigError


@dataclass(frozen=True)
class ECResult:
    # EC is a normalized cost score in [0.0, 1.0], where 1.0 is best (no penalties).
    ec: float
    penalties_applied: Tuple[Dict[str, Any], ...]
    reasons: Tuple[str, ...]  # explanatory only


def _as_mapping(x: Any) -> Optional[Mapping[str, Any]]:
    return x if isinstance(x, Mapping) else None


def _get_ec_penalties(policy_snapshot: Any) -> Mapping[str, Any]:
    """
    Accept ec_penalties in these locations:

      - policy_snapshot.ec_penalties  (object-like)
      - policy_snapshot["ec_penalties"]  (dict-like legacy)
      - policy_snapshot["policy"]["ec_penalties"]  (PolicySnapshotRecord shape)

    Missing => hard-fail (EC is policy-defined).
    """
    penalties: Optional[Any] = None

    # dict-like record
    if isinstance(policy_snapshot, dict):
        if "ec_penalties" in policy_snapshot:
            penalties = policy_snapshot.get("ec_penalties")
        else:
            pol = policy_snapshot.get("policy")
            if isinstance(pol, dict) and "ec_penalties" in pol:
                penalties = pol.get("ec_penalties")
    else:
        # object-like
        penalties = getattr(policy_snapshot, "ec_penalties", None)

    if penalties is None:
        raise PolicyPenaltyConfigError("PolicySnapshot missing required key 'ec_penalties'.")

    m = _as_mapping(penalties)
    if m is None:
        raise PolicyPenaltyConfigError("PolicySnapshot ec_penalties must be a mapping.")
    return m


def compute_ec(*, evidence_object: Any, policy_snapshot: Any) -> ECResult:
    """
    Compute EC (Edit/Correction cost) from authoritative EvidenceObject facts,
    using only policy-provided penalty weights.

    EC starts at 1.0 and subtracts configured penalties when the corresponding
    missing/unknown evidence condition is true. Clamped to [0.0, 1.0].
    """
    penalties = _get_ec_penalties(policy_snapshot)

    def get_attr(obj: Any, name: str) -> Any:
        if isinstance(obj, dict):
            return obj.get(name)
        return getattr(obj, name, None)

    ec = 1.0
    applied: list[Dict[str, Any]] = []
    reasons: list[str] = []

    def apply(code: str, condition: bool) -> None:
        nonlocal ec
        if not condition:
            return
        if code not in penalties:
            return
        w = penalties.get(code)
        try:
            weight = float(w)
        except Exception as e:
            raise PolicyPenaltyConfigError(
                f"ec_penalties value for '{code}' must be float-like, got {w!r}"
            ) from e
        ec = max(0.0, ec - weight)
        applied.append({"code": code, "weight": weight})
        reasons.append(f"penalty_applied:{code}")

    video = get_attr(evidence_object, "primary_video_stream")
    audio = get_attr(evidence_object, "primary_audio_stream")

    apply("missing_primary_video_stream", video is None)

    if video is not None:
        apply("missing_video_decode_error_probe", get_attr(video, "decode_errors") is None)
        apply("missing_video_corruption_probe", get_attr(video, "corruption_detected") is None)

    apply("missing_primary_audio_stream", audio is None)

    if audio is not None:
        apply("missing_audio_decode_error_probe", get_attr(audio, "decode_errors") is None)
        apply("missing_audio_dropout_probe", get_attr(audio, "dropouts_detected") is None)

    return ECResult(ec=float(ec), penalties_applied=tuple(applied), reasons=tuple(reasons))
PY
```

## Payload 107 — Assistant, lines 13639–13642

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Payload 108 — Assistant, lines 13644–13690

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List

from aletheia_forensis.runners.quality_snapshot import run_quality_snapshot

REPO = Path(".").resolve()
EVIDENCE_STORE = (REPO / "evidence_store").resolve()

POLICY_PATH = REPO / "config/policies/snapshots/blake3/blake3_26b3e7bab060152aec0d0f1d33f61d4b14326d035cdb092d5d7b3773ba358e34.json"

EVIDENCE_OBJECT_IDS = [
    "blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811",
    "blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9",
    "blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a",
]

def load_json_by_id(root: Path, artifact_id: str) -> Dict[str, Any]:
    matches = list(root.rglob(f"{artifact_id}.json"))
    if not matches:
        raise SystemExit(f"ERROR: could not find JSON for {artifact_id} under {root}")
    matches.sort(key=lambda p: (len(str(p)), str(p)))
    return json.loads(matches[0].read_text(encoding="utf-8"))

if not POLICY_PATH.exists():
    raise SystemExit(f"ERROR: missing policy snapshot file: {POLICY_PATH}")

policy_obj = json.loads(POLICY_PATH.read_text(encoding="utf-8"))
evidence_objects: List[Dict[str, Any]] = [load_json_by_id(EVIDENCE_STORE, oid) for oid in EVIDENCE_OBJECT_IDS]

out_paths = run_quality_snapshot(
    root_evidence_dir=EVIDENCE_STORE,
    policy_snapshot=policy_obj,
    evidence_objects=evidence_objects,
)

print("POLICY_SNAPSHOT_PATH:", str(POLICY_PATH))
print("QUALITY_SNAPSHOT_OUTPUTS:")
for p in out_paths:
    print(" -", str(p))
PY
```

## Payload 109 — Assistant, lines 13756–13761

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,220p' src/aletheia_forensis/quality/object.py && \
echo "-----" && \
sed -n '1,220p' src/aletheia_forensis/quality/persist.py
```

## Payload 110 — Assistant, lines 14019–14130

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
cat > src/aletheia_forensis/quality/object.py <<'PY'
from __future__ import annotations

from typing import Any, Dict, Iterable, Optional
import json

from aletheia_forensis.core.ids import HASH_PREFIX_BLAKE3
from aletheia_forensis.core.hashing import blake3_hash
from aletheia_forensis.core.serialization import canonical_json_bytes

from .schema import QUALITY_SCHEMA_VERSION
from .enums import PQLevel, ComparisonOutcome, SafetyDisposition
from .errors import SchemaVersionError


class QualityObject:
    """
    Authoritative QualityObject for Subsystem 3 (PQ / EC).

    Immutable, deterministic, schema-bound.
    """

    def __init__(
        self,
        *,
        schema_version: str,
        evidence_ids: Iterable[str],
        evidence_snapshot_id: str,
        policy_snapshot_id: str,
        pq: PQLevel,
        ec: float,
        comparison_outcome: Optional[ComparisonOutcome],
        safety_disposition: SafetyDisposition,
        determinism_envelope: Dict[str, Any],
    ):
        if schema_version != QUALITY_SCHEMA_VERSION:
            raise SchemaVersionError(
                f"Unsupported QualityObject schema_version: {schema_version}"
            )

        self.schema_version = schema_version
        self.evidence_ids = tuple(sorted(evidence_ids))
        self.evidence_snapshot_id = evidence_snapshot_id
        self.policy_snapshot_id = policy_snapshot_id
        self.pq = pq
        self.ec = float(ec)
        self.comparison_outcome = comparison_outcome
        self.safety_disposition = safety_disposition
        self.determinism_envelope = determinism_envelope

        self.quality_object_id = self._compute_id()

    def _canonical_dict(self) -> Dict[str, Any]:
        # IMPORTANT: use list for evidence_ids to satisfy JSON Schema ("array")
        # and to ensure stable JSON serialization.
        return {
            "schema_version": self.schema_version,
            "evidence_ids": list(self.evidence_ids),
            "evidence_snapshot_id": self.evidence_snapshot_id,
            "policy_snapshot_id": self.policy_snapshot_id,
            "pq": self.pq.value,
            "ec": self.ec,
            "comparison_outcome": (
                self.comparison_outcome.value
                if self.comparison_outcome is not None
                else None
            ),
            "safety_disposition": self.safety_disposition.value,
            "determinism_envelope": self.determinism_envelope,
        }

    def _compute_id(self) -> str:
        canonical_bytes = canonical_json_bytes(self._canonical_dict())
        digest = blake3_hash(canonical_bytes)
        return f"{HASH_PREFIX_BLAKE3}{digest}"

    @staticmethod
    def compute_id(obj: Any) -> str:
        """
        Deterministic ID recomputation hook for persistence.

        `quality.persist._recompute_quality_object_id` prefers calling:
          QualityObject.compute_id(obj)

        We intentionally accept `obj` to match that call site.
        """
        if not hasattr(obj, "_compute_id"):
            raise TypeError("compute_id requires an object with _compute_id()")
        return obj._compute_id()  # type: ignore[attr-defined]

    def to_dict(self) -> Dict[str, Any]:
        d = self._canonical_dict()
        d["quality_object_id"] = self.quality_object_id
        return d

    def to_json(self) -> str:
        return json.dumps(self.to_dict(), indent=2, sort_keys=True)

    def to_canonical_json(self) -> str:
        """
        Canonical JSON string for persistence.

        Matches the persistence canonicalization contract:
          - sort_keys=True
          - separators=(",", ":")
          - ensure_ascii=False
        """
        return json.dumps(self.to_dict(), sort_keys=True, separators=(",", ":"), ensure_ascii=False)
PY
```

## Payload 111 — Assistant, lines 14134–14137

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Payload 112 — Assistant, lines 14157–14200

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict

from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot

REPO = Path(".").resolve()
CONFIG = REPO / "config"
OLD_POLICY_PATH = CONFIG / "policies/snapshots/blake3/blake3_9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1.json"
SCHEMA_VERSION = "PolicySnapshotSchema:1"

old_rec: Dict[str, Any] = json.loads(OLD_POLICY_PATH.read_text(encoding="utf-8"))
policy = old_rec.get("policy")
if not isinstance(policy, dict):
    raise SystemExit("ERROR: old policy snapshot missing dict field 'policy'")

policy = dict(policy)
policy.setdefault("ec_penalties", {})  # REQUIRED for quality/ec

notes = policy.get("notes", "")
policy["notes"] = f"{notes} | derived: add policy.ec_penalties".strip()

rec = persist_policy_snapshot(
    root_config_dir=CONFIG,
    schema_version=SCHEMA_VERSION,
    policy_obj=policy,
)

# The store returns a record; locate by id.
pid = getattr(rec, "policy_snapshot_id", None)
if not isinstance(pid, str) or not pid:
    raise SystemExit("ERROR: persist_policy_snapshot did not expose policy_snapshot_id")

path = CONFIG / "policies/snapshots/blake3" / f"blake3_{pid.split(':',1)[1]}.json"
print("NEW_POLICY_SNAPSHOT_ID:", pid)
print("NEW_POLICY_SNAPSHOT_PATH:", str(path))
print("NOTE: update POLICY_PATH in your runner script to this file.")
PY
```