# Supplemental message-bounded fence recovery

Source: TrueTrace/9h. AI Operator _ Library Doctor_698a9243-9d74-8330-a70b-6dc0acc0fe6a.md

Original text preserved. Message boundaries reset fence parsing to prevent one malformed fence from swallowing subsequent messages. Unmatched fragments are included separately; not represented as complete code.

## Complete — Assistant, lines 966–971

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.quality_snapshot \
  "/run/media/deck/20 TB/diagnosis_test" \
  --policy-snapshot-id "blake3:26b3e7bab060152aec0d0f1d33f61d4b14326d035cdb092d5d7b3773ba358e34"
```

## Complete — Assistant, lines 993–997

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.quality_snapshot --help ; \
echo "exit_code=$?"
```

## Complete — Assistant, lines 1017–1020

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,240p' src/aletheia_forensis/runners/quality_snapshot.py
```

## Complete — Assistant, lines 1134–1179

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

## Complete — Assistant, lines 1243–1270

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

## Complete — Assistant, lines 1318–1341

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

## Complete — Assistant, lines 1385–1414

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

## Complete — Assistant, lines 1464–1467

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
rg -n "0e93f49dfb7e26782375298744b11fc3f1c5b2d87341d90b590866de87981c59" evidence_store
```

## Complete — Assistant, lines 1516–1574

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

## Unmatched fragment — User, lines 1650–1656

    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^
  File "/usr/lib/python3.13/pathlib/_local.py", line 780, in replace
    os.replace(self, target)
    ~~~~~~~~~~^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: '/run/media/deck/20 TB/diagnosis_test/objects/blake3/tmpyq7papki' -> '/run/media/deck/20 TB/diagnosis_test/objects/blake3/blake3:197c622e49d2436ba1b08fffcaeec9ec9080534d2fa0e9282de2d15c6ea2d69b.json'
(1)(deck@steamdeck aletheia-forensis)$


## Complete — Assistant, lines 1675–1677

```bash
mkdir -p "/run/media/deck/20 TB/diagnosis_test/objects/blake3"
```

## Unmatched fragment — User, lines 1753–1759

    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^
  File "/usr/lib/python3.13/pathlib/_local.py", line 780, in replace
    os.replace(self, target)
    ~~~~~~~~~~^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: '/run/media/deck/20 TB/diagnosis_test/objects/blake3/tmpmmk7ab5d' -> '/run/media/deck/20 TB/diagnosis_test/objects/blake3/blake3:197c622e49d2436ba1b08fffcaeec9ec9080534d2fa0e9282de2d15c6ea2d69b.json'
(1)(deck@steamdeck aletheia-forensis)$


## Complete — Assistant, lines 1770–1773

```bash
mkdir -p "/run/media/deck/20 TB/diagnosis_test/objects/blake3" && \
ls -ld "/run/media/deck/20 TB/diagnosis_test/objects" "/run/media/deck/20 TB/diagnosis_test/objects/blake3"
```

## Complete — Assistant, lines 1793–1851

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

## Unmatched fragment — User, lines 1925–1931

    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^
  File "/usr/lib/python3.13/pathlib/_local.py", line 780, in replace
    os.replace(self, target)
    ~~~~~~~~~~^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: '/run/media/deck/20 TB/diagnosis_test/objects/blake3/tmposu3grzq' -> '/run/media/deck/20 TB/diagnosis_test/objects/blake3/blake3:197c622e49d2436ba1b08fffcaeec9ec9080534d2fa0e9282de2d15c6ea2d69b.json'
(1)(deck@steamdeck aletheia-forensis)$


## Complete — Assistant, lines 1940–1943

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
nl -ba src/aletheia_forensis/quality/persist.py | sed -n '110,190p'
```

## Complete — Assistant, lines 2021–2024

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,240p' src/aletheia_forensis/quality/persist.py
```

## Complete — Assistant, lines 2192–2381

```bash
cat > /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/quality/persist.py <<'PY'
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

    # Atomic write: mkstemp -> write -> fsync -> close -> replace
    fd: int | None = None
    tmp_name: str | None = None
    try:
        fd, tmp_name = tempfile.mkstemp(dir=objects_dir, prefix="tmpq_", suffix=".json")
        # Write all bytes reliably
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
            # Defensive hard-fail: observed on some nonstandard mounts.
            raise QualityPersistenceError(
                f"Atomic temp file vanished before replace: {tmp_path}"
            )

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
PY
```

## Complete — Assistant, lines 2387–2390

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m pytest -q tests/test_quality_persist.py
```

## Complete — Assistant, lines 2472–2662

```bash
cat > /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/quality/persist.py <<'PY'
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
PY

cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m pytest -q src/aletheia_forensis/tests/test_quality_persist.py
```

## Complete — Assistant, lines 2689–2692

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
tail -n 80 src/aletheia_forensis/quality/persist.py
```

## Complete — Assistant, lines 2790–2845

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

## Unmatched fragment — User, lines 2915–2918

    ~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: '/run/media/deck/20 TB/diagnosis_test/objects/blake3/tmpq_kx6hp2_d.json' -> '/run/media/deck/20 TB/diagnosis_test/objects/blake3/blake3:197c622e49d2436ba1b08fffcaeec9ec9080534d2fa0e9282de2d15c6ea2d69b.json'
(1)(deck@steamdeck aletheia-forensis)$


## Complete — Assistant, lines 2932–2984

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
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
```

## Complete — Assistant, lines 3065–3110

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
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
```

## Complete — Assistant, lines 3203–3206

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,260p' src/aletheia_forensis/quality/build.py
```

## Complete — Assistant, lines 3283–3286

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,260p' src/aletheia_forensis/quality/object.py
```

## Complete — Assistant, lines 3416–3442

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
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
```

## Complete — Assistant, lines 3515–3518

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,260p' src/aletheia_forensis/quality/ec.py
```

## Complete — Assistant, lines 3654–3690

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path

from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")

base_policy_id = "blake3:26b3e7bab060152aec0d0f1d33f61d4b14326d035cdb092d5d7b3773ba358e34"
base_path = repo_root / "config/policies/snapshots/blake3" / f"blake3_{base_policy_id.split(':',1)[1]}.json"
base = json.loads(base_path.read_text(encoding="utf-8"))

