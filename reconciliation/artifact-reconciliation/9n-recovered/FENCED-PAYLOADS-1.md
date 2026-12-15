# Historical matched fences (not current instructions)

## Block 0, line 686

```bash
tree -a -L 5 /home/deck/ai-computer-diagnostician/aletheia-forensis/
```

## Block 1, line 1418

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,240p' src/aletheia_forensis/dupe_mislabel/correction_plan.py && \
echo '────────────────────────────────────────────────────────' && \
sed -n '1,260p' src/aletheia_forensis/runners/correction_apply.py && \
echo '────────────────────────────────────────────────────────' && \
sed -n '1,260p' src/aletheia_forensis/safety/from_correction_plan.py
```

## Block 2, line 2107

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
python3 - <<'PY'
from __future__ import annotations
import subprocess, sys

def run(cmd: list[str]) -> int:
    p = subprocess.run(cmd, text=True)
    return p.returncode

# Prefer ripgrep if present; fall back to grep.
if run(["bash","-lc","command -v rg >/dev/null 2>&1"]) == 0:
    sys.exit(run(["rg","-n","--hidden","--no-ignore","quarantine|REDUNDANT|MARK_REDUNDANT|PROPOSE_MOVE", "src/aletheia_forensis"]))
sys.exit(run(["bash","-lc","grep -RIn --exclude-dir='__pycache__' -E 'quarantine|REDUNDANT|MARK_REDUNDANT|PROPOSE_MOVE' src/aletheia_forensis"]))
PY
```

## Block 3, line 2213

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,120p' src/aletheia_forensis/runners/dupe_mislabel_snapshot.py && \
echo '────────────────────────────────────────────────────────' && \
sed -n '160,360p' src/aletheia_forensis/runners/dupe_mislabel_snapshot.py
```

## Block 4, line 2546

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '260,560p' src/aletheia_forensis/runners/correction_apply.py
```

## Block 5, line 2661

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,240p' src/aletheia_forensis/tests/test_dupe_mislabel_integration_pipeline.py
```

## Block 6, line 2785

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,260p' src/aletheia_forensis/dupe_mislabel/schemas/correction_plan.schema.json
```

## Block 7, line 3024

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,999p' src/aletheia_forensis/runners/dupe_mislabel_snapshot.py
```

## Block 8, line 3383

```bash
cat > /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/dupe_mislabel_snapshot.py <<'PY'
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
PY
```

## Block 9, line 3761

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Block 10, line 3801

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,220p' src/aletheia_forensis/dev_file_location_index.py && \
echo '────────────────────────────────────────────────────────' && \
sed -n '1,200p' src/aletheia_forensis/tests/test_dev_file_location_index.py
```

## Block 11, line 3943

```bash
cat > /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dev_file_location_index.py <<'PY'
from __future__ import annotations

import argparse
from pathlib import Path
from typing import Dict, List, Mapping

from blake3 import blake3

from aletheia_forensis.evidence.location_index import (
    build_file_location_index,
    persist_file_location_index_immutable,
)


def _relpath_posix(media_root: Path, p: Path) -> str:
    return p.relative_to(media_root).as_posix()


def _file_id_for_path(path: Path) -> str:
    """
    Canonical file_id: blake3 of raw file bytes, hex lowercase, prefixed with 'blake3:'.
    Uses streaming reads for large media files.
    """
    h = blake3()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return "blake3:" + h.hexdigest()


def _scan_media_root(media_root: Path) -> Mapping[str, List[str]]:
    """
    Build mapping: file_id -> [relative_paths...]
    Deterministic walk: rglob results are sorted.
    """
    locations: Dict[str, List[str]] = {}

    for path in sorted(media_root.rglob("*")):
        if not path.is_file():
            continue
        if path.name.startswith("."):
            continue

        fid = _file_id_for_path(path)
        rel = _relpath_posix(media_root, path)
        locations.setdefault(fid, []).append(rel)

    for fid in list(locations.keys()):
        locations[fid] = sorted(locations[fid])

    return locations


def build_file_map(media_root: Path) -> Dict[str, List[str]]:
    """
    Public, test-stable helper: build mapping {file_id: [relative_paths...]} for a media root.

    This is the function used by tests and by higher-level tooling that needs to derive
    deterministic file_id -> locations mappings.
    """
    media_root = Path(media_root).expanduser().resolve()
    out = _scan_media_root(media_root)
    return {str(k): list(v) for k, v in out.items()}


def main() -> None:
    ap = argparse.ArgumentParser(prog="aletheia_forensis.dev_file_location_index")
    ap.add_argument("media_root", help="Absolute path to media root to scan")
    ap.add_argument("--evidence-store-root", required=True, help="Path to evidence_store directory")
    ap.add_argument("--policy-snapshot-id", required=True, help="Policy snapshot id (blake3:...)")
    ap.add_argument("--evidence-snapshot-id", required=True, help="Evidence snapshot id (blake3:...)")
    ap.add_argument("--toolchain-manifest-id", required=True, help="Toolchain manifest id (blake3:...)")
    args = ap.parse_args()

    media_root = Path(args.media_root).expanduser().resolve()
    evidence_store_root = Path(args.evidence_store_root).expanduser().resolve()

    if not media_root.exists() or not media_root.is_dir():
        raise SystemExit(f"media_root is not a directory: {media_root}")

    print("DEV_FILE_LOCATION_INDEX_SCAN")
    print(f"media_root: {media_root}")

    locations = _scan_media_root(media_root)

    print(f"unique_file_ids: {len(locations)}")
    print(f"entry_count: {len(locations)}")

    obj = build_file_location_index(
        evidence_snapshot_id=args.evidence_snapshot_id,
        policy_snapshot_id=args.policy_snapshot_id,
        toolchain_manifest_id=args.toolchain_manifest_id,
        locations=locations,
    )

    path = persist_file_location_index_immutable(
        evidence_store_root=evidence_store_root,
        obj=obj,
    )

    print("DEV_FILE_LOCATION_INDEX_OK")
    print(f"file_location_index_id: {obj['file_location_index_id']}")
    print(f"file_location_index_path: {path}")


__all__ = ["build_file_map"]


if __name__ == "__main__":
    main()
PY
```

## Block 12, line 4068

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Block 13, line 4109

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
import subprocess
from pathlib import Path

REPO = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
MEDIA_ROOT = Path("/run/media/deck/20 TB/diagnosis_test").resolve()
LOGS = REPO / "logs" / "sessions"
EVIDENCE_STORE = REPO / "evidence_store"

def _latest_log(prefix: str) -> Path:
    cands = sorted(LOGS.glob(f"{prefix}*.out.log"), key=lambda p: p.stat().st_mtime, reverse=True)
    if not cands:
        raise SystemExit(f"missing logs: {LOGS}/{prefix}*.out.log")
    return cands[0]

def _extract_ids(text: str) -> tuple[str,str,str]:
    pol = None
    ev = None
    tc = None
    for line in text.splitlines():
        line = line.strip()
        if line.startswith("policy_snapshot_id:"):
            pol = line.split(":", 1)[1].strip()
        if line.startswith("evidence_snapshot_id:"):
            ev = line.split(":", 1)[1].strip()
        if line.startswith("toolchain_manifest_id:"):
            tc = line.split(":", 1)[1].strip()
    if not pol or not ev:
        raise SystemExit("could not extract policy_snapshot_id/evidence_snapshot_id from latest dev_diagnosis_test log")
    # toolchain_manifest_id may or may not be printed; if missing, we must discover by running toolchain builder.
    return pol, ev, (tc or "")

def _latest_file_location_index_id() -> str:
    root = EVIDENCE_STORE / "location_index" / "blake3"
    if not root.exists():
        return ""
    paths = sorted(root.rglob("blake3:*.json"), key=lambda p: p.stat().st_mtime, reverse=True)
    if not paths:
        return ""
    return paths[0].stem  # filename without .json

# 1) pull ids from latest dev_diagnosis_test log
log_path = _latest_log("run_library_") if any(LOGS.glob("run_library_*.out.log")) else _latest_log("quality_persist_optionB_")
txt = log_path.read_text("utf-8", errors="replace")
policy_id, evidence_id, toolchain_id = _extract_ids(txt)

# 2) if toolchain_manifest_id missing in logs, load latest persisted manifest from evidence_store if present
if not toolchain_id:
    man_root = EVIDENCE_STORE / "artifacts" / "blake3"
    cands = sorted(man_root.rglob("*.json"), key=lambda p: p.stat().st_mtime, reverse=True)
    for p in cands[:200]:
        try:
            o = json.loads(p.read_text("utf-8"))
        except Exception:
            continue
        if isinstance(o, dict) and o.get("schema_version") == "ToolchainManifestSchema:1":
            toolchain_id = str(o.get("toolchain_manifest_id") or "")
            if toolchain_id.startswith("blake3:"):
                break
if not toolchain_id:
    raise SystemExit("toolchain_manifest_id not found in logs or artifacts; paste your latest dev_diagnosis_test output and I’ll bind to it explicitly.")

# 3) pick latest file_location_index_id (best-effort; optional)
fli = _latest_file_location_index_id()

cmd = [
    str(REPO / ".venv" / "bin" / "python"),
    "-m",
    "aletheia_forensis.runners.dupe_mislabel_snapshot",
    "--repo-root", str(REPO),
    "--policy-snapshot-id", policy_id,
    "--evidence-snapshot-id", evidence_id,
    "--toolchain-manifest-id", toolchain_id,
]
if fli:
    cmd += ["--file-location-index-id", fli]

print("DUPE_MISLABEL_SNAPSHOT_RUN")
print(f"media_root (note): {MEDIA_ROOT}")
print(f"policy_snapshot_id: {policy_id}")
print(f"evidence_snapshot_id: {evidence_id}")
print(f"toolchain_manifest_id: {toolchain_id}")
print(f"file_location_index_id: {fli or 'NONE'}")
print("cmd:", " ".join(cmd))
print("────────────────────────────────────────────────────────")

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
print(f"plan_id: {plan.get('plan_id')}")
print(f"plan_items: {len(items)}")
print(f"PROPOSE_MOVE items: {len(moves)}")
print(f"MARK_REDUNDANT items: {len(marks)}")
if moves:
    print("sample PROPOSE_MOVE proposed_path values:")
    for it in moves[:10]:
        print(" -", it.get("proposed_path"))
PY
```

## Block 14, line 4237

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.dev_diagnosis_test "/run/media/deck/20 TB/diagnosis_test"
```

## Block 15, line 4278

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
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
        print(" -", it.get("proposed_path"))
PY
```

## Block 16, line 4471

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path

REPO = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
STORE = REPO / "evidence_store"

def is_toolchain_manifest(o: object) -> bool:
    return isinstance(o, dict) and o.get("schema_version") in ("ToolchainManifestSchema:1", "ToolchainManifestSchema_1")

cands: list[Path] = []
for root in [STORE / "artifacts", STORE / "objects", STORE / "snapshots"]:
    if root.exists():
        cands.extend([p for p in root.rglob("*.json") if p.is_file()])

# newest-first
cands.sort(key=lambda p: p.stat().st_mtime, reverse=True)

for p in cands:
    try:
        o = json.loads(p.read_text("utf-8"))
    except Exception:
        continue
    if is_toolchain_manifest(o):
        tid = str(o.get("toolchain_manifest_id") or o.get("artifact_id") or "")
        print("TOOLCHAIN_MANIFEST_FOUND")
        print("path:", p)
        print("toolchain_manifest_id:", tid)
        raise SystemExit(0)

print("TOOLCHAIN_MANIFEST_NOT_FOUND")
raise SystemExit(2)
PY
```

## Block 17, line 4530

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
import subprocess
from pathlib import Path

REPO = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")

POLICY_ID = "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1"
EVIDENCE_ID = "blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec"
TOOLCHAIN_ID = "blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6"
FILE_LOC_INDEX_ID = "blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df"

