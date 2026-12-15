# Evidence lookup, quality runner, persisted output and actual source

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9h. AI Operator _ Library Doctor_698a9243-9d74-8330-a70b-6dc0acc0fe6a.raw.json` (blob `0a1d25cff99349838c6a2ca64756be142de92d31`); Markdown blob `6beb6a213814abc321e09c54d6c933ac4f61d369`. Historical evidence only, not new authorization or runtime certification.

## Source user message `8ece06ee-65bf-4804-90a9-21771955b7f3`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.quality_snapshot \
  "/run/media/deck/20 TB/diagnosis_test" \
  --policy-snapshot-id "blake3:26b3e7bab060152aec0d0f1d33f61d4b14326d035cdb092d5d7b3773ba358e34"
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `b3abc8ad-4991-4985-944b-cd5b66d39977`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.quality_snapshot --help ; \
echo "exit_code=$?"
exit_code=0
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `387f6a17-98a3-4301-aaf8-6ceadc6510ca`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,240p' src/aletheia_forensis/runners/quality_snapshot.py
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
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `aa8b1fc0-5529-4e3f-a334-ac01b6ae5cf8`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path

from aletheia_forensis.runners.quality_snapshot import run_quality_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")

# Inputs (authoritative from chat 9h)
media_root = Path("/run/media/deck/20 TB/diagnosis_test")
policy_snapshot_id = "blake3:26b3e7bab060152aec0d0f1d33f61d4b14326d035cdb092d5d7b3773ba358e34"
evidence_snapshot_id = "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954"

policy_path = repo_root / "config/policies/snapshots/blake3" / f"blake3_{policy_snapshot_id.split(':',1)[1]}.json"
evidence_snapshot_path = repo_root / "evidence_store/snapshots/blake3" / f"blake3_{evidence_snapshot_id.split(':',1)[1]}.json"

policy = json.loads(policy_path.read_text(encoding="utf-8"))
snap = json.loads(evidence_snapshot_path.read_text(encoding="utf-8"))

# Be tolerant about the container field name for the evidence list
evidence_objects = (
    snap.get("evidence_objects")
    or snap.get("objects")
    or snap.get("items")
    or []
)

print(f"policy_path={policy_path}")
print(f"evidence_snapshot_path={evidence_snapshot_path}")
print(f"evidence_object_count={len(evidence_objects)}")

out_paths = run_quality_snapshot(
    root_evidence_dir=media_root,
    policy_snapshot=policy,
    evidence_objects=evidence_objects,
)

print(f"persisted_quality_objects={len(out_paths)}")
for p in out_paths:
    print(p)
PY
policy_path=/home/deck/ai-computer-diagnostician/aletheia-forensis/config/policies/snapshots/blake3/blake3_26b3e7bab060152aec0d0f1d33f61d4b14326d035cdb092d5d7b3773ba358e34.json
evidence_snapshot_path=/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/snapshots/blake3/blake3_3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954.json
evidence_object_count=0
persisted_quality_objects=0
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `c38621c0-d000-4842-a1c3-c4787ad38ad5`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path

p = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/snapshots/blake3/blake3_3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954.json")
snap = json.loads(p.read_text(encoding="utf-8"))

print("path=", p)
print("top_level_keys=", sorted(list(snap.keys())))

candidates = ["evidence_objects", "objects", "items", "evidence", "records", "entries", "snapshot", "payload", "data"]
for k in candidates:
    if k in snap:
        v = snap[k]
        t = type(v).__name__
        n = len(v) if hasattr(v, "__len__") else None
        print(f"{k}: type={t} len={n}")

# Also show whether any top-level values are lists (common pattern)
for k, v in snap.items():
    if isinstance(v, list):
        print(f"LIST_TOPLEVEL {k}: len={len(v)}")
PY
path= /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/snapshots/blake3/blake3_3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954.json
top_level_keys= ['created_utc', 'evidence_snapshot_id', 'extractors', 'files', 'policy_snapshot_id', 'schema_version', 'stop_state']
LIST_TOPLEVEL extractors: len=1
LIST_TOPLEVEL files: len=3
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `89c8d93d-2f07-45ca-ac56-b360ff77d450`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path

p = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/snapshots/blake3/blake3_3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954.json")
snap = json.loads(p.read_text(encoding="utf-8"))
files = snap["files"]

print(f"files_count={len(files)}")
for i, f in enumerate(files):
    if not isinstance(f, dict):
        print(f"[{i}] NON_DICT type={type(f).__name__}")
        continue
    keys = sorted(list(f.keys()))
    print(f"[{i}] keys={keys}")
    for k in ("evidence_object_id","object_id","file_hash","path","relpath","abs_path","extractor_binary_hash","extractor_config_hash","evidence_snapshot_id"):
        if k in f:
            print(f"    {k}={f[k]}")
PY
files_count=3
[0] keys=['byte_size', 'file_id']
[1] keys=['byte_size', 'file_id']
[2] keys=['byte_size', 'file_id']
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `76a8dcf4-80f3-469a-b468-75222e31c9e2`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
snap_path = repo_root / "evidence_store/snapshots/blake3/blake3_3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954.json"
snap = json.loads(snap_path.read_text(encoding="utf-8"))

file_ids = [f["file_id"] for f in snap["files"]]
print("file_ids=", file_ids)

objects_root = repo_root / "evidence_store/objects/blake3"

for fid in file_ids:
    # fid is expected to be like "blake3:<hex>"
    if not isinstance(fid, str) or ":" not in fid:
        print(f"UNEXPECTED file_id={fid!r}")
        continue
    algo, hexv = fid.split(":", 1)
    # objects are sharded; search by filename match to avoid assuming shard scheme
    matches = list(objects_root.rglob(f"{algo}:{hexv}.json"))
    print(f"{fid} matches={len(matches)}")
    for m in matches:
        print("  ", m)
PY
file_ids= ['blake3:0e93f49dfb7e26782375298744b11fc3f1c5b2d87341d90b590866de87981c59', 'blake3:6c2cb421dd80ea54c83e8a5a493f51ff06cb006e196cf243598711489506c34f', 'blake3:7edd53f70f1b5a2126496a02669cfc6df3f1822df47b8ee94bfbf13360a240f8']
blake3:0e93f49dfb7e26782375298744b11fc3f1c5b2d87341d90b590866de87981c59 matches=0
blake3:6c2cb421dd80ea54c83e8a5a493f51ff06cb006e196cf243598711489506c34f matches=0
blake3:7edd53f70f1b5a2126496a02669cfc6df3f1822df47b8ee94bfbf13360a240f8 matches=0
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `504dbc74-9863-4eff-b07f-b105548e84bb`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
rg -n "0e93f49dfb7e26782375298744b11fc3f1c5b2d87341d90b590866de87981c59" evidence_store
evidence_store/objects/blake3/bl/blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9.json
1:{"evidence_object_id":"blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9","evidence_snapshot_id":"blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954","extractor_binary_hash":"blake3:0000000000000000000000000000000000000000000000000000000000000000","extractor_config_hash":"blake3:48df847fbc405837cf99c7b77e87d45f6653ac6d56b993ca9ffcd7068c5e985c","file_hash":"blake3:0e93f49dfb7e26782375298744b11fc3f1c5b2d87341d90b590866de87981c59","file_size":2519904003,"object_type":"EvidenceObject","policy_snapshot_id":"blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1","schema_version":"1.0"}

evidence_store/objects/blake3/bl/blake3:b0e853f2d7c888fcaae8c4f4b8f21665420725e13ef95285e1d43b5adbaec719.json
1:{"evidence_object_id":"blake3:b0e853f2d7c888fcaae8c4f4b8f21665420725e13ef95285e1d43b5adbaec719","evidence_snapshot_id":"blake3:e566097dbeebf1cbe834e60990190e3a12db7d16ce4ae40df7e73864e1d2837b","extractor_binary_hash":"blake3:0000000000000000000000000000000000000000000000000000000000000000","extractor_config_hash":"blake3:e1ba5d8eefbed793eb17ff98bbf4307d16d8fa73acda8fb46fee5b1cee27b475","file_hash":"blake3:0e93f49dfb7e26782375298744b11fc3f1c5b2d87341d90b590866de87981c59","file_size":2519904003,"object_type":"EvidenceObject","policy_snapshot_id":"blake3:fc9f1301c02960bbe06ddbcc980c065ce616af41d7b07a158d9b9e51eb7d342d","schema_version":"1.0"}

evidence_store/objects/blake3/bl/blake3:fdb5a073bc5f03db1b54a53903f76d6bee507ea0a462879a3a88e5474ead616c.json
1:{"evidence_object_id":"blake3:fdb5a073bc5f03db1b54a53903f76d6bee507ea0a462879a3a88e5474ead616c","evidence_snapshot_id":"blake3:566ed231ddd57c356a50b3d367d03cb2a800d470655319df3f206824f2d439cc","extractor_binary_hash":"blake3:0000000000000000000000000000000000000000000000000000000000000000","extractor_config_hash":"blake3:e1ba5d8eefbed793eb17ff98bbf4307d16d8fa73acda8fb46fee5b1cee27b475","file_hash":"blake3:0e93f49dfb7e26782375298744b11fc3f1c5b2d87341d90b590866de87981c59","file_size":2519904003,"object_type":"EvidenceObject","policy_snapshot_id":"blake3:fc9f1301c02960bbe06ddbcc980c065ce616af41d7b07a158d9b9e51eb7d342d","schema_version":"1.0"}

evidence_store/snapshots/blake3/blake3_3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954.json
1:{"created_utc":"2026-02-03T03:01:09Z","evidence_snapshot_id":"blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954","extractors":[{"extractor_binary_hash":"blake3:0000000000000000000000000000000000000000000000000000000000000000","extractor_binary_hash_method":"manifest_v1","extractor_config_hash":"blake3:48df847fbc405837cf99c7b77e87d45f6653ac6d56b993ca9ffcd7068c5e985c","extractor_name":"dev_diagnosis_test_local_fs","schema_version":"ExtractorProvenanceSchema:1"}],"files":[{"byte_size":2519904003,"file_id":"blake3:0e93f49dfb7e26782375298744b11fc3f1c5b2d87341d90b590866de87981c59"},{"byte_size":9147906316,"file_id":"blake3:6c2cb421dd80ea54c83e8a5a493f51ff06cb006e196cf243598711489506c34f"},{"byte_size":1064880677,"file_id":"blake3:7edd53f70f1b5a2126496a02669cfc6df3f1822df47b8ee94bfbf13360a240f8"}],"policy_snapshot_id":"blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1","schema_version":"EvidenceSnapshotSchema:1","stop_state":"RESOLVED"}

evidence_store/objects/blake3/bl/blake3:5c43b1bb446c948f46a9116687e3ed228ebaed5a8f1697fd14cb7d3840f1129b.json
1:{"evidence_object_id":"blake3:5c43b1bb446c948f46a9116687e3ed228ebaed5a8f1697fd14cb7d3840f1129b","evidence_snapshot_id":"blake3:cb8bbfdacadfbe91e16fda15ee70b431009b52f05b4d3e0da95e30306c0c00a3","extractor_binary_hash":"blake3:0000000000000000000000000000000000000000000000000000000000000000","extractor_config_hash":"blake3:4dc72ec5aa1caa33a65636fcc3d5e821f54d54fe8fa462ae77e7a5769aaf98b6","file_hash":"blake3:0e93f49dfb7e26782375298744b11fc3f1c5b2d87341d90b590866de87981c59","file_size":2519904003,"object_type":"EvidenceObject","policy_snapshot_id":"blake3:600c8e6be45d788f449db881db8d46c5fd8bfe23965da71a9eafc60476662feb","schema_version":"1.0"}

evidence_store/snapshots/blake3/blake3_e566097dbeebf1cbe834e60990190e3a12db7d16ce4ae40df7e73864e1d2837b.json
1:{"created_utc":"2026-02-03T00:23:15Z","evidence_snapshot_id":"blake3:e566097dbeebf1cbe834e60990190e3a12db7d16ce4ae40df7e73864e1d2837b","extractors":[{"extractor_binary_hash":"blake3:0000000000000000000000000000000000000000000000000000000000000000","extractor_binary_hash_method":"manifest_v1","extractor_config_hash":"blake3:e1ba5d8eefbed793eb17ff98bbf4307d16d8fa73acda8fb46fee5b1cee27b475","extractor_name":"dev_movies_test_local_fs","schema_version":"ExtractorProvenanceSchema:1"}],"files":[{"byte_size":2519904003,"file_id":"blake3:0e93f49dfb7e26782375298744b11fc3f1c5b2d87341d90b590866de87981c59"},{"byte_size":1359887223,"file_id":"blake3:66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619"},{"byte_size":1359887223,"file_id":"blake3:66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619"},{"byte_size":9147906316,"file_id":"blake3:6c2cb421dd80ea54c83e8a5a493f51ff06cb006e196cf243598711489506c34f"}],"policy_snapshot_id":"blake3:fc9f1301c02960bbe06ddbcc980c065ce616af41d7b07a158d9b9e51eb7d342d","schema_version":"EvidenceSnapshotSchema:1","stop_state":"RESOLVED"}

evidence_store/snapshots/blake3/blake3_cb8bbfdacadfbe91e16fda15ee70b431009b52f05b4d3e0da95e30306c0c00a3.json
1:{"created_utc":"2026-02-03T01:44:43Z","evidence_snapshot_id":"blake3:cb8bbfdacadfbe91e16fda15ee70b431009b52f05b4d3e0da95e30306c0c00a3","extractors":[{"extractor_binary_hash":"blake3:0000000000000000000000000000000000000000000000000000000000000000","extractor_binary_hash_method":"manifest_v1","extractor_config_hash":"blake3:4dc72ec5aa1caa33a65636fcc3d5e821f54d54fe8fa462ae77e7a5769aaf98b6","extractor_name":"dev_movies_test_local_fs","schema_version":"ExtractorProvenanceSchema:1"}],"files":[{"byte_size":2519904003,"file_id":"blake3:0e93f49dfb7e26782375298744b11fc3f1c5b2d87341d90b590866de87981c59"},{"byte_size":1359887223,"file_id":"blake3:66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619"},{"byte_size":1359887223,"file_id":"blake3:66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619"},{"byte_size":9147906316,"file_id":"blake3:6c2cb421dd80ea54c83e8a5a493f51ff06cb006e196cf243598711489506c34f"}],"policy_snapshot_id":"blake3:600c8e6be45d788f449db881db8d46c5fd8bfe23965da71a9eafc60476662feb","schema_version":"EvidenceSnapshotSchema:1","stop_state":"RESOLVED"}

evidence_store/snapshots/blake3/blake3_566ed231ddd57c356a50b3d367d03cb2a800d470655319df3f206824f2d439cc.json
1:{"created_utc":"2026-02-03T02:02:27Z","evidence_snapshot_id":"blake3:566ed231ddd57c356a50b3d367d03cb2a800d470655319df3f206824f2d439cc","extractors":[{"extractor_binary_hash":"blake3:0000000000000000000000000000000000000000000000000000000000000000","extractor_binary_hash_method":"manifest_v1","extractor_config_hash":"blake3:e1ba5d8eefbed793eb17ff98bbf4307d16d8fa73acda8fb46fee5b1cee27b475","extractor_name":"dev_movies_test_local_fs","schema_version":"ExtractorProvenanceSchema:1"}],"files":[{"byte_size":2519904003,"file_id":"blake3:0e93f49dfb7e26782375298744b11fc3f1c5b2d87341d90b590866de87981c59"},{"byte_size":9147906316,"file_id":"blake3:6c2cb421dd80ea54c83e8a5a493f51ff06cb006e196cf243598711489506c34f"}],"policy_snapshot_id":"blake3:fc9f1301c02960bbe06ddbcc980c065ce616af41d7b07a158d9b9e51eb7d342d","schema_version":"EvidenceSnapshotSchema:1","stop_state":"RESOLVED"}
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `916c92b2-b959-4aa2-a8d2-35b78d42b4b2`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path

from aletheia_forensis.runners.quality_snapshot import run_quality_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")

media_root = Path("/run/media/deck/20 TB/diagnosis_test")
policy_snapshot_id = "blake3:26b3e7bab060152aec0d0f1d33f61d4b14326d035cdb092d5d7b3773ba358e34"
evidence_snapshot_id = "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954"

policy_path = repo_root / "config/policies/snapshots/blake3" / f"blake3_{policy_snapshot_id.split(':',1)[1]}.json"
snap_path = repo_root / "evidence_store/snapshots/blake3" / f"blake3_{evidence_snapshot_id.split(':',1)[1]}.json"

policy = json.loads(policy_path.read_text(encoding="utf-8"))
snap = json.loads(snap_path.read_text(encoding="utf-8"))

file_hashes = {f["file_id"] for f in snap["files"]}
objects_root = repo_root / "evidence_store/objects/blake3"

evidence_objects = []
matched_paths = []

for p in objects_root.rglob("*.json"):
    obj = json.loads(p.read_text(encoding="utf-8"))
    if not isinstance(obj, dict):
        continue
    if obj.get("object_type") != "EvidenceObject":
        continue
    if obj.get("evidence_snapshot_id") != evidence_snapshot_id:
        continue
    if obj.get("file_hash") not in file_hashes:
        continue
    evidence_objects.append(obj)
    matched_paths.append(str(p))

print(f"policy_path={policy_path}")
print(f"snap_path={snap_path}")
print(f"target_file_hashes={len(file_hashes)}")
print(f"matched_evidence_objects={len(evidence_objects)}")
for mp in matched_paths:
    print("  evidence_object_file:", mp)

out_paths = run_quality_snapshot(
    root_evidence_dir=media_root,
    policy_snapshot=policy,
    evidence_objects=evidence_objects,
)

print(f"persisted_quality_objects={len(out_paths)}")
for p in out_paths:
    print(p)
PY
policy_path=/home/deck/ai-computer-diagnostician/aletheia-forensis/config/policies/snapshots/blake3/blake3_26b3e7bab060152aec0d0f1d33f61d4b14326d035cdb092d5d7b3773ba358e34.json
snap_path=/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/snapshots/blake3/blake3_3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954.json
target_file_hashes=3
matched_evidence_objects=3
  evidence_object_file: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3/bl/blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811.json
  evidence_object_file: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3/bl/blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a.json
  evidence_object_file: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3/bl/blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9.json
Traceback (most recent call last):
  File "<stdin>", line 46, in <module>
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/quality_snapshot.py", line 88, in run_quality_snapshot
    p = persist_quality_object(root_evidence_dir=root_evidence_dir, quality_object=qo)
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/quality/persist.py", line 153, in persist_quality_object
    tmp_path.replace(target_path)
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^
  File "/usr/lib/python3.13/pathlib/_local.py", line 780, in replace
    os.replace(self, target)
    ~~~~~~~~~~^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: '/run/media/deck/20 TB/diagnosis_test/objects/blake3/tmpyq7papki' -> '/run/media/deck/20 TB/diagnosis_test/objects/blake3/blake3:197c622e49d2436ba1b08fffcaeec9ec9080534d2fa0e9282de2d15c6ea2d69b.json'
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `9f45ca8b-49df-4a84-b6da-b281e7860d95`

(1)(deck@steamdeck aletheia-forensis)$ mkdir -p "/run/media/deck/20 TB/diagnosis_test/objects/blake3" && \
ls -ld "/run/media/deck/20 TB/diagnosis_test/objects" "/run/media/deck/20 TB/diagnosis_test/objects/blake3"
drwxrwxrwx 1 deck deck 262144 Feb  9 19:14 '/run/media/deck/20 TB/diagnosis_test/objects'
drwxrwxrwx 1 deck deck 262144 Feb  9 19:14 '/run/media/deck/20 TB/diagnosis_test/objects/blake3'
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `6cbd9749-8db7-46ae-b98c-2cc5fedb0857`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path

from aletheia_forensis.runners.quality_snapshot import run_quality_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")

media_root = Path("/run/media/deck/20 TB/diagnosis_test")
policy_snapshot_id = "blake3:26b3e7bab060152aec0d0f1d33f61d4b14326d035cdb092d5d7b3773ba358e34"
evidence_snapshot_id = "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954"

policy_path = repo_root / "config/policies/snapshots/blake3" / f"blake3_{policy_snapshot_id.split(':',1)[1]}.json"
snap_path = repo_root / "evidence_store/snapshots/blake3" / f"blake3_{evidence_snapshot_id.split(':',1)[1]}.json"

policy = json.loads(policy_path.read_text(encoding="utf-8"))
snap = json.loads(snap_path.read_text(encoding="utf-8"))

file_hashes = {f["file_id"] for f in snap["files"]}
objects_root = repo_root / "evidence_store/objects/blake3"

evidence_objects = []
matched_paths = []

for p in objects_root.rglob("*.json"):
    obj = json.loads(p.read_text(encoding="utf-8"))
    if not isinstance(obj, dict):
        continue
    if obj.get("object_type") != "EvidenceObject":
        continue
    if obj.get("evidence_snapshot_id") != evidence_snapshot_id:
        continue
    if obj.get("file_hash") not in file_hashes:
        continue
    evidence_objects.append(obj)
    matched_paths.append(str(p))

print(f"policy_path={policy_path}")
print(f"snap_path={snap_path}")
print(f"target_file_hashes={len(file_hashes)}")
print(f"matched_evidence_objects={len(evidence_objects)}")
for mp in matched_paths:
    print("  evidence_object_file:", mp)

out_paths = run_quality_snapshot(
    root_evidence_dir=media_root,
    policy_snapshot=policy,
    evidence_objects=evidence_objects,
)

print(f"persisted_quality_objects={len(out_paths)}")
for p in out_paths:
    print(p)
PY
policy_path=/home/deck/ai-computer-diagnostician/aletheia-forensis/config/policies/snapshots/blake3/blake3_26b3e7bab060152aec0d0f1d33f61d4b14326d035cdb092d5d7b3773ba358e34.json
snap_path=/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/snapshots/blake3/blake3_3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954.json
target_file_hashes=3
matched_evidence_objects=3
  evidence_object_file: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3/bl/blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811.json
  evidence_object_file: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3/bl/blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a.json
  evidence_object_file: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3/bl/blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9.json
Traceback (most recent call last):
  File "<stdin>", line 46, in <module>
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/quality_snapshot.py", line 88, in run_quality_snapshot
    p = persist_quality_object(root_evidence_dir=root_evidence_dir, quality_object=qo)
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/quality/persist.py", line 153, in persist_quality_object
    tmp_path.replace(target_path)
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^
  File "/usr/lib/python3.13/pathlib/_local.py", line 780, in replace
    os.replace(self, target)
    ~~~~~~~~~~^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: '/run/media/deck/20 TB/diagnosis_test/objects/blake3/tmposu3grzq' -> '/run/media/deck/20 TB/diagnosis_test/objects/blake3/blake3:197c622e49d2436ba1b08fffcaeec9ec9080534d2fa0e9282de2d15c6ea2d69b.json'
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `34b6e532-a454-4b0f-bc42-ff60b72c4db3`

(1)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
nl -ba src/aletheia_forensis/quality/persist.py | sed -n '110,190p'
   110        - If target exists and bytes identical: idempotent success.
   111        - If target exists and bytes differ: collision -> HARD FAIL (structural).
   112      """
   113
   114      # Optional validator (structural-only). Determinism + collision rules still apply regardless.
   115      try:
   116          _optional_validate_quality_object(quality_object)
   117      except Exception as e:  # pragma: no cover
   118          raise QualityPersistenceSchemaError(str(e)) from e
   119
   120      # Determinism: recompute ID must match declared ID
   121      if not hasattr(quality_object, "quality_object_id"):
   122          raise QualityPersistenceSchemaError("QualityObject missing quality_object_id")
   123
   124      declared_id = getattr(quality_object, "quality_object_id")
   125      recomputed_id = _recompute_quality_object_id(quality_object)
   126      if recomputed_id != declared_id:
   127          raise QualityPersistenceDeterminismError(
   128              f"QualityObject ID mismatch: declared={declared_id} recomputed={recomputed_id}"
   129          )
   130
   131      objects_dir = root_evidence_dir / "objects" / "blake3"
   132      objects_dir.mkdir(parents=True, exist_ok=True)
   133
   134      target_path = objects_dir / f"{declared_id}.json"
   135      payload_bytes = _canonical_json_bytes(quality_object)
   136
   137      # Idempotency / collision handling
   138      if target_path.exists():
   139          existing = target_path.read_bytes()
   140          if existing == payload_bytes:
   141              return target_path
   142          raise QualityPersistenceCollisionError(
   143              f"Write-once collision with differing bytes: {target_path}"
   144          )
   145
   146      # Atomic write: temp -> fsync -> replace
   147      with tempfile.NamedTemporaryFile(dir=objects_dir, delete=False) as tf:
   148          tf.write(payload_bytes)
   149          tf.flush()
   150          os.fsync(tf.fileno())
   151          tmp_path = Path(tf.name)
   152
   153      tmp_path.replace(target_path)
   154      return target_path
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `f689358b-1211-44db-805d-6ffeb0889fb9`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,240p' src/aletheia_forensis/quality/persist.py
from __future__ import annotations

from dataclasses import asdict, is_dataclass
from pathlib import Path
import json
import os
import tempfile
from typing import Any


class QualityPersistenceError(RuntimeError):
    """Base error for quality persistence failures."""


class QualityPersistenceSchemaError(QualityPersistenceError):
    """Raised when a QualityObject fails schema/structural validation."""


class QualityPersistenceDeterminismError(QualityPersistenceError):
    """Raised when deterministic ID recomputation does not match the object ID."""


class QualityPersistenceCollisionError(QualityPersistenceError):
    """Raised when write-once storage encounters a differing-bytes collision."""


def _canonical_json_bytes(obj: Any) -> bytes:
    """
    Canonical JSON bytes for persistence.

    Preference order:
      1) obj.to_canonical_json() -> str
      2) obj.model_dump() (pydantic v2) / obj.dict() (pydantic v1)
      3) dataclasses.asdict(obj)
      4) obj.__dict__

    Canonicalization uses:
      - sort_keys=True
      - separators=(",", ":")
      - ensure_ascii=False
    """
    if hasattr(obj, "to_canonical_json"):
        s = obj.to_canonical_json()
        if not isinstance(s, str):
            raise QualityPersistenceSchemaError("to_canonical_json() must return str")
        return s.encode("utf-8")

    if hasattr(obj, "model_dump"):
        data = obj.model_dump()
    elif hasattr(obj, "dict"):
        data = obj.dict()
    elif is_dataclass(obj):
        data = asdict(obj)
    else:
        data = getattr(obj, "__dict__", None)
        if data is None:
            raise QualityPersistenceSchemaError("Cannot serialize object to JSON")

    s = json.dumps(data, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return s.encode("utf-8")


def _recompute_quality_object_id(obj: Any) -> str:
    """
    Deterministic ID recomputation.

    Preference order:
      1) QualityObject.compute_id(obj) if present
      2) obj.compute_id() instance method if present

    Hard-fails if recomputation is not supported.
    """
    cls = obj.__class__
    if hasattr(cls, "compute_id") and callable(getattr(cls, "compute_id")):
        return cls.compute_id(obj)
    if hasattr(obj, "compute_id") and callable(getattr(obj, "compute_id")):
        return obj.compute_id()
    raise QualityPersistenceDeterminismError(
        "QualityObject does not support deterministic ID recomputation (compute_id missing)"
    )


def _optional_validate_quality_object(quality_object: Any) -> None:
    """
    Optional validation hook.

    If your repository exports validate_quality_object, we call it.
    If not, persistence still proceeds and enforces determinism + write-once semantics.
    """
    try:
        import aletheia_forensis.quality.validate as v  # type: ignore

        fn = getattr(v, "validate_quality_object", None)
        if callable(fn):
            fn(quality_object)
    except (ModuleNotFoundError, ImportError):
        # Module missing OR import-level issues: validation is optional here.
        return


def persist_quality_object(*, root_evidence_dir: Path, quality_object: Any) -> Path:
    """
    Write-once / idempotent persistence for QualityObject artifacts.

    Storage:
      <root_evidence_dir>/objects/blake3/<quality_object_id>.json

    Rules:
      - If target does not exist: write atomically.
      - If target exists and bytes identical: idempotent success.
      - If target exists and bytes differ: collision -> HARD FAIL (structural).
    """

    # Optional validator (structural-only). Determinism + collision rules still apply regardless.
    try:
        _optional_validate_quality_object(quality_object)
    except Exception as e:  # pragma: no cover
        raise QualityPersistenceSchemaError(str(e)) from e

    # Determinism: recompute ID must match declared ID
    if not hasattr(quality_object, "quality_object_id"):
        raise QualityPersistenceSchemaError("QualityObject missing quality_object_id")

    declared_id = getattr(quality_object, "quality_object_id")
    recomputed_id = _recompute_quality_object_id(quality_object)
    if recomputed_id != declared_id:
        raise QualityPersistenceDeterminismError(
            f"QualityObject ID mismatch: declared={declared_id} recomputed={recomputed_id}"
        )

    objects_dir = root_evidence_dir / "objects" / "blake3"
    objects_dir.mkdir(parents=True, exist_ok=True)

    target_path = objects_dir / f"{declared_id}.json"
    payload_bytes = _canonical_json_bytes(quality_object)

    # Idempotency / collision handling
    if target_path.exists():
        existing = target_path.read_bytes()
        if existing == payload_bytes:
            return target_path
        raise QualityPersistenceCollisionError(
            f"Write-once collision with differing bytes: {target_path}"
        )

    # Atomic write: temp -> fsync -> replace
    with tempfile.NamedTemporaryFile(dir=objects_dir, delete=False) as tf:
        tf.write(payload_bytes)
        tf.flush()
        os.fsync(tf.fileno())
        tmp_path = Path(tf.name)

    tmp_path.replace(target_path)
    return target_path
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `cccd641c-68de-4c64-b0fe-3d0dc494fecc`

(deck@steamdeck aletheia-forensis)$ cat > /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/quality/persist.py <<'PY'
from __future__ import annotations

from dataclasses import asdict, is_dataclass
from pathlib import Path
import json
import os
import tempfile
from typing import Any


class QualityPersistenceError(RuntimeError):
    """Base error for quality persistence failures."""


class QualityPersistenceSchemaError(QualityPersistenceError):
    """Raised when a QualityObject fails schema/structural validation."""


class QualityPersistenceDeterminismError(QualityPersistenceError):
    """Raised when deterministic ID recomputation does not match the object ID."""


class QualityPersistenceCollisionError(QualityPersistenceError):
    """Raised when write-once storage encounters a differing-bytes collision."""


def _canonical_json_bytes(obj: Any) -> bytes:
    """
    Canonical JSON bytes for persistence.

    Preference order:
      1) obj.to_canonical_json() -> str
      2) obj.model_dump() (pydantic v2) / obj.dict() (pydantic v1)
      3) dataclasses.asdict(obj)
      4) obj.__dict__

    Canonicalization uses:
      - sort_keys=True
      - separators=(",", ":")
      - ensure_ascii=False
    """
    if hasattr(obj, "to_canonical_json"):
        s = obj.to_canonical_json()
        if not isinstance(s, str):
            raise QualityPersistenceSchemaError("to_canonical_json() must return str")
        return s.encode("utf-8")

    if hasattr(obj, "model_dump"):
        data = obj.model_dump()
    elif hasattr(obj, "dict"):
        data = obj.dict()
    elif is_dataclass(obj):
        data = asdict(obj)
    else:
        data = getattr(obj, "__dict__", None)
        if data is None:
            raise QualityPersistenceSchemaError("Cannot serialize object to JSON")

    s = json.dumps(data, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
PY      raiseassxception:ink()ame)e:path)ed before replace: {tmp_path}"positive during persistence")
(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m pytest -q tests/test_quality_persist.py

ERROR: file or directory not found: tests/test_quality_persist.py

(4)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `702a1e5b-34e4-4b2b-84f8-c585f4fa57b3`

data = asdict(obj)
    else:
        data = getattr(obj, "__dict__", None)
        if data is None:
            raise QualityPersistenceSchemaError("Cannot serialize object to JSON")

    s = json.dumps(data, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
PYTHONPATH=src ./.venv/bin/python -m pytest -q src/aletheia_forensis/tests/test_quality_persist.py")
....                                                                                                         [100%]
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `141ee448-8e70-42f9-ad77-b368c465c5dd`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
tail -n 80 src/aletheia_forensis/quality/persist.py
    Storage:
      <root_evidence_dir>/objects/blake3/<quality_object_id>.json

    Rules:
      - If target does not exist: write atomically.
      - If target exists and bytes identical: idempotent success.
      - If target exists and bytes differ: collision -> HARD FAIL (structural).
    """

    # Optional validator (structural-only). Determinism + collision rules still apply regardless.
    try:
        _optional_validate_quality_object(quality_object)
    except Exception as e:  # pragma: no cover
        raise QualityPersistenceSchemaError(str(e)) from e

    # Determinism: recompute ID must match declared ID
    if not hasattr(quality_object, "quality_object_id"):
        raise QualityPersistenceSchemaError("QualityObject missing quality_object_id")

    declared_id = getattr(quality_object, "quality_object_id")
    recomputed_id = _recompute_quality_object_id(quality_object)
    if recomputed_id != declared_id:
        raise QualityPersistenceDeterminismError(
            f"QualityObject ID mismatch: declared={declared_id} recomputed={recomputed_id}"
        )

    objects_dir = root_evidence_dir / "objects" / "blake3"
    objects_dir.mkdir(parents=True, exist_ok=True)

    target_path = objects_dir / f"{declared_id}.json"
    payload_bytes = _canonical_json_bytes(quality_object)

    # Idempotency / collision handling
    if target_path.exists():
        existing = target_path.read_bytes()
        if existing == payload_bytes:
            return target_path
        raise QualityPersistenceCollisionError(
            f"Write-once collision with differing bytes: {target_path}"
        )

    # Atomic write: mkstemp -> write -> fsync -> close -> replace
    fd: int | None = None
    tmp_name: str | None = None
    try:
        fd, tmp_name = tempfile.mkstemp(dir=objects_dir, prefix="tmpq_", suffix=".json")

        view = memoryview(payload_bytes)
        total = 0
        while total < len(view):
            n = os.write(fd, view[total:])
            if n <= 0:
                raise QualityPersistenceError("os.write() returned non-positive during persistence")
            total += n

        os.fsync(fd)
        os.close(fd)
        fd = None

        tmp_path = Path(tmp_name)
        if not tmp_path.exists():
            raise QualityPersistenceError(f"Atomic temp file vanished before replace: {tmp_path}")

        os.replace(tmp_path, target_path)
        return target_path
    except Exception:
        # Best-effort cleanup
        try:
            if fd is not None:
                os.close(fd)
        except Exception:
            pass
        try:
            if tmp_name is not None:
                p = Path(tmp_name)
                if p.exists():
                    p.unlink()
        except Exception:
            pass
        raise
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `113c9184-f777-410b-85de-966034b9dc75`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path

from aletheia_forensis.runners.quality_snapshot import run_quality_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")

media_root = Path("/run/media/deck/20 TB/diagnosis_test")
policy_snapshot_id = "blake3:26b3e7bab060152aec0d0f1d33f61d4b14326d035cdb092d5d7b3773ba358e34"
evidence_snapshot_id = "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954"

policy_path = repo_root / "config/policies/snapshots/blake3" / f"blake3_{policy_snapshot_id.split(':',1)[1]}.json"
snap_path = repo_root / "evidence_store/snapshots/blake3" / f"blake3_{evidence_snapshot_id.split(':',1)[1]}.json"

policy = json.loads(policy_path.read_text(encoding="utf-8"))
snap = json.loads(snap_path.read_text(encoding="utf-8"))

file_hashes = {f["file_id"] for f in snap["files"]}
objects_root = repo_root / "evidence_store/objects/blake3"

evidence_objects = []
matched_paths = []

for p in objects_root.rglob("*.json"):
    obj = json.loads(p.read_text(encoding="utf-8"))
    if not isinstance(obj, dict):
        continue
    if obj.get("object_type") != "EvidenceObject":
        continue
    if obj.get("evidence_snapshot_id") != evidence_snapshot_id:
        continue
    if obj.get("file_hash") not in file_hashes:
        continue
    evidence_objects.append(obj)
    matched_paths.append(str(p))

print(f"matched_evidence_objects={len(evidence_objects)}")
for mp in matched_paths:
    print("  evidence_object_file:", mp)

out_paths = run_quality_snapshot(
    root_evidence_dir=media_root,
    policy_snapshot=policy,
    evidence_objects=evidence_objects,
)

print(f"persisted_quality_objects={len(out_paths)}")
for p in out_paths:
    print(p)
PY
matched_evidence_objects=3
  evidence_object_file: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3/bl/blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811.json
  evidence_object_file: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3/bl/blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a.json
  evidence_object_file: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3/bl/blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9.json
Traceback (most recent call last):
  File "<stdin>", line 43, in <module>
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/quality_snapshot.py", line 88, in run_quality_snapshot
    p = persist_quality_object(root_evidence_dir=root_evidence_dir, quality_object=qo)
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/quality/persist.py", line 168, in persist_quality_object
    os.replace(tmp_path, target_path)
    ~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: '/run/media/deck/20 TB/diagnosis_test/objects/blake3/tmpq_kx6hp2_d.json' -> '/run/media/deck/20 TB/diagnosis_test/objects/blake3/blake3:197c622e49d2436ba1b08fffcaeec9ec9080534d2fa0e9282de2d15c6ea2d69b.json'
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `1dfb8d5d-81c1-4469-9bc0-8d25e07aa7b1`

(1)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path

from aletheia_forensis.runners.quality_snapshot import run_quality_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")

# Persist into local authoritative store (not the external media mount)
persist_root = repo_root / "evidence_store"

policy_snapshot_id = "blake3:26b3e7bab060152aec0d0f1d33f61d4b14326d035cdb092d5d7b3773ba358e34"
evidence_snapshot_id = "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954"

policy_path = repo_root / "config/policies/snapshots/blake3" / f"blake3_{policy_snapshot_id.split(':',1)[1]}.json"
snap_path = repo_root / "evidence_store/snapshots/blake3" / f"blake3_{evidence_snapshot_id.split(':',1)[1]}.json"

policy = json.loads(policy_path.read_text(encoding="utf-8"))
snap = json.loads(snap_path.read_text(encoding="utf-8"))

file_hashes = {f["file_id"] for f in snap["files"]}
objects_root = repo_root / "evidence_store/objects/blake3"

evidence_objects = []
for p in objects_root.rglob("*.json"):
    obj = json.loads(p.read_text(encoding="utf-8"))
    if not isinstance(obj, dict):
        continue
    if obj.get("object_type") != "EvidenceObject":
        continue
    if obj.get("evidence_snapshot_id") != evidence_snapshot_id:
        continue
    if obj.get("file_hash") not in file_hashes:
        continue
    evidence_objects.append(obj)

print(f"matched_evidence_objects={len(evidence_objects)}")

out_paths = run_quality_snapshot(
    root_evidence_dir=persist_root,
    policy_snapshot=policy,
    evidence_objects=evidence_objects,
)

print(f"persisted_quality_objects={len(out_paths)}")
for p in out_paths:
    print(p)
PY
matched_evidence_objects=3
persisted_quality_objects=3
/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3/blake3:197c622e49d2436ba1b08fffcaeec9ec9080534d2fa0e9282de2d15c6ea2d69b.json
/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3/blake3:c045efcd7972b0362671d0dd3a59becefdd3a0b9e9278511b56141ad144cfe1f.json
/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3/blake3:41a59bbdf43cd77f8a21fab1708f9852fd0811bf0f390a242eea119a774fa549.json
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `aabbd1ba-804c-4a5f-b901-e8101c88aaa1`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path

paths = [
    Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3/blake3:197c622e49d2436ba1b08fffcaeec9ec9080534d2fa0e9282de2d15c6ea2d69b.json"),
    Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3/blake3:c045efcd7972b0362671d0dd3a59becefdd3a0b9e9278511b56141ad144cfe1f.json"),
    Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3/blake3:41a59bbdf43cd77f8a21fab1708f9852fd0811bf0f390a242eea119a774fa549.json"),
]

def pick(d: dict, *keys: str):
    for k in keys:
        if k in d:
            return d[k]
    return None

for p in paths:
    d = json.loads(p.read_text(encoding="utf-8"))
    qid = pick(d, "quality_object_id", "id")
    evid = pick(d, "evidence_object_id")
    esid = pick(d, "evidence_snapshot_id")
    psid = pick(d, "policy_snapshot_id")
    pq = pick(d, "pq", "playback_quality")
    ec = pick(d, "ec", "evidence_completeness")
    penalties = pick(d, "penalties_applied", "ec_penalties_applied")
    signals = pick(d, "signals")

    print("----")
    print("path:", p)
    print("quality_object_id:", qid)
    print("evidence_object_id:", evid)
    print("evidence_snapshot_id:", esid)
    print("policy_snapshot_id:", psid)
    print("pq:", pq)
    print("ec:", ec)
    print("penalties_applied_type:", type(penalties).__name__)
    if isinstance(penalties, list):
        print("penalties_applied_len:", len(penalties))
    if signals is not None:
        print("signals_type:", type(signals).__name__)
PY
----
path: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3/blake3:197c622e49d2436ba1b08fffcaeec9ec9080534d2fa0e9282de2d15c6ea2d69b.json
quality_object_id: blake3:197c622e49d2436ba1b08fffcaeec9ec9080534d2fa0e9282de2d15c6ea2d69b
evidence_object_id: None
evidence_snapshot_id: blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954
policy_snapshot_id: blake3:26b3e7bab060152aec0d0f1d33f61d4b14326d035cdb092d5d7b3773ba358e34
pq: UNKNOWN
ec: 1.0
penalties_applied_type: NoneType
----
path: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3/blake3:c045efcd7972b0362671d0dd3a59becefdd3a0b9e9278511b56141ad144cfe1f.json
quality_object_id: blake3:c045efcd7972b0362671d0dd3a59becefdd3a0b9e9278511b56141ad144cfe1f
evidence_object_id: None
evidence_snapshot_id: blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954
policy_snapshot_id: blake3:26b3e7bab060152aec0d0f1d33f61d4b14326d035cdb092d5d7b3773ba358e34
pq: UNKNOWN
ec: 1.0
penalties_applied_type: NoneType
----
path: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3/blake3:41a59bbdf43cd77f8a21fab1708f9852fd0811bf0f390a242eea119a774fa549.json
quality_object_id: blake3:41a59bbdf43cd77f8a21fab1708f9852fd0811bf0f390a242eea119a774fa549
evidence_object_id: None
evidence_snapshot_id: blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954
policy_snapshot_id: blake3:26b3e7bab060152aec0d0f1d33f61d4b14326d035cdb092d5d7b3773ba358e34
pq: UNKNOWN
ec: 1.0
penalties_applied_type: NoneType
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `f43b51b9-f663-41d9-add5-98557a4ffc75`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,260p' src/aletheia_forensis/quality/build.py
from __future__ import annotations

from typing import Any, Dict, Optional, Tuple

from .enums import PQLevel, SafetyDisposition, ComparisonOutcome
from .object import QualityObject
from .pq import derive_pq
from .ec import compute_ec
from .schema import QUALITY_SCHEMA_VERSION


def build_quality_object(
    *,
    evidence_object: Any,
    evidence_object_id: str,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    policy_snapshot: Any,
    prior_pq: Optional[PQLevel] = None,
    comparison_outcome: Optional[ComparisonOutcome] = None,
    determinism_envelope: Dict[str, Any],
) -> QualityObject:
    """
    Minimal builder for a single file's quality assessment.

    This builder does NOT infer IDs from descriptive data or guessed attributes.
    evidence_object_id must be supplied explicitly.
    """
    pq_res = derive_pq(
        evidence_object=evidence_object,
        policy_snapshot=policy_snapshot,
        prior_pq=prior_pq,
    )
    ec_res = compute_ec(
        evidence_object=evidence_object,
        policy_snapshot=policy_snapshot,
    )

    if pq_res.pq == PQLevel.UNKNOWN:
        safety = SafetyDisposition.REQUIRES_ESCALATION
    else:
        safety = SafetyDisposition.SAFE_FOR_ACTION

    return QualityObject(
        schema_version=QUALITY_SCHEMA_VERSION,
        evidence_ids=(evidence_object_id,),
        evidence_snapshot_id=evidence_snapshot_id,
        policy_snapshot_id=policy_snapshot_id,
        pq=pq_res.pq,
        ec=ec_res.ec,
        comparison_outcome=comparison_outcome,
        safety_disposition=safety,
        determinism_envelope=determinism_envelope,
    )
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `21a82f5e-f2aa-4e9e-8e55-b68ca0bf17bc`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,260p' src/aletheia_forensis/quality/object.py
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
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `769fc286-fdad-4b01-8ad5-2e6050f2d275`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path

paths = [
    Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3/blake3:197c622e49d2436ba1b08fffcaeec9ec9080534d2fa0e9282de2d15c6ea2d69b.json"),
    Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3/blake3:c045efcd7972b0362671d0dd3a59becefdd3a0b9e9278511b56141ad144cfe1f.json"),
    Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3/blake3:41a59bbdf43cd77f8a21fab1708f9852fd0811bf0f390a242eea119a774fa549.json"),
]

for p in paths:
    d = json.loads(p.read_text(encoding="utf-8"))
    print("----")
    print("quality_object_id:", d.get("quality_object_id"))
    print("schema_version:", d.get("schema_version"))
    print("evidence_ids:", d.get("evidence_ids"))
    print("evidence_snapshot_id:", d.get("evidence_snapshot_id"))
    print("policy_snapshot_id:", d.get("policy_snapshot_id"))
    print("pq:", d.get("pq"))
    print("ec:", d.get("ec"))
    print("safety_disposition:", d.get("safety_disposition"))
PY
----
quality_object_id: blake3:197c622e49d2436ba1b08fffcaeec9ec9080534d2fa0e9282de2d15c6ea2d69b
schema_version: QualityObjectSchema:1
evidence_ids: ['blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811']
evidence_snapshot_id: blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954
policy_snapshot_id: blake3:26b3e7bab060152aec0d0f1d33f61d4b14326d035cdb092d5d7b3773ba358e34
pq: UNKNOWN
ec: 1.0
safety_disposition: REQUIRES_ESCALATION
----
quality_object_id: blake3:c045efcd7972b0362671d0dd3a59becefdd3a0b9e9278511b56141ad144cfe1f
schema_version: QualityObjectSchema:1
evidence_ids: ['blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a']
evidence_snapshot_id: blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954
policy_snapshot_id: blake3:26b3e7bab060152aec0d0f1d33f61d4b14326d035cdb092d5d7b3773ba358e34
pq: UNKNOWN
ec: 1.0
safety_disposition: REQUIRES_ESCALATION
----
quality_object_id: blake3:41a59bbdf43cd77f8a21fab1708f9852fd0811bf0f390a242eea119a774fa549
schema_version: QualityObjectSchema:1
evidence_ids: ['blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9']
evidence_snapshot_id: blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954
policy_snapshot_id: blake3:26b3e7bab060152aec0d0f1d33f61d4b14326d035cdb092d5d7b3773ba358e34
pq: UNKNOWN
ec: 1.0
safety_disposition: REQUIRES_ESCALATION
(deck@steamdeck aletheia-forensis)$ 
