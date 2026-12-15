# Raw JSON Fenced Payload Recovery — 1b

Source: `TrueTrace/1b. Evidence & Fingerprinting Engine_69793642-8adc-8326-82e6-56d4e22431c8.raw.json`
Conversation ID: `69793642-8adc-8326-82e6-56d4e22431c8`

Extracted from visible user/assistant/tool message text parts in raw JSON mapping. Internal thoughts/reasoning message types were excluded. Source export is unchanged. Credential-like patterns were redacted in this derivative; redaction counts are recorded per payload. A redaction match is a review lead, not proof that a real credential was present.

- Fenced payloads extracted: 217
- Credential-pattern redactions: 0
- Each payload retains message ID, role, channel, source order, language label and nearby path hints.
- Payloads are not silently promoted to canonical implementation files. Explicit file-path matches are candidates requiring completeness/version review.

## Payload 1

- Message: `04258b9c-17b7-4db2-86b7-9fb569452f6a` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
extractor_config_hash
  = blake3("ExtractorConfig:v1\n" + canonical_json(config_obj) + "\n")
  = "blake3:<hex>"

```

## Payload 2

- Message: `04258b9c-17b7-4db2-86b7-9fb569452f6a` (assistant, channel: final)
- Fence language: `json`
- Nearby path hints: none
- Redactions: 0

```json
{
  "schema_version": "ExtractorProvenanceSchema:1",
  "extractor_name": "string",
  "extractor_binary_hash": "blake3:<hex>",
  "extractor_binary_hash_method": "executable_bytes|manifest_v1|wheel_bytes",
  "extractor_config_hash": "blake3:<hex>"
}

```

## Payload 3

- Message: `04258b9c-17b7-4db2-86b7-9fb569452f6a` (assistant, channel: final)
- Fence language: `json`
- Nearby path hints: none
- Redactions: 0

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

## Payload 4

- Message: `04258b9c-17b7-4db2-86b7-9fb569452f6a` (assistant, channel: final)
- Fence language: `json`
- Nearby path hints: none
- Redactions: 0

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

## Payload 5

- Message: `04258b9c-17b7-4db2-86b7-9fb569452f6a` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
evidence_snapshot_id
  = blake3("EvidenceSnapshot:v1\n" + canonical_json(snapshot_manifest) + "\n")
  = "blake3:<hex>"

```

## Payload 6

- Message: `06f4ee08-8d89-49aa-9970-baa01d648c75` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: `storage/atomic.py`
- Redactions: 0

```bash
sed -n '1,200p' src/aletheia_forensis/storage/atomic.py

```

## Payload 7

- Message: `07fe8f76-4f75-40be-a7f1-48c65b0fece6` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: `util/canonical_json.py`, `ids/primitives.py`, `policy/snapshot_store.py`, `provenance/extractor_config.py`, `provenance/extractor_provenance.py`, `storage/atomic.py`, `storage/locks.py`, `schema/validate.py`, `dev_smoke.py`
- Redactions: 0

```text
src/aletheia_forensis/tests/test_exstractor_config

```

## Payload 8

- Message: `07fe8f76-4f75-40be-a7f1-48c65b0fece6` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: `actor_config.py`, `provenance/extractor_provenance.py`, `storage/atomic.py`, `storage/locks.py`, `schema/validate.py`, `dev_smoke.py`
- Redactions: 0

```bash
rm -f src/aletheia_forensis/tests/test_exstractor_config

```

## Payload 9

- Message: `07fe8f76-4f75-40be-a7f1-48c65b0fece6` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: `test_extractor_config.py`
- Redactions: 0

```bash
mkdir -p evidence_store/snapshots/blake3
mkdir -p evidence_store/gaps/blake3

```

## Payload 10

- Message: `07fe8f76-4f75-40be-a7f1-48c65b0fece6` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: `extractor_config.py`
- Redactions: 0

```text
src/aletheia_forensis/__pycache__/dev_smoke_test*.pyc

```

## Payload 11

- Message: `07fe8f76-4f75-40be-a7f1-48c65b0fece6` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
find src -name "__pycache__" -type d -exec rm -rf {} +

```

## Payload 12

- Message: `179e7d58-850c-4fce-919d-077c8352802c` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: `dev_smoke_test.py`, `_test.py`
- Redactions: 0

```text
src/aletheia_forensis/dev_smoke_test.py

```

## Payload 13

- Message: `179e7d58-850c-4fce-919d-077c8352802c` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: `dev_smoke_test.py`, `_test.py`, `src/aletheia_forensis/dev_smoke_test.py`
- Redactions: 0

```bash
mv src/aletheia_forensis/dev_smoke_test.py src/aletheia_forensis/dev_smoke.py

```

## Payload 14

- Message: `179e7d58-850c-4fce-919d-077c8352802c` (assistant, channel: final)
- Fence language: `python`
- Nearby path hints: `policy/snapshot_store.py`, `snapshot_store.py`, `src/aletheia_forensis/policy/snapshot_store.py`
- Redactions: 0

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

## Payload 15

- Message: `179e7d58-850c-4fce-919d-077c8352802c` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
pytest -q

```

## Payload 16

- Message: `179e7d58-850c-4fce-919d-077c8352802c` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
python -c "from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot; print(persist_policy_snapshot)"

```

## Payload 17

- Message: `1e6d54e7-55d1-4de5-a093-1085d2480ade` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
tree -a -L 6 /home/deck/ai-computer-diagnostician/aletheia-forensis

```

## Payload 18

- Message: `1e6d54e7-55d1-4de5-a093-1085d2480ade` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
tree -a -L 4 /home/deck/ai-computer-diagnostician/aletheia-forensis
tree -a -L 6 /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis

```

## Payload 19

- Message: `27197b76-74a4-4b16-a345-8ed39508ecbc` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: `src/aletheia_forensis/__init__.py`
- Redactions: 0

```bash
grep -R --line-number "aletheia_forensis\.utils" /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis || true

```

## Payload 20

- Message: `27197b76-74a4-4b16-a345-8ed39508ecbc` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: `src/aletheia_forensis/__init__.py`
- Redactions: 0

```bash
ls -la /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/util

```

## Payload 21

- Message: `27197b76-74a4-4b16-a345-8ed39508ecbc` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: `canonical_json.py`
- Redactions: 0

```bash
mkdir -p /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/provenance
touch /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/provenance/__init__.py

```

## Payload 22

- Message: `2b69a485-996b-4041-9d9b-806f3683d1a4` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
ls -la /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis

```

## Payload 23