cmd = [
    str(REPO / ".venv" / "bin" / "python"),
    "-m",
    "aletheia_forensis.runners.dupe_mislabel_snapshot",
    "--repo-root", str(REPO),
    "--policy-snapshot-id", POLICY_ID,
    "--evidence-snapshot-id", EVIDENCE_ID,
    "--toolchain-manifest-id", TOOLCHAIN_ID,
    "--file-location-index-id", FILE_LOC_INDEX_ID,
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
marks = [it for it in items if isinstance(it, dict) and it.get("action_type") == "MARK_REDUNDANT"]

print(json.dumps(plan, indent=2))
print("────────────────────────────────────────────────────────")
print("plan_id:", plan.get("plan_id"))
print("plan_items:", len(items))
print("PROPOSE_MOVE:", len(moves))
print("MARK_REDUNDANT:", len(marks))
if moves:
    print("PROPOSE_MOVE proposed_path values:")
    for it in moves:
        print(" -", it.get("proposed_path"))
PY
```

## Block 18, line 4644

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
import subprocess
from pathlib import Path
from typing import Any, Dict

from aletheia_forensis.storage.atomic import atomic_write_bytes
from aletheia_forensis.storage.locks import file_lock
from aletheia_forensis.util.canonical_json import canonical_json_bytes

from aletheia_forensis.safety.from_correction_plan import build_safety_bundle_from_correction_plan
from aletheia_forensis.safety.validate import validate_safety_artifact
from aletheia_forensis.dupe_mislabel.validate import validate_artifact as validate_correction_plan


REPO = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
STORE = REPO / "evidence_store"

POLICY_ID = "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1"
EVIDENCE_ID = "blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec"
TOOLCHAIN_ID = "blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6"
FILE_LOC_INDEX_ID = "blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df"


def _id_to_filename(x: str) -> str:
    return x.replace(":", "_")


def _persist_immutable_json(path: Path, obj: Dict[str, Any]) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    data = canonical_json_bytes(obj) + b"\n"
    lock_path = path.with_suffix(path.suffix + ".lock")
    with file_lock(lock_path):
        if path.exists():
            existing = path.read_bytes()
            if existing != data:
                raise RuntimeError(f"IMMUTABILITY VIOLATION: {path} exists with different bytes")
            return path
        atomic_write_bytes(path, data)
        return path


def _correction_plan_path(plan_id: str) -> Path:
    if not plan_id.startswith("blake3:"):
        raise ValueError("plan_id invalid")
    shard = plan_id.split(":", 1)[1][:2]
    # existing convention in evidence_store/plans/correction_plans: blake3_<hex>.json
    return STORE / "plans" / "correction_plans" / "blake3" / shard / f"{_id_to_filename(plan_id)}.json"


def _safety_bundle_dir() -> Path:
    return STORE / "reports" / "safety_bundle" / "blake3"


def _run_dupe_mislabel_snapshot() -> Dict[str, Any]:
    cmd = [
        str(REPO / ".venv" / "bin" / "python"),
        "-m",
        "aletheia_forensis.runners.dupe_mislabel_snapshot",
        "--repo-root", str(REPO),
        "--policy-snapshot-id", POLICY_ID,
        "--evidence-snapshot-id", EVIDENCE_ID,
        "--toolchain-manifest-id", TOOLCHAIN_ID,
        "--file-location-index-id", FILE_LOC_INDEX_ID,
    ]
    p = subprocess.run(cmd, text=True, capture_output=True)
    if p.returncode != 0:
        raise RuntimeError(p.stderr.strip() or "dupe_mislabel_snapshot failed")
    plan = json.loads(p.stdout)
    if not isinstance(plan, dict):
        raise TypeError("plan is not a dict")
    validate_correction_plan(plan)
    return plan


print("STEP: build CorrectionPlan (snapshot runner)")
plan = _run_dupe_mislabel_snapshot()
plan_id = str(plan.get("plan_id") or "")
print("plan_id:", plan_id)

items = plan.get("plan_items") or []
marks = [it for it in items if isinstance(it, dict) and it.get("action_type") == "MARK_REDUNDANT"]
moves = [it for it in items if isinstance(it, dict) and it.get("action_type") == "PROPOSE_MOVE"]
print("plan_items:", len(items), "MARK_REDUNDANT:", len(marks), "PROPOSE_MOVE:", len(moves))

print("STEP: persist CorrectionPlan immutably (exact bytes)")
plan_path = _persist_immutable_json(_correction_plan_path(plan_id), plan)
print("plan_path:", plan_path)

print("STEP: build Safety bundle from CorrectionPlan")
bundle = build_safety_bundle_from_correction_plan(
    correction_plan=plan,
    evidence_snapshot_id=EVIDENCE_ID,
    policy_snapshot_id=POLICY_ID,
    toolchain_manifest_id=TOOLCHAIN_ID,
)

# Validate (strict) and persist all three safety artifacts
for name, obj, suffix in [
    ("safety_plan", bundle.safety_plan, "safety_plan.json"),
    ("dry_run_report", bundle.dry_run_report, "dry_run.json"),
    ("approval_request", bundle.approval_request, "approval_request.json"),
]:
    validate_safety_artifact(obj)
    aid = str(obj.get("artifact_id") or obj.get("plan_id") or "")
    if not aid:
        raise RuntimeError(f"{name} missing artifact_id/plan_id")
    out = _safety_bundle_dir() / f"{_id_to_filename(aid)}.{suffix}"
    _persist_immutable_json(out, obj)
    print(f"{name}_id:", aid)
    print(f"{name}_path:", out)

print("DONE: plan + safety bundle persisted")
PY
```

## Block 19, line 4818

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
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
```

## Block 20, line 4968

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
cat > src/aletheia_forensis/dupe_mislabel/schemas/correction_plan.schema.json <<'JSON'
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "$id": "CorrectionPlanSchema:2",
  "title": "CorrectionPlanSchema:(1|2)",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "plan_id",
    "plan_hash",
    "policy_snapshot_id",
    "evidence_snapshot_ids",
    "toolchain_manifest_id",
    "created_timestamp_utc",
    "dry_run_only",
    "requires_subsystem5_approval",
    "reversibility_statement",
    "plan_items",
    "stop_state"
  ],
  "properties": {
    "schema_version": {
      "type": "string",
      "enum": [
        "CorrectionPlanSchema:1",
        "CorrectionPlanSchema:2"
      ]
    },
    "plan_id": {
      "type": "string",
      "pattern": "^blake3:[0-9a-f]{64}$"
    },
    "plan_hash": {
      "type": "string",
      "pattern": "^blake3:[0-9a-f]{64}$"
    },
    "policy_snapshot_id": {
      "type": "string",
      "pattern": "^blake3:[0-9a-f]{64}$"
    },
    "evidence_snapshot_ids": {
      "type": "array",
      "items": {
        "type": "string",
        "pattern": "^blake3:[0-9a-f]{64}$"
      },
      "minItems": 1
    },
    "toolchain_manifest_id": {
      "type": "string",
      "pattern": "^blake3:[0-9a-f]{64}$"
    },
    "created_timestamp_utc": {
      "type": "string",
      "format": "date-time"
    },
    "dry_run_only": {
      "const": true
    },
    "requires_subsystem5_approval": {
      "const": true
    },
    "reversibility_statement": {
      "type": "string",
      "minLength": 1
    },
    "plan_items": {
      "type": "array",
      "minItems": 0,
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": [
          "item_id",
          "action_type",
          "target_file_id",
          "justification",
          "preconditions",
          "reversal_recipe",
          "collision_check"
        ],
        "properties": {
          "item_id": {
            "type": "string",
            "pattern": "^blake3:[0-9a-f]{64}$"
          },
          "action_type": {
            "type": "string",
            "enum": [
              "PROPOSE_RENAME",
              "PROPOSE_MOVE",
              "MARK_REDUNDANT",
              "GROUP_UNDER_CANONICAL"
            ]
          },
          "target_file_id": {
            "type": "string",
            "pattern": "^blake3:[0-9a-f]{64}$"
          },
          "source_relative_path": {
            "type": "string",
            "minLength": 1
          },
          "proposed_path": {
            "type": "string"
          },
          "proposed_name": {
            "type": "string"
          },
          "justification": {
            "type": "object",
            "additionalProperties": false,
            "required": [
              "duplicate_object_ids",
              "mislabel_object_ids",
              "evidence_ids"
            ],
            "properties": {
              "duplicate_object_ids": {
                "type": "array",
                "items": {
                  "type": "string",
                  "pattern": "^blake3:[0-9a-f]{64}$"
                }
              },
              "mislabel_object_ids": {
                "type": "array",
                "items": {
                  "type": "string",
                  "pattern": "^blake3:[0-9a-f]{64}$"
                }
              },
              "evidence_ids": {
                "type": "array",
                "items": {
                  "type": "string",
                  "pattern": "^blake3:[0-9a-f]{64}$"
                }
              }
            }
          },
          "preconditions": {
            "type": "array",
            "items": {
              "type": "string"
            }
          },
          "reversal_recipe": {
            "type": "string",
            "minLength": 1
          },
          "collision_check": {
            "type": "object",
            "additionalProperties": false,
            "required": [
              "performed",
              "collision_detected",
              "details"
            ],
            "properties": {
              "performed": {
                "type": "boolean"
              },
              "collision_detected": {
                "type": "boolean"
              },
              "details": {
                "type": "string"
              }
            }
          }
        },
        "allOf": [
          {
            "if": {
              "properties": { "action_type": { "const": "PROPOSE_RENAME" } },
              "required": [ "action_type" ]
            },
            "then": {
              "required": [ "proposed_name" ]
            }
          },
          {
            "if": {
              "properties": { "action_type": { "const": "PROPOSE_MOVE" } },
              "required": [ "action_type" ]
            },
            "then": {
              "required": [ "proposed_path" ]
            }
          },
          {
            "if": {
              "properties": { "schema_version": { "const": "CorrectionPlanSchema:1" } },
              "required": [ "schema_version" ]
            },
            "then": {
              "not": { "required": [ "source_relative_path" ] }
            }
          },
          {
            "if": {
              "properties": {
                "schema_version": { "const": "CorrectionPlanSchema:2" },
                "action_type": { "enum": [ "PROPOSE_MOVE", "PROPOSE_RENAME" ] }
              },
              "required": [ "schema_version", "action_type" ]
            },
            "then": {
              "required": [ "source_relative_path" ]
            }
          }
        ]
      }
    },
    "stop_state": {
      "type": "string",
      "enum": [
        "RESOLVED",
        "UNKNOWN",
        "UNKNOWN_PENDING",
        "BLOCKED_HUMAN",
        "CONFLICT",
        "HALT_CONFLICT",
        "HALT_STRUCTURAL"
      ]
    }
  }
}
JSON
```

## Block 21, line 5214

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
cat > src/aletheia_forensis/dupe_mislabel/correction_plan.py <<'PY'
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Sequence

from .ids import blake3_id_from_obj
from .validate import validate_artifact


ACTION_PROPOSE_RENAME = "PROPOSE_RENAME"
ACTION_PROPOSE_MOVE = "PROPOSE_MOVE"
ACTION_MARK_REDUNDANT = "MARK_REDUNDANT"
ACTION_GROUP_UNDER_CANONICAL = "GROUP_UNDER_CANONICAL"

_ALLOWED_ACTIONS = {
    ACTION_PROPOSE_RENAME,
    ACTION_PROPOSE_MOVE,
    ACTION_MARK_REDUNDANT,
    ACTION_GROUP_UNDER_CANONICAL,
}

_FORBIDDEN_ACTIONS = {
    "DELETE",
    "OVERWRITE",
    "TRANSCODE",
    "REMUX",
    "MUTATE_METADATA",
}

STOP_STATE_RESOLVED = "RESOLVED"


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


@dataclass(frozen=True)
class PlanItemInput:
    action_type: str
    target_file_id: str

    # Schema:2 instance targeting (relative to media_root; resolved via FileLocationIndex in executor)
    source_relative_path: Optional[str] = None

    proposed_path: Optional[str] = None
    proposed_name: Optional[str] = None
    duplicate_object_ids: Optional[Sequence[str]] = None
    mislabel_object_ids: Optional[Sequence[str]] = None
    evidence_ids: Optional[Sequence[str]] = None
    preconditions: Optional[Sequence[str]] = None

    # Schema wants reversal_recipe as a string
    reversal_recipe: str = "REVERSE_BY_RESTORING_PREVIOUS_PATH_AND_NAME"


class CorrectionPlanError(ValueError):
    pass


def build_correction_plan(
    *,
    policy_snapshot_id: str,
    evidence_snapshot_ids: Sequence[str],
    toolchain_manifest_id: str,
    plan_items: Sequence[PlanItemInput],
    reversibility_statement: str,
    dry_run_only: bool = True,
    requires_subsystem5_approval: bool = True,
) -> Dict[str, Any]:
    """
    LOCKED enforcement:
    - dry_run_only MUST be true (hard-fail if false)
    - requires_subsystem5_approval MUST be true (hard-fail if false)
    - Forbidden operations MUST hard-fail
    - Deterministic plan_hash from canonical content
    """

    if dry_run_only is not True:
        raise CorrectionPlanError("Violation: dry_run_only must be true")
    if requires_subsystem5_approval is not True:
        raise CorrectionPlanError("Violation: requires_subsystem5_approval must be true")
    if not reversibility_statement:
        raise CorrectionPlanError("Missing reversibility_statement")

    # Schema version selection:
    # - If any item uses source_relative_path => Schema:2 (instance-targetable plan items)
    uses_instance_targeting = any(
        (isinstance(pi.source_relative_path, str) and pi.source_relative_path.strip())
        for pi in plan_items
    )
    schema_version = "CorrectionPlanSchema:2" if uses_instance_targeting else "CorrectionPlanSchema:1"

    built_items: List[Dict[str, Any]] = []

    for pi in plan_items:
        if pi.action_type in _FORBIDDEN_ACTIONS:
            raise CorrectionPlanError(f"Forbidden action_type: {pi.action_type}")
        if pi.action_type not in _ALLOWED_ACTIONS:
            raise CorrectionPlanError(f"Unsupported action_type: {pi.action_type}")

        if pi.action_type in (ACTION_PROPOSE_RENAME, ACTION_PROPOSE_MOVE):
            if (pi.proposed_path is None) and (pi.proposed_name is None):
                raise CorrectionPlanError(
                    f"{pi.action_type} requires proposed_path and/or proposed_name"
                )

        item_core: Dict[str, Any] = {
            "action_type": pi.action_type,
            "target_file_id": pi.target_file_id,
            "justification": {
                "duplicate_object_ids": sorted(set(pi.duplicate_object_ids or [])),
                "mislabel_object_ids": sorted(set(pi.mislabel_object_ids or [])),
                "evidence_ids": sorted(set(pi.evidence_ids or [])),
            },
            "preconditions": list(pi.preconditions or []),

            # Schema requires reversal_recipe as a string
            "reversal_recipe": pi.reversal_recipe,

            # Schema requires collision_check object with performed/collision_detected/details
            # For this subsystem: we DO NOT touch filesystem, so checks are "not performed".
            "collision_check": {
                "performed": False,
                "collision_detected": False,
                "details": "NOT_PERFORMED_DRY_RUN_ONLY",
            },
        }

        # Schema:2 optional field
        if isinstance(pi.source_relative_path, str) and pi.source_relative_path.strip():
            item_core["source_relative_path"] = pi.source_relative_path.strip()

        # Omit optional fields entirely when not present (schema does not allow null)
        if pi.proposed_path is not None:
            item_core["proposed_path"] = pi.proposed_path
        if pi.proposed_name is not None:
            item_core["proposed_name"] = pi.proposed_name

        item_id = blake3_id_from_obj(item_core)
        item = dict(item_core)
        item["item_id"] = item_id
        built_items.append(item)

    built_items.sort(key=lambda x: x["item_id"])

    core_for_hash: Dict[str, Any] = {
        "schema_version": schema_version,
        "policy_snapshot_id": policy_snapshot_id,
        "evidence_snapshot_ids": sorted(set(evidence_snapshot_ids)),
        "toolchain_manifest_id": toolchain_manifest_id,
        "created_timestamp_utc": _now_utc_iso(),
        "dry_run_only": True,
        "requires_subsystem5_approval": True,
        "reversibility_statement": reversibility_statement,
        "plan_items": built_items,
        "stop_state": STOP_STATE_RESOLVED,
    }

    # Deterministic IDs from canonical core (minus timestamp).
    core_for_hash_id = dict(core_for_hash)
    core_for_hash_id.pop("created_timestamp_utc", None)

    plan_hash = blake3_id_from_obj(core_for_hash_id)

    obj = dict(core_for_hash)
    obj["plan_hash"] = plan_hash
    obj["plan_id"] = plan_hash

    validate_artifact(obj)
    return obj


__all__ = [
    "PlanItemInput",
    "CorrectionPlanError",
    "build_correction_plan",
    "ACTION_PROPOSE_RENAME",
    "ACTION_PROPOSE_MOVE",
    "ACTION_MARK_REDUNDANT",
    "ACTION_GROUP_UNDER_CANONICAL",
]
PY
```

## Block 22, line 5415

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
cat > src/aletheia_forensis/runners/dupe_mislabel_snapshot.py <<'PY'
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


def _quarantine_dest_dir_for_file_id(file_id: str) -> str:
    # Deterministic quarantine destination under media_root (execution layer joins with media_root).
    # This is intentionally namespace-isolated to avoid colliding with real library folders.
    return f"__aletheia_quarantine__/redundant/{file_id}"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="python -m aletheia_forensis.runners.dupe_mislabel_snapshot")
    ap.add_argument("--repo-root", required=True)
    ap.add_argument("--policy-snapshot-id", required=True)
    ap.add_argument("--evidence-snapshot-id", required=True)
    ap.add_argument("--toolchain-manifest-id", required=True)

    # Optional but strongly recommended: enables instance-level redundancy when the same file_hash
    # appears at multiple paths within the same evidence snapshot.
    ap.add_argument("--file-location-index-id", required=False, default=None)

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

    plan_items: List[PlanItemInput] = []

    # ---------------------------------------------------------------------
    # Instance-level: if FileLocationIndex says the same file_id appears at multiple paths,
    # generate executable PROPOSE_MOVE items targeting the redundant instance path(s).
    # ---------------------------------------------------------------------
    if args.file_location_index_id:
        idx = _load_file_location_index(repo_root, args.file_location_index_id)
        entries = list(idx.get("entries") or [])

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
                multi.append((fid, sorted(rels)))

        multi.sort(key=lambda t: t[0])

        for fid, rels in multi:
            redundants = rels[1:]
            if not redundants:
                continue

            # Informational marker (non-executable, but preserved for reporting)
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

            # Executable move(s): move each redundant path instance into quarantine
            for rpath in redundants:
                plan_items.append(
                    PlanItemInput(
                        action_type=ACTION_PROPOSE_MOVE,
                        target_file_id=fid,
                        source_relative_path=rpath,
                        proposed_path=_quarantine_dest_dir_for_file_id(fid),
                        duplicate_object_ids=[],
                        mislabel_object_ids=[],
                        evidence_ids=[args.evidence_snapshot_id],
                        preconditions=[
                            "EXECUTOR_REQUIRES_FILE_LOCATION_INDEX_ID",
                            "MOVE_IS_REVERSIBLE_BY_RESTORING_PREVIOUS_REL_PATH",
                        ],
                    )
                )

    # ---------------------------------------------------------------------
    # Existing Tier-1/Tier-2: pairwise EvidenceObject comparisons.
    # ---------------------------------------------------------------------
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
            reversibility_statement="NO_OP_NO_ACTIONABLE_DUPLICATES",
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
            "instance-level redundants => PROPOSE_MOVE to __aletheia_quarantine__/redundant/<file_id>/ "
            "with source_relative_path for safe instance targeting"
        ),
    )
    print(json.dumps(plan, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
PY
```

## Block 23, line 5786

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
cat > src/aletheia_forensis/runners/correction_apply.py <<'PY'
from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Mapping, Optional

import os

from aletheia_forensis.storage.atomic import atomic_write_bytes
from aletheia_forensis.storage.locks import file_lock
from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.ids.primitives import blake3_id

from aletheia_forensis.safety import validate as safety_validate


ACTION_PROPOSE_RENAME = "PROPOSE_RENAME"
ACTION_PROPOSE_MOVE = "PROPOSE_MOVE"

ALLOWED_APPLY_ACTIONS = {ACTION_PROPOSE_RENAME, ACTION_PROPOSE_MOVE}

STOP_RESOLVED = "RESOLVED"
STOP_BLOCKED_HUMAN = "BLOCKED_HUMAN"
STOP_HALT_STRUCTURAL = "HALT_STRUCTURAL"


def _now_utc_iso() -> str:
    return (
        datetime.now(timezone.utc)
        .replace(microsecond=0)
        .isoformat()
        .replace("+00:00", "Z")
    )


def _id_from_obj(obj: Dict[str, Any]) -> str:
    return blake3_id(canonical_json_bytes(obj))


def _validate_safety_approval_record(obj: Dict[str, Any]) -> None:
    fn = getattr(safety_validate, "validate_approval_record_strict", None)
    if callable(fn):
        fn(obj)
        return
    fn = getattr(safety_validate, "validate_safety_artifact", None)
    if callable(fn):
        fn(obj)
        return
    raise RuntimeError("No safety approval record validator available")


def _validate_safety_dry_run_report(obj: Dict[str, Any]) -> None:
    fn = getattr(safety_validate, "validate_dry_run_report_strict", None)
    if callable(fn):
        fn(obj)
        return
    fn = getattr(safety_validate, "validate_safety_artifact", None)
    if callable(fn):
        fn(obj)
        return
    raise RuntimeError("No safety dry-run report validator available")


def _id_to_filename(x: str) -> str:
    return x.replace(":", "_")


def _operator_reports_dir(evidence_store_root: Path) -> Path:
    return evidence_store_root / "operator_reports"


def _persist_operator_report(
    *,
    evidence_store_root: Path,
    report_obj: Dict[str, Any],
    report_id: str,
) -> Path:
    out_dir = _operator_reports_dir(evidence_store_root)
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"{_id_to_filename(report_id)}.json"
    data = canonical_json_bytes(report_obj) + b"\n"

    lock_path = out_path.with_suffix(out_path.suffix + ".lock")
    with file_lock(lock_path):
        if out_path.exists():
            existing = out_path.read_bytes()
            if existing != data:
                raise RuntimeError(
                    "IMMUTABILITY VIOLATION: operator report exists with different bytes"
                )
            return out_path
        atomic_write_bytes(out_path, data)
        return out_path


def _file_location_map(file_location_index: Mapping[str, Any]) -> Dict[str, List[str]]:
    entries = file_location_index.get("entries")
    if not isinstance(entries, list) or not entries:
        raise ValueError("file_location_index.entries missing/invalid")

    out: Dict[str, List[str]] = {}
    for e in entries:
        if not isinstance(e, dict):
            continue
        fid = e.get("file_id")
        rels = e.get("relative_paths")
        if isinstance(fid, str) and fid.startswith("blake3:") and isinstance(rels, list) and rels:
            out[fid] = [str(x) for x in rels if isinstance(x, str) and x]
    return out


def _resolve_current_abs(
    *,
    media_root: Path,
    file_id: str,
    file_map: Dict[str, List[str]],
    source_relative_path: Optional[str],
) -> Optional[Path]:
    rels = sorted(file_map.get(file_id, []))
    if not rels:
        return None

    if isinstance(source_relative_path, str) and source_relative_path:
        if source_relative_path not in rels:
            # Hard fail: plan claims to target a specific instance not present in the authoritative location index.
            raise RuntimeError(
                f"INSTANCE_TARGET_MISMATCH: source_relative_path not in FileLocationIndex for {file_id}: {source_relative_path}"
            )
        return (media_root / source_relative_path).resolve()

    # Legacy fallback: deterministic first mapping
    return (media_root / rels[0]).resolve()


def _compute_destination(
    *,
    media_root: Path,
    current_abs: Path,
    action_type: str,
    proposed_path: Optional[str],
    proposed_name: Optional[str],
) -> Path:
    dest_dir = current_abs.parent
    dest_name = current_abs.name

    if action_type == ACTION_PROPOSE_MOVE:
        if not proposed_path:
            raise ValueError("PROPOSE_MOVE missing proposed_path")
        dest_dir = (media_root / proposed_path).resolve()

    if action_type == ACTION_PROPOSE_RENAME:
        if not proposed_name:
            raise ValueError("PROPOSE_RENAME missing proposed_name")
        dest_name = proposed_name

    # Allow combined (move+rename) if both are present
    if proposed_path:
        dest_dir = (media_root / proposed_path).resolve()
    if proposed_name:
        dest_name = proposed_name

    return (dest_dir / dest_name).resolve()


def apply_correction_plan_with_approval(
    *,
    correction_plan: Mapping[str, Any],
    dry_run_report: Mapping[str, Any],
    approval_record: Mapping[str, Any],
    file_location_index: Mapping[str, Any],
    media_root: Path,
    evidence_store_root: Path,
) -> Dict[str, Any]:
    """
    Applies rename/move actions from CorrectionPlan ONLY if safety approval allows it.

    Gating:
    - approval_record validates against SafetyApprovalRecordSchema:1
    - decision must be APPROVED
    - correction_plan.plan_id must be in approval_record.plan_ids
    - if dry_run_report exposes approval_request_id, it must equal approval_record.approval_request_id

    Execution:
    - Only PROPOSE_RENAME / PROPOSE_MOVE are executed
    - Collision checks are mandatory
    - Uses os.replace for atomic rename/move
    - Emits an immutable OperatorCorrectionApplyReport to evidence_store_root/operator_reports

    Instance targeting:
    - If plan item includes source_relative_path, that instance is the one moved/renamed.
    - If absent, legacy behavior uses the first mapped relative path deterministically.
    """
    _validate_safety_dry_run_report(dict(dry_run_report))
    _validate_safety_approval_record(dict(approval_record))

    plan_id = str(correction_plan.get("plan_id") or "")
    plan_hash = str(correction_plan.get("plan_hash") or "")
    if not plan_id.startswith("blake3:") or not plan_hash.startswith("blake3:"):
        raise ValueError("correction_plan missing plan_id/plan_hash")

    decision = approval_record.get("decision")
    if decision != "APPROVED":
        report = {
            "schema_version": "OperatorCorrectionApplyReport:1",
            "report_type": "CorrectionApply",
            "created_utc": _now_utc_iso(),
            "plan_id": plan_id,
            "plan_hash": plan_hash,
            "status": "BLOCKED",
            "stop_state": STOP_BLOCKED_HUMAN,
            "blockers": ["BLOCKER_NOT_APPROVED; decision!=APPROVED"],
            "applied": [],
            "skipped": [],
            "errors": [],
        }
        report_id = _id_from_obj({k: v for k, v in report.items() if k != "created_utc"})
        report["report_id"] = report_id
        _persist_operator_report(
            evidence_store_root=evidence_store_root, report_obj=report, report_id=report_id
        )
        return report

    plan_ids = approval_record.get("plan_ids")
    if not (isinstance(plan_ids, list) and plan_ids and all(isinstance(x, str) for x in plan_ids)):
        raise RuntimeError("APPROVAL STRUCTURE ERROR: approval_record.plan_ids missing/invalid")
    if plan_id not in plan_ids:
        raise RuntimeError("APPROVAL BINDING MISMATCH: correction plan_id not present in approval_record.plan_ids")

    dry_req = dry_run_report.get("approval_request_id")
    appr_req = approval_record.get("approval_request_id")
    if isinstance(dry_req, str) and dry_req:
        if not isinstance(appr_req, str) or not appr_req:
            raise RuntimeError("APPROVAL BINDING MISSING: approval_record.approval_request_id required")
        if appr_req != dry_req:
            raise RuntimeError("APPROVAL BINDING MISMATCH: approval_request_id differs (dry_run_report vs approval_record)")

    file_map = _file_location_map(file_location_index)

    applied: List[Dict[str, Any]] = []
    skipped: List[Dict[str, Any]] = []
    errors: List[str] = []

    for it in correction_plan.get("plan_items", []) or []:
        if not isinstance(it, dict):
            continue
        action_type = str(it.get("action_type") or "")
        target_file_id = str(it.get("target_file_id") or "")
        item_id = str(it.get("item_id") or "")
        source_rel = it.get("source_relative_path")
        source_rel = str(source_rel) if isinstance(source_rel, str) and source_rel else None

        if action_type not in ALLOWED_APPLY_ACTIONS:
            skipped.append(
                {
                    "item_id": item_id,
                    "action_type": action_type,
                    "target_file_id": target_file_id,
                    "reason": "non-executable action_type (dry-run only in this executor)",
                }
            )
            continue

        try:
            cur_abs = _resolve_current_abs(
                media_root=media_root,
                file_id=target_file_id,
                file_map=file_map,
                source_relative_path=source_rel,
            )
        except Exception as e:
            errors.append(f"item_id={item_id}: current_path_resolve_error: {type(e).__name__}: {e}")
            continue

        if cur_abs is None:
            skipped.append(
                {
                    "item_id": item_id,
                    "action_type": action_type,
                    "target_file_id": target_file_id,
                    "reason": "missing current path mapping in FileLocationIndex",
                }
            )
            continue

        try:
            dest_abs = _compute_destination(
                media_root=media_root,
                current_abs=cur_abs,
                action_type=action_type,
                proposed_path=it.get("proposed_path"),
                proposed_name=it.get("proposed_name"),
            )
        except Exception as e:
            errors.append(f"item_id={item_id}: destination_compute_error: {type(e).__name__}: {e}")
            continue

        if dest_abs.exists() and dest_abs != cur_abs:
            errors.append(f"item_id={item_id}: collision_detected: dest exists: {dest_abs}")
            continue

        dest_abs.parent.mkdir(parents=True, exist_ok=True)

        try:
            os.replace(str(cur_abs), str(dest_abs))
        except Exception as e:
            errors.append(f"item_id={item_id}: os.replace failed: {type(e).__name__}: {e}")
            continue

        applied.append(
            {
                "item_id": item_id,
                "action_type": action_type,
                "target_file_id": target_file_id,
                "source_relative_path": source_rel or "",
                "from_abs": str(cur_abs),
                "to_abs": str(dest_abs),
            }
        )

    status = "APPLIED" if errors == [] else "PARTIAL"
    stop_state = STOP_RESOLVED if errors == [] else STOP_HALT_STRUCTURAL

    report = {
        "schema_version": "OperatorCorrectionApplyReport:1",
        "report_type": "CorrectionApply",
        "created_utc": _now_utc_iso(),
        "plan_id": plan_id,
        "plan_hash": plan_hash,
        "approval_record_id": str(approval_record.get("artifact_id") or ""),
        "status": status,
        "stop_state": stop_state,
        "blockers": [],
        "applied": applied,
        "skipped": skipped,
        "errors": errors,
    }

    report_id = _id_from_obj({k: v for k, v in report.items() if k != "created_utc"})
    report["report_id"] = report_id
    _persist_operator_report(
        evidence_store_root=evidence_store_root, report_obj=report, report_id=report_id
    )
    return report
PY
```

## Block 24, line 6140

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Block 25, line 6176

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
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
```

## Block 26, line 6336

```bash
cat > /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/schemas/correction_plan_v2.schema.json <<'JSON'
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "$id": "CorrectionPlanSchema:2",
  "title": "CorrectionPlanSchema:2",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "plan_id",
    "plan_hash",
    "policy_snapshot_id",
    "evidence_snapshot_ids",
    "toolchain_manifest_id",
    "created_timestamp_utc",
    "dry_run_only",
    "requires_subsystem5_approval",
    "reversibility_statement",
    "plan_items",
    "stop_state"
  ],
  "properties": {
    "schema_version": { "const": "CorrectionPlanSchema:2" },
    "plan_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
    "plan_hash": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
    "policy_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
    "evidence_snapshot_ids": {
      "type": "array",
      "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
      "minItems": 1
    },
    "toolchain_manifest_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
    "created_timestamp_utc": { "type": "string", "format": "date-time" },
    "dry_run_only": { "const": true },
    "requires_subsystem5_approval": { "const": true },
    "reversibility_statement": { "type": "string", "minLength": 1 },
    "plan_items": {
      "type": "array",
      "minItems": 0,
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": [
          "item_id",
          "action_type",
          "target_file_id",
          "justification",
          "preconditions",
          "reversal_recipe",
          "collision_check"
        ],
        "properties": {
          "item_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
          "action_type": {
            "type": "string",
            "enum": [
              "PROPOSE_RENAME",
              "PROPOSE_MOVE",
              "MARK_REDUNDANT",
              "GROUP_UNDER_CANONICAL"
            ]
          },
          "target_file_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

          "proposed_path": { "type": "string" },
          "proposed_name": { "type": "string" },

          "source_relative_path": {
            "type": "string",
            "minLength": 1,
            "description": "When multiple filesystem instances exist for the same target_file_id, identifies which relative path this plan item applies to. Execution uses FileLocationIndex to resolve."
          },

          "justification": {
            "type": "object",
            "additionalProperties": false,
            "required": [
              "duplicate_object_ids",
              "mislabel_object_ids",
              "evidence_ids"
            ],
            "properties": {
              "duplicate_object_ids": {
                "type": "array",
                "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
              },
              "mislabel_object_ids": {
                "type": "array",
                "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
              },
              "evidence_ids": {
                "type": "array",
                "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
              }
            }
          },
          "preconditions": {
            "type": "array",
            "items": { "type": "string" }
          },
          "reversal_recipe": { "type": "string", "minLength": 1 },
          "collision_check": {
            "type": "object",
            "additionalProperties": false,
            "required": [ "performed", "collision_detected", "details" ],
            "properties": {
              "performed": { "type": "boolean" },
              "collision_detected": { "type": "boolean" },
              "details": { "type": "string" }
            }
          }
        },
        "allOf": [
          {
            "if": { "properties": { "action_type": { "const": "PROPOSE_RENAME" } }, "required": [ "action_type" ] },
            "then": { "required": [ "proposed_name" ] }
          },
          {
            "if": { "properties": { "action_type": { "const": "PROPOSE_MOVE" } }, "required": [ "action_type" ] },
            "then": { "required": [ "proposed_path" ] }
          }
        ]
      }
    },
    "stop_state": {
      "type": "string",
      "enum": [
        "RESOLVED",
        "UNKNOWN",
        "UNKNOWN_PENDING",
        "BLOCKED_HUMAN",
        "CONFLICT",
        "HALT_CONFLICT",
        "HALT_STRUCTURAL"
      ]
    }
  }
}
JSON
```

## Block 27, line 6483

```bash
cat > /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/validate.py <<'PY'
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, Mapping

import jsonschema


class SchemaVersionError(ValueError):
    pass


class ArtifactValidationError(ValueError):
    pass


_SCHEMAS: Dict[str, str] = {
    "CorrectionPlanSchema:1": "correction_plan.schema.json",
    "CorrectionPlanSchema:2": "correction_plan_v2.schema.json",
}


def _schemas_dir() -> Path:
    return Path(__file__).resolve().parent / "schemas"


def _load_schema(schema_version: str) -> Dict[str, Any]:
    if schema_version not in _SCHEMAS:
        raise SchemaVersionError(f"Unsupported schema_version: {schema_version}")
    p = _schemas_dir() / _SCHEMAS[schema_version]
    if not p.exists():
        raise SchemaVersionError(f"Schema file missing for {schema_version}: {p}")
    return json.loads(p.read_text(encoding="utf-8"))


def validate_artifact(obj: Mapping[str, Any]) -> None:
    if not isinstance(obj, Mapping):
        raise TypeError("artifact must be a mapping")

    schema_version = obj.get("schema_version")
    if not isinstance(schema_version, str) or not schema_version:
        raise ArtifactValidationError("artifact missing/invalid schema_version")

    schema = _load_schema(schema_version)

    try:
        jsonschema.validate(instance=dict(obj), schema=schema)
    except jsonschema.ValidationError as e:
        raise ArtifactValidationError(str(e)) from e


__all__ = ["validate_artifact", "SchemaVersionError", "ArtifactValidationError"]
PY
```

## Block 28, line 6546

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1 \
  --evidence-snapshot-id blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec \
  --toolchain-manifest-id blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6 \
  --file-location-index-id blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df
```

## Block 29, line 6606

```bash
cat > /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/validate.py <<'PY'
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, Mapping

import jsonschema


class SchemaVersionError(ValueError):
    pass


class ArtifactValidationError(ValueError):
    pass


_SCHEMAS: Dict[str, str] = {
    "CorrectionPlanSchema:1": "correction_plan.schema.json",
    "CorrectionPlanSchema:2": "correction_plan_v2.schema.json",
}


def _schemas_dir() -> Path:
    return Path(__file__).resolve().parent / "schemas"


def _load_schema(schema_version: str) -> Dict[str, Any]:
    fname = _SCHEMAS.get(schema_version)
    if not fname:
        raise SchemaVersionError(f"Unsupported schema_version: {schema_version}")

    p = _schemas_dir() / fname
    if not p.exists():
        raise SchemaVersionError(f"Schema file missing for {schema_version}: {p}")

    return json.loads(p.read_text(encoding="utf-8"))


def validate_artifact(obj: Mapping[str, Any]) -> None:
    if not isinstance(obj, Mapping):
        raise TypeError("artifact must be a mapping")

    schema_version = obj.get("schema_version")
    if not isinstance(schema_version, str) or not schema_version:
        raise ArtifactValidationError("artifact missing/invalid schema_version")

    schema = _load_schema(schema_version)

    try:
        jsonschema.validate(instance=dict(obj), schema=schema)
    except jsonschema.ValidationError as e:
        raise ArtifactValidationError(str(e)) from e


__all__ = ["validate_artifact", "SchemaVersionError", "ArtifactValidationError"]
PY
```

## Block 30, line 6671

```bash
cat > /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/schemas/correction_plan_v2.schema.json <<'JSON'
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "$id": "CorrectionPlanSchema:2",
  "title": "CorrectionPlanSchema:2",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "plan_id",
    "plan_hash",
    "policy_snapshot_id",
    "evidence_snapshot_ids",
    "toolchain_manifest_id",
    "created_timestamp_utc",
    "dry_run_only",
    "requires_subsystem5_approval",
    "reversibility_statement",
    "plan_items",
    "stop_state"
  ],
  "properties": {
    "schema_version": { "const": "CorrectionPlanSchema:2" },
    "plan_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
    "plan_hash": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
    "policy_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
    "evidence_snapshot_ids": {
      "type": "array",
      "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
      "minItems": 1
    },
    "toolchain_manifest_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
    "created_timestamp_utc": { "type": "string", "format": "date-time" },
    "dry_run_only": { "const": true },
    "requires_subsystem5_approval": { "const": true },
    "reversibility_statement": { "type": "string", "minLength": 1 },
    "plan_items": {
      "type": "array",
      "minItems": 0,
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": [
          "item_id",
          "action_type",
          "target_file_id",
          "justification",
          "preconditions",
          "reversal_recipe",
          "collision_check"
        ],
        "properties": {
          "item_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
          "action_type": {
            "type": "string",
            "enum": [
              "PROPOSE_RENAME",
              "PROPOSE_MOVE",
              "MARK_REDUNDANT",
              "GROUP_UNDER_CANONICAL"
            ]
          },
          "target_file_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
          "proposed_path": { "type": "string" },
          "proposed_name": { "type": "string" },
          "source_relative_path": {
            "type": "string",
            "minLength": 1
          },
          "justification": {
            "type": "object",
            "additionalProperties": false,
            "required": [
              "duplicate_object_ids",
              "mislabel_object_ids",
              "evidence_ids"
            ],
            "properties": {
              "duplicate_object_ids": {
                "type": "array",
                "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
              },
              "mislabel_object_ids": {
                "type": "array",
                "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
              },
              "evidence_ids": {
                "type": "array",
                "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
              }
            }
          },
          "preconditions": { "type": "array", "items": { "type": "string" } },
          "reversal_recipe": { "type": "string", "minLength": 1 },
          "collision_check": {
            "type": "object",
            "additionalProperties": false,
            "required": [ "performed", "collision_detected", "details" ],
            "properties": {
              "performed": { "type": "boolean" },
              "collision_detected": { "type": "boolean" },
              "details": { "type": "string" }
            }
          }
        },
        "allOf": [
          {
            "if": { "properties": { "action_type": { "const": "PROPOSE_RENAME" } }, "required": [ "action_type" ] },
            "then": { "required": [ "proposed_name" ] }
          },
          {
            "if": { "properties": { "action_type": { "const": "PROPOSE_MOVE" } }, "required": [ "action_type" ] },
            "then": { "required": [ "proposed_path" ] }
          }
        ]
      }
    },
    "stop_state": {
      "type": "string",
      "enum": [
        "RESOLVED",
        "UNKNOWN",
        "UNKNOWN_PENDING",
        "BLOCKED_HUMAN",
        "CONFLICT",
        "HALT_CONFLICT",
        "HALT_STRUCTURAL"
      ]
    }
  }
}
JSON
```

## Block 31, line 6810

```bash
python3 - <<'PY'
from pathlib import Path
p = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/validate.py")
s = p.read_text("utf-8")
print("HAS_V2 =", ("CorrectionPlanSchema:2" in s))
PY
```

## Block 32, line 6825

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1 \
  --evidence-snapshot-id blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec \
  --toolchain-manifest-id blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6 \
  --file-location-index-id blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df
```

