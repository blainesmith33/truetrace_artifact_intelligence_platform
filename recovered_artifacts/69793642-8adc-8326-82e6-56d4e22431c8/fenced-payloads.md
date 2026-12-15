# Historical fenced payloads — 1b

Source: `TrueTrace/1b. Evidence & Fingerprinting Engine_69793642-8adc-8326-82e6-56d4e22431c8.md`

Source blob: `6749c828200291e6ab2ff1cbb60d017bdf472a48`

All paired triple-backtick blocks in source order, including examples, commands, code and terminal output. No claim of execution or correctness.

## Source lines 661–707 (python)

```python
import json
import math
from typing import Any

class CanonicalJSONError(ValueError):
    pass

def _reject_non_finite(obj: Any) -> None:
    # Walk the structure and hard-fail on NaN/Infinity.
    if isinstance(obj, float):
        if not math.isfinite(obj):
            raise CanonicalJSONError(f"Non-finite float not allowed in canonical JSON: {obj}")
    elif isinstance(obj, dict):
        for k, v in obj.items():
            # Keys must be strings for JSON object stability
            if not isinstance(k, str):
                raise CanonicalJSONError(f"Non-string dict key not allowed in canonical JSON: {type(k).__name__}")
            _reject_non_finite(v)
    elif isinstance(obj, (list, tuple)):
        for v in obj:
            _reject_non_finite(v)

def canonical_json(data: Any) -> str:
    """
    Canonical JSON serialization (strict).
    - Sorted keys
    - UTF-8
    - No insignificant whitespace
    - Hard-fail on NaN/Infinity
    - Hard-fail on non-string dict keys
    """
    _reject_non_finite(data)
    try:
        return json.dumps(
            data,
            sort_keys=True,
            separators=(",", ":"),
            ensure_ascii=False,
            allow_nan=False,   # critical: no NaN/Infinity tokens
        )
    except (TypeError, ValueError) as e:
        raise CanonicalJSONError(str(e)) from e

def canonical_json_bytes(data: Any) -> bytes:
    return canonical_json(data).encode("utf-8")
```

## Source lines 741–788 (python)

```python
# src/aletheia_forensis/util/canonical_json.py
import json
import math
from typing import Any

class CanonicalJSONError(ValueError):
    pass

def _reject_non_finite(obj: Any) -> None:
    if isinstance(obj, float):
        if not math.isfinite(obj):
            raise CanonicalJSONError(f"Non-finite float not allowed in canonical JSON: {obj}")
    elif isinstance(obj, dict):
        for k, v in obj.items():
            if not isinstance(k, str):
                raise CanonicalJSONError(
                    f"Non-string dict key not allowed in canonical JSON: {type(k).__name__}"
                )
            _reject_non_finite(v)
    elif isinstance(obj, (list, tuple)):
        for v in obj:
            _reject_non_finite(v)

def canonical_json(data: Any) -> str:
    """
    Canonical JSON serialization (strict).
    - Sorted keys
    - UTF-8
    - No insignificant whitespace
    - Hard-fail on NaN/Infinity
    - Hard-fail on non-string dict keys
    """
    _reject_non_finite(data)
    try:
        return json.dumps(
            data,
            sort_keys=True,
            separators=(",", ":"),
            ensure_ascii=False,
            allow_nan=False,
        )
    except (TypeError, ValueError) as e:
        raise CanonicalJSONError(str(e)) from e

def canonical_json_bytes(data: Any) -> bytes:
    return canonical_json(data).encode("utf-8")
```

## Source lines 794–900 (python)

```python
# src/aletheia_forensis/ids/primitives.py
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable, Tuple
import os

import blake3

from aletheia_forensis.util.canonical_json import canonical_json_bytes

BLAKE3_PREFIX = "blake3:"

def blake3_id(data: bytes) -> str:
    return f"{BLAKE3_PREFIX}{blake3.blake3(data).hexdigest()}"

def compute_file_id(path: Path, *, chunk_size: int = 1024 * 1024) -> Tuple[str, int]:
    """
    Authoritative file identity.
    file_id == file_hash (same string form): "blake3:<hex>"
    Returns (file_id, byte_size)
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
    """
    payload = b"PolicySnapshot:v1\n" + canonical_json_bytes(policy_obj) + b"\n"
    return blake3_id(payload)

def compute_executable_binary_hash(exe_path: Path, *, chunk_size: int = 1024 * 1024) -> str:
    """
    Locked definition:
      binary_hash = blake3(file_bytes_of_executable) -> "blake3:<hex>"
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
    path: str  # repo-relative POSIX path, deterministic
    hash: str  # "blake3:<hex>"

def compute_extractor_manifest(root: Path, files: Iterable[Path]) -> dict:
    """
    Build deterministic manifest object:
      {"files":[{"path": "...", "hash":"blake3:..."}, ...]}
    Paths are repo-relative, POSIX, sorted lexicographically by path.
    """
    entries: list[ManifestFileEntry] = []
    root = root.resolve()

    for p in files:
        rp = p.resolve()
        rel = rp.relative_to(root).as_posix()
        file_id, _size = compute_file_id(rp)
        entries.append(ManifestFileEntry(path=rel, hash=file_id))

    entries.sort(key=lambda e: e.path)
    return {"files": [{"path": e.path, "hash": e.hash} for e in entries]}

def compute_extractor_manifest_binary_hash(manifest_obj: dict) -> str:
    """
    Locked fallback:
      binary_hash = blake3("ExtractorManifest:v1\\n" + canonical_json(manifest) + "\\n")
    """
    payload = b"ExtractorManifest:v1\n" + canonical_json_bytes(manifest_obj) + b"\n"
    return blake3_id(payload)

def list_repo_files(root: Path, *, include_suffixes: Tuple[str, ...] = (".py",)) -> list[Path]:
    """
    Helper for Phase-2 manifest hashing of "our Python extractor".
    Deterministic listing (sorted paths).
    NOTE: This is *derivation material* used to compute binary_hash.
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

## Source lines 914–994 (python)

```python
# src/aletheia_forensis/policy/snapshot_store.py
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Optional

from aletheia_forensis.ids.primitives import compute_policy_snapshot_id
from aletheia_forensis.util.canonical_json import canonical_json_bytes

# Replace these imports with your actual primitives:
# - file_lock(path) context manager
# - atomic_write_bytes(path, data_bytes)
from aletheia_forensis.util.atomic import atomic_write_bytes
from aletheia_forensis.util.locks import file_lock

SUPPORTED_POLICY_SCHEMA_VERSIONS = {"PolicySnapshotSchema:1"}

@dataclass(frozen=True)
class PolicySnapshotRecord:
    schema_version: str
    policy_snapshot_id: str
    created_utc: str
    policy: Any

def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")

def policy_snapshot_path(root_config_dir: Path, policy_snapshot_id: str) -> Path:
    # Locked persistence location:
    # config/policies/snapshots/blake3/<policy_snapshot_id>.json
    # policy_snapshot_id already includes "blake3:" prefix; keep filename safe.
    safe = policy_snapshot_id.replace(":", "_")
    return root_config_dir / "policies" / "snapshots" / "blake3" / f"{safe}.json"

def persist_policy_snapshot(
    *,
    root_config_dir: Path,
    schema_version: str,
    policy_obj: Any,
) -> PolicySnapshotRecord:
    if schema_version not in SUPPORTED_POLICY_SCHEMA_VERSIONS:
        raise ValueError(f"Unsupported policy schema_version: {schema_version}")

    policy_snapshot_id = compute_policy_snapshot_id(policy_obj)

    record = PolicySnapshotRecord(
        schema_version=schema_version,
        policy_snapshot_id=policy_snapshot_id,
        created_utc=_utc_now_iso(),
        policy=policy_obj,
    )

    out_path = policy_snapshot_path(root_config_dir, policy_snapshot_id)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    # Canonical bytes of the persisted record
    record_bytes = canonical_json_bytes({
        "schema_version": record.schema_version,
        "policy_snapshot_id": record.policy_snapshot_id,
        "created_utc": record.created_utc,
        "policy": record.policy,
    }) + b"\n"

    lock_path = out_path.with_suffix(out_path.suffix + ".lock")
    with file_lock(lock_path):
        if out_path.exists():
            existing = out_path.read_bytes()
            if existing != record_bytes:
                # Hard fail: immutable snapshot mismatch
                raise RuntimeError(
                    "PolicySnapshot immutability violation: existing bytes differ for same policy_snapshot_id"
                )
            return record

        atomic_write_bytes(out_path, record_bytes)

    return record
```

## Source lines 1008–1061 (python)

```python
def persist_policy_snapshot(
    *,
    root_config_dir: Path,
    schema_version: str,
    policy_obj: Any,
) -> PolicySnapshotRecord:
    if schema_version not in SUPPORTED_POLICY_SCHEMA_VERSIONS:
        raise ValueError(f"Unsupported policy schema_version: {schema_version}")

    policy_snapshot_id = compute_policy_snapshot_id(policy_obj)
    out_path = policy_snapshot_path(root_config_dir, policy_snapshot_id)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    lock_path = out_path.with_suffix(out_path.suffix + ".lock")
    with file_lock(lock_path):
        if out_path.exists():
            existing = out_path.read_bytes()
            # Parse is allowed as derivation material, but authority is the bytes.
            # We only need created_utc for return.
            import json
            obj = json.loads(existing.decode("utf-8"))
            # Hard checks
            if obj.get("schema_version") != schema_version:
                raise RuntimeError("PolicySnapshot schema_version mismatch for existing snapshot_id")
            if obj.get("policy_snapshot_id") != policy_snapshot_id:
                raise RuntimeError("PolicySnapshot id mismatch inside existing file")
            # Verify the policy hashes to the same id (prevents tampering)
            if compute_policy_snapshot_id(obj.get("policy")) != policy_snapshot_id:
                raise RuntimeError("PolicySnapshot content does not match its policy_snapshot_id")
            return PolicySnapshotRecord(
                schema_version=obj["schema_version"],
                policy_snapshot_id=obj["policy_snapshot_id"],
                created_utc=obj["created_utc"],
                policy=obj["policy"],
            )

        created = _utc_now_iso()
        record_bytes = canonical_json_bytes({
            "schema_version": schema_version,
            "policy_snapshot_id": policy_snapshot_id,
            "created_utc": created,
            "policy": policy_obj,
        }) + b"\n"

        atomic_write_bytes(out_path, record_bytes)

    return PolicySnapshotRecord(
        schema_version=schema_version,
        policy_snapshot_id=policy_snapshot_id,
        created_utc=created,
        policy=policy_obj,
    )
```

## Source lines 1078–1112 (python)

```python
# tests/test_primitives.py
from pathlib import Path
import os

from aletheia_forensis.ids.primitives import (
    compute_policy_snapshot_id,
    compute_extractor_manifest_binary_hash,
)
from aletheia_forensis.util.canonical_json import canonical_json_bytes

def test_policy_snapshot_id_domain_sep_and_newlines():
    policy = {"b": 2, "a": 1}
    # canonical_json should sort keys -> {"a":1,"b":2}
    cid = canonical_json_bytes(policy)
    assert cid == b'{"a":1,"b":2}'

    psid = compute_policy_snapshot_id(policy)
    assert psid.startswith("blake3:")

    # Lock the exact bytes being hashed (structure-level check)
    payload = b"PolicySnapshot:v1\n" + cid + b"\n"
    import blake3
    expected = "blake3:" + blake3.blake3(payload).hexdigest()
    assert psid == expected

def test_extractor_manifest_hash_domain_sep_and_newlines():
    manifest = {"files": [{"path": "x.py", "hash": "blake3:00"}]}
    mh = compute_extractor_manifest_binary_hash(manifest)

    import blake3
    payload = b"ExtractorManifest:v1\n" + canonical_json_bytes(manifest) + b"\n"
    expected = "blake3:" + blake3.blake3(payload).hexdigest()
    assert mh == expected
```

## Source lines 1114–1168 (python)

```python
# tests/test_policy_snapshot_store.py
from pathlib import Path
import tempfile

from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot, policy_snapshot_path

def test_policy_snapshot_persistence_idempotent():
    with tempfile.TemporaryDirectory() as td:
        root = Path(td) / "config"
        policy = {"x": 1}

        r1 = persist_policy_snapshot(
            root_config_dir=root,
            schema_version="PolicySnapshotSchema:1",
            policy_obj=policy,
        )
        p = policy_snapshot_path(root, r1.policy_snapshot_id)
        assert p.exists()

        # Second call must return same snapshot, not rewrite / drift.
        r2 = persist_policy_snapshot(
            root_config_dir=root,
            schema_version="PolicySnapshotSchema:1",
            policy_obj=policy,
        )
        assert r2.policy_snapshot_id == r1.policy_snapshot_id
        assert r2.created_utc == r1.created_utc
        assert p.read_bytes() == p.read_bytes()

def test_policy_snapshot_immutability_violation_hard_fails():
    with tempfile.TemporaryDirectory() as td:
        root = Path(td) / "config"
        policy = {"x": 1}
        r1 = persist_policy_snapshot(
            root_config_dir=root,
            schema_version="PolicySnapshotSchema:1",
            policy_obj=policy,
        )
        p = policy_snapshot_path(root, r1.policy_snapshot_id)

        # Tamper
        b = p.read_text("utf-8")
        p.write_text(b.replace('"x":1', '"x":2'), "utf-8")

        try:
            persist_policy_snapshot(
                root_config_dir=root,
                schema_version="PolicySnapshotSchema:1",
                policy_obj=policy,
            )
            assert False, "Expected hard fail"
        except RuntimeError:
            pass