- Message: `2b69a485-996b-4041-9d9b-806f3683d1a4` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
mv /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/utils \
   /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/util

```

## Payload 24

- Message: `2b69a485-996b-4041-9d9b-806f3683d1a4` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: `__init__.py`
- Redactions: 0

```bash
touch /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/util/__init__.py

```

## Payload 25

- Message: `2b69a485-996b-4041-9d9b-806f3683d1a4` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: `__init__.py`, `home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/util/__init__.py`
- Redactions: 0

```bash
grep -R --line-number "aletheia_forensis\.utils" \
  /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis || true

```

## Payload 26

- Message: `2b69a485-996b-4041-9d9b-806f3683d1a4` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: `home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/util/__init__.py`
- Redactions: 0

```bash
pytest -q

```

## Payload 27

- Message: `2b69a485-996b-4041-9d9b-806f3683d1a4` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: `home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/util/__init__.py`
- Redactions: 0

```text
src/aletheia_forensis/storage/{atomic.py,locks.py}

```

## Payload 28

- Message: `2b69a485-996b-4041-9d9b-806f3683d1a4` (assistant, channel: final)
- Fence language: `python`
- Nearby path hints: `atomic.py`, `locks.py`, `snapshot_store.py`
- Redactions: 0

```python
from aletheia_forensis.storage.atomic import atomic_write_bytes
from aletheia_forensis.storage.locks import file_lock

```

## Payload 29

- Message: `2b8e9c21-ae7c-4191-9088-cb4442094bb3` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: `canonical_json.py`
- Redactions: 0

```text
src/aletheia_forensis/util/canonical_json.py

```

## Payload 30

- Message: `2b8e9c21-ae7c-4191-9088-cb4442094bb3` (assistant, channel: final)
- Fence language: `python`
- Nearby path hints: `canonical_json.py`, `src/aletheia_forensis/util/canonical_json.py`
- Redactions: 0

```python
def canonical_json_bytes(data: Any) -> bytes:
    return canonical_json(data).encode("utf-8")

```

## Payload 31

- Message: `2b8e9c21-ae7c-4191-9088-cb4442094bb3` (assistant, channel: final)
- Fence language: `python`
- Nearby path hints: `canonical_json.py`, `src/aletheia_forensis/util/canonical_json.py`
- Redactions: 0

```python
payload = (
    b"SomeDomain:v1\n"
    + canonical_json_bytes(obj)
    + b"\n"
)
hash_id = blake3_id(payload)

```

## Payload 32

- Message: `2f4c4629-37d0-40ae-8645-8097d60c193f` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
.venv/bin/pytest -q src/aletheia_forensis/tests/test_evidence_snapshot_min.py

```

## Payload 33

- Message: `2f4c4629-37d0-40ae-8645-8097d60c193f` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: `src/aletheia_forensis/tests/test_evidence_snapshot_min.py`
- Redactions: 0

```bash
source .venv/bin/activate
pytest -q src/aletheia_forensis/tests/test_evidence_snapshot_min.py

```

## Payload 34

- Message: `302b34b4-18eb-4ea3-be0e-bc28a287509b` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: `src/aletheia_forensis/util/canonical_json.py`, `ids/primitives.py`
- Redactions: 0

```text
src/aletheia_forensis/ids/primitives.py

```

## Payload 35

- Message: `302b34b4-18eb-4ea3-be0e-bc28a287509b` (assistant, channel: final)
- Fence language: `python`
- Nearby path hints: `src/aletheia_forensis/util/canonical_json.py`, `ids/primitives.py`, `src/aletheia_forensis/ids/primitives.py`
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

## Payload 36

- Message: `302b34b4-18eb-4ea3-be0e-bc28a287509b` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
tests/test_ids_primitives.py

```

## Payload 37

- Message: `302b34b4-18eb-4ea3-be0e-bc28a287509b` (assistant, channel: final)
- Fence language: `python`
- Nearby path hints: `tests/test_ids_primitives.py`
- Redactions: 0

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

## Payload 38

- Message: `35c95baa-9f6c-4844-85fe-8184c177f180` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/storage/atomic.py

```

## Payload 39

- Message: `35c95baa-9f6c-4844-85fe-8184c177f180` (assistant, channel: final)
- Fence language: `python`
- Nearby path hints: `src/aletheia_forensis/storage/atomic.py`
- Redactions: 0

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

## Payload 40

- Message: `35c95baa-9f6c-4844-85fe-8184c177f180` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src python -c "from aletheia_forensis.storage.atomic import atomic_write_bytes; print('OK')"

```

## Payload 41

- Message: `38757ad7-9f64-4044-bc66-d40739bdc303` (assistant, channel: final)
- Fence language: `python`
- Nearby path hints: none
- Redactions: 0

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

## Payload 42

- Message: `3bfd219d-8e88-4708-beca-f0b0a6d8e842` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/policy/snapshot_store.py

```

## Payload 43

- Message: `3bfd219d-8e88-4708-beca-f0b0a6d8e842` (assistant, channel: final)
- Fence language: `python`
- Nearby path hints: none
- Redactions: 0

```python
created_utc = now()
write(snapshot_with_created_utc)
# second run → created_utc differs → hard fail ❌

```

## Payload 44

- Message: `3bfd219d-8e88-4708-beca-f0b0a6d8e842` (assistant, channel: final)
- Fence language: `python`
- Nearby path hints: none
- Redactions: 0

```python
def persist_policy_snapshot(...)

```

## Payload 45

- Message: `3bfd219d-8e88-4708-beca-f0b0a6d8e842` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/policy/snapshot_store.py

```

## Payload 46

- Message: `3dc4f75d-ad62-41cb-897b-7009f97c22f5` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
EvidenceSnapshotSchema:1

```

## Payload 47

- Message: `3dc4f75d-ad62-41cb-897b-7009f97c22f5` (assistant, channel: final)
- Fence language: `json`
- Nearby path hints: none
- Redactions: 0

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

## Payload 48

- Message: `3dc4f75d-ad62-41cb-897b-7009f97c22f5` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
  "EvidenceSnapshot:v1\n" + canonical_json(snapshot_manifest) + "\n"
  
```

## Payload 49

- Message: `3dc4f75d-ad62-41cb-897b-7009f97c22f5` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
EvidenceObjectSchema:1

```

## Payload 50

- Message: `3dc4f75d-ad62-41cb-897b-7009f97c22f5` (assistant, channel: final)
- Fence language: `json`
- Nearby path hints: none
- Redactions: 0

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

## Payload 51

