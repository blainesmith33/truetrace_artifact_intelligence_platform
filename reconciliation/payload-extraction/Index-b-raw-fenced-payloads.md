# Raw JSON Fenced Payload Recovery — Index-b

Source: `TrueTrace/Aletheia Forensis b_ The Reel Forensics Engine – Project Index_697e5b61-fdf8-8325-b025-e8c78470ea2c.raw.json`; conversation ID: `697e5b61-fdf8-8325-b025-e8c78470ea2c`.

Visible user/assistant/tool message text only. Internal thoughts/reasoning message types excluded. Original raw export unchanged. Credential-like pattern matches are redacted in this derivative; a match is a review lead, not proof of an actual secret.

- Fenced payloads: 104
- Redactions: 0
- Payloads remain historical candidates, not verified current implementation.

## Payload 1

- Message: `075144b8-e7dc-40d4-9010-569acc834dca` (assistant, channel final)
- Language: `python`
- Nearby path hints: `run_library.py`, `src/aletheia_forensis/run_library.py`
- Redactions: 0

```python
from __future__ import annotations

import argparse
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Callable, Iterable, Tuple
import inspect
import json

from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.ids.primitives import blake3_id, compute_file_id

from aletheia_forensis.toolchain.build import build_toolchain_manifest
from aletheia_forensis.toolchain.persist import persist_toolchain_manifest

from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot  # type: ignore
from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot  # type: ignore
from aletheia_forensis.evidence.object import persist_evidence_object_immutable  # type: ignore

from aletheia_forensis.dupe_mislabel.duplicate_object import build_duplicate_object  # type: ignore
from aletheia_forensis.dupe_mislabel.duplicate_cluster import build_duplicate_clusters  # type: ignore


VIDEO_SUFFIXES = {".mkv", ".mp4", ".avi", ".mov", ".m4v", ".wmv", ".webm"}


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def _list_video_files(root: Path) -> List[Path]:
    root = root.resolve()
    out: List[Path] = []
    for p in root.rglob("*"):
        if p.is_file() and p.suffix.lower() in VIDEO_SUFFIXES:
            out.append(p)
    out.sort(key=lambda x: x.as_posix())
    return out


def _make_run_id(material: Dict[str, Any]) -> str:
    payload = b"RunIndex:v1\n" + canonical_json_bytes(material) + b"\n"
    return blake3_id(payload)


def _default_policy_stub() -> Dict[str, Any]:
    # Replace with a real policy JSON via --policy-json when ready.
    return {"schema_version": "PolicySnapshotSchema:1", "settings": {}}


def _resolve_quality_runner() -> Callable[..., Any]:
    """
    Resolve the quality snapshot runner callable from aletheia_forensis.runners.quality_snapshot
    without assuming a specific exported name.
    """
    modname = "aletheia_forensis.runners.quality_snapshot"
    m = __import__(modname, fromlist=["*"])

    public = {k: v for k, v in m.__dict__.items() if not k.startswith("_")}
    candidates: List[Callable[..., Any]] = []

    # Prefer run_* containing both "quality" and "snapshot"
    for name, obj in public.items():
        if callable(obj):
            lname = name.lower()
            if lname.startswith("run_") and ("quality" in lname) and ("snapshot" in lname):
                candidates.append(obj)

    # Otherwise any run_*
    if not candidates:
        for name, obj in public.items():
            if callable(obj) and name.lower().startswith("run_"):
                candidates.append(obj)

    # Otherwise try main-like
    if not candidates:
        for nm in ("main", "run", "runner"):
            obj = public.get(nm)
            if callable(obj):
                candidates.append(obj)

    if len(candidates) == 1:
        return candidates[0]

    if len(candidates) > 1:
        # Prefer the one with the most parameters (usually the orchestrator)
        candidates.sort(key=lambda f: len(inspect.signature(f).parameters), reverse=True)
        return candidates[0]

    avail = sorted(public.keys())
    raise ImportError(
        f"Could not resolve quality snapshot runner in {modname}. Available symbols: {avail}"
    )


def _resolve_evidence_object_builder() -> Callable[..., Any]:
    """
    Resolve an EvidenceObject builder without assuming a specific API name.

    Tries, in order:
      1) EvidenceObject.from_file (classmethod)
      2) evidence.object.build_* function
      3) evidence.object.make_* function

    Returns a callable that can be invoked with keyword args.
    """
    modname = "aletheia_forensis.evidence.object"
    m = __import__(modname, fromlist=["*"])
    public = {k: v for k, v in m.__dict__.items() if not k.startswith("_")}

    # 1) EvidenceObject.from_file
    EvidenceObject = public.get("EvidenceObject")
    if EvidenceObject is not None and hasattr(EvidenceObject, "from_file"):
        fn = getattr(EvidenceObject, "from_file")
        if callable(fn):
            return fn

    # 2) build_* candidates
    build_candidates: List[Callable[..., Any]] = []
    for name, obj in public.items():
        if callable(obj):
            lname = name.lower()
            if lname.startswith("build_") and ("evidence" in lname) and ("object" in lname):
                build_candidates.append(obj)

    # 3) make_* candidates
    if not build_candidates:
        for name, obj in public.items():
            if callable(obj):
                lname = name.lower()
                if lname.startswith("make_") and ("evidence" in lname) and ("object" in lname):
                    build_candidates.append(obj)

    if len(build_candidates) == 1:
        return build_candidates[0]

    if len(build_candidates) > 1:
        build_candidates.sort(key=lambda f: len(inspect.signature(f).parameters), reverse=True)
        return build_candidates[0]

    avail = sorted(public.keys())
    raise ImportError(
        f"Could not resolve EvidenceObject builder in {modname}. Available symbols: {avail}"
    )


def _call_with_supported_kwargs(fn: Callable[..., Any], **kwargs: Any) -> Any:
    """
    Call a function with only the kwargs it supports (by signature).
    Hard-fails if no kwargs match (meaning we guessed wrong or signature is unexpected).
    """
    sig = inspect.signature(fn)
    accepted = set(sig.parameters.keys())

    filtered = {k: v for k, v in kwargs.items() if k in accepted}
    if not filtered:
        raise RuntimeError(
            f"Callable {getattr(fn, '__name__', repr(fn))} has unexpected signature: {sig}. "
            f"Provided keys: {sorted(kwargs.keys())}"
        )
    return fn(**filtered)


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(prog="aletheia_forensis.run_library")
    ap.add_argument("--root", required=True, help="Root directory of the library to analyze (read-only).")
    ap.add_argument("--evidence-store", default="evidence_store", help="Evidence store dir (default: ./evidence_store).")
    ap.add_argument("--work-dir", default="work", help="Work dir for run outputs (default: ./work).")
    ap.add_argument("--policy-json", default=None, help="Optional path to policy snapshot JSON.")
    ap.add_argument(
        "--tool",
        action="append",
        default=[],
        help="Tool entry: name,version,binary_hash[,config_hash]. Repeatable.",
    )
    args = ap.parse_args(argv)

    lib_root = Path(args.root).resolve()
    if not lib_root.exists() or not lib_root.is_dir():
        raise SystemExit(f"--root must be an existing directory: {lib_root}")

    evidence_store = Path(args.evidence_store).resolve()
    work_dir = Path(args.work_dir).resolve()

    # 1) Policy snapshot
    if args.policy_json:
        policy_obj = json.loads(Path(args.policy_json).read_text(encoding="utf-8"))
    else:
        policy_obj = _default_policy_stub()

    policy_schema_version = policy_obj.get("schema_version", "PolicySnapshotSchema:1")

    policy_snapshot_id = persist_policy_snapshot(
        root_config_dir=Path("config"),
        schema_version=policy_schema_version,
        policy_obj=policy_obj,
    )

    # 2) Toolchain manifest
    tools: List[Dict[str, Any]] = []
    for item in args.tool:
        parts = [p.strip() for p in item.split(",")]
        if len(parts) not in (3, 4):
            raise SystemExit("--tool must be: name,version,binary_hash[,config_hash]")
        t: Dict[str, Any] = {"name": parts[0], "version_string": parts[1], "binary_hash": parts[2]}
        t["config_hash"] = parts[3] if len(parts) == 4 else None
        tools.append(t)

    if not tools:
        # Placeholder entry; replace with real hashes when you wire tool hashing.
        tools = [
            {
                "name": "ffprobe",
                "version_string": "unknown",
                "binary_hash": "blake3:" + ("0" * 64),
                "config_hash": None,
            }
        ]

    toolchain_manifest = build_toolchain_manifest(policy_snapshot_id=policy_snapshot_id, tools=tools)
    toolchain_manifest_path = persist_toolchain_manifest(
        root_evidence_dir=evidence_store,
        toolchain_manifest=toolchain_manifest,
    )
    toolchain_manifest_id = toolchain_manifest["toolchain_manifest_id"]

    # 3) Enumerate files
    files = _list_video_files(lib_root)
    if not files:
        raise SystemExit(f"No video files found under: {lib_root}")

    # 4) Evidence snapshot files list (authoritative file_id == file_hash)
    file_entries: List[Tuple[str, int]] = []
    for p in files:
        fid, size = compute_file_id(p)
        file_entries.append((fid, size))

    # 5) Evidence snapshot
    evidence_snapshot = persist_evidence_snapshot(
        root_evidence_dir=evidence_store,
        policy_snapshot_id=policy_snapshot_id,
        extractors=[],
        files=file_entries,
    )
    evidence_snapshot_id = evidence_snapshot["evidence_snapshot_id"]

    # 6) Evidence objects
    evidence_object_builder = _resolve_evidence_object_builder()
    evidence_object_ids: List[str] = []

    for p in files:
        eo = _call_with_supported_kwargs(
            evidence_object_builder,
            path=p,
            file_path=p,
            policy_snapshot_id=policy_snapshot_id,
            evidence_snapshot_id=evidence_snapshot_id,
            toolchain_manifest_id=toolchain_manifest_id,
        )

        persist_evidence_object_immutable(
            root_evidence_dir=evidence_store,
            evidence_object=eo,
        )

        # Try common attribute / dict shapes
        eo_id = getattr(eo, "evidence_object_id", None)
        if eo_id is None and isinstance(eo, dict):
            eo_id = eo.get("evidence_object_id")

        if not isinstance(eo_id, str):
            raise RuntimeError(
                "Could not determine evidence_object_id from built EvidenceObject. "
                f"type={type(eo)} keys={(list(eo.keys()) if isinstance(eo, dict) else 'n/a')}"
            )

        evidence_object_ids.append(eo_id)

    # 7) Quality runner
    quality_runner = _resolve_quality_runner()
    quality_paths = _call_with_supported_kwargs(
        quality_runner,
        root_evidence_dir=evidence_store,
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
    )

    # 8) Duplicate clustering
    duplicate_objs = [
        build_duplicate_object(
            policy_snapshot_id=policy_snapshot_id,
            evidence_snapshot_id=evidence_snapshot_id,
            toolchain_manifest_id=toolchain_manifest_id,
            evidence_object_id=eo_id,
        )
        for eo_id in evidence_object_ids
    ]

    clusters = build_duplicate_clusters(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
        duplicates=duplicate_objs,
    )
    duplicate_cluster_ids = [c["duplicate_cluster_id"] for c in clusters]

    # 9) Run index output
    run_core = {
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "evidence_snapshot_id": evidence_snapshot_id,
        "library_root": str(lib_root),
        "file_count": len(files),
    }
    run_id = _make_run_id(run_core)

    run_dir = work_dir / "runs" / run_id
    run_dir.mkdir(parents=True, exist_ok=True)

    run_index = {
        "schema_version": "RunIndexSchema:1",
        "run_id": run_id,
        "created_utc": _utc_now_iso(),
        "run_core": run_core,
        "toolchain_manifest_path": str(toolchain_manifest_path),
        "evidence_object_ids": evidence_object_ids,
        "quality_object_paths": [str(p) for p in (quality_paths or [])],
        "duplicate_cluster_ids": duplicate_cluster_ids,
    }
    (run_dir / "run_index.json").write_bytes(canonical_json_bytes(run_index))

    print("RUN_OK")
    print(f"run_id: {run_id}")
    print(f"run_dir: {run_dir}")
    print(f"policy_snapshot_id: {policy_snapshot_id}")
    print(f"toolchain_manifest_id: {toolchain_manifest_id}")
    print(f"evidence_snapshot_id: {evidence_snapshot_id}")
    print(f"files: {len(files)}")
    print(f"evidence_objects: {len(evidence_object_ids)}")
    print(f"quality_objects: {len(quality_paths or [])}")
    print(f"duplicate_clusters: {len(duplicate_cluster_ids)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

```

## Payload 2

- Message: `075144b8-e7dc-40d4-9010-569acc834dca` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
./work/bin/run_both.sh

```

## Payload 3

- Message: `155771ce-52c9-4670-8b44-0459bf27765d` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `s/evidence/gap.py`
- Redactions: 0

```text
src/aletheia_forensis/toolchain/
  __init__.py
  schema.py
  manifest.py
  validate.py
  persist.py
  schemas/toolchain_manifest.schema.json

```

## Payload 4

- Message: `155771ce-52c9-4670-8b44-0459bf27765d` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/run_library.py`
- Redactions: 0

```bash
rg -n "platform_fingerprint|uname|platform\.|os\.uname|sys\.version|binary_hash|version_string" src/aletheia_forensis | head -n 80

```

## Payload 5

- Message: `181e3347-f35b-4a43-8adb-59b85c363872` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m aletheia_forensis.run_library \
  --root "/path/to/Movies" \
  --policy-snapshot-id "blake3:..." \
  --out-root "./work/runs"

```

## Payload 6

- Message: `181e3347-f35b-4a43-8adb-59b85c363872` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `run_index.json`
- Redactions: 0

```bash
rg -n "toolchain_manifest" src/aletheia_forensis | head -n 50
find src/aletheia_forensis -maxdepth 2 -type d -iname "toolchain*" -print

```

## Payload 7

- Message: `18d73eab-4321-4ab6-b457-e5bc8a1e926a` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_toolchain_manifest_id.py`
- Redactions: 0

```python
from __future__ import annotations

from aletheia_forensis.ids.primitives import compute_toolchain_manifest_id


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def test_toolchain_manifest_id_ignores_created_utc_and_is_deterministic():
    core = {
        "schema_version": "ToolchainManifestSchema:1",
        "policy_snapshot_id": _fake_id("p"),
        "platform_fingerprint": {"os": "Linux", "kernel": "k", "arch": "x86_64"},
        "tools": [
            {"name": "ffprobe", "version_string": "1", "binary_hash": _fake_id("b"), "config_hash": None},
        ],
    }

    ida = compute_toolchain_manifest_id(core)
    idb = compute_toolchain_manifest_id(dict(core))  # same content
    assert ida == idb

    # created_utc isn't part of core; if a caller mistakenly adds it, id should change
    # (this test guards against accidentally including created_utc in core_for_id elsewhere)
    core_with_ts = dict(core)
    core_with_ts["created_utc"] = "2026-01-31T00:00:00Z"
    assert compute_toolchain_manifest_id(core_with_ts) != ida

```

## Payload 8

- Message: `18d73eab-4321-4ab6-b457-e5bc8a1e926a` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_toolchain_manifest_schema_v1.py`
- Redactions: 0

```python
from __future__ import annotations

import pytest

from aletheia_forensis.toolchain.build import build_toolchain_manifest
from aletheia_forensis.toolchain.validate import validate_toolchain_manifest_strict, ToolchainManifestValidationError


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def test_toolchain_manifest_strict_validate_accepts_valid_manifest():
    m = build_toolchain_manifest(
        policy_snapshot_id=_fake_id("p"),
        tools=[{"name": "ffprobe", "version_string": "1", "binary_hash": _fake_id("b"), "config_hash": None}],
        platform_fp={"os": "Linux", "kernel": "k", "arch": "x86_64"},
        created_utc="2026-01-31T00:00:00Z",
    )
    validate_toolchain_manifest_strict(m)


def test_toolchain_manifest_strict_validate_rejects_unknown_schema_version():
    m = {
        "schema_version": "ToolchainManifestSchema:999",
        "toolchain_manifest_id": _fake_id("t"),
        "created_utc": "2026-01-31T00:00:00Z",
        "platform_fingerprint": {"os": "Linux", "kernel": "k", "arch": "x86_64"},
        "tools": [{"name": "ffprobe", "version_string": "1", "binary_hash": _fake_id("b"), "config_hash": None}],
        "policy_snapshot_id": _fake_id("p"),
    }
    with pytest.raises(ToolchainManifestValidationError):
        validate_toolchain_manifest_strict(m)

```

## Payload 9

- Message: `18d73eab-4321-4ab6-b457-e5bc8a1e926a` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_toolchain_manifest_persist.py`
- Redactions: 0

```python
from __future__ import annotations

from pathlib import Path
import tempfile

import pytest

from aletheia_forensis.toolchain.build import build_toolchain_manifest
from aletheia_forensis.toolchain.persist import persist_toolchain_manifest, ToolchainManifestPersistError


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def test_toolchain_manifest_persist_write_once_and_idempotent():
    m = build_toolchain_manifest(
        policy_snapshot_id=_fake_id("p"),
        tools=[{"name": "ffprobe", "version_string": "1", "binary_hash": _fake_id("b"), "config_hash": None}],
        platform_fp={"os": "Linux", "kernel": "k", "arch": "x86_64"},
        created_utc="2026-01-31T00:00:00Z",
    )

    with tempfile.TemporaryDirectory() as td:
        root = Path(td) / "evidence_store"
        p1 = persist_toolchain_manifest(root_evidence_dir=root, toolchain_manifest=m)
        p2 = persist_toolchain_manifest(root_evidence_dir=root, toolchain_manifest=m)
        assert p1 == p2
        assert p1.exists()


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
        persist_toolchain_manifest(root_evidence_dir=root, toolchain_manifest=m1)
        with pytest.raises(ToolchainManifestPersistError):
            persist_toolchain_manifest(root_evidence_dir=root, toolchain_manifest=m2)

```

## Payload 10

- Message: `18d73eab-4321-4ab6-b457-e5bc8a1e926a` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q

```

## Payload 11

- Message: `1afd1660-0d22-4997-84ca-4f3f95317b15` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
git status --porcelain

```

## Payload 12

- Message: `1afd1660-0d22-4997-84ca-4f3f95317b15` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
find src/aletheia_forensis -type f -printf '%TY-%Tm-%Td %TH:%TM %p\n' | sort -r | head -n 40

```

## Payload 13

- Message: `22b4dc53-f26d-4388-9820-f9d21bf1cbf6` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `ids/primitives.py`, `src/aletheia_forensis/ids/primitives.py`
- Redactions: 0

```text
toolchain_manifest_id = blake3("ToolchainManifest:v1\n" + canonical_json(core) + "\n")

```

## Payload 14

- Message: `22b4dc53-f26d-4388-9820-f9d21bf1cbf6` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `src/aletheia_forensis/ids/primitives.py`
- Redactions: 0

```text
src/aletheia_forensis/toolchain/
  __init__.py
  schema.py
  platform.py
  build.py
  validate.py
  persist.py
  schemas/toolchain_manifest.schema.json

```

## Payload 15

- Message: `22b4dc53-f26d-4388-9820-f9d21bf1cbf6` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `test_toolchain_manifest_schema_v1.py`, `test_toolchain_manifest_persist.py`, `src/aletheia_forensis/run_library.py`
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m aletheia_forensis.run_library --root /path/to/library

```

## Payload 16

- Message: `22fb3599-2bf7-4d5b-99a9-ce5b8533a968` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/run_library.py`
- Redactions: 0

```python
from __future__ import annotations

import argparse
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple
import json

from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.ids.primitives import blake3_id

from aletheia_forensis.toolchain.build import build_toolchain_manifest
from aletheia_forensis.toolchain.persist import persist_toolchain_manifest

# Policy snapshot (adjust if your function name differs)
from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot  # type: ignore

# Evidence snapshot + evidence objects (adjust if needed)
from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot  # type: ignore
from aletheia_forensis.evidence.object import EvidenceObject, persist_evidence_object_immutable  # type: ignore

# Quality runner
from aletheia_forensis.runners.quality_snapshot import run_quality_for_evidence_snapshot  # type: ignore

# Dupe/mislabel
from aletheia_forensis.dupe_mislabel.duplicate_object import build_duplicate_object  # type: ignore
from aletheia_forensis.dupe_mislabel.duplicate_cluster import build_duplicate_clusters  # type: ignore
from aletheia_forensis.dupe_mislabel.mislabel_object import build_mislabel_object  # type: ignore
from aletheia_forensis.dupe_mislabel.correction_plan import build_correction_plan  # type: ignore