```

## Source lines 1229–1231 (untyped)

```
src/aletheia_forensis/policy/snapshot_store.py
```

## Source lines 1270–1274 (python)

```python
created_utc = now()
write(snapshot_with_created_utc)
# second run → created_utc differs → hard fail ❌
```

## Source lines 1284–1286 (python)

```python
def persist_policy_snapshot(...)
```

## Source lines 1290–1292 (untyped)

```
src/aletheia_forensis/policy/snapshot_store.py
```

## Source lines 1344–1346 (untyped)

```
src/aletheia_forensis/policy/snapshot_store.py
```

## Source lines 1439–1441 (untyped)

```
PolicySnapshotSchema:1
```

## Source lines 1451–1458 (json)

```json
{
  "schema_version": "PolicySnapshotSchema:1",
  "policy_snapshot_id": "blake3:<hex>",
  "created_utc": "YYYY-MM-DDTHH:MM:SSZ",
  "policy": { }
}
```

## Source lines 1533–1541 (python)

```python
json.dumps(
    obj,
    sort_keys=True,
    separators=(",", ":"),
    ensure_ascii=False,
    allow_nan=False
)
```

## Source lines 1566–1572 (untyped)

```
config/
└── policies/
    └── snapshots/
        └── blake3/
            └── blake3_<hex>.json
```

## Source lines 1626–1628 (untyped)

```
ExtractorProvenanceSchema:1
```

## Source lines 1631–1639 (json)

```json
{
  "schema_version": "ExtractorProvenanceSchema:1",
  "extractor_name": "string",
  "extractor_binary_hash": "blake3:<hex>",
  "extractor_binary_hash_method": "executable_bytes|manifest_v1|wheel_bytes",
  "extractor_config_hash": "blake3:<hex>"
}
```

## Source lines 1650–1656 (json)

```json
{
  "extractor_version_string": "string",
  "resolved_executable_path": "string",
  "platform": { "os": "string", "arch": "string" }
}
```

## Source lines 1666–1670 (untyped)

```
extractor_config_hash
  = blake3("ExtractorConfig:v1\n" + canonical_json(config_obj) + "\n")
  = "blake3:<hex>"
```

## Source lines 1683–1685 (untyped)

```
DeterminismEnvelopeSchema:1
```

## Source lines 1688–1704 (json)

```json
{
  "schema_version": "DeterminismEnvelopeSchema:1",
  "policy_snapshot_id": "blake3:<hex>",
  "evidence_snapshot_id": "blake3:<hex>",
  "file_id": "blake3:<hex>",
  "extractor_provenance": {
    "schema_version": "ExtractorProvenanceSchema:1",
    "extractor_name": "string",
    "extractor_binary_hash": "blake3:<hex>",
    "extractor_binary_hash_method": "executable_bytes|manifest_v1|wheel_bytes",
    "extractor_config_hash": "blake3:<hex>"
  },
  "model_hash": null,
  "advisory_retrieval_set_id": null
}
```

## Source lines 1725–1734 (json)

```json
{
  "schema_version": "EvidenceSnapshotManifest:1",
  "policy_snapshot_id": "blake3:<hex>",
  "extractor_provenance": { ...same as above... },
  "files": [
    { "file_id": "blake3:<hex>", "byte_size": 123 }
  ]
}
```

## Source lines 1741–1745 (untyped)

```
evidence_snapshot_id
  = blake3("EvidenceSnapshot:v1\n" + canonical_json(snapshot_manifest) + "\n")
  = "blake3:<hex>"
```

## Source lines 1799–1803 (untyped)

```
extractor_config_hash
  = blake3("ExtractorConfig:v1\n" + canonical_json(config_obj) + "\n")
  = "blake3:<hex>"
```

## Source lines 1845–1853 (json)

```json
{
  "schema_version": "ExtractorProvenanceSchema:1",
  "extractor_name": "string",
  "extractor_binary_hash": "blake3:<hex>",
  "extractor_binary_hash_method": "executable_bytes|manifest_v1|wheel_bytes",
  "extractor_config_hash": "blake3:<hex>"
}
```

## Source lines 1865–1883 (json)

```json
{
  "schema_version": "DeterminismEnvelopeSchema:1",
  "policy_snapshot_id": "blake3:<hex>",
  "evidence_snapshot_id": "blake3:<hex>",
  "file_id": "blake3:<hex>",
  "extractors": [
    {
      "schema_version": "ExtractorProvenanceSchema:1",
      "extractor_name": "string",
      "extractor_binary_hash": "blake3:<hex>",
      "extractor_binary_hash_method": "executable_bytes|manifest_v1|wheel_bytes",
      "extractor_config_hash": "blake3:<hex>"
    }
  ],
  "model_hash": null,
  "advisory_retrieval_set_id": null
}
```

## Source lines 1897–1906 (json)

```json
{
  "schema_version": "EvidenceSnapshotManifest:1",
  "policy_snapshot_id": "blake3:<hex>",
  "extractors": [ ...ExtractorProvenance objects... ],
  "files": [
    { "file_id": "blake3:<hex>", "byte_size": 123 }
  ]
}
```

## Source lines 1913–1917 (untyped)

```
evidence_snapshot_id
  = blake3("EvidenceSnapshot:v1\n" + canonical_json(snapshot_manifest) + "\n")
  = "blake3:<hex>"
```

## Source lines 1958–1960 (untyped)

```
EvidenceSnapshotSchema:1
```

## Source lines 1963–1986 (json)

```json
{
  "schema_version": "EvidenceSnapshotSchema:1",
  "evidence_snapshot_id": "blake3:<hex>",
  "policy_snapshot_id": "blake3:<hex>",
  "created_utc": "YYYY-MM-DDTHH:MM:SSZ",
  "extractors": [
    {
      "schema_version": "ExtractorProvenanceSchema:1",
      "extractor_name": "string",
      "extractor_binary_hash": "blake3:<hex>",
      "extractor_binary_hash_method": "executable_bytes|manifest_v1|wheel_bytes",
      "extractor_config_hash": "blake3:<hex>"
    }
  ],
  "files": [
    {
      "file_id": "blake3:<hex>",
      "byte_size": 123
    }
  ],
  "stop_state": "RESOLVED"
}
```

## Source lines 2035–2037 (untyped)

```
EvidenceObjectSchema:1
```

## Source lines 2040–2061 (json)

```json
{
  "schema_version": "EvidenceObjectSchema:1",
  "evidence_object_id": "blake3:<hex>",
  "evidence_snapshot_id": "blake3:<hex>",
  "policy_snapshot_id": "blake3:<hex>",
  "file_id": "blake3:<hex>",
  "byte_size": 123,
  "extractors": [
    {
      "schema_version": "ExtractorProvenanceSchema:1",
      "extractor_name": "string",
      "extractor_binary_hash": "blake3:<hex>",
      "extractor_binary_hash_method": "executable_bytes|manifest_v1|wheel_bytes",
      "extractor_config_hash": "blake3:<hex>"
    }
  ],
  "created_utc": "YYYY-MM-DDTHH:MM:SSZ",
  "payload": {},
  "stop_state": "RESOLVED"
}
```

## Source lines 2084–2093 (json)

```json
{
  "schema_version": "EvidenceObjectManifest:1",
  "evidence_snapshot_id": "blake3:<hex>",
  "policy_snapshot_id": "blake3:<hex>",
  "file_id": "blake3:<hex>",
  "byte_size": 123,
  "extractors": [ ... ]
}
```

## Source lines 2096–2099 (untyped)

```
evidence_object_id
  = blake3("EvidenceObject:v1\n" + canonical_json(manifest) + "\n")
```

## Source lines 2114–2116 (untyped)

```
EvidenceGapSchema:1
```

## Source lines 2119–2130 (json)

```json
{
  "schema_version": "EvidenceGapSchema:1",
  "policy_snapshot_id": "blake3:<hex>",
  "file_id": "blake3:<hex>",
  "extractor_name": "string",
  "reason_code": "IO_ERROR|HASH_FAILED|SCHEMA_VIOLATION|UNSUPPORTED_FORMAT",
  "details": "string",
  "created_utc": "YYYY-MM-DDTHH:MM:SSZ",
  "stop_state": "HALT_STRUCTURAL"
}
```

## Source lines 2145–2156 (untyped)

```
evidence_store/
├── objects/
│   └── blake3/
│       └── blake3_<hex>.json
├── snapshots/
│   └── blake3/
│       └── blake3_<hex>.json
├── gaps/
│   └── blake3/
│       └── gap_<uuid>.json
```

## Source lines 2446–2448 (untyped)

```
ExtractorConfigSchema:1
```

## Source lines 2456–2461 (json)

```json
{
  "schema_version": "ExtractorConfigSchema:1",
  "settings": {}
}
```

## Source lines 2497–2508 (untyped)

```
extractor_config_hash
  = blake3(
      "ExtractorConfig:v1\n"
      + canonical_json({
          "schema_version": "ExtractorConfigSchema:1",
          "settings": {...}
        })
      + "\n"
    )
  = "blake3:<hex>"
```

## Source lines 2525–2533 (json)

```json
{
  "schema_version": "ExtractorProvenanceSchema:1",
  "extractor_name": "ffprobe",
  "extractor_binary_hash": "blake3:<hex>",
  "extractor_binary_hash_method": "executable_bytes",
  "extractor_config_hash": "blake3:<hex>"
}
```

## Source lines 2622–2624 (untyped)

```
src/aletheia_forensis/ids/primitives.py
```

## Source lines 2650–2652 (untyped)

```
src/aletheia_forensis/policy/snapshot_store.py
```

## Source lines 2675–2678 (untyped)

```
src/aletheia_forensis/provenance/extractor_config.py
src/aletheia_forensis/provenance/extractor_provenance.py
```

## Source lines 2700–2702 (untyped)

```
src/aletheia_forensis/evidence/snapshot.py
```

## Source lines 2726–2728 (untyped)

```
src/aletheia_forensis/evidence/object.py
```

## Source lines 2738–2740 (untyped)

```
evidence_store/objects/blake3/blake3_<hex>.json
```

## Source lines 2757–2759 (untyped)

```
src/aletheia_forensis/evidence/gap.py
```

## Source lines 2832–2886 (python)

```python
import json
import math
from typing import Any


class CanonicalJSONError(ValueError):
    pass


def _reject_non_finite_and_bad_keys(obj: Any) -> None:
    # Hard-fail on NaN/Infinity and non-string dict keys (drift-proof).
    if isinstance(obj, float):
        if not math.isfinite(obj):
            raise CanonicalJSONError(f"Non-finite float not allowed in canonical JSON: {obj}")
    elif isinstance(obj, dict):
        for k, v in obj.items():
            if not isinstance(k, str):
                raise CanonicalJSONError(
                    f"Non-string dict key not allowed in canonical JSON: {type(k).__name__}"
                )
            _reject_non_finite_and_bad_keys(v)
    elif isinstance(obj, (list, tuple)):
        for v in obj:
            _reject_non_finite_and_bad_keys(v)


def canonical_json(data: Any) -> str:
    """
    Canonical JSON serialization (strict).
    - Sorted keys
    - No insignificant whitespace
    - UTF-8 (via canonical_json_bytes)
    - Hard-fail on NaN/Infinity
    - Hard-fail on non-string dict keys
    """
    _reject_non_finite_and_bad_keys(data)
    try:
        return json.dumps(
            data,
            sort_keys=True,
            separators=(",", ":"),
            ensure_ascii=False,
            allow_nan=False,  # critical
        )
    except (TypeError, ValueError) as e:
        raise CanonicalJSONError(str(e)) from e


def canonical_json_bytes(data: Any) -> bytes:
    """
    The ONLY bytes representation allowed for hashing.
    """
    return canonical_json(data).encode("utf-8")
```

## Source lines 2890–2892 (python)

```python
from ... import canonical_json
```

## Source lines 2895–2897 (python)

```python
from aletheia_forensis.util.canonical_json import canonical_json, canonical_json_bytes
```

## Source lines 2900–2902 (python)

```python
assert canonical_json_bytes({"b":2,"a":1}) == b'{"a":1,"b":2}'
```

## Source lines 2926–2945 (python)

```python
import json
from typing import Any

def canonical_json(data: Any) -> str:
    """
    Canonical JSON serialization.
    - Sorted keys
    - UTF-8 (via canonical_json_bytes)
    - No insignificant whitespace
    - Hard-fail on NaN/Infinity
    """
    return json.dumps(
        data,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
        allow_nan=False,  # IMPORTANT: prevents NaN/Infinity tokens
    )
```

## Source lines 2948–2954 (python)

```python
def canonical_json_bytes(data: Any) -> bytes:
    """
    The ONLY byte representation allowed for hashing.
    """
    return canonical_json(data).encode("utf-8")
```

## Source lines 3050–3131 (python)

```python
# src/aletheia_forensis/util/canonical_json.py
import json
import math
from typing import Any


class CanonicalJSONError(ValueError):
    pass