- Message: `3dc4f75d-ad62-41cb-897b-7009f97c22f5` (assistant, channel: final)
- Fence language: `json`
- Nearby path hints: none
- Redactions: 0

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

## Payload 52

- Message: `3dc4f75d-ad62-41cb-897b-7009f97c22f5` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
evidence_object_id
  = blake3("EvidenceObject:v1\n" + canonical_json(manifest) + "\n")

```

## Payload 53

- Message: `3dc4f75d-ad62-41cb-897b-7009f97c22f5` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
EvidenceGapSchema:1

```

## Payload 54

- Message: `3dc4f75d-ad62-41cb-897b-7009f97c22f5` (assistant, channel: final)
- Fence language: `json`
- Nearby path hints: none
- Redactions: 0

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

## Payload 55

- Message: `3dc4f75d-ad62-41cb-897b-7009f97c22f5` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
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

## Payload 56

- Message: `3f9193fc-2d1b-444f-bfcf-5a214e0c8849` (assistant, channel: final)
- Fence language: `python`
- Nearby path hints: none
- Redactions: 0

```python
def canonical_json_bytes(data: Any) -> bytes:
    return canonical_json(data).encode("utf-8")

```

## Payload 57

- Message: `3f9193fc-2d1b-444f-bfcf-5a214e0c8849` (assistant, channel: final)
- Fence language: `python`
- Nearby path hints: none
- Redactions: 0

```python
payload = b"PolicySnapshot:v1\n" + canonical_json_bytes(policy_obj) + b"\n"
policy_snapshot_id = blake3_id(payload)

```

## Payload 58

- Message: `3f9193fc-2d1b-444f-bfcf-5a214e0c8849` (assistant, channel: final)
- Fence language: `python`
- Nearby path hints: none
- Redactions: 0

```python
payload = b"ExtractorConfig:v1\n" + canonical_json_bytes(extractor_config_obj) + b"\n"
extractor_config_hash = blake3_id(payload)

```

## Payload 59

- Message: `3f9193fc-2d1b-444f-bfcf-5a214e0c8849` (assistant, channel: final)
- Fence language: `python`
- Nearby path hints: none
- Redactions: 0

```python
payload = b"ExtractorManifest:v1\n" + canonical_json_bytes(manifest_obj) + b"\n"
extractor_binary_hash = blake3_id(payload)

```

## Payload 60

- Message: `3f9193fc-2d1b-444f-bfcf-5a214e0c8849` (assistant, channel: final)
- Fence language: `python`
- Nearby path hints: none
- Redactions: 0

```python
payload = b"EvidenceSnapshot:v1\n" + canonical_json_bytes(snapshot_manifest) + b"\n"
evidence_snapshot_id = blake3_id(payload)

```

## Payload 61

- Message: `3f9193fc-2d1b-444f-bfcf-5a214e0c8849` (assistant, channel: final)
- Fence language: `python`
- Nearby path hints: none
- Redactions: 0

```python
payload = b"EvidenceObject:v1\n" + canonical_json_bytes(object_manifest) + b"\n"
evidence_object_id = blake3_id(payload)

```

## Payload 62

- Message: `3f9193fc-2d1b-444f-bfcf-5a214e0c8849` (assistant, channel: final)
- Fence language: `python`
- Nearby path hints: none
- Redactions: 0

```python
from aletheia_forensis.util.canonical_json import canonical_json_bytes

assert canonical_json_bytes({"b":2,"a":1}) == b'{"a":1,"b":2}'

```

## Payload 63

- Message: `3f9193fc-2d1b-444f-bfcf-5a214e0c8849` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/util/canonical_json.py

```

## Payload 64

- Message: `3f9193fc-2d1b-444f-bfcf-5a214e0c8849` (assistant, channel: final)
- Fence language: `python`
- Nearby path hints: `src/aletheia_forensis/util/canonical_json.py`
- Redactions: 0

```python
from aletheia_forensis.util.canonical_json import canonical_json_bytes

```

## Payload 65

- Message: `4509ce41-e235-485b-a52f-66903a0527c2` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: `src/aletheia_forensis/policy/snapshot_store.py`, `snapshot_store.py`
- Redactions: 0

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

## Payload 66

- Message: `4509ce41-e235-485b-a52f-66903a0527c2` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: `src/aletheia_forensis/tests/test_ids_primitives.py`, `snapshot_store.py`
- Redactions: 0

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

## Payload 67

- Message: `4509ce41-e235-485b-a52f-66903a0527c2` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: `x.py`
- Redactions: 0

```bash
PYTHONPATH=src python -c "from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot; print('OK')"

```

## Payload 68

- Message: `4509ce41-e235-485b-a52f-66903a0527c2` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: `x.py`
- Redactions: 0

```bash
PYTHONPATH=src pytest -q

```

## Payload 69

- Message: `4cbfacd5-8bdf-4da8-a482-8ba1558a4d09` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/evidence/snapshot.py

```

## Payload 70

- Message: `4cbfacd5-8bdf-4da8-a482-8ba1558a4d09` (assistant, channel: final)
- Fence language: `python`
- Nearby path hints: `src/aletheia_forensis/evidence/snapshot.py`
- Redactions: 0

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

## Payload 71

- Message: `4cbfacd5-8bdf-4da8-a482-8ba1558a4d09` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src python -c "from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot; print('OK')"

```

## Payload 72

- Message: `4e77dcf2-75f4-4758-9628-9c4e0c0883df` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: `provenance/extractor_config.py`
- Redactions: 0

```bash
mkdir -p /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/provenance
touch /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/provenance/__init__.py

```

## Payload 73

- Message: `4e77dcf2-75f4-4758-9628-9c4e0c0883df` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: `provenance/extractor_config.py`, `home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/provenance/__init__.py`
- Redactions: 0

```text
src/aletheia_forensis/provenance/extractor_config.py

```

## Payload 74

- Message: `4e77dcf2-75f4-4758-9628-9c4e0c0883df` (assistant, channel: final)
- Fence language: `python`
- Nearby path hints: `provenance/extractor_config.py`, `home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/provenance/__init__.py`, `src/aletheia_forensis/provenance/extractor_config.py`
- Redactions: 0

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

## Payload 75

- Message: `4e77dcf2-75f4-4758-9628-9c4e0c0883df` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/tests/test_extractor_config.py

```

## Payload 76

- Message: `4e77dcf2-75f4-4758-9628-9c4e0c0883df` (assistant, channel: final)
- Fence language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_extractor_config.py`
- Redactions: 0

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

## Payload 77

- Message: `4f957a8b-4442-407d-9fb9-4af8a027c9f1` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src pytest -q

```