## Block 33, line 6888

```bash
cat > /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/validate.py <<'PY'
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any, Dict, Mapping

import jsonschema


class SchemaVersionError(ValueError):
    pass


class ArtifactValidationError(ValueError):
    pass


# Explicit overrides where filename does NOT follow the normal pattern.
_EXPLICIT: Dict[str, str] = {
    "CorrectionPlanSchema:1": "correction_plan.schema.json",
    "CorrectionPlanSchema:2": "correction_plan_v2.schema.json",
}


def _schemas_dir() -> Path:
    return Path(__file__).resolve().parent / "schemas"


def _camel_to_snake(s: str) -> str:
    # "DuplicateObject" -> "duplicate_object"
    s = re.sub(r"(.)([A-Z][a-z]+)", r"\1_\2", s)
    s = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", s)
    return s.lower()


def _infer_schema_filename(schema_version: str) -> str:
    """
    Default filename rule used across dupe_mislabel schemas:
      <ArtifactName>.schema.json

    Where schema_version is like:
      DuplicateObjectSchema:1
      DuplicateClusterSchema:1
      MislabelObjectSchema:1
      CorrectionPlanSchema:1

    We drop trailing 'Schema' and snake_case the rest:
      DuplicateObjectSchema -> duplicate_object.schema.json
    """
    name = schema_version.split(":", 1)[0]
    if not name.endswith("Schema"):
        raise SchemaVersionError(f"Unsupported schema_version: {schema_version}")
    base = name[: -len("Schema")]
    if not base:
        raise SchemaVersionError(f"Unsupported schema_version: {schema_version}")
    return f"{_camel_to_snake(base)}.schema.json"


def _load_schema(schema_version: str) -> Dict[str, Any]:
    fname = _EXPLICIT.get(schema_version) or _infer_schema_filename(schema_version)
    p = _schemas_dir() / fname
    if not p.exists():
        raise SchemaVersionError(f"Unsupported schema_version: {schema_version} (missing file {p})")
    return json.loads(p.read_text(encoding="utf-8"))


def validate_artifact(obj: Mapping[str, Any]) -> None:
    if not isinstance(obj, Mapping):
        raise TypeError("artifact must be a mapping")

    schema_version = obj.get("schema_version")
    if not isinstance(schema_version, str) or not schema_version:
        raise ArtifactValidationError("artifact missing/invalid schema_version")

    schema = _load_schema(schema_version)

    try:
        jsonschema.validate(instance=dict(obj), schema=schema)
    except jsonschema.ValidationError as e:
        raise ArtifactValidationError(str(e)) from e


__all__ = ["validate_artifact", "SchemaVersionError", "ArtifactValidationError"]
PY
```

## Block 34, line 6981

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1 \
  --evidence-snapshot-id blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec \
  --toolchain-manifest-id blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6 \
  --file-location-index-id blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df
```

## Block 35, line 7076

```bash
cat > /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/correction_apply.py <<'PY'
from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Mapping, Optional

import os

from aletheia_forensis.storage.atomic import atomic_write_bytes
from aletheia_forensis.storage.locks import file_lock
from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.ids.primitives import blake3_id

from aletheia_forensis.safety import validate as safety_validate


ACTION_PROPOSE_RENAME = "PROPOSE_RENAME"
ACTION_PROPOSE_MOVE = "PROPOSE_MOVE"

ALLOWED_APPLY_ACTIONS = {ACTION_PROPOSE_RENAME, ACTION_PROPOSE_MOVE}

STOP_RESOLVED = "RESOLVED"
STOP_BLOCKED_HUMAN = "BLOCKED_HUMAN"
STOP_HALT_STRUCTURAL = "HALT_STRUCTURAL"


def _now_utc_iso() -> str:
    return (
        datetime.now(timezone.utc)
        .replace(microsecond=0)
        .isoformat()
        .replace("+00:00", "Z")
    )


def _id_from_obj(obj: Dict[str, Any]) -> str:
    return blake3_id(canonical_json_bytes(obj))


def _validate_safety_approval_record(obj: Dict[str, Any]) -> None:
    fn = getattr(safety_validate, "validate_approval_record_strict", None)
    if callable(fn):
        fn(obj)
        return
    fn = getattr(safety_validate, "validate_safety_artifact", None)
    if callable(fn):
        fn(obj)
        return
    raise RuntimeError("No safety approval record validator available")


def _validate_safety_dry_run_report(obj: Dict[str, Any]) -> None:
    fn = getattr(safety_validate, "validate_dry_run_report_strict", None)
    if callable(fn):
        fn(obj)
        return
    fn = getattr(safety_validate, "validate_safety_artifact", None)
    if callable(fn):
        fn(obj)
        return
    raise RuntimeError("No safety dry-run report validator available")


def _id_to_filename(x: str) -> str:
    return x.replace(":", "_")


def _operator_reports_dir(evidence_store_root: Path) -> Path:
    return evidence_store_root / "operator_reports"


def _persist_operator_report(
    *,
    evidence_store_root: Path,
    report_obj: Dict[str, Any],
    report_id: str,
) -> Path:
    out_dir = _operator_reports_dir(evidence_store_root)
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"{_id_to_filename(report_id)}.json"
    data = canonical_json_bytes(report_obj) + b"\n"

    lock_path = out_path.with_suffix(out_path.suffix + ".lock")
    with file_lock(lock_path):
        if out_path.exists():
            existing = out_path.read_bytes()
            if existing != data:
                raise RuntimeError(
                    "IMMUTABILITY VIOLATION: operator report exists with different bytes"
                )
            return out_path
        atomic_write_bytes(out_path, data)
        return out_path


def _file_location_map(file_location_index: Mapping[str, Any]) -> Dict[str, List[str]]:
    entries = file_location_index.get("entries")
    if not isinstance(entries, list) or not entries:
        raise ValueError("file_location_index.entries missing/invalid")

    out: Dict[str, List[str]] = {}
    for e in entries:
        if not isinstance(e, dict):
            continue
        fid = e.get("file_id")
        rels = e.get("relative_paths")
        if isinstance(fid, str) and fid.startswith("blake3:") and isinstance(rels, list) and rels:
            out[fid] = [str(x) for x in rels if isinstance(x, str) and x]
    return out


def _resolve_current_abs(
    *,
    media_root: Path,
    file_id: str,
    file_map: Dict[str, List[str]],
    source_relative_path: Optional[str],
) -> Optional[Path]:
    """
    If source_relative_path is provided (CorrectionPlanSchema:2 instance targeting),
    it MUST be one of the known relative_paths for that file_id in the provided FileLocationIndex.
    """
    rels = sorted(file_map.get(file_id, []))
    if not rels:
        return None

    if source_relative_path is not None:
        if not isinstance(source_relative_path, str) or not source_relative_path:
            raise ValueError("source_relative_path invalid")
        if source_relative_path not in rels:
            raise ValueError("source_relative_path not present in FileLocationIndex for target_file_id")
        rel = source_relative_path
    else:
        rel = rels[0]

    cur = (media_root / rel).resolve()
    # Safety: must remain under media_root
    try:
        cur.relative_to(media_root.resolve())
    except Exception as e:
        raise ValueError(f"resolved current_abs escapes media_root: {cur}") from e

    return cur