def _validate_canonical_types(obj: Any) -> None:
    """
    Enforce canonical, drift-proof JSON input.

    Rules:
    - No floats (even finite ones)
    - No NaN / Infinity
    - Dict keys must be strings
    - Only JSON-native container types allowed
    """
    if isinstance(obj, float):
        # Floats are forbidden entirely (determinism hazard)
        raise CanonicalJSONError("Floats are not allowed in canonical JSON")

    if isinstance(obj, (str, int, bool)) or obj is None:
        return

    if isinstance(obj, dict):
        for k, v in obj.items():
            if not isinstance(k, str):
                raise CanonicalJSONError(
                    f"Non-string dict key not allowed in canonical JSON: {type(k).__name__}"
                )
            _validate_canonical_types(v)
        return

    if isinstance(obj, list):
        for v in obj:
            _validate_canonical_types(v)
        return

    # Everything else is illegal (tuple, set, Path, Decimal, etc.)
    raise CanonicalJSONError(
        f"Unsupported type in canonical JSON: {type(obj).__name__}"
    )


def canonical_json(data: Any) -> str:
    """
    Canonical JSON serialization (STRICT, AUTHORITATIVE).

    Guarantees:
    - Sorted keys
    - No insignificant whitespace
    - UTF-8 safe (via canonical_json_bytes)
    - No floats (at all)
    - No NaN / Infinity
    - No non-string dict keys
    - No non-JSON-native types

    Any violation -> HARD FAIL.
    """
    _validate_canonical_types(data)
    try:
        return json.dumps(
            data,
            sort_keys=True,
            separators=(",", ":"),
            ensure_ascii=False,
            allow_nan=False,
        )
    except (TypeError, ValueError) as e:
        raise CanonicalJSONError(str(e)) from e


def canonical_json_bytes(data: Any) -> bytes:
    """
    The ONLY byte representation permitted for hashing.
    """
    return canonical_json(data).encode("utf-8")
```

## Source lines 3219–3221 (untyped)

```
src/aletheia_forensis/ids/primitives.py
```

## Source lines 3244–3246 (untyped)

```
src/aletheia_forensis/policy/snapshot_store.py
```

## Source lines 3267–3270 (untyped)

```
src/aletheia_forensis/provenance/extractor_config.py
src/aletheia_forensis/provenance/extractor_provenance.py
```

## Source lines 3287–3289 (untyped)

```
src/aletheia_forensis/evidence/snapshot.py
```

## Source lines 3310–3312 (untyped)

```
src/aletheia_forensis/evidence/object.py
```

## Source lines 3332–3334 (untyped)

```
src/aletheia_forensis/evidence/gap.py
```

## Source lines 3347–3349 (untyped)

```
tests/test_smoke_subsystem1.py
```

## Source lines 3389–3392 (python)

```python
def canonical_json_bytes(data: Any) -> bytes:
    return canonical_json(data).encode("utf-8")
```

## Source lines 3413–3416 (python)

```python
payload = b"PolicySnapshot:v1\n" + canonical_json_bytes(policy_obj) + b"\n"
policy_snapshot_id = blake3_id(payload)
```

## Source lines 3419–3422 (python)

```python
payload = b"ExtractorConfig:v1\n" + canonical_json_bytes(extractor_config_obj) + b"\n"
extractor_config_hash = blake3_id(payload)
```

## Source lines 3425–3428 (python)

```python
payload = b"ExtractorManifest:v1\n" + canonical_json_bytes(manifest_obj) + b"\n"
extractor_binary_hash = blake3_id(payload)
```

## Source lines 3431–3434 (python)

```python
payload = b"EvidenceSnapshot:v1\n" + canonical_json_bytes(snapshot_manifest) + b"\n"
evidence_snapshot_id = blake3_id(payload)
```

## Source lines 3437–3440 (python)

```python
payload = b"EvidenceObject:v1\n" + canonical_json_bytes(object_manifest) + b"\n"
evidence_object_id = blake3_id(payload)
```

## Source lines 3448–3452 (python)

```python
from aletheia_forensis.util.canonical_json import canonical_json_bytes

assert canonical_json_bytes({"b":2,"a":1}) == b'{"a":1,"b":2}'
```

## Source lines 3458–3460 (untyped)

```
src/aletheia_forensis/util/canonical_json.py
```

## Source lines 3463–3465 (python)

```python
from aletheia_forensis.util.canonical_json import canonical_json_bytes
```

## Source lines 3497–3499 (untyped)

```
src/aletheia_forensis/util/canonical_json.py
```

## Source lines 3505–3508 (python)

```python
def canonical_json_bytes(data: Any) -> bytes:
    return canonical_json(data).encode("utf-8")
```

## Source lines 3518–3525 (python)

```python
payload = (
    b"SomeDomain:v1\n"
    + canonical_json_bytes(obj)
    + b"\n"
)
hash_id = blake3_id(payload)
```

## Source lines 3568–3570 (untyped)

```
src/aletheia_forensis/ids/primitives.py
```

## Source lines 3574–3711 (python)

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

## Source lines 3718–3720 (untyped)

```
tests/test_ids_primitives.py
```

## Source lines 3724–3756 (python)

```python
from aletheia_forensis.ids.primitives import (
    compute_policy_snapshot_id,
    compute_extractor_config_hash,
    compute_extractor_manifest_binary_hash,
)
from aletheia_forensis.util.canonical_json import canonical_json_bytes
import blake3


def test_policy_snapshot_id_bytes_protocol():
    policy = {"b": 2, "a": 1}
    cj = canonical_json_bytes(policy)
    assert cj == b'{"a":1,"b":2}'

    payload = b"PolicySnapshot:v1\n" + cj + b"\n"
    expected = "blake3:" + blake3.blake3(payload).hexdigest()
    assert compute_policy_snapshot_id(policy) == expected


def test_extractor_config_hash_bytes_protocol():
    cfg = {"schema_version": "ExtractorConfigSchema:1", "settings": {}}
    payload = b"ExtractorConfig:v1\n" + canonical_json_bytes(cfg) + b"\n"
    expected = "blake3:" + blake3.blake3(payload).hexdigest()
    assert compute_extractor_config_hash(cfg) == expected


def test_extractor_manifest_hash_bytes_protocol():
    manifest = {"files": [{"path": "x.py", "hash": "blake3:00"}]}
    payload = b"ExtractorManifest:v1\n" + canonical_json_bytes(manifest) + b"\n"
    expected = "blake3:" + blake3.blake3(payload).hexdigest()
    assert compute_extractor_manifest_binary_hash(manifest) == expected
```

## Source lines 3784–3786 (untyped)

```
src/aletheia_forensis/policy/snapshot_store.py
```

## Source lines 3790–3937 (python)

```python
from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from aletheia_forensis.ids.primitives import compute_policy_snapshot_id
from aletheia_forensis.util.canonical_json import canonical_json_bytes

# IMPORTANT: adjust these imports to your actual helper module paths
from aletheia_forensis.util.atomic_write import atomic_write_bytes
from aletheia_forensis.util.locks import file_lock


SUPPORTED_POLICY_SCHEMA_VERSIONS = {"PolicySnapshotSchema:1"}


@dataclass(frozen=True)
class PolicySnapshotRecord:
    schema_version: str
    policy_snapshot_id: str
    created_utc: str
    policy: Any


def _utc_now_iso_no_subseconds() -> str:
    return (
        datetime.now(timezone.utc)
        .replace(microsecond=0)
        .isoformat()
        .replace("+00:00", "Z")
    )


def _id_to_filename(policy_snapshot_id: str) -> str:
    # IDs inside JSON remain "blake3:<hex>"
    # Filename replaces ":" with "_" for portability.
    return policy_snapshot_id.replace(":", "_")


def policy_snapshot_path(root_config_dir: Path, policy_snapshot_id: str) -> Path:
    # Locked persistence location:
    # config/policies/snapshots/blake3/<policy_snapshot_id>.json
    return (
        root_config_dir
        / "policies"
        / "snapshots"
        / "blake3"
        / f"{_id_to_filename(policy_snapshot_id)}.json"
    )


def persist_policy_snapshot(
    *,
    root_config_dir: Path,
    schema_version: str,
    policy_obj: Any,
) -> PolicySnapshotRecord:
    """
    LOCKED semantics (Option 1):
    - policy_snapshot_id derives ONLY from policy_obj bytes:
        blake3("PolicySnapshot:v1\\n" + canonical_json(policy_obj) + "\\n")
    - persisted file is immutable
    - if file exists: read-first and return existing created_utc (idempotent)
    - if mismatch/tamper: HARD FAIL
    """
    if schema_version not in SUPPORTED_POLICY_SCHEMA_VERSIONS:
        raise ValueError(f"Unsupported policy schema_version: {schema_version}")

    policy_snapshot_id = compute_policy_snapshot_id(policy_obj)
    out_path = policy_snapshot_path(root_config_dir, policy_snapshot_id)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    lock_path = out_path.with_suffix(out_path.suffix + ".lock")

    with file_lock(lock_path):
        if out_path.exists():
            existing_bytes = out_path.read_bytes()

            try:
                existing_obj = json.loads(existing_bytes.decode("utf-8"))
            except Exception as e:
                raise RuntimeError("Existing PolicySnapshot is not valid UTF-8 JSON") from e

            # Strict required-field checks (missing => hard fail)
            for k in ("schema_version", "policy_snapshot_id", "created_utc", "policy"):
                if k not in existing_obj:
                    raise RuntimeError(f"Existing PolicySnapshot missing required field: {k}")

            if existing_obj["schema_version"] != schema_version:
                raise RuntimeError("PolicySnapshot schema_version mismatch for existing snapshot_id")

            if existing_obj["policy_snapshot_id"] != policy_snapshot_id:
                raise RuntimeError("PolicySnapshot id mismatch inside existing file")

            # Verify content matches ID (tamper detection)
            derived = compute_policy_snapshot_id(existing_obj["policy"])
            if derived != policy_snapshot_id:
                raise RuntimeError("PolicySnapshot content does not match its policy_snapshot_id")

            # Verify immutability against the canonical bytes we would persist
            # NOTE: created_utc must come from the existing record to be idempotent.
            canonical_existing_bytes = (
                canonical_json_bytes(
                    {
                        "schema_version": existing_obj["schema_version"],
                        "policy_snapshot_id": existing_obj["policy_snapshot_id"],
                        "created_utc": existing_obj["created_utc"],
                        "policy": existing_obj["policy"],
                    }
                )
                + b"\n"
            )

            if existing_bytes != canonical_existing_bytes:
                raise RuntimeError(
                    "PolicySnapshot immutability/format violation: existing bytes are not canonical"
                )

            return PolicySnapshotRecord(
                schema_version=existing_obj["schema_version"],
                policy_snapshot_id=existing_obj["policy_snapshot_id"],
                created_utc=existing_obj["created_utc"],
                policy=existing_obj["policy"],
            )

        # First write: create immutable record with created_utc set once
        created_utc = _utc_now_iso_no_subseconds()
        record_obj = {
            "schema_version": schema_version,
            "policy_snapshot_id": policy_snapshot_id,
            "created_utc": created_utc,
            "policy": policy_obj,
        }
        record_bytes = canonical_json_bytes(record_obj) + b"\n"

        atomic_write_bytes(out_path, record_bytes)

        return PolicySnapshotRecord(
            schema_version=schema_version,
            policy_snapshot_id=policy_snapshot_id,
            created_utc=created_utc,
            policy=policy_obj,
        )
```

## Source lines 3944–3946 (untyped)

```
tests/test_policy_snapshot_store.py
```

## Source lines 3950–4028 (python)

```python
from pathlib import Path
import tempfile

from aletheia_forensis.policy.snapshot_store import (
    persist_policy_snapshot,
    policy_snapshot_path,
)


def test_policy_snapshot_persistence_idempotent_and_immutable():
    with tempfile.TemporaryDirectory() as td:
        root = Path(td) / "config"
        policy = {"x": 1}

        r1 = persist_policy_snapshot(
            root_config_dir=root,
            schema_version="PolicySnapshotSchema:1",
            policy_obj=policy,
        )

        p = policy_snapshot_path(root, r1.policy_snapshot_id)
        assert p.exists()

        # second run: must return same created_utc and not drift
        r2 = persist_policy_snapshot(
            root_config_dir=root,
            schema_version="PolicySnapshotSchema:1",
            policy_obj=policy,
        )

        assert r2.policy_snapshot_id == r1.policy_snapshot_id
        assert r2.created_utc == r1.created_utc
        assert p.read_bytes() == p.read_bytes()


def test_policy_snapshot_tamper_detected():
    with tempfile.TemporaryDirectory() as td:
        root = Path(td) / "config"
        policy = {"x": 1}

        r1 = persist_policy_snapshot(
            root_config_dir=root,
            schema_version="PolicySnapshotSchema:1",
            policy_obj=policy,
        )

        p = policy_snapshot_path(root, r1.policy_snapshot_id)
        txt = p.read_text("utf-8")

        # Tamper with content
        p.write_text(txt.replace('"x":1', '"x":2'), "utf-8")

        try:
            persist_policy_snapshot(
                root_config_dir=root,
                schema_version="PolicySnapshotSchema:1",
                policy_obj=policy,
            )
            assert False, "Expected hard fail on tamper"
        except RuntimeError:
            pass


def test_policy_snapshot_unsupported_schema_hard_fails():
    with tempfile.TemporaryDirectory() as td:
        root = Path(td) / "config"
        policy = {"x": 1}

        try:
            persist_policy_snapshot(
                root_config_dir=root,
                schema_version="PolicySnapshotSchema:999",
                policy_obj=policy,
            )
            assert False, "Expected hard fail on unsupported schema"
        except ValueError:
            pass