# Support both shapes (legacy vs record-with-policy)
if isinstance(base, dict) and "policy" in base and isinstance(base["policy"], dict):
    pol = base["policy"]
else:
    pol = base

# Minimal, deterministic EC penalty weights (tune later; goal is to verify mechanism)
pol["ec_penalties"] = {
    "missing_primary_video_stream": 0.40,
    "missing_primary_audio_stream": 0.20,
    "missing_video_decode_error_probe": 0.10,
    "missing_video_corruption_probe": 0.10,
    "missing_audio_decode_error_probe": 0.10,
    "missing_audio_dropout_probe": 0.10,
}

new_id = persist_policy_snapshot(repo_root=repo_root, policy_snapshot=base)
print("base_policy_path:", base_path)
print("new_policy_snapshot_id:", new_id)
PY
```

## Complete — Assistant, lines 3748–3784

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path

from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot

root_dir = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")

base_policy_id = "blake3:26b3e7bab060152aec0d0f1d33f61d4b14326d035cdb092d5d7b3773ba358e34"
base_path = root_dir / "config/policies/snapshots/blake3" / f"blake3_{base_policy_id.split(':',1)[1]}.json"
base = json.loads(base_path.read_text(encoding="utf-8"))

# Support both shapes (legacy vs record-with-policy)
if isinstance(base, dict) and "policy" in base and isinstance(base["policy"], dict):
    pol = base["policy"]
else:
    pol = base

pol["ec_penalties"] = {
    "missing_primary_video_stream": 0.40,
    "missing_primary_audio_stream": 0.20,
    "missing_video_decode_error_probe": 0.10,
    "missing_video_corruption_probe": 0.10,
    "missing_audio_decode_error_probe": 0.10,
    "missing_audio_dropout_probe": 0.10,
}

new_id = persist_policy_snapshot(root_dir=root_dir, policy_snapshot=base)

print("base_policy_path:", base_path)
print("new_policy_snapshot_id:", new_id)
PY
```

## Complete — Assistant, lines 3846–3849

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,240p' src/aletheia_forensis/policy/snapshot_store.py
```

## Complete — Assistant, lines 4001–4037

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path

from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")

base_policy_id = "blake3:26b3e7bab060152aec0d0f1d33f61d4b14326d035cdb092d5d7b3773ba358e34"
base_path = repo_root / "config/policies/snapshots/blake3" / f"blake3_{base_policy_id.split(':',1)[1]}.json"
record = json.loads(base_path.read_text(encoding="utf-8"))

schema_version = record["schema_version"]               # "PolicySnapshotSchema:1"
policy_obj = record["policy"]                           # inner policy dict

policy_obj["ec_penalties"] = {
    "missing_primary_video_stream": 0.40,
    "missing_primary_audio_stream": 0.20,
    "missing_video_decode_error_probe": 0.10,
    "missing_video_corruption_probe": 0.10,
    "missing_audio_decode_error_probe": 0.10,
    "missing_audio_dropout_probe": 0.10,
}

out = persist_policy_snapshot(
    root_config_dir=repo_root / "config",
    schema_version=schema_version,
    policy_obj=policy_obj,
)

print("new_policy_snapshot_id:", out.policy_snapshot_id)
PY
```

## Unmatched fragment — User, lines 4084–4101

                                       ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/util/canonical_json.py", line 80, in canonical_json_bytes
    return canonical_json(data).encode("utf-8")
           ~~~~~~~~~~~~~~^^^^^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/util/canonical_json.py", line 63, in canonical_json
    _validate_canonical_types(data)
    ~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/util/canonical_json.py", line 34, in _validate_canonical_types
    _validate_canonical_types(v)
    ~~~~~~~~~~~~~~~~~~~~~~~~~^^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/util/canonical_json.py", line 34, in _validate_canonical_types
    _validate_canonical_types(v)
    ~~~~~~~~~~~~~~~~~~~~~~~~~^^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/util/canonical_json.py", line 23, in _validate_canonical_types
    raise CanonicalJSONError("Floats are not allowed in canonical JSON")
aletheia_forensis.util.canonical_json.CanonicalJSONError: Floats are not allowed in canonical JSON
(1)(deck@steamdeck aletheia-forensis)$


## Complete — Assistant, lines 4112–4149

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path

from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")

base_policy_id = "blake3:26b3e7bab060152aec0d0f1d33f61d4b14326d035cdb092d5d7b3773ba358e34"
base_path = repo_root / "config/policies/snapshots/blake3" / f"blake3_{base_policy_id.split(':',1)[1]}.json"
record = json.loads(base_path.read_text(encoding="utf-8"))

schema_version = record["schema_version"]   # PolicySnapshotSchema:1
policy_obj = record["policy"]               # inner policy dict

# Canonical JSON forbids floats; encode weights as strings.
policy_obj["ec_penalties"] = {
    "missing_primary_video_stream": "0.40",
    "missing_primary_audio_stream": "0.20",
    "missing_video_decode_error_probe": "0.10",
    "missing_video_corruption_probe": "0.10",
    "missing_audio_decode_error_probe": "0.10",
    "missing_audio_dropout_probe": "0.10",
}

out = persist_policy_snapshot(
    root_config_dir=repo_root / "config",
    schema_version=schema_version,
    policy_obj=policy_obj,
)

print("new_policy_snapshot_id:", out.policy_snapshot_id)
PY
```

## Complete — Assistant, lines 4204–4255

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path

from aletheia_forensis.runners.quality_snapshot import run_quality_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
persist_root = repo_root / "evidence_store"

policy_snapshot_id = "blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9"
evidence_snapshot_id = "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954"

policy_path = repo_root / "config/policies/snapshots/blake3" / f"blake3_{policy_snapshot_id.split(':',1)[1]}.json"
snap_path = repo_root / "evidence_store/snapshots/blake3" / f"blake3_{evidence_snapshot_id.split(':',1)[1]}.json"

policy_record = json.loads(policy_path.read_text(encoding="utf-8"))
policy = policy_record  # runner expects dict with policy_snapshot_id at top-level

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
```

