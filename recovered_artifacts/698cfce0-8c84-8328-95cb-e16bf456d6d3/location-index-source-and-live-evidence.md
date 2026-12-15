# Actual physical-location index source and run

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9m. AI Operator _ Library Doctor_698cfce0-8c84-8328-95cb-e16bf456d6d3.raw.json` (blob `6b47200408467c4fa77fca74ccef178996933ba3`); Markdown blob `64f7352064463f520dfd0e940fa9d6e990cf75a5`. Historical evidence only, not new authorization or runtime certification.

## Source user message `294faa63-1da7-4b2d-8db1-c6a9257b879b`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.dev_file_location_index \
  "/run/media/deck/20 TB/diagnosis_test" \
  --evidence-snapshot-id blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec
usage: aletheia_forensis.dev_file_location_index [-h] --evidence-store-root EVIDENCE_STORE_ROOT
                                                 --policy-snapshot-id POLICY_SNAPSHOT_ID
                                                 --evidence-snapshot-id EVIDENCE_SNAPSHOT_ID
                                                 --toolchain-manifest-id TOOLCHAIN_MANIFEST_ID
                                                 media_root
aletheia_forensis.dev_file_location_index: error: the following arguments are required: --evidence-store-root, --policy-snapshot-id, --toolchain-manifest-id
(2)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `91f87c91-b0e3-4522-8005-4083bb306e21`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.dev_file_location_index \
  --evidence-store-root /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store \
  --policy-snapshot-id blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1 \
  --evidence-snapshot-id blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec \
  --toolchain-manifest-id blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6 \
  "/run/media/deck/20 TB/diagnosis_test"
DEV_FILE_LOCATION_INDEX_SCAN
media_root: /run/media/deck/20 TB/diagnosis_test
unique_file_ids: 4
entry_count: 4
Traceback (most recent call last):
  File "<frozen runpy>", line 198, in _run_module_as_main
  File "<frozen runpy>", line 88, in _run_code
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dev_file_location_index.py", line 178, in <module>
    main()
    ~~~~^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dev_file_location_index.py", line 158, in main
    idx = _build_index(
        evidence_snapshot_id=args.evidence_snapshot_id,
    ...<2 lines>...
        file_map=file_map,
    )
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dev_file_location_index.py", line 113, in _build_index
    return _call_compat(FileLocationIndex.build, build_candidates)
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dev_file_location_index.py", line 80, in _call_compat
    raise TypeError(
    ...<3 lines>...
    )
TypeError: build missing required args ['file_paths']; available candidates=['entries', 'evidence_snapshot_id', 'file_entries', 'file_map', 'files', 'policy_snapshot_id', 'toolchain_manifest_id'], fn_params=['evidence_snapshot_id', 'policy_snapshot_id', 'toolchain_manifest_id', 'file_paths']
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `02332eb8-d32e-42c5-a613-fc605392ac32`

(1)(deck@steamdeck aletheia-forensis)$ sed -n '1,220p' /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/evidence/location_index.py
from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Mapping, Sequence

from aletheia_forensis.schema.validate import validate_schema_strict
from aletheia_forensis.storage.atomic import atomic_write_bytes
from aletheia_forensis.storage.locks import file_lock
from aletheia_forensis.util.canonical_json import canonical_json_bytes


SCHEMA_VERSION = "1.0"
OBJECT_TYPE = "FileLocationIndex"


class FileLocationIndexError(RuntimeError):
    pass


def _now_utc_iso_no_subseconds() -> str:
    return (
        datetime.now(timezone.utc)
        .replace(microsecond=0)
        .isoformat()
        .replace("+00:00", "Z")
    )


def _validate_file_id(file_id: str) -> None:
    if not (isinstance(file_id, str) and file_id.startswith("blake3:") and len(file_id) >= 10):
        raise FileLocationIndexError(f"invalid file_id: {file_id!r}")


def _validate_relative_path(p: str) -> str:
    if not isinstance(p, str) or not p or p.strip() != p:
        raise FileLocationIndexError(f"invalid relative path: {p!r}")
    if "\x00" in p:
        raise FileLocationIndexError("relative path contains NUL byte")

    # Normalize separators to forward slash for storage.
    p = p.replace("\\", "/")

    # Must be relative (no leading slash, no Windows drive, no UNC)
    if p.startswith("/"):
        raise FileLocationIndexError(f"absolute path forbidden (must be relative): {p!r}")
    if len(p) >= 2 and p[1] == ":":
        raise FileLocationIndexError(f"windows drive path forbidden (must be relative): {p!r}")
    if p.startswith("//"):
        raise FileLocationIndexError(f"UNC-like path forbidden (must be relative): {p!r}")

    parts = [seg for seg in p.split("/") if seg]
    if any(seg == ".." for seg in parts):
        raise FileLocationIndexError(f"path traversal '..' forbidden: {p!r}")

    return p


def _compute_id(material: Dict[str, Any]) -> str:
    import blake3 as _blake3
    payload = b"FileLocationIndex:v1\n" + canonical_json_bytes(material) + b"\n"
    return "blake3:" + _blake3.blake3(payload).hexdigest()


def build_file_location_index(
    *,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    toolchain_manifest_id: str,
    locations: Mapping[str, Sequence[str]],
) -> Dict[str, Any]:
    """
    Snapshot-bound mapping from file_id -> observed relative path(s).

    Governance:
    - DESCRIPTIVE only; not used to decide identity/quality/duplicates.
    - Required for safe execution/dry-run translation later.

    Determinism:
    - ID derived from canonical content excluding created_utc.
    - entries sorted by file_id; relative_paths sorted/deduped.
    """
    entries: list[dict[str, Any]] = []

    for file_id, rels in locations.items():
        _validate_file_id(file_id)
        if not isinstance(rels, Sequence) or len(rels) == 0:
            raise FileLocationIndexError(f"locations[{file_id!r}] must be a non-empty sequence")

        norm: list[str] = []
        for p in rels:
            norm.append(_validate_relative_path(str(p)))

        norm = sorted(set(norm))
        entries.append({"file_id": file_id, "relative_paths": norm})

    if not entries:
        raise FileLocationIndexError("entries must be non-empty")

    entries.sort(key=lambda e: e["file_id"])

    material: Dict[str, Any] = {
        "schema_version": SCHEMA_VERSION,
        "object_type": OBJECT_TYPE,
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "entries": entries,
    }

    idx_id = _compute_id(material)

    obj: Dict[str, Any] = dict(material)
    obj["file_location_index_id"] = idx_id
    obj["created_utc"] = _now_utc_iso_no_subseconds()

    validate_schema_strict("file_location_index", obj)
    return obj


def _object_path(evidence_store_root: Path, file_location_index_id: str) -> Path:
    shard = file_location_index_id.split(":", 1)[1][:2]
    return evidence_store_root / "location_index" / "blake3" / shard / f"{file_location_index_id}.json"


def persist_file_location_index_immutable(
    *,
    evidence_store_root: Path,
    obj: Dict[str, Any],
) -> Path:
    validate_schema_strict("file_location_index", obj)

    idx_id = obj.get("file_location_index_id")
    if not isinstance(idx_id, str) or not idx_id.startswith("blake3:"):
        raise FileLocationIndexError("missing/invalid file_location_index_id")

    path = _object_path(evidence_store_root, idx_id)
    path.parent.mkdir(parents=True, exist_ok=True)

    data = canonical_json_bytes(obj) + b"\n"

    lock_path = path.with_suffix(path.suffix + ".lock")
    with file_lock(lock_path):
        if path.exists():
            existing = path.read_bytes()
            if existing != data:
                raise FileLocationIndexError(
                    "IMMUTABILITY VIOLATION: FileLocationIndex exists with different bytes "
                    f"(file_location_index_id={idx_id})"
                )
            return path

        atomic_write_bytes(path, data)
        return path
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `9d77ed2c-a72c-4a04-82a4-c57304a29491`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.dev_file_location_index \
  --evidence-store-root /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store \
  --policy-snapshot-id blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1 \
  --evidence-snapshot-id blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec \
  --toolchain-manifest-id blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6 \
  "/run/media/deck/20 TB/diagnosis_test"
Traceback (most recent call last):
  File "<frozen runpy>", line 198, in _run_module_as_main
  File "<frozen runpy>", line 88, in _run_code
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dev_file_location_index.py", line 7, in <module>
    from aletheia_forensis.core.hashing import blake3_file_id
ImportError: cannot import name 'blake3_file_id' from 'aletheia_forensis.core.hashing' (/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/core/hashing.py)
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `84d04445-9b64-4629-a28c-27d7befeff37`

(1)(deck@steamdeck aletheia-forensis)$ sed -n '1,220p' /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/core/hashing.py
from __future__ import annotations

from blake3 import blake3


def blake3_hash(data: bytes) -> str:
    """
    Returns lowercase hex digest of blake3(data).
    Deterministic and stable.
    """
    if not isinstance(data, (bytes, bytearray, memoryview)):
        raise TypeError(f"blake3_hash expects bytes-like, got {type(data)}")
    return blake3(bytes(data)).hexdigest()

(deck@steamdeck aletheia-forensis)$ 


---

## Source user message `81366b4a-1cce-4be1-a5d5-aaed627e966d`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.dev_file_location_index \
  --evidence-store-root /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store \
  --policy-snapshot-id blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1 \
  --evidence-snapshot-id blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec \
  --toolchain-manifest-id blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6 \
  "/run/media/deck/20 TB/diagnosis_test"
DEV_FILE_LOCATION_INDEX_SCAN
media_root: /run/media/deck/20 TB/diagnosis_test
unique_file_ids: 7
entry_count: 7
DEV_FILE_LOCATION_INDEX_OK
file_location_index_id: blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df
file_location_index_path: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/location_index/blake3/85/blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df.json
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `be782872-1ced-4b32-80e1-b5e30a556ef9`

(deck@steamdeck aletheia-forensis)$ jq -r '
  .entries[]
  | select(.file_id == "blake3:66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619")
  | .relative_paths[]
' /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/location_index/blake3/85/blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df.json
10,000 BC (2008)/10,000 BC (2008).mp4
10,000 BC_2008_PG-13/10,000 BC_2008_PG-13.mp4
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `f196fa11-1e87-4655-b008-105137f532eb`

(deck@steamdeck aletheia-forensis)$ sed -n '1,260p' /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/dupe_mislabel_snapshot.py
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from aletheia_forensis.dupe_mislabel.correction_plan import (
    ACTION_MARK_REDUNDANT,
    PlanItemInput,
    build_correction_plan,
)
from aletheia_forensis.dupe_mislabel.duplicate_cluster import (
    ClusterBuildPolicy,
    CLUSTER_CONFIRMED,
    build_duplicate_clusters,
)
from aletheia_forensis.dupe_mislabel.duplicate_object import (
    TIER_1,
    TIER_2,
    build_duplicate_object,
)


def _is_probable_evidence_object(obj: Dict[str, Any]) -> bool:
    if not isinstance(obj, dict):
        return False
    if obj.get("object_type") not in (None, "EvidenceObject"):
        # Some dev artifacts had object_type missing/None.
        return False
    if "evidence_object_id" not in obj:
        return False
    if "evidence_snapshot_id" not in obj:
        return False
    if ("file_hash" not in obj) and ("file_id" not in obj):
        return False
    return True


def _file_id_from_evidence_obj(obj: Dict[str, Any]) -> str:
    if "file_hash" in obj and isinstance(obj["file_hash"], str) and obj["file_hash"]:
        return obj["file_hash"]
    if "file_id" in obj and isinstance(obj["file_id"], str) and obj["file_id"]:
        return obj["file_id"]
    raise KeyError("EvidenceObject missing file_hash/file_id")


def _load_objects(objects_root: Path) -> List[Dict[str, Any]]:
    out: List[Dict[str, Any]] = []
    if not objects_root.exists():
        return out

    paths = sorted(
        (p for p in objects_root.rglob("*.json") if p.is_file()),
        key=lambda p: p.as_posix(),
    )
    for p in paths:
        try:
            o = json.loads(p.read_text("utf-8"))
        except Exception:
            continue
        if isinstance(o, dict):
            out.append(o)
    return out


def _get_stream_hashes(ev: Dict[str, Any]) -> Tuple[Optional[str], Optional[str]]:
    """
    Best-effort extraction of video+audio stream hashes from EvidenceObject.

    We do NOT invent; we only read known-ish keys if present.
    If your EvidenceObject uses different keys, this will simply return (None, None).
    """
    # Common candidates used in various builds/harnesses.
    v_keys = ("video_stream_hash", "video_hash", "vhash", "stream_hash_video")
    a_keys = ("audio_stream_hash", "audio_hash", "ahash", "stream_hash_audio")

    v = None
    a = None
    for k in v_keys:
        if isinstance(ev.get(k), str) and ev.get(k):
            v = ev.get(k)
            break
    for k in a_keys:
        if isinstance(ev.get(k), str) and ev.get(k):
            a = ev.get(k)
            break
    return v, a


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="python -m aletheia_forensis.runners.dupe_mislabel_snapshot")
    ap.add_argument("--repo-root", required=True)
    ap.add_argument("--policy-snapshot-id", required=True)
    ap.add_argument("--evidence-snapshot-id", required=True)
    ap.add_argument("--toolchain-manifest-id", required=True)
    args = ap.parse_args(argv)

    repo_root = Path(args.repo_root)
    objects_root = repo_root / "evidence_store" / "objects" / "blake3"

    all_objs = _load_objects(objects_root)

    evidence_objs = [
        o
        for o in all_objs
        if _is_probable_evidence_object(o) and o.get("evidence_snapshot_id") == args.evidence_snapshot_id
    ]

    # Deterministic ordering of files for pairwise work.
    evidence_objs = sorted(
        evidence_objs,
        key=lambda o: (
            str(o.get("file_hash") or o.get("file_id") or ""),
            str(o.get("evidence_object_id") or ""),
        ),
    )

    # If we still have <2 EvidenceObjects, there's no basis to propose redundancy actions.
    if len(evidence_objs) < 2:
        plan = build_correction_plan(
            policy_snapshot_id=args.policy_snapshot_id,
            evidence_snapshot_ids=[args.evidence_snapshot_id],
            toolchain_manifest_id=args.toolchain_manifest_id,
            plan_items=[],
            dry_run_only=True,
            requires_subsystem5_approval=True,
            reversibility_statement="NO_OP_INSUFFICIENT_EVIDENCE_OBJECTS",
        )
        print(json.dumps(plan, indent=2))
        return 0

    # Build pairwise DuplicateObjects (Tier 1 and Tier 2 only, for now).
    dup_objects: List[Dict[str, Any]] = []

    # Precompute per-file signals.
    per_file: List[Dict[str, Any]] = []
    for ev in evidence_objs:
        fid = _file_id_from_evidence_obj(ev)
        file_hash = ev.get("file_hash") if isinstance(ev.get("file_hash"), str) else None
        vhash, ahash = _get_stream_hashes(ev)
        per_file.append(
            {
                "file_id": fid,
                "file_hash": file_hash,
                "vhash": vhash,
                "ahash": ahash,
            }
        )

    # Pairwise deterministic enumeration.
    for i in range(len(per_file)):
        for j in range(i + 1, len(per_file)):
            a = per_file[i]
            b = per_file[j]

            # Tier 1 if both have file hashes.
            if a["file_hash"] and b["file_hash"]:
                dup_objects.append(
                    build_duplicate_object(
                        policy_snapshot_id=args.policy_snapshot_id,
                        evidence_snapshot_id=args.evidence_snapshot_id,
                        toolchain_manifest_id=args.toolchain_manifest_id,
                        file_a_id=a["file_id"],
                        file_b_id=b["file_id"],
                        tier=TIER_1,
                        file_hash_a=a["file_hash"],
                        file_hash_b=b["file_hash"],
                        identity_stop_state_a="UNKNOWN",
                        identity_stop_state_b="UNKNOWN",
                        policy_lineage_compatible=True,
                        evidence_ids=[args.evidence_snapshot_id],
                    )
                )

            # Tier 2 if both have stream hashes (video+audio).
            if a["vhash"] and a["ahash"] and b["vhash"] and b["ahash"]:
                dup_objects.append(
                    build_duplicate_object(
                        policy_snapshot_id=args.policy_snapshot_id,
                        evidence_snapshot_id=args.evidence_snapshot_id,
                        toolchain_manifest_id=args.toolchain_manifest_id,
                        file_a_id=a["file_id"],
                        file_b_id=b["file_id"],
                        tier=TIER_2,
                        video_stream_hash_a=a["vhash"],
                        video_stream_hash_b=b["vhash"],
                        audio_stream_hash_a=a["ahash"],
                        audio_stream_hash_b=b["ahash"],
                        identity_stop_state_a="UNKNOWN",
                        identity_stop_state_b="UNKNOWN",
                        policy_lineage_compatible=True,
                        evidence_ids=[args.evidence_snapshot_id],
                    )
                )

    # Build clusters from edges (Tier3 transitivity forbidden by default).
    clusters = build_duplicate_clusters(
        policy_snapshot_id=args.policy_snapshot_id,
        evidence_snapshot_id=args.evidence_snapshot_id,
        toolchain_manifest_id=args.toolchain_manifest_id,
        duplicate_objects=dup_objects,
        policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
    )

    confirmed = [c for c in clusters if c.get("cluster_state") == CLUSTER_CONFIRMED]

    # If no confirmed clusters, emit NO_OP plan.
    if not confirmed:
        plan = build_correction_plan(
            policy_snapshot_id=args.policy_snapshot_id,
            evidence_snapshot_ids=[args.evidence_snapshot_id],
            toolchain_manifest_id=args.toolchain_manifest_id,
            plan_items=[],
            dry_run_only=True,
            requires_subsystem5_approval=True,
            reversibility_statement="NO_OP_NO_TIER1_TIER2_DUPLICATE_CLUSTERS",
        )
        print(json.dumps(plan, indent=2))
        return 0

    # Deterministically choose redundants: in each confirmed cluster, keep first file_id, mark rest redundant.
    plan_items: List[PlanItemInput] = []
    for c in sorted(confirmed, key=lambda x: x["duplicate_cluster_id"]):
        files = list(c.get("files") or [])
        files = [f for f in files if isinstance(f, str) and f]
        files.sort()
        if len(files) < 2:
            continue
        keep = files[0]
        redundants = files[1:]
        supporting_ids = list(c.get("supporting_duplicate_object_ids") or [])
        supporting_ids = [s for s in supporting_ids if isinstance(s, str) and s]
        supporting_ids.sort()

        for r in redundants:
            plan_items.append(
                PlanItemInput(
                    action_type=ACTION_MARK_REDUNDANT,
                    target_file_id=r,
                    duplicate_object_ids=supporting_ids,
                    mislabel_object_ids=[],
                    evidence_ids=[args.evidence_snapshot_id],
                    preconditions=[],
                )
            )

    if not plan_items:
        plan = build_correction_plan(
            policy_snapshot_id=args.policy_snapshot_id,
            evidence_snapshot_ids=[args.evidence_snapshot_id],
            toolchain_manifest_id=args.toolchain_manifest_id,
            plan_items=[],
            dry_run_only=True,
            requires_subsystem5_approval=True,
            reversibility_statement="NO_OP_NO_VALID_PLAN_ITEMS_AFTER_CLUSTERING",
        )
        print(json.dumps(plan, indent=2))
        return 0

(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `ebfc8ccf-7985-4ff5-9f6e-9ad8431c478c`

evidence_objects_for_snapshot: 4
with_file_hash: 4
with_file_id: 0
distinct_primary_ids: 4
 - blake3:0e93f49dfb7e26782375298744b11fc3f1c5b2d87341d90b590866de87981c59
 - blake3:66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619
 - blake3:6c2cb421dd80ea54c83e8a5a493f51ff06cb006e196cf243598711489506c34f
 - blake3:7edd53f70f1b5a2126496a02669cfc6df3f1822df47b8ee94bfbf13360a240f8
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `702ad2c8-8ac9-4347-9a5d-f22dafbccc97`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
rg -n "persist_.*evidence_object|evidence_object_id|persist.*objects.*blake3|objects_root" src/aletheia_forensis/evidence src/aletheia_forensis/runners | head -n 80
src/aletheia_forensis/evidence/object.py:23:    evidence_object_id: str
src/aletheia_forensis/evidence/object.py:38:            "evidence_object_id": self.evidence_object_id,
src/aletheia_forensis/evidence/object.py:92:        evidence_object_id = blake3_hex(canonical_json_bytes(material))
src/aletheia_forensis/evidence/object.py:97:            evidence_object_id=evidence_object_id,
src/aletheia_forensis/evidence/object.py:110:def _object_path(evidence_store_root: Path, evidence_object_id: str) -> Path:
src/aletheia_forensis/evidence/object.py:111:    shard = evidence_object_id[:2]
src/aletheia_forensis/evidence/object.py:117:        / f"{evidence_object_id}.json"
src/aletheia_forensis/evidence/object.py:121:def persist_evidence_object_immutable(
src/aletheia_forensis/evidence/object.py:126:    path = _object_path(evidence_store_root, obj.evidence_object_id)
src/aletheia_forensis/evidence/object.py:138:                    f"(evidence_object_id={obj.evidence_object_id})"
src/aletheia_forensis/runners/dupe_mislabel_snapshot.py:31:    if "evidence_object_id" not in obj:
src/aletheia_forensis/runners/dupe_mislabel_snapshot.py:48:def _load_objects(objects_root: Path) -> List[Dict[str, Any]]:
src/aletheia_forensis/runners/dupe_mislabel_snapshot.py:50:    if not objects_root.exists():
src/aletheia_forensis/runners/dupe_mislabel_snapshot.py:54:        (p for p in objects_root.rglob("*.json") if p.is_file()),
src/aletheia_forensis/runners/dupe_mislabel_snapshot.py:100:    objects_root = repo_root / "evidence_store" / "objects" / "blake3"
src/aletheia_forensis/runners/dupe_mislabel_snapshot.py:102:    all_objs = _load_objects(objects_root)
src/aletheia_forensis/runners/dupe_mislabel_snapshot.py:115:            str(o.get("evidence_object_id") or ""),
src/aletheia_forensis/runners/quality_snapshot.py:47:                "evidence_object_id",
src/aletheia_forensis/runners/quality_snapshot.py:66:            evidence_object_id = ev.get("evidence_object_id")
src/aletheia_forensis/runners/quality_snapshot.py:68:            if not isinstance(evidence_object_id, str) or not evidence_object_id:
src/aletheia_forensis/runners/quality_snapshot.py:69:                raise ValueError("evidence_object missing/invalid 'evidence_object_id'")
src/aletheia_forensis/runners/quality_snapshot.py:84:            if "evidence_object_id" in params:
src/aletheia_forensis/runners/quality_snapshot.py:85:                kwargs["evidence_object_id"] = evidence_object_id
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `db492d5e-4579-47ed-bc1a-98f67d808440`

(deck@steamdeck aletheia-forensis)$ sed -n '1,220p' /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/evidence/object.py
# src/aletheia_forensis/evidence/object.py

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Optional

from aletheia_forensis.ids.primitives import blake3_id as blake3_hex
from aletheia_forensis.schema.validate import validate_schema_strict
from aletheia_forensis.storage.atomic import atomic_write_bytes
from aletheia_forensis.storage.locks import file_lock
from aletheia_forensis.util.canonical_json import canonical_json_bytes

SCHEMA_VERSION = "1.0"
OBJECT_TYPE = "EvidenceObject"


@dataclass(frozen=True)
class EvidenceObject:
    schema_version: str
    object_type: str
    evidence_object_id: str

    evidence_snapshot_id: str
    policy_snapshot_id: str

    file_hash: str
    extractor_binary_hash: str
    extractor_config_hash: str

    file_size: Optional[int] = None

    def to_dict(self) -> Dict[str, Any]:
        d: Dict[str, Any] = {
            "schema_version": self.schema_version,
            "object_type": self.object_type,
            "evidence_object_id": self.evidence_object_id,
            "evidence_snapshot_id": self.evidence_snapshot_id,
            "policy_snapshot_id": self.policy_snapshot_id,
            "file_hash": self.file_hash,
            "extractor_binary_hash": self.extractor_binary_hash,
            "extractor_config_hash": self.extractor_config_hash,
        }
        if self.file_size is not None:
            d["file_size"] = self.file_size
        return d

    @staticmethod
    def _material_dict(
        *,
        evidence_snapshot_id: str,
        policy_snapshot_id: str,
        file_hash: str,
        extractor_binary_hash: str,
        extractor_config_hash: str,
        file_size: Optional[int],
    ) -> Dict[str, Any]:
        d: Dict[str, Any] = {
            "schema_version": SCHEMA_VERSION,
            "object_type": OBJECT_TYPE,
            "evidence_snapshot_id": evidence_snapshot_id,
            "policy_snapshot_id": policy_snapshot_id,
            "file_hash": file_hash,
            "extractor_binary_hash": extractor_binary_hash,
            "extractor_config_hash": extractor_config_hash,
        }
        if file_size is not None:
            d["file_size"] = file_size
        return d

    @classmethod
    def build(
        cls,
        *,
        evidence_snapshot_id: str,
        policy_snapshot_id: str,
        file_hash: str,
        extractor_binary_hash: str,
        extractor_config_hash: str,
        file_size: Optional[int] = None,
    ) -> "EvidenceObject":
        material = cls._material_dict(
            evidence_snapshot_id=evidence_snapshot_id,
            policy_snapshot_id=policy_snapshot_id,
            file_hash=file_hash,
            extractor_binary_hash=extractor_binary_hash,
            extractor_config_hash=extractor_config_hash,
            file_size=file_size,
        )

        evidence_object_id = blake3_hex(canonical_json_bytes(material))

        obj = cls(
            schema_version=SCHEMA_VERSION,
            object_type=OBJECT_TYPE,
            evidence_object_id=evidence_object_id,
            evidence_snapshot_id=evidence_snapshot_id,
            policy_snapshot_id=policy_snapshot_id,
            file_hash=file_hash,
            extractor_binary_hash=extractor_binary_hash,
            extractor_config_hash=extractor_config_hash,
            file_size=file_size,
        )

        validate_schema_strict("evidence_object", obj.to_dict())
        return obj


def _object_path(evidence_store_root: Path, evidence_object_id: str) -> Path:
    shard = evidence_object_id[:2]
    return (
        evidence_store_root
        / "objects"
        / "blake3"
        / shard
        / f"{evidence_object_id}.json"
    )


def persist_evidence_object_immutable(
    *,
    evidence_store_root: Path,
    obj: EvidenceObject,
) -> Path:
    path = _object_path(evidence_store_root, obj.evidence_object_id)
    path.parent.mkdir(parents=True, exist_ok=True)

    data = canonical_json_bytes(obj.to_dict())

    lock_path = path.with_suffix(path.suffix + ".lock")
    with file_lock(lock_path):
        if path.exists():
            existing = path.read_bytes()
            if existing != data:
                raise RuntimeError(
                    "IMMUTABILITY VIOLATION: EvidenceObject exists with different bytes "
                    f"(evidence_object_id={obj.evidence_object_id})"
                )
            return path

        atomic_write_bytes(path, data)
        return path
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `afdde8da-740f-498d-9e71-9ca8e6653293`

(deck@steamdeck aletheia-forensis)$ sed -n '260,520p' /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/dupe_mislabel_snapshot.py

    plan = build_correction_plan(
        policy_snapshot_id=args.policy_snapshot_id,
        evidence_snapshot_ids=[args.evidence_snapshot_id],
        toolchain_manifest_id=args.toolchain_manifest_id,
        plan_items=plan_items,
        dry_run_only=True,
        requires_subsystem5_approval=True,
        reversibility_statement="DRY_RUN_ONLY_DUPLICATE_CLUSTER_RESOLUTION",
    )
    print(json.dumps(plan, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())(deck@steamdeck aletheia-forensis)$ 