```

## Source lines 4035–4038 (python)

```python
from aletheia_forensis.util.atomic_write import atomic_write_bytes
from aletheia_forensis.util.locks import file_lock
```

## Source lines 4173–4175 (bash)

```bash
tree -a -L 5 /home/deck/ai-computer-diagnostician/aletheia-forensis
```

## Source lines 4179–4183 (bash)

```bash
sudo pacman -S tree        # Arch / SteamOS
# or
sudo apt install tree      # Debian/Ubuntu
```

## Source lines 4187–4189 (bash)

```bash
tree -a -L 6 /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis
```

## Source lines 4197–4224 (untyped)

```
aletheia-forensis/
├── src/
│   └── aletheia_forensis/
│       ├── util/
│       │   └── canonical_json.py
│       │       ├── canonical_json()
│       │       └── canonical_json_bytes()
│       │
│       ├── ids/
│       │   └── primitives.py
│       │       ├── blake3_id()
│       │       ├── compute_file_id()
│       │       ├── compute_policy_snapshot_id()
│       │       ├── compute_extractor_config_hash()
│       │       ├── compute_executable_binary_hash()
│       │       └── manifest helpers
│       │
│       └── policy/
│           └── snapshot_store.py
│               └── persist_policy_snapshot()
│
├── tests/
│   ├── test_ids_primitives.py
│   └── test_policy_snapshot_store.py
│
└── (other folders already existed: logs/, evidence_store/, etc.)
```

## Source lines 4283–4285 (untyped)

```
src/aletheia_forensis/provenance/extractor_config.py
```

## Source lines 4379–4392 (untyped)

```
src/aletheia_forensis/
├── ids/
│   └── primitives.py
├── policy/
│   └── snapshot_store.py
├── utils/
│   └── canonical_json.py
├── storage/
│   ├── atomic.py
│   └── locks.py
├── schema/
│   └── validate.py
```

## Source lines 4405–4410 (untyped)

```
src/aletheia_forensis/tests/
├── test_ids_primitives.py
├── test_policy_snapshot_store.py
├── test_primitives.py
```

## Source lines 4422–4430 (untyped)

```
evidence_store/
├── artifacts/blake3
├── objects/blake3
├── quarantine/
│   ├── corrupted
│   ├── partial
│   └── unreadable
```

## Source lines 4444–4446 (untyped)

```
src/aletheia_forensis/utils/canonical_json.py
```

## Source lines 4450–4452 (python)

```python
from aletheia_forensis.util.canonical_json import canonical_json_bytes
```

## Source lines 4460–4462 (python)

```python
from aletheia_forensis.utils.canonical_json import canonical_json_bytes
```

## Source lines 4478–4481 (python)

```python
from aletheia_forensis.util.atomic_write import atomic_write_bytes
from aletheia_forensis.util.locks import file_lock
```

## Source lines 4485–4489 (untyped)

```
src/aletheia_forensis/storage/
├── atomic.py
└── locks.py
```

## Source lines 4493–4496 (python)

```python
from aletheia_forensis.storage.atomic import atomic_write_bytes
from aletheia_forensis.storage.locks import file_lock
```

## Source lines 4507–4510 (untyped)

```
src/aletheia_forensis/provenance/
src/aletheia_forensis/evidence/
```

## Source lines 4564–4566 (bash)

```bash
ls -la /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis
```

## Source lines 4572–4575 (bash)

```bash
mv /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/utils \
   /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/util
```

## Source lines 4585–4587 (bash)

```bash
touch /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/util/__init__.py
```

## Source lines 4593–4596 (bash)

```bash
grep -R --line-number "aletheia_forensis\.utils" \
  /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis || true
```

## Source lines 4608–4610 (bash)

```bash
pytest -q
```

## Source lines 4617–4619 (untyped)

```
src/aletheia_forensis/storage/{atomic.py,locks.py}
```

## Source lines 4623–4626 (python)

```python
from aletheia_forensis.storage.atomic import atomic_write_bytes
from aletheia_forensis.storage.locks import file_lock
```

## Source lines 4666–4668 (bash)

```bash
grep -R --line-number "aletheia_forensis\.utils" /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis || true
```

## Source lines 4675–4677 (bash)

```bash
ls -la /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/util
```

## Source lines 4686–4689 (bash)

```bash
mkdir -p /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/provenance
touch /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/provenance/__init__.py
```

## Source lines 4714–4717 (bash)

```bash
mkdir -p /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/provenance
touch /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/provenance/__init__.py
```

## Source lines 4721–4723 (untyped)

```
src/aletheia_forensis/provenance/extractor_config.py
```

## Source lines 4727–4798 (python)

```python
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict

from aletheia_forensis.ids.primitives import compute_extractor_config_hash

SUPPORTED_EXTRACTOR_CONFIG_SCHEMA_VERSIONS = {"ExtractorConfigSchema:1"}


class ExtractorConfigError(ValueError):
    pass


@dataclass(frozen=True)
class ExtractorConfig:
    """
    AUTHORITATIVE extractor configuration.

    LOCKED schema:
      {
        "schema_version": "ExtractorConfigSchema:1",
        "settings": {}
      }

    Notes:
    - 'settings' MUST exist even if empty
    - No floats / non-JSON-native types are permitted (enforced via canonical_json)
    """
    schema_version: str
    settings: Dict[str, Any]

    def to_json_obj(self) -> dict:
        return {
            "schema_version": self.schema_version,
            "settings": self.settings,
        }

    @staticmethod
    def validate_json_obj(obj: Any) -> None:
        if not isinstance(obj, dict):
            raise ExtractorConfigError("ExtractorConfig must be a JSON object")

        sv = obj.get("schema_version")
        if sv not in SUPPORTED_EXTRACTOR_CONFIG_SCHEMA_VERSIONS:
            raise ExtractorConfigError(f"Unsupported ExtractorConfig schema_version: {sv!r}")

        if "settings" not in obj:
            raise ExtractorConfigError("ExtractorConfig missing required field: settings")

        settings = obj["settings"]
        if not isinstance(settings, dict):
            raise ExtractorConfigError("ExtractorConfig.settings must be a JSON object")

        # Keys must be strings; values validated indirectly by canonical_json during hashing/serialization
        for k in settings.keys():
            if not isinstance(k, str):
                raise ExtractorConfigError("ExtractorConfig.settings keys must be strings")

    @classmethod
    def from_json_obj(cls, obj: Any) -> "ExtractorConfig":
        cls.validate_json_obj(obj)
        return cls(schema_version=obj["schema_version"], settings=obj["settings"])

    def config_hash(self) -> str:
        """
        LOCKED hash:
          blake3("ExtractorConfig:v1\\n" + canonical_json(config_obj) + "\\n")
        """
        return compute_extractor_config_hash(self.to_json_obj())
```

## Source lines 4805–4807 (untyped)

```
src/aletheia_forensis/tests/test_extractor_config.py
```

## Source lines 4811–4826 (python)

```python
import blake3

from aletheia_forensis.provenance.extractor_config import ExtractorConfig
from aletheia_forensis.util.canonical_json import canonical_json_bytes


def test_extractor_config_hash_protocol():
    cfg = ExtractorConfig(schema_version="ExtractorConfigSchema:1", settings={})
    obj = cfg.to_json_obj()

    payload = b"ExtractorConfig:v1\n" + canonical_json_bytes(obj) + b"\n"
    expected = "blake3:" + blake3.blake3(payload).hexdigest()

    assert cfg.config_hash() == expected
```

## Source lines 4848–4850 (untyped)

```
src/aletheia_forensis/provenance/extractor_provenance.py
```

## Source lines 4854–4990 (python)

```python
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Literal, Optional

from aletheia_forensis.provenance.extractor_config import ExtractorConfig

SUPPORTED_EXTRACTOR_PROVENANCE_SCHEMA_VERSIONS = {"ExtractorProvenanceSchema:1"}

# LOCKED: fixed identifier strings only (drift-proof).
# Extend this set deliberately when you add new extractors.
ALLOWED_EXTRACTOR_NAMES = {
    "ffprobe",
    "ffmpeg",
    "mediainfo",
    "aletheia_forensis_manifest",  # Phase-2 fallback: manifest-hashed "python extractor"
}

BinaryHashMethod = Literal["executable_bytes", "manifest_v1", "wheel_bytes"]


class ExtractorProvenanceError(ValueError):
    pass


@dataclass(frozen=True)
class ExtractorProvenance:
    """
    AUTHORITATIVE provenance for any extractor used to produce evidence.

    LOCKED schema:
      {
        "schema_version": "ExtractorProvenanceSchema:1",
        "extractor_name": "string (allowlist)",
        "extractor_binary_hash": "blake3:<hex>",
        "extractor_binary_hash_method": "executable_bytes|manifest_v1|wheel_bytes",
        "extractor_config_hash": "blake3:<hex>"
      }
    """
    schema_version: str
    extractor_name: str
    extractor_binary_hash: str
    extractor_binary_hash_method: BinaryHashMethod
    extractor_config_hash: str

    def to_json_obj(self) -> dict:
        return {
            "schema_version": self.schema_version,
            "extractor_name": self.extractor_name,
            "extractor_binary_hash": self.extractor_binary_hash,
            "extractor_binary_hash_method": self.extractor_binary_hash_method,
            "extractor_config_hash": self.extractor_config_hash,
        }

    @staticmethod
    def validate_json_obj(obj: Any) -> None:
        if not isinstance(obj, dict):
            raise ExtractorProvenanceError("ExtractorProvenance must be a JSON object")

        sv = obj.get("schema_version")
        if sv not in SUPPORTED_EXTRACTOR_PROVENANCE_SCHEMA_VERSIONS:
            raise ExtractorProvenanceError(f"Unsupported ExtractorProvenance schema_version: {sv!r}")

        for k in (
            "extractor_name",
            "extractor_binary_hash",
            "extractor_binary_hash_method",
            "extractor_config_hash",
        ):
            if k not in obj:
                raise ExtractorProvenanceError(f"ExtractorProvenance missing required field: {k}")

        name = obj["extractor_name"]
        if not isinstance(name, str):
            raise ExtractorProvenanceError("extractor_name must be a string")
        if name not in ALLOWED_EXTRACTOR_NAMES:
            raise ExtractorProvenanceError(f"extractor_name not in allowlist: {name!r}")

        bh = obj["extractor_binary_hash"]
        if not (isinstance(bh, str) and bh.startswith("blake3:")):
            raise ExtractorProvenanceError("extractor_binary_hash must be 'blake3:<hex>'")

        method = obj["extractor_binary_hash_method"]
        if method not in ("executable_bytes", "manifest_v1", "wheel_bytes"):
            raise ExtractorProvenanceError("extractor_binary_hash_method is invalid")

        ch = obj["extractor_config_hash"]
        if not (isinstance(ch, str) and ch.startswith("blake3:")):
            raise ExtractorProvenanceError("extractor_config_hash must be 'blake3:<hex>'")

    @classmethod
    def from_json_obj(cls, obj: Any) -> "ExtractorProvenance":
        cls.validate_json_obj(obj)
        return cls(
            schema_version=obj["schema_version"],
            extractor_name=obj["extractor_name"],
            extractor_binary_hash=obj["extractor_binary_hash"],
            extractor_binary_hash_method=obj["extractor_binary_hash_method"],
            extractor_config_hash=obj["extractor_config_hash"],
        )

    @classmethod
    def from_parts(
        cls,
        *,
        extractor_name: str,
        extractor_binary_hash: str,
        extractor_binary_hash_method: BinaryHashMethod,
        extractor_config: ExtractorConfig,
        schema_version: str = "ExtractorProvenanceSchema:1",
    ) -> "ExtractorProvenance":
        """
        Construct provenance while guaranteeing internal consistency:
        - extractor_name allowlist enforced
        - extractor_config_hash derived from ExtractorConfig object
        """
        if schema_version not in SUPPORTED_EXTRACTOR_PROVENANCE_SCHEMA_VERSIONS:
            raise ExtractorProvenanceError(f"Unsupported ExtractorProvenance schema_version: {schema_version!r}")

        if extractor_name not in ALLOWED_EXTRACTOR_NAMES:
            raise ExtractorProvenanceError(f"extractor_name not in allowlist: {extractor_name!r}")

        if not (isinstance(extractor_binary_hash, str) and extractor_binary_hash.startswith("blake3:")):
            raise ExtractorProvenanceError("extractor_binary_hash must be 'blake3:<hex>'")

        if extractor_binary_hash_method not in ("executable_bytes", "manifest_v1", "wheel_bytes"):
            raise ExtractorProvenanceError("extractor_binary_hash_method is invalid")

        return cls(
            schema_version=schema_version,
            extractor_name=extractor_name,
            extractor_binary_hash=extractor_binary_hash,
            extractor_binary_hash_method=extractor_binary_hash_method,
            extractor_config_hash=extractor_config.config_hash(),
        )
```

## Source lines 4997–4999 (untyped)

```
src/aletheia_forensis/tests/test_extractor_provenance.py
```

## Source lines 5003–5030 (python)

```python
import pytest

from aletheia_forensis.provenance.extractor_config import ExtractorConfig
from aletheia_forensis.provenance.extractor_provenance import ExtractorProvenance


def test_extractor_provenance_from_parts_binds_config_hash():
    cfg = ExtractorConfig(schema_version="ExtractorConfigSchema:1", settings={})
    prov = ExtractorProvenance.from_parts(
        extractor_name="ffprobe",
        extractor_binary_hash="blake3:" + "0" * 64,
        extractor_binary_hash_method="executable_bytes",
        extractor_config=cfg,
    )
    assert prov.extractor_config_hash == cfg.config_hash()