def _compute_destination(
    *,
    media_root: Path,
    current_abs: Path,
    action_type: str,
    proposed_path: Optional[str],
    proposed_name: Optional[str],
) -> Path:
    dest_dir = current_abs.parent
    dest_name = current_abs.name

    if action_type == ACTION_PROPOSE_MOVE:
        if not proposed_path:
            raise ValueError("PROPOSE_MOVE missing proposed_path")
        dest_dir = (media_root / proposed_path).resolve()

    if action_type == ACTION_PROPOSE_RENAME:
        if not proposed_name:
            raise ValueError("PROPOSE_RENAME missing proposed_name")
        dest_name = proposed_name

    # Allow combined (move+rename) if both are present
    if proposed_path:
        dest_dir = (media_root / proposed_path).resolve()
    if proposed_name:
        dest_name = proposed_name

    dest = (dest_dir / dest_name).resolve()

    # Safety: destination must remain under media_root
    try:
        dest.relative_to(media_root.resolve())
    except Exception as e:
        raise ValueError(f"resolved destination escapes media_root: {dest}") from e

    return dest


def apply_correction_plan_with_approval(
    *,
    correction_plan: Mapping[str, Any],
    dry_run_report: Mapping[str, Any],
    approval_record: Mapping[str, Any],
    file_location_index: Mapping[str, Any],
    media_root: Path,
    evidence_store_root: Path,
) -> Dict[str, Any]:
    """
    Applies rename/move actions from CorrectionPlan ONLY if safety approval allows it.

    Gating:
    - approval_record validates against SafetyApprovalRecordSchema:1
    - decision must be APPROVED
    - correction_plan.plan_id must be in approval_record.plan_ids
    - if dry_run_report exposes approval_request_id, it must equal approval_record.approval_request_id

    Execution:
    - Only PROPOSE_RENAME / PROPOSE_MOVE are executed
    - Collision checks are mandatory
    - Uses os.replace for atomic rename/move
    - Emits an immutable OperatorCorrectionApplyReport to evidence_store_root/operator_reports

    Instance targeting:
    - If plan item includes source_relative_path (CorrectionPlanSchema:2),
      we apply to that exact instance (must match FileLocationIndex for that file_id).
    """
    _validate_safety_dry_run_report(dict(dry_run_report))
    _validate_safety_approval_record(dict(approval_record))

    plan_id = str(correction_plan.get("plan_id") or "")
    plan_hash = str(correction_plan.get("plan_hash") or "")
    if not plan_id.startswith("blake3:") or not plan_hash.startswith("blake3:"):
        raise ValueError("correction_plan missing plan_id/plan_hash")

    decision = approval_record.get("decision")
    if decision != "APPROVED":
        report = {
            "schema_version": "OperatorCorrectionApplyReport:1",
            "report_type": "CorrectionApply",
            "created_utc": _now_utc_iso(),
            "plan_id": plan_id,
            "plan_hash": plan_hash,
            "status": "BLOCKED",
            "stop_state": STOP_BLOCKED_HUMAN,
            "blockers": ["BLOCKER_NOT_APPROVED; decision!=APPROVED"],
            "applied": [],
            "skipped": [],
            "errors": [],
        }
        report_id = _id_from_obj({k: v for k, v in report.items() if k != "created_utc"})
        report["report_id"] = report_id
        _persist_operator_report(
            evidence_store_root=evidence_store_root, report_obj=report, report_id=report_id
        )
        return report

    plan_ids = approval_record.get("plan_ids")
    if not (isinstance(plan_ids, list) and plan_ids and all(isinstance(x, str) for x in plan_ids)):
        raise RuntimeError("APPROVAL STRUCTURE ERROR: approval_record.plan_ids missing/invalid")
    if plan_id not in plan_ids:
        raise RuntimeError(
            "APPROVAL BINDING MISMATCH: correction plan_id not present in approval_record.plan_ids"
        )

    # Optional but strong binding if dry_run_report includes approval_request_id
    dry_req = dry_run_report.get("approval_request_id")
    appr_req = approval_record.get("approval_request_id")
    if isinstance(dry_req, str) and dry_req:
        if not isinstance(appr_req, str) or not appr_req:
            raise RuntimeError("APPROVAL BINDING MISSING: approval_record.approval_request_id required")
        if appr_req != dry_req:
            raise RuntimeError(
                "APPROVAL BINDING MISMATCH: approval_request_id differs (dry_run_report vs approval_record)"
            )

    file_map = _file_location_map(file_location_index)

    applied: List[Dict[str, Any]] = []
    skipped: List[Dict[str, Any]] = []
    errors: List[str] = []

    for it in correction_plan.get("plan_items", []) or []:
        if not isinstance(it, dict):
            continue
        action_type = str(it.get("action_type") or "")
        target_file_id = str(it.get("target_file_id") or "")
        item_id = str(it.get("item_id") or "")
        source_rel = it.get("source_relative_path")
        if source_rel is not None and not isinstance(source_rel, str):
            source_rel = None  # treat junk as absent; resolution will fall back to canonical instance

        if action_type not in ALLOWED_APPLY_ACTIONS:
            skipped.append(
                {
                    "item_id": item_id,
                    "action_type": action_type,
                    "target_file_id": target_file_id,
                    "reason": "non-executable action_type (dry-run only in this executor)",
                }
            )
            continue

        try:
            cur_abs = _resolve_current_abs(
                media_root=media_root,
                file_id=target_file_id,
                file_map=file_map,
                source_relative_path=source_rel,
            )
        except Exception as e:
            errors.append(f"item_id={item_id}: current_path_resolve_error: {type(e).__name__}: {e}")
            continue

        if cur_abs is None:
            skipped.append(
                {
                    "item_id": item_id,
                    "action_type": action_type,
                    "target_file_id": target_file_id,
                    "reason": "missing current path mapping in FileLocationIndex",
                }
            )
            continue

        try:
            dest_abs = _compute_destination(
                media_root=media_root,
                current_abs=cur_abs,
                action_type=action_type,
                proposed_path=it.get("proposed_path"),
                proposed_name=it.get("proposed_name"),
            )
        except Exception as e:
            errors.append(f"item_id={item_id}: destination_compute_error: {type(e).__name__}: {e}")
            continue

        if dest_abs.exists() and dest_abs != cur_abs:
            errors.append(f"item_id={item_id}: collision_detected: dest exists: {dest_abs}")
            continue

        dest_abs.parent.mkdir(parents=True, exist_ok=True)

        try:
            os.replace(str(cur_abs), str(dest_abs))
        except Exception as e:
            errors.append(f"item_id={item_id}: os.replace failed: {type(e).__name__}: {e}")
            continue

        applied.append(
            {
                "item_id": item_id,
                "action_type": action_type,
                "target_file_id": target_file_id,
                "from_abs": str(cur_abs),
                "to_abs": str(dest_abs),
            }
        )

    status = "APPLIED" if errors == [] else "PARTIAL"
    stop_state = STOP_RESOLVED if errors == [] else STOP_HALT_STRUCTURAL

    report = {
        "schema_version": "OperatorCorrectionApplyReport:1",
        "report_type": "CorrectionApply",
        "created_utc": _now_utc_iso(),
        "plan_id": plan_id,
        "plan_hash": plan_hash,
        "approval_record_id": str(approval_record.get("artifact_id") or ""),
        "status": status,
        "stop_state": stop_state,
        "blockers": [],
        "applied": applied,
        "skipped": skipped,
        "errors": errors,
    }

    report_id = _id_from_obj({k: v for k, v in report.items() if k != "created_utc"})
    report["report_id"] = report_id
    _persist_operator_report(
        evidence_store_root=evidence_store_root, report_obj=report, report_id=report_id
    )
    return report
PY
```

## Block 36, line 7452

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Block 37, line 7501

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
cat > src/aletheia_forensis/dupe_mislabel/validate.py <<'PY'
from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Any, Dict, Mapping, Optional

import json
import jsonschema


class SchemaVersionError(ValueError):
    """Raised when an artifact claims a schema_version not supported by this subsystem."""
    pass


class SchemaValidationError(ValueError):
    """Raised when an artifact fails JSON-schema validation."""
    pass


@dataclass(frozen=True)
class _LoadedSchema:
    schema_id: str
    schema: Dict[str, Any]
    source_path: Path


def _schemas_dir() -> Path:
    return Path(__file__).resolve().parent / "schemas"


@lru_cache(maxsize=1)
def _index_schemas() -> Dict[str, _LoadedSchema]:
    """
    Load all JSON schemas in dupe_mislabel/schemas and index them by:

      - $id  (preferred)
      - title (fallback)

    This prevents hardcoding filenames and supports multiple schema versions
    (e.g. CorrectionPlanSchema:1, CorrectionPlanSchema:2) automatically.
    """
    d = _schemas_dir()
    if not d.exists() or not d.is_dir():
        raise RuntimeError(f"schemas directory missing: {d}")

    idx: Dict[str, _LoadedSchema] = {}
    for p in sorted(d.glob("*.json"), key=lambda x: x.as_posix()):
        try:
            schema = json.loads(p.read_text("utf-8"))
        except Exception:
            continue
        if not isinstance(schema, dict):
            continue

        sid = schema.get("$id")
        title = schema.get("title")

        if isinstance(sid, str) and sid:
            idx[sid] = _LoadedSchema(schema_id=sid, schema=schema, source_path=p)
        if isinstance(title, str) and title and title not in idx:
            # Title-only fallback so older schemas without $id still work.
            idx[title] = _LoadedSchema(schema_id=title, schema=schema, source_path=p)

    if not idx:
        raise RuntimeError(f"no schemas discovered in: {d}")

    return idx


def _load_schema(schema_version: str) -> Dict[str, Any]:
    loaded = _index_schemas().get(schema_version)
    if loaded is None:
        raise SchemaVersionError(f"Unsupported schema_version: {schema_version}")
    return loaded.schema


def validate_artifact(obj: Mapping[str, Any]) -> None:
    """
    Validate a dupe_mislabel artifact against its declared schema_version.
    Raises SchemaVersionError or SchemaValidationError.
    """
    if not isinstance(obj, Mapping):
        raise TypeError("artifact must be a mapping")

    schema_version = obj.get("schema_version")
    if not isinstance(schema_version, str) or not schema_version:
        raise SchemaValidationError("artifact missing/invalid schema_version")

    schema = _load_schema(schema_version)

    try:
        # Note: schemas here declare draft-07; jsonschema handles this.
        jsonschema.validate(instance=dict(obj), schema=schema)
    except jsonschema.ValidationError as e:
        raise SchemaValidationError(str(e)) from e
    except jsonschema.SchemaError as e:
        # Indicates our schema file is invalid.
        raise SchemaValidationError(f"Invalid JSON schema for {schema_version}: {e}") from e


def validate_artifact_strict(obj: Mapping[str, Any]) -> None:
    # Kept for API stability; strict == validate_artifact in this subsystem.
    validate_artifact(obj)


__all__ = [
    "SchemaVersionError",
    "SchemaValidationError",
    "validate_artifact",
    "validate_artifact_strict",
]
PY
PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Block 38, line 8034

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
cat > src/aletheia_forensis/dupe_mislabel/schemas/correction_plan_v1.schema.json <<'JSON'
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "$id": "CorrectionPlanSchema:1",
  "title": "CorrectionPlanSchema:1",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "plan_id",
    "plan_hash",
    "policy_snapshot_id",
    "evidence_snapshot_ids",
    "toolchain_manifest_id",
    "created_timestamp_utc",
    "dry_run_only",
    "requires_subsystem5_approval",
    "reversibility_statement",
    "plan_items",
    "stop_state"
  ],
  "properties": {
    "schema_version": {
      "const": "CorrectionPlanSchema:1"
    },
    "plan_id": {
      "type": "string",
      "pattern": "^blake3:[0-9a-f]{64}$"
    },
    "plan_hash": {
      "type": "string",
      "pattern": "^blake3:[0-9a-f]{64}$"
    },
    "policy_snapshot_id": {
      "type": "string",
      "pattern": "^blake3:[0-9a-f]{64}$"
    },
    "evidence_snapshot_ids": {
      "type": "array",
      "items": {
        "type": "string",
        "pattern": "^blake3:[0-9a-f]{64}$"
      },
      "minItems": 1
    },
    "toolchain_manifest_id": {
      "type": "string",
      "pattern": "^blake3:[0-9a-f]{64}$"
    },
    "created_timestamp_utc": {
      "type": "string",
      "format": "date-time"
    },
    "dry_run_only": {
      "const": true
    },
    "requires_subsystem5_approval": {
      "const": true
    },
    "reversibility_statement": {
      "type": "string",
      "minLength": 1
    },
    "plan_items": {
      "type": "array",
      "minItems": 0,
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": [
          "item_id",
          "action_type",
          "target_file_id",
          "justification",
          "preconditions",
          "reversal_recipe",
          "collision_check"
        ],
        "properties": {
          "item_id": {
            "type": "string",
            "pattern": "^blake3:[0-9a-f]{64}$"
          },
          "action_type": {
            "type": "string",
            "enum": [
              "PROPOSE_RENAME",
              "PROPOSE_MOVE",
              "MARK_REDUNDANT",
              "GROUP_UNDER_CANONICAL"
            ]
          },
          "target_file_id": {
            "type": "string",
            "pattern": "^blake3:[0-9a-f]{64}$"
          },
          "proposed_path": {
            "type": "string"
          },
          "proposed_name": {
            "type": "string"
          },
          "justification": {
            "type": "object",
            "additionalProperties": false,
            "required": [
              "duplicate_object_ids",
              "mislabel_object_ids",
              "evidence_ids"
            ],
            "properties": {
              "duplicate_object_ids": {
                "type": "array",
                "items": {
                  "type": "string",
                  "pattern": "^blake3:[0-9a-f]{64}$"
                }
              },
              "mislabel_object_ids": {
                "type": "array",
                "items": {
                  "type": "string",
                  "pattern": "^blake3:[0-9a-f]{64}$"
                }
              },
              "evidence_ids": {
                "type": "array",
                "items": {
                  "type": "string",
                  "pattern": "^blake3:[0-9a-f]{64}$"
                }
              }
            }
          },
          "preconditions": {
            "type": "array",
            "items": {
              "type": "string"
            }
          },
          "reversal_recipe": {
            "type": "string",
            "minLength": 1
          },
          "collision_check": {
            "type": "object",
            "additionalProperties": false,
            "required": [
              "performed",
              "collision_detected",
              "details"
            ],
            "properties": {
              "performed": {
                "type": "boolean"
              },
              "collision_detected": {
                "type": "boolean"
              },
              "details": {
                "type": "string"
              }
            }
          }
        },
        "allOf": [
          {
            "if": {
              "properties": {
                "action_type": {
                  "const": "PROPOSE_RENAME"
                }
              },
              "required": [
                "action_type"
              ]
            },
            "then": {
              "required": [
                "proposed_name"
              ]
            }
          },
          {
            "if": {
              "properties": {
                "action_type": {
                  "const": "PROPOSE_MOVE"
                }
              },
              "required": [
                "action_type"
              ]
            },
            "then": {
              "required": [
                "proposed_path"
              ]
            }
          }
        ]
      }
    },
    "stop_state": {
      "type": "string",
      "enum": [
        "RESOLVED",
        "UNKNOWN",
        "UNKNOWN_PENDING",
        "BLOCKED_HUMAN",
        "CONFLICT",
        "HALT_CONFLICT",
        "HALT_STRUCTURAL"
      ]
    }
  }
}
JSON
PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Block 39, line 8274

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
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
)

from aletheia_forensis.storage.atomic import atomic_write_bytes
from aletheia_forensis.util.canonical_json import canonical_json_bytes

out_dir = REPO / "evidence_store" / "reports" / "safety_bundle" / "blake3"
out_dir.mkdir(parents=True, exist_ok=True)

def _write(kind: str, obj: dict) -> Path:
    aid = obj.get("artifact_id") or obj.get("plan_id") or obj.get("plan_hash")
    p = out_dir / f"{str(aid).replace(':','_')}.{kind}.json"
    atomic_write_bytes(p, canonical_json_bytes(obj) + b"\n")
    return p

sp = _write("safety_plan", bundle.safety_plan)
dr = _write("dry_run", bundle.dry_run_report)
ar = _write("approval_request", bundle.approval_request)

print("safety_plan_id:", bundle.safety_plan.get("plan_id"))
print("safety_plan_path:", sp)
print("dry_run_report_id:", bundle.dry_run_report.get("artifact_id"))
print("dry_run_report_path:", dr)
print("approval_request_id:", bundle.approval_request.get("artifact_id"))
print("approval_request_path:", ar)

print("DONE: plan + safety bundle persisted")
PY
```

## Block 40, line 8448

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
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
    raise SystemExit("persist_correction_plan_immutable missing evidence_store_root param (unexpected)")

# find the plan parameter name
plan_param = None
for candidate in ("plan", "obj", "artifact", "plan_dict", "plan_object", "correction_plan"):
    if candidate in params:
        plan_param = candidate
        break
if plan_param is None:
    raise SystemExit(f"Could not find plan parameter in signature params={sorted(params)}")

kwargs[plan_param] = plan

plan_path = fn(**kwargs)
print("plan_path:", plan_path)
print("────────────────────────────────────────────────────────")

# ---- build + persist safety bundle (same as before, but keep it minimal) ----
from aletheia_forensis.safety.from_correction_plan import build_safety_bundle_from_correction_plan
from aletheia_forensis.storage.atomic import atomic_write_bytes
from aletheia_forensis.util.canonical_json import canonical_json_bytes

bundle = build_safety_bundle_from_correction_plan(
    correction_plan=plan,
    evidence_snapshot_id=EVIDENCE_ID,
    policy_snapshot_id=POLICY_ID,
    toolchain_manifest_id=TOOLCHAIN_ID,
)

out_dir = REPO / "evidence_store" / "reports" / "safety_bundle" / "blake3"
out_dir.mkdir(parents=True, exist_ok=True)

def _write(kind: str, obj: dict) -> Path:
    aid = obj.get("artifact_id") or obj.get("plan_id") or obj.get("plan_hash")
    p = out_dir / f"{str(aid).replace(':','_')}.{kind}.json"
    atomic_write_bytes(p, canonical_json_bytes(obj) + b"\n")
    return p

sp = _write("safety_plan", bundle.safety_plan)
dr = _write("dry_run", bundle.dry_run_report)
ar = _write("approval_request", bundle.approval_request)