## Payload 78

- Message: `4f957a8b-4442-407d-9fb9-4af8a027c9f1` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
cat > pytest.ini <<'EOF'
[pytest]
pythonpath = src
testpaths = src/aletheia_forensis/tests
addopts = -q
EOF

```

## Payload 79

- Message: `4f957a8b-4442-407d-9fb9-4af8a027c9f1` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
pytest

```

## Payload 80

- Message: `5693ebe7-cd2f-479b-9f04-10e994aa0f2b` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: `snapshot_store.py`
- Redactions: 0

```bash
sed -n '1,120p' src/aletheia_forensis/policy/snapshot_store.py

```

## Payload 81

- Message: `5693ebe7-cd2f-479b-9f04-10e994aa0f2b` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: `snapshot_store.py`, `src/aletheia_forensis/policy/snapshot_store.py`
- Redactions: 0

```bash
grep -nE '^(def|class) ' src/aletheia_forensis/policy/snapshot_store.py

```

## Payload 82

- Message: `5693ebe7-cd2f-479b-9f04-10e994aa0f2b` (assistant, channel: final)
- Fence language: `python`
- Nearby path hints: `src/aletheia_forensis/policy/snapshot_store.py`
- Redactions: 0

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

## Payload 83

- Message: `5693ebe7-cd2f-479b-9f04-10e994aa0f2b` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
cat > src/aletheia_forensis/policy/snapshot_store.py <<'EOF'
# (paste the full file above here)
EOF

```

## Payload 84

- Message: `5693ebe7-cd2f-479b-9f04-10e994aa0f2b` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: `src/aletheia_forensis/policy/snapshot_store.py`
- Redactions: 0

```bash
PYTHONPATH=src python -c "from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot; print('OK', persist_policy_snapshot)"

```

## Payload 85

- Message: `5693ebe7-cd2f-479b-9f04-10e994aa0f2b` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: `src/aletheia_forensis/policy/snapshot_store.py`
- Redactions: 0

```bash
PYTHONPATH=src pytest -q

```

## Payload 86

- Message: `56fc60d5-2242-4c36-802d-dced022c5854` (assistant, channel: final)
- Fence language: `python`
- Nearby path hints: `src/aletheia_forensis/util/canonical_json.py`
- Redactions: 0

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

## Payload 87

- Message: `56fc60d5-2242-4c36-802d-dced022c5854` (assistant, channel: final)
- Fence language: `python`
- Nearby path hints: none
- Redactions: 0

```python
from ... import canonical_json

```

## Payload 88

- Message: `56fc60d5-2242-4c36-802d-dced022c5854` (assistant, channel: final)
- Fence language: `python`
- Nearby path hints: none
- Redactions: 0

```python
from aletheia_forensis.util.canonical_json import canonical_json, canonical_json_bytes

```

## Payload 89

- Message: `56fc60d5-2242-4c36-802d-dced022c5854` (assistant, channel: final)
- Fence language: `python`
- Nearby path hints: none
- Redactions: 0

```python
assert canonical_json_bytes({"b":2,"a":1}) == b'{"a":1,"b":2}'

```

## Payload 90

- Message: `6c9a8fbd-3ee0-4a4f-8379-71edafe8d8cb` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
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

## Payload 91

- Message: `6c9a8fbd-3ee0-4a4f-8379-71edafe8d8cb` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: `primitives.py`, `snapshot_store.py`, `canonical_json.py`, `atomic.py`, `locks.py`, `validate.py`
- Redactions: 0

```text
src/aletheia_forensis/tests/
├── test_ids_primitives.py
├── test_policy_snapshot_store.py
├── test_primitives.py

```

## Payload 92

- Message: `6c9a8fbd-3ee0-4a4f-8379-71edafe8d8cb` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: `test_ids_primitives.py`, `test_policy_snapshot_store.py`, `test_primitives.py`
- Redactions: 0

```text
evidence_store/
├── artifacts/blake3
├── objects/blake3
├── quarantine/
│   ├── corrupted
│   ├── partial
│   └── unreadable

```

## Payload 93

- Message: `6c9a8fbd-3ee0-4a4f-8379-71edafe8d8cb` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: `test_primitives.py`, `test_ids_primitives.py`
- Redactions: 0

```text
src/aletheia_forensis/utils/canonical_json.py

```

## Payload 94

- Message: `6c9a8fbd-3ee0-4a4f-8379-71edafe8d8cb` (assistant, channel: final)
- Fence language: `python`
- Nearby path hints: `src/aletheia_forensis/utils/canonical_json.py`
- Redactions: 0

```python
from aletheia_forensis.util.canonical_json import canonical_json_bytes

```

## Payload 95

- Message: `6c9a8fbd-3ee0-4a4f-8379-71edafe8d8cb` (assistant, channel: final)
- Fence language: `python`
- Nearby path hints: `src/aletheia_forensis/utils/canonical_json.py`
- Redactions: 0

```python
from aletheia_forensis.utils.canonical_json import canonical_json_bytes

```

## Payload 96

- Message: `6c9a8fbd-3ee0-4a4f-8379-71edafe8d8cb` (assistant, channel: final)
- Fence language: `python`
- Nearby path hints: `ids/primitives.py`, `policy/snapshot_store.py`, `snapshot_store.py`
- Redactions: 0

```python
from aletheia_forensis.util.atomic_write import atomic_write_bytes
from aletheia_forensis.util.locks import file_lock

```

## Payload 97

- Message: `6c9a8fbd-3ee0-4a4f-8379-71edafe8d8cb` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: `ids/primitives.py`, `policy/snapshot_store.py`, `snapshot_store.py`
- Redactions: 0

```text
src/aletheia_forensis/storage/
├── atomic.py
└── locks.py

```

## Payload 98

- Message: `6c9a8fbd-3ee0-4a4f-8379-71edafe8d8cb` (assistant, channel: final)
- Fence language: `python`
- Nearby path hints: `ids/primitives.py`, `policy/snapshot_store.py`, `snapshot_store.py`, `atomic.py`, `locks.py`
- Redactions: 0

```python
from aletheia_forensis.storage.atomic import atomic_write_bytes
from aletheia_forensis.storage.locks import file_lock

```

## Payload 99

- Message: `6c9a8fbd-3ee0-4a4f-8379-71edafe8d8cb` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: `atomic.py`, `locks.py`
- Redactions: 0

```text
src/aletheia_forensis/provenance/
src/aletheia_forensis/evidence/