## Complete — Assistant, lines 4320–4347

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path

p = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3/blake3:0667b774a90b8f30b2cd6133e2609290563ba4f82f865a8ee6d826ea261b23fa.json")
d = json.loads(p.read_text(encoding="utf-8"))

print("path:", p)
print("quality_object_id:", d.get("quality_object_id"))
print("policy_snapshot_id:", d.get("policy_snapshot_id"))
print("evidence_snapshot_id:", d.get("evidence_snapshot_id"))
print("evidence_ids:", d.get("evidence_ids"))
print("pq:", d.get("pq"))
print("ec:", d.get("ec"))

env = d.get("determinism_envelope") or {}
print("determinism_envelope.policy_snapshot_id:", env.get("policy_snapshot_id"))

# Optional diagnostics if present
print("penalties_applied:", d.get("penalties_applied"))
print("reasons:", d.get("reasons"))
print("signals:", d.get("signals"))
PY
```

## Complete — Assistant, lines 4402–4525

```bash
cat > /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/quality/ec.py <<'PY'
from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP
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

    IMPORTANT: We quantize deterministically to avoid float artifacts like 0.3999999999999
    showing up in persisted artifacts and IDs.
    """
    penalties = _get_ec_penalties(policy_snapshot)

    def get_attr(obj: Any, name: str) -> Any:
        if isinstance(obj, dict):
            return obj.get(name)
        return getattr(obj, name, None)

    ec = Decimal("1.0")
    applied: list[Dict[str, Any]] = []
    reasons: list[str] = []

    def apply(code: str, condition: bool) -> None:
        nonlocal ec
        if not condition:
            return
        if code not in penalties:
            return

        w = penalties.get(code)

        # policy values may be strings (canonical-json-safe) or ints; parse via Decimal(str(...))
        try:
            weight = Decimal(str(w))
        except Exception as e:
            raise PolicyPenaltyConfigError(
                f"ec_penalties value for '{code}' must be numeric-like, got {w!r}"
            ) from e

        ec = ec - weight
        if ec < Decimal("0.0"):
            ec = Decimal("0.0")

        # Store the applied weight as a string to preserve exactness for explanation/debug.
        applied.append({"code": code, "weight": str(weight)})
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

    # Quantize to 2 decimal places (tune if you want finer granularity).
    ec_q = ec.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

    return ECResult(ec=float(ec_q), penalties_applied=tuple(applied), reasons=tuple(reasons))
PY
```

## Complete — Assistant, lines 4529–4532

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m pytest -q src/aletheia_forensis/tests/test_quality_ec_min.py
```

## Complete — Assistant, lines 4561–4609

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path

from aletheia_forensis.runners.quality_snapshot import run_quality_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
persist_root = repo_root / "evidence_store"

policy_snapshot_id = "blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9"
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

out_paths = run_quality_snapshot(
    root_evidence_dir=persist_root,
    policy_snapshot=policy,
    evidence_objects=evidence_objects,
)

print(f"persisted_quality_objects={len(out_paths)}")
for p in out_paths:
    d = json.loads(Path(p).read_text(encoding="utf-8"))
    print(d.get("quality_object_id"), d.get("evidence_ids"), d.get("ec"), d.get("pq"))
PY
```

## Complete — Assistant, lines 4692–4696

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
ls -1 src/aletheia_forensis/quality/schemas && \
rg -n "QualityObjectSchema" -S src/aletheia_forensis/quality/schemas
```

## Complete — Assistant, lines 4718–4723

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
rg -n --hidden --glob='*.json' "QualityObjectSchema" src/aletheia_forensis && \
rg -n "QUALITY_SCHEMA_VERSION|QualityObjectSchema" src/aletheia_forensis/quality && \
rg -n "QualityObjectSchema_1\.json|QualityObjectSchema:1" -S src/aletheia_forensis
```

## Complete — Assistant, lines 4789–4871

```bash
cat > /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/quality/quality_object_schema_v1.json <<'JSON'
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "QualityObjectSchema:1",
  "title": "QualityObjectSchema",
  "type": "object",
  "additionalProperties": false,
  "properties": {
    "schema_version": {
      "type": "string",
      "const": "QualityObjectSchema:1"
    },
    "quality_object_id": {
      "type": "string",
      "minLength": 1
    },
    "evidence_ids": {
      "type": "array",
      "items": { "type": "string", "minLength": 1 },
      "minItems": 1
    },
    "evidence_snapshot_id": {
      "type": "string",
      "minLength": 1
    },
    "policy_snapshot_id": {
      "type": "string",
      "minLength": 1
    },
    "pq": {
      "type": "string",
      "minLength": 1
    },
    "ec": {
      "type": "number"
    },

    "comparison_outcome": {
      "type": ["string", "null"]
    },

    "safety_disposition": {
      "type": "string",
      "minLength": 1
    },

    "determinism_envelope": {
      "type": "object"
    },

    "ec_penalties_applied": {
      "type": "array",
      "items": {
        "type": "object",
        "additionalProperties": false,
        "properties": {
          "code": { "type": "string", "minLength": 1 },
          "weight": { "type": "number" }
        },
        "required": ["code", "weight"]
      }
    },
    "ec_reasons": {
      "type": "array",
      "items": { "type": "string" }
    }
  },
  "required": [
    "schema_version",
    "quality_object_id",
    "evidence_ids",
    "evidence_snapshot_id",
    "policy_snapshot_id",
    "pq",
    "ec",
    "comparison_outcome",
    "safety_disposition",
    "determinism_envelope"
  ]
}
JSON
```

## Complete — Assistant, lines 4877–5006

```bash
cat > /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/quality/object.py <<'PY'
from __future__ import annotations

from typing import Any, Dict, Iterable, Optional, Sequence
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

    NOTE:
      - Evidence IDs are authoritative linkage (not descriptive).
      - EC explainability fields (penalties + reasons) are included for auditability.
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
        ec_penalties_applied: Sequence[Dict[str, Any]] = (),
        ec_reasons: Sequence[str] = (),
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

        # Explainability (authoritative derivation from EvidenceObject + Policy weights)
        # Stored as immutable tuples for determinism.
        self.ec_penalties_applied = tuple(dict(x) for x in ec_penalties_applied)
        self.ec_reasons = tuple(str(x) for x in ec_reasons)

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
            # EC explainability (always present, possibly empty)
            "ec_penalties_applied": list(self.ec_penalties_applied),
            "ec_reasons": list(self.ec_reasons),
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
        return json.dumps(
            self.to_dict(),
            sort_keys=True,
            separators=(",", ":"),
            ensure_ascii=False,
        )
PY
```

## Complete — Assistant, lines 5012–5071

```bash
cat > /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/quality/build.py <<'PY'
from __future__ import annotations

from typing import Any, Dict, Optional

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
        ec_penalties_applied=ec_res.penalties_applied,
        ec_reasons=ec_res.reasons,
    )
PY
```

## Complete — Assistant, lines 5077–5083

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m pytest -q \
  src/aletheia_forensis/tests/test_quality_build_min.py \
  src/aletheia_forensis/tests/test_quality_ec_min.py \
  src/aletheia_forensis/tests/test_quality_persist.py
```

## Complete — Assistant, lines 5091–5108

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations
import json
from pathlib import Path

p = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3")
# pick newest quality object by mtime
latest = max(p.glob("blake3:*.json"), key=lambda x: x.stat().st_mtime)
d = json.loads(latest.read_text(encoding="utf-8"))

print("latest:", latest)
print("ec:", d.get("ec"))
print("ec_penalties_applied:", d.get("ec_penalties_applied"))
print("ec_reasons:", d.get("ec_reasons"))
PY
```

## Complete — Assistant, lines 5150–5210

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path
from datetime import datetime, timezone

from aletheia_forensis.runners.quality_snapshot import run_quality_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
persist_root = repo_root / "evidence_store"

policy_snapshot_id = "blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9"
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

t0 = datetime.now(timezone.utc).timestamp()

out_paths = run_quality_snapshot(
    root_evidence_dir=persist_root,
    policy_snapshot=policy,
    evidence_objects=evidence_objects,
)

print(f"persisted_quality_objects={len(out_paths)}")

# show ONLY files created/updated after this run started
for p in sorted(out_paths, key=lambda x: x.stat().st_mtime, reverse=True):
    if p.stat().st_mtime < t0:
        continue
    d = json.loads(p.read_text(encoding="utf-8"))
    print("----")
    print("path:", p)
    print("quality_object_id:", d.get("quality_object_id"))
    print("ec:", d.get("ec"))
    print("ec_penalties_applied:", d.get("ec_penalties_applied"))
    print("ec_reasons:", d.get("ec_reasons"))
PY
```

## Complete — Assistant, lines 5313–5316

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Complete — Assistant, lines 5347–5373

```bash
cd "/run/media/deck/20 TB/diagnosis_test/objects/blake3" && \
python3 - <<'PY'
from __future__ import annotations
import os, tempfile
from pathlib import Path

d = Path(".").resolve()
print("dir:", d)

fd, name = tempfile.mkstemp(dir=d, prefix="tmp_probe_", suffix=".bin")
os.write(fd, b"abc")
os.fsync(fd)
os.close(fd)

p = Path(name)
print("tmp_exists_after_close:", p.exists(), "path:", p)

target = d / "tmp_probe_target.bin"
try:
    os.replace(p, target)
    print("replace_ok:", target.exists())
except Exception as e:
    print("replace_error:", repr(e))
    print("tmp_exists_at_replace_time:", p.exists())
PY
```

## Complete — Assistant, lines 5424–5459

```bash
cd "/run/media/deck/20 TB/diagnosis_test/objects/blake3" && \
python3 - <<'PY'
from __future__ import annotations
import os
from pathlib import Path

d = Path(".").resolve()
bad = d / "blake3:colon_test.txt"
good = d / "blake3_colon_test.txt"

def try_create(p: Path) -> None:
    try:
        p.write_bytes(b"x")
        print("create_ok:", p.name)
        p.unlink()
    except Exception as e:
        print("create_err:", p.name, repr(e))

try_create(good)
try_create(bad)

# Also test rename INTO a colon filename
src = d / "rename_src.txt"
src.write_bytes(b"y")
try:
    os.replace(src, bad)
    print("replace_into_colon_ok:", bad.exists())
    if bad.exists():
        bad.unlink()
except Exception as e:
    print("replace_into_colon_err:", repr(e))
    if src.exists():
        src.unlink()
PY
```

## Complete — Assistant, lines 5519–5709

```bash
cat > /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/quality/persist.py <<'PY'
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


def _id_to_filename(snapshot_or_object_id: str) -> str:
    # External filesystems (exFAT/NTFS) often disallow ':' in filenames.
    # IDs remain unchanged inside the JSON; only the filename is encoded.
    return snapshot_or_object_id.replace(":", "_")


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
      <root_evidence_dir>/objects/blake3/<encoded_quality_object_id>.json

    Rules:
      - If target does not exist: write atomically.
      - If target exists and bytes identical: idempotent success.
      - If target exists and bytes differ: collision -> HARD FAIL (structural).
    """
    try:
        _optional_validate_quality_object(quality_object)
    except Exception as e:  # pragma: no cover
        raise QualityPersistenceSchemaError(str(e)) from e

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

    # IMPORTANT: filename-safe encoding (':' not allowed on exFAT/NTFS-style mounts)
    target_name = f"{_id_to_filename(declared_id)}.json"
    target_path = objects_dir / target_name

    payload_bytes = _canonical_json_bytes(quality_object)

    if target_path.exists():
        existing = target_path.read_bytes()
        if existing == payload_bytes:
            return target_path
        raise QualityPersistenceCollisionError(
            f"Write-once collision with differing bytes: {target_path}"
        )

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
PY
```

## Complete — Assistant, lines 5715–5734

```bash
PYTHONPATH=src /home/deck/ai-computer-diagnostician/aletheia-forensis/.venv/bin/python - <<'PY'
from __future__ import annotations
from pathlib import Path

p = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/tests/test_quality_persist.py")
s = p.read_text(encoding="utf-8")

# Replace common expectation patterns if present.
s2 = s.replace('f"{qo.quality_object_id}.json"', 'f"{qo.quality_object_id.replace(\':\', \'_\')}.json"')
s2 = s2.replace('f"{quality_object.quality_object_id}.json"', 'f"{quality_object.quality_object_id.replace(\':\', \'_\')}.json"')
s2 = s2.replace('f"{quality_object_id}.json"', 'f"{quality_object_id.replace(\':\', \'_\')}.json"')

if s2 == s:
    print("NO_CHANGES_MADE (test file did not match expected patterns)")
else:
    p.write_text(s2, encoding="utf-8")
    print("UPDATED:", p)
PY
```

## Complete — Assistant, lines 5738–5741

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m pytest -q src/aletheia_forensis/tests/test_quality_persist.py
```

## Complete — Assistant, lines 5745–5750

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.quality_snapshot \
  "/run/media/deck/20 TB/diagnosis_test" \
  --policy-snapshot-id "blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9"
```

## Complete — Assistant, lines 5850–6039

```bash
cat > /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/quality/persist.py <<'PY'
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


def _id_to_filename(snapshot_or_object_id: str) -> str:
    # External filesystems (exFAT/NTFS-like) often disallow ':' in filenames.
    # IDs remain unchanged inside the JSON; only the filename is encoded.
    return snapshot_or_object_id.replace(":", "_")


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
        return