print("STEP: build Safety bundle from CorrectionPlan")
print("safety_plan_id:", bundle.safety_plan.get("plan_id"))
print("safety_plan_path:", sp)
print("dry_run_report_id:", bundle.dry_run_report.get("artifact_id"))
print("dry_run_report_path:", dr)
print("approval_request_id:", bundle.approval_request.get("artifact_id"))
print("approval_request_path:", ar)
print("DONE: plan + safety bundle persisted")
PY
```

## Block 41, line 8653

```py
rels = sorted(file_map.get(file_id, []))
return (media_root / rels[0]).resolve()
```

## Block 42, line 8665

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
cat > src/aletheia_forensis/runners/correction_apply.py <<'PY'
from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Mapping, Optional

import os

from aletheia_forensis.storage.atomic import atomic_write_bytes
from aletheia_forensis.storage.locks import file_lock
from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.ids.primitives import blake3_id

from aletheia_forensis.safety import validate as safety_validate


ACTION_PROPOSE_RENAME = "PROPOSE_RENAME"
ACTION_PROPOSE_MOVE = "PROPOSE_MOVE"

ALLOWED_APPLY_ACTIONS = {ACTION_PROPOSE_RENAME, ACTION_PROPOSE_MOVE}

STOP_RESOLVED = "RESOLVED"
STOP_BLOCKED_HUMAN = "BLOCKED_HUMAN"
STOP_HALT_STRUCTURAL = "HALT_STRUCTURAL"


def _now_utc_iso() -> str:
    return (
        datetime.now(timezone.utc)
        .replace(microsecond=0)
        .isoformat()
        .replace("+00:00", "Z")
    )


def _id_from_obj(obj: Dict[str, Any]) -> str:
    return blake3_id(canonical_json_bytes(obj))


def _validate_safety_approval_record(obj: Dict[str, Any]) -> None:
    fn = getattr(safety_validate, "validate_approval_record_strict", None)
    if callable(fn):
        fn(obj)
        return
    fn = getattr(safety_validate, "validate_safety_artifact", None)
    if callable(fn):
        fn(obj)
        return
    raise RuntimeError("No safety approval record validator available")


def _validate_safety_dry_run_report(obj: Dict[str, Any]) -> None:
    fn = getattr(safety_validate, "validate_dry_run_report_strict", None)
    if callable(fn):
        fn(obj)
        return
    fn = getattr(safety_validate, "validate_safety_artifact", None)
    if callable(fn):
        fn(obj)
        return
    raise RuntimeError("No safety dry-run report validator available")


def _id_to_filename(x: str) -> str:
    return x.replace(":", "_")


def _operator_reports_dir(evidence_store_root: Path) -> Path:
    return evidence_store_root / "operator_reports"


def _persist_operator_report(
    *,
    evidence_store_root: Path,
    report_obj: Dict[str, Any],
    report_id: str,
) -> Path:
    out_dir = _operator_reports_dir(evidence_store_root)
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"{_id_to_filename(report_id)}.json"
    data = canonical_json_bytes(report_obj) + b"\n"

    lock_path = out_path.with_suffix(out_path.suffix + ".lock")
    with file_lock(lock_path):
        if out_path.exists():
            existing = out_path.read_bytes()
            if existing != data:
                raise RuntimeError(
                    "IMMUTABILITY VIOLATION: operator report exists with different bytes"
                )
            return out_path
        atomic_write_bytes(out_path, data)
        return out_path


def _file_location_map(file_location_index: Mapping[str, Any]) -> Dict[str, List[str]]:
    entries = file_location_index.get("entries")
    if not isinstance(entries, list) or not entries:
        raise ValueError("file_location_index.entries missing/invalid")

    out: Dict[str, List[str]] = {}
    for e in entries:
        if not isinstance(e, dict):
            continue
        fid = e.get("file_id")
        rels = e.get("relative_paths")
        if isinstance(fid, str) and fid.startswith("blake3:") and isinstance(rels, list) and rels:
            out[fid] = [str(x) for x in rels if isinstance(x, str) and x]
    return out


def _resolve_current_abs(
    *,
    media_root: Path,
    file_id: str,
    file_map: Dict[str, List[str]],
    source_relative_path: Optional[str],
) -> Optional[Path]:
    """
    Resolve the specific instance to operate on.

    If source_relative_path is provided:
      - MUST match one of the known relative_paths for file_id in FileLocationIndex
      - This prevents arbitrary path injection and enables instance-level targeting.

    Otherwise:
      - Deterministic fallback: first relative path in sorted order for file_id.
    """
    rels = sorted(file_map.get(file_id, []))
    if not rels:
        return None

    if isinstance(source_relative_path, str) and source_relative_path:
        if source_relative_path not in rels:
            raise RuntimeError(
                "SOURCE_RELATIVE_PATH_NOT_IN_LOCATION_INDEX: "
                f"file_id={file_id} source_relative_path={source_relative_path}"
            )
        return (media_root / source_relative_path).resolve()

    return (media_root / rels[0]).resolve()


def _compute_destination(
    *,
    media_root: Path,
    current_abs: Path,
    action_type: str,
    proposed_path: Optional[str],
    proposed_name: Optional[str],
) -> Path:
    dest_dir = current_abs.parent
    dest_name = current_abs.name

    if action_type == ACTION_PROPOSE_MOVE:
        if not proposed_path:
            raise ValueError("PROPOSE_MOVE missing proposed_path")
        dest_dir = (media_root / proposed_path).resolve()

    if action_type == ACTION_PROPOSE_RENAME:
        if not proposed_name:
            raise ValueError("PROPOSE_RENAME missing proposed_name")
        dest_name = proposed_name

    # Allow combined (move+rename) if both are present
    if proposed_path:
        dest_dir = (media_root / proposed_path).resolve()
    if proposed_name:
        dest_name = proposed_name

    return (dest_dir / dest_name).resolve()


def apply_correction_plan_with_approval(
    *,
    correction_plan: Mapping[str, Any],
    dry_run_report: Mapping[str, Any],
    approval_record: Mapping[str, Any],
    file_location_index: Mapping[str, Any],
    media_root: Path,
    evidence_store_root: Path,
) -> Dict[str, Any]:
    """
    Applies rename/move actions from CorrectionPlan ONLY if safety approval allows it.

    Gating:
    - approval_record validates against SafetyApprovalRecordSchema:1
    - decision must be APPROVED
    - correction_plan.plan_id must be in approval_record.plan_ids
    - if dry_run_report exposes approval_request_id, it must equal approval_record.approval_request_id

    Execution:
    - Only PROPOSE_RENAME / PROPOSE_MOVE are executed
    - Collision checks are mandatory
    - Uses os.replace for atomic rename/move
    - Emits an immutable OperatorCorrectionApplyReport to evidence_store_root/operator_reports
    """
    _validate_safety_dry_run_report(dict(dry_run_report))
    _validate_safety_approval_record(dict(approval_record))

    plan_id = str(correction_plan.get("plan_id") or "")
    plan_hash = str(correction_plan.get("plan_hash") or "")
    if not plan_id.startswith("blake3:") or not plan_hash.startswith("blake3:"):
        raise ValueError("correction_plan missing plan_id/plan_hash")

    decision = approval_record.get("decision")
    if decision != "APPROVED":
        report = {
            "schema_version": "OperatorCorrectionApplyReport:1",
            "report_type": "CorrectionApply",
            "created_utc": _now_utc_iso(),
            "plan_id": plan_id,
            "plan_hash": plan_hash,
            "status": "BLOCKED",
            "stop_state": STOP_BLOCKED_HUMAN,
            "blockers": ["BLOCKER_NOT_APPROVED; decision!=APPROVED"],
            "applied": [],
            "skipped": [],
            "errors": [],
        }
        report_id = _id_from_obj({k: v for k, v in report.items() if k != "created_utc"})
        report["report_id"] = report_id
        _persist_operator_report(
            evidence_store_root=evidence_store_root, report_obj=report, report_id=report_id
        )
        return report

    plan_ids = approval_record.get("plan_ids")
    if not (isinstance(plan_ids, list) and plan_ids and all(isinstance(x, str) for x in plan_ids)):
        raise RuntimeError("APPROVAL STRUCTURE ERROR: approval_record.plan_ids missing/invalid")
    if plan_id not in plan_ids:
        raise RuntimeError(
            "APPROVAL BINDING MISMATCH: correction plan_id not present in approval_record.plan_ids"
        )

    # Optional but strong binding if dry_run_report includes approval_request_id
    dry_req = dry_run_report.get("approval_request_id")
    appr_req = approval_record.get("approval_request_id")
    if isinstance(dry_req, str) and dry_req:
        if not isinstance(appr_req, str) or not appr_req:
            raise RuntimeError("APPROVAL BINDING MISSING: approval_record.approval_request_id required")
        if appr_req != dry_req:
            raise RuntimeError(
                "APPROVAL BINDING MISMATCH: approval_request_id differs (dry_run_report vs approval_record)"
            )

    file_map = _file_location_map(file_location_index)

    applied: List[Dict[str, Any]] = []
    skipped: List[Dict[str, Any]] = []
    errors: List[str] = []

    for it in correction_plan.get("plan_items", []) or []:
        if not isinstance(it, dict):
            continue
        action_type = str(it.get("action_type") or "")
        target_file_id = str(it.get("target_file_id") or "")
        item_id = str(it.get("item_id") or "")

        if action_type not in ALLOWED_APPLY_ACTIONS:
            skipped.append(
                {
                    "item_id": item_id,
                    "action_type": action_type,
                    "target_file_id": target_file_id,
                    "reason": "non-executable action_type (dry-run only in this executor)",
                }
            )
            continue

        try:
            cur_abs = _resolve_current_abs(
                media_root=media_root,
                file_id=target_file_id,
                file_map=file_map,
                source_relative_path=it.get("source_relative_path"),
            )
        except Exception as e:
            errors.append(f"item_id={item_id}: resolve_current_abs_error: {type(e).__name__}: {e}")
            continue

        if cur_abs is None:
            skipped.append(
                {
                    "item_id": item_id,
                    "action_type": action_type,
                    "target_file_id": target_file_id,
                    "reason": "missing current path mapping in FileLocationIndex",
                }
            )
            continue

        try:
            dest_abs = _compute_destination(
                media_root=media_root,
                current_abs=cur_abs,
                action_type=action_type,
                proposed_path=it.get("proposed_path"),
                proposed_name=it.get("proposed_name"),
            )
        except Exception as e:
            errors.append(f"item_id={item_id}: destination_compute_error: {type(e).__name__}: {e}")
            continue

        if dest_abs.exists() and dest_abs != cur_abs:
            errors.append(f"item_id={item_id}: collision_detected: dest exists: {dest_abs}")
            continue

        dest_abs.parent.mkdir(parents=True, exist_ok=True)

        try:
            os.replace(str(cur_abs), str(dest_abs))
        except Exception as e:
            errors.append(f"item_id={item_id}: os.replace failed: {type(e).__name__}: {e}")
            continue

        applied.append(
            {
                "item_id": item_id,
                "action_type": action_type,
                "target_file_id": target_file_id,
                "from_abs": str(cur_abs),
                "to_abs": str(dest_abs),
            }
        )

    status = "APPLIED" if errors == [] else "PARTIAL"
    stop_state = STOP_RESOLVED if errors == [] else STOP_HALT_STRUCTURAL

    report = {
        "schema_version": "OperatorCorrectionApplyReport:1",
        "report_type": "CorrectionApply",
        "created_utc": _now_utc_iso(),
        "plan_id": plan_id,
        "plan_hash": plan_hash,
        "approval_record_id": str(approval_record.get("artifact_id") or ""),
        "status": status,
        "stop_state": stop_state,
        "blockers": [],
        "applied": applied,
        "skipped": skipped,
        "errors": errors,
    }

    report_id = _id_from_obj({k: v for k, v in report.items() if k != "created_utc"})
    report["report_id"] = report_id
    _persist_operator_report(
        evidence_store_root=evidence_store_root, report_obj=report, report_id=report_id
    )
    return report
PY
PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Block 43, line 9047

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path

from aletheia_forensis.safety.build import build_approval_record
from aletheia_forensis.safety.validate import validate_approval_record_strict
from aletheia_forensis.runners.correction_apply import apply_correction_plan_with_approval

REPO = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
EVIDENCE_STORE = REPO / "evidence_store"

MEDIA_ROOT = Path("/run/media/deck/20 TB/diagnosis_test")

PLAN_PATH = Path(
    "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/plans/correction_plans/blake3/"
    "blake3_1ccd270b755401b6b44fadc9b659762e9caa96cb1dd9845c8ec96f672c723e6c.json"
)
DRY_RUN_REPORT_PATH = Path(
    "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/safety_bundle/blake3/"
    "blake3_e3dd234a332b44da0525b9525e38a3f566cf9f07d26316fe1cbad7bd7a9c4b6c.dry_run.json"
)
APPROVAL_REQUEST_PATH = Path(
    "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/safety_bundle/blake3/"
    "blake3_21ccc42d9115e7bfc826dcc23387fd5d5a3205ad10b2c87c3bb6f9499a744495.approval_request.json"
)

FILE_LOCATION_INDEX_ID = "blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df"

def load_json(p: Path) -> dict:
    return json.loads(p.read_text("utf-8"))

plan = load_json(PLAN_PATH)
dry = load_json(DRY_RUN_REPORT_PATH)
req = load_json(APPROVAL_REQUEST_PATH)

plan_id = str(plan.get("plan_id") or "")
dry_id = str(dry.get("artifact_id") or "")
req_id = str(req.get("artifact_id") or "")

if not plan_id.startswith("blake3:"):
    raise SystemExit("plan missing/invalid plan_id")
if not dry_id.startswith("blake3:"):
    raise SystemExit("dry_run_report missing/invalid artifact_id")
if not req_id.startswith("blake3:"):
    raise SystemExit("approval_request missing/invalid artifact_id")

# Load FileLocationIndex object (executor requires it to resolve target instance)
shard = FILE_LOCATION_INDEX_ID.split(":", 1)[1][:2]
IDX_PATH = REPO / "evidence_store" / "location_index" / "blake3" / shard / f"{FILE_LOCATION_INDEX_ID}.json"
idx = load_json(IDX_PATH)

print("STEP: build APPROVED SafetyApprovalRecord (operator-simulated)")
approval = build_approval_record(
    approval_request=req,
    decision="APPROVED",
    decided_by="operator_local",
    decision_reason="DEV_TEST_APPROVAL",
)
validate_approval_record_strict(approval)

# Persist immutable approval record under evidence_store/operator_reports (same immutability rules as other operator artifacts)
out_dir = EVIDENCE_STORE / "operator_reports"
out_dir.mkdir(parents=True, exist_ok=True)
approval_id = str(approval.get("artifact_id") or "")
out_path = out_dir / f"{approval_id.replace(':','_')}.approval_record.json"
data = (json.dumps(approval, sort_keys=True, separators=(",", ":")) + "\n").encode("utf-8")
if out_path.exists():
    if out_path.read_bytes() != data:
        raise SystemExit("IMMUTABILITY VIOLATION: approval record exists with different bytes")
else:
    out_path.write_bytes(data)

print("approval_record_id:", approval_id)
print("approval_record_path:", out_path)
print("────────────────────────────────────────────────────────")

print("STEP: apply_correction_plan_with_approval")
report = apply_correction_plan_with_approval(
    correction_plan=plan,
    dry_run_report=dry,
    approval_record=approval,
    file_location_index=idx,
    media_root=MEDIA_ROOT,
    evidence_store_root=EVIDENCE_STORE,
)

print(json.dumps(report, indent=2))
PY
```

## Block 44, line 9226

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path

from aletheia_forensis.safety.build import build_approval_record
from aletheia_forensis.safety import validate as safety_validate
from aletheia_forensis.runners.correction_apply import apply_correction_plan_with_approval

REPO = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
EVIDENCE_STORE = REPO / "evidence_store"
MEDIA_ROOT = Path("/run/media/deck/20 TB/diagnosis_test")

PLAN_PATH = Path(
    "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/plans/correction_plans/blake3/"
    "blake3_1ccd270b755401b6b44fadc9b659762e9caa96cb1dd9845c8ec96f672c723e6c.json"
)
DRY_RUN_REPORT_PATH = Path(
    "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/safety_bundle/blake3/"
    "blake3_e3dd234a332b44da0525b9525e38a3f566cf9f07d26316fe1cbad7bd7a9c4b6c.dry_run.json"
)
APPROVAL_REQUEST_PATH = Path(
    "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/safety_bundle/blake3/"
    "blake3_21ccc42d9115e7bfc826dcc23387fd5d5a3205ad10b2c87c3bb6f9499a744495.approval_request.json"
)

FILE_LOCATION_INDEX_ID = "blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df"

def load_json(p: Path) -> dict:
    return json.loads(p.read_text("utf-8"))

def validate_approval_record(obj: dict) -> None:
    fn = getattr(safety_validate, "validate_approval_record_strict", None)
    if callable(fn):
        fn(obj)
        return
    fn = getattr(safety_validate, "validate_safety_artifact", None)
    if callable(fn):
        fn(obj)
        return
    raise RuntimeError("No safety approval record validator available")

plan = load_json(PLAN_PATH)
dry = load_json(DRY_RUN_REPORT_PATH)
req = load_json(APPROVAL_REQUEST_PATH)

plan_id = str(plan.get("plan_id") or "")
dry_id = str(dry.get("artifact_id") or "")
req_id = str(req.get("artifact_id") or "")

if not plan_id.startswith("blake3:"):
    raise SystemExit("plan missing/invalid plan_id")
if not dry_id.startswith("blake3:"):
    raise SystemExit("dry_run_report missing/invalid artifact_id")
if not req_id.startswith("blake3:"):
    raise SystemExit("approval_request missing/invalid artifact_id")

# Load FileLocationIndex object (executor requires it to resolve target instance)
shard = FILE_LOCATION_INDEX_ID.split(":", 1)[1][:2]
IDX_PATH = REPO / "evidence_store" / "location_index" / "blake3" / shard / f"{FILE_LOCATION_INDEX_ID}.json"
idx = load_json(IDX_PATH)

print("STEP: build APPROVED SafetyApprovalRecord (operator-simulated)")
approval = build_approval_record(
    approval_request=req,
    decision="APPROVED",
    decided_by="operator_local",
    decision_reason="DEV_TEST_APPROVAL",
)
validate_approval_record(dict(approval))

# Persist immutable approval record under evidence_store/operator_reports
out_dir = EVIDENCE_STORE / "operator_reports"
out_dir.mkdir(parents=True, exist_ok=True)
approval_id = str(approval.get("artifact_id") or "")
out_path = out_dir / f"{approval_id.replace(':','_')}.approval_record.json"
data = (json.dumps(approval, sort_keys=True, separators=(",", ":")) + "\n").encode("utf-8")

if out_path.exists():
    if out_path.read_bytes() != data:
        raise SystemExit("IMMUTABILITY VIOLATION: approval record exists with different bytes")
else:
    out_path.write_bytes(data)

print("approval_record_id:", approval_id)
print("approval_record_path:", out_path)
print("────────────────────────────────────────────────────────")

print("STEP: apply_correction_plan_with_approval")
report = apply_correction_plan_with_approval(
    correction_plan=plan,
    dry_run_report=dry,
    approval_record=approval,
    file_location_index=idx,
    media_root=MEDIA_ROOT,
    evidence_store_root=EVIDENCE_STORE,
)

print(json.dumps(report, indent=2))
PY
```

## Block 45, line 9410

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import inspect
import json
from pathlib import Path

from aletheia_forensis.safety import validate as safety_validate
from aletheia_forensis.safety import build as safety_build
from aletheia_forensis.runners.correction_apply import apply_correction_plan_with_approval

REPO = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
EVIDENCE_STORE = REPO / "evidence_store"
MEDIA_ROOT = Path("/run/media/deck/20 TB/diagnosis_test")

PLAN_PATH = Path(
    "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/plans/correction_plans/blake3/"
    "blake3_1ccd270b755401b6b44fadc9b659762e9caa96cb1dd9845c8ec96f672c723e6c.json"
)
DRY_RUN_REPORT_PATH = Path(
    "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/safety_bundle/blake3/"
    "blake3_e3dd234a332b44da0525b9525e38a3f566cf9f07d26316fe1cbad7bd7a9c4b6c.dry_run.json"
)
APPROVAL_REQUEST_PATH = Path(
    "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/safety_bundle/blake3/"
    "blake3_21ccc42d9115e7bfc826dcc23387fd5d5a3205ad10b2c87c3bb6f9499a744495.approval_request.json"
)

FILE_LOCATION_INDEX_ID = "blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df"

def load_json(p: Path) -> dict:
    return json.loads(p.read_text("utf-8"))

def validate_approval_record(obj: dict) -> None:
    fn = getattr(safety_validate, "validate_approval_record_strict", None)
    if callable(fn):
        fn(obj)
        return
    fn = getattr(safety_validate, "validate_safety_artifact", None)
    if callable(fn):
        fn(obj)
        return
    raise RuntimeError("No safety approval record validator available")

plan = load_json(PLAN_PATH)
dry = load_json(DRY_RUN_REPORT_PATH)
req = load_json(APPROVAL_REQUEST_PATH)

plan_id = str(plan.get("plan_id") or "")
dry_id = str(dry.get("artifact_id") or "")
req_id = str(req.get("artifact_id") or "")
if not plan_id.startswith("blake3:"):
    raise SystemExit("plan missing/invalid plan_id")
if not dry_id.startswith("blake3:"):
    raise SystemExit("dry_run_report missing/invalid artifact_id")
if not req_id.startswith("blake3:"):
    raise SystemExit("approval_request missing/invalid artifact_id")

# FileLocationIndex object
shard = FILE_LOCATION_INDEX_ID.split(":", 1)[1][:2]
IDX_PATH = REPO / "evidence_store" / "location_index" / "blake3" / shard / f"{FILE_LOCATION_INDEX_ID}.json"
idx = load_json(IDX_PATH)

print("STEP: build APPROVED SafetyApprovalRecord (operator-simulated)")
fn = safety_build.build_approval_record
sig = inspect.signature(fn)
print("build_approval_record signature:", sig)

params = set(sig.parameters.keys())
kwargs = {}

# Common bindings across safety schemas
if "approval_request" in params:
    kwargs["approval_request"] = req
elif "approval_request_id" in params:
    kwargs["approval_request_id"] = req_id
else:
    raise SystemExit("Unsupported build_approval_record signature: missing approval_request(_id)")

if "decision" in params:
    kwargs["decision"] = "APPROVED"
if "decided_by" in params:
    kwargs["decided_by"] = "operator_local"
if "decision_reason" in params:
    kwargs["decision_reason"] = "DEV_TEST_APPROVAL"

approval = fn(**kwargs)
validate_approval_record(dict(approval))

approval_id = str(approval.get("artifact_id") or "")
if not approval_id.startswith("blake3:"):
    raise SystemExit("approval record missing/invalid artifact_id")

# Persist (immutability check)
out_dir = EVIDENCE_STORE / "operator_reports"
out_dir.mkdir(parents=True, exist_ok=True)
out_path = out_dir / f"{approval_id.replace(':','_')}.approval_record.json"
data = (json.dumps(approval, sort_keys=True, separators=(",", ":")) + "\n").encode("utf-8")

if out_path.exists():
    if out_path.read_bytes() != data:
        raise SystemExit("IMMUTABILITY VIOLATION: approval record exists with different bytes")
else:
    out_path.write_bytes(data)

print("approval_record_id:", approval_id)
print("approval_record_path:", out_path)
print("────────────────────────────────────────────────────────")

print("STEP: apply_correction_plan_with_approval")
report = apply_correction_plan_with_approval(
    correction_plan=plan,
    dry_run_report=dry,
    approval_record=approval,
    file_location_index=idx,
    media_root=MEDIA_ROOT,
    evidence_store_root=EVIDENCE_STORE,
)

print(json.dumps(report, indent=2))
PY
```