```

## Payload 100

- Message: `6cf28f16-7f83-4764-897a-9d92d34013b4` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
mkdir -p src/aletheia_forensis/evidence
touch src/aletheia_forensis/evidence/__init__.py

```

## Payload 101

- Message: `6cf28f16-7f83-4764-897a-9d92d34013b4` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: `src/aletheia_forensis/evidence/__init__.py`
- Redactions: 0

```bash
ls -la src/aletheia_forensis/evidence

```

## Payload 102

- Message: `6d0a0818-5d10-450d-bf78-48317102457b` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: none
- Redactions: 0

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

## Payload 103

- Message: `6d0a0818-5d10-450d-bf78-48317102457b` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src pytest -q src/aletheia_forensis/tests/test_evidence_snapshot_min.py

```

## Payload 104

- Message: `71d2ff23-612e-4236-a10a-7b02548c5ee0` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: `policy/snapshot_store.py`
- Redactions: 0

```text
src/aletheia_forensis/policy/snapshot_store.py

```

## Payload 105

- Message: `71d2ff23-612e-4236-a10a-7b02548c5ee0` (assistant, channel: final)
- Fence language: `python`
- Nearby path hints: `policy/snapshot_store.py`, `src/aletheia_forensis/policy/snapshot_store.py`
- Redactions: 0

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

## Payload 106

- Message: `71d2ff23-612e-4236-a10a-7b02548c5ee0` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
tests/test_policy_snapshot_store.py

```

## Payload 107

- Message: `71d2ff23-612e-4236-a10a-7b02548c5ee0` (assistant, channel: final)
- Fence language: `python`
- Nearby path hints: `tests/test_policy_snapshot_store.py`
- Redactions: 0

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

## Payload 108

- Message: `71d2ff23-612e-4236-a10a-7b02548c5ee0` (assistant, channel: final)
- Fence language: `python`
- Nearby path hints: `snapshot_store.py`
- Redactions: 0

```python
from aletheia_forensis.util.atomic_write import atomic_write_bytes
from aletheia_forensis.util.locks import file_lock

```

## Payload 109

- Message: `7769473c-5caf-4b45-b510-ef5b16350e3b` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
ExtractorProvenanceSchema:1

```

## Payload 110

- Message: `7769473c-5caf-4b45-b510-ef5b16350e3b` (assistant, channel: final)
- Fence language: `json`
- Nearby path hints: none
- Redactions: 0

```json
{
  "schema_version": "ExtractorProvenanceSchema:1",
  "extractor_name": "string",
  "extractor_binary_hash": "blake3:<hex>",
  "extractor_binary_hash_method": "executable_bytes|manifest_v1|wheel_bytes",
  "extractor_config_hash": "blake3:<hex>"
}

```

## Payload 111

- Message: `7769473c-5caf-4b45-b510-ef5b16350e3b` (assistant, channel: final)
- Fence language: `json`
- Nearby path hints: none
- Redactions: 0

```json
{
  "extractor_version_string": "string",
  "resolved_executable_path": "string",
  "platform": { "os": "string", "arch": "string" }
}

```

## Payload 112

- Message: `7769473c-5caf-4b45-b510-ef5b16350e3b` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
extractor_config_hash
  = blake3("ExtractorConfig:v1\n" + canonical_json(config_obj) + "\n")
  = "blake3:<hex>"

```

## Payload 113

- Message: `7769473c-5caf-4b45-b510-ef5b16350e3b` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
DeterminismEnvelopeSchema:1

```

## Payload 114

- Message: `7769473c-5caf-4b45-b510-ef5b16350e3b` (assistant, channel: final)
- Fence language: `json`
- Nearby path hints: none
- Redactions: 0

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

## Payload 115

- Message: `7769473c-5caf-4b45-b510-ef5b16350e3b` (assistant, channel: final)
- Fence language: `json`
- Nearby path hints: none
- Redactions: 0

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

## Payload 116

- Message: `7769473c-5caf-4b45-b510-ef5b16350e3b` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
evidence_snapshot_id
  = blake3("EvidenceSnapshot:v1\n" + canonical_json(snapshot_manifest) + "\n")
  = "blake3:<hex>"

```

## Payload 117

- Message: `77a17bbe-78a9-4472-a41d-82df76fb2f33` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: `evidence/snapshot.py`
- Redactions: 0

```bash
touch src/aletheia_forensis/evidence/snapshot.py

```

## Payload 118

- Message: `77a17bbe-78a9-4472-a41d-82df76fb2f33` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: `evidence/snapshot.py`, `src/aletheia_forensis/evidence/snapshot.py`
- Redactions: 0

```bash
ls -la src/aletheia_forensis/evidence

```

## Payload 119

- Message: `7b00db19-1cd6-4c69-91ea-8c3e9ed8e036` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
tree -a -L 5 /home/deck/ai-computer-diagnostician/aletheia-forensis

```

## Payload 120

- Message: `7b00db19-1cd6-4c69-91ea-8c3e9ed8e036` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
sudo pacman -S tree        # Arch / SteamOS
# or
sudo apt install tree      # Debian/Ubuntu

```

## Payload 121

- Message: `7b00db19-1cd6-4c69-91ea-8c3e9ed8e036` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
tree -a -L 6 /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis

```

## Payload 122

- Message: `7b00db19-1cd6-4c69-91ea-8c3e9ed8e036` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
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

## Payload 123

- Message: `7b00db19-1cd6-4c69-91ea-8c3e9ed8e036` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: `policy/snapshot_store.py`
- Redactions: 0

```text
src/aletheia_forensis/provenance/extractor_config.py

```

## Payload 124

- Message: `7b75ae51-bf89-4d71-b706-cb56cfee7240` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
(deck@steamdeck aletheia_forensis)$

```

## Payload 125

- Message: `7b75ae51-bf89-4d71-b706-cb56cfee7240` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
.../aletheia-forensis/src/aletheia_forensis

```

## Payload 126

- Message: `7b75ae51-bf89-4d71-b706-cb56cfee7240` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/dev_smoke_test.py

```

## Payload 127

- Message: `7b75ae51-bf89-4d71-b706-cb56cfee7240` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: `src/aletheia_forensis/dev_smoke_test.py`
- Redactions: 0

```bash
mv dev_smoke_test.py dev_smoke.py

```

## Payload 128

- Message: `7b75ae51-bf89-4d71-b706-cb56cfee7240` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: `src/aletheia_forensis/dev_smoke_test.py`, `dev_smoke_test.py`, `dev_smoke.py`
- Redactions: 0

```text
  aletheia-forensis/
  
```

## Payload 129