VIDEO_SUFFIXES = {".mkv", ".mp4", ".avi", ".mov", ".m4v", ".wmv", ".webm"}


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def _list_video_files(root: Path) -> List[Path]:
    root = root.resolve()
    out: List[Path] = []
    for p in root.rglob("*"):
        if p.is_file() and p.suffix.lower() in VIDEO_SUFFIXES:
            out.append(p)
    out.sort(key=lambda x: x.as_posix())
    return out


def _make_run_id(material: Dict[str, Any]) -> str:
    payload = b"RunIndex:v1\n" + canonical_json_bytes(material) + b"\n"
    return blake3_id(payload)


def _default_policy_stub() -> Dict[str, Any]:
    # Replace with your real policy snapshot material when ready.
    return {"schema_version": "PolicySnapshotSchema:1", "settings": {}}


def _try_import_identity_builders():
    """
    Try to discover identity builder + persistence.
    Returns (build_identity_object, persist_identity_object) or (None, None).
    """
    try:
        from aletheia_forensis.identity.build import build_identity_object  # type: ignore
    except Exception:
        return None, None

    # Common candidate locations/names; pick the first that exists.
    persist_fn = None
    try:
        from aletheia_forensis.identity.object import persist_identity_object  # type: ignore
        persist_fn = persist_identity_object
    except Exception:
        pass

    if persist_fn is None:
        try:
            from aletheia_forensis.identity.persist import persist_identity_object  # type: ignore
            persist_fn = persist_identity_object
        except Exception:
            pass

    if persist_fn is None:
        # identity may be build-only right now
        return build_identity_object, None

    return build_identity_object, persist_fn


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(prog="aletheia_forensis.run_library")
    ap.add_argument("--root", required=True, help="Root directory of the movie library to analyze (read-only).")
    ap.add_argument("--evidence-store", default="evidence_store", help="Evidence store directory (default: ./evidence_store).")
    ap.add_argument("--work-dir", default="work", help="Work directory for run outputs (default: ./work).")
    ap.add_argument("--policy-json", default=None, help="Optional path to a policy snapshot JSON file.")
    ap.add_argument("--tool", action="append", default=[], help="Tool entry: name,version,binary_hash[,config_hash]. Repeatable.")

    args = ap.parse_args(argv)

    lib_root = Path(args.root).resolve()
    if not lib_root.exists() or not lib_root.is_dir():
        raise SystemExit(f"--root must be an existing directory: {lib_root}")

    evidence_store = Path(args.evidence_store).resolve()
    work_dir = Path(args.work_dir).resolve()

    # 1) Policy snapshot
    if args.policy_json:
        policy_obj = json.loads(Path(args.policy_json).read_text(encoding="utf-8"))
    else:
        policy_obj = _default_policy_stub()

    policy_snapshot_id = persist_policy_snapshot(
        root_policy_dir=Path("config") / "policies",
        policy_obj=policy_obj,
    )

    # 2) Toolchain manifest
    tools: List[Dict[str, Any]] = []
    for item in args.tool:
        parts = [p.strip() for p in item.split(",")]
        if len(parts) not in (3, 4):
            raise SystemExit("--tool must be: name,version,binary_hash[,config_hash]")
        t: Dict[str, Any] = {"name": parts[0], "version_string": parts[1], "binary_hash": parts[2]}
        t["config_hash"] = parts[3] if len(parts) == 4 else None
        tools.append(t)

    if not tools:
        tools = [{"name": "ffprobe", "version_string": "unknown", "binary_hash": "blake3:" + ("0" * 64), "config_hash": None}]

    toolchain_manifest = build_toolchain_manifest(policy_snapshot_id=policy_snapshot_id, tools=tools)
    toolchain_manifest_path = persist_toolchain_manifest(root_evidence_dir=evidence_store, toolchain_manifest=toolchain_manifest)
    toolchain_manifest_id = toolchain_manifest["toolchain_manifest_id"]

    # 3) Enumerate files
    files = _list_video_files(lib_root)
    if not files:
        raise SystemExit(f"No video files found under: {lib_root}")

    # 4) Evidence snapshot
    evidence_snapshot = persist_evidence_snapshot(
        root_evidence_dir=evidence_store,
        policy_snapshot_id=policy_snapshot_id,
        extractors=[],
        files=[],
    )
    evidence_snapshot_id = evidence_snapshot["evidence_snapshot_id"]

    # 5) Evidence objects
    evidence_object_ids: List[str] = []
    for p in files:
        # You may need to adjust this to match your EvidenceObject API.
        eo = EvidenceObject.from_file(  # type: ignore[attr-defined]
            path=p,
            policy_snapshot_id=policy_snapshot_id,
            evidence_snapshot_id=evidence_snapshot_id,
            toolchain_manifest_id=toolchain_manifest_id,
        )
        persist_evidence_object_immutable(root_evidence_dir=evidence_store, evidence_object=eo)
        evidence_object_ids.append(eo.evidence_object_id)  # type: ignore[attr-defined]

    # 6) Quality
    quality_paths = run_quality_for_evidence_snapshot(
        root_evidence_dir=evidence_store,
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
    )

    # 7) Duplicate clustering
    duplicate_objs = [
        build_duplicate_object(
            policy_snapshot_id=policy_snapshot_id,
            evidence_snapshot_id=evidence_snapshot_id,
            toolchain_manifest_id=toolchain_manifest_id,
            evidence_object_id=eo_id,
        )
        for eo_id in evidence_object_ids
    ]

    clusters = build_duplicate_clusters(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
        duplicates=duplicate_objs,
    )
    duplicate_cluster_ids = [c["duplicate_cluster_id"] for c in clusters]

    # 8) Identity + Mislabel + Plans (optional)
    build_identity_object, persist_identity_object = _try_import_identity_builders()
    identity_object_ids: List[str] = []
    mislabel_object_ids: List[str] = []
    correction_plan_ids: List[str] = []

    if build_identity_object is None:
        print("IDENTITY_SKIPPED: identity builder not available; mislabel + correction plans will be skipped.")
    else:
        # Minimal identity loop; adjust args to match your identity builder contract.
        # If persist isn't available, we still produce objects for downstream (if needed),
        # but do not write them to evidence_store.
        identity_objs = []
        for eo_id in evidence_object_ids:
            ident = build_identity_object(
                policy_snapshot_id=policy_snapshot_id,
                evidence_snapshot_id=evidence_snapshot_id,
                toolchain_manifest_id=toolchain_manifest_id,
                evidence_object_id=eo_id,
            )
            identity_objs.append(ident)

            if isinstance(ident, dict) and "identity_object_id" in ident:
                identity_object_ids.append(ident["identity_object_id"])

            if persist_identity_object is not None:
                persist_identity_object(root_evidence_dir=evidence_store, identity_object=ident)

        # Mislabel objects
        mislabels = []
        for ident in identity_objs:
            if isinstance(ident, dict) and "identity_object_id" in ident:
                io_id = ident["identity_object_id"]
            else:
                continue
            mis = build_mislabel_object(
                policy_snapshot_id=policy_snapshot_id,
                evidence_snapshot_id=evidence_snapshot_id,
                toolchain_manifest_id=toolchain_manifest_id,
                identity_object_id=io_id,
            )
            mislabels.append(mis)
            mislabel_object_ids.append(mis["mislabel_object_id"])

        # Correction plans
        plans = []
        for cluster in clusters:
            plan = build_correction_plan(
                policy_snapshot_id=policy_snapshot_id,
                evidence_snapshot_id=evidence_snapshot_id,
                toolchain_manifest_id=toolchain_manifest_id,
                duplicate_cluster=cluster,
                mislabels=mislabels,
            )
            plans.append(plan)
            correction_plan_ids.append(plan["correction_plan_id"])

    # 9) Run index output
    run_core = {
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "evidence_snapshot_id": evidence_snapshot_id,
        "library_root": str(lib_root),
        "file_count": len(files),
    }
    run_id = _make_run_id(run_core)

    run_dir = work_dir / "runs" / run_id
    run_dir.mkdir(parents=True, exist_ok=True)

    run_index = {
        "schema_version": "RunIndexSchema:1",
        "run_id": run_id,
        "created_utc": _utc_now_iso(),
        "run_core": run_core,
        "toolchain_manifest_path": str(toolchain_manifest_path),
        "evidence_object_ids": evidence_object_ids,
        "identity_object_ids": identity_object_ids,
        "quality_object_paths": [str(p) for p in quality_paths],
        "duplicate_cluster_ids": duplicate_cluster_ids,
        "mislabel_object_ids": mislabel_object_ids,
        "correction_plan_ids": correction_plan_ids,
    }
    (run_dir / "run_index.json").write_bytes(canonical_json_bytes(run_index))

    print("RUN_OK")
    print(f"run_id: {run_id}")
    print(f"run_dir: {run_dir}")
    print(f"policy_snapshot_id: {policy_snapshot_id}")
    print(f"toolchain_manifest_id: {toolchain_manifest_id}")
    print(f"evidence_snapshot_id: {evidence_snapshot_id}")
    print(f"files: {len(files)}")
    print(f"evidence_objects: {len(evidence_object_ids)}")
    print(f"identity_objects: {len(identity_object_ids)}")
    print(f"quality_objects: {len(quality_paths)}")
    print(f"duplicate_clusters: {len(duplicate_cluster_ids)}")
    print(f"mislabels: {len(mislabel_object_ids)}")
    print(f"correction_plans: {len(correction_plan_ids)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

```

## Payload 17

- Message: `22fb3599-2bf7-4d5b-99a9-ce5b8533a968` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m aletheia_forensis.run_library --root /path/to/movies

```

## Payload 18

- Message: `3021f97b-ea25-40e0-8fa2-94336678cd89` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `aletheia_forensis/runners/library_run.py`, `pyproject.toml`, `src/aletheia_forensis/cli_run_library.py`
- Redactions: 0

```bash
  PYTHONPATH=src .venv/bin/python -m aletheia_forensis.cli_run_library --root /path/to/movies
  
```

## Payload 19

- Message: `3021f97b-ea25-40e0-8fa2-94336678cd89` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `brary.py`, `pyproject.toml`, `setup.py`
- Redactions: 0

```bash
ls -la
find . -maxdepth 2 -type f -iname "setup.py" -o -iname "setup.cfg" -o -iname "pyproject.toml"

```

## Payload 20

- Message: `372222b7-9a7b-4d23-a4d0-26165f400345` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
run_library_scan(
    library_paths,
    policy_snapshot_id,
):
    create toolchain_manifest
    enumerate video files
    build evidence snapshot
    run identity snapshot
    run quality snapshot
    run duplicate/mislabel snapshot
    emit run summary

```

## Payload 21

- Message: `40f9334f-24ba-467d-a56d-deb7eee10e11` (assistant, channel final)
- Language: `text`
- Nearby path hints: none
- Redactions: 0

```text
PROJECT: Aletheia Forensis
CHAT ROLE: PROJECT INDEX / GOVERNANCE COORDINATION (c)
DATE: 2026-02-01
TIMEZONE: America/Phoenix

NON-NEGOTIABLE RULES FOR THIS CHAT
- This chat coordinates work only.
- NO subsystem design changes are permitted here.
- NO implementation work is performed here.
- If something must change design-wise: STOP and escalate to the relevant frozen design chat, then return here.
- Full-file replacement only (no patch blocks). User does NOT edit. Assistant must provide complete replacement files when fixes are required.

────────────────────────────────────────
PROJECT CHARTER (AUTHORITATIVE – DO NOT MODIFY) 🎬
────────────────────────────────────────
Purpose

Aletheia Forensis defines and enforces truth, quality, and correctness for a personal movie library. Its purpose is to:

determine what each video file actually contains

detect and explain errors (mislabels, duplicates, inferior versions)

rank versions by objective playback quality

produce trusted, reviewable outputs, including a complete movie archive list

The system analyzes, explains, and proposes — it never silently acts.

Primary Objectives (priority order)
Establish truth

What movie does each file represent?

Is it mislabeled?

Is it duplicate content?

Enforce correctness

Duplicate content under different names is always an error

Mislabeling must be identified and explained

Assess quality

Quality is objective, explainable, and evidence-based

Visual quality dominates, audio second

Protect data

Read-only by default

No destructive actions without explicit human approval

All actions reversible

Produce trusted outputs

QC reports

Proposed correction plans (dry-run)

Canonical movie archive list

Core Principles (non-negotiable)

Determinism

Evidence over assumption

Safety by design

Human authority

Silence/refusal is preferable to being wrong

Evidence Hierarchy (highest to lowest authority)

Local, verifiable evidence (fingerprints, hashes, runtime, streams, observable playback)

Derived local inference

Online evidence (advisory only)

Descriptive metadata (never authoritative)

Conflicting authoritative evidence halts action.

Identity Rules

A movie identity is defined by:

Title

Release year

Cut / edition

Different cuts are always separate identities.

Quality Rules (locked)

Quality is objective playback quality

Visual > Audio > Evidence Completeness

Any lack of evidence lowers score

Ambiguity is a negative signal

Playback Quality (PQ) is monotonic

Evidence Completeness (EC) may change as evidence is added

Final Constraint

When unsure, the system must stop.

END PROJECT CHARTER
────────────────────────────────────────

GLOBAL GOVERNANCE (LOCKED; APPLIES TO ALL SUBSYSTEMS)
1) Determinism envelope: outputs deterministic iff all identical:
   - file_hash/file_bytes (authoritative)
   - extractor_binary_hash
   - extractor_config_hash
   - schema_version
   - policy_snapshot_id
   - evidence_snapshot_id
   - toolchain_manifest_id
   - model_hash (if used)
   - advisory_retrieval_set_id (if referenced)
   Any change => new evaluation => new artifact IDs.

2) Evidence snapshot binding required:
   Every persisted artifact must reference immutable evidence_snapshot_id and policy_snapshot_id.

3) Schema compatibility & version enforcement:
   Unknown/unsupported schema_version => HARD FAIL.

4) Stop-state algebra is authoritative and exclusive:
   RESOLVED, UNKNOWN, UNKNOWN_PENDING, BLOCKED_HUMAN, CONFLICT, HALT_CONFLICT, HALT_STRUCTURAL
   No aliases or new states permitted.

5) Authoritative vs descriptive boundary:
   Filenames/folders/tags are NEVER authoritative and cannot drive decisions.

6) Advisory outputs are strictly non-authoritative:
   Advisory data may only explain/display; it must never influence decisions, comparisons, or stop-state transitions.

7) Toolchain Manifest is mandatory for any run producing persisted artifacts:
   - toolchain_manifest_id
   - created_utc
   - platform_fingerprint (OS/kernel/arch)
   - tools[] {name, version_string, binary_hash, config_hash (if any)}
   - policy_snapshot_id
   All persisted artifacts must reference toolchain_manifest_id.
   Missing manifest => HARD FAIL.

IMPLEMENTATION WORKFLOW (MANDATORY)
- All implementation occurs in dedicated implementation chats (e.g., 5b, 7b, etc.)
- Each implementation chat starts with:
  - current repository tree
  - current code state
  - immediate goal
- No design changes during implementation.
- If implementation reveals design defect: STOP → escalate to frozen design chat → explicit amendment → resume.

────────────────────────────────────────
CURRENT REPO RUNTIME ANCHOR (AUTHORITATIVE FOR START OF CHAT c)
────────────────────────────────────────
User-provided tree snapshot (most recent pasted in this conversation):

(tree -a -L 5 src/aletheia_forensis)

core/, dev_smoke.py, dev_smoke_quality.py,
dupe_mislabel/, evidence/, identity/, ids/, policy/, provenance/,
quality/, run_library.py, runners/, schema/, storage/, tests/, toolchain/, util/

NOTE: No archive/ module appears in this pasted tree snapshot.
If archive/naming exists elsewhere, it MUST be re-confirmed in implementation context.

────────────────────────────────────────
WHAT IS DONE (IMPLEMENTATION COMPLETE; GOVERNANCE-ENFORCED; TESTS PASS)
────────────────────────────────────────
Subsystem 1 — Evidence & Fingerprinting
- EvidenceSnapshot persistence + EvidenceObject persistence
- Deterministic hashing, provenance, snapshot binding
- Tests: passing

Subsystem 2 — Identity Resolution & Cut Logic
- IdentityObject build + strict schema validation
- Deterministic identity IDs and invariants
- Tests: passing

Subsystem 3 — Quality Assessment (PQ/EC)
- QualityObject build + compare + persist (write-once/idempotent)
- Snapshot runner exists under runners/quality_snapshot.py
- Tests: passing

Subsystem 4 — Duplicate & Mislabel Detection
- DuplicateObject, DuplicateCluster, MislabelObject, CorrectionPlan implemented and hardened
- Determinism + invariants + negative tests pass

Subsystem 5 — Safety / Dry-Run / Human Approval
- safety foundations + evaluator + schemas + validation + tests (per prior project memory)
- Enforcement: no silent execution, approval gating

Subsystem 6 — Termination & Governance Layer
- Implemented under src/aletheia_forensis/termination/ (per project memory)
- Enforces terminal outcomes, determinism envelope, stop-states, non-bypassable termination

Toolchain Manifest infrastructure
- Implemented under src/aletheia_forensis/toolchain/
- ToolchainManifest schema + build + validate + persist (write-once/idempotent)
- Tests: passing

Operational scan runner exists
- src/aletheia_forensis/run_library.py
- Proven working scan start + progress printing (user tested on Movies; stopped early due to time)

────────────────────────────────────────
WHAT IS NOT DONE (REQUIRED BEFORE “FINISHED PRODUCT” CLAIMS)
────────────────────────────────────────

A) Subsystem 7 — Content Filtering & Editing Engine (implementation missing)
- Any actual file operations beyond proposal require this contract to exist cleanly OR a minimal executor strictly gated by Subsystem 5 approvals.

B) Subsystem 8 — Advisory Intelligence Layer (implementation missing)
- Optional for v1 “works”, but required if the product promises advisory enrichment.
- Must remain non-authoritative by governance.

C) Archive / Naming / Catalog Output (as stated in charter) MUST exist somewhere
- Charter promises a “complete movie archive list” and naming outputs.
- Current pasted tree snapshot does NOT show archive/ modules.
- If archive subsystem exists in repo outside this tree snapshot, it must be re-verified and wired into the run output path.
- If it does not exist, it is REQUIRED work (presentation layer + deterministic naming + catalog generator), but MUST NOT affect decisions.

D) End-to-end “approve then execute” workflow must be verified
- The system can scan and propose.
- To claim “executes fixes”, we must confirm:
  - a Plan artifact exists
  - an Approval artifact exists
  - an Executor exists that refuses to run without approval + scope lock
  - all operations are reversible OR explicitly constrained by governance

────────────────────────────────────────
IMMEDIATE NEXT ACTION (FOR CHAT c COORDINATION)
────────────────────────────────────────
Goal: Decide the next implementation chat and single target:

Option 1 (recommended next): Validate/complete the approve→execute pipeline end-to-end
- Confirm existence of Plan/Approval artifacts + executor entrypoint
- Wire run_library output into Plan generation (dry-run), then approval gating, then execution

Option 2: Implement missing Subsystem 7 (editing/execution engine) if not already present

Option 3: Implement Archive/Naming/Catalog generator if not already present in repo

This chat (Project Index c) only coordinates and points to the correct implementation chat.

END HANDOFF BLOCK

```

## Payload 22

- Message: `40f9334f-24ba-467d-a56d-deb7eee10e11` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q
tree -a -L 5 src/aletheia_forensis

```

## Payload 23

- Message: `45620983-4cbc-46ab-bf44-cf3b6848439d` (assistant, channel final)
- Language: `text`
- Nearby path hints: none
- Redactions: 0

```text
{Title} ({Year}) [{VideoQuality}] [{AudioQuality}]

```

## Payload 24

- Message: `45620983-4cbc-46ab-bf44-cf3b6848439d` (assistant, channel final)
- Language: `json`
- Nearby path hints: none
- Redactions: 0

```json
{
  "schema_version": "NamingTemplateSchema:1",
  "components": [
    { "field": "title" },
    { "literal": " (" },
    { "field": "year" },
    { "literal": ")" },
    { "optional": [
        { "literal": " [" },
        { "field": "pq_level" },
        { "literal": "]" }
    ]}
  ]
}

```

## Payload 25