## Block 46, line 9629

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path

from aletheia_forensis.safety import validate as safety_validate
from aletheia_forensis.safety import build as safety_build
from aletheia_forensis.runners.correction_apply import apply_correction_plan_with_approval

REPO = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
EVIDENCE_STORE = REPO / "evidence_store"
MEDIA_ROOT = Path("/run/media/deck/20 TB/diagnosis_test")

PLAN_PATH = Path(
    "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/plans/correction_plans/blake3/"
    "blake3_1ccd270b755401b6b44fadc9b659762e9caa96cb1dd9845c8ec96f672c723e6c.json"
)
DRY_RUN_REPORT_PATH = Path(
    "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/safety_bundle/blake3/"
    "blake3_e3dd234a332b44da0525b9525e38a3f566cf9f07d26316fe1cbad7bd7a9c4b6c.dry_run.json"
)
APPROVAL_REQUEST_PATH = Path(
    "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/safety_bundle/blake3/"
    "blake3_21ccc42d9115e7bfc826dcc23387fd5d5a3205ad10b2c87c3bb6f9499a744495.approval_request.json"
)

FILE_LOCATION_INDEX_ID = "blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df"

def load_json(p: Path) -> dict:
    return json.loads(p.read_text("utf-8"))

def validate_approval_record(obj: dict) -> None:
    fn = getattr(safety_validate, "validate_approval_record_strict", None)
    if callable(fn):
        fn(obj)
        return
    fn = getattr(safety_validate, "validate_safety_artifact", None)
    if callable(fn):
        fn(obj)
        return
    raise RuntimeError("No safety approval record validator available")

plan = load_json(PLAN_PATH)
dry = load_json(DRY_RUN_REPORT_PATH)
req = load_json(APPROVAL_REQUEST_PATH)

plan_id = str(plan.get("plan_id") or "")
if not plan_id.startswith("blake3:"):
    raise SystemExit("plan missing/invalid plan_id")

# Derive required ids
policy_snapshot_id = str(plan.get("policy_snapshot_id") or "")
evidence_ids = plan.get("evidence_snapshot_ids") or []
if not (isinstance(evidence_ids, list) and evidence_ids and isinstance(evidence_ids[0], str)):
    raise SystemExit("plan missing evidence_snapshot_ids")
evidence_snapshot_id = evidence_ids[0]

toolchain_manifest_id = str(plan.get("toolchain_manifest_id") or "")
if not toolchain_manifest_id.startswith("blake3:"):
    raise SystemExit("plan missing/invalid toolchain_manifest_id")

req_id = str(req.get("artifact_id") or "")
if not req_id.startswith("blake3:"):
    raise SystemExit("approval_request missing/invalid artifact_id")

# Load FileLocationIndex object (executor requires it to resolve a specific instance)
shard = FILE_LOCATION_INDEX_ID.split(":", 1)[1][:2]
IDX_PATH = REPO / "evidence_store" / "location_index" / "blake3" / shard / f"{FILE_LOCATION_INDEX_ID}.json"
idx = load_json(IDX_PATH)

print("STEP: build APPROVED SafetyApprovalRecord (operator-simulated)")
approval = safety_build.build_approval_record(
    evidence_snapshot_id=evidence_snapshot_id,
    policy_snapshot_id=policy_snapshot_id,
    approval_request_id=req_id,
    plan_ids=[plan_id],
    decision="APPROVED",
    human_identity="operator_local",
    stop_state="RESOLVED",
    toolchain_manifest_id=toolchain_manifest_id,
    notes="DEV_TEST_APPROVAL",
)
validate_approval_record(dict(approval))

approval_id = str(approval.get("artifact_id") or "")
if not approval_id.startswith("blake3:"):
    raise SystemExit("approval record missing/invalid artifact_id")

# Persist immutable approval record
out_dir = EVIDENCE_STORE / "operator_reports"
out_dir.mkdir(parents=True, exist_ok=True)
out_path = out_dir / f"{approval_id.replace(':','_')}.approval_record.json"
data = (json.dumps(approval, sort_keys=True, separators=(",", ":")) + "\n").encode("utf-8")
if out_path.exists():
    if out_path.read_bytes() != data:
        raise SystemExit("IMMUTABILITY VIOLATION: approval record exists with different bytes")
else:
    out_path.write_bytes(data)

print("approval_record_id:", approval_id)
print("approval_record_path:", out_path)
print("────────────────────────────────────────────────────────")

print("STEP: apply_correction_plan_with_approval")
report = apply_correction_plan_with_approval(
    correction_plan=plan,
    dry_run_report=dry,
    approval_record=approval,
    file_location_index=idx,
    media_root=MEDIA_ROOT,
    evidence_store_root=EVIDENCE_STORE,
)
print(json.dumps(report, indent=2))
PY
```

## Block 47, line 9855

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
cat > src/aletheia_forensis/runners/dupe_mislabel_snapshot.py <<'PY'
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


def _safe_component_from_file_id(file_id: str) -> str:
    """
    Some removable-media filesystems disallow ':' in path components.
    Use the hex portion of blake3:<hex> for stable, deterministic, portable directories.
    """
    if isinstance(file_id, str) and file_id.startswith("blake3:") and len(file_id.split(":", 1)[1]) >= 1:
        return file_id.split(":", 1)[1]
    # Fallback: replace path-hostile chars conservatively
    return "".join(ch if ch.isalnum() or ch in ("-", "_", ".") else "_" for ch in str(file_id))


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="python -m aletheia_forensis.runners.dupe_mislabel_snapshot")
    ap.add_argument("--repo-root", required=True)
    ap.add_argument("--policy-snapshot-id", required=True)
    ap.add_argument("--evidence-snapshot-id", required=True)
    ap.add_argument("--toolchain-manifest-id", required=True)

    # Optional but strongly recommended: enables instance-level redundancy when the same file_hash
    # appears at multiple paths within the same evidence snapshot.
    ap.add_argument("--file-location-index-id", required=False, default=None)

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

    plan_items: List[PlanItemInput] = []

    # ---------------------------------------------------------------------
    # Instance-level redundancy (FileLocationIndex): same file_id at multiple relative paths.
    # We emit:
    #   - MARK_REDUNDANT (informational, non-executed)
    #   - PROPOSE_MOVE (executable) with source_relative_path (instance targeting)
    #
    # NOTE: proposed_path uses a colon-free directory component for portability.
    # ---------------------------------------------------------------------
    if args.file_location_index_id:
        idx = _load_file_location_index(repo_root, args.file_location_index_id)
        entries = list(idx.get("entries") or [])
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
                multi.append((fid, sorted(rels)))

        multi.sort(key=lambda t: t[0])

        for fid, rels in multi:
            redundants = rels[1:]
            if not redundants:
                continue

            # Informational marker (file-level)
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

            # Executable: move each redundant instance to quarantine
            safe = _safe_component_from_file_id(fid)
            quarantine_dir = f"__aletheia_quarantine__/redundant/{safe}"

            for r in redundants:
                plan_items.append(
                    PlanItemInput(
                        action_type=ACTION_PROPOSE_MOVE,
                        target_file_id=fid,
                        duplicate_object_ids=[],
                        mislabel_object_ids=[],
                        evidence_ids=[args.evidence_snapshot_id],
                        preconditions=[
                            "EXECUTOR_REQUIRES_FILE_LOCATION_INDEX_ID",
                            "MOVE_IS_REVERSIBLE_BY_RESTORING_PREVIOUS_REL_PATH",
                        ],
                        proposed_path=quarantine_dir,
                        source_relative_path=r,
                    )
                )

    # ---------------------------------------------------------------------
    # Existing Tier-1/Tier-2: pairwise EvidenceObject comparisons.
    # ---------------------------------------------------------------------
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
            "instance-level redundants => PROPOSE_MOVE to __aletheia_quarantine__/redundant/<file_id_hex>/ "
            "with source_relative_path for safe instance targeting (portable: no ':' in path component)"
        ),
    )
    print(json.dumps(plan, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
PY
```

## Block 48, line 10228

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Block 49, line 10263

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json, subprocess
from pathlib import Path

REPO = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
PYEXE = REPO / ".venv" / "bin" / "python"

POLICY_ID = "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1"
EVIDENCE_ID = "blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec"
TOOLCHAIN_ID = "blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6"
FILE_LOCATION_INDEX_ID = "blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df"

MEDIA_ROOT = Path("/run/media/deck/20 TB/diagnosis_test")

def run(cmd: list[str]) -> str:
    p = subprocess.run(cmd, text=True, capture_output=True)
    if p.returncode != 0:
        print("STDOUT:\n", p.stdout)
        print("STDERR:\n", p.stderr)
        raise SystemExit(p.returncode)
    return p.stdout

print("STEP: build CorrectionPlan (snapshot runner)")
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
print("plan_id:", plan.get("plan_id"))
print("plan_items:", len(items), "MARK_REDUNDANT:", len(marks), "PROPOSE_MOVE:", len(moves))
print("────────────────────────────────────────────────────────")
if moves:
    for it in moves:
        print("PROPOSE_MOVE source_relative_path:", it.get("source_relative_path"))
        print("PROPOSE_MOVE proposed_path:", it.get("proposed_path"))
print("────────────────────────────────────────────────────────")

print("STEP: persist CorrectionPlan immutably (exact bytes)")
from aletheia_forensis.dupe_mislabel.persist import persist_correction_plan_immutable
plan_path = persist_correction_plan_immutable(
    evidence_store_root=REPO / "evidence_store",
    correction_plan=plan,
)
print("plan_path:", plan_path)

print("STEP: build Safety bundle from CorrectionPlan")
from aletheia_forensis.safety.from_correction_plan import build_safety_bundle_from_correction_plan
bundle = build_safety_bundle_from_correction_plan(
    correction_plan=plan,
    evidence_snapshot_id=EVIDENCE_ID,
    policy_snapshot_id=POLICY_ID,
    toolchain_manifest_id=TOOLCHAIN_ID,
)

safety_plan = bundle["safety_plan"]
dry_run = bundle["dry_run_report"]
approval_request = bundle["approval_request"]

print("safety_plan_id:", safety_plan.get("artifact_id"))
print("dry_run_report_id:", dry_run.get("artifact_id"))
print("approval_request_id:", approval_request.get("artifact_id"))

print("safety_plan_path:", bundle["safety_plan_path"])
print("dry_run_report_path:", bundle["dry_run_report_path"])
print("approval_request_path:", bundle["approval_request_path"])
print("DONE: plan + safety bundle persisted")
print("────────────────────────────────────────────────────────")

print("STEP: build APPROVED SafetyApprovalRecord (operator-simulated)")
from aletheia_forensis.safety.build import build_approval_record
approval = build_approval_record(
    evidence_snapshot_id=EVIDENCE_ID,
    policy_snapshot_id=POLICY_ID,
    approval_request_id=str(approval_request.get("artifact_id") or ""),
    plan_ids=[str(plan.get("plan_id") or "")],
    decision="APPROVED",
    human_identity="operator_local",
    stop_state="RESOLVED",
    toolchain_manifest_id=TOOLCHAIN_ID,
    notes="DEV_TEST_APPROVAL",
)

# Validate if validator exists (repo variants)
from aletheia_forensis.safety import validate as safety_validate
v = getattr(safety_validate, "validate_approval_record_strict", None) or getattr(safety_validate, "validate_safety_artifact", None)
if not callable(v):
    raise SystemExit("No approval record validator found in aletheia_forensis.safety.validate")
v(approval)

# Persist approval record (same pattern used by your previous script)
out_path = REPO / "evidence_store" / "operator_reports" / f"blake3_{approval['artifact_id']}.approval_record.json"
out_path.parent.mkdir(parents=True, exist_ok=True)
b = json.dumps(approval, indent=2, sort_keys=True).encode("utf-8")
if out_path.exists():
    if out_path.read_bytes() != b:
        raise SystemExit(f"approval_record path exists with different bytes: {out_path}")
else:
    out_path.write_bytes(b)

print("approval_record_id:", approval.get("artifact_id"))
print("approval_record_path:", out_path)
print("────────────────────────────────────────────────────────")

print("STEP: apply_correction_plan_with_approval")
from aletheia_forensis.runners.correction_apply import apply_correction_plan_with_approval
report = apply_correction_plan_with_approval(
    repo_root=REPO,
    media_root=MEDIA_ROOT,
    correction_plan=plan,
    approval_record=approval,
    file_location_index_id=FILE_LOCATION_INDEX_ID,
)
print(json.dumps(report, indent=2))
PY
```

## Block 50, line 10478

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json, subprocess
from pathlib import Path

REPO = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
PYEXE = REPO / ".venv" / "bin" / "python"

POLICY_ID = "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1"
EVIDENCE_ID = "blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec"
TOOLCHAIN_ID = "blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6"
FILE_LOCATION_INDEX_ID = "blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df"

def run(cmd: list[str]) -> str:
    p = subprocess.run(cmd, text=True, capture_output=True)
    if p.returncode != 0:
        print("STDOUT:\n", p.stdout)
        print("STDERR:\n", p.stderr)
        raise SystemExit(p.returncode)
    return p.stdout

print("STEP: build CorrectionPlan (snapshot runner)")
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
print("plan_id:", plan.get("plan_id"))
print("plan_items:", len(plan.get("plan_items") or []))
print("────────────────────────────────────────────────────────")

print("STEP: persist CorrectionPlan immutably (exact bytes)")
from aletheia_forensis.dupe_mislabel.persist import persist_correction_plan_immutable
plan_path = persist_correction_plan_immutable(
    evidence_store_root=REPO / "evidence_store",
    correction_plan=plan,
)
print("plan_path:", plan_path)
print("────────────────────────────────────────────────────────")

print("STEP: build Safety bundle from CorrectionPlan")
from aletheia_forensis.safety.from_correction_plan import build_safety_bundle_from_correction_plan
bundle = build_safety_bundle_from_correction_plan(
    correction_plan=plan,
    evidence_snapshot_id=EVIDENCE_ID,
    policy_snapshot_id=POLICY_ID,
    toolchain_manifest_id=TOOLCHAIN_ID,
)

# SafetyBundle is an object/dataclass (not subscriptable)
safety_plan = bundle.safety_plan
dry_run = bundle.dry_run_report
approval_request = bundle.approval_request

print("safety_plan_id:", safety_plan.get("artifact_id"))
print("dry_run_report_id:", dry_run.get("artifact_id"))
print("approval_request_id:", approval_request.get("artifact_id"))

# Persist the three bundle artifacts exactly (idempotent, strict bytes)
out_dir = REPO / "evidence_store" / "reports" / "safety_bundle" / "blake3"
out_dir.mkdir(parents=True, exist_ok=True)

def _write_exact(path: Path, obj: dict) -> None:
    b = json.dumps(obj, indent=2, sort_keys=True).encode("utf-8")
    if path.exists():
        if path.read_bytes() != b:
            raise SystemExit(f"exists with different bytes: {path}")
    else:
        path.write_bytes(b)

sp_id = str(safety_plan.get("artifact_id") or "")
dr_id = str(dry_run.get("artifact_id") or "")
ar_id = str(approval_request.get("artifact_id") or "")

sp_path = out_dir / f"blake3_{sp_id}.safety_plan.json"
dr_path = out_dir / f"blake3_{dr_id}.dry_run.json"
ar_path = out_dir / f"blake3_{ar_id}.approval_request.json"

_write_exact(sp_path, safety_plan)
_write_exact(dr_path, dry_run)
_write_exact(ar_path, approval_request)

print("safety_plan_path:", sp_path)
print("dry_run_report_path:", dr_path)
print("approval_request_path:", ar_path)
print("DONE: plan + safety bundle persisted")
PY
```

## Block 51, line 10665

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PLAN_ID="blake3:089b843d43ddd7e5b1af930bf0129fa3c797c7416f76ec2fcc4dcf05f353a0a7" && \
BAD_PATH="evidence_store/plans/correction_plans/blake3/blake3_089b843d43ddd7e5b1af930bf0129fa3c797c7416f76ec2fcc4dcf05f353a0a7.json" && \
QDIR="evidence_store/quarantine/immutability_violations" && \
mkdir -p "$QDIR" && \
if [ -f "$BAD_PATH" ]; then
  echo "FOUND bad persisted plan: $BAD_PATH"
  sha256sum "$BAD_PATH" | sed 's/^/sha256: /'
  mv -v "$BAD_PATH" "$QDIR/$(date -u +%Y%m%dT%H%M%SZ)_$(basename "$BAD_PATH")"
else
  echo "No file at $BAD_PATH (nothing to quarantine)"
fi
```

## Block 52, line 10707

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json, subprocess
from pathlib import Path

REPO = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
PYEXE = REPO / ".venv" / "bin" / "python"

POLICY_ID = "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1"
EVIDENCE_ID = "blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec"
TOOLCHAIN_ID = "blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6"
FILE_LOCATION_INDEX_ID = "blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df"

def run(cmd: list[str]) -> str:
    p = subprocess.run(cmd, text=True, capture_output=True)
    if p.returncode != 0:
        print("STDOUT:\n", p.stdout)
        print("STDERR:\n", p.stderr)
        raise SystemExit(p.returncode)
    return p.stdout

print("STEP: build CorrectionPlan (snapshot runner)")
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

print("plan_id:", plan.get("plan_id"))
print("schema_version:", plan.get("schema_version"))
print("plan_items:", len(items), "MARK_REDUNDANT:", len(marks), "PROPOSE_MOVE:", len(moves))
for it in moves:
    print("PROPOSE_MOVE source_relative_path:", it.get("source_relative_path"))
    print("PROPOSE_MOVE proposed_path:", it.get("proposed_path"))
print("────────────────────────────────────────────────────────")

print("STEP: persist CorrectionPlan immutably (canonical bytes)")
from aletheia_forensis.dupe_mislabel.persist import persist_correction_plan_immutable
plan_path = persist_correction_plan_immutable(
    evidence_store_root=REPO / "evidence_store",
    correction_plan=plan,
)
print("plan_path:", plan_path)
print("────────────────────────────────────────────────────────")

print("STEP: build + persist Safety bundle from CorrectionPlan")
from aletheia_forensis.safety.from_correction_plan import build_safety_bundle_from_correction_plan
from aletheia_forensis.safety.persist import persist_safety_bundle_immutable

bundle = build_safety_bundle_from_correction_plan(
    correction_plan=plan,
    evidence_snapshot_id=EVIDENCE_ID,
    policy_snapshot_id=POLICY_ID,
    toolchain_manifest_id=TOOLCHAIN_ID,
)

paths = persist_safety_bundle_immutable(
    evidence_store_root=REPO / "evidence_store",
    bundle=bundle,
)

print("safety_plan_id:", bundle.safety_plan.get("artifact_id"))
print("dry_run_report_id:", bundle.dry_run_report.get("artifact_id"))
print("approval_request_id:", bundle.approval_request.get("artifact_id"))
print("safety_plan_path:", paths.safety_plan_path)
print("dry_run_report_path:", paths.dry_run_report_path)
print("approval_request_path:", paths.approval_request_path)
print("DONE: plan + safety bundle persisted (canonical bytes)")
PY
```