def test_extractor_provenance_allowlist_enforced():
    cfg = ExtractorConfig(schema_version="ExtractorConfigSchema:1", settings={})
    with pytest.raises(ValueError):
        ExtractorProvenance.from_parts(
            extractor_name="FFPROBE",  # not allowed (case drift)
            extractor_binary_hash="blake3:" + "0" * 64,
            extractor_binary_hash_method="executable_bytes",
            extractor_config=cfg,
        )
```

## Source lines 5037–5039 (bash)

```bash
pip install pytest
```

## Source lines 5043–5045 (bash)

```bash
pytest -q
```

## Source lines 5119–5121 (untyped)

```
src/aletheia_forensis/dev_smoke_test.py
```

## Source lines 5129–5131 (bash)

```bash
mv src/aletheia_forensis/dev_smoke_test.py src/aletheia_forensis/dev_smoke.py
```

## Source lines 5155–5297 (python)

```python
from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from aletheia_forensis.ids.primitives import compute_policy_snapshot_id
from aletheia_forensis.util.canonical_json import canonical_json_bytes

from aletheia_forensis.storage.atomic import atomic_write_bytes
from aletheia_forensis.storage.locks import file_lock


SUPPORTED_POLICY_SCHEMA_VERSIONS = {"PolicySnapshotSchema:1"}


@dataclass(frozen=True)
class PolicySnapshotRecord:
    schema_version: str
    policy_snapshot_id: str
    created_utc: str
    policy: Any


def _utc_now_iso_no_subseconds() -> str:
    return (
        datetime.now(timezone.utc)
        .replace(microsecond=0)
        .isoformat()
        .replace("+00:00", "Z")
    )


def _id_to_filename(snapshot_id: str) -> str:
    # Inside JSON: "blake3:<hex>"
    # On disk filename: ":" -> "_" for portability
    return snapshot_id.replace(":", "_")


def policy_snapshot_path(root_config_dir: Path, policy_snapshot_id: str) -> Path:
    # LOCKED location:
    # config/policies/snapshots/blake3/blake3_<hex>.json
    return (
        root_config_dir
        / "policies"
        / "snapshots"
        / "blake3"
        / f"{_id_to_filename(policy_snapshot_id)}.json"
    )


def persist_policy_snapshot(
    *,
    root_config_dir: Path,
    schema_version: str,
    policy_obj: Any,
) -> PolicySnapshotRecord:
    """
    LOCKED semantics (Option 1: read-first / write-once):
    - policy_snapshot_id derives ONLY from policy_obj:
        blake3("PolicySnapshot:v1\\n" + canonical_json(policy_obj) + "\\n")
    - persisted file is immutable
    - if file exists: validate + return existing created_utc (idempotent)
    - tamper / mismatch / non-canonical bytes -> HARD FAIL
    """
    if schema_version not in SUPPORTED_POLICY_SCHEMA_VERSIONS:
        raise ValueError(f"Unsupported policy schema_version: {schema_version}")

    policy_snapshot_id = compute_policy_snapshot_id(policy_obj)
    out_path = policy_snapshot_path(root_config_dir, policy_snapshot_id)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    lock_path = out_path.with_suffix(out_path.suffix + ".lock")
    with file_lock(lock_path):
        if out_path.exists():
            existing_bytes = out_path.read_bytes()

            try:
                existing_obj = json.loads(existing_bytes.decode("utf-8"))
            except Exception as e:
                raise RuntimeError("Existing PolicySnapshot is not valid UTF-8 JSON") from e

            # Required fields strict
            for k in ("schema_version", "policy_snapshot_id", "created_utc", "policy"):
                if k not in existing_obj:
                    raise RuntimeError(f"Existing PolicySnapshot missing required field: {k}")

            if existing_obj["schema_version"] != schema_version:
                raise RuntimeError("PolicySnapshot schema_version mismatch for existing snapshot_id")

            if existing_obj["policy_snapshot_id"] != policy_snapshot_id:
                raise RuntimeError("PolicySnapshot id mismatch inside existing file")

            # Verify content hashes to same id (tamper detection)
            derived = compute_policy_snapshot_id(existing_obj["policy"])
            if derived != policy_snapshot_id:
                raise RuntimeError("PolicySnapshot content does not match its policy_snapshot_id")

            # Enforce canonical on-disk bytes (immutability + format lock)
            canonical_existing_bytes = (
                canonical_json_bytes(
                    {
                        "schema_version": existing_obj["schema_version"],
                        "policy_snapshot_id": existing_obj["policy_snapshot_id"],
                        "created_utc": existing_obj["created_utc"],
                        "policy": existing_obj["policy"],
                    }
                )
                + b"\n"
            )

            if existing_bytes != canonical_existing_bytes:
                raise RuntimeError(
                    "PolicySnapshot immutability/format violation: existing bytes are not canonical"
                )

            return PolicySnapshotRecord(
                schema_version=existing_obj["schema_version"],
                policy_snapshot_id=existing_obj["policy_snapshot_id"],
                created_utc=existing_obj["created_utc"],
                policy=existing_obj["policy"],
            )

        created_utc = _utc_now_iso_no_subseconds()
        record_obj = {
            "schema_version": schema_version,
            "policy_snapshot_id": policy_snapshot_id,
            "created_utc": created_utc,
            "policy": policy_obj,
        }
        record_bytes = canonical_json_bytes(record_obj) + b"\n"
        atomic_write_bytes(out_path, record_bytes)

        return PolicySnapshotRecord(
            schema_version=schema_version,
            policy_snapshot_id=policy_snapshot_id,
            created_utc=created_utc,
            policy=policy_obj,
        )
```

## Source lines 5305–5307 (bash)

```bash
pytest -q
```

## Source lines 5314–5316 (bash)

```bash
python -c "from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot; print(persist_policy_snapshot)"
```

## Source lines 5334–5336 (untyped)

```
(deck@steamdeck aletheia_forensis)$
```

## Source lines 5340–5342 (untyped)

```
.../aletheia-forensis/src/aletheia_forensis
```

## Source lines 5346–5348 (untyped)

```
src/aletheia_forensis/dev_smoke_test.py
```

## Source lines 5356–5358 (bash)

```bash
mv dev_smoke_test.py dev_smoke.py
```

## Source lines 5381–5383 (bash)

```bash
ls -la dev_smoke*
```

## Source lines 5387–5389 (untyped)

```
dev_smoke.py
```

## Source lines 5399–5402 (bash)

```bash
cd ../../
pytest -q
```

## Source lines 5475–5479 (untyped)

```
aletheia-forensis/
└── src/
    └── aletheia_forensis/
```

## Source lines 5495–5497 (bash)

```bash
PYTHONPATH=src pytest -q
```

## Source lines 5508–5513 (ini)

```ini
[pytest]
pythonpath = src
testpaths = src/aletheia_forensis/tests
addopts = -q
```

## Source lines 5517–5519 (bash)

```bash
pytest
```

## Source lines 5529–5532 (bash)

```bash
pip install -e .
pytest -q
```

## Source lines 5541–5544 (bash)

```bash
which python
which pytest
```

## Source lines 5569–5571 (bash)

```bash
source .venv/bin/activate
```

## Source lines 5575–5578 (bash)

```bash
which python
which pytest
```

## Source lines 5585–5587 (bash)

```bash
PYTHONPATH=src pytest -q
```

## Source lines 5595–5602 (bash)

```bash
cat > pytest.ini <<'EOF'
[pytest]
pythonpath = src
testpaths = src/aletheia_forensis/tests
addopts = -q
EOF
```

## Source lines 5606–5608 (bash)

```bash
pytest
```

## Source lines 5612–5614 (bash)

```bash
ls -la .venv/bin | grep pytest || true
```

## Source lines 5630–5632 (bash)

```bash
PYTHONPATH=src pytest -q
```

## Source lines 5636–5643 (bash)

```bash
cat > pytest.ini <<'EOF'
[pytest]
pythonpath = src
testpaths = src/aletheia_forensis/tests
addopts = -q
EOF
```

## Source lines 5647–5649 (bash)

```bash
pytest
```

## Source lines 5685–5687 (bash)

```bash
sed -n '1,120p' src/aletheia_forensis/policy/snapshot_store.py
```

## Source lines 5691–5693 (bash)

```bash
grep -nE '^(def|class) ' src/aletheia_forensis/policy/snapshot_store.py
```

## Source lines 5703–5830 (python)

```python
from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from aletheia_forensis.ids.primitives import compute_policy_snapshot_id
from aletheia_forensis.util.canonical_json import canonical_json_bytes

from aletheia_forensis.storage.atomic import atomic_write_bytes
from aletheia_forensis.storage.locks import file_lock


SUPPORTED_POLICY_SCHEMA_VERSIONS = {"PolicySnapshotSchema:1"}


@dataclass(frozen=True)
class PolicySnapshotRecord:
    schema_version: str
    policy_snapshot_id: str
    created_utc: str
    policy: Any


def _utc_now_iso_no_subseconds() -> str:
    return (
        datetime.now(timezone.utc)
        .replace(microsecond=0)
        .isoformat()
        .replace("+00:00", "Z")
    )


def _id_to_filename(snapshot_id: str) -> str:
    return snapshot_id.replace(":", "_")


def policy_snapshot_path(root_config_dir: Path, policy_snapshot_id: str) -> Path:
    return (
        root_config_dir
        / "policies"
        / "snapshots"
        / "blake3"
        / f"{_id_to_filename(policy_snapshot_id)}.json"
    )


def persist_policy_snapshot(
    *,
    root_config_dir: Path,
    schema_version: str,
    policy_obj: Any,
) -> PolicySnapshotRecord:
    if schema_version not in SUPPORTED_POLICY_SCHEMA_VERSIONS:
        raise ValueError(f"Unsupported policy schema_version: {schema_version}")

    policy_snapshot_id = compute_policy_snapshot_id(policy_obj)
    out_path = policy_snapshot_path(root_config_dir, policy_snapshot_id)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    lock_path = out_path.with_suffix(out_path.suffix + ".lock")
    with file_lock(lock_path):
        if out_path.exists():
            existing_bytes = out_path.read_bytes()

            try:
                existing_obj = json.loads(existing_bytes.decode("utf-8"))
            except Exception as e:
                raise RuntimeError("Existing PolicySnapshot is not valid UTF-8 JSON") from e

            for k in ("schema_version", "policy_snapshot_id", "created_utc", "policy"):
                if k not in existing_obj:
                    raise RuntimeError(f"Existing PolicySnapshot missing required field: {k}")

            if existing_obj["schema_version"] != schema_version:
                raise RuntimeError("PolicySnapshot schema_version mismatch for existing snapshot_id")

            if existing_obj["policy_snapshot_id"] != policy_snapshot_id:
                raise RuntimeError("PolicySnapshot id mismatch inside existing file")

            derived = compute_policy_snapshot_id(existing_obj["policy"])
            if derived != policy_snapshot_id:
                raise RuntimeError("PolicySnapshot content does not match its policy_snapshot_id")

            canonical_existing_bytes = (
                canonical_json_bytes(
                    {
                        "schema_version": existing_obj["schema_version"],
                        "policy_snapshot_id": existing_obj["policy_snapshot_id"],
                        "created_utc": existing_obj["created_utc"],
                        "policy": existing_obj["policy"],
                    }
                )
                + b"\n"
            )

            if existing_bytes != canonical_existing_bytes:
                raise RuntimeError(
                    "PolicySnapshot immutability/format violation: existing bytes are not canonical"
                )

            return PolicySnapshotRecord(
                schema_version=existing_obj["schema_version"],
                policy_snapshot_id=existing_obj["policy_snapshot_id"],
                created_utc=existing_obj["created_utc"],
                policy=existing_obj["policy"],
            )

        created_utc = _utc_now_iso_no_subseconds()
        record_obj = {
            "schema_version": schema_version,
            "policy_snapshot_id": policy_snapshot_id,
            "created_utc": created_utc,
            "policy": policy_obj,
        }
        record_bytes = canonical_json_bytes(record_obj) + b"\n"
        atomic_write_bytes(out_path, record_bytes)

        return PolicySnapshotRecord(
            schema_version=schema_version,
            policy_snapshot_id=policy_snapshot_id,
            created_utc=created_utc,
            policy=policy_obj,
        )
```

## Source lines 5834–5838 (bash)

```bash
cat > src/aletheia_forensis/policy/snapshot_store.py <<'EOF'
# (paste the full file above here)
EOF
```

## Source lines 5844–5846 (bash)

```bash
PYTHONPATH=src python -c "from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot; print('OK', persist_policy_snapshot)"
```

## Source lines 5854–5856 (bash)

```bash
PYTHONPATH=src pytest -q
```

## Source lines 5931–6068 (bash)

```bash
cat > src/aletheia_forensis/policy/snapshot_store.py <<'EOF'
from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from aletheia_forensis.ids.primitives import compute_policy_snapshot_id
from aletheia_forensis.util.canonical_json import canonical_json_bytes

from aletheia_forensis.storage.atomic import atomic_write_bytes
from aletheia_forensis.storage.locks import file_lock


SUPPORTED_POLICY_SCHEMA_VERSIONS = {"PolicySnapshotSchema:1"}


@dataclass(frozen=True)
class PolicySnapshotRecord:
    schema_version: str
    policy_snapshot_id: str
    created_utc: str
    policy: Any


def _utc_now_iso_no_subseconds() -> str:
    return (
        datetime.now(timezone.utc)
        .replace(microsecond=0)
        .isoformat()
        .replace("+00:00", "Z")
    )


