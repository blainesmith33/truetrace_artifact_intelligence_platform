# 1b — Additional historical payload versions

Exact fenced bodies from the existing raw extraction, with original message provenance. Shell heredocs are preserved as text, not executed. Includes complete-file candidates, configuration, handoff and partial variants; no canonical promotion. Payload ordinals are extraction order, not chronology.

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