def persist_quality_object(*, root_evidence_dir: Path, quality_object: Any) -> Path:
    """
    Write-once / idempotent persistence for QualityObject artifacts.

    Storage:
      <root_evidence_dir>/objects/blake3/<encoded_quality_object_id>.json

    Rules:
      - If target does not exist: write atomically.
      - If target exists and bytes identical: idempotent success.
      - If target exists and bytes differ: collision -> HARD FAIL (structural).
    """
    try:
        _optional_validate_quality_object(quality_object)
    except Exception as e:  # pragma: no cover
        raise QualityPersistenceSchemaError(str(e)) from e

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

    # Filename-safe encoding (':' forbidden on many external mounts)
    target_name = f"{_id_to_filename(declared_id)}.json"
    target_path = objects_dir / target_name

    payload_bytes = _canonical_json_bytes(quality_object)

    if target_path.exists():
        existing = target_path.read_bytes()
        if existing == payload_bytes:
            return target_path
        raise QualityPersistenceCollisionError(
            f"Write-once collision with differing bytes: {target_path}"
        )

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
PY
```

## Complete — Assistant, lines 6043–6047

```bash
PYTHONPATH=src /home/deck/ai-computer-diagnostician/aletheia-forensis/.venv/bin/python -m py_compile \
  /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/quality/persist.py
echo "exit_code=$?"
```

## Complete — Assistant, lines 6053–6056

```bash
rg -n "quality_object_id|\.json|objects/blake3" \
  /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/tests/test_quality_persist.py
```

## Complete — Assistant, lines 6060–6096

```bash
PYTHONPATH=src /home/deck/ai-computer-diagnostician/aletheia-forensis/.venv/bin/python - <<'PY'
from __future__ import annotations
import re
from pathlib import Path

p = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/tests/test_quality_persist.py")
s = p.read_text(encoding="utf-8")

orig = s

# f"{...quality_object_id...}.json"  -> f"{...quality_object_id.replace(':','_')...}.json"
s = re.sub(
    r'f"\{([^}]*\bquality_object_id\b[^}]*)\}\.json"',
    lambda m: f'f"{{{m.group(1)}.replace(\':\', \'_\')}}.json"',
    s,
)

# "<expr>.quality_object_id + '.json'" -> "<expr>.quality_object_id.replace(':','_') + '.json'"
s = re.sub(
    r'(\bquality_object_id\b)\s*\+\s*([\'"])\.json\2',
    r'\1.replace(\':\', \'_\') + ".json"',
    s,
)

# Any direct use in path pieces like f"{declared_id}.json" where declared_id is set to quality_object_id
# (If the test uses a different variable name, the rg output above will show it.)
# We only apply a very conservative change here:
s = s.replace('f"{declared_id}.json"', 'f"{declared_id.replace(\':\', \'_\')}.json"')

if s == orig:
    print("NO_CHANGES_MADE (patterns not found; inspect rg output and adjust)")
else:
    p.write_text(s, encoding="utf-8")
    print("UPDATED:", p)
PY
```

## Complete — Assistant, lines 6100–6103

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m pytest -q src/aletheia_forensis/tests/test_quality_persist.py
```

## Complete — Assistant, lines 6107–6112

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.quality_snapshot \
  "/run/media/deck/20 TB/diagnosis_test" \
  --policy-snapshot-id "blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9"
```

## Complete — Assistant, lines 6116–6118

```bash
ls -1 "/run/media/deck/20 TB/diagnosis_test/objects/blake3" | head
```

## Complete — Assistant, lines 6147–6150

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m pytest -q src/aletheia_forensis/tests/test_quality_persist.py
```

## Complete — Assistant, lines 6158–6160

```bash
nl -ba /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/tests/test_quality_persist.py | sed -n '1,220p'
```

## Complete — Assistant, lines 6167–6172

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.quality_snapshot \
  "/run/media/deck/20 TB/diagnosis_test" \
  --policy-snapshot-id "blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9"
```

## Complete — Assistant, lines 6176–6178

```bash
ls -1 "/run/media/deck/20 TB/diagnosis_test/objects/blake3" | head -n 20
```

## Complete — Assistant, lines 6323–6336

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
echo "1) root exists?" && ls -ld "/run/media/deck/20 TB/diagnosis_test" && \
echo && echo "2) try mkdir objects/blake3 manually" && \
mkdir -p "/run/media/deck/20 TB/diagnosis_test/objects/blake3" && \
ls -ld "/run/media/deck/20 TB/diagnosis_test/objects" "/run/media/deck/20 TB/diagnosis_test/objects/blake3" && \
echo && echo "3) run runner and capture exit + stderr" && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.quality_snapshot \
  "/run/media/deck/20 TB/diagnosis_test" \
  --policy-snapshot-id "blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9" \
  ; echo "exit_code=$?" && \
echo && echo "4) list output dir" && \
find "/run/media/deck/20 TB/diagnosis_test" -maxdepth 3 -type d -name blake3 -o -type f -name 'blake3_*.json' -o -type f -name 'blake3:*.json' | sed -n '1,200p'
```