## Block 53, line 10883

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
rg -n "safety_bundle|persist_.*bundle|persist_.*safety|persist_.*approval|persist_.*dry_run" src/aletheia_forensis/safety src/aletheia_forensis/runners src/aletheia_forensis/storage -S
```

## Block 54, line 10906

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from dataclasses import is_dataclass, asdict
from pathlib import Path
from typing import Any, Dict

from aletheia_forensis.safety.from_correction_plan import build_safety_bundle_from_correction_plan

REPO = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
EVIDENCE_STORE = REPO / "evidence_store"

PLAN_PATH = Path(
    "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/plans/correction_plans/blake3/"
    "blake3_089b843d43ddd7e5b1af930bf0129fa3c797c7416f76ec2fcc4dcf05f353a0a7.json"
)

POLICY_ID = "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1"
EVIDENCE_ID = "blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec"
TOOLCHAIN_ID = "blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6"

def load_json(p: Path) -> Dict[str, Any]:
    return json.loads(p.read_text("utf-8"))

def _canonical_bytes(obj: Any) -> bytes:
    # Stable bytes for immutability check (matches repo style: sorted keys, no whitespace)
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")

def _persist_immutable(*, root: Path, artifact_id: str, suffix: str, obj: Dict[str, Any]) -> Path:
    if not (isinstance(artifact_id, str) and artifact_id.startswith("blake3:")):
        raise ValueError(f"invalid artifact_id for {suffix}: {artifact_id!r}")

    outdir = root / "reports" / "safety_bundle" / "blake3"
    outdir.mkdir(parents=True, exist_ok=True)

    # Match existing on-disk convention you already have:
    # evidence_store/reports/safety_bundle/blake3/blake3_<hex>.<suffix>.json
    hex64 = artifact_id.split(":", 1)[1]
    outpath = outdir / f"blake3_{hex64}.{suffix}.json"

    b = _canonical_bytes(obj)
    if outpath.exists():
        existing = outpath.read_bytes()
        if existing != b:
            raise RuntimeError(f"IMMUTABILITY VIOLATION: {suffix} exists with different bytes: {outpath}")
        return outpath

    outpath.write_bytes(b)
    return outpath

plan = load_json(PLAN_PATH)

bundle = build_safety_bundle_from_correction_plan(
    correction_plan=plan,
    evidence_snapshot_id=EVIDENCE_ID,
    policy_snapshot_id=POLICY_ID,
    toolchain_manifest_id=TOOLCHAIN_ID,
)

print("SafetyBundle type:", type(bundle))
print("SafetyBundle attrs:", [a for a in dir(bundle) if not a.startswith('_')])

# Extract dict artifacts from the bundle (covers dataclass + plain-object styles)
if is_dataclass(bundle):
    bd = asdict(bundle)
else:
    bd = {k: getattr(bundle, k) for k in ("safety_plan","dry_run_report","approval_request") if hasattr(bundle, k)}

safety_plan = bd.get("safety_plan")
dry_run = bd.get("dry_run_report")
approval_request = bd.get("approval_request")

for name, obj in (("safety_plan", safety_plan), ("dry_run_report", dry_run), ("approval_request", approval_request)):
    if not isinstance(obj, dict):
        raise SystemExit(f"Bundle missing {name} dict; got {type(obj)}")

sp_id = str(safety_plan.get("artifact_id") or "")
dr_id = str(dry_run.get("artifact_id") or "")
ar_id = str(approval_request.get("artifact_id") or "")

print("artifact_ids:")
print(" - safety_plan:", sp_id)
print(" - dry_run_report:", dr_id)
print(" - approval_request:", ar_id)

sp_path = _persist_immutable(root=EVIDENCE_STORE, artifact_id=sp_id, suffix="safety_plan", obj=safety_plan)
dr_path = _persist_immutable(root=EVIDENCE_STORE, artifact_id=dr_id, suffix="dry_run", obj=dry_run)
ar_path = _persist_immutable(root=EVIDENCE_STORE, artifact_id=ar_id, suffix="approval_request", obj=approval_request)

print("PERSIST_OK")
print("safety_plan_path:", sp_path)
print("dry_run_report_path:", dr_path)
print("approval_request_path:", ar_path)
PY
```

## Block 55, line 11096

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict

from aletheia_forensis.safety.from_correction_plan import build_safety_bundle_from_correction_plan

REPO = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")

PLAN_PATH = Path(
    "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/plans/correction_plans/blake3/"
    "blake3_089b843d43ddd7e5b1af930bf0129fa3c797c7416f76ec2fcc4dcf05f353a0a7.json"
)

POLICY_ID = "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1"
EVIDENCE_ID = "blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec"
TOOLCHAIN_ID = "blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6"

def load_json(p: Path) -> Dict[str, Any]:
    return json.loads(p.read_text("utf-8"))

plan = load_json(PLAN_PATH)

bundle = build_safety_bundle_from_correction_plan(
    correction_plan=plan,
    evidence_snapshot_id=EVIDENCE_ID,
    policy_snapshot_id=POLICY_ID,
    toolchain_manifest_id=TOOLCHAIN_ID,
)

sp = bundle.safety_plan
dr = bundle.dry_run_report
ar = bundle.approval_request

print("safety_plan type:", type(sp))
print("safety_plan keys:", sorted(sp.keys()))
print("safety_plan id-like fields:")
for k in ("artifact_id","safety_plan_id","plan_id","id","approval_request_id","dry_run_report_id"):
    if k in sp:
        print(f" - {k}: {sp.get(k)!r}")

print("dry_run_report artifact_id:", dr.get("artifact_id"))
print("approval_request artifact_id:", ar.get("artifact_id"))

print("────────────────────────────────────────────────────────")
print("SAFETY_PLAN_JSON")
print(json.dumps(sp, indent=2, sort_keys=True))
PY
```

## Block 56, line 11240

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict

from aletheia_forensis.safety.from_correction_plan import build_safety_bundle_from_correction_plan

REPO = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
EVIDENCE_STORE = REPO / "evidence_store"

PLAN_PATH = Path(
    "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/plans/correction_plans/blake3/"
    "blake3_089b843d43ddd7e5b1af930bf0129fa3c797c7416f76ec2fcc4dcf05f353a0a7.json"
)

POLICY_ID = "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1"
EVIDENCE_ID = "blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec"
TOOLCHAIN_ID = "blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6"

def load_json(p: Path) -> Dict[str, Any]:
    return json.loads(p.read_text("utf-8"))

def canonical_bytes(obj: Any) -> bytes:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")

def persist_immutable(*, outdir: Path, blake3_id: str, suffix: str, obj: Dict[str, Any]) -> Path:
    if not (isinstance(blake3_id, str) and blake3_id.startswith("blake3:")):
        raise ValueError(f"invalid blake3 id for {suffix}: {blake3_id!r}")
    hex64 = blake3_id.split(":", 1)[1]
    outdir.mkdir(parents=True, exist_ok=True)
    outpath = outdir / f"blake3_{hex64}.{suffix}.json"

    b = canonical_bytes(obj)
    if outpath.exists():
        existing = outpath.read_bytes()
        if existing != b:
            raise RuntimeError(f"IMMUTABILITY VIOLATION: {suffix} exists with different bytes: {outpath}")
        return outpath

    outpath.write_bytes(b)
    return outpath

plan = load_json(PLAN_PATH)

bundle = build_safety_bundle_from_correction_plan(
    correction_plan=plan,
    evidence_snapshot_id=EVIDENCE_ID,
    policy_snapshot_id=POLICY_ID,
    toolchain_manifest_id=TOOLCHAIN_ID,
)

sp = bundle.safety_plan
dr = bundle.dry_run_report
ar = bundle.approval_request

# NOTE: SafetyPlan uses plan_id (not artifact_id).
sp_id = str(sp.get("plan_id") or "")
dr_id = str(dr.get("artifact_id") or "")
ar_id = str(ar.get("artifact_id") or "")

outdir = EVIDENCE_STORE / "reports" / "safety_bundle" / "blake3"

sp_path = persist_immutable(outdir=outdir, blake3_id=sp_id, suffix="safety_plan", obj=sp)
dr_path = persist_immutable(outdir=outdir, blake3_id=dr_id, suffix="dry_run", obj=dr)
ar_path = persist_immutable(outdir=outdir, blake3_id=ar_id, suffix="approval_request", obj=ar)

print("SAFETY_BUNDLE_PERSISTED")
print("safety_plan_id:", sp_id)
print("safety_plan_path:", sp_path)
print("dry_run_report_id:", dr_id)
print("dry_run_report_path:", dr_path)
print("approval_request_id:", ar_id)
print("approval_request_path:", ar_path)
PY
```

## Block 57, line 11405

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
import inspect
from pathlib import Path
from typing import Any, Dict

from aletheia_forensis.safety import build as safety_build
from aletheia_forensis.safety import validate as safety_validate
from aletheia_forensis.runners import correction_apply as ca

REPO = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
EVIDENCE_STORE = REPO / "evidence_store"
MEDIA_ROOT = Path("/run/media/deck/20 TB/diagnosis_test")

# Your persisted plan + approval_request (from the last successful bundle persist)
PLAN_PATH = Path(
    "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/plans/correction_plans/blake3/"
    "blake3_089b843d43ddd7e5b1af930bf0129fa3c797c7416f76ec2fcc4dcf05f353a0a7.json"
)
APPROVAL_REQUEST_PATH = Path(
    "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/safety_bundle/blake3/"
    "blake3_f79810a21f2e514e520f7c75f35e06768e2399d89b59177a13ebdee9a11196b1.approval_request.json"
)

# Critical for instance-targeting of PROPOSE_MOVE items
FILE_LOCATION_INDEX_ID = "blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df"

def load_json(p: Path) -> Dict[str, Any]:
    return json.loads(p.read_text("utf-8"))

def canonical_bytes(obj: Any) -> bytes:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")

def persist_operator_report_immutable(*, evidence_store_root: Path, artifact_id: str, suffix: str, obj: Dict[str, Any]) -> Path:
    outdir = evidence_store_root / "operator_reports"
    outdir.mkdir(parents=True, exist_ok=True)

    if not (isinstance(artifact_id, str) and artifact_id.startswith("blake3:")):
        raise ValueError(f"invalid artifact_id for {suffix}: {artifact_id!r}")

    hex64 = artifact_id.split(":", 1)[1]
    outpath = outdir / f"blake3_{hex64}.{suffix}.json"

    b = canonical_bytes(obj)
    if outpath.exists():
        existing = outpath.read_bytes()
        if existing != b:
            raise RuntimeError(f"IMMUTABILITY VIOLATION: {suffix} exists with different bytes: {outpath}")
        return outpath

    outpath.write_bytes(b)
    return outpath

def validate_approval_record(obj: Dict[str, Any]) -> None:
    fn = getattr(safety_validate, "validate_approval_record_strict", None)
    if callable(fn):
        fn(obj)
        return
    fn = getattr(safety_validate, "validate_safety_artifact", None)
    if callable(fn):
        fn(obj)
        return
    raise RuntimeError("No approval record validator found (expected validate_approval_record_strict or validate_safety_artifact)")

plan = load_json(PLAN_PATH)
req = load_json(APPROVAL_REQUEST_PATH)

plan_id = str(plan.get("plan_id") or "")
policy_snapshot_id = str(plan.get("policy_snapshot_id") or "")
evidence_ids = plan.get("evidence_snapshot_ids") or []
evidence_snapshot_id = str(evidence_ids[0]) if (isinstance(evidence_ids, list) and evidence_ids) else ""
toolchain_manifest_id = str(plan.get("toolchain_manifest_id") or "")
approval_request_id = str(req.get("artifact_id") or "")

for name, v in [
    ("plan_id", plan_id),
    ("policy_snapshot_id", policy_snapshot_id),
    ("evidence_snapshot_id", evidence_snapshot_id),
    ("toolchain_manifest_id", toolchain_manifest_id),
    ("approval_request_id", approval_request_id),
]:
    if not (isinstance(v, str) and v.startswith("blake3:")):
        raise SystemExit(f"missing/invalid {name}: {v!r}")

# Pre-flight: ensure destination base is creatable (this is where you previously failed)
quarantine_base = MEDIA_ROOT / "__aletheia_quarantine__" / "redundant"
quarantine_base.mkdir(parents=True, exist_ok=True)
print("PRECHECK_OK: quarantine_base:", quarantine_base)

print("STEP: build APPROVED ApprovalRecord (strict)")
build_sig = inspect.signature(safety_build.build_approval_record)
print("build_approval_record signature:", build_sig)

approval = safety_build.build_approval_record(
    evidence_snapshot_id=evidence_snapshot_id,
    policy_snapshot_id=policy_snapshot_id,
    approval_request_id=approval_request_id,
    plan_ids=[plan_id],
    decision="APPROVED",
    human_identity="operator_local",
    stop_state="RESOLVED",
    toolchain_manifest_id=toolchain_manifest_id,
    notes="DEV_TEST_APPROVAL",
)

validate_approval_record(approval)

approval_artifact_id = str(approval.get("artifact_id") or approval.get("approval_record_id") or "")
if not approval_artifact_id.startswith("blake3:"):
    raise SystemExit(f"approval record missing id field: keys={sorted(approval.keys())}")

approval_path = persist_operator_report_immutable(
    evidence_store_root=EVIDENCE_STORE,
    artifact_id=approval_artifact_id,
    suffix="approval_record",
    obj=approval,
)
print("approval_record_id:", approval_artifact_id)
print("approval_record_path:", approval_path)
print("────────────────────────────────────────────────────────")

print("STEP: apply_correction_plan_with_approval")
apply_fn = ca.apply_correction_plan_with_approval
apply_sig = inspect.signature(apply_fn)
print("apply_correction_plan_with_approval signature:", apply_sig)

params = set(apply_sig.parameters.keys())
kwargs: Dict[str, Any] = {}

# Required-ish common parameters
if "media_root" in params:
    kwargs["media_root"] = MEDIA_ROOT
if "evidence_store_root" in params:
    kwargs["evidence_store_root"] = EVIDENCE_STORE
if "correction_plan" in params:
    kwargs["correction_plan"] = plan
if "plan" in params:
    kwargs["plan"] = plan
if "approval_record" in params:
    kwargs["approval_record"] = approval
if "approval" in params:
    kwargs["approval"] = approval

# Ensure instance resolution is available if the runner supports it
if "file_location_index_id" in params:
    kwargs["file_location_index_id"] = FILE_LOCATION_INDEX_ID
if "repo_root" in params:
    kwargs["repo_root"] = REPO

missing = [k for k in ("media_root", "evidence_store_root") if k in params and k not in kwargs]
if missing:
    raise SystemExit(f"apply missing required args: {missing} (sig={apply_sig})")

report = apply_fn(**kwargs)

print("APPLY_REPORT")
print(json.dumps(report, indent=2, sort_keys=True))
PY
```

## Block 58, line 11660

```
apply_correction_plan_with_approval(
  *, correction_plan, dry_run_report, approval_record, file_location_index, media_root, evidence_store_root
)
```

## Block 59, line 11670

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict

from aletheia_forensis.runners.correction_apply import apply_correction_plan_with_approval

REPO = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
EVIDENCE_STORE = REPO / "evidence_store"
MEDIA_ROOT = Path("/run/media/deck/20 TB/diagnosis_test")

PLAN_PATH = Path(
    "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/plans/correction_plans/blake3/"
    "blake3_089b843d43ddd7e5b1af930bf0129fa3c797c7416f76ec2fcc4dcf05f353a0a7.json"
)

# From your persisted safety bundle:
DRY_RUN_REPORT_PATH = Path(
    "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/safety_bundle/blake3/"
    "blake3_f50a73e9ab2e3b7e562e4e0f1c81235f69e8df72b31bc158611849d47385fab9.dry_run.json"
)

# From your last run:
APPROVAL_RECORD_PATH = Path(
    "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/operator_reports/"
    "blake3_69119dd7e9fe616a983a8ffc2827006e33a06f589052122dcf35c7a8d6fc6c14.approval_record.json"
)

FILE_LOCATION_INDEX_ID = "blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df"
IDX_PATH = (
    REPO
    / "evidence_store"
    / "location_index"
    / "blake3"
    / FILE_LOCATION_INDEX_ID.split(":", 1)[1][:2]
    / f"{FILE_LOCATION_INDEX_ID}.json"
)

def load_json(p: Path) -> Dict[str, Any]:
    return json.loads(p.read_text("utf-8"))

correction_plan = load_json(PLAN_PATH)
dry_run_report = load_json(DRY_RUN_REPORT_PATH)
approval_record = load_json(APPROVAL_RECORD_PATH)
file_location_index = load_json(IDX_PATH)

print("PLAN_ID:", correction_plan.get("plan_id"))
print("DRY_RUN_ID:", dry_run_report.get("artifact_id"))
print("APPROVAL_ID:", approval_record.get("artifact_id") or approval_record.get("approval_record_id"))
print("FILE_LOCATION_INDEX_ID:", file_location_index.get("file_location_index_id") or FILE_LOCATION_INDEX_ID)
print("────────────────────────────────────────────────────────")

report = apply_correction_plan_with_approval(
    correction_plan=correction_plan,
    dry_run_report=dry_run_report,
    approval_record=approval_record,
    file_location_index=file_location_index,
    media_root=MEDIA_ROOT,
    evidence_store_root=EVIDENCE_STORE,
)

print("APPLY_REPORT")
print(json.dumps(report, indent=2, sort_keys=True))
PY
```

## Block 60, line 11864

```bash
cd "/run/media/deck/20 TB/diagnosis_test" && \
echo "SOURCE exists?" && \
test -f "10,000 BC_2008_PG-13/10,000 BC_2008_PG-13.mp4" && echo "YES (unexpected)" || echo "NO (expected)" && \
echo "DEST exists?" && \
test -f "__aletheia_quarantine__/redundant/66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619/10,000 BC_2008_PG-13.mp4" && echo "YES (expected)" || echo "NO (unexpected)" && \
echo "DEST listing:" && \
ls -lah "__aletheia_quarantine__/redundant/66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619"
```

## Block 61, line 11906

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.dev_diagnosis_test "/run/media/deck/20 TB/diagnosis_test"
```

## Block 62, line 11958

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.dev_diagnosis_test --help
```

## Block 63, line 11981

```bash
cd "/run/media/deck/20 TB" && \
mkdir -p "__aletheia_quarantine__" && \
if [ -d "diagnosis_test/__aletheia_quarantine__" ]; then
  echo "Moving quarantine out of library root..." && \
  # Move the whole quarantine tree to drive root (fail if destination already has content)
  mv -vn "diagnosis_test/__aletheia_quarantine__" "./__aletheia_quarantine__"
else
  echo "No quarantine folder under diagnosis_test (nothing to move)."
fi && \
echo "Drive-root quarantine contents:" && \
find "__aletheia_quarantine__" -maxdepth 3 -type f -print
```

## Block 64, line 11997

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.dev_diagnosis_test "/run/media/deck/20 TB/diagnosis_test"
```

## Block 65, line 12008

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
rg -n "__aletheia_quarantine__|quarantine" src/aletheia_forensis/runners/correction_apply.py src/aletheia_forensis -S && \
echo "────────────────────────────────────────" && \
sed -n '1,260p' src/aletheia_forensis/runners/correction_apply.py && \
echo "────────────────────────────────────────" && \
sed -n '260,520p' src/aletheia_forensis/runners/correction_apply.py
```