- Message: `7b75ae51-bf89-4d71-b706-cb56cfee7240` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: `src/aletheia_forensis/dev_smoke_test.py`, `dev_smoke_test.py`, `dev_smoke.py`
- Redactions: 0

```text
  aletheia-forensis/src/aletheia_forensis/
  
```

## Payload 130

- Message: `7b75ae51-bf89-4d71-b706-cb56cfee7240` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: `src/aletheia_forensis/dev_smoke_test.py`, `dev_smoke_test.py`, `dev_smoke.py`
- Redactions: 0

```bash
ls -la dev_smoke*

```

## Payload 131

- Message: `7b75ae51-bf89-4d71-b706-cb56cfee7240` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: `src/aletheia_forensis/dev_smoke_test.py`, `dev_smoke_test.py`, `dev_smoke.py`
- Redactions: 0

```text
dev_smoke.py

```

## Payload 132

- Message: `7b75ae51-bf89-4d71-b706-cb56cfee7240` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: `dev_smoke_test.py`, `dev_smoke.py`
- Redactions: 0

```bash
cd ../../
pytest -q

```

## Payload 133

- Message: `84ac42b1-b79e-4470-9a2f-5c794b3b6754` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
source .venv/bin/activate

```

## Payload 134

- Message: `84ac42b1-b79e-4470-9a2f-5c794b3b6754` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
which python
which pytest

```

## Payload 135

- Message: `84ac42b1-b79e-4470-9a2f-5c794b3b6754` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src pytest -q

```

## Payload 136

- Message: `84ac42b1-b79e-4470-9a2f-5c794b3b6754` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
cat > pytest.ini <<'EOF'
[pytest]
pythonpath = src
testpaths = src/aletheia_forensis/tests
addopts = -q
EOF

```

## Payload 137

- Message: `84ac42b1-b79e-4470-9a2f-5c794b3b6754` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
pytest

```

## Payload 138

- Message: `84ac42b1-b79e-4470-9a2f-5c794b3b6754` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
ls -la .venv/bin | grep pytest || true

```

## Payload 139

- Message: `8a62f823-1f61-48b3-adfe-1854ed125b3b` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
PolicySnapshotSchema:1

```

## Payload 140

- Message: `8a62f823-1f61-48b3-adfe-1854ed125b3b` (assistant, channel: final)
- Fence language: `json`
- Nearby path hints: none
- Redactions: 0

```json
{
  "schema_version": "PolicySnapshotSchema:1",
  "policy_snapshot_id": "blake3:<hex>",
  "created_utc": "YYYY-MM-DDTHH:MM:SSZ",
  "policy": { }
}

```

## Payload 141

- Message: `8a62f823-1f61-48b3-adfe-1854ed125b3b` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
  "PolicySnapshotSchema:1"
  
```

## Payload 142

- Message: `8a62f823-1f61-48b3-adfe-1854ed125b3b` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
  blake3:<64 lowercase hex chars>
  
```

## Payload 143

- Message: `8a62f823-1f61-48b3-adfe-1854ed125b3b` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
  blake3(
    "PolicySnapshot:v1\n"
    + canonical_json(policy)
    + "\n"
  )
  
```

## Payload 144

- Message: `8a62f823-1f61-48b3-adfe-1854ed125b3b` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
  YYYY-MM-DDTHH:MM:SSZ
  
```

## Payload 145

- Message: `8a62f823-1f61-48b3-adfe-1854ed125b3b` (assistant, channel: final)
- Fence language: `python`
- Nearby path hints: none
- Redactions: 0

```python
json.dumps(
    obj,
    sort_keys=True,
    separators=(",", ":"),
    ensure_ascii=False,
    allow_nan=False
)

```

## Payload 146

- Message: `8a62f823-1f61-48b3-adfe-1854ed125b3b` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
config/
└── policies/
    └── snapshots/
        └── blake3/
            └── blake3_<hex>.json

```

## Payload 147

- Message: `912a5b1a-0405-483b-bb27-1ef8bdb003bf` (assistant, channel: final)
- Fence language: `python`
- Nearby path hints: none
- Redactions: 0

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

## Payload 148

- Message: `95f3d856-ed2d-4a4d-8b7c-e9e33b052b21` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/util/canonical_json.py

```

## Payload 149

- Message: `95f3d856-ed2d-4a4d-8b7c-e9e33b052b21` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: `src/aletheia_forensis/util/canonical_json.py`
- Redactions: 0

```text
src/aletheia_forensis/ids/primitives.py

```

## Payload 150

- Message: `95f3d856-ed2d-4a4d-8b7c-e9e33b052b21` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: `src/aletheia_forensis/ids/primitives.py`
- Redactions: 0

```text
src/aletheia_forensis/policy/snapshot_store.py

```

## Payload 151

- Message: `95f3d856-ed2d-4a4d-8b7c-e9e33b052b21` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: `src/aletheia_forensis/policy/snapshot_store.py`
- Redactions: 0

```text
  config/policies/snapshots/blake3/blake3_<hex>.json
  
```

## Payload 152

- Message: `95f3d856-ed2d-4a4d-8b7c-e9e33b052b21` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: `src/aletheia_forensis/policy/snapshot_store.py`
- Redactions: 0

```text
src/aletheia_forensis/provenance/extractor_config.py

```

## Payload 153

- Message: `95f3d856-ed2d-4a4d-8b7c-e9e33b052b21` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: `src/aletheia_forensis/provenance/extractor_config.py`
- Redactions: 0

```text
src/aletheia_forensis/provenance/extractor_provenance.py

```

## Payload 154

- Message: `95f3d856-ed2d-4a4d-8b7c-e9e33b052b21` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: `src/aletheia_forensis/provenance/extractor_provenance.py`
- Redactions: 0

```bash
  PYTHONPATH=src pytest
  
```

## Payload 155

- Message: `95f3d856-ed2d-4a4d-8b7c-e9e33b052b21` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
evidence_store/
├── objects/blake3
├── artifacts/blake3
├── quarantine/{corrupted,partial,unreadable}

```

## Payload 156

- Message: `95f3d856-ed2d-4a4d-8b7c-e9e33b052b21` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/evidence/snapshot.py

```

## Payload 157

- Message: `95f3d856-ed2d-4a4d-8b7c-e9e33b052b21` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: `src/aletheia_forensis/evidence/snapshot.py`
- Redactions: 0

```text
  evidence_store/snapshots/blake3/
  
```

## Payload 158

- Message: `95f3d856-ed2d-4a4d-8b7c-e9e33b052b21` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: `src/aletheia_forensis/evidence/snapshot.py`
- Redactions: 0

```text
src/aletheia_forensis/evidence/object.py

