from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from aletheia_forensis.dupe_mislabel.correction_plan import (
    ACTION_MARK_REDUNDANT,
    ACTION_PROPOSE_MOVE,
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

DEFAULT_QUARANTINE_REL_ROOT = ".aletheia_quarantine/redundant"


def _sanitize_id_for_path(x: str) -> str:
    # Keep deterministic, filesystem-safe tokenization.
    # NOTE: ids are "blake3:<hex>"; executor already uses ":"->"_" for filenames elsewhere.
    return x.replace(":", "_")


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


def _load_file_location_index(repo_root: Path, file_location_index_id: str) -> Dict[str, Any]:
    """
    Load a persisted FileLocationIndex object by id.

    Path rule (from evidence/location_index.py):
      evidence_store/location_index/blake3/<shard>/<file_location_index_id>.json
    shard = first two hex chars after 'blake3:'.
    """
    if not (isinstance(file_location_index_id, str) and file_location_index_id.startswith("blake3:")):
        raise ValueError("invalid file_location_index_id")
    shard = file_location_index_id.split(":", 1)[1][:2]
    p = (
        repo_root
        / "evidence_store"
        / "location_index"
        / "blake3"
        / shard
        / f"{file_location_index_id}.json"
    )
    return json.loads(p.read_text("utf-8"))


def _get_stream_hashes(ev: Dict[str, Any]) -> Tuple[Optional[str], Optional[str]]:
    """
    Best-effort extraction of video+audio stream hashes from EvidenceObject.

    We do NOT invent; we only read known-ish keys if present.
    If your EvidenceObject uses different keys, this will simply return (None, None).
    """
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

    # Optional but strongly recommended: enables instance-level redundancy when the same file_hash
    # appears at multiple paths within the same evidence snapshot.
    ap.add_argument("--file-location-index-id", required=False, default=None)

    # For cluster-level redundancy quarantine moves (relative to media_root at execution time).
    # MUST remain relative; absolute paths would violate the executor contract.
    ap.add_argument("--quarantine-rel-root", required=False, default=DEFAULT_QUARANTINE_REL_ROOT)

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

    if len(evidence_objs) < 1:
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

    # ---------------------------------------------------------------------
    # Tier-1 (Instance-level): if FileLocationIndex says the same file_hash appears at multiple paths,
    # emit deterministic redundancy actions without needing multiple EvidenceObjects.
    #
    # IMPORTANT:
    # Instance-level redundancy cannot be safely executed by the current executor because plan items
    # target file_id only (not a specific path instance), and the executor resolves a single "current"
    # path per file_id. Therefore we keep these items informational (MARK_REDUNDANT) only.
    # ---------------------------------------------------------------------
    plan_items: List[PlanItemInput] = []
    if args.file_location_index_id:
        idx = _load_file_location_index(repo_root, args.file_location_index_id)
        entries = list(idx.get("entries") or [])
        # Build mapping: file_id (file_hash) -> list of rel paths (not used for decision; only for stable ordering)
        multi: List[Tuple[str, List[str]]] = []
        for e in entries:
            if not isinstance(e, dict):
                continue
            fid = e.get("file_id")
            rels = e.get("relative_paths")
            if not (isinstance(fid, str) and fid.startswith("blake3:")):
                continue
            if not (isinstance(rels, list) and all(isinstance(x, str) and x for x in rels)):
                continue
            if len(rels) >= 2:
                # Deterministic: sort rels
                multi.append((fid, sorted(rels)))

        # Deterministic: process file_ids in sorted order
        multi.sort(key=lambda t: t[0])

        for fid, rels in multi:
            # Keep the first relative path as canonical instance (stable ordering).
            # Mark remaining instances redundant (informational only in current schema/executor).
            redundants = rels[1:]
            if not redundants:
                continue
            plan_items.append(
                PlanItemInput(
                    action_type=ACTION_MARK_REDUNDANT,
                    target_file_id=fid,
                    duplicate_object_ids=[],
                    mislabel_object_ids=[],
                    evidence_ids=[args.evidence_snapshot_id],
                    preconditions=[],
                )
            )

    # ---------------------------------------------------------------------
    # Existing Tier-1/Tier-2: pairwise EvidenceObject comparisons.
    # ---------------------------------------------------------------------
    # If we still have <2 EvidenceObjects, we cannot do pairwise tiers, but instance-level items may exist.
    if len(evidence_objs) >= 2:
        dup_objects: List[Dict[str, Any]] = []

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

        for i in range(len(per_file)):
            for j in range(i + 1, len(per_file)):
                a = per_file[i]
                b = per_file[j]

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

        clusters = build_duplicate_clusters(
            policy_snapshot_id=args.policy_snapshot_id,
            evidence_snapshot_id=args.evidence_snapshot_id,
            toolchain_manifest_id=args.toolchain_manifest_id,
            duplicate_objects=dup_objects,
            policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
        )

        confirmed = [c for c in clusters if c.get("cluster_state") == CLUSTER_CONFIRMED]

        if confirmed:
            for c in sorted(confirmed, key=lambda x: x["duplicate_cluster_id"]):
                files = list(c.get("files") or [])
                files = [f for f in files if isinstance(f, str) and f]
                files.sort()
                if len(files) < 2:
                    continue

                # Deterministic selection: keep lexicographically first file_id; quarantine the rest.
                keep = files[0]
                redundants = files[1:]

                supporting_ids = list(c.get("supporting_duplicate_object_ids") or [])
                supporting_ids = [s for s in supporting_ids if isinstance(s, str) and s]
                supporting_ids.sort()

                _ = keep  # keep is currently informational; retained for readability.

                for r in redundants:
                    # Deterministic quarantine path inside media_root:
                    #   <quarantine_rel_root>/<file_id_sanitized>/
                    # Filename is preserved by executor; per-file-id dir avoids collisions.
                    proposed_path = f"{str(args.quarantine_rel_root).strip().strip('/')}/{_sanitize_id_for_path(r)}"

                    plan_items.append(
                        PlanItemInput(
                            action_type=ACTION_PROPOSE_MOVE,
                            target_file_id=r,
                            proposed_path=proposed_path,
                            duplicate_object_ids=supporting_ids,
                            mislabel_object_ids=[],
                            evidence_ids=[args.evidence_snapshot_id],
                            preconditions=[],
                        )
                    )

    # If nothing to do, emit NO_OP.
    if not plan_items:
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

    plan = build_correction_plan(
        policy_snapshot_id=args.policy_snapshot_id,
        evidence_snapshot_ids=[args.evidence_snapshot_id],
        toolchain_manifest_id=args.toolchain_manifest_id,
        plan_items=plan_items,
        dry_run_only=True,
        requires_subsystem5_approval=True,
        reversibility_statement=(
            "DRY_RUN_ONLY_DUPLICATE_CLUSTER_RESOLUTION; "
            "cluster redundants => PROPOSE_MOVE to quarantine; "
            "instance-level redundants remain informational (MARK_REDUNDANT)"
        ),
    )
    print(json.dumps(plan, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