def _id_to_filename(snapshot_id: str) -> str:
    return snapshot_id.replace(":", "_")


def policy_snapshot_path(root_config_dir: Path, policy_snapshot_id: str) -> Path:
    return (
        root_config_dir
        / "policies"
        / "snapshots"
        / "blake3"
        / f"{_id_to_filename(policy_snapshot_id)}.json"
    )


def persist_policy_snapshot(
    *,
    root_config_dir: Path,
    schema_version: str,
    policy_obj: Any,
) -> PolicySnapshotRecord:
    """
    LOCKED semantics (Option 1: read-first / write-once):
    - policy_snapshot_id derives ONLY from policy_obj:
        blake3("PolicySnapshot:v1\\n" + canonical_json(policy_obj) + "\\n")
    - persisted file is immutable
    - if file exists: validate + return existing created_utc (idempotent)
    - tamper / mismatch / non-canonical bytes -> HARD FAIL
    """
    if schema_version not in SUPPORTED_POLICY_SCHEMA_VERSIONS:
        raise ValueError(f"Unsupported policy schema_version: {schema_version}")

    policy_snapshot_id = compute_policy_snapshot_id(policy_obj)
    out_path = policy_snapshot_path(root_config_dir, policy_snapshot_id)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    lock_path = out_path.with_suffix(out_path.suffix + ".lock")
    with file_lock(lock_path):
        if out_path.exists():
            existing_bytes = out_path.read_bytes()

            try:
                existing_obj = json.loads(existing_bytes.decode("utf-8"))
            except Exception as e:
                raise RuntimeError("Existing PolicySnapshot is not valid UTF-8 JSON") from e

            for k in ("schema_version", "policy_snapshot_id", "created_utc", "policy"):
                if k not in existing_obj:
                    raise RuntimeError(f"Existing PolicySnapshot missing required field: {k}")

            if existing_obj["schema_version"] != schema_version:
                raise RuntimeError("PolicySnapshot schema_version mismatch for existing snapshot_id")

            if existing_obj["policy_snapshot_id"] != policy_snapshot_id:
                raise RuntimeError("PolicySnapshot id mismatch inside existing file")

            derived = compute_policy_snapshot_id(existing_obj["policy"])
            if derived != policy_snapshot_id:
                raise RuntimeError("PolicySnapshot content does not match its policy_snapshot_id")

            canonical_existing_bytes = (
                canonical_json_bytes(
                    {
                        "schema_version": existing_obj["schema_version"],
                        "policy_snapshot_id": existing_obj["policy_snapshot_id"],
                        "created_utc": existing_obj["created_utc"],
                        "policy": existing_obj["policy"],
                    }
                )
                + b"\n"
            )

            if existing_bytes != canonical_existing_bytes:
                raise RuntimeError(
                    "PolicySnapshot immutability/format violation: existing bytes are not canonical"
                )

            return PolicySnapshotRecord(
                schema_version=existing_obj["schema_version"],
                policy_snapshot_id=existing_obj["policy_snapshot_id"],
                created_utc=existing_obj["created_utc"],
                policy=existing_obj["policy"],
            )

        created_utc = _utc_now_iso_no_subseconds()
        record_obj = {
            "schema_version": schema_version,
            "policy_snapshot_id": policy_snapshot_id,
            "created_utc": created_utc,
            "policy": policy_obj,
        }
        record_bytes = canonical_json_bytes(record_obj) + b"\n"
        atomic_write_bytes(out_path, record_bytes)

        return PolicySnapshotRecord(
            schema_version=schema_version,
            policy_snapshot_id=policy_snapshot_id,
            created_utc=created_utc,
            policy=policy_obj,
        )
EOF
```

## Source lines 6083–6118 (bash)

```bash
cat > src/aletheia_forensis/tests/test_ids_primitives_protocols.py <<'EOF'
import blake3

from aletheia_forensis.ids.primitives import (
    compute_policy_snapshot_id,
    compute_extractor_config_hash,
    compute_extractor_manifest_binary_hash,
)
from aletheia_forensis.util.canonical_json import canonical_json_bytes


def test_policy_snapshot_id_bytes_protocol():
    policy = {"b": 2, "a": 1}
    cj = canonical_json_bytes(policy)
    assert cj == b'{"a":1,"b":2}'

    payload = b"PolicySnapshot:v1\n" + cj + b"\n"
    expected = "blake3:" + blake3.blake3(payload).hexdigest()
    assert compute_policy_snapshot_id(policy) == expected


def test_extractor_config_hash_bytes_protocol():
    cfg = {"schema_version": "ExtractorConfigSchema:1", "settings": {}}
    payload = b"ExtractorConfig:v1\n" + canonical_json_bytes(cfg) + b"\n"
    expected = "blake3:" + blake3.blake3(payload).hexdigest()
    assert compute_extractor_config_hash(cfg) == expected


def test_extractor_manifest_hash_bytes_protocol():
    manifest = {"files": [{"path": "x.py", "hash": "blake3:00"}]}
    payload = b"ExtractorManifest:v1\n" + canonical_json_bytes(manifest) + b"\n"
    expected = "blake3:" + blake3.blake3(payload).hexdigest()
    assert compute_extractor_manifest_binary_hash(manifest) == expected
EOF
```

## Source lines 6126–6128 (bash)

```bash
PYTHONPATH=src python -c "from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot; print('OK')"
```

## Source lines 6134–6136 (bash)

```bash
PYTHONPATH=src pytest -q
```

## Source lines 6171–6173 (untyped)

```
src/aletheia_forensis/util/canonical_json.py
```

## Source lines 6192–6194 (untyped)

```
src/aletheia_forensis/ids/primitives.py
```

## Source lines 6212–6214 (untyped)

```
src/aletheia_forensis/policy/snapshot_store.py
```

## Source lines 6235–6237 (untyped)

```
src/aletheia_forensis/provenance/extractor_config.py
```

## Source lines 6251–6253 (untyped)

```
src/aletheia_forensis/provenance/extractor_provenance.py
```

## Source lines 6283–6288 (untyped)

```
evidence_store/
├── objects/blake3
├── artifacts/blake3
├── quarantine/{corrupted,partial,unreadable}
```

## Source lines 6301–6303 (untyped)

```
src/aletheia_forensis/evidence/snapshot.py
```

## Source lines 6322–6324 (untyped)

```
src/aletheia_forensis/evidence/object.py
```

## Source lines 6343–6345 (untyped)

```
src/aletheia_forensis/evidence/gap.py
```

## Source lines 6404–6406 (bash)

```bash
tree -a -L 6 /home/deck/ai-computer-diagnostician/aletheia-forensis
```

## Source lines 6410–6413 (bash)

```bash
tree -a -L 4 /home/deck/ai-computer-diagnostician/aletheia-forensis
tree -a -L 6 /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis
```

## Source lines 6740–6742 (untyped)

```
src/aletheia_forensis/tests/test_exstractor_config
```

## Source lines 6751–6753 (bash)

```bash
rm -f src/aletheia_forensis/tests/test_exstractor_config
```

## Source lines 6772–6775 (bash)

```bash
mkdir -p evidence_store/snapshots/blake3
mkdir -p evidence_store/gaps/blake3
```

## Source lines 6785–6787 (untyped)

```
src/aletheia_forensis/__pycache__/dev_smoke_test*.pyc
```

## Source lines 6791–6793 (bash)

```bash
find src -name "__pycache__" -type d -exec rm -rf {} +
```

## Source lines 6841–6844 (bash)

```bash
mkdir -p src/aletheia_forensis/evidence
touch src/aletheia_forensis/evidence/__init__.py
```

## Source lines 6852–7137 (python)

```python
from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable, List, Tuple

from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.storage.atomic import atomic_write_bytes
from aletheia_forensis.storage.locks import file_lock


SUPPORTED_EVIDENCE_SNAPSHOT_SCHEMA_VERSIONS = {"EvidenceSnapshotSchema:1"}
SUPPORTED_EVIDENCE_SNAPSHOT_MANIFEST_SCHEMA_VERSIONS = {"EvidenceSnapshotManifest:1"}
ALLOWED_STOP_STATES_SUBSYSTEM1 = {"RESOLVED", "HALT_STRUCTURAL"}  # Subsystem 1 lock


class EvidenceSnapshotError(RuntimeError):
    pass


@dataclass(frozen=True)
class EvidenceSnapshotRecord:
    schema_version: str
    evidence_snapshot_id: str
    policy_snapshot_id: str
    created_utc: str
    extractors: List[dict]
    files: List[dict]
    stop_state: str


def _utc_now_iso_no_subseconds() -> str:
    return (
        datetime.now(timezone.utc)
        .replace(microsecond=0)
        .isoformat()
        .replace("+00:00", "Z")
    )


def _id_to_filename(snapshot_id: str) -> str:
    # Inside JSON: "blake3:<hex>"
    # On disk filename: ":" -> "_" for portability
    return snapshot_id.replace(":", "_")


def evidence_snapshot_path(root_evidence_dir: Path, evidence_snapshot_id: str) -> Path:
    # LOCKED location:
    # evidence_store/snapshots/blake3/blake3_<hex>.json
    return (
        root_evidence_dir
        / "snapshots"
        / "blake3"
        / f"{_id_to_filename(evidence_snapshot_id)}.json"
    )


def _validate_id(s: Any, field: str) -> str:
    if not (isinstance(s, str) and s.startswith("blake3:")):
        raise EvidenceSnapshotError(f"{field} must be 'blake3:<hex>'")
    return s


def _canonicalize_extractors(extractors: Iterable[dict]) -> List[dict]:
    out: List[dict] = []
    for e in extractors:
        if not isinstance(e, dict):
            raise EvidenceSnapshotError("Each extractor must be a JSON object (dict)")
        # Required fields strict
        for k in (
            "schema_version",
            "extractor_name",
            "extractor_binary_hash",
            "extractor_binary_hash_method",
            "extractor_config_hash",
        ):
            if k not in e:
                raise EvidenceSnapshotError(f"Extractor missing required field: {k}")
        if e["schema_version"] != "ExtractorProvenanceSchema:1":
            raise EvidenceSnapshotError("Unsupported extractor provenance schema_version")
        if not isinstance(e["extractor_name"], str):
            raise EvidenceSnapshotError("extractor_name must be a string")
        _validate_id(e["extractor_binary_hash"], "extractor_binary_hash")
        _validate_id(e["extractor_config_hash"], "extractor_config_hash")
        if e["extractor_binary_hash_method"] not in ("executable_bytes", "manifest_v1", "wheel_bytes"):
            raise EvidenceSnapshotError("extractor_binary_hash_method invalid")

        out.append(
            {
                "schema_version": e["schema_version"],
                "extractor_name": e["extractor_name"],
                "extractor_binary_hash": e["extractor_binary_hash"],
                "extractor_binary_hash_method": e["extractor_binary_hash_method"],
                "extractor_config_hash": e["extractor_config_hash"],
            }
        )

    out.sort(key=lambda x: x["extractor_name"])
    return out


def _canonicalize_files(files: Iterable[Tuple[str, int]]) -> List[dict]:
    out: List[dict] = []
    for file_id, byte_size in files:
        _validate_id(file_id, "file_id")
        if not (isinstance(byte_size, int) and byte_size >= 0):
            raise EvidenceSnapshotError("byte_size must be a non-negative int")
        out.append({"file_id": file_id, "byte_size": byte_size})

    out.sort(key=lambda x: x["file_id"])
    return out


def build_evidence_snapshot_manifest(
    *,
    policy_snapshot_id: str,
    extractors: Iterable[dict],
    files: Iterable[Tuple[str, int]],
) -> dict:
    """
    Build the ONLY object that participates in evidence_snapshot_id derivation.

    LOCKED manifest schema (hashed):
      {
        "schema_version": "EvidenceSnapshotManifest:1",
        "policy_snapshot_id": "blake3:<hex>",
        "extractors": [ExtractorProvenanceSchema:1...],  (sorted by extractor_name)
        "files": [{"file_id":"blake3:<hex>","byte_size":int}...] (sorted by file_id)
      }
    """
    _validate_id(policy_snapshot_id, "policy_snapshot_id")

    return {
        "schema_version": "EvidenceSnapshotManifest:1",
        "policy_snapshot_id": policy_snapshot_id,
        "extractors": _canonicalize_extractors(extractors),
        "files": _canonicalize_files(files),
    }


def compute_evidence_snapshot_id(manifest_obj: dict) -> str:
    """
    LOCKED derivation:
      evidence_snapshot_id = blake3("EvidenceSnapshot:v1\\n" + canonical_json(manifest) + "\\n")
      as "blake3:<hex>"
    """
    if not isinstance(manifest_obj, dict):
        raise EvidenceSnapshotError("manifest_obj must be a dict")
    if manifest_obj.get("schema_version") not in SUPPORTED_EVIDENCE_SNAPSHOT_MANIFEST_SCHEMA_VERSIONS:
        raise EvidenceSnapshotError("Unsupported EvidenceSnapshotManifest schema_version")

    payload = b"EvidenceSnapshot:v1\n" + canonical_json_bytes(manifest_obj) + b"\n"

    # local import to avoid circular deps
    import blake3 as _blake3

    return "blake3:" + _blake3.blake3(payload).hexdigest()