## Complete — Assistant, lines 6392–6402

```bash
# 1) Show what is currently mounted under /run/media/deck
ls -lah /run/media/deck

# 2) Find any directory named diagnosis_test anywhere under /run/media/deck (depth-limited)
find /run/media/deck -maxdepth 4 -type d -name 'diagnosis_test' -print

# 3) Show mounts that include /run/media/deck (authoritative)
mount | rg "/run/media/deck" || true
df -h | rg "/run/media/deck" || true
```

## Complete — Assistant, lines 6407–6411

```bash
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.quality_snapshot \
  "<PASTE_FOUND_PATH_HERE>" \
  --policy-snapshot-id "blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9"
```

## Complete — Assistant, lines 6431–6445

```bash
# 1) Verify the path exists NOW
ls -ld "/run/media/deck/20 TB/diagnosis_test" && echo "OK_EXISTS" || echo "MISSING"

# 2) If it exists, run the runner and show exit code
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.quality_snapshot \
  "/run/media/deck/20 TB/diagnosis_test" \
  --policy-snapshot-id "blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9" \
; echo "exit_code=$?"

# 3) If it exists, confirm output directory + files (filenames will use '_' not ':')
find "/run/media/deck/20 TB/diagnosis_test" -maxdepth 3 -type f -path "*/objects/blake3/*" \
  | sed -n '1,120p'
```

## Complete — Assistant, lines 6449–6452

```bash
ls -lah /run/media/deck
mount | rg "/run/media/deck" || true
```

## Complete — Assistant, lines 6488–6513

```bash
# A) Show what's actually in the output dir (and mtimes)
ls -lah "/run/media/deck/20 TB/diagnosis_test/objects/blake3" && echo
stat -c '%y %n' "/run/media/deck/20 TB/diagnosis_test/objects/blake3/"* 2>/dev/null | sort

# B) Search for ANY quality outputs (underscore OR colon) anywhere under diagnosis_test
find "/run/media/deck/20 TB/diagnosis_test" -type f \( -name 'blake3:*.json' -o -name 'blake3_*.json' -o -name '*.json' \) \
  | sed -n '1,200p'

# C) Confirm which persist module file is being imported at runtime (THIS IS THE KEY)
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations
import inspect
import aletheia_forensis.quality.persist as p
print("persist_module_file:", inspect.getsourcefile(p))
print("persist_module_first_40_lines:")
src = inspect.getsource(p).splitlines()
for i, line in enumerate(src[:40], 1):
    print(f"{i:02d} {line}")
PY

# D) Make the runner tell us whether it found evidence objects and tried to persist
# (inspect the CLI runner to see what it loads and from where)
sed -n '1,260p' src/aletheia_forensis/runners/quality_snapshot.py
sed -n '260,520p' src/aletheia_forensis/runners/quality_snapshot.py
```

## Complete — Assistant, lines 6711–6766

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path

from aletheia_forensis.runners.quality_snapshot import run_quality_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")

# Persist into the EXTERNAL media root (the mount)
media_root = Path("/run/media/deck/20 TB/diagnosis_test")

policy_snapshot_id = "blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9"
evidence_snapshot_id = "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954"

policy_path = repo_root / "config/policies/snapshots/blake3" / f"blake3_{policy_snapshot_id.split(':',1)[1]}.json"
snap_path   = repo_root / "evidence_store/snapshots/blake3" / f"blake3_{evidence_snapshot_id.split(':',1)[1]}.json"

policy = json.loads(policy_path.read_text(encoding="utf-8"))
snap   = json.loads(snap_path.read_text(encoding="utf-8"))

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

print("matched_evidence_objects=", len(evidence_objects))

out_paths = run_quality_snapshot(
    root_evidence_dir=media_root,
    policy_snapshot=policy,
    evidence_objects=evidence_objects,
)

print("persisted_quality_objects=", len(out_paths))
for p in out_paths:
    print(p)
PY

# confirm underscore filenames exist on the mount
ls -lah "/run/media/deck/20 TB/diagnosis_test/objects/blake3" | sed -n '1,200p'
```

## Complete — Assistant, lines 6858–7041

```bash
cat > /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/quality_snapshot.py <<'PY'
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, Iterable, List
import argparse
import inspect
import json
import sys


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
                raise ValueError(
                    "quality.build.build_quality_object requires dict policy_snapshot with policy_snapshot_id"
                )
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


def _load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _policy_snapshot_path(repo_root: Path, policy_snapshot_id: str) -> Path:
    hexv = policy_snapshot_id.split(":", 1)[1]
    return repo_root / "config" / "policies" / "snapshots" / "blake3" / f"blake3_{hexv}.json"


def _evidence_snapshot_path(repo_root: Path, evidence_snapshot_id: str) -> Path:
    hexv = evidence_snapshot_id.split(":", 1)[1]
    return repo_root / "evidence_store" / "snapshots" / "blake3" / f"blake3_{hexv}.json"