```

## Payload 159

- Message: `95f3d856-ed2d-4a4d-8b7c-e9e33b052b21` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: `sis/evidence/snapshot.py`, `src/aletheia_forensis/evidence/object.py`
- Redactions: 0

```text
  evidence_store/objects/blake3/
  
```

## Payload 160

- Message: `95f3d856-ed2d-4a4d-8b7c-e9e33b052b21` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: `src/aletheia_forensis/evidence/object.py`
- Redactions: 0

```text
src/aletheia_forensis/evidence/gap.py

```

## Payload 161

- Message: `97665d88-cb93-4aea-af13-2ac20d4b9a8c` (assistant, channel: final)
- Fence language: `python`
- Nearby path hints: none
- Redactions: 0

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

## Payload 162

- Message: `97665d88-cb93-4aea-af13-2ac20d4b9a8c` (assistant, channel: final)
- Fence language: `python`
- Nearby path hints: none
- Redactions: 0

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

## Payload 163

- Message: `97665d88-cb93-4aea-af13-2ac20d4b9a8c` (assistant, channel: final)
- Fence language: `python`
- Nearby path hints: none
- Redactions: 0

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

## Payload 164

- Message: `97665d88-cb93-4aea-af13-2ac20d4b9a8c` (assistant, channel: final)
- Fence language: `python`
- Nearby path hints: none
- Redactions: 0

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

## Payload 165

- Message: `97665d88-cb93-4aea-af13-2ac20d4b9a8c` (assistant, channel: final)
- Fence language: `python`
- Nearby path hints: none
- Redactions: 0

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

## Payload 166

- Message: `97665d88-cb93-4aea-af13-2ac20d4b9a8c` (assistant, channel: final)
- Fence language: `python`
- Nearby path hints: `x.py`
- Redactions: 0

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

## Payload 167

- Message: `9a4c94ef-a891-4b37-89f1-91254661930c` (assistant, channel: final)
- Fence language: `python`
- Nearby path hints: `snapshot.py`, `src/aletheia_forensis/evidence/snapshot.py`
- Redactions: 0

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

## Payload 168

- Message: `9a4c94ef-a891-4b37-89f1-91254661930c` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src python -c "from aletheia_forensis.evidence.snapshot import build_evidence_snapshot_manifest, compute_evidence_snapshot_id; print('OK')"

```

## Payload 169

- Message: `aaa7a5c8-e079-4aa2-9459-00edbf1c51c1` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/ids/primitives.py

```

## Payload 170

- Message: `aaa7a5c8-e079-4aa2-9459-00edbf1c51c1` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/policy/snapshot_store.py

```

## Payload 171

- Message: `aaa7a5c8-e079-4aa2-9459-00edbf1c51c1` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: `src/aletheia_forensis/policy/snapshot_store.py`
- Redactions: 0

```text
src/aletheia_forensis/provenance/extractor_config.py
src/aletheia_forensis/provenance/extractor_provenance.py

```

## Payload 172

- Message: `aaa7a5c8-e079-4aa2-9459-00edbf1c51c1` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: `extractor_config.py`, `src/aletheia_forensis/provenance/extractor_provenance.py`
- Redactions: 0

```text
src/aletheia_forensis/evidence/snapshot.py

```

## Payload 173

- Message: `aaa7a5c8-e079-4aa2-9459-00edbf1c51c1` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: `src/aletheia_forensis/evidence/snapshot.py`
- Redactions: 0

```text
src/aletheia_forensis/evidence/object.py

```

## Payload 174

- Message: `aaa7a5c8-e079-4aa2-9459-00edbf1c51c1` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: `src/aletheia_forensis/evidence/object.py`
- Redactions: 0

```text
evidence_store/objects/blake3/blake3_<hex>.json

```

## Payload 175

- Message: `aaa7a5c8-e079-4aa2-9459-00edbf1c51c1` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: `src/aletheia_forensis/evidence/object.py`
- Redactions: 0

```text
src/aletheia_forensis/evidence/gap.py

```

## Payload 176

- Message: `b0671bf8-d1ae-4d62-96c1-828a18843987` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: `canonical_json.py`, `src/aletheia_forensis/util/canonical_json.py`
- Redactions: 0

```text
src/aletheia_forensis/ids/primitives.py

```

## Payload 177

- Message: `b0671bf8-d1ae-4d62-96c1-828a18843987` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/policy/snapshot_store.py

```

## Payload 178

- Message: `b0671bf8-d1ae-4d62-96c1-828a18843987` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/provenance/extractor_config.py
src/aletheia_forensis/provenance/extractor_provenance.py

```

## Payload 179

- Message: `b0671bf8-d1ae-4d62-96c1-828a18843987` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: `src/aletheia_forensis/provenance/extractor_config.py`, `src/aletheia_forensis/provenance/extractor_provenance.py`
- Redactions: 0

```text
src/aletheia_forensis/evidence/snapshot.py

```

## Payload 180

- Message: `b0671bf8-d1ae-4d62-96c1-828a18843987` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: `src/aletheia_forensis/evidence/snapshot.py`
- Redactions: 0

```text
src/aletheia_forensis/evidence/object.py

```

## Payload 181

- Message: `b0671bf8-d1ae-4d62-96c1-828a18843987` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: `src/aletheia_forensis/evidence/object.py`
- Redactions: 0

```text
src/aletheia_forensis/evidence/gap.py

```

## Payload 182

- Message: `b0671bf8-d1ae-4d62-96c1-828a18843987` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: `src/aletheia_forensis/evidence/gap.py`
- Redactions: 0

```text
tests/test_smoke_subsystem1.py

```

## Payload 183

- Message: `b9bdc049-6662-494f-827a-f9c3ee89f050` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src python -c "from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot; print('OK')"

```

## Payload 184

- Message: `bcd2f13f-5fb3-422d-87f1-fa3ba33aed05` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/policy/snapshot_store.py

```

## Payload 185

- Message: `bd6d65c3-fca3-443d-91ee-aa8b513efe36` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: `provenance/extractor_provenance.py`
- Redactions: 0

```text
src/aletheia_forensis/provenance/extractor_provenance.py

```

## Payload 186

- Message: `bd6d65c3-fca3-443d-91ee-aa8b513efe36` (assistant, channel: final)
- Fence language: `python`
- Nearby path hints: `provenance/extractor_provenance.py`, `src/aletheia_forensis/provenance/extractor_provenance.py`
- Redactions: 0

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

## Payload 187