## Block 66, line 12416

```python
from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Mapping, Optional

import os

from aletheia_forensis.ids.primitives import blake3_id
from aletheia_forensis.safety import validate as safety_validate
from aletheia_forensis.storage.atomic import atomic_write_bytes
from aletheia_forensis.storage.locks import file_lock
from aletheia_forensis.util.canonical_json import canonical_json_bytes


ACTION_PROPOSE_RENAME = "PROPOSE_RENAME"
ACTION_PROPOSE_MOVE = "PROPOSE_MOVE"

ALLOWED_APPLY_ACTIONS = {ACTION_PROPOSE_RENAME, ACTION_PROPOSE_MOVE}

STOP_RESOLVED = "RESOLVED"
STOP_BLOCKED_HUMAN = "BLOCKED_HUMAN"
STOP_HALT_STRUCTURAL = "HALT_STRUCTURAL"

# Special relative root for quarantine targets (policy decision):
# "__aletheia_quarantine__" MUST live at the *drive root* (media_root.parent),
# not inside the library root (media_root).
QUARANTINE_PREFIX = "__aletheia_quarantine__"


def _now_utc_iso() -> str:
    return (
        datetime.now(timezone.utc)
        .replace(microsecond=0)
        .isoformat()
        .replace("+00:00", "Z")
    )


def _id_from_obj(obj: Dict[str, Any]) -> str:
    return blake3_id(canonical_json_bytes(obj))


def _validate_safety_approval_record(obj: Dict[str, Any]) -> None:
    fn = getattr(safety_validate, "validate_approval_record_strict", None)
    if callable(fn):
        fn(obj)
        return
    fn = getattr(safety_validate, "validate_safety_artifact", None)
    if callable(fn):
        fn(obj)
        return
    raise RuntimeError("No safety approval record validator available")


def _validate_safety_dry_run_report(obj: Dict[str, Any]) -> None:
    fn = getattr(safety_validate, "validate_dry_run_report_strict", None)
    if callable(fn):
        fn(obj)
        return
    fn = getattr(safety_validate, "validate_safety_artifact", None)
    if callable(fn):
        fn(obj)
        return
    raise RuntimeError("No safety dry-run report validator available")


def _id_to_filename(x: str) -> str:
    return x.replace(":", "_")


def _operator_reports_dir(evidence_store_root: Path) -> Path:
    return evidence_store_root / "operator_reports"


def _persist_operator_report(
    *,
    evidence_store_root: Path,
    report_obj: Dict[str, Any],
    report_id: str,
) -> Path:
    out_dir = _operator_reports_dir(evidence_store_root)
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"{_id_to_filename(report_id)}.json"
    data = canonical_json_bytes(report_obj) + b"\n"

    lock_path = out_path.with_suffix(out_path.suffix + ".lock")
    with file_lock(lock_path):
        if out_path.exists():
            existing = out_path.read_bytes()
            if existing != data:
                raise RuntimeError(
                    "IMMUTABILITY VIOLATION: operator report exists with different bytes"
                )
            return out_path
        atomic_write_bytes(out_path, data)
        return out_path


def _file_location_map(file_location_index: Mapping[str, Any]) -> Dict[str, List[str]]:
    entries = file_location_index.get("entries")
    if not isinstance(entries, list) or not entries:
        raise ValueError("file_location_index.entries missing/invalid")

    out: Dict[str, List[str]] = {}
    for e in entries:
        if not isinstance(e, dict):
            continue
        fid = e.get("file_id")
        rels = e.get("relative_paths")
        if isinstance(fid, str) and fid.startswith("blake3:") and isinstance(rels, list) and rels:
            out[fid] = [str(x) for x in rels if isinstance(x, str) and x]
    return out


def _resolve_current_abs(
    *,
    media_root: Path,
    file_id: str,
    file_map: Dict[str, List[str]],
    source_relative_path: Optional[str],
) -> Optional[Path]:
    """
    Resolve the specific instance to operate on.

    If source_relative_path is provided:
      - MUST match one of the known relative_paths for file_id in FileLocationIndex
      - This prevents arbitrary path injection and enables instance-level targeting.

    Otherwise:
      - Deterministic fallback: first relative path in sorted order for file_id.
    """
    rels = sorted(file_map.get(file_id, []))
    if not rels:
        return None

    if isinstance(source_relative_path, str) and source_relative_path:
        if source_relative_path not in rels:
            raise RuntimeError(
                "SOURCE_RELATIVE_PATH_NOT_IN_LOCATION_INDEX: "
                f"file_id={file_id} source_relative_path={source_relative_path}"
            )
        return (media_root / source_relative_path).resolve()

    return (media_root / rels[0]).resolve()


def _is_safe_relative_path(p: str) -> bool:
    # We only accept safe relative paths; no absolute paths, no parent traversal.
    if not isinstance(p, str) or not p:
        return False
    pp = Path(p)
    if pp.is_absolute():
        return False
    # Disallow any ".." segments (prevents escaping media_root / drive_root).
    if ".." in pp.parts:
        return False
    return True


def _quarantine_base_dir(*, media_root: Path) -> Path:
    # Drive root is the parent of the library root.
    return (media_root.parent / QUARANTINE_PREFIX).resolve()


def _compute_destination(
    *,
    media_root: Path,
    current_abs: Path,
    action_type: str,
    proposed_path: Optional[str],
    proposed_name: Optional[str],
) -> Path:
    dest_dir = current_abs.parent
    dest_name = current_abs.name

    if action_type == ACTION_PROPOSE_MOVE:
        if not proposed_path:
            raise ValueError("PROPOSE_MOVE missing proposed_path")
        if not _is_safe_relative_path(proposed_path):
            raise ValueError(f"PROPOSE_MOVE proposed_path not safe/relative: {proposed_path!r}")

        # Policy: quarantine paths are rooted at the *drive root*, not media_root.
        if proposed_path == QUARANTINE_PREFIX or proposed_path.startswith(QUARANTINE_PREFIX + os.sep):
            # Map "__aletheia_quarantine__/X" -> "<drive_root>/__aletheia_quarantine__/X"
            dest_dir = (media_root.parent / proposed_path).resolve()
        else:
            dest_dir = (media_root / proposed_path).resolve()

    if action_type == ACTION_PROPOSE_RENAME:
        if not proposed_name:
            raise ValueError("PROPOSE_RENAME missing proposed_name")
        dest_name = proposed_name

    # Allow combined (move+rename) if both are present
    if proposed_path:
        if not _is_safe_relative_path(proposed_path):
            raise ValueError(f"combined proposed_path not safe/relative: {proposed_path!r}")

        if proposed_path == QUARANTINE_PREFIX or proposed_path.startswith(QUARANTINE_PREFIX + os.sep):
            dest_dir = (media_root.parent / proposed_path).resolve()
        else:
            dest_dir = (media_root / proposed_path).resolve()

    if proposed_name:
        dest_name = proposed_name

    return (dest_dir / dest_name).resolve()


def apply_correction_plan_with_approval(
    *,
    correction_plan: Mapping[str, Any],
    dry_run_report: Mapping[str, Any],
    approval_record: Mapping[str, Any],
    file_location_index: Mapping[str, Any],
    media_root: Path,
    evidence_store_root: Path,
) -> Dict[str, Any]:
    """
    Applies rename/move actions from CorrectionPlan ONLY if safety approval allows it.

    Gating:
    - approval_record validates against SafetyApprovalRecordSchema:1
    - decision must be APPROVED
    - correction_plan.plan_id must be in approval_record.plan_ids
    - if dry_run_report exposes approval_request_id, it must equal approval_record.approval_request_id

    Execution:
    - Only PROPOSE_RENAME / PROPOSE_MOVE are executed
    - Collision checks are mandatory
    - Uses os.replace for atomic rename/move
    - Emits an immutable OperatorCorrectionApplyReport to evidence_store_root/operator_reports

    Quarantine policy:
    - Any proposed_path rooted at "__aletheia_quarantine__" is interpreted as living at drive root
      (media_root.parent / "__aletheia_quarantine__"), not inside media_root.
    """
    _validate_safety_dry_run_report(dict(dry_run_report))
    _validate_safety_approval_record(dict(approval_record))

    plan_id = str(correction_plan.get("plan_id") or "")
    plan_hash = str(correction_plan.get("plan_hash") or "")
    if not plan_id.startswith("blake3:") or not plan_hash.startswith("blake3:"):
        raise ValueError("correction_plan missing plan_id/plan_hash")

    decision = approval_record.get("decision")
    if decision != "APPROVED":
        report = {
            "schema_version": "OperatorCorrectionApplyReport:1",
            "report_type": "CorrectionApply",
            "created_utc": _now_utc_iso(),
            "plan_id": plan_id,
            "plan_hash": plan_hash,
            "status": "BLOCKED",
            "stop_state": STOP_BLOCKED_HUMAN,
            "blockers": ["BLOCKER_NOT_APPROVED; decision!=APPROVED"],
            "applied": [],
            "skipped": [],
            "errors": [],
        }
        report_id = _id_from_obj({k: v for k, v in report.items() if k != "created_utc"})
        report["report_id"] = report_id
        _persist_operator_report(
            evidence_store_root=evidence_store_root, report_obj=report, report_id=report_id
        )
        return report

    plan_ids = approval_record.get("plan_ids")
    if not (isinstance(plan_ids, list) and plan_ids and all(isinstance(x, str) for x in plan_ids)):
        raise RuntimeError("APPROVAL STRUCTURE ERROR: approval_record.plan_ids missing/invalid")
    if plan_id not in plan_ids:
        raise RuntimeError(
            "APPROVAL BINDING MISMATCH: correction plan_id not present in approval_record.plan_ids"
        )

    # Optional but strong binding if dry_run_report includes approval_request_id
    dry_req = dry_run_report.get("approval_request_id")
    appr_req = approval_record.get("approval_request_id")
    if isinstance(dry_req, str) and dry_req:
        if not isinstance(appr_req, str) or not appr_req:
            raise RuntimeError("APPROVAL BINDING MISSING: approval_record.approval_request_id required")
        if appr_req != dry_req:
            raise RuntimeError(
                "APPROVAL BINDING MISMATCH: approval_request_id differs (dry_run_report vs approval_record)"
            )

    file_map = _file_location_map(file_location_index)

    applied: List[Dict[str, Any]] = []
    skipped: List[Dict[str, Any]] = []
    errors: List[str] = []

    for it in correction_plan.get("plan_items", []) or []:
        if not isinstance(it, dict):
            continue
        action_type = str(it.get("action_type") or "")
        target_file_id = str(it.get("target_file_id") or "")
        item_id = str(it.get("item_id") or "")

        if action_type not in ALLOWED_APPLY_ACTIONS:
            skipped.append(
                {
                    "item_id": item_id,
                    "action_type": action_type,
                    "target_file_id": target_file_id,
                    "reason": "non-executable action_type (dry-run only in this executor)",
                }
            )
            continue

        try:
            cur_abs = _resolve_current_abs(
                media_root=media_root,
                file_id=target_file_id,
                file_map=file_map,
                source_relative_path=it.get("source_relative_path"),
            )
        except Exception as e:
            errors.append(f"item_id={item_id}: resolve_current_abs_error: {type(e).__name__}: {e}")
            continue

        if cur_abs is None:
            skipped.append(
                {
                    "item_id": item_id,
                    "action_type": action_type,
                    "target_file_id": target_file_id,
                    "reason": "missing current path mapping in FileLocationIndex",
                }
            )
            continue

        try:
            dest_abs = _compute_destination(
                media_root=media_root,
                current_abs=cur_abs,
                action_type=action_type,
                proposed_path=it.get("proposed_path"),
                proposed_name=it.get("proposed_name"),
            )
        except Exception as e:
            errors.append(f"item_id={item_id}: destination_compute_error: {type(e).__name__}: {e}")
            continue

        if dest_abs.exists() and dest_abs != cur_abs:
            errors.append(f"item_id={item_id}: collision_detected: dest exists: {dest_abs}")
            continue

        dest_abs.parent.mkdir(parents=True, exist_ok=True)

        try:
            os.replace(str(cur_abs), str(dest_abs))
        except Exception as e:
            errors.append(f"item_id={item_id}: os.replace failed: {type(e).__name__}: {e}")
            continue

        applied.append(
            {
                "item_id": item_id,
                "action_type": action_type,
                "target_file_id": target_file_id,
                "from_abs": str(cur_abs),
                "to_abs": str(dest_abs),
            }
        )

    status = "APPLIED" if errors == [] else "PARTIAL"
    stop_state = STOP_RESOLVED if errors == [] else STOP_HALT_STRUCTURAL

    report = {
        "schema_version": "OperatorCorrectionApplyReport:1",
        "report_type": "CorrectionApply",
        "created_utc": _now_utc_iso(),
        "plan_id": plan_id,
        "plan_hash": plan_hash,
        "approval_record_id": str(approval_record.get("artifact_id") or ""),
        "status": status,
        "stop_state": stop_state,
        "blockers": [],
        "applied": applied,
        "skipped": skipped,
        "errors": errors,
    }

    report_id = _id_from_obj({k: v for k, v in report.items() if k != "created_utc"})
    report["report_id"] = report_id
    _persist_operator_report(
        evidence_store_root=evidence_store_root, report_obj=report, report_id=report_id
    )
    return report
```

## Block 67, line 12812

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Block 68, line 12835

```bash
cd "/run/media/deck/20 TB/diagnosis_test" && \
# 0) Reset the prior run (move file back out of the *library-local* quarantine, if it exists)
if [ -f "__aletheia_quarantine__/redundant/66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619/10,000 BC_2008_PG-13.mp4" ]; then
  mkdir -p "10,000 BC_2008_PG-13"
  mv -v "__aletheia_quarantine__/redundant/66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619/10,000 BC_2008_PG-13.mp4" \
        "10,000 BC_2008_PG-13/10,000 BC_2008_PG-13.mp4"
fi && \
rm -rf "__aletheia_quarantine__" && \
echo "RESET_OK" && \
echo "────────────────────────────────────────────────────────" && \
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json, subprocess
from pathlib import Path
from typing import Any, Dict

from aletheia_forensis.safety.from_correction_plan import build_safety_bundle_from_correction_plan
from aletheia_forensis.safety import build as safety_build
from aletheia_forensis.runners.correction_apply import apply_correction_plan_with_approval

REPO = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
EVIDENCE_STORE = REPO / "evidence_store"
MEDIA_ROOT = Path("/run/media/deck/20 TB/diagnosis_test")

POLICY_ID = "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1"
EVIDENCE_ID = "blake3:c16c174b2b4a1286706cdfaf83a2a2dc145349858e5e0e015a0cd109a32571e9"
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

def load_json(p: Path) -> Dict[str, Any]:
    return json.loads(p.read_text("utf-8"))

# 1) Build CorrectionPlan via snapshot runner (must propose __aletheia_quarantine__/...)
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
plan_id = str(plan.get("plan_id") or "")
print("PLAN_ID:", plan_id)

moves = [it for it in (plan.get("plan_items") or []) if isinstance(it, dict) and it.get("action_type") == "PROPOSE_MOVE"]
if not moves:
    raise SystemExit("No PROPOSE_MOVE in plan; cannot test quarantine routing.")
print("PROPOSE_MOVE proposed_path:", moves[0].get("proposed_path"))

# 2) Build safety bundle objects (in-memory)
bundle = build_safety_bundle_from_correction_plan(
    correction_plan=plan,
    evidence_snapshot_id=EVIDENCE_ID,
    policy_snapshot_id=POLICY_ID,
    toolchain_manifest_id=TOOLCHAIN_ID,
)
dry_run = bundle.dry_run_report
approval_request = bundle.approval_request

# 3) Build an APPROVED approval record (operator-simulated)
approval_record = safety_build.build_approval_record(
    evidence_snapshot_id=EVIDENCE_ID,
    policy_snapshot_id=POLICY_ID,
    approval_request_id=str(approval_request.get("artifact_id") or ""),
    plan_ids=[plan_id],
    decision="APPROVED",
    human_identity="operator_local",
    stop_state="RESOLVED",
    toolchain_manifest_id=TOOLCHAIN_ID,
    notes="DEV_TEST_APPROVAL",
)

# 4) Load FileLocationIndex for instance targeting
idx_path = (
    REPO / "evidence_store" / "location_index" / "blake3" / FILE_LOCATION_INDEX_ID.split(":", 1)[1][:2] / f"{FILE_LOCATION_INDEX_ID}.json"
)
file_location_index = load_json(idx_path)

# 5) Apply
report = apply_correction_plan_with_approval(
    correction_plan=plan,
    dry_run_report=dry_run,
    approval_record=approval_record,
    file_location_index=file_location_index,
    media_root=MEDIA_ROOT,
    evidence_store_root=EVIDENCE_STORE,
)
print("APPLY_STATUS:", report.get("status"))
applied = report.get("applied") or []
if not applied:
    raise SystemExit(f"Nothing applied. report={report!r}")

to_abs = applied[0]["to_abs"]
print("TO_ABS:", to_abs)

# 6) Hard assertion: destination must be at drive root, not inside the library root
drive_root = str(MEDIA_ROOT.parent.resolve())
library_root = str(MEDIA_ROOT.resolve())
if not to_abs.startswith(drive_root + "/__aletheia_quarantine__/"):
    raise SystemExit(f"BAD: dest is not under drive root quarantine. to_abs={to_abs} drive_root={drive_root}")
if to_abs.startswith(library_root + "/__aletheia_quarantine__/"):
    raise SystemExit(f"BAD: dest is still under library root. to_abs={to_abs} library_root={library_root}")

print("QUARANTINE_ROUTING_OK")
PY
```

## Block 69, line 12959

```bash
ls -lah "/run/media/deck/20 TB/__aletheia_quarantine__/redundant/66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619"
```

## Block 70, line 13050

```bash
cd "/run/media/deck/20 TB/diagnosis_test" && \
echo "FIND any 10,000 BC_2008_PG-13 instance:" && \
find . -type f -name '10,000 BC_2008_PG-13*.mp4' -print && \
echo "────────────────────────────────────────" && \
echo "FIND any quarantine copies (drive root and library):" && \
find "/run/media/deck/20 TB" -type f -path "*/__aletheia_quarantine__/*" -name '10,000 BC_2008_PG-13*.mp4' -print 2>/dev/null && \
echo "────────────────────────────────────────" && \
echo "ENSURE source instance exists at the plan’s expected path:" && \
SRC="/run/media/deck/20 TB/diagnosis_test/10,000 BC_2008_PG-13/10,000 BC_2008_PG-13.mp4" && \
if [ -f "$SRC" ]; then
  echo "OK: source present: $SRC"
else
  echo "MISSING: $SRC"
  echo "Attempting to restore from the other 10,000 BC copy..."
  mkdir -p "/run/media/deck/20 TB/diagnosis_test/10,000 BC_2008_PG-13"
  cp -av "/run/media/deck/20 TB/diagnosis_test/10,000 BC (2008)/10,000 BC (2008).mp4" "$SRC"
fi && \
ls -lah "/run/media/deck/20 TB/diagnosis_test/10,000 BC_2008_PG-13"
```

## Block 71, line 13096

```bash
cd "/run/media/deck/20 TB" && \
FID="66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619" && \
NESTED="__aletheia_quarantine__/__aletheia_quarantine__/redundant/$FID" && \
TARGET="__aletheia_quarantine__/redundant/$FID" && \
echo "NESTED: $NESTED" && \
echo "TARGET: $TARGET" && \
mkdir -p "$TARGET" && \
if [ -d "$NESTED" ]; then
  echo "Flattening nested quarantine..." && \
  mv -vn "$NESTED"/* "$TARGET"/ 2>/dev/null || true && \
  rmdir "$NESTED" 2>/dev/null || true && \
  rmdir "__aletheia_quarantine__/__aletheia_quarantine__/redundant" 2>/dev/null || true && \
  rmdir "__aletheia_quarantine__/__aletheia_quarantine__" 2>/dev/null || true
else
  echo "No nested directory found (nothing to flatten)."
fi && \
echo "RESULT:" && \
ls -lah "$TARGET"
```