def persist_evidence_snapshot(
    *,
    root_evidence_dir: Path,
    schema_version: str,
    policy_snapshot_id: str,
    extractors: Iterable[dict],
    files: Iterable[Tuple[str, int]],
) -> EvidenceSnapshotRecord:
    """
    Subsystem 1 snapshot persistence (immutable, idempotent).

    - created_utc is write-once and NOT part of ID derivation
    - evidence_snapshot_id derived ONLY from the manifest object
    - stop_state is RESOLVED for persisted snapshots in Subsystem 1
    """
    if schema_version not in SUPPORTED_EVIDENCE_SNAPSHOT_SCHEMA_VERSIONS:
        raise EvidenceSnapshotError(f"Unsupported EvidenceSnapshot schema_version: {schema_version}")

    manifest = build_evidence_snapshot_manifest(
        policy_snapshot_id=policy_snapshot_id,
        extractors=extractors,
        files=files,
    )
    evidence_snapshot_id = compute_evidence_snapshot_id(manifest)

    out_path = evidence_snapshot_path(root_evidence_dir, evidence_snapshot_id)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    lock_path = out_path.with_suffix(out_path.suffix + ".lock")
    with file_lock(lock_path):
        if out_path.exists():
            existing_bytes = out_path.read_bytes()
            try:
                existing_obj = json.loads(existing_bytes.decode("utf-8"))
            except Exception as e:
                raise EvidenceSnapshotError("Existing EvidenceSnapshot is not valid UTF-8 JSON") from e

            # Required fields strict
            for k in (
                "schema_version",
                "evidence_snapshot_id",
                "policy_snapshot_id",
                "created_utc",
                "extractors",
                "files",
                "stop_state",
            ):
                if k not in existing_obj:
                    raise EvidenceSnapshotError(f"Existing EvidenceSnapshot missing required field: {k}")

            if existing_obj["schema_version"] != schema_version:
                raise EvidenceSnapshotError("EvidenceSnapshot schema_version mismatch for existing id")

            if existing_obj["evidence_snapshot_id"] != evidence_snapshot_id:
                raise EvidenceSnapshotError("EvidenceSnapshot id mismatch inside existing file")

            if existing_obj["stop_state"] not in ALLOWED_STOP_STATES_SUBSYSTEM1:
                raise EvidenceSnapshotError("EvidenceSnapshot stop_state invalid for Subsystem 1")

            # Rebuild manifest from existing content and verify ID (tamper detection)
            rebuilt_manifest = build_evidence_snapshot_manifest(
                policy_snapshot_id=existing_obj["policy_snapshot_id"],
                extractors=existing_obj["extractors"],
                files=((f["file_id"], f["byte_size"]) for f in existing_obj["files"]),
            )
            derived = compute_evidence_snapshot_id(rebuilt_manifest)
            if derived != evidence_snapshot_id:
                raise EvidenceSnapshotError("Existing EvidenceSnapshot content does not match its ID")

            # Enforce canonical on-disk bytes (immutability + format lock)
            canonical_existing_bytes = (
                canonical_json_bytes(
                    {
                        "schema_version": existing_obj["schema_version"],
                        "evidence_snapshot_id": existing_obj["evidence_snapshot_id"],
                        "policy_snapshot_id": existing_obj["policy_snapshot_id"],
                        "created_utc": existing_obj["created_utc"],
                        "extractors": rebuilt_manifest["extractors"],
                        "files": rebuilt_manifest["files"],
                        "stop_state": existing_obj["stop_state"],
                    }
                )
                + b"\n"
            )

            if existing_bytes != canonical_existing_bytes:
                raise EvidenceSnapshotError(
                    "EvidenceSnapshot immutability/format violation: existing bytes are not canonical"
                )

            return EvidenceSnapshotRecord(
                schema_version=existing_obj["schema_version"],
                evidence_snapshot_id=existing_obj["evidence_snapshot_id"],
                policy_snapshot_id=existing_obj["policy_snapshot_id"],
                created_utc=existing_obj["created_utc"],
                extractors=rebuilt_manifest["extractors"],
                files=rebuilt_manifest["files"],
                stop_state=existing_obj["stop_state"],
            )

        # First write
        created_utc = _utc_now_iso_no_subseconds()
        record_obj = {
            "schema_version": schema_version,
            "evidence_snapshot_id": evidence_snapshot_id,
            "policy_snapshot_id": manifest["policy_snapshot_id"],
            "created_utc": created_utc,
            "extractors": manifest["extractors"],
            "files": manifest["files"],
            "stop_state": "RESOLVED",
        }
        record_bytes = canonical_json_bytes(record_obj) + b"\n"
        atomic_write_bytes(out_path, record_bytes)

        return EvidenceSnapshotRecord(
            schema_version=schema_version,
            evidence_snapshot_id=evidence_snapshot_id,
            policy_snapshot_id=manifest["policy_snapshot_id"],
            created_utc=created_utc,
            extractors=manifest["extractors"],
            files=manifest["files"],
            stop_state="RESOLVED",
        )
```

## Source lines 7145–7226 (python)

```python
from pathlib import Path
import tempfile

from aletheia_forensis.provenance.extractor_config import ExtractorConfig
from aletheia_forensis.provenance.extractor_provenance import ExtractorProvenance
from aletheia_forensis.evidence.snapshot import (
    compute_evidence_snapshot_id,
    build_evidence_snapshot_manifest,
    persist_evidence_snapshot,
)


def _fake_blake3(n: str) -> str:
    return "blake3:" + (n * 64)[:64]


def test_evidence_snapshot_id_order_invariant():
    cfg = ExtractorConfig(schema_version="ExtractorConfigSchema:1", settings={})
    e1 = ExtractorProvenance.from_parts(
        extractor_name="ffprobe",
        extractor_binary_hash=_fake_blake3("0"),
        extractor_binary_hash_method="executable_bytes",
        extractor_config=cfg,
    ).to_json_obj()
    e2 = ExtractorProvenance.from_parts(
        extractor_name="mediainfo",
        extractor_binary_hash=_fake_blake3("1"),
        extractor_binary_hash_method="executable_bytes",
        extractor_config=cfg,
    ).to_json_obj()

    files_a = [(_fake_blake3("a"), 10), (_fake_blake3("b"), 20)]
    files_b = list(reversed(files_a))

    m1 = build_evidence_snapshot_manifest(
        policy_snapshot_id=_fake_blake3("p"),
        extractors=[e2, e1],  # reversed on purpose
        files=files_a,
    )
    m2 = build_evidence_snapshot_manifest(
        policy_snapshot_id=_fake_blake3("p"),
        extractors=[e1, e2],
        files=files_b,  # reversed on purpose
    )

    assert compute_evidence_snapshot_id(m1) == compute_evidence_snapshot_id(m2)


def test_evidence_snapshot_persistence_idempotent():
    cfg = ExtractorConfig(schema_version="ExtractorConfigSchema:1", settings={})
    e = ExtractorProvenance.from_parts(
        extractor_name="ffprobe",
        extractor_binary_hash=_fake_blake3("0"),
        extractor_binary_hash_method="executable_bytes",
        extractor_config=cfg,
    ).to_json_obj()

    with tempfile.TemporaryDirectory() as td:
        root_evidence = Path(td) / "evidence_store"
        (root_evidence / "snapshots" / "blake3").mkdir(parents=True, exist_ok=True)

        files = [(_fake_blake3("a"), 10)]
        r1 = persist_evidence_snapshot(
            root_evidence_dir=root_evidence,
            schema_version="EvidenceSnapshotSchema:1",
            policy_snapshot_id=_fake_blake3("p"),
            extractors=[e],
            files=files,
        )
        r2 = persist_evidence_snapshot(
            root_evidence_dir=root_evidence,
            schema_version="EvidenceSnapshotSchema:1",
            policy_snapshot_id=_fake_blake3("p"),
            extractors=[e],
            files=files,
        )

        assert r2.evidence_snapshot_id == r1.evidence_snapshot_id
        assert r2.created_utc == r1.created_utc
        assert r2.stop_state == "RESOLVED"
```

## Source lines 7234–7236 (bash)

```bash
PYTHONPATH=src pytest -q
```

## Source lines 7257–7260 (bash)

```bash
mkdir -p src/aletheia_forensis/evidence
touch src/aletheia_forensis/evidence/__init__.py
```

## Source lines 7264–7266 (bash)

```bash
ls -la src/aletheia_forensis/evidence
```

## Source lines 7289–7291 (bash)

```bash
touch src/aletheia_forensis/evidence/snapshot.py
```

## Source lines 7295–7297 (bash)

```bash
ls -la src/aletheia_forensis/evidence
```

## Source lines 7320–7455 (python)

```python
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Iterable, List, Tuple

from aletheia_forensis.util.canonical_json import canonical_json_bytes


class EvidenceSnapshotError(RuntimeError):
    pass


@dataclass(frozen=True)
class EvidenceSnapshotManifest:
    """
    This object is the ONLY thing that participates in evidence_snapshot_id derivation.
    (No timestamps, no file paths, no descriptive data.)
    """
    policy_snapshot_id: str
    extractors: List[dict]
    files: List[dict]

    def to_json_obj(self) -> dict:
        return {
            "schema_version": "EvidenceSnapshotManifest:1",
            "policy_snapshot_id": self.policy_snapshot_id,
            "extractors": self.extractors,
            "files": self.files,
        }


def _validate_id(s: Any, field: str) -> str:
    if not (isinstance(s, str) and s.startswith("blake3:")):
        raise EvidenceSnapshotError(f"{field} must be 'blake3:<hex>'")
    return s


def canonicalize_extractors(extractors: Iterable[dict]) -> List[dict]:
    out: List[dict] = []
    for e in extractors:
        if not isinstance(e, dict):
            raise EvidenceSnapshotError("Each extractor must be a JSON object (dict)")

        for k in (
            "schema_version",
            "extractor_name",
            "extractor_binary_hash",
            "extractor_binary_hash_method",
            "extractor_config_hash",
        ):
            if k not in e:
                raise EvidenceSnapshotError(f"Extractor missing required field: {k}")

        if e["schema_version"] != "ExtractorProvenanceSchema:1":
            raise EvidenceSnapshotError("Unsupported extractor provenance schema_version")

        if not isinstance(e["extractor_name"], str):
            raise EvidenceSnapshotError("extractor_name must be a string")

        _validate_id(e["extractor_binary_hash"], "extractor_binary_hash")
        _validate_id(e["extractor_config_hash"], "extractor_config_hash")

        method = e["extractor_binary_hash_method"]
        if method not in ("executable_bytes", "manifest_v1", "wheel_bytes"):
            raise EvidenceSnapshotError("extractor_binary_hash_method invalid")

        # Keep only canonical fields; no extras.
        out.append(
            {
                "schema_version": e["schema_version"],
                "extractor_name": e["extractor_name"],
                "extractor_binary_hash": e["extractor_binary_hash"],
                "extractor_binary_hash_method": method,
                "extractor_config_hash": e["extractor_config_hash"],
            }
        )

    out.sort(key=lambda x: x["extractor_name"])
    return out


def canonicalize_files(files: Iterable[Tuple[str, int]]) -> List[dict]:
    out: List[dict] = []
    for file_id, byte_size in files:
        _validate_id(file_id, "file_id")
        if not (isinstance(byte_size, int) and byte_size >= 0):
            raise EvidenceSnapshotError("byte_size must be a non-negative int")
        out.append({"file_id": file_id, "byte_size": byte_size})

    out.sort(key=lambda x: x["file_id"])
    return out


def build_evidence_snapshot_manifest(
    *,
    policy_snapshot_id: str,
    extractors: Iterable[dict],
    files: Iterable[Tuple[str, int]],
) -> dict:
    """
    LOCKED manifest schema (hashed):
      {
        "schema_version": "EvidenceSnapshotManifest:1",
        "policy_snapshot_id": "blake3:<hex>",
        "extractors": [ExtractorProvenanceSchema:1...],  (sorted by extractor_name)
        "files": [{"file_id":"blake3:<hex>","byte_size":int}...] (sorted by file_id)
      }
    """
    _validate_id(policy_snapshot_id, "policy_snapshot_id")

    manifest = EvidenceSnapshotManifest(
        policy_snapshot_id=policy_snapshot_id,
        extractors=canonicalize_extractors(extractors),
        files=canonicalize_files(files),
    )
    return manifest.to_json_obj()


def compute_evidence_snapshot_id(manifest_obj: dict) -> str:
    """
    LOCKED derivation:
      evidence_snapshot_id = blake3("EvidenceSnapshot:v1\\n" + canonical_json(manifest) + "\\n")
      as "blake3:<hex>"
    """
    if not isinstance(manifest_obj, dict):
        raise EvidenceSnapshotError("manifest_obj must be a dict")

    if manifest_obj.get("schema_version") != "EvidenceSnapshotManifest:1":
        raise EvidenceSnapshotError("Unsupported EvidenceSnapshotManifest schema_version")

    payload = b"EvidenceSnapshot:v1\n" + canonical_json_bytes(manifest_obj) + b"\n"

    import blake3 as _blake3
    return "blake3:" + _blake3.blake3(payload).hexdigest()
```

## Source lines 7460–7462 (bash)

```bash
PYTHONPATH=src python -c "from aletheia_forensis.evidence.snapshot import build_evidence_snapshot_manifest, compute_evidence_snapshot_id; print('OK')"
```

## Source lines 7481–7534 (bash)

```bash
cat > src/aletheia_forensis/tests/test_evidence_snapshot_min.py <<'EOF'
import blake3

