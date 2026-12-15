# Conversation 9h — AI Operator / Library Doctor

Source: `TrueTrace/9h. AI Operator _ Library Doctor_698a9243-9d74-8330-a70b-6dc0acc0fe6a.md`
Source blob: `6beb6a213814abc321e09c54d6c933ac4f61d369`

Historical evidence, not current implementation authority. Line references are 1-based.

## Payload 1 — Assistant, lines 966–971

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.quality_snapshot \
  "/run/media/deck/20 TB/diagnosis_test" \
  --policy-snapshot-id "blake3:26b3e7bab060152aec0d0f1d33f61d4b14326d035cdb092d5d7b3773ba358e34"
```

## Payload 2 — Assistant, lines 993–997

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.quality_snapshot --help ; \
echo "exit_code=$?"
```

## Payload 3 — Assistant, lines 1017–1020

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,240p' src/aletheia_forensis/runners/quality_snapshot.py
```

## Payload 4 — Assistant, lines 1134–1179

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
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
```

## Payload 5 — Assistant, lines 1243–1270

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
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
```

## Payload 6 — Assistant, lines 1318–1341

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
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
```

## Payload 7 — Assistant, lines 1385–1414

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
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
```

## Payload 8 — Assistant, lines 1464–1467

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
rg -n "0e93f49dfb7e26782375298744b11fc3f1c5b2d87341d90b590866de87981c59" evidence_store
```

## Payload 9 — Assistant, lines 1516–1574

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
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
```