- Message: `45620983-4cbc-46ab-bf44-cf3b6848439d` (assistant, channel final)
- Language: `json`
- Nearby path hints: none
- Redactions: 0

```json
{
  "optional": [
    { "field": "audio_codec" },
    { "literal": " " },
    { "field": "channels" }
  ]
}

```

## Payload 26

- Message: `46df7cfd-aa73-4109-b11a-695ffaae6826` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/run_library.py`
- Redactions: 0

```python
from __future__ import annotations

import argparse
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Callable, Tuple
import inspect
import json
import sys
import time

from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.ids.primitives import blake3_id, compute_file_id

from aletheia_forensis.toolchain.build import build_toolchain_manifest
from aletheia_forensis.toolchain.persist import persist_toolchain_manifest

from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot  # type: ignore
from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot  # type: ignore
from aletheia_forensis.evidence.object import persist_evidence_object_immutable  # type: ignore

from aletheia_forensis.dupe_mislabel.duplicate_object import build_duplicate_object  # type: ignore
from aletheia_forensis.dupe_mislabel.duplicate_cluster import build_duplicate_clusters  # type: ignore


VIDEO_SUFFIXES = {".mkv", ".mp4", ".avi", ".mov", ".m4v", ".wmv", ".webm"}


# ----------------------------
# Progress / UX helpers
# ----------------------------

_SPINNER = ["|", "/", "-", "\\"]


def _eprint(msg: str) -> None:
    print(msg, file=sys.stderr, flush=True)


def _truncate_middle(s: str, max_len: int = 110) -> str:
    if len(s) <= max_len:
        return s
    keep = max_len - 5
    left = keep // 2
    right = keep - left
    return s[:left] + " ... " + s[-right:]


def _progress_line(stage: str, i: int, n: int, item: str, tick: int) -> None:
    pct = (100.0 * i / n) if n else 100.0
    spin = _SPINNER[tick % len(_SPINNER)]
    line = f"[{i:>6}/{n:<6}] ({pct:6.2f}%) {spin} {stage}: {_truncate_middle(item)}"
    # overwrite same line
    sys.stderr.write("\r" + line + " " * 8)
    sys.stderr.flush()


def _progress_done() -> None:
    sys.stderr.write("\n")
    sys.stderr.flush()


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def _list_video_files(root: Path) -> List[Path]:
    root = root.resolve()
    out: List[Path] = []
    for p in root.rglob("*"):
        if p.is_file() and p.suffix.lower() in VIDEO_SUFFIXES:
            out.append(p)
    out.sort(key=lambda x: x.as_posix())
    return out


def _make_run_id(material: Dict[str, Any]) -> str:
    payload = b"RunIndex:v1\n" + canonical_json_bytes(material) + b"\n"
    return blake3_id(payload)


def _default_policy_stub() -> Dict[str, Any]:
    return {"schema_version": "PolicySnapshotSchema:1", "settings": {}}


def _extract_id(x: Any, *, key: str) -> str:
    """
    Extract a blake3:<hex> ID from common return shapes:
      - direct string
      - dict with key
      - object with attribute key
    """
    if isinstance(x, str):
        return x
    if isinstance(x, dict) and isinstance(x.get(key), str):
        return x[key]
    v = getattr(x, key, None)
    if isinstance(v, str):
        return v
    raise TypeError(f"Could not extract {key!r} from {type(x).__name__}: {x!r}")


def _resolve_quality_runner() -> Callable[..., Any]:
    modname = "aletheia_forensis.runners.quality_snapshot"
    m = __import__(modname, fromlist=["*"])

    public = {k: v for k, v in m.__dict__.items() if not k.startswith("_")}
    candidates: List[Callable[..., Any]] = []

    for name, obj in public.items():
        if callable(obj):
            lname = name.lower()
            if lname.startswith("run_") and ("quality" in lname) and ("snapshot" in lname):
                candidates.append(obj)

    if not candidates:
        for name, obj in public.items():
            if callable(obj) and name.lower().startswith("run_"):
                candidates.append(obj)

    if not candidates:
        for nm in ("main", "run", "runner"):
            obj = public.get(nm)
            if callable(obj):
                candidates.append(obj)

    if len(candidates) == 1:
        return candidates[0]

    if len(candidates) > 1:
        candidates.sort(key=lambda f: len(inspect.signature(f).parameters), reverse=True)
        return candidates[0]

    avail = sorted(public.keys())
    raise ImportError(
        f"Could not resolve quality snapshot runner in {modname}. Available symbols: {avail}"
    )


def _resolve_evidence_object_builder() -> Callable[..., Any]:
    modname = "aletheia_forensis.evidence.object"
    m = __import__(modname, fromlist=["*"])
    public = {k: v for k, v in m.__dict__.items() if not k.startswith("_")}

    EvidenceObject = public.get("EvidenceObject")
    if EvidenceObject is not None and hasattr(EvidenceObject, "from_file"):
        fn = getattr(EvidenceObject, "from_file")
        if callable(fn):
            return fn

    build_candidates: List[Callable[..., Any]] = []
    for name, obj in public.items():
        if callable(obj):
            lname = name.lower()
            if lname.startswith("build_") and ("evidence" in lname) and ("object" in lname):
                build_candidates.append(obj)

    if not build_candidates:
        for name, obj in public.items():
            if callable(obj):
                lname = name.lower()
                if lname.startswith("make_") and ("evidence" in lname) and ("object" in lname):
                    build_candidates.append(obj)

    if len(build_candidates) == 1:
        return build_candidates[0]

    if len(build_candidates) > 1:
        build_candidates.sort(key=lambda f: len(inspect.signature(f).parameters), reverse=True)
        return build_candidates[0]

    avail = sorted(public.keys())
    raise ImportError(
        f"Could not resolve EvidenceObject builder in {modname}. Available symbols: {avail}"
    )