from aletheia_forensis.evidence.snapshot import (
    build_evidence_snapshot_manifest,
    compute_evidence_snapshot_id,
)
from aletheia_forensis.util.canonical_json import canonical_json_bytes


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def test_evidence_snapshot_id_protocol_and_order_invariance():
    e1 = {
        "schema_version": "ExtractorProvenanceSchema:1",
        "extractor_name": "ffprobe",
        "extractor_binary_hash": _fake_id("0"),
        "extractor_binary_hash_method": "executable_bytes",
        "extractor_config_hash": _fake_id("c"),
    }
    e2 = {
        "schema_version": "ExtractorProvenanceSchema:1",
        "extractor_name": "mediainfo",
        "extractor_binary_hash": _fake_id("1"),
        "extractor_binary_hash_method": "executable_bytes",
        "extractor_config_hash": _fake_id("c"),
    }

    files_a = [(_fake_id("a"), 10), (_fake_id("b"), 20)]
    files_b = list(reversed(files_a))

    m1 = build_evidence_snapshot_manifest(
        policy_snapshot_id=_fake_id("p"),
        extractors=[e2, e1],  # reversed on purpose
        files=files_a,
    )
    m2 = build_evidence_snapshot_manifest(
        policy_snapshot_id=_fake_id("p"),
        extractors=[e1, e2],
        files=files_b,  # reversed on purpose
    )

    assert compute_evidence_snapshot_id(m1) == compute_evidence_snapshot_id(m2)

    # Protocol check (domain separator + canonical bytes + newline)
    cj = canonical_json_bytes(m1)
    payload = b"EvidenceSnapshot:v1\n" + cj + b"\n"
    expected = "blake3:" + blake3.blake3(payload).hexdigest()
    assert compute_evidence_snapshot_id(m1) == expected
EOF
```

## Source lines 7538–7540 (bash)

```bash
PYTHONPATH=src pytest -q src/aletheia_forensis/tests/test_evidence_snapshot_min.py
```

## Source lines 7613–7615 (bash)

```bash
.venv/bin/pytest -q src/aletheia_forensis/tests/test_evidence_snapshot_min.py
```

## Source lines 7618–7621 (bash)

```bash
source .venv/bin/activate
pytest -q src/aletheia_forensis/tests/test_evidence_snapshot_min.py
```

## Source lines 7640–7642 (untyped)

```
src/aletheia_forensis/evidence/snapshot.py
```

## Source lines 7656–7757 (python)

```python
from pathlib import Path
import json
from datetime import datetime, timezone

from aletheia_forensis.storage.atomic import atomic_write_bytes
from aletheia_forensis.storage.locks import file_lock


def _utc_now_iso_no_subseconds() -> str:
    return (
        datetime.now(timezone.utc)
        .replace(microsecond=0)
        .isoformat()
        .replace("+00:00", "Z")
    )


def _id_to_filename(snapshot_id: str) -> str:
    return snapshot_id.replace(":", "_")


def evidence_snapshot_path(root_evidence_dir: Path, evidence_snapshot_id: str) -> Path:
    return (
        root_evidence_dir
        / "snapshots"
        / "blake3"
        / f"{_id_to_filename(evidence_snapshot_id)}.json"
    )


def persist_evidence_snapshot(
    *,
    root_evidence_dir: Path,
    policy_snapshot_id: str,
    extractors: Iterable[dict],
    files: Iterable[Tuple[str, int]],
) -> dict:
    """
    Subsystem 1 persistence rules:
    - evidence_snapshot_id derived ONLY from manifest
    - created_utc write-once
    - immutable + idempotent
    - stop_state is always RESOLVED here
    """
    manifest = build_evidence_snapshot_manifest(
        policy_snapshot_id=policy_snapshot_id,
        extractors=extractors,
        files=files,
    )
    evidence_snapshot_id = compute_evidence_snapshot_id(manifest)

    out_path = evidence_snapshot_path(root_evidence_dir, evidence_snapshot_id)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    lock_path = out_path.with_suffix(out_path.suffix + ".lock")
    with file_lock(lock_path):
        if out_path.exists():
            existing_bytes = out_path.read_bytes()
            try:
                existing = json.loads(existing_bytes.decode("utf-8"))
            except Exception as e:
                raise EvidenceSnapshotError("Existing snapshot is not valid JSON") from e

            rebuilt = build_evidence_snapshot_manifest(
                policy_snapshot_id=existing["policy_snapshot_id"],
                extractors=existing["extractors"],
                files=((f["file_id"], f["byte_size"]) for f in existing["files"]),
            )
            if compute_evidence_snapshot_id(rebuilt) != evidence_snapshot_id:
                raise EvidenceSnapshotError("Existing snapshot content does not match ID")

            canonical = canonical_json_bytes(
                {
                    "schema_version": "EvidenceSnapshotSchema:1",
                    "evidence_snapshot_id": evidence_snapshot_id,
                    "policy_snapshot_id": existing["policy_snapshot_id"],
                    "created_utc": existing["created_utc"],
                    "extractors": rebuilt["extractors"],
                    "files": rebuilt["files"],
                    "stop_state": "RESOLVED",
                }
            ) + b"\n"

            if existing_bytes != canonical:
                raise EvidenceSnapshotError("EvidenceSnapshot immutability violation")

            return existing

        created_utc = _utc_now_iso_no_subseconds()
        record = {
            "schema_version": "EvidenceSnapshotSchema:1",
            "evidence_snapshot_id": evidence_snapshot_id,
            "policy_snapshot_id": manifest["policy_snapshot_id"],
            "created_utc": created_utc,
            "extractors": manifest["extractors"],
            "files": manifest["files"],
            "stop_state": "RESOLVED",
        }
        atomic_write_bytes(out_path, canonical_json_bytes(record) + b"\n")
        return record
```

## Source lines 7765–7767 (bash)

```bash
PYTHONPATH=src python -c "from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot; print('OK')"
```

## Source lines 7795–7797 (bash)

```bash
sed -n '1,200p' src/aletheia_forensis/storage/atomic.py
```

## Source lines 7841–7843 (untyped)

```
src/aletheia_forensis/storage/atomic.py
```

## Source lines 7847–7866 (python)

```python
def atomic_write_bytes(path: Path, data: bytes) -> None:
    """
    Byte-exact atomic write.
    Used for canonical JSON artifacts that must not undergo re-encoding.
    """
    path.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.NamedTemporaryFile(
        mode="wb",
        dir=str(path.parent),
        delete=False,
    ) as tmp:
        tmp.write(data)
        tmp.flush()
        os.fsync(tmp.fileno())
        tmp_path = Path(tmp.name)

    os.replace(tmp_path, path)
```

## Source lines 7876–7878 (bash)

```bash
PYTHONPATH=src python -c "from aletheia_forensis.storage.atomic import atomic_write_bytes; print('OK')"
```

## Source lines 7896–7898 (bash)

```bash
PYTHONPATH=src python -c "from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot; print('OK')"
```

## Source lines 7922–7924 (bash)

```bash
sed -n '1,200p' src/aletheia_forensis/storage/locks.py
```

## Source lines 7980–7982 (untyped)

```
src/aletheia_forensis/storage/locks.py
```

## Source lines 7986–7993 (python)

```python
def file_lock(lock_path: Path) -> FileLock:
    """
    Convenience wrapper matching the engine's expected API:
      with file_lock(path): ...
    """
    return FileLock(lock_path)
```

## Source lines 8001–8003 (bash)

```bash
PYTHONPATH=src python -c "from aletheia_forensis.storage.locks import file_lock; print('OK')"
```

## Source lines 8021–8023 (bash)

```bash
PYTHONPATH=src python -c "from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot; print('OK')"
```

## Source lines 8041–8084 (bash)

```bash
cat > src/aletheia_forensis/tests/test_evidence_snapshot_persist_min.py <<'EOF'
from pathlib import Path
import tempfile

from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def test_persist_evidence_snapshot_idempotent_and_write_once():
    extractor = {
        "schema_version": "ExtractorProvenanceSchema:1",
        "extractor_name": "ffprobe",
        "extractor_binary_hash": _fake_id("0"),
        "extractor_binary_hash_method": "executable_bytes",
        "extractor_config_hash": _fake_id("c"),
    }

    files = [(_fake_id("a"), 10)]

    with tempfile.TemporaryDirectory() as td:
        root = Path(td) / "evidence_store"

        r1 = persist_evidence_snapshot(
            root_evidence_dir=root,
            policy_snapshot_id=_fake_id("p"),
            extractors=[extractor],
            files=files,
        )
        r2 = persist_evidence_snapshot(
            root_evidence_dir=root,
            policy_snapshot_id=_fake_id("p"),
            extractors=[extractor],
            files=files,
        )

        assert r2["evidence_snapshot_id"] == r1["evidence_snapshot_id"]
        assert r2["created_utc"] == r1["created_utc"]
        assert r2["stop_state"] == "RESOLVED"
EOF
```

## Source lines 8088–8090 (bash)

```bash
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/tests/test_evidence_snapshot_persist_min.py
```

## Source lines 8232–8390 (text)

```text
# 1c. Evidence & Fingerprinting Engine

## 🔒 AUTHORITATIVE CONTEXT (CARRY-FORWARD)

This chat is a clean continuation of Subsystem 1: Evidence & Fingerprinting Engine.

All governance addenda below are LOCKED and must be treated as authoritative.
Nothing in this chat may weaken, reinterpret, or bypass them.

---

## 🔒 PROJECT CHARTER (AUTHORITATIVE – DO NOT MODIFY)

Aletheia Forensis defines and enforces truth, quality, and correctness for a
personal movie library.

The system analyzes, explains, and proposes — it never silently acts.

Primary objectives (priority order):
- Establish truth
- Enforce correctness
- Assess quality
- Protect data
- Produce trusted outputs

Core principles:
- Determinism
- Evidence over assumption
- Safety by design
- Human authority
- Silence/refusal is preferable to being wrong

---

## 🔒 LOCKED GOVERNANCE ADDENDA (GLOBAL)

### Evidence Snapshot Binding
Every persisted artifact (IdentityObject, QualityObject, DuplicateObject,
Plans, Approvals, ArchiveEntries, AdvisoryPackets when authoritative)
MUST bind to an immutable `evidence_snapshot_id` and `policy_snapshot_id`.

Artifacts MUST NOT:
- depend on current-state evidence
- reinterpret evidence at read time
- mix evidence from multiple snapshots

Missing or invalid snapshot binding → HARD FAIL.

---

### Schema Compatibility & Version Enforcement
- Required fields are STRICT → missing = hard fail
- Unknown OPTIONAL fields are ignored
- Unsupported schema_version → hard fail
- No best-effort parsing or implicit defaults

---

### Stop-State Algebra
Allowed stop-states (exclusive):
- RESOLVED
- UNKNOWN
- UNKNOWN_PENDING
- BLOCKED_HUMAN
- CONFLICT
- HALT_CONFLICT
- HALT_STRUCTURAL

Every decision/output MUST declare exactly one.
No aliases or informal variants allowed.

---

### Determinism Envelope & Reproducibility
Artifacts are deterministic ONLY if all are identical:
- file bytes / file_hash
- extractor binary_hash + config_hash
- schema versions
- policy_snapshot_id
- evidence_snapshot_id
- model_hash (if used)
- advisory_retrieval_set_id (if used)

Any change → NEW evaluation → NEW artifact IDs.

---

### Advisory Non-Authority
Advisory data (RAG, heuristics, ML, external sources) is ALWAYS non-authoritative.
Removing advisory functionality MUST NOT change system behavior.

---

### Authoritative vs Descriptive Data
Authoritative:
- EvidenceObjects, EvidenceSnapshots
- Derived objects bound to evidence
- PolicySnapshots

Descriptive (non-authoritative):
- Filenames, paths
- Embedded media metadata
- Human-readable labels
- Advisory text

Descriptive data MUST NOT influence decisions or stop-states.

---

### No Raw Logs as Authority
Raw logs, console output, filenames, or transient extractor output
are derivation material ONLY and MUST NOT be cited as authority.

---

## 🔒 SUBSYSTEM 1 SCOPE (RECONFIRMED)

Subsystem 1:
- Extracts local, verifiable evidence
- Produces EvidenceObjects and EvidenceSnapshots
- Records extractor provenance and determinism envelope
- Emits explicit EvidenceGap objects on failure

Subsystem 1 DOES NOT:
- determine identity
- rank quality
- decide duplicates
- propose actions
- use online metadata

---

## IMPLEMENTATION STATUS (TRUTHFUL)

### Completed in 1b
- canonical JSON + canonical_json_bytes hardened
- deterministic ID primitives (file_id==file_hash, policy_snapshot_id, extractor hashes)
- PolicySnapshot persistence (immutable, idempotent)
- ExtractorConfig + ExtractorProvenance (schemas + allowlist)
- EvidenceSnapshot manifest + deterministic ID + persistence (immutable, idempotent)
- storage wrappers added: atomic_write_bytes(), file_lock()
- pytest.ini present; tests passing for EvidenceSnapshot

### Not yet implemented (remaining Subsystem 1 work)
- EvidenceObject (header-only) creation + deterministic persistence
- EvidenceGap artifact creation + persistence (HALT_STRUCTURAL)
- Subsystem 1 smoke test runner (end-to-end, no probes)

---

## CURRENT GOAL FOR THIS CHAT (1c)

Proceed one step at a time:

1) Implement EvidenceObject (header-only, deterministic, immutable persistence)
2) Implement EvidenceGap (HALT_STRUCTURAL, immutable persistence)
3) Implement Subsystem 1 smoke test (PolicySnapshot -> EvidenceSnapshot -> EvidenceObject, rerun idempotency)
```