def _collect_evidence_objects_for_snapshot(repo_root: Path, evidence_snapshot_id: str) -> list[dict]:
    """
    EvidenceSnapshotSchema:1 stores only file hashes in snap['files'].
    EvidenceObjects live in evidence_store/objects/blake3/** and are keyed by:
      - object_type == "EvidenceObject"
      - evidence_snapshot_id == <target>
      - file_hash in snapshot.files[*].file_id
    """
    snap = _load_json(_evidence_snapshot_path(repo_root, evidence_snapshot_id))
    file_hashes = {f["file_id"] for f in snap.get("files", []) if isinstance(f, dict) and "file_id" in f}

    objects_root = repo_root / "evidence_store" / "objects" / "blake3"
    out: list[dict] = []
    for p in objects_root.rglob("*.json"):
        obj = _load_json(p)
        if not isinstance(obj, dict):
            continue
        if obj.get("object_type") != "EvidenceObject":
            continue
        if obj.get("evidence_snapshot_id") != evidence_snapshot_id:
            continue
        if obj.get("file_hash") not in file_hashes:
            continue
        out.append(obj)
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        prog="python -m aletheia_forensis.runners.quality_snapshot",
        description="Run Quality assessment for an evidence snapshot and persist QualityObjects under the given root.",
    )
    ap.add_argument("root_evidence_dir", type=Path, help="Root evidence directory (e.g., /run/media/.../diagnosis_test)")
    ap.add_argument("--repo-root", type=Path, default=Path.cwd(), help="Repository root (default: CWD)")
    ap.add_argument("--policy-snapshot-id", required=True, help="Policy snapshot id (blake3:<hex>)")
    ap.add_argument("--evidence-snapshot-id", required=False, help="Evidence snapshot id (blake3:<hex>). If omitted, uses the one stored in the evidence snapshot file is not possible; so this should normally be provided.")
    ap.add_argument("--print-paths", action="store_true", help="Print persisted output paths to stdout")
    args = ap.parse_args(argv)

    repo_root = args.repo_root.resolve()
    root_evidence_dir = args.root_evidence_dir

    policy = _load_json(_policy_snapshot_path(repo_root, args.policy_snapshot_id))

    if args.evidence_snapshot_id is None:
        ap.error("--evidence-snapshot-id is required (cannot infer safely from root_evidence_dir)")

    evidence_objects = _collect_evidence_objects_for_snapshot(repo_root, args.evidence_snapshot_id)

    out_paths = run_quality_snapshot(
        root_evidence_dir=root_evidence_dir,
        policy_snapshot=policy,
        evidence_objects=evidence_objects,
    )

    if args.print_paths:
        for p in out_paths:
            print(str(p))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
PY

cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m pytest -q src/aletheia_forensis/tests/test_quality_snapshot_runner.py && \
echo "snapshot_runner_tests_ok=1"
```

## Complete — Assistant, lines 7124–7135

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m py_compile src/aletheia_forensis/runners/quality_snapshot.py && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.quality_snapshot \
  "/run/media/deck/20 TB/diagnosis_test" \
  --repo-root "/home/deck/ai-computer-diagnostician/aletheia-forensis" \
  --policy-snapshot-id "blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9" \
  --evidence-snapshot-id "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954" \
  --print-paths \
; echo "exit_code=$?" && \
ls -lah "/run/media/deck/20 TB/diagnosis_test/objects/blake3" | sed -n '1,200p'
```

## Complete — Assistant, lines 7186–7204

```bash
cd "/run/media/deck/20 TB/diagnosis_test/objects/blake3" && \
python3 - <<'PY'
from __future__ import annotations
import json
from pathlib import Path

for p in sorted(Path(".").glob("blake3_*.json")):
    d = json.loads(p.read_text(encoding="utf-8"))
    print("----", p.name)
    print("quality_object_id:", d.get("quality_object_id"))
    print("evidence_ids:", d.get("evidence_ids"))
    print("policy_snapshot_id:", d.get("policy_snapshot_id"))
    print("evidence_snapshot_id:", d.get("evidence_snapshot_id"))
    print("pq:", d.get("pq"), "ec:", d.get("ec"))
    print("ec_penalties_applied:", d.get("ec_penalties_applied"))
    print("ec_reasons:", d.get("ec_reasons"))
PY
```

## Complete — Assistant, lines 7267–7468

```bash
cat > /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/quality/persist.py <<'PY'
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


def _id_to_filename(snapshot_or_object_id: str) -> str:
    """
    Encode IDs into filesystem-safe filenames.

    NOTE:
      - Artifact IDs remain unchanged inside JSON fields (quality_object_id, etc.).
      - Only filenames are encoded.
      - External filesystems (exFAT/NTFS-like) commonly disallow ':' in filenames.
    """
    return snapshot_or_object_id.replace(":", "_")


def _canonical_json_bytes(obj: Any) -> bytes:
    """
    Canonical JSON bytes for persistence.

    Preference order:
      1) obj.to_canonical_json() -> str   (preferred)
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

    If a repository exports validate_quality_object, call it.
    If not, persistence still proceeds and enforces determinism + write-once semantics.

    NOTE: This is intentionally permissive for dev harnesses.
    """
    try:
        import aletheia_forensis.quality.validate as v  # type: ignore

        fn = getattr(v, "validate_quality_object", None)
        if callable(fn):
            fn(quality_object)
    except (ModuleNotFoundError, ImportError):
        return


def persist_quality_object(*, root_evidence_dir: Path, quality_object: Any) -> Path:
    """
    Write-once / idempotent persistence for QualityObject artifacts.

    Storage:
      <root_evidence_dir>/objects/blake3/<encoded_quality_object_id>.json

    Rules:
      - If target does not exist: write atomically.
      - If target exists and bytes identical: idempotent success.
      - If target exists and bytes differ: collision -> HARD FAIL (structural).
    """
    try:
        _optional_validate_quality_object(quality_object)
    except Exception as e:  # pragma: no cover
        raise QualityPersistenceSchemaError(str(e)) from e

    if not hasattr(quality_object, "quality_object_id"):
        raise QualityPersistenceSchemaError("QualityObject missing quality_object_id")

    declared_id = getattr(quality_object, "quality_object_id")
    if not isinstance(declared_id, str) or not declared_id:
        raise QualityPersistenceSchemaError("QualityObject quality_object_id must be a non-empty str")

    recomputed_id = _recompute_quality_object_id(quality_object)
    if recomputed_id != declared_id:
        raise QualityPersistenceDeterminismError(
            f"QualityObject ID mismatch: declared={declared_id} recomputed={recomputed_id}"
        )

    objects_dir = root_evidence_dir / "objects" / "blake3"
    objects_dir.mkdir(parents=True, exist_ok=True)

    target_name = f"{_id_to_filename(declared_id)}.json"
    target_path = objects_dir / target_name

    payload_bytes = _canonical_json_bytes(quality_object)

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
PY
```