def _call_with_supported_kwargs(fn: Callable[..., Any], **kwargs: Any) -> Any:
    sig = inspect.signature(fn)
    accepted = set(sig.parameters.keys())
    filtered = {k: v for k, v in kwargs.items() if k in accepted}
    if not filtered:
        raise RuntimeError(
            f"Callable {getattr(fn, '__name__', repr(fn))} has unexpected signature: {sig}. "
            f"Provided keys: {sorted(kwargs.keys())}"
        )
    return fn(**filtered)


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(prog="aletheia_forensis.run_library")
    ap.add_argument("--root", required=True, help="Root directory of the library to analyze (read-only).")
    ap.add_argument("--evidence-store", default="evidence_store", help="Evidence store dir (default: ./evidence_store).")
    ap.add_argument("--work-dir", default="work", help="Work dir for run outputs (default: ./work).")
    ap.add_argument("--policy-json", default=None, help="Optional path to policy snapshot JSON.")
    ap.add_argument(
        "--tool",
        action="append",
        default=[],
        help="Tool entry: name,version,binary_hash[,config_hash]. Repeatable.",
    )
    args = ap.parse_args(argv)

    lib_root = Path(args.root).resolve()
    if not lib_root.exists() or not lib_root.is_dir():
        raise SystemExit(f"--root must be an existing directory: {lib_root}")

    evidence_store = Path(args.evidence_store).resolve()
    work_dir = Path(args.work_dir).resolve()

    _eprint(f"== Aletheia Forensis run ==")
    _eprint(f"root: {lib_root}")
    _eprint(f"evidence_store: {evidence_store}")
    _eprint(f"work_dir: {work_dir}")

    # 1) Policy snapshot
    _eprint("== Stage 1/6: policy snapshot ==")
    if args.policy_json:
        policy_obj = json.loads(Path(args.policy_json).read_text(encoding="utf-8"))
    else:
        policy_obj = _default_policy_stub()

    policy_schema_version = policy_obj.get("schema_version", "PolicySnapshotSchema:1")

    policy_record = persist_policy_snapshot(
        root_config_dir=Path("config"),
        schema_version=policy_schema_version,
        policy_obj=policy_obj,
    )
    policy_snapshot_id = _extract_id(policy_record, key="policy_snapshot_id")
    _eprint(f"policy_snapshot_id: {policy_snapshot_id}")

    # 2) Toolchain manifest
    _eprint("== Stage 2/6: toolchain manifest ==")
    tools: List[Dict[str, Any]] = []
    for item in args.tool:
        parts = [p.strip() for p in item.split(",")]
        if len(parts) not in (3, 4):
            raise SystemExit("--tool must be: name,version,binary_hash[,config_hash]")
        t: Dict[str, Any] = {"name": parts[0], "version_string": parts[1], "binary_hash": parts[2]}
        t["config_hash"] = parts[3] if len(parts) == 4 else None
        tools.append(t)

    if not tools:
        tools = [
            {
                "name": "ffprobe",
                "version_string": "unknown",
                "binary_hash": "blake3:" + ("0" * 64),
                "config_hash": None,
            }
        ]

    toolchain_manifest = build_toolchain_manifest(policy_snapshot_id=policy_snapshot_id, tools=tools)
    toolchain_manifest_path = persist_toolchain_manifest(
        root_evidence_dir=evidence_store,
        toolchain_manifest=toolchain_manifest,
    )
    toolchain_manifest_id = toolchain_manifest["toolchain_manifest_id"]
    _eprint(f"toolchain_manifest_id: {toolchain_manifest_id}")
    _eprint(f"toolchain_manifest_path: {toolchain_manifest_path}")

    # 3) Enumerate files
    _eprint("== Stage 3/6: enumerate files ==")
    files = _list_video_files(lib_root)
    if not files:
        raise SystemExit(f"No video files found under: {lib_root}")
    _eprint(f"files_found: {len(files)}")

    # 4) Compute file_ids (hash bytes) for evidence snapshot
    _eprint("== Stage 4/6: hash files for evidence snapshot (file_id == blake3(file_bytes)) ==")
    file_entries: List[Tuple[str, int]] = []
    tick = 0
    t0 = time.time()
    n = len(files)
    for idx, p in enumerate(files, start=1):
        _progress_line("hash", idx, n, p.as_posix(), tick)
        tick += 1
        fid, size = compute_file_id(p)
        file_entries.append((fid, size))
    _progress_done()
    _eprint(f"hash_done: {len(file_entries)} files in {time.time() - t0:.1f}s")

    # 5) Evidence snapshot
    _eprint("== Stage 5/6: persist evidence snapshot ==")
    evidence_snapshot = persist_evidence_snapshot(
        root_evidence_dir=evidence_store,
        policy_snapshot_id=policy_snapshot_id,
        extractors=[],
        files=file_entries,
    )
    evidence_snapshot_id = _extract_id(evidence_snapshot, key="evidence_snapshot_id")
    _eprint(f"evidence_snapshot_id: {evidence_snapshot_id}")

    # 6) Evidence objects + Quality + Dedupe
    _eprint("== Stage 6/6: evidence objects -> quality -> dupe clustering ==")

    _eprint("  - resolving EvidenceObject builder")
    evidence_object_builder = _resolve_evidence_object_builder()

    _eprint("  - building + persisting EvidenceObjects")
    evidence_object_ids: List[str] = []
    tick = 0
    t0 = time.time()
    for idx, p in enumerate(files, start=1):
        _progress_line("evidence", idx, n, p.as_posix(), tick)
        tick += 1
        eo = _call_with_supported_kwargs(
            evidence_object_builder,
            path=p,
            file_path=p,
            policy_snapshot_id=policy_snapshot_id,
            evidence_snapshot_id=evidence_snapshot_id,
            toolchain_manifest_id=toolchain_manifest_id,
        )
        persist_evidence_object_immutable(
            root_evidence_dir=evidence_store,
            evidence_object=eo,
        )

        eo_id = getattr(eo, "evidence_object_id", None)
        if eo_id is None and isinstance(eo, dict):
            eo_id = eo.get("evidence_object_id")

        if not isinstance(eo_id, str):
            _progress_done()
            raise RuntimeError(
                "Could not determine evidence_object_id from built EvidenceObject. "
                f"type={type(eo)} keys={(list(eo.keys()) if isinstance(eo, dict) else 'n/a')}"
            )

        evidence_object_ids.append(eo_id)
    _progress_done()
    _eprint(f"  - evidence_objects_done: {len(evidence_object_ids)} in {time.time() - t0:.1f}s")

    _eprint("  - running quality snapshot runner (this may take a while; progress depends on runner)")
    quality_runner = _resolve_quality_runner()
    quality_paths = _call_with_supported_kwargs(
        quality_runner,
        root_evidence_dir=evidence_store,
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
    )
    qn = len(quality_paths or [])
    _eprint(f"  - quality_done: {qn}")

    _eprint("  - building duplicate objects")
    duplicate_objs = []
    t0 = time.time()
    tick = 0
    dn = len(evidence_object_ids)
    for idx, eo_id in enumerate(evidence_object_ids, start=1):
        _progress_line("dupe_obj", idx, dn, eo_id, tick)
        tick += 1
        duplicate_objs.append(
            build_duplicate_object(
                policy_snapshot_id=policy_snapshot_id,
                evidence_snapshot_id=evidence_snapshot_id,
                toolchain_manifest_id=toolchain_manifest_id,
                evidence_object_id=eo_id,
            )
        )
    _progress_done()
    _eprint(f"  - duplicate_objects_done: {len(duplicate_objs)} in {time.time() - t0:.1f}s")

    _eprint("  - building duplicate clusters")
    clusters = build_duplicate_clusters(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
        duplicates=duplicate_objs,
    )
    duplicate_cluster_ids = [c["duplicate_cluster_id"] for c in clusters]
    _eprint(f"  - duplicate_clusters_done: {len(duplicate_cluster_ids)}")

    # Run index output
    run_core = {
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "evidence_snapshot_id": evidence_snapshot_id,
        "library_root": str(lib_root),
        "file_count": len(files),
    }
    run_id = _make_run_id(run_core)

    run_dir = work_dir / "runs" / run_id
    run_dir.mkdir(parents=True, exist_ok=True)

    run_index = {
        "schema_version": "RunIndexSchema:1",
        "run_id": run_id,
        "created_utc": _utc_now_iso(),
        "run_core": run_core,
        "toolchain_manifest_path": str(toolchain_manifest_path),
        "evidence_object_ids": evidence_object_ids,
        "quality_object_paths": [str(p) for p in (quality_paths or [])],
        "duplicate_cluster_ids": duplicate_cluster_ids,
    }
    (run_dir / "run_index.json").write_bytes(canonical_json_bytes(run_index))

    print("RUN_OK")
    print(f"run_id: {run_id}")
    print(f"run_dir: {run_dir}")
    print(f"policy_snapshot_id: {policy_snapshot_id}")
    print(f"toolchain_manifest_id: {toolchain_manifest_id}")
    print(f"evidence_snapshot_id: {evidence_snapshot_id}")
    print(f"files: {len(files)}")
    print(f"evidence_objects: {len(evidence_object_ids)}")
    print(f"quality_objects: {len(quality_paths or [])}")
    print(f"duplicate_clusters: {len(duplicate_cluster_ids)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

```

## Payload 27

- Message: `628f1625-a240-449c-9472-3d429fe3908b` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `run_library.py`
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m aletheia_forensis.run_library --root /path/to/movies

```

## Payload 28

- Message: `628f1625-a240-449c-9472-3d429fe3908b` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
rg -n "class EvidenceObject|def build_.*evidence|def .*evidence_object" src/aletheia_forensis/evidence/object.py
sed -n '1,220p' src/aletheia_forensis/evidence/object.py

```

## Payload 29

- Message: `628f1625-a240-449c-9472-3d429fe3908b` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/evidence/object.py`, `run_library.py`
- Redactions: 0

```python
eo = EvidenceObject.from_file(...)
persist_evidence_object_immutable(...)

```

## Payload 30

- Message: `6bb00511-6d22-43b4-a598-cb6b2e46ed0b` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/toolchain/__init__.py`
- Redactions: 0

```python
from __future__ import annotations

from .schema import (
    TOOLCHAIN_MANIFEST_SCHEMA_VERSION,
    SUPPORTED_TOOLCHAIN_MANIFEST_SCHEMA_VERSIONS,
)
from .platform import platform_fingerprint
from .build import build_toolchain_manifest, toolchain_manifest_core_for_id
from .validate import validate_toolchain_manifest_strict
from .persist import persist_toolchain_manifest

__all__ = [
    "TOOLCHAIN_MANIFEST_SCHEMA_VERSION",
    "SUPPORTED_TOOLCHAIN_MANIFEST_SCHEMA_VERSIONS",
    "platform_fingerprint",
    "toolchain_manifest_core_for_id",
    "build_toolchain_manifest",
    "validate_toolchain_manifest_strict",
    "persist_toolchain_manifest",
]

```

## Payload 31

- Message: `6bb00511-6d22-43b4-a598-cb6b2e46ed0b` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/toolchain/schema.py`
- Redactions: 0

```python
from __future__ import annotations

TOOLCHAIN_MANIFEST_SCHEMA_VERSION = "ToolchainManifestSchema:1"
SUPPORTED_TOOLCHAIN_MANIFEST_SCHEMA_VERSIONS = {TOOLCHAIN_MANIFEST_SCHEMA_VERSION}

```

## Payload 32

- Message: `6bb00511-6d22-43b4-a598-cb6b2e46ed0b` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/toolchain/schema.py`, `src/aletheia_forensis/toolchain/platform.py`
- Redactions: 0

```python
from __future__ import annotations

from typing import Dict
import platform


def platform_fingerprint() -> Dict[str, str]:
    """
    Locked manifest requirement: platform_fingerprint (OS / kernel / arch).

    Keep this minimal and stable. Do not include timestamps, hostnames,
    environment variables, or anything that changes run-to-run on the same machine.
    """
    return {
        "os": platform.system(),
        "kernel": platform.release(),
        "arch": platform.machine(),
    }

```

## Payload 33

- Message: `6bb00511-6d22-43b4-a598-cb6b2e46ed0b` (assistant, channel final)
- Language: `python`
- Nearby path hints: `ia_forensis/toolchain/platform.py`, `src/aletheia_forensis/toolchain/build.py`
- Redactions: 0

```python
from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Tuple

from aletheia_forensis.ids.primitives import compute_toolchain_manifest_id
from aletheia_forensis.toolchain.schema import TOOLCHAIN_MANIFEST_SCHEMA_VERSION
from aletheia_forensis.toolchain.platform import platform_fingerprint


def _tool_sort_key(t: Dict[str, Any]) -> Tuple[str, str, str, str]:
    # Deterministic ordering for tools list
    return (
        str(t.get("name", "")),
        str(t.get("version_string", "")),
        str(t.get("binary_hash", "")),
        str(t.get("config_hash", "")) if t.get("config_hash") is not None else "",
    )


def toolchain_manifest_core_for_id(
    *,
    policy_snapshot_id: str,
    platform_fp: Dict[str, Any],
    tools: List[Dict[str, Any]],
    schema_version: str = TOOLCHAIN_MANIFEST_SCHEMA_VERSION,
) -> Dict[str, Any]:
    """
    Return the deterministic core material for ID derivation.
    IMPORTANT: must EXCLUDE created_utc (and any other nondeterministic fields).
    """
    tools_sorted = sorted((dict(t) for t in tools), key=_tool_sort_key)
    return {
        "schema_version": schema_version,
        "policy_snapshot_id": policy_snapshot_id,
        "platform_fingerprint": platform_fp,
        "tools": tools_sorted,
    }


def build_toolchain_manifest(
    *,
    policy_snapshot_id: str,
    tools: List[Dict[str, Any]],
    platform_fp: Optional[Dict[str, Any]] = None,
    created_utc: Optional[str] = None,
    schema_version: str = TOOLCHAIN_MANIFEST_SCHEMA_VERSION,
) -> Dict[str, Any]:
    """
    Build a ToolchainManifest dict.

    - `created_utc` is allowed nondeterminism (timestamp) and MUST NOT affect ID.
    - tools ordering is normalized deterministically.
    - toolchain_manifest_id is derived from core material using typed payload hashing.
    """
    if platform_fp is None:
        platform_fp = platform_fingerprint()
    if created_utc is None:
        created_utc = datetime.now(timezone.utc).isoformat()

    core = toolchain_manifest_core_for_id(
        policy_snapshot_id=policy_snapshot_id,
        platform_fp=platform_fp,
        tools=tools,
        schema_version=schema_version,
    )
    toolchain_manifest_id = compute_toolchain_manifest_id(core)

    # Persisted artifact includes created_utc and the computed id.
    manifest = dict(core)
    manifest.update(
        {
            "toolchain_manifest_id": toolchain_manifest_id,
            "created_utc": created_utc,
        }
    )
    return manifest

```

## Payload 34

- Message: `6bb00511-6d22-43b4-a598-cb6b2e46ed0b` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/toolchain/validate.py`
- Redactions: 0

```python
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict
import json
import re

import jsonschema

from aletheia_forensis.toolchain.schema import SUPPORTED_TOOLCHAIN_MANIFEST_SCHEMA_VERSIONS

_ID_RE = re.compile(r"^blake3:[0-9a-f]{64}$")


class ToolchainManifestValidationError(ValueError):
    code = "TOOLCHAIN_MANIFEST_VALIDATION_ERROR"


@dataclass(frozen=True)
class _SchemaCache:
    schema: Dict[str, Any]


_SCHEMA_CACHE: _SchemaCache | None = None


def _load_schema() -> Dict[str, Any]:
    global _SCHEMA_CACHE
    if _SCHEMA_CACHE is not None:
        return _SCHEMA_CACHE.schema

    here = Path(__file__).resolve().parent
    schema_path = here / "schemas" / "toolchain_manifest.schema.json"
    if not schema_path.exists():
        raise ToolchainManifestValidationError(f"Missing schema file: {schema_path}")

    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    _SCHEMA_CACHE = _SchemaCache(schema=schema)
    return schema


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
        raise ToolchainManifestValidationError(str(e)) from e

    tid = obj.get("toolchain_manifest_id")
    if not (isinstance(tid, str) and _ID_RE.match(tid)):
        raise ToolchainManifestValidationError("toolchain_manifest_id must be 'blake3:<hex>'")

    pid = obj.get("policy_snapshot_id")
    if not (isinstance(pid, str) and _ID_RE.match(pid)):
        raise ToolchainManifestValidationError("policy_snapshot_id must be 'blake3:<hex>'")

    # tools[].binary_hash and tools[].config_hash patterns are enforced by schema, but keep
    # this explicit guardrail in case of schema changes.
    tools = obj.get("tools", [])
    if not isinstance(tools, list):
        raise ToolchainManifestValidationError("tools must be a list")
    for t in tools:
        if not isinstance(t, dict):
            raise ToolchainManifestValidationError("tools entries must be objects")
        bh = t.get("binary_hash")
        if not (isinstance(bh, str) and _ID_RE.match(bh)):
            raise ToolchainManifestValidationError("tools[].binary_hash must be 'blake3:<hex>'")
        ch = t.get("config_hash")
        if ch is not None and not (isinstance(ch, str) and _ID_RE.match(ch)):
            raise ToolchainManifestValidationError("tools[].config_hash must be 'blake3:<hex>' or null")

```

## Payload 35

- Message: `6bb00511-6d22-43b4-a598-cb6b2e46ed0b` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/toolchain/persist.py`
- Redactions: 0

```python
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict

from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.ids.primitives import compute_toolchain_manifest_id

from aletheia_forensis.toolchain.build import toolchain_manifest_core_for_id
from aletheia_forensis.toolchain.validate import validate_toolchain_manifest_strict, ToolchainManifestValidationError


class ToolchainManifestPersistError(RuntimeError):
    code = "TOOLCHAIN_MANIFEST_PERSIST_ERROR"


def persist_toolchain_manifest(
    *,
    root_evidence_dir: Path,
    toolchain_manifest: Dict[str, Any],
) -> Path:
    """
    Write-once, idempotent persistence.

    - Validates strict schema
    - Recomputes deterministic ID from core material (excluding created_utc)
    - Requires stored toolchain_manifest_id matches recomputed ID
    - Stores as canonical JSON bytes under:
        evidence_store/objects/blake3/<toolchain_manifest_id>.json
    - If file exists:
        - same bytes => OK (idempotent)
        - different bytes => HARD FAIL (collision)
    """
    validate_toolchain_manifest_strict(toolchain_manifest)

    # Build deterministic core for ID recomputation; exclude created_utc and id itself.
    core = toolchain_manifest_core_for_id(
        policy_snapshot_id=toolchain_manifest["policy_snapshot_id"],
        platform_fp=toolchain_manifest["platform_fingerprint"],
        tools=toolchain_manifest["tools"],
        schema_version=toolchain_manifest["schema_version"],
    )
    recomputed = compute_toolchain_manifest_id(core)
    claimed = toolchain_manifest["toolchain_manifest_id"]
    if recomputed != claimed:
        raise ToolchainManifestPersistError(
            f"Determinism mismatch: recomputed id {recomputed} != claimed id {claimed}"
        )

    payload_bytes = canonical_json_bytes(toolchain_manifest)

    out_dir = Path(root_evidence_dir) / "objects" / "blake3"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"{claimed}.json"

    if out_path.exists():
        existing = out_path.read_bytes()
        if existing == payload_bytes:
            return out_path
        raise ToolchainManifestPersistError(
            f"Collision: {out_path} exists with different bytes for id {claimed}"
        )

    # Atomic-ish: write temp then rename.
    tmp = out_path.with_suffix(out_path.suffix + ".tmp")
    tmp.write_bytes(payload_bytes)
    tmp.replace(out_path)
    return out_path

```

## Payload 36

- Message: `6bb00511-6d22-43b4-a598-cb6b2e46ed0b` (assistant, channel final)
- Language: `json`
- Nearby path hints: `src/aletheia_forensis/toolchain/schemas/toolchain_manifest.schema.json`
- Redactions: 0

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "ToolchainManifestSchema",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "toolchain_manifest_id",
    "created_utc",
    "platform_fingerprint",
    "tools",
    "policy_snapshot_id"
  ],
  "properties": {
    "schema_version": { "const": "ToolchainManifestSchema:1" },

    "toolchain_manifest_id": {
      "type": "string",
      "pattern": "^blake3:[0-9a-f]{64}$"
    },

    "created_utc": { "type": "string" },

    "platform_fingerprint": {
      "type": "object",
      "additionalProperties": false,
      "required": ["os", "kernel", "arch"],
      "properties": {
        "os": { "type": "string" },
        "kernel": { "type": "string" },
        "arch": { "type": "string" }
      }
    },

    "tools": {
      "type": "array",
      "minItems": 1,
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": ["name", "version_string", "binary_hash"],
        "properties": {
          "name": { "type": "string", "minLength": 1 },
          "version_string": { "type": "string", "minLength": 1 },
          "binary_hash": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
          "config_hash": { "type": ["string", "null"], "pattern": "^blake3:[0-9a-f]{64}$" }
        }
      }
    },

    "policy_snapshot_id": {
      "type": "string",
      "pattern": "^blake3:[0-9a-f]{64}$"
    }
  }
}

```

## Payload 37

- Message: `6bb00511-6d22-43b4-a598-cb6b2e46ed0b` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q

```

## Payload 38

- Message: `7e439565-a534-46c5-9ef9-aed7712a5772` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
# 1) Find anything naming-related you added/changed
rg -n "naming|template|filename|rename|title|year|rating|genre|codec|resolution|audio|pq|ec" src/aletheia_forensis

# 2) Show file timestamps so we can see what got touched recently
ls -ltR src/aletheia_forensis | head -n 120

```

## Payload 39

- Message: `7e439565-a534-46c5-9ef9-aed7712a5772` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
git status
git diff --stat

```

## Payload 40

- Message: `80b253d8-91ff-4b1b-aff4-2077c11bfd74` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
# if you use pyproject entrypoints
cat pyproject.toml | sed -n '1,220p' | rg -n "scripts|entry-points|console_scripts" -n

# look for a dedicated cli module
find src/aletheia_forensis -maxdepth 3 -type f \( -iname "*cli*.py" -o -iname "*main*.py" -o -iname "*orchestrator*.py" -o -iname "*pipeline*.py" \) -print

```

## Payload 41

- Message: `80b253d8-91ff-4b1b-aff4-2077c11bfd74` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `pyproject.toml`
- Redactions: 0

```bash
# list runners
find src/aletheia_forensis -maxdepth 2 -type f -path "*/runners/*" -print

# search for a module that imports multiple subsystems
rg -n "from aletheia_forensis\.(evidence|identity|quality|dupe_mislabel)" src/aletheia_forensis

```

## Payload 42

- Message: `80b253d8-91ff-4b1b-aff4-2077c11bfd74` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
# is there a manifest object/schema/persist module?
rg -n "ToolchainManifest|toolchain_manifest_id|manifest_id" src/aletheia_forensis

# do all persist funcs require it explicitly?
rg -n "def persist_.*\(.*toolchain_manifest_id" -S src/aletheia_forensis

# spot-check that persist hard-fails without it (no optional / default)
rg -n "toolchain_manifest_id.*(Optional|None|default|= None)" -S src/aletheia_forensis

```

## Payload 43

- Message: `80b253d8-91ff-4b1b-aff4-2077c11bfd74` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
rg -n "scripts|entry-points|console_scripts" pyproject.toml
find src/aletheia_forensis -maxdepth 2 -type f -path "*/runners/*" -print

```

## Payload 44

- Message: `8c6f6409-a977-4949-8366-80ee525892fb` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m aletheia_forensis.run_library \
  --root "/run/media/deck/20 TB/Movies"

PYTHONPATH=src .venv/bin/python -m aletheia_forensis.run_library \
  --root "/run/media/deck/20 TB/TV Shows"

```

## Payload 45

- Message: `8c6f6409-a977-4949-8366-80ee525892fb` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
--root "/run/media/deck/20 TB/Movies" \
--root "/run/media/deck/20 TB/TV Shows"

```

## Payload 46

- Message: `8c6f6409-a977-4949-8366-80ee525892fb` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
aletheia-run Movies "/run/media/deck/20 TB/Movies"
aletheia-run TV "/run/media/deck/20 TB/TV Shows"

```

## Payload 47

- Message: `8c6f6409-a977-4949-8366-80ee525892fb` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
# dry test on a tiny subset
mkdir -p /tmp/aletheia_test
cp "/run/media/deck/20 TB/Movies/SomeMovie.mkv" /tmp/aletheia_test/

PYTHONPATH=src .venv/bin/python -m aletheia_forensis.run_library \
  --root /tmp/aletheia_test

```

## Payload 48

- Message: `8d0b64ff-a1f5-4c61-baa6-b0bfc886f387` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m aletheia_forensis.run_library --root "/run/media/deck/20 TB/"

```

## Payload 49

- Message: `8d0b64ff-a1f5-4c61-baa6-b0bfc886f387` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
ls -la "/run/media/deck/20 TB/"

```

## Payload 50

- Message: `a180d466-21d1-480a-a1ae-da1942463876` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
PROJECT INDEX (c) — RECOVERY & FINALIZATION HANDOFF
────────────────────────────────────────

PROJECT NAME
Aletheia Forensis — The Reel Forensics Engine

CORE VERSION
v1.0 (FORENSIC CORE LOCKED)

DATE
2026-02-01

CURRENT STATE
────────────────────────────────────────

The forensic core of Aletheia Forensis is COMPLETE, VERIFIED, and LOCKED.
All core subsystems (1–6) are implemented, tested, and passing.

However, a late-stage integration error occurred during runner/naming work
that temporarily disrupted usability expectations. This chat exists to
RECOVER, NOT REDESIGN.

This is a recovery + finalization phase.

────────────────────────────────────────
WHAT IS DONE (NON-NEGOTIABLE, LOCKED)
────────────────────────────────────────

Subsystem 1 — Evidence & Fingerprinting
✔ Complete & locked
✔ Deterministic evidence snapshots
✔ Authoritative hashing
✔ Immutable evidence_snapshot_id

Subsystem 2 — Identity Resolution & Cut Logic
✔ Complete & locked
✔ Stop-state algebra enforced
✔ Deterministic identity outcomes

Subsystem 3 — Quality Assessment (PQ / EC)
✔ Complete & locked
✔ Evidence-only quality decisions
✔ UNKNOWN used for ambiguity
✔ Advisory explicitly non-authoritative

Subsystem 4 — Duplicate & Mislabel Detection
✔ Complete & locked
✔ DuplicateObjects, MislabelObjects, CorrectionPlans
✔ Deterministic clustering
✔ Extensive invariant and fuzz testing

Subsystem 5c / 5d / 5e — Safety
✔ Complete, verified, frozen
✔ Deterministic plans, dry-runs, approvals
✔ No silent execution
✔ Safety artifacts are authoritative

Subsystem 6 — Termination & Governance
✔ Complete, verified, locked
✔ Explicit terminal outcomes only
✔ Determinism envelope enforced
✔ No undefined behavior possible

GLOBAL GOVERNANCE
✔ Determinism enforced everywhere
✔ Schema hard-fail enforcement
✔ Authoritative vs descriptive separation
✔ Advisory outputs non-authoritative
✔ Stop-states terminal and dominant

TEST STATUS
✔ Full pytest suite passing
✔ Determinism verified
✔ Repo consistent

────────────────────────────────────────
WHAT BROKE (IMPORTANT CONTEXT)
────────────────────────────────────────

During late-stage runner usability work:
- A naming / output responsibility was temporarily conflated with
  Subsystem 6 concepts
- This caused confusion about where **file renaming logic** belongs
- Core forensic logic remains correct and untouched
- The issue is NOT forensic correctness
- The issue is OUTPUT PRESENTATION & EXECUTION UX

Nothing in the forensic engine is invalid.
Nothing needs redesign.
This is NOT a rollback scenario.

────────────────────────────────────────
WHAT IS NOT DONE (THE ONLY REMAINING WORK)
────────────────────────────────────────

ONE remaining functional area is incomplete:

▶ **User-Configurable Naming & Execution Layer**

This includes:
- A naming template system (purely descriptive)
- User-selectable fields (title, year, quality, audio, etc.)
- A renderer that converts forensic decisions into filenames
- A safety-gated execution step that applies renames/deletes
- Dry-run first, explicit approval required

This layer:
- MUST NOT influence forensic decisions
- MUST consume authoritative outputs only
- MUST live OUTSIDE subsystems 1–6
- MUST respect safety + termination enforcement

This is an INTEGRATION / PRESENTATION layer, not forensic logic.

────────────────────────────────────────
MANDATORY NEXT CHAT SCOPE
────────────────────────────────────────

Next chat must:
- Treat subsystems 1–6 as immutable
- Implement a **Naming & Application Layer**
- Explicitly mark it as DESCRIPTIVE / NON-AUTHORITATIVE
- Integrate with existing Safety + Termination layers
- Provide CLI-visible progress feedback
- Support Movies/TV independently
- Support user-defined naming templates

NO core redesign permitted.
NO schema changes permitted.
NO governance changes permitted.

────────────────────────────────────────
GOAL
────────────────────────────────────────

Restore immediate usability:
- Scan library
- Explain issues
- Propose fixes
- Preview changes
- Apply changes safely

WITHOUT touching forensic truth.

────────────────────────────────────────
END HANDOFF
────────────────────────────────────────

```

## Payload 51

- Message: `a41bb467-4d64-4ecf-aebc-0ba731ec4984` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
tree -a -L 4 src/aletheia_forensis/archive

```

## Payload 52

- Message: `a88949b1-d9ff-4436-87c2-e0abcea823ea` (assistant, channel final)
- Language: `python`
- Nearby path hints: `run_library.py`
- Redactions: 0

```python
policy_snapshot_id = persist_policy_snapshot(
    root_config_dir=Path("config"),
    policy_obj=policy_obj,
)

```

## Payload 53

- Message: `a88949b1-d9ff-4436-87c2-e0abcea823ea` (assistant, channel final)
- Language: `python`
- Nearby path hints: `run_library.py`
- Redactions: 0

```python
policy_snapshot_id = persist_policy_snapshot(
    root_config_dir=Path("config"),
    schema_version=policy_obj.get("schema_version", "PolicySnapshotSchema:1"),
    policy_obj=policy_obj,
)

```

## Payload 54

- Message: `a88949b1-d9ff-4436-87c2-e0abcea823ea` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `run_library.py`
- Redactions: 0

```bash
perl -0777 -i -pe 's/policy_snapshot_id = persist_policy_snapshot\(\s*root_config_dir=Path\("config"\),\s*policy_obj=policy_obj,\s*\)/policy_snapshot_id = persist_policy_snapshot(\n        root_config_dir=Path("config"),\n        schema_version=policy_obj.get("schema_version", "PolicySnapshotSchema:1"),\n        policy_obj=policy_obj,\n    )/s' src/aletheia_forensis/run_library.py

```

## Payload 55

- Message: `a88949b1-d9ff-4436-87c2-e0abcea823ea` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/run_library.py`
- Redactions: 0

```bash
rg -n "persist_policy_snapshot" -n src/aletheia_forensis/run_library.py
sed -n '110,140p' src/aletheia_forensis/run_library.py

```

## Payload 56

- Message: `a88949b1-d9ff-4436-87c2-e0abcea823ea` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/run_library.py`
- Redactions: 0

```bash
./work/bin/run_both.sh

```

## Payload 57

- Message: `a8f58f39-c8c9-4643-b02b-db6857618104` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/toolchain/
  __init__.py
  schema.py
  platform.py
  build.py
  validate.py
  persist.py
  schemas/toolchain_manifest.schema.json

```

## Payload 58

- Message: `a8f58f39-c8c9-4643-b02b-db6857618104` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `__init__.py`, `schema.py`, `platform.py`, `build.py`, `validate.py`, `persist.py`, `schemas/toolchain_manifest.schema.json`
- Redactions: 0

```text
src/aletheia_forensis/tests/
  test_toolchain_manifest_id.py
  test_toolchain_manifest_schema_v1.py
  test_toolchain_manifest_persist.py

```

## Payload 59

- Message: `a8f58f39-c8c9-4643-b02b-db6857618104` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/run_library.py`
- Redactions: 0

```bash
rg -n "idempotent|write-once|collision|determinism mismatch" src/aletheia_forensis | head -n 80

```

## Payload 60

- Message: `a9a80d41-ad84-4e84-a761-90adea3f85df` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `work/bin/run_both.sh`
- Redactions: 0

```bash
mkdir -p work/bin

cat > work/bin/run_both.sh <<'EOF'
#!/usr/bin/env bash
set -euo pipefail

PY="${PYTHON:-.venv/bin/python}"
MOD="aletheia_forensis.run_library"

ROOT_BASE="/run/media/deck/20 TB"
MOVIES="${ROOT_BASE}/Movies"
TV="${ROOT_BASE}/TV Shows"

echo "== Aletheia Forensis: Movies run =="
PYTHONPATH=src "$PY" -m "$MOD" --root "$MOVIES"

echo
echo "== Aletheia Forensis: TV Shows run =="
PYTHONPATH=src "$PY" -m "$MOD" --root "$TV"

echo
echo "DONE"
EOF

chmod +x work/bin/run_both.sh

```

## Payload 61

- Message: `a9a80d41-ad84-4e84-a761-90adea3f85df` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `work/bin/run_both.sh`
- Redactions: 0

```bash
./work/bin/run_both.sh

```

## Payload 62

- Message: `a9a80d41-ad84-4e84-a761-90adea3f85df` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `work/bin/run_both.sh`, `./work/bin/run_both.sh`
- Redactions: 0

```bash
# Add to each invocation:
#   --tool "ffprobe,6.1,blake3:<hex>"
#   --tool "ffmpeg,6.1,blake3:<hex>"

```

## Payload 63

- Message: `ae051674-9ea0-454f-8473-c450a2299d17` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
presentation/
└── naming/
    ├── schema.py
    ├── templates.py
    ├── render.py

```

## Payload 64

- Message: `b126bb28-4fcb-4ea5-ac60-5ad6bfb67414` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `src/aletheia_forensis/ids/primitives.py`
- Redactions: 0

```text
src/aletheia_forensis/toolchain/
  __init__.py
  schema.py
  build.py
  validate.py
  persist.py
  schemas/toolchain_manifest.schema.json

```

## Payload 65

- Message: `b126bb28-4fcb-4ea5-ac60-5ad6bfb67414` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/toolchain/platform.py`, `build.py`
- Redactions: 0

```python
{
  "os": "Linux",
  "kernel": "6.1.0-...",
  "arch": "x86_64",
}

```

## Payload 66

- Message: `b126bb28-4fcb-4ea5-ac60-5ad6bfb67414` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/run_library.py`
- Redactions: 0

```bash
sed -n '1,220p' src/aletheia_forensis/ids/primitives.py

```

## Payload 67

- Message: `b91c7a48-3c03-4693-8263-fa47c742a2ef` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
sed -n '145,160p' src/aletheia_forensis/run_library.py

```

## Payload 68

- Message: `b91c7a48-3c03-4693-8263-fa47c742a2ef` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/run_library.py`
- Redactions: 0

```python
policy_snapshot_id = persist_policy_snapshot(
    root_config_dir=Path("config"),
    policy_obj=policy_obj,
)

```

## Payload 69

- Message: `b91c7a48-3c03-4693-8263-fa47c742a2ef` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/run_library.py`
- Redactions: 0

```bash
perl -i -pe 's/root_policy_dir=\s*Path\("config"\)\s*\/\s*"policies"/root_config_dir=Path("config")/g' src/aletheia_forensis/run_library.py

```

## Payload 70

- Message: `b91c7a48-3c03-4693-8263-fa47c742a2ef` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/run_library.py`
- Redactions: 0

```bash
sed -n '145,160p' src/aletheia_forensis/run_library.py

```

## Payload 71

- Message: `b91c7a48-3c03-4693-8263-fa47c742a2ef` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `_forensis/run_library.py`, `src/aletheia_forensis/run_library.py`
- Redactions: 0

```bash
./work/bin/run_both.sh

```

## Payload 72

- Message: `bc5acb8d-c6a4-4673-acab-b978bc615d56` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/toolchain/
  __init__.py
  schema.py
  manifest.py
  validate.py
  persist.py

```

## Payload 73

- Message: `bc5acb8d-c6a4-4673-acab-b978bc615d56` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `__init__.py`, `schema.py`, `manifest.py`, `validate.py`, `persist.py`
- Redactions: 0

```text
src/aletheia_forensis/toolchain/schemas/toolchain_manifest.schema.json

```

## Payload 74

- Message: `bc5acb8d-c6a4-4673-acab-b978bc615d56` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `test_toolchain_manifest_schema_v1.py`, `test_toolchain_manifest_persist.py`
- Redactions: 0

```text
src/aletheia_forensis/run_library.py

```

## Payload 75

- Message: `bc5acb8d-c6a4-4673-acab-b978bc615d56` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `test_toolchain_manifest_schema_v1.py`, `test_toolchain_manifest_persist.py`, `src/aletheia_forensis/run_library.py`
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m aletheia_forensis.run_library --root /path/to/movies

```

## Payload 76

- Message: `bc5acb8d-c6a4-4673-acab-b978bc615d56` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
rg -n "canonical_json_bytes|blake3_id_from_obj" src/aletheia_forensis | head -n 50
rg -n "schema_version.*Schema:1|SCHEMA_VERSION" src/aletheia_forensis | head -n 50

```

## Payload 77

- Message: `bcfdc791-d85b-4506-ab27-08fa568f3f4d` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/run_library.py`
- Redactions: 0

```python
policy_snapshot_id = persist_policy_snapshot(
    root_policy_dir=Path("config") / "policies",
    policy_obj=policy_obj,
)

```

## Payload 78

- Message: `bcfdc791-d85b-4506-ab27-08fa568f3f4d` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/run_library.py`
- Redactions: 0

```python
policy_snapshot_id = persist_policy_snapshot(
    root_config_dir=Path("config"),
    policy_obj=policy_obj,
)

```

## Payload 79

- Message: `bcfdc791-d85b-4506-ab27-08fa568f3f4d` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/run_library.py`
- Redactions: 0

```bash
perl -0777 -i -pe 's/root_policy_dir=Path\("config"\)\s*\/\s*"policies"/root_config_dir=Path("config")/g' src/aletheia_forensis/run_library.py

```

## Payload 80

- Message: `bcfdc791-d85b-4506-ab27-08fa568f3f4d` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/run_library.py`
- Redactions: 0

```bash
rg -n "persist_policy_snapshot" -n src/aletheia_forensis/run_library.py

```

## Payload 81

- Message: `bcfdc791-d85b-4506-ab27-08fa568f3f4d` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/run_library.py`
- Redactions: 0

```bash
./work/bin/run_both.sh

```

## Payload 82

- Message: `c35a95e3-6714-43bc-a41d-1105039a35b2` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_toolchain_manifest_schema_v1.py`
- Redactions: 0

```python
from __future__ import annotations

import pytest

from aletheia_forensis.toolchain.build import build_toolchain_manifest
from aletheia_forensis.toolchain.validate import (
    validate_toolchain_manifest_strict,
    ToolchainManifestValidationError,
)


def _fake_id(hexch: str) -> str:
    # Must be lowercase hex for schema: [0-9a-f]
    assert hexch in "0123456789abcdef"
    return "blake3:" + (hexch * 64)


def test_toolchain_manifest_strict_validate_accepts_valid_manifest():
    m = build_toolchain_manifest(
        policy_snapshot_id=_fake_id("a"),
        tools=[{"name": "ffprobe", "version_string": "1", "binary_hash": _fake_id("b"), "config_hash": None}],
        platform_fp={"os": "Linux", "kernel": "k", "arch": "x86_64"},
        created_utc="2026-01-31T00:00:00Z",
    )
    validate_toolchain_manifest_strict(m)


def test_toolchain_manifest_strict_validate_rejects_unknown_schema_version():
    m = {
        "schema_version": "ToolchainManifestSchema:999",
        "toolchain_manifest_id": _fake_id("c"),
        "created_utc": "2026-01-31T00:00:00Z",
        "platform_fingerprint": {"os": "Linux", "kernel": "k", "arch": "x86_64"},
        "tools": [{"name": "ffprobe", "version_string": "1", "binary_hash": _fake_id("d"), "config_hash": None}],
        "policy_snapshot_id": _fake_id("e"),
    }
    with pytest.raises(ToolchainManifestValidationError):
        validate_toolchain_manifest_strict(m)

```

## Payload 83

- Message: `c35a95e3-6714-43bc-a41d-1105039a35b2` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_toolchain_manifest_persist.py`
- Redactions: 0

```python
from __future__ import annotations

from pathlib import Path
import tempfile

import pytest

from aletheia_forensis.toolchain.build import build_toolchain_manifest
from aletheia_forensis.toolchain.persist import (
    persist_toolchain_manifest,
    ToolchainManifestPersistError,
)


def _fake_id(hexch: str) -> str:
    # Must be lowercase hex for schema: [0-9a-f]
    assert hexch in "0123456789abcdef"
    return "blake3:" + (hexch * 64)


def test_toolchain_manifest_persist_write_once_and_idempotent():
    m = build_toolchain_manifest(
        policy_snapshot_id=_fake_id("a"),
        tools=[{"name": "ffprobe", "version_string": "1", "binary_hash": _fake_id("b"), "config_hash": None}],
        platform_fp={"os": "Linux", "kernel": "k", "arch": "x86_64"},
        created_utc="2026-01-31T00:00:00Z",
    )

    with tempfile.TemporaryDirectory() as td:
        root = Path(td) / "evidence_store"
        p1 = persist_toolchain_manifest(root_evidence_dir=root, toolchain_manifest=m)
        p2 = persist_toolchain_manifest(root_evidence_dir=root, toolchain_manifest=m)
        assert p1 == p2
        assert p1.exists()


def test_toolchain_manifest_persist_collision_different_bytes_hard_fails():
    m1 = build_toolchain_manifest(
        policy_snapshot_id=_fake_id("a"),
        tools=[{"name": "ffprobe", "version_string": "1", "binary_hash": _fake_id("b"), "config_hash": None}],
        platform_fp={"os": "Linux", "kernel": "k", "arch": "x86_64"},
        created_utc="2026-01-31T00:00:00Z",
    )

    # Same core => same ID, but different created_utc => different bytes => collision.
    m2 = dict(m1)
    m2["created_utc"] = "2026-01-31T00:00:01Z"

    with tempfile.TemporaryDirectory() as td:
        root = Path(td) / "evidence_store"
        persist_toolchain_manifest(root_evidence_dir=root, toolchain_manifest=m1)
        with pytest.raises(ToolchainManifestPersistError):
            persist_toolchain_manifest(root_evidence_dir=root, toolchain_manifest=m2)

```

## Payload 84

- Message: `c35a95e3-6714-43bc-a41d-1105039a35b2` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_toolchain_manifest_id.py`
- Redactions: 0

```python
from __future__ import annotations

from aletheia_forensis.ids.primitives import compute_toolchain_manifest_id


def _fake_id(hexch: str) -> str:
    # Must be lowercase hex for schema: [0-9a-f]
    assert hexch in "0123456789abcdef"
    return "blake3:" + (hexch * 64)


def test_toolchain_manifest_id_is_deterministic_for_equivalent_objects():
    core_a = {
        "schema_version": "ToolchainManifestSchema:1",
        "policy_snapshot_id": _fake_id("a"),
        "platform_fingerprint": {"os": "Linux", "kernel": "k", "arch": "x86_64"},
        "tools": [
            {"name": "ffprobe", "version_string": "1", "binary_hash": _fake_id("b"), "config_hash": None},
        ],
    }

    # Same data, different dict identity
    core_b = dict(core_a)

    assert compute_toolchain_manifest_id(core_a) == compute_toolchain_manifest_id(core_b)


def test_toolchain_manifest_id_changes_if_created_utc_is_included_in_core():
    core = {
        "schema_version": "ToolchainManifestSchema:1",
        "policy_snapshot_id": _fake_id("a"),
        "platform_fingerprint": {"os": "Linux", "kernel": "k", "arch": "x86_64"},
        "tools": [
            {"name": "ffprobe", "version_string": "1", "binary_hash": _fake_id("b"), "config_hash": None},
        ],
    }

    base = compute_toolchain_manifest_id(core)

    core_with_ts = dict(core)
    core_with_ts["created_utc"] = "2026-01-31T00:00:00Z"
    assert compute_toolchain_manifest_id(core_with_ts) != base

```

## Payload 85

- Message: `c35a95e3-6714-43bc-a41d-1105039a35b2` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q

```

## Payload 86

- Message: `d14364a5-b0ed-4979-85ae-3d961f9f78c0` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/run_library.py`
- Redactions: 0

```python
from __future__ import annotations

import argparse
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Callable, Tuple
import inspect
import json
import sys
import time

from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.ids.primitives import blake3_id, compute_file_id

from aletheia_forensis.toolchain.build import build_toolchain_manifest
from aletheia_forensis.toolchain.persist import persist_toolchain_manifest
from aletheia_forensis.toolchain.persist import ToolchainManifestPersistError  # type: ignore

from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot  # type: ignore
from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot  # type: ignore
from aletheia_forensis.evidence.object import persist_evidence_object_immutable  # type: ignore

from aletheia_forensis.dupe_mislabel.duplicate_object import build_duplicate_object  # type: ignore
from aletheia_forensis.dupe_mislabel.duplicate_cluster import build_duplicate_clusters  # type: ignore


VIDEO_SUFFIXES = {".mkv", ".mp4", ".avi", ".mov", ".m4v", ".wmv", ".webm"}

_SPINNER = ["|", "/", "-", "\\"]


def _eprint(msg: str) -> None:
    print(msg, file=sys.stderr, flush=True)


def _truncate_middle(s: str, max_len: int = 110) -> str:
    if len(s) <= max_len:
        return s
    keep = max_len - 5
    left = keep // 2
    right = keep - left
    return s[:left] + " ... " + s[-right:]


def _progress_line(stage: str, i: int, n: int, item: str, tick: int) -> None:
    pct = (100.0 * i / n) if n else 100.0
    spin = _SPINNER[tick % len(_SPINNER)]
    line = f"[{i:>6}/{n:<6}] ({pct:6.2f}%) {spin} {stage}: {_truncate_middle(item)}"
    sys.stderr.write("\r" + line + " " * 8)
    sys.stderr.flush()


def _progress_done() -> None:
    sys.stderr.write("\n")
    sys.stderr.flush()


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def _list_video_files(root: Path) -> List[Path]:
    root = root.resolve()
    out: List[Path] = []
    for p in root.rglob("*"):
        if p.is_file() and p.suffix.lower() in VIDEO_SUFFIXES:
            out.append(p)
    out.sort(key=lambda x: x.as_posix())
    return out


def _make_run_id(material: Dict[str, Any]) -> str:
    payload = b"RunIndex:v1\n" + canonical_json_bytes(material) + b"\n"
    return blake3_id(payload)


def _default_policy_stub() -> Dict[str, Any]:
    return {"schema_version": "PolicySnapshotSchema:1", "settings": {}}


def _extract_id(x: Any, *, key: str) -> str:
    if isinstance(x, str):
        return x
    if isinstance(x, dict) and isinstance(x.get(key), str):
        return x[key]
    v = getattr(x, key, None)
    if isinstance(v, str):
        return v
    raise TypeError(f"Could not extract {key!r} from {type(x).__name__}: {x!r}")


def _resolve_quality_runner() -> Callable[..., Any]:
    modname = "aletheia_forensis.runners.quality_snapshot"
    m = __import__(modname, fromlist=["*"])

    public = {k: v for k, v in m.__dict__.items() if not k.startswith("_")}
    candidates: List[Callable[..., Any]] = []

    for name, obj in public.items():
        if callable(obj):
            lname = name.lower()
            if lname.startswith("run_") and ("quality" in lname) and ("snapshot" in lname):
                candidates.append(obj)

    if not candidates:
        for name, obj in public.items():
            if callable(obj) and name.lower().startswith("run_"):
                candidates.append(obj)

    if not candidates:
        for nm in ("main", "run", "runner"):
            obj = public.get(nm)
            if callable(obj):
                candidates.append(obj)

    if len(candidates) == 1:
        return candidates[0]

    if len(candidates) > 1:
        candidates.sort(key=lambda f: len(inspect.signature(f).parameters), reverse=True)
        return candidates[0]

    avail = sorted(public.keys())
    raise ImportError(
        f"Could not resolve quality snapshot runner in {modname}. Available symbols: {avail}"
    )


def _resolve_evidence_object_builder() -> Callable[..., Any]:
    modname = "aletheia_forensis.evidence.object"
    m = __import__(modname, fromlist=["*"])
    public = {k: v for k, v in m.__dict__.items() if not k.startswith("_")}

    EvidenceObject = public.get("EvidenceObject")
    if EvidenceObject is not None and hasattr(EvidenceObject, "from_file"):
        fn = getattr(EvidenceObject, "from_file")
        if callable(fn):
            return fn

    build_candidates: List[Callable[..., Any]] = []
    for name, obj in public.items():
        if callable(obj):
            lname = name.lower()
            if lname.startswith("build_") and ("evidence" in lname) and ("object" in lname):
                build_candidates.append(obj)

    if not build_candidates:
        for name, obj in public.items():
            if callable(obj):
                lname = name.lower()
                if lname.startswith("make_") and ("evidence" in lname) and ("object" in lname):
                    build_candidates.append(obj)

    if len(build_candidates) == 1:
        return build_candidates[0]

    if len(build_candidates) > 1:
        build_candidates.sort(key=lambda f: len(inspect.signature(f).parameters), reverse=True)
        return build_candidates[0]

    avail = sorted(public.keys())
    raise ImportError(
        f"Could not resolve EvidenceObject builder in {modname}. Available symbols: {avail}"
    )


def _call_with_supported_kwargs(fn: Callable[..., Any], **kwargs: Any) -> Any:
    sig = inspect.signature(fn)
    accepted = set(sig.parameters.keys())
    filtered = {k: v for k, v in kwargs.items() if k in accepted}
    if not filtered:
        raise RuntimeError(
            f"Callable {getattr(fn, '__name__', repr(fn))} has unexpected signature: {sig}. "
            f"Provided keys: {sorted(kwargs.keys())}"
        )
    return fn(**filtered)


def _toolchain_manifest_path_for_id(root_evidence_dir: Path, toolchain_manifest_id: str) -> Path:
    """
    Matches the store convention used elsewhere: evidence_store/objects/blake3/<id>.json
    """
    return root_evidence_dir / "objects" / "blake3" / f"{toolchain_manifest_id}.json"


def _load_json(path: Path) -> Dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(prog="aletheia_forensis.run_library")
    ap.add_argument("--root", required=True, help="Root directory of the library to analyze (read-only).")
    ap.add_argument("--evidence-store", default="evidence_store", help="Evidence store dir (default: ./evidence_store).")
    ap.add_argument("--work-dir", default="work", help="Work dir for run outputs (default: ./work).")
    ap.add_argument("--policy-json", default=None, help="Optional path to policy snapshot JSON.")
    ap.add_argument(
        "--tool",
        action="append",
        default=[],
        help="Tool entry: name,version,binary_hash[,config_hash]. Repeatable.",
    )
    args = ap.parse_args(argv)

    lib_root = Path(args.root).resolve()
    if not lib_root.exists() or not lib_root.is_dir():
        raise SystemExit(f"--root must be an existing directory: {lib_root}")

    evidence_store = Path(args.evidence_store).resolve()
    work_dir = Path(args.work_dir).resolve()

    _eprint(f"== Aletheia Forensis run ==")
    _eprint(f"root: {lib_root}")
    _eprint(f"evidence_store: {evidence_store}")
    _eprint(f"work_dir: {work_dir}")

    # 1) Policy snapshot
    _eprint("== Stage 1/6: policy snapshot ==")
    if args.policy_json:
        policy_obj = json.loads(Path(args.policy_json).read_text(encoding="utf-8"))
    else:
        policy_obj = _default_policy_stub()

    policy_schema_version = policy_obj.get("schema_version", "PolicySnapshotSchema:1")

    policy_record = persist_policy_snapshot(
        root_config_dir=Path("config"),
        schema_version=policy_schema_version,
        policy_obj=policy_obj,
    )
    policy_snapshot_id = _extract_id(policy_record, key="policy_snapshot_id")
    _eprint(f"policy_snapshot_id: {policy_snapshot_id}")

    # 2) Toolchain manifest
    _eprint("== Stage 2/6: toolchain manifest ==")
    tools: List[Dict[str, Any]] = []
    for item in args.tool:
        parts = [p.strip() for p in item.split(",")]
        if len(parts) not in (3, 4):
            raise SystemExit("--tool must be: name,version,binary_hash[,config_hash]")
        t: Dict[str, Any] = {"name": parts[0], "version_string": parts[1], "binary_hash": parts[2]}
        t["config_hash"] = parts[3] if len(parts) == 4 else None
        tools.append(t)

    if not tools:
        tools = [
            {
                "name": "ffprobe",
                "version_string": "unknown",
                "binary_hash": "blake3:" + ("0" * 64),
                "config_hash": None,
            }
        ]

    toolchain_manifest = build_toolchain_manifest(policy_snapshot_id=policy_snapshot_id, tools=tools)
    toolchain_manifest_id = toolchain_manifest["toolchain_manifest_id"]
    desired_path = _toolchain_manifest_path_for_id(evidence_store, toolchain_manifest_id)

    # Persist (collision-aware):
    # - If collision happens, DO NOT overwrite.
    # - Load the existing manifest and proceed with it.
    try:
        toolchain_manifest_path = persist_toolchain_manifest(
            root_evidence_dir=evidence_store,
            toolchain_manifest=toolchain_manifest,
        )
        _eprint(f"toolchain_manifest_id: {toolchain_manifest_id}")
        _eprint(f"toolchain_manifest_path: {toolchain_manifest_path}")
    except ToolchainManifestPersistError as e:
        if desired_path.exists():
            existing = _load_json(desired_path)
            existing_id = existing.get("toolchain_manifest_id")
            if existing_id != toolchain_manifest_id:
                raise  # unexpected: path exists but contents disagree
            toolchain_manifest = existing
            toolchain_manifest_path = desired_path
            _eprint(
                "toolchain_manifest: NOTE existing manifest found; refusing to overwrite. "
                "Using persisted manifest already on disk."
            )
            _eprint(f"toolchain_manifest_id: {toolchain_manifest_id}")
            _eprint(f"toolchain_manifest_path: {toolchain_manifest_path}")
        else:
            raise  # collision but file missing -> real error

    # 3) Enumerate files
    _eprint("== Stage 3/6: enumerate files ==")
    files = _list_video_files(lib_root)
    if not files:
        raise SystemExit(f"No video files found under: {lib_root}")
    _eprint(f"files_found: {len(files)}")

    # 4) Compute file_ids for evidence snapshot
    _eprint("== Stage 4/6: hash files for evidence snapshot (file_id == blake3(file_bytes)) ==")
    file_entries: List[Tuple[str, int]] = []
    tick = 0
    t0 = time.time()
    n = len(files)
    for idx, p in enumerate(files, start=1):
        _progress_line("hash", idx, n, p.as_posix(), tick)
        tick += 1
        fid, size = compute_file_id(p)
        file_entries.append((fid, size))
    _progress_done()
    _eprint(f"hash_done: {len(file_entries)} files in {time.time() - t0:.1f}s")

    # 5) Evidence snapshot
    _eprint("== Stage 5/6: persist evidence snapshot ==")
    evidence_snapshot = persist_evidence_snapshot(
        root_evidence_dir=evidence_store,
        policy_snapshot_id=policy_snapshot_id,
        extractors=[],
        files=file_entries,
    )
    evidence_snapshot_id = _extract_id(evidence_snapshot, key="evidence_snapshot_id")
    _eprint(f"evidence_snapshot_id: {evidence_snapshot_id}")

    toolchain_manifest_id = toolchain_manifest["toolchain_manifest_id"]

    # 6) Evidence objects + Quality + Dedupe
    _eprint("== Stage 6/6: evidence objects -> quality -> dupe clustering ==")

    _eprint("  - resolving EvidenceObject builder")
    evidence_object_builder = _resolve_evidence_object_builder()

    _eprint("  - building + persisting EvidenceObjects")
    evidence_object_ids: List[str] = []
    tick = 0
    t0 = time.time()
    for idx, p in enumerate(files, start=1):
        _progress_line("evidence", idx, n, p.as_posix(), tick)
        tick += 1

        eo = _call_with_supported_kwargs(
            evidence_object_builder,
            path=p,
            file_path=p,
            policy_snapshot_id=policy_snapshot_id,
            evidence_snapshot_id=evidence_snapshot_id,
            toolchain_manifest_id=toolchain_manifest_id,
        )
        persist_evidence_object_immutable(
            root_evidence_dir=evidence_store,
            evidence_object=eo,
        )

        eo_id = getattr(eo, "evidence_object_id", None)
        if eo_id is None and isinstance(eo, dict):
            eo_id = eo.get("evidence_object_id")

        if not isinstance(eo_id, str):
            _progress_done()
            raise RuntimeError(
                "Could not determine evidence_object_id from built EvidenceObject. "
                f"type={type(eo)} keys={(list(eo.keys()) if isinstance(eo, dict) else 'n/a')}"
            )

        evidence_object_ids.append(eo_id)

    _progress_done()
    _eprint(f"  - evidence_objects_done: {len(evidence_object_ids)} in {time.time() - t0:.1f}s")

    _eprint("  - running quality snapshot runner (progress depends on runner)")
    quality_runner = _resolve_quality_runner()
    quality_paths = _call_with_supported_kwargs(
        quality_runner,
        root_evidence_dir=evidence_store,
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
    )
    _eprint(f"  - quality_done: {len(quality_paths or [])}")

    _eprint("  - building duplicate objects")
    duplicate_objs = []
    t0 = time.time()
    tick = 0
    dn = len(evidence_object_ids)
    for idx, eo_id in enumerate(evidence_object_ids, start=1):
        _progress_line("dupe_obj", idx, dn, eo_id, tick)
        tick += 1
        duplicate_objs.append(
            build_duplicate_object(
                policy_snapshot_id=policy_snapshot_id,
                evidence_snapshot_id=evidence_snapshot_id,
                toolchain_manifest_id=toolchain_manifest_id,
                evidence_object_id=eo_id,
            )
        )
    _progress_done()
    _eprint(f"  - duplicate_objects_done: {len(duplicate_objs)} in {time.time() - t0:.1f}s")

    _eprint("  - building duplicate clusters")
    clusters = build_duplicate_clusters(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
        duplicates=duplicate_objs,
    )
    duplicate_cluster_ids = [c["duplicate_cluster_id"] for c in clusters]
    _eprint(f"  - duplicate_clusters_done: {len(duplicate_cluster_ids)}")

    # Run index output
    run_core = {
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "evidence_snapshot_id": evidence_snapshot_id,
        "library_root": str(lib_root),
        "file_count": len(files),
    }
    run_id = _make_run_id(run_core)

    run_dir = work_dir / "runs" / run_id
    run_dir.mkdir(parents=True, exist_ok=True)

    run_index = {
        "schema_version": "RunIndexSchema:1",
        "run_id": run_id,
        "created_utc": _utc_now_iso(),
        "run_core": run_core,
        "toolchain_manifest_path": str(toolchain_manifest_path),
        "evidence_object_ids": evidence_object_ids,
        "quality_object_paths": [str(p) for p in (quality_paths or [])],
        "duplicate_cluster_ids": duplicate_cluster_ids,
    }
    (run_dir / "run_index.json").write_bytes(canonical_json_bytes(run_index))

    print("RUN_OK")
    print(f"run_id: {run_id}")
    print(f"run_dir: {run_dir}")
    print(f"policy_snapshot_id: {policy_snapshot_id}")
    print(f"toolchain_manifest_id: {toolchain_manifest_id}")
    print(f"evidence_snapshot_id: {evidence_snapshot_id}")
    print(f"files: {len(files)}")
    print(f"evidence_objects: {len(evidence_object_ids)}")
    print(f"quality_objects: {len(quality_paths or [])}")
    print(f"duplicate_clusters: {len(duplicate_cluster_ids)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

```

## Payload 87

- Message: `d14364a5-b0ed-4979-85ae-3d961f9f78c0` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
./work/bin/run_both.sh

```

## Payload 88

- Message: `d1a5bca8-3b2d-45e7-bb81-36e273059822` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/ids/primitives.py`
- Redactions: 0

```python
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


def compute_toolchain_manifest_id(manifest_core: Any) -> str:
    """
    Locked definition:
      toolchain_manifest_id = blake3("ToolchainManifest:v1\\n" + canonical_json(core) + "\\n")
      as "blake3:<hex>"

    IMPORTANT:
      - `manifest_core` MUST NOT include nondeterministic timestamps (e.g., created_utc).
      - Canonicalization is performed via `canonical_json_bytes`.
    """
    payload = b"ToolchainManifest:v1\n" + canonical_json_bytes(manifest_core) + b"\n"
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

```

## Payload 89

- Message: `d1a5bca8-3b2d-45e7-bb81-36e273059822` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q

```

## Payload 90

- Message: `d438015f-b505-4218-9dd0-f8d473230805` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/run_library.py`
- Redactions: 0

```python
from __future__ import annotations

import argparse
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Callable, Tuple
import inspect
import json

from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.ids.primitives import blake3_id, compute_file_id

from aletheia_forensis.toolchain.build import build_toolchain_manifest
from aletheia_forensis.toolchain.persist import persist_toolchain_manifest

from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot  # type: ignore
from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot  # type: ignore
from aletheia_forensis.evidence.object import persist_evidence_object_immutable  # type: ignore

from aletheia_forensis.dupe_mislabel.duplicate_object import build_duplicate_object  # type: ignore
from aletheia_forensis.dupe_mislabel.duplicate_cluster import build_duplicate_clusters  # type: ignore


VIDEO_SUFFIXES = {".mkv", ".mp4", ".avi", ".mov", ".m4v", ".wmv", ".webm"}


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def _list_video_files(root: Path) -> List[Path]:
    root = root.resolve()
    out: List[Path] = []
    for p in root.rglob("*"):
        if p.is_file() and p.suffix.lower() in VIDEO_SUFFIXES:
            out.append(p)
    out.sort(key=lambda x: x.as_posix())
    return out


def _make_run_id(material: Dict[str, Any]) -> str:
    payload = b"RunIndex:v1\n" + canonical_json_bytes(material) + b"\n"
    return blake3_id(payload)


def _default_policy_stub() -> Dict[str, Any]:
    return {"schema_version": "PolicySnapshotSchema:1", "settings": {}}


def _extract_id(x: Any, *, key: str) -> str:
    """
    Extract a blake3:<hex> ID from common return shapes:
      - direct string
      - dict with key
      - object with attribute key
    """
    if isinstance(x, str):
        return x
    if isinstance(x, dict) and isinstance(x.get(key), str):
        return x[key]
    v = getattr(x, key, None)
    if isinstance(v, str):
        return v
    raise TypeError(f"Could not extract {key!r} from {type(x).__name__}: {x!r}")


def _resolve_quality_runner() -> Callable[..., Any]:
    modname = "aletheia_forensis.runners.quality_snapshot"
    m = __import__(modname, fromlist=["*"])

    public = {k: v for k, v in m.__dict__.items() if not k.startswith("_")}
    candidates: List[Callable[..., Any]] = []

    for name, obj in public.items():
        if callable(obj):
            lname = name.lower()
            if lname.startswith("run_") and ("quality" in lname) and ("snapshot" in lname):
                candidates.append(obj)

    if not candidates:
        for name, obj in public.items():
            if callable(obj) and name.lower().startswith("run_"):
                candidates.append(obj)

    if not candidates:
        for nm in ("main", "run", "runner"):
            obj = public.get(nm)
            if callable(obj):
                candidates.append(obj)

    if len(candidates) == 1:
        return candidates[0]

    if len(candidates) > 1:
        candidates.sort(key=lambda f: len(inspect.signature(f).parameters), reverse=True)
        return candidates[0]

    avail = sorted(public.keys())
    raise ImportError(
        f"Could not resolve quality snapshot runner in {modname}. Available symbols: {avail}"
    )


def _resolve_evidence_object_builder() -> Callable[..., Any]:
    modname = "aletheia_forensis.evidence.object"
    m = __import__(modname, fromlist=["*"])
    public = {k: v for k, v in m.__dict__.items() if not k.startswith("_")}

    EvidenceObject = public.get("EvidenceObject")
    if EvidenceObject is not None and hasattr(EvidenceObject, "from_file"):
        fn = getattr(EvidenceObject, "from_file")
        if callable(fn):
            return fn

    build_candidates: List[Callable[..., Any]] = []
    for name, obj in public.items():
        if callable(obj):
            lname = name.lower()
            if lname.startswith("build_") and ("evidence" in lname) and ("object" in lname):
                build_candidates.append(obj)

    if not build_candidates:
        for name, obj in public.items():
            if callable(obj):
                lname = name.lower()
                if lname.startswith("make_") and ("evidence" in lname) and ("object" in lname):
                    build_candidates.append(obj)

    if len(build_candidates) == 1:
        return build_candidates[0]

    if len(build_candidates) > 1:
        build_candidates.sort(key=lambda f: len(inspect.signature(f).parameters), reverse=True)
        return build_candidates[0]

    avail = sorted(public.keys())
    raise ImportError(
        f"Could not resolve EvidenceObject builder in {modname}. Available symbols: {avail}"
    )


def _call_with_supported_kwargs(fn: Callable[..., Any], **kwargs: Any) -> Any:
    sig = inspect.signature(fn)
    accepted = set(sig.parameters.keys())
    filtered = {k: v for k, v in kwargs.items() if k in accepted}
    if not filtered:
        raise RuntimeError(
            f"Callable {getattr(fn, '__name__', repr(fn))} has unexpected signature: {sig}. "
            f"Provided keys: {sorted(kwargs.keys())}"
        )
    return fn(**filtered)


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(prog="aletheia_forensis.run_library")
    ap.add_argument("--root", required=True, help="Root directory of the library to analyze (read-only).")
    ap.add_argument("--evidence-store", default="evidence_store", help="Evidence store dir (default: ./evidence_store).")
    ap.add_argument("--work-dir", default="work", help="Work dir for run outputs (default: ./work).")
    ap.add_argument("--policy-json", default=None, help="Optional path to policy snapshot JSON.")
    ap.add_argument(
        "--tool",
        action="append",
        default=[],
        help="Tool entry: name,version,binary_hash[,config_hash]. Repeatable.",
    )
    args = ap.parse_args(argv)

    lib_root = Path(args.root).resolve()
    if not lib_root.exists() or not lib_root.is_dir():
        raise SystemExit(f"--root must be an existing directory: {lib_root}")

    evidence_store = Path(args.evidence_store).resolve()
    work_dir = Path(args.work_dir).resolve()

    # 1) Policy snapshot
    if args.policy_json:
        policy_obj = json.loads(Path(args.policy_json).read_text(encoding="utf-8"))
    else:
        policy_obj = _default_policy_stub()

    policy_schema_version = policy_obj.get("schema_version", "PolicySnapshotSchema:1")

    policy_record = persist_policy_snapshot(
        root_config_dir=Path("config"),
        schema_version=policy_schema_version,
        policy_obj=policy_obj,
    )
    policy_snapshot_id = _extract_id(policy_record, key="policy_snapshot_id")

    # 2) Toolchain manifest
    tools: List[Dict[str, Any]] = []
    for item in args.tool:
        parts = [p.strip() for p in item.split(",")]
        if len(parts) not in (3, 4):
            raise SystemExit("--tool must be: name,version,binary_hash[,config_hash]")
        t: Dict[str, Any] = {"name": parts[0], "version_string": parts[1], "binary_hash": parts[2]}
        t["config_hash"] = parts[3] if len(parts) == 4 else None
        tools.append(t)

    if not tools:
        tools = [
            {
                "name": "ffprobe",
                "version_string": "unknown",
                "binary_hash": "blake3:" + ("0" * 64),
                "config_hash": None,
            }
        ]

    toolchain_manifest = build_toolchain_manifest(policy_snapshot_id=policy_snapshot_id, tools=tools)
    toolchain_manifest_path = persist_toolchain_manifest(
        root_evidence_dir=evidence_store,
        toolchain_manifest=toolchain_manifest,
    )
    toolchain_manifest_id = toolchain_manifest["toolchain_manifest_id"]

    # 3) Enumerate files
    files = _list_video_files(lib_root)
    if not files:
        raise SystemExit(f"No video files found under: {lib_root}")

    # 4) Evidence snapshot files list
    file_entries: List[Tuple[str, int]] = []
    for p in files:
        fid, size = compute_file_id(p)
        file_entries.append((fid, size))

    # 5) Evidence snapshot
    evidence_snapshot = persist_evidence_snapshot(
        root_evidence_dir=evidence_store,
        policy_snapshot_id=policy_snapshot_id,
        extractors=[],
        files=file_entries,
    )
    evidence_snapshot_id = _extract_id(evidence_snapshot, key="evidence_snapshot_id")

    # 6) Evidence objects
    evidence_object_builder = _resolve_evidence_object_builder()
    evidence_object_ids: List[str] = []

    for p in files:
        eo = _call_with_supported_kwargs(
            evidence_object_builder,
            path=p,
            file_path=p,
            policy_snapshot_id=policy_snapshot_id,
            evidence_snapshot_id=evidence_snapshot_id,
            toolchain_manifest_id=toolchain_manifest_id,
        )

        persist_evidence_object_immutable(
            root_evidence_dir=evidence_store,
            evidence_object=eo,
        )

        eo_id = getattr(eo, "evidence_object_id", None)
        if eo_id is None and isinstance(eo, dict):
            eo_id = eo.get("evidence_object_id")

        if not isinstance(eo_id, str):
            raise RuntimeError(
                "Could not determine evidence_object_id from built EvidenceObject. "
                f"type={type(eo)} keys={(list(eo.keys()) if isinstance(eo, dict) else 'n/a')}"
            )

        evidence_object_ids.append(eo_id)

    # 7) Quality runner
    quality_runner = _resolve_quality_runner()
    quality_paths = _call_with_supported_kwargs(
        quality_runner,
        root_evidence_dir=evidence_store,
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
    )

    # 8) Duplicate clustering
    duplicate_objs = [
        build_duplicate_object(
            policy_snapshot_id=policy_snapshot_id,
            evidence_snapshot_id=evidence_snapshot_id,
            toolchain_manifest_id=toolchain_manifest_id,
            evidence_object_id=eo_id,
        )
        for eo_id in evidence_object_ids
    ]

    clusters = build_duplicate_clusters(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
        duplicates=duplicate_objs,
    )
    duplicate_cluster_ids = [c["duplicate_cluster_id"] for c in clusters]

    # 9) Run index output
    run_core = {
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "evidence_snapshot_id": evidence_snapshot_id,
        "library_root": str(lib_root),
        "file_count": len(files),
    }
    run_id = _make_run_id(run_core)

    run_dir = work_dir / "runs" / run_id
    run_dir.mkdir(parents=True, exist_ok=True)

    run_index = {
        "schema_version": "RunIndexSchema:1",
        "run_id": run_id,
        "created_utc": _utc_now_iso(),
        "run_core": run_core,
        "toolchain_manifest_path": str(toolchain_manifest_path),
        "evidence_object_ids": evidence_object_ids,
        "quality_object_paths": [str(p) for p in (quality_paths or [])],
        "duplicate_cluster_ids": duplicate_cluster_ids,
    }
    (run_dir / "run_index.json").write_bytes(canonical_json_bytes(run_index))

    print("RUN_OK")
    print(f"run_id: {run_id}")
    print(f"run_dir: {run_dir}")
    print(f"policy_snapshot_id: {policy_snapshot_id}")
    print(f"toolchain_manifest_id: {toolchain_manifest_id}")
    print(f"evidence_snapshot_id: {evidence_snapshot_id}")
    print(f"files: {len(files)}")
    print(f"evidence_objects: {len(evidence_object_ids)}")
    print(f"quality_objects: {len(quality_paths or [])}")
    print(f"duplicate_clusters: {len(duplicate_cluster_ids)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

```

## Payload 91

- Message: `d438015f-b505-4218-9dd0-f8d473230805` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
./work/bin/run_both.sh

```

## Payload 92

- Message: `d70438f5-adeb-4abb-9d60-9e1c2c636e89` (assistant, channel final)
- Language: `text`
- Nearby path hints: none
- Redactions: 0

```text
PROJECT: Aletheia Forensis
CHAT: Archive Naming & Presentation — Templates / Profiles (IMPLEMENTATION / HARDENING)
ROLE: IMPLEMENTATION-ONLY (NO CHANGES TO LOCKED SUBSYSTEM CONTRACTS)

📌 PROJECT CHARTER (AUTHORITATIVE – DO NOT MODIFY) 🎬
Purpose

Aletheia Forensis defines and enforces truth, quality, and correctness for a personal movie library. Its purpose is to:

determine what each video file actually contains

detect and explain errors (mislabels, duplicates, inferior versions)

rank versions by objective playback quality

produce trusted, reviewable outputs, including a complete movie archive list

The system analyzes, explains, and proposes — it never silently acts.

Primary Objectives (priority order)
Establish truth

What movie does each file represent?

Is it mislabeled?

Is it duplicate content?

Enforce correctness

Duplicate content under different names is always an error

Mislabeling must be identified and explained

Assess quality

Quality is objective playback quality

Visual quality dominates, audio second

Protect data

Read-only by default

No destructive actions without explicit human approval

All actions reversible

Produce trusted outputs

QC reports

Proposed correction plans (dry-run)

Canonical movie archive list

Core Principles (non-negotiable)

Determinism

Evidence over assumption

Safety by design

Human authority

Silence/refusal is preferable to being wrong

Evidence Hierarchy (highest to lowest authority)

Local, verifiable evidence (fingerprints, hashes, runtime, streams, observable playback)

Derived local inference

Online evidence (advisory only)

Descriptive metadata (never authoritative)

Conflicting authoritative evidence halts action.

Identity Rules

A movie identity is defined by:

Title

Release year

Cut / edition

Different cuts are always separate identities.

Quality Rules (locked)

Quality is objective playback quality

Visual > Audio > Evidence Completeness

Any lack of evidence lowers score

Ambiguity is a negative signal

Playback Quality (PQ) is monotonic

Evidence Completeness (EC) may change as evidence is added

Final Constraint

When unsure, the system must stop.

END PROJECT CHARTER


────────────────────────────────────────
ARCHIVE NAMING & PRESENTATION — HARDENING SCOPE
────────────────────────────────────────

PURPOSE
- Implement user-configurable, deterministic naming templates/profiles used for:
  - proposed rename/move destinations (dry-run)
  - archive list presentation outputs
- Naming is DESCRIPTIVE ONLY and must never influence identity, quality, stop-states, or safety decisions.

NON-NEGOTIABLE GOVERNANCE (LOCKED)
- Naming is descriptive-only.
- Naming MUST NOT influence: identity resolution, PQ/EC, dupe/mislabel decisions, stop-states, termination outcomes, or safety approvals.
- Advisory/online metadata MUST NOT be used for naming fields in v1.
- Determinism envelope must include the naming profile/template identity:
  - any naming change forces new plan IDs and invalidates approvals.
- Schema version enforcement: unknown versions hard-fail.

IMPLEMENTATION TARGETS (EXPECTED MODULE HOMES)
- src/aletheia_forensis/archive/naming_templates/
- src/aletheia_forensis/archive/naming_schemas/
- src/aletheia_forensis/archive/naming.py (renderer entry)
(Use the existing tree as authoritative; do not invent new package roots.)

SCOPE (IN)
- NamingTemplateSchema:1 (JSON Schema)
- NamingProfileSchema:1 (selectable profile referencing template + policy knobs)
- Deterministic renderer: (profile/template + authoritative artifact bundle) -> string + diagnostics
- Deterministic filesystem sanitizer rules
- Test suite:
  - determinism invariants
  - optional block omission (no dangling separators)
  - schema hard-fails
  - sanitizer invariants

SCOPE (OUT)
- No subsystem redesign
- No online fields (rating/genre/studio) in v1 filenames
- No execution engine changes (Subsystem 5)
- No termination changes (Subsystem 6 Termination is LOCKED)

INITIAL FIELD VOCABULARY (AUTHORITATIVE ONLY)
Identity-derived:
- title
- year
- cut / edition

Quality-derived:
- pq_level
- ec_score

Evidence-derived:
- resolution
- video_codec
- bit_depth
- hdr_format
- audio_codec
- audio_channels

EXPLICITLY EXCLUDED (v1)
- imdb_rating, genre, studio, anything online
- descriptive metadata inputs (original filenames/folders)

RENDERING POLICY CHOICE (MUST LOCK)
- Missing field behavior in NON-optional context:
  (A) hard-fail, OR (B) deterministic placeholder
Default recommendation: hard-fail.

END START BLOCK

```

## Payload 93

- Message: `dcafc197-b9b7-4ea6-b6c4-eec6972bbb7e` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/run_library.py`
- Redactions: 0

```python
from __future__ import annotations

import argparse
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Callable
import inspect
import json

from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.ids.primitives import blake3_id

from aletheia_forensis.toolchain.build import build_toolchain_manifest
from aletheia_forensis.toolchain.persist import persist_toolchain_manifest

from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot  # type: ignore
from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot  # type: ignore
from aletheia_forensis.evidence.object import EvidenceObject, persist_evidence_object_immutable  # type: ignore

from aletheia_forensis.dupe_mislabel.duplicate_object import build_duplicate_object  # type: ignore
from aletheia_forensis.dupe_mislabel.duplicate_cluster import build_duplicate_clusters  # type: ignore


VIDEO_SUFFIXES = {".mkv", ".mp4", ".avi", ".mov", ".m4v", ".wmv", ".webm"}


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def _list_video_files(root: Path) -> List[Path]:
    root = root.resolve()
    out: List[Path] = []
    for p in root.rglob("*"):
        if p.is_file() and p.suffix.lower() in VIDEO_SUFFIXES:
            out.append(p)
    out.sort(key=lambda x: x.as_posix())
    return out


def _make_run_id(material: Dict[str, Any]) -> str:
    payload = b"RunIndex:v1\n" + canonical_json_bytes(material) + b"\n"
    return blake3_id(payload)


def _default_policy_stub() -> Dict[str, Any]:
    # Replace with a real policy JSON via --policy-json when ready.
    return {"schema_version": "PolicySnapshotSchema:1", "settings": {}}


def _resolve_quality_runner() -> Callable[..., Any]:
    """
    Resolve the quality snapshot runner callable from aletheia_forensis.runners.quality_snapshot
    without assuming a specific exported name.
    """
    modname = "aletheia_forensis.runners.quality_snapshot"
    m = __import__(modname, fromlist=["*"])

    public = {k: v for k, v in m.__dict__.items() if not k.startswith("_")}
    candidates: List[Callable[..., Any]] = []

    # Prefer run_* containing both "quality" and "snapshot"
    for name, obj in public.items():
        if callable(obj):
            lname = name.lower()
            if lname.startswith("run_") and ("quality" in lname) and ("snapshot" in lname):
                candidates.append(obj)

    # Otherwise any run_*
    if not candidates:
        for name, obj in public.items():
            if callable(obj) and name.lower().startswith("run_"):
                candidates.append(obj)

    # Otherwise try main-like
    if not candidates:
        for nm in ("main", "run", "runner"):
            obj = public.get(nm)
            if callable(obj):
                candidates.append(obj)

    if len(candidates) == 1:
        return candidates[0]

    if len(candidates) > 1:
        # Prefer the one with the most parameters (usually the orchestrator)
        candidates.sort(key=lambda f: len(inspect.signature(f).parameters), reverse=True)
        return candidates[0]

    avail = sorted(public.keys())
    raise ImportError(
        f"Could not resolve quality snapshot runner in {modname}. Available symbols: {avail}"
    )


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(prog="aletheia_forensis.run_library")
    ap.add_argument("--root", required=True, help="Root directory of the library to analyze (read-only).")
    ap.add_argument("--evidence-store", default="evidence_store", help="Evidence store dir (default: ./evidence_store).")
    ap.add_argument("--work-dir", default="work", help="Work dir for run outputs (default: ./work).")
    ap.add_argument("--policy-json", default=None, help="Optional path to policy snapshot JSON.")
    ap.add_argument(
        "--tool",
        action="append",
        default=[],
        help="Tool entry: name,version,binary_hash[,config_hash]. Repeatable.",
    )
    args = ap.parse_args(argv)

    lib_root = Path(args.root).resolve()
    if not lib_root.exists() or not lib_root.is_dir():
        raise SystemExit(f"--root must be an existing directory: {lib_root}")

    evidence_store = Path(args.evidence_store).resolve()
    work_dir = Path(args.work_dir).resolve()

    # 1) Policy snapshot
    if args.policy_json:
        policy_obj = json.loads(Path(args.policy_json).read_text(encoding="utf-8"))
    else:
        policy_obj = _default_policy_stub()

    policy_snapshot_id = persist_policy_snapshot(
        root_config_dir=Path("config"),
        policy_obj=policy_obj,
    )

    # 2) Toolchain manifest
    tools: List[Dict[str, Any]] = []
    for item in args.tool:
        parts = [p.strip() for p in item.split(",")]
        if len(parts) not in (3, 4):
            raise SystemExit("--tool must be: name,version,binary_hash[,config_hash]")
        t: Dict[str, Any] = {"name": parts[0], "version_string": parts[1], "binary_hash": parts[2]}
        t["config_hash"] = parts[3] if len(parts) == 4 else None
        tools.append(t)

    if not tools:
        # Placeholder manifest entry; replace with real hashes when you wire tool hashing.
        tools = [
            {
                "name": "ffprobe",
                "version_string": "unknown",
                "binary_hash": "blake3:" + ("0" * 64),
                "config_hash": None,
            }
        ]

    toolchain_manifest = build_toolchain_manifest(policy_snapshot_id=policy_snapshot_id, tools=tools)
    toolchain_manifest_path = persist_toolchain_manifest(
        root_evidence_dir=evidence_store,
        toolchain_manifest=toolchain_manifest,
    )
    toolchain_manifest_id = toolchain_manifest["toolchain_manifest_id"]

    # 3) Enumerate files
    files = _list_video_files(lib_root)
    if not files:
        raise SystemExit(f"No video files found under: {lib_root}")

    # 4) Evidence snapshot
    # NOTE: Your evidence snapshot persistence API currently accepts files/extractors;
    # this runner spine is using a minimal call. If your snapshot requires file list,
    # we’ll adjust when it errors.
    evidence_snapshot = persist_evidence_snapshot(
        root_evidence_dir=evidence_store,
        policy_snapshot_id=policy_snapshot_id,
        extractors=[],
        files=[],
    )
    evidence_snapshot_id = evidence_snapshot["evidence_snapshot_id"]

    # 5) Evidence objects
    evidence_object_ids: List[str] = []
    for p in files:
        # If EvidenceObject.from_file is not your API, the next traceback will tell us.
        eo = EvidenceObject.from_file(  # type: ignore[attr-defined]
            path=p,
            policy_snapshot_id=policy_snapshot_id,
            evidence_snapshot_id=evidence_snapshot_id,
            toolchain_manifest_id=toolchain_manifest_id,
        )
        persist_evidence_object_immutable(
            root_evidence_dir=evidence_store,
            evidence_object=eo,
        )
        evidence_object_ids.append(eo.evidence_object_id)  # type: ignore[attr-defined]

    # 6) Quality runner
    quality_runner = _resolve_quality_runner()
    sig = inspect.signature(quality_runner)

    kwargs: Dict[str, Any] = {}
    for k in sig.parameters.keys():
        if k == "root_evidence_dir":
            kwargs[k] = evidence_store
        elif k == "policy_snapshot_id":
            kwargs[k] = policy_snapshot_id
        elif k == "evidence_snapshot_id":
            kwargs[k] = evidence_snapshot_id
        elif k == "toolchain_manifest_id":
            kwargs[k] = toolchain_manifest_id

    if not kwargs:
        raise RuntimeError(
            f"Quality runner {quality_runner.__name__} has unexpected signature: {sig}. "
            "Expected keyword args including root_evidence_dir/policy_snapshot_id/evidence_snapshot_id/toolchain_manifest_id."
        )

    quality_paths = quality_runner(**kwargs)

    # 7) Duplicate clustering
    duplicate_objs = [
        build_duplicate_object(
            policy_snapshot_id=policy_snapshot_id,
            evidence_snapshot_id=evidence_snapshot_id,
            toolchain_manifest_id=toolchain_manifest_id,
            evidence_object_id=eo_id,
        )
        for eo_id in evidence_object_ids
    ]

    clusters = build_duplicate_clusters(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
        duplicates=duplicate_objs,
    )
    duplicate_cluster_ids = [c["duplicate_cluster_id"] for c in clusters]

    # 8) Run index output
    run_core = {
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "evidence_snapshot_id": evidence_snapshot_id,
        "library_root": str(lib_root),
        "file_count": len(files),
    }
    run_id = _make_run_id(run_core)

    run_dir = work_dir / "runs" / run_id
    run_dir.mkdir(parents=True, exist_ok=True)

    run_index = {
        "schema_version": "RunIndexSchema:1",
        "run_id": run_id,
        "created_utc": _utc_now_iso(),
        "run_core": run_core,
        "toolchain_manifest_path": str(toolchain_manifest_path),
        "evidence_object_ids": evidence_object_ids,
        "quality_object_paths": [str(p) for p in (quality_paths or [])],
        "duplicate_cluster_ids": duplicate_cluster_ids,
    }
    (run_dir / "run_index.json").write_bytes(canonical_json_bytes(run_index))

    print("RUN_OK")
    print(f"run_id: {run_id}")
    print(f"run_dir: {run_dir}")
    print(f"policy_snapshot_id: {policy_snapshot_id}")
    print(f"toolchain_manifest_id: {toolchain_manifest_id}")
    print(f"evidence_snapshot_id: {evidence_snapshot_id}")
    print(f"files: {len(files)}")
    print(f"evidence_objects: {len(evidence_object_ids)}")
    print(f"quality_objects: {len(quality_paths or [])}")
    print(f"duplicate_clusters: {len(duplicate_cluster_ids)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

```

## Payload 94

- Message: `dcafc197-b9b7-4ea6-b6c4-eec6972bbb7e` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
cat > src/aletheia_forensis/run_library.py <<'EOF'
# (PASTE THE ENTIRE FILE CONTENT HERE)
EOF

```

## Payload 95

- Message: `dcafc197-b9b7-4ea6-b6c4-eec6972bbb7e` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/run_library.py`
- Redactions: 0

```bash
./work/bin/run_both.sh

```

## Payload 96

- Message: `ddad0840-4d14-446c-a59b-d6ab873c74ad` (assistant, channel final)
- Language: `text`
- Nearby path hints: none
- Redactions: 0

```text
PROJECT: Aletheia Forensis
CHAT: Subsystem 6a — Naming & Presentation Policy (IMPLEMENTATION / HARDENING)
ROLE: IMPLEMENTATION-ONLY (NO CHANGES TO LOCKED SUBSYSTEM CONTRACTS)

📌 PROJECT CHARTER (AUTHORITATIVE – DO NOT MODIFY) 🎬
Purpose

Aletheia Forensis defines and enforces truth, quality, and correctness for a personal movie library. Its purpose is to:

determine what each video file actually contains

detect and explain errors (mislabels, duplicates, inferior versions)

rank versions by objective playback quality

produce trusted, reviewable outputs, including a complete movie archive list

The system analyzes, explains, and proposes — it never silently acts.

Primary Objectives (priority order)
Establish truth

What movie does each file represent?

Is it mislabeled?

Is it duplicate content?

Enforce correctness

Duplicate content under different names is always an error

Mislabeling must be identified and explained

Assess quality

Quality is objective, explainable, and evidence-based

Visual quality dominates, audio second

Protect data

Read-only by default

No destructive actions without explicit human approval

All actions reversible

Produce trusted outputs

QC reports

Proposed correction plans (dry-run)

Canonical movie archive list

Core Principles (non-negotiable)

Determinism

Evidence over assumption

Safety by design

Human authority

Silence/refusal is preferable to being wrong

Evidence Hierarchy (highest to lowest authority)

Local, verifiable evidence (fingerprints, hashes, runtime, streams, observable playback)

Derived local inference

Online evidence (advisory only)

Descriptive metadata (never authoritative)

Conflicting authoritative evidence halts action.

Identity Rules

A movie identity is defined by:

Title

Release year

Cut / edition

Different cuts are always separate identities.

Quality Rules (locked)

Quality is objective playback quality

Visual > Audio > Evidence Completeness

Any lack of evidence lowers score

Ambiguity is a negative signal

Playback Quality (PQ) is monotonic

Evidence Completeness (EC) may change as evidence is added

Final Constraint

When unsure, the system must stop.

END PROJECT CHARTER


────────────────────────────────────────
SUBSYSTEM 6a — NAMING & PRESENTATION POLICY
IMPLEMENTATION / HARDENING CHAT
────────────────────────────────────────

PURPOSE
- Define deterministic, user-configurable filename/folder naming that is:
  - strictly DESCRIPTIVE (never authoritative)
  - derived ONLY from authoritative artifacts
  - applied only at “proposal/plan render” and “execution” time
- Provide a schema-validated template grammar + renderer that produces:
  - stable outputs (deterministic)
  - safe omission behavior (optional blocks)
  - filesystem-safe strings (sanitization rules are deterministic)

NON-NEGOTIABLE GOVERNANCE (LOCKED)
- Naming is DESCRIPTIVE ONLY.
  - Naming MUST NOT influence identity resolution, quality ranking, dupe/mislabel decisions, stop-states, or safety approval.
- Advisory and online data MUST NOT be used for naming fields unless explicitly classified as non-authoritative display-only overlay (out of scope for 6a v1).
- Determinism envelope must include the naming policy/template identity:
  - Any change to naming template/profile MUST invalidate approvals and produce new plan IDs.
- Strict schema compatibility enforcement:
  - Unknown schema versions hard-fail.
- Stop-state algebra remains authoritative; 6a cannot introduce new states.

SCOPE (IN)
- Add NamingTemplateSchema:1 (JSON Schema)
- Add NamingProfileSchema:1 (named profiles that reference templates)
- Add renderer (pure function) that accepts:
  - NamingTemplate/Profile
  - authoritative input bundle (IdentityObject, EvidenceObject, QualityObject, etc.)
  - returns a deterministic name string + diagnostics
- Add a filesystem-safe sanitizer (deterministic, documented)
- Add tests:
  - determinism for equivalent inputs
  - optional block omission (no dangling separators/brackets)
  - schema hard-fail tests
  - invalid field hard-fail tests
  - sanitizer invariants

SCOPE (OUT)
- No changes to subsystems 1–5 sealed logic or schemas
- No “online” metadata (rating/genre) in filenames in v1
- No media editing (Subsystem 7)
- No catalog output formats (Subsystem 6 mainline; handled separately)
- No UI (later integration)

INTEGRATION TARGETS (READ-ONLY)
- Subsystem 4 CorrectionPlan rendering/execution:
  - Use NamingProfile to propose rename/move destinations
  - Ensure plan core includes naming_profile_id / naming_template_id (determinism + approval invalidation)
- Subsystem 5 Safety:
  - approval scope-lock must include naming profile/template identifier so a template change forces re-approval

────────────────────────────────────────
LOCKED FIELD VOCABULARY (INITIAL, SAFE SET)
(Fields are references to authoritative artifacts only.)
────────────────────────────────────────

Identity-derived (authoritative, Subsystem 2)
- title
- year
- cut
- edition
- identity_id (optional exposure)

Quality-derived (authoritative, Subsystem 3)
- pq_level
- ec_score

Evidence-derived (authoritative, Subsystem 1)
- resolution
- video_codec
- video_bit_depth
- hdr_format
- audio_codec
- audio_channels
- runtime_minutes

System-derived (safe, descriptive)
- container
- file_ext

EXPLICITLY EXCLUDED (v1)
- imdb_rating
- genre
- studio
- filename/foldername-derived components
- online metadata of any kind

────────────────────────────────────────
TEMPLATE GRAMMAR DIRECTION (GUIDANCE)
────────────────────────────────────────

We will implement a minimal, schema-validatable grammar (NOT a scripting language):

- components[] supports:
  - { "literal": "..." }
  - { "field": "<enum>" }
  - { "optional": [ components... ] }  # omit whole block if any referenced field is missing/empty
  - { "join": { "sep": " ", "items": [components...] } }  # optional, deterministic join

Rendering rules:
- If a field is missing/empty:
  - in non-optional context: hard-fail OR render placeholder (must choose one policy and lock it)
  - in optional context: omit the whole optional block
- Sanitization:
  - deterministic replacements for forbidden filesystem characters
  - collapse repeated whitespace
  - trim ends
  - ensure non-empty output

DEFAULT PROFILES (TO IMPLEMENT)
- minimal
- quality_focused
- archival

END SUBSYSTEM 6a START BLOCK

```

## Payload 97

- Message: `ee93e2e3-476f-4fa0-baf5-b509eb3affdb` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/run_library.py`
- Redactions: 0

```python
from __future__ import annotations

import argparse
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Callable
import json
import inspect

from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.ids.primitives import blake3_id

from aletheia_forensis.toolchain.build import build_toolchain_manifest
from aletheia_forensis.toolchain.persist import persist_toolchain_manifest

from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot  # type: ignore
from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot  # type: ignore
from aletheia_forensis.evidence.object import EvidenceObject, persist_evidence_object_immutable  # type: ignore

# dupe/mislabel
from aletheia_forensis.dupe_mislabel.duplicate_object import build_duplicate_object  # type: ignore
from aletheia_forensis.dupe_mislabel.duplicate_cluster import build_duplicate_clusters  # type: ignore


VIDEO_SUFFIXES = {".mkv", ".mp4", ".avi", ".mov", ".m4v", ".wmv", ".webm"}


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def _list_video_files(root: Path) -> List[Path]:
    root = root.resolve()
    out: List[Path] = []
    for p in root.rglob("*"):
        if p.is_file() and p.suffix.lower() in VIDEO_SUFFIXES:
            out.append(p)
    out.sort(key=lambda x: x.as_posix())
    return out


def _make_run_id(material: Dict[str, Any]) -> str:
    payload = b"RunIndex:v1\n" + canonical_json_bytes(material) + b"\n"
    return blake3_id(payload)


def _default_policy_stub() -> Dict[str, Any]:
    return {"schema_version": "PolicySnapshotSchema:1", "settings": {}}


def _try_import_identity_builders():
    """
    Returns (build_identity_object, persist_identity_object) or (None, None).
    """
    try:
        from aletheia_forensis.identity.build import build_identity_object  # type: ignore
    except Exception:
        return None, None

    persist_fn = None
    # likely candidates
    for modname, fnname in [
        ("aletheia_forensis.identity.object", "persist_identity_object_immutable"),
        ("aletheia_forensis.identity.object", "persist_identity_object"),
        ("aletheia_forensis.identity.persist", "persist_identity_object_immutable"),
        ("aletheia_forensis.identity.persist", "persist_identity_object"),
    ]:
        try:
            m = __import__(modname, fromlist=[fnname])
            persist_fn = getattr(m, fnname)
            break
        except Exception:
            continue

    return build_identity_object, persist_fn


def _resolve_quality_runner() -> Callable[..., Any]:
    """
    Resolve the quality snapshot runner callable from aletheia_forensis.runners.quality_snapshot
    without assuming an exported name.

    Strategy:
    - import module
    - look for obvious callables: run_* containing 'quality' and 'snapshot'
    - otherwise pick the only public callable starting with run_
    - otherwise fail with a clear symbol dump
    """
    modname = "aletheia_forensis.runners.quality_snapshot"
    m = __import__(modname, fromlist=["*"])

    candidates: List[Callable[..., Any]] = []
    public = {k: v for k, v in m.__dict__.items() if not k.startswith("_")}

    for name, obj in public.items():
        if callable(obj):
            lname = name.lower()
            if lname.startswith("run_") and ("quality" in lname) and ("snapshot" in lname):
                candidates.append(obj)

    if not candidates:
        for name, obj in public.items():
            if callable(obj) and name.lower().startswith("run_"):
                candidates.append(obj)

    # If still none, try main-like
    if not candidates:
        for nm in ("main", "run", "runner"):
            obj = public.get(nm)
            if callable(obj):
                candidates.append(obj)

    if len(candidates) == 1:
        return candidates[0]

    if len(candidates) > 1:
        # Prefer the one with the most parameters (likely the real runner)
        candidates.sort(key=lambda f: len(inspect.signature(f).parameters), reverse=True)
        return candidates[0]

    # Fail with a helpful message
    avail = sorted(public.keys())
    raise ImportError(
        f"Could not resolve quality snapshot runner in {modname}. "
        f"Available symbols: {avail}"
    )


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(prog="aletheia_forensis.run_library")
    ap.add_argument("--root", required=True, help="Root directory of the movie library to analyze (read-only).")
    ap.add_argument("--evidence-store", default="evidence_store", help="Evidence store dir (default: ./evidence_store).")
    ap.add_argument("--work-dir", default="work", help="Work dir for run outputs (default: ./work).")
    ap.add_argument("--policy-json", default=None, help="Optional path to policy snapshot JSON.")
    ap.add_argument("--tool", action="append", default=[], help="Tool entry: name,version,binary_hash[,config_hash]. Repeatable.")
    args = ap.parse_args(argv)

    lib_root = Path(args.root).resolve()
    if not lib_root.exists() or not lib_root.is_dir():
        raise SystemExit(f"--root must be an existing directory: {lib_root}")

    evidence_store = Path(args.evidence_store).resolve()
    work_dir = Path(args.work_dir).resolve()

    # 1) Policy snapshot
    if args.policy_json:
        policy_obj = json.loads(Path(args.policy_json).read_text(encoding="utf-8"))
    else:
        policy_obj = _default_policy_stub()

    policy_snapshot_id = persist_policy_snapshot(
        root_policy_dir=Path("config") / "policies",
        policy_obj=policy_obj,
    )

    # 2) Toolchain manifest
    tools: List[Dict[str, Any]] = []
    for item in args.tool:
        parts = [p.strip() for p in item.split(",")]
        if len(parts) not in (3, 4):
            raise SystemExit("--tool must be: name,version,binary_hash[,config_hash]")
        t: Dict[str, Any] = {"name": parts[0], "version_string": parts[1], "binary_hash": parts[2]}
        t["config_hash"] = parts[3] if len(parts) == 4 else None
        tools.append(t)

    if not tools:
        tools = [{"name": "ffprobe", "version_string": "unknown", "binary_hash": "blake3:" + ("0" * 64), "config_hash": None}]

    toolchain_manifest = build_toolchain_manifest(policy_snapshot_id=policy_snapshot_id, tools=tools)
    toolchain_manifest_path = persist_toolchain_manifest(root_evidence_dir=evidence_store, toolchain_manifest=toolchain_manifest)
    toolchain_manifest_id = toolchain_manifest["toolchain_manifest_id"]

    # 3) Enumerate files
    files = _list_video_files(lib_root)
    if not files:
        raise SystemExit(f"No video files found under: {lib_root}")

    # 4) Evidence snapshot
    evidence_snapshot = persist_evidence_snapshot(
        root_evidence_dir=evidence_store,
        policy_snapshot_id=policy_snapshot_id,
        extractors=[],
        files=[],
    )
    evidence_snapshot_id = evidence_snapshot["evidence_snapshot_id"]

    # 5) Evidence objects
    evidence_object_ids: List[str] = []
    for p in files:
        # If this API differs in your Evidence subsystem, adjust THIS block only.
        eo = EvidenceObject.from_file(  # type: ignore[attr-defined]
            path=p,
            policy_snapshot_id=policy_snapshot_id,
            evidence_snapshot_id=evidence_snapshot_id,
            toolchain_manifest_id=toolchain_manifest_id,
        )
        persist_evidence_object_immutable(root_evidence_dir=evidence_store, evidence_object=eo)
        evidence_object_ids.append(eo.evidence_object_id)  # type: ignore[attr-defined]

    # 6) Quality runner (resolved dynamically)
    quality_runner = _resolve_quality_runner()

    # Call style: prefer keyword args if supported
    sig = inspect.signature(quality_runner)
    kwargs = {}
    for k in sig.parameters.keys():
        if k == "root_evidence_dir":
            kwargs[k] = evidence_store
        elif k == "policy_snapshot_id":
            kwargs[k] = policy_snapshot_id
        elif k == "evidence_snapshot_id":
            kwargs[k] = evidence_snapshot_id
        elif k == "toolchain_manifest_id":
            kwargs[k] = toolchain_manifest_id

    if kwargs:
        quality_paths = quality_runner(**kwargs)
    else:
        # If the runner takes positional args only, you will hit here; we then fail loudly.
        raise RuntimeError(
            f"Quality runner {quality_runner.__name__} has unexpected signature: {sig}. "
            "Expected keyword args including root_evidence_dir/policy_snapshot_id/evidence_snapshot_id/toolchain_manifest_id."
        )

    # 7) Duplicate clustering
    duplicate_objs = [
        build_duplicate_object(
            policy_snapshot_id=policy_snapshot_id,
            evidence_snapshot_id=evidence_snapshot_id,
            toolchain_manifest_id=toolchain_manifest_id,
            evidence_object_id=eo_id,
        )
        for eo_id in evidence_object_ids
    ]
    clusters = build_duplicate_clusters(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
        duplicates=duplicate_objs,
    )
    duplicate_cluster_ids = [c["duplicate_cluster_id"] for c in clusters]

    # 8) Work output
    run_core = {
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "evidence_snapshot_id": evidence_snapshot_id,
        "library_root": str(lib_root),
        "file_count": len(files),
    }
    run_id = _make_run_id(run_core)

    run_dir = work_dir / "runs" / run_id
    run_dir.mkdir(parents=True, exist_ok=True)

    run_index = {
        "schema_version": "RunIndexSchema:1",
        "run_id": run_id,
        "created_utc": _utc_now_iso(),
        "run_core": run_core,
        "toolchain_manifest_path": str(toolchain_manifest_path),
        "evidence_object_ids": evidence_object_ids,
        "quality_object_paths": [str(p) for p in (quality_paths or [])],
        "duplicate_cluster_ids": duplicate_cluster_ids,
    }
    (run_dir / "run_index.json").write_bytes(canonical_json_bytes(run_index))

    print("RUN_OK")
    print(f"run_id: {run_id}")
    print(f"run_dir: {run_dir}")
    print(f"policy_snapshot_id: {policy_snapshot_id}")
    print(f"toolchain_manifest_id: {toolchain_manifest_id}")
    print(f"evidence_snapshot_id: {evidence_snapshot_id}")
    print(f"files: {len(files)}")
    print(f"evidence_objects: {len(evidence_object_ids)}")
    print(f"quality_objects: {len(quality_paths or [])}")
    print(f"duplicate_clusters: {len(duplicate_cluster_ids)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

```

## Payload 98

- Message: `ee93e2e3-476f-4fa0-baf5-b509eb3affdb` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
sed -n '1,60p' src/aletheia_forensis/run_library.py

```

## Payload 99

- Message: `ee93e2e3-476f-4fa0-baf5-b509eb3affdb` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/run_library.py`
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m aletheia_forensis.run_library --root /path/to/movies

```

## Payload 100

- Message: `f3cf4d43-5852-4e7d-be60-aaad530904ff` (assistant, channel final)
- Language: `python`
- Nearby path hints: `run_index.json`, `src/aletheia_forensis/run_library.py`
- Redactions: 0

```python
from __future__ import annotations

import argparse
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Iterable, List, Tuple
import json

from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.ids.primitives import blake3_id

# Toolchain manifest (now implemented + tested)
from aletheia_forensis.toolchain.build import build_toolchain_manifest
from aletheia_forensis.toolchain.persist import persist_toolchain_manifest

# ---------------------------------------------------------------------
# NOTE:
# The imports below may need tiny adjustment to match your existing API
# names for policy/evidence runners/persist functions.
# Keep the run spine stable; only change imports + function names.
# ---------------------------------------------------------------------

# Policy snapshot
from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot  # type: ignore

# Evidence snapshot + evidence objects
from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot  # type: ignore
from aletheia_forensis.evidence.object import persist_evidence_object_immutable  # type: ignore
from aletheia_forensis.evidence.object import EvidenceObject  # type: ignore

# Identity objects (if you have a runner; otherwise skip identity persistence for now)
from aletheia_forensis.identity.build import build_identity_object  # type: ignore
from aletheia_forensis.identity.object import persist_identity_object_immutable  # type: ignore

# Quality runner
from aletheia_forensis.runners.quality_snapshot import run_quality_for_evidence_snapshot  # type: ignore

# Dupe/mislabel pipeline pieces
from aletheia_forensis.dupe_mislabel.duplicate_object import build_duplicate_object  # type: ignore
from aletheia_forensis.dupe_mislabel.duplicate_cluster import build_duplicate_clusters  # type: ignore
from aletheia_forensis.dupe_mislabel.mislabel_object import build_mislabel_object  # type: ignore
from aletheia_forensis.dupe_mislabel.correction_plan import build_correction_plan  # type: ignore


VIDEO_SUFFIXES = {".mkv", ".mp4", ".avi", ".mov", ".m4v", ".wmv", ".webm"}


@dataclass(frozen=True)
class RunResult:
    run_id: str
    run_dir: Path
    policy_snapshot_id: str
    toolchain_manifest_id: str
    evidence_snapshot_id: str
    evidence_object_ids: List[str]
    identity_object_ids: List[str]
    quality_object_paths: List[str]
    duplicate_cluster_ids: List[str]
    mislabel_object_ids: List[str]
    correction_plan_ids: List[str]


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def _list_video_files(root: Path) -> List[Path]:
    root = root.resolve()
    out: List[Path] = []
    for p in root.rglob("*"):
        if not p.is_file():
            continue
        if p.suffix.lower() in VIDEO_SUFFIXES:
            out.append(p)
    out.sort(key=lambda x: x.as_posix())
    return out


def _make_run_id(material: Dict[str, Any]) -> str:
    # Deterministic run ID based on stable run inputs; include timestamp separately in run_index.
    payload = b"RunIndex:v1\n" + canonical_json_bytes(material) + b"\n"
    return blake3_id(payload)


def _default_policy_stub() -> Dict[str, Any]:
    """
    Replace this with your real policy snapshot material if you already have it.
    This stub exists purely to unblock running the pipeline; it is still persisted
    as a PolicySnapshot (authoritative) so IDs are real.
    """
    return {"schema_version": "PolicySnapshotSchema:1", "settings": {}}


def main(argv: List[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="aletheia_forensis.run_library")
    ap.add_argument("--root", required=True, help="Root directory of the movie library to analyze (read-only).")
    ap.add_argument(
        "--evidence-store",
        default="evidence_store",
        help="Evidence store directory (default: ./evidence_store).",
    )
    ap.add_argument(
        "--work-dir",
        default="work",
        help="Work directory for run outputs (default: ./work).",
    )
    ap.add_argument(
        "--policy-json",
        default=None,
        help="Optional path to a policy snapshot JSON file. If omitted, a minimal stub policy is used.",
    )
    ap.add_argument(
        "--tool",
        action="append",
        default=[],
        help="Tool entry: name,version,binary_hash[,config_hash]. Can be repeated.",
    )

    args = ap.parse_args(argv)

    lib_root = Path(args.root).resolve()
    if not lib_root.exists() or not lib_root.is_dir():
        raise SystemExit(f"--root must be an existing directory: {lib_root}")

    evidence_store = Path(args.evidence_store).resolve()
    work_dir = Path(args.work_dir).resolve()

    # -----------------------------------------------------------------
    # 1) Policy Snapshot
    # -----------------------------------------------------------------
    if args.policy_json:
        policy_obj = json.loads(Path(args.policy_json).read_text(encoding="utf-8"))
    else:
        policy_obj = _default_policy_stub()

    policy_snapshot_id = persist_policy_snapshot(
        root_policy_dir=Path("config") / "policies",
        policy_obj=policy_obj,
    )

    # -----------------------------------------------------------------
    # 2) Toolchain Manifest (must be persisted; required by governance)
    # -----------------------------------------------------------------
    tools: List[Dict[str, Any]] = []
    for item in args.tool:
        parts = [p.strip() for p in item.split(",")]
        if len(parts) not in (3, 4):
            raise SystemExit("--tool must be: name,version,binary_hash[,config_hash]")
        t: Dict[str, Any] = {"name": parts[0], "version_string": parts[1], "binary_hash": parts[2]}
        t["config_hash"] = parts[3] if len(parts) == 4 else None
        tools.append(t)

    if not tools:
        # Minimal default toolset: you should pass real ones for real runs
        tools = [
            {"name": "ffprobe", "version_string": "unknown", "binary_hash": "blake3:" + ("0" * 64), "config_hash": None}
        ]

    toolchain_manifest = build_toolchain_manifest(
        policy_snapshot_id=policy_snapshot_id,
        tools=tools,
    )
    toolchain_manifest_path = persist_toolchain_manifest(
        root_evidence_dir=evidence_store,
        toolchain_manifest=toolchain_manifest,
    )
    toolchain_manifest_id = toolchain_manifest["toolchain_manifest_id"]

    # -----------------------------------------------------------------
    # 3) Enumerate files
    # -----------------------------------------------------------------
    files = _list_video_files(lib_root)
    if not files:
        raise SystemExit(f"No video files found under: {lib_root}")

    # -----------------------------------------------------------------
    # 4) Evidence Snapshot + Evidence Objects
    # -----------------------------------------------------------------
    file_entries: List[Tuple[str, int]] = []
    evidence_object_ids: List[str] = []

    # Persist snapshot first (expects file hashes already computed in your Evidence subsystem design).
    # If your persist_evidence_snapshot expects different structure, adjust here.
    evidence_snapshot = persist_evidence_snapshot(
        root_evidence_dir=evidence_store,
        policy_snapshot_id=policy_snapshot_id,
        extractors=[],  # Your real pipeline will include extractor provenance records.
        files=[],       # Your Evidence subsystem likely fills this with (file_id, size) tuples.
    )
    evidence_snapshot_id = evidence_snapshot["evidence_snapshot_id"]

    # Build/persist EvidenceObject for each file (this assumes your EvidenceObject builder can take a file path)
    # If your EvidenceObject is built elsewhere, adjust accordingly.
    for p in files:
        eo = EvidenceObject.from_file(  # type: ignore[attr-defined]
            path=p,
            policy_snapshot_id=policy_snapshot_id,
            evidence_snapshot_id=evidence_snapshot_id,
            toolchain_manifest_id=toolchain_manifest_id,
        )
        eo_path = persist_evidence_object_immutable(root_evidence_dir=evidence_store, evidence_object=eo)
        evidence_object_ids.append(eo.evidence_object_id)  # type: ignore[attr-defined]

    # -----------------------------------------------------------------
    # 5) Identity Objects
    # -----------------------------------------------------------------
    identity_object_ids: List[str] = []
    # If you don’t have a filesystem-driven identity extraction yet, you may need to
    # provide identity seeds another way. This is a placeholder that can be wired
    # once your identity builder inputs are finalized for real library runs.
    for eo_id in evidence_object_ids:
        # This assumes you can build identity from EvidenceObject id; adjust as needed.
        ident = build_identity_object(
            policy_snapshot_id=policy_snapshot_id,
            evidence_snapshot_id=evidence_snapshot_id,
            toolchain_manifest_id=toolchain_manifest_id,
            evidence_object_id=eo_id,
        )
        ipath = persist_identity_object_immutable(root_evidence_dir=evidence_store, identity_object=ident)
        identity_object_ids.append(ident["identity_object_id"])

    # -----------------------------------------------------------------
    # 6) Quality Snapshot Runner
    # -----------------------------------------------------------------
    quality_paths = run_quality_for_evidence_snapshot(
        root_evidence_dir=evidence_store,
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
    )

    # -----------------------------------------------------------------
    # 7) Dupe/Mislabel Detection → Correction Plans (dry-run)
    # -----------------------------------------------------------------
    duplicate_objs = []
    for eo_id in evidence_object_ids:
        duplicate_objs.append(
            build_duplicate_object(
                policy_snapshot_id=policy_snapshot_id,
                evidence_snapshot_id=evidence_snapshot_id,
                toolchain_manifest_id=toolchain_manifest_id,
                evidence_object_id=eo_id,
            )
        )

    clusters = build_duplicate_clusters(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
        duplicates=duplicate_objs,
    )
    duplicate_cluster_ids = [c["duplicate_cluster_id"] for c in clusters]

    mislabels = []
    for io_id in identity_object_ids:
        mislabels.append(
            build_mislabel_object(
                policy_snapshot_id=policy_snapshot_id,
                evidence_snapshot_id=evidence_snapshot_id,
                toolchain_manifest_id=toolchain_manifest_id,
                identity_object_id=io_id,
            )
        )
    mislabel_object_ids = [m["mislabel_object_id"] for m in mislabels]

    plans = []
    for cluster in clusters:
        plans.append(
            build_correction_plan(
                policy_snapshot_id=policy_snapshot_id,
                evidence_snapshot_id=evidence_snapshot_id,
                toolchain_manifest_id=toolchain_manifest_id,
                duplicate_cluster=cluster,
                mislabels=mislabels,
            )
        )
    correction_plan_ids = [p["correction_plan_id"] for p in plans]

    # -----------------------------------------------------------------
    # 8) Persist a run index (work/ output)
    # -----------------------------------------------------------------
    run_core = {
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "evidence_snapshot_id": evidence_snapshot_id,
        "library_root": str(lib_root),
        "file_count": len(files),
    }
    run_id = _make_run_id(run_core)

    run_dir = work_dir / "runs" / run_id
    run_dir.mkdir(parents=True, exist_ok=True)

    run_index = {
        "schema_version": "RunIndexSchema:1",
        "run_id": run_id,
        "created_utc": _utc_now_iso(),
        "run_core": run_core,
        "toolchain_manifest_path": str(toolchain_manifest_path),
        "evidence_object_ids": evidence_object_ids,
        "identity_object_ids": identity_object_ids,
        "quality_object_paths": [str(p) for p in quality_paths],
        "duplicate_cluster_ids": duplicate_cluster_ids,
        "mislabel_object_ids": mislabel_object_ids,
        "correction_plan_ids": correction_plan_ids,
    }
    (run_dir / "run_index.json").write_bytes(canonical_json_bytes(run_index))

    print("RUN_OK")
    print(f"run_id: {run_id}")
    print(f"run_dir: {run_dir}")
    print(f"policy_snapshot_id: {policy_snapshot_id}")
    print(f"toolchain_manifest_id: {toolchain_manifest_id}")
    print(f"evidence_snapshot_id: {evidence_snapshot_id}")
    print(f"files: {len(files)}")
    print(f"evidence_objects: {len(evidence_object_ids)}")
    print(f"identity_objects: {len(identity_object_ids)}")
    print(f"quality_objects: {len(quality_paths)}")
    print(f"duplicate_clusters: {len(duplicate_cluster_ids)}")
    print(f"mislabels: {len(mislabel_object_ids)}")
    print(f"correction_plans: {len(correction_plan_ids)}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

```

## Payload 101

- Message: `f3cf4d43-5852-4e7d-be60-aaad530904ff` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/run_library.py`
- Redactions: 0

```bash
   PYTHONPATH=src .venv/bin/python -m aletheia_forensis.run_library --root /path/to/movies
   
```

## Payload 102

- Message: `f9de6d42-82ac-44f1-8a11-9145b4cba1c6` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
  {title} ({year})
  
```

## Payload 103

- Message: `f9de6d42-82ac-44f1-8a11-9145b4cba1c6` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
  {title} ({year}) [{resolution} {video_codec} {audio_codec}]
  
```

## Payload 104

- Message: `f9de6d42-82ac-44f1-8a11-9145b4cba1c6` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
  {title} ({year}) {cut} [{resolution} {video_codec} {hdr_format} {audio_codec} {audio_channels} PQ{pq_level}]
  
```