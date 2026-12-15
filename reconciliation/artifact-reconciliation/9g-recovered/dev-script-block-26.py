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
