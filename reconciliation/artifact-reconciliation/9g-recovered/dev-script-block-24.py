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