## Complete — Assistant, lines 7476–7685

```bash
cat > /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/quality_snapshot.py <<'PY'
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, Iterable, List
import argparse
import inspect
import json
import sys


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
        kwargs: Dict[str, Any] = {
            "policy_snapshot": policy_snapshot,
            "evidence_object": ev,
        }

        needs_new = any(
            k in params
            for k in (
                "evidence_object_id",
                "evidence_snapshot_id",
                "policy_snapshot_id",
                "determinism_envelope",
            )
        )

        if needs_new:
            if not isinstance(policy_snapshot, dict):
                raise ValueError(
                    "quality.build.build_quality_object requires dict policy_snapshot with policy_snapshot_id"
                )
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


def _id_to_filename(x: str) -> str:
    return x.replace(":", "_")


def _load_json(path: Path) -> dict:
    obj = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(obj, dict):
        raise ValueError(f"Expected JSON object at {path}")
    return obj


def _policy_snapshot_path(repo_root: Path, policy_snapshot_id: str) -> Path:
    hexv = policy_snapshot_id.split(":", 1)[1]
    return repo_root / "config" / "policies" / "snapshots" / "blake3" / f"blake3_{hexv}.json"


def _evidence_snapshot_path(repo_root: Path, evidence_snapshot_id: str) -> Path:
    hexv = evidence_snapshot_id.split(":", 1)[1]
    return repo_root / "evidence_store" / "snapshots" / "blake3" / f"blake3_{hexv}.json"


def _iter_evidence_objects(repo_root: Path) -> Iterable[dict]:
    root = repo_root / "evidence_store" / "objects" / "blake3"
    if not root.exists():
        return []
    for p in root.rglob("*.json"):
        try:
            obj = json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            continue
        if isinstance(obj, dict):
            yield obj


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="python -m aletheia_forensis.runners.quality_snapshot")
    ap.add_argument("root_evidence_dir", help="Target root directory for persisted QualityObjects")
    ap.add_argument("--repo-root", required=True, help="Repo root containing config/ and evidence_store/")
    ap.add_argument("--policy-snapshot-id", required=True, help="Policy snapshot id (e.g. blake3:<hex>)")
    ap.add_argument("--evidence-snapshot-id", required=True, help="Evidence snapshot id (e.g. blake3:<hex>)")
    ap.add_argument("--print-paths", action="store_true", help="Print persisted paths (one per line)")
    args = ap.parse_args(argv)

    repo_root = Path(args.repo_root)
    out_root = Path(args.root_evidence_dir)

    policy_snapshot_id = args.policy_snapshot_id
    evidence_snapshot_id = args.evidence_snapshot_id

    try:
        policy_path = _policy_snapshot_path(repo_root, policy_snapshot_id)
        snap_path = _evidence_snapshot_path(repo_root, evidence_snapshot_id)

        policy_record = _load_json(policy_path)
        snap_record = _load_json(snap_path)

        # Sanity check: enforce requested IDs match file contents
        if policy_record.get("policy_snapshot_id") != policy_snapshot_id:
            raise ValueError("policy snapshot id mismatch (file content does not match requested id)")
        if snap_record.get("evidence_snapshot_id") != evidence_snapshot_id:
            raise ValueError("evidence snapshot id mismatch (file content does not match requested id)")

        # EvidenceSnapshotSchema:1 has: files: [{file_id, byte_size}, ...]
        files = snap_record.get("files")
        if not isinstance(files, list):
            raise ValueError("evidence snapshot missing/invalid 'files' list")
        file_hashes = set()
        for f in files:
            if isinstance(f, dict):
                fid = f.get("file_id")
                if isinstance(fid, str) and fid:
                    file_hashes.add(fid)

        if not file_hashes:
            raise ValueError("evidence snapshot has no file_ids")

        matched: list[dict] = []
        for ev in _iter_evidence_objects(repo_root):
            if ev.get("object_type") != "EvidenceObject":
                continue
            if ev.get("evidence_snapshot_id") != evidence_snapshot_id:
                continue
            if ev.get("file_hash") not in file_hashes:
                continue
            matched.append(ev)

        if not matched:
            raise ValueError("No matching EvidenceObjects found for evidence_snapshot_id + file set")

        out_paths = run_quality_snapshot(
            root_evidence_dir=out_root,
            policy_snapshot=policy_record,
            evidence_objects=matched,
        )

        if args.print_paths:
            for p in out_paths:
                print(str(p))

        return 0
    except Exception as e:
        print(f"QUALITY_SNAPSHOT_ERROR: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
PY
```

## Complete — Assistant, lines 7691–7700

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m py_compile \
  src/aletheia_forensis/quality/persist.py \
  src/aletheia_forensis/runners/quality_snapshot.py && \
PYTHONPATH=src ./.venv/bin/python -m pytest -q \
  src/aletheia_forensis/tests/test_quality_persist.py \
  src/aletheia_forensis/tests/test_quality_snapshot_runner.py && \
PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Complete — Assistant, lines 7706–7714

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.quality_snapshot \
  "/run/media/deck/20 TB/diagnosis_test" \
  --repo-root "/home/deck/ai-computer-diagnostician/aletheia-forensis" \
  --policy-snapshot-id "blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9" \
  --evidence-snapshot-id "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954" \
  --print-paths
```

## Complete — Assistant, lines 7722–7724

```bash
find "/run/media/deck/20 TB/diagnosis_test/objects/blake3" -maxdepth 1 -type f -name 'tmp*' -print -delete
```

## Complete — Assistant, lines 7806–7808

```bash
nl -ba src/aletheia_forensis/quality/persist.py | sed -n '1,220p'
```

## Complete — Assistant, lines 8265–8267

```
.
```

## Complete — Assistant, lines 8363–8365

```bash
tree -a -L 5 /home/deck/ai-computer-diagnostician/aletheia-forensis
```

## Complete — Assistant, lines 8514–8516

```
EXECUTION DRIFT DETECTED
```

## Complete — Assistant, lines 8564–8566

```
HAND-OFF COMPLETE — AWAITING APPROVAL
```