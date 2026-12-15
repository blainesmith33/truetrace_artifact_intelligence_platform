# Historical primitives, manifest package and test repair

Historical source recovery, 2026-12-15. Raw: `TrueTrace/Aletheia Forensis b_ The Reel Forensics Engine – Project Index_697e5b61-fdf8-8325-b025-e8c78470ea2c.raw.json` (blob `f2a22740674ddd441b38b0634c16a8a7921464be`); Markdown blob `8dbb37cf2a8f3003b11a54cac8d24519d685c9d4`. Historical evidence only, not new authorization or runtime certification.

## Source assistant message `d1a5bca8-3b2d-45e7-bb81-36e273059822`

Below is a **full, drop-in replacement** for `src/aletheia_forensis/ids/primitives.py` that:

- **Adds** `compute_toolchain_manifest_id()` using the same locked typed-payload pattern (`ToolchainManifest:v1\n...`)
- **Keeps** all existing functions unchanged in behavior
- **Tightens** a few edge-case docs and types (no behavioral drift)
- Preserves determinism guarantees

Copy/paste this over the entire file.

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

### After replacing
Run:
```bash
PYTHONPATH=src .venv/bin/python -m pytest -q
```

If anything fails, paste the traceback and I’ll adjust to match your project’s exact style constraints (but this should slot in cleanly: it only adds one new function and doesn’t alter existing behavior).

---

## Source assistant message `6bb00511-6d22-43b4-a598-cb6b2e46ed0b`

Good. Since the files exist, the priority is now: **fill them with the minimal, governance-clean implementation** that (a) creates a manifest, (b) computes a deterministic ID using your new `compute_toolchain_manifest_id()`, (c) validates strictly, and (d) persists write-once/idempotent to `evidence_store/objects/blake3/<id>.json`.

Below is a **complete, copy/paste implementation** for each file you listed, plus the JSON Schema. This is designed to match your existing conventions:

- canonical JSON: `aletheia_forensis.util.canonical_json.canonical_json_bytes`
- IDs: `aletheia_forensis.ids.primitives.compute_toolchain_manifest_id`
- `blake3:<hex>` format validation
- strict schema version enforcement (“…Schema:1”)
- persistence semantics aligned with your Quality persistence approach (write-once, idempotent, collision hard-fail, determinism mismatch hard-fail)

---

## `src/aletheia_forensis/toolchain/__init__.py`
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

---

## `src/aletheia_forensis/toolchain/schema.py`
```python
from __future__ import annotations

TOOLCHAIN_MANIFEST_SCHEMA_VERSION = "ToolchainManifestSchema:1"
SUPPORTED_TOOLCHAIN_MANIFEST_SCHEMA_VERSIONS = {TOOLCHAIN_MANIFEST_SCHEMA_VERSION}
```

---

## `src/aletheia_forensis/toolchain/platform.py`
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

---

## `src/aletheia_forensis/toolchain/build.py`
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

---

## `src/aletheia_forensis/toolchain/validate.py`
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

---

## `src/aletheia_forensis/toolchain/persist.py`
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

---

## `src/aletheia_forensis/toolchain/schemas/toolchain_manifest.schema.json`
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

---

# One important note
Your schema uses `"created_utc": { "type": "string" }` rather than enforcing RFC3339 format. That matches the “minimal strictness” style elsewhere in your project. If you want date-time format later, you can tighten it, but don’t change it now unless you’re already enforcing formats elsewhere.

---

# After you paste all that
Run:

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q
```

You don’t have tests for these yet, so pytest will still pass, but you should immediately add the three tests I listed next.

If you want, paste your existing `quality/persist.py` (top ~220 lines) so I can align error codes/messages and atomic write behavior perfectly with your established persistence style.

---

## Source assistant message `18d73eab-4321-4ab6-b457-e5bc8a1e926a`

Good — **zero regressions** after filling the ToolchainManifest modules. That’s the correct first gate.

Now, to make this *real* (and not “code exists but untested”), you need to do two things **before** you attempt a library run:

1) **Add ToolchainManifest tests** (to lock the invariants you just implemented)  
2) **Wire the run spine** (`python -m aletheia_forensis.run_library ...`) so you can execute 1→4 end-to-end on your filesystem.

Below is the exact next work to do, with copy/paste blocks.

---

# 1) Add ToolchainManifest tests (minimal, high-value)

Create these three test files.

## `src/aletheia_forensis/tests/test_toolchain_manifest_id.py`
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

## `src/aletheia_forensis/tests/test_toolchain_manifest_schema_v1.py`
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

## `src/aletheia_forensis/tests/test_toolchain_manifest_persist.py`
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

### Run tests
```bash
PYTHONPATH=src .venv/bin/python -m pytest -q
```

This will lock the write-once semantics and prevent subtle drift.

---

# 2) After tests: implement the run spine (next true priority)
Once the above tests pass, you can safely proceed to:

- `src/aletheia_forensis/run_library.py` (module entrypoint)
- invoked via `python -m aletheia_forensis.run_library --root ...`

That’s the point where you can actually point at your movie directory and produce artifacts.

---

## One caution before you run real files
Your ToolchainManifest persistence is **write-once for identical bytes**. Since `created_utc` changes every run, you must make sure the run spine either:

- writes manifests to a **per-run output root** (recommended), OR
- includes a “run_id” directory layer, OR
- you intentionally re-use the exact same created_utc (not recommended)

Otherwise, you’ll collide if you attempt to persist two manifests with the same deterministic ID but different `created_utc` (your collision test above intentionally proves this).

**Best practice:** store ToolchainManifest artifacts under a per-run directory, *or* include created_utc in the persisted file path (but not in the ID). If your locked design specifies storage in `evidence_store/objects/blake3/`, then the easiest is: **treat ToolchainManifest as write-once globally** and don’t attempt to persist “same core, different created_utc” again. For real runs, you’ll likely want to include something run-specific in the core (like a run session id) *only if governance allows it*. If governance does not allow it, then the system should treat “same toolchain+policy” as the same manifest and reuse the same created_utc by reading existing bytes and returning it (that’s another acceptable pattern).

If you tell me which behavior you want (reuse existing manifest vs per-run manifests), I’ll give you the corresponding minimal code adjustment.

---

## Source assistant message `c35a95e3-6714-43bc-a41d-1105039a35b2`

These failures are clean and mechanical: your `_fake_id("p")` helper in the new tests generates **non-hex** IDs (`p` isn’t in `[0-9a-f]`), and your schema correctly requires hex. Same for any letter beyond `a–f`.

So the code is right; **the tests are wrong.**

## Fix: change `_fake_id()` in your ToolchainManifest tests to use hex-only characters
Use something like `"a"`, `"b"`, `"c"`, `"d"`, `"e"`, `"f"`, `"0"`, `"1"`.

Here are **full replacements** for the three test files with corrected `_fake_id()`.

---

# ✅ Full replacement: `src/aletheia_forensis/tests/test_toolchain_manifest_schema_v1.py`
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

---

# ✅ Full replacement: `src/aletheia_forensis/tests/test_toolchain_manifest_persist.py`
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

---

# ✅ Full replacement: `src/aletheia_forensis/tests/test_toolchain_manifest_id.py`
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

---

## Re-run
```bash
PYTHONPATH=src .venv/bin/python -m pytest -q
```

That should go green.

---

## One extra (optional) tightening
If you want to prevent this kind of mistake across the whole test suite, create a shared helper (e.g. `tests/_ids.py`) that enforces hex-only IDs, and import it everywhere. Not required, but it eliminates this class of failure permanently.

When you confirm tests are green, we move immediately to the **run spine** (`run_library.py`).