- Message: `bd6d65c3-fca3-443d-91ee-aa8b513efe36` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/tests/test_extractor_provenance.py

```

## Payload 188

- Message: `bd6d65c3-fca3-443d-91ee-aa8b513efe36` (assistant, channel: final)
- Fence language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_extractor_provenance.py`
- Redactions: 0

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

## Payload 189

- Message: `bd6d65c3-fca3-443d-91ee-aa8b513efe36` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
pip install pytest

```

## Payload 190

- Message: `bd6d65c3-fca3-443d-91ee-aa8b513efe36` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
pytest -q

```

## Payload 191

- Message: `c2b6747b-9740-4ede-bf88-077c558b6933` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
ExtractorConfigSchema:1

```

## Payload 192

- Message: `c2b6747b-9740-4ede-bf88-077c558b6933` (assistant, channel: final)
- Fence language: `json`
- Nearby path hints: none
- Redactions: 0

```json
{
  "schema_version": "ExtractorConfigSchema:1",
  "settings": {}
}

```

## Payload 193

- Message: `c2b6747b-9740-4ede-bf88-077c558b6933` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
  "ExtractorConfigSchema:1"
  
```

## Payload 194

- Message: `c2b6747b-9740-4ede-bf88-077c558b6933` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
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

## Payload 195

- Message: `c2b6747b-9740-4ede-bf88-077c558b6933` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
  ExtractorConfig:v1
  
```

## Payload 196

- Message: `c2b6747b-9740-4ede-bf88-077c558b6933` (assistant, channel: final)
- Fence language: `json`
- Nearby path hints: none
- Redactions: 0

```json
{
  "schema_version": "ExtractorProvenanceSchema:1",
  "extractor_name": "ffprobe",
  "extractor_binary_hash": "blake3:<hex>",
  "extractor_binary_hash_method": "executable_bytes",
  "extractor_config_hash": "blake3:<hex>"
}

```

## Payload 197

- Message: `c7c967b8-1b8a-447a-b6ff-6379478df9f9` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: `storage/locks.py`
- Redactions: 0

```bash
sed -n '1,200p' src/aletheia_forensis/storage/locks.py

```

## Payload 198

- Message: `cde894c9-d10b-49b4-a7f5-259b4e7eb433` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
  ^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$
  
```

## Payload 199

- Message: `d057671b-7958-4300-ac95-dc034b468e67` (assistant, channel: final)
- Fence language: `text`
- Nearby path hints: `dev_smoke.py`
- Redactions: 0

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

## Payload 200

- Message: `d621b76b-2646-4099-a45c-80ab9d52d58a` (assistant, channel: final)
- Fence language: `python`
- Nearby path hints: none
- Redactions: 0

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

## Payload 201

- Message: `d621b76b-2646-4099-a45c-80ab9d52d58a` (assistant, channel: final)
- Fence language: `python`
- Nearby path hints: none
- Redactions: 0

```python
def canonical_json_bytes(data: Any) -> bytes:
    """
    The ONLY byte representation allowed for hashing.
    """
    return canonical_json(data).encode("utf-8")

```

## Payload 202

- Message: `d9f7bf9e-5f37-4a59-9f5b-1bb74ae19ace` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: `snapshot.py`
- Redactions: 0

```bash
mkdir -p src/aletheia_forensis/evidence
touch src/aletheia_forensis/evidence/__init__.py

```

## Payload 203

- Message: `d9f7bf9e-5f37-4a59-9f5b-1bb74ae19ace` (assistant, channel: final)
- Fence language: `python`
- Nearby path hints: `snapshot.py`, `src/aletheia_forensis/evidence/__init__.py`, `src/aletheia_forensis/evidence/snapshot.py`
- Redactions: 0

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

## Payload 204

- Message: `d9f7bf9e-5f37-4a59-9f5b-1bb74ae19ace` (assistant, channel: final)
- Fence language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_evidence_snapshot.py`
- Redactions: 0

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

## Payload 205

- Message: `d9f7bf9e-5f37-4a59-9f5b-1bb74ae19ace` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src pytest -q

```

## Payload 206

- Message: `daf3a7cc-bb0a-46cf-8cd5-f796238d3efb` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src python -c "from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot; print('OK')"

```

## Payload 207

- Message: `dc042bb8-a350-4ac6-b990-4519fcccc46f` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
aletheia-forensis/
└── src/
    └── aletheia_forensis/

```

## Payload 208

- Message: `dc042bb8-a350-4ac6-b990-4519fcccc46f` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src pytest -q

```

## Payload 209

- Message: `dc042bb8-a350-4ac6-b990-4519fcccc46f` (assistant, channel: final)
- Fence language: `ini`
- Nearby path hints: none
- Redactions: 0

```ini
[pytest]
pythonpath = src
testpaths = src/aletheia_forensis/tests
addopts = -q

```

## Payload 210

- Message: `dc042bb8-a350-4ac6-b990-4519fcccc46f` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
pytest

```

## Payload 211

- Message: `dc042bb8-a350-4ac6-b990-4519fcccc46f` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: `pyproject.toml`, `setup.py`
- Redactions: 0

```bash
pip install -e .
pytest -q

```

## Payload 212

- Message: `dc042bb8-a350-4ac6-b990-4519fcccc46f` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: `pyproject.toml`, `setup.py`
- Redactions: 0

```bash
which python
which pytest

```

## Payload 213

- Message: `e935c227-15a2-4b95-bf32-8f4e4762d452` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: none
- Redactions: 0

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

## Payload 214

- Message: `e935c227-15a2-4b95-bf32-8f4e4762d452` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/tests/test_evidence_snapshot_persist_min.py

```

## Payload 215

- Message: `f743cf37-c741-42d9-a982-8a3a06d55b67` (assistant, channel: final)
- Fence language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/storage/locks.py

```

## Payload 216

- Message: `f743cf37-c741-42d9-a982-8a3a06d55b67` (assistant, channel: final)
- Fence language: `python`
- Nearby path hints: `src/aletheia_forensis/storage/locks.py`
- Redactions: 0

```python
def file_lock(lock_path: Path) -> FileLock:
    """
    Convenience wrapper matching the engine's expected API:
      with file_lock(path): ...
    """
    return FileLock(lock_path)

```

## Payload 217

- Message: `f743cf37-c741-42d9-a982-8a3a06d55b67` (assistant, channel: final)
- Fence language: `bash`
- Nearby path hints: `src/aletheia_forensis/storage/locks.py`
- Redactions: 0

```bash
PYTHONPATH=src python -c "from aletheia_forensis.storage.locks import file_lock; print('OK')"

```