# 1c — Additional historical variants and alternate branch

Source: TrueTrace/1c. Evidence & Fingerprinting Engine_697e207d-a7ec-8331-aa1e-dbd5619a19d1.raw.json. Preserve original bodies without canonical promotion.

## Alternate branch user message db7631c3-4e09-4f4b-9b3e-c8202c9b93fa

Parent: 78a73183-5162-4616-9f67-8d60ca72d13b

````text
# src/aletheia_forensis/evidence/object.py

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Optional

from aletheia_forensis.ids.primitives import blake3_hex
from aletheia_forensis.schema.validate import validate_schema_strict
from aletheia_forensis.storage.atomic import atomic_write_bytes
from aletheia_forensis.storage.locks import file_lock
from aletheia_forensis.util.canonical_json import canonical_json_bytes

SCHEMA_VERSION = "1.0"
OBJECT_TYPE = "EvidenceObject"


@dataclass(frozen=True)
class EvidenceObject:
    schema_version: str
    object_type: str
    evidence_object_id: str

    evidence_snapshot_id: str
    policy_snapshot_id: str

    file_hash: str
    extractor_binary_hash: str
    extractor_config_hash: str

    file_size: Optional[int] = None

    def to_dict(self) -> Dict[str, Any]:
        d: Dict[str, Any] = {
            "schema_version": self.schema_version,
            "object_type": self.object_type,
            "evidence_object_id": self.evidence_object_id,
            "evidence_snapshot_id": self.evidence_snapshot_id,
            "policy_snapshot_id": self.policy_snapshot_id,
            "file_hash": self.file_hash,
            "extractor_binary_hash": self.extractor_binary_hash,
            "extractor_config_hash": self.extractor_config_hash,
        }
        if self.file_size is not None:
            d["file_size"] = self.file_size
        return d

    @staticmethod
    def _material_dict(
        *,
        evidence_snapshot_id: str,
        policy_snapshot_id: str,
        file_hash: str,
        extractor_binary_hash: str,
        extractor_config_hash: str,
        file_size: Optional[int],
    ) -> Dict[str, Any]:
        d: Dict[str, Any] = {
            "schema_version": SCHEMA_VERSION,
            "object_type": OBJECT_TYPE,
            "evidence_snapshot_id": evidence_snapshot_id,
            "policy_snapshot_id": policy_snapshot_id,
            "file_hash": file_hash,
            "extractor_binary_hash": extractor_binary_hash,
            "extractor_config_hash": extractor_config_hash,
        }
        if file_size is not None:
            d["file_size"] = file_size
        return d

    @classmethod
    def build(
        cls,
        *,
        evidence_snapshot_id: str,
        policy_snapshot_id: str,
        file_hash: str,
        extractor_binary_hash: str,
        extractor_config_hash: str,
        file_size: Optional[int] = None,
    ) -> "EvidenceObject":
        material = cls._material_dict(
            evidence_snapshot_id=evidence_snapshot_id,
            policy_snapshot_id=policy_snapshot_id,
            file_hash=file_hash,
            extractor_binary_hash=extractor_binary_hash,
            extractor_config_hash=extractor_config_hash,
            file_size=file_size,
        )

        evidence_object_id = blake3_hex(canonical_json_bytes(material))

        obj = cls(
            schema_version=SCHEMA_VERSION,
            object_type=OBJECT_TYPE,
            evidence_object_id=evidence_object_id,
            evidence_snapshot_id=evidence_snapshot_id,
            policy_snapshot_id=policy_snapshot_id,
            file_hash=file_hash,
            extractor_binary_hash=extractor_binary_hash,
            extractor_config_hash=extractor_config_hash,
            file_size=file_size,
        )

        validate_schema_strict("evidence_object", obj.to_dict())
        return obj


def _object_path(evidence_store_root: Path, evidence_object_id: str) -> Path:
    shard = evidence_object_id[:2]
    return (
        evidence_store_root
        / "objects"
        / "blake3"
        / shard
        / f"{evidence_object_id}.json"
    )


def persist_evidence_object_immutable(
    *,
    evidence_store_root: Path,
    obj: EvidenceObject,
) -> Path:
    path = _object_path(evidence_store_root, obj.evidence_object_id)
    path.parent.mkdir(parents=True, exist_ok=True)

    data = canonical_json_bytes(obj.to_dict())

    lock_path = path.with_suffix(path.suffix + ".lock")
    with file_lock(lock_path):
        if path.exists():
            existing = path.read_bytes()
            if existing != data:
                raise RuntimeError(
                    "IMMUTABILITY VIOLATION: EvidenceObject exists with different bytes "
                    f"(evidence_object_id={obj.evidence_object_id})"
                )
            return path

        atomic_write_bytes(path, data)
        return path

````

## Alternate branch assistant message 9d36fa6a-edb3-42fd-b058-76c9cdf34b53

Parent: db7631c3-4e09-4f4b-9b3e-c8202c9b93fa

````text
```python
# src/aletheia_forensis/evidence/object.py

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict
````

## Payload 3

- Message: `1bdd39ca-373d-4214-ba18-f32fd37dbd9d` (assistant, channel final)
- Language: `python`
- Nearby path hints: none
- Redactions: 0

```python
from __future__ import annotations

import json
from functools import lru_cache
from typing import Any, Dict, Set

import importlib.resources as pkg_resources
import jsonschema


class SchemaError(ValueError):
    pass


def require_fields(obj: dict, required: set[str], schema_version: str):
    missing = required - obj.keys()
    if missing:
        raise SchemaError(
            f"Schema {schema_version}: missing required fields: {sorted(missing)}"
        )


def reject_unknown_version(version: str, supported: set[str]):
    if version not in supported:
        raise SchemaError(
            f"Unsupported schema_version '{version}', supported={sorted(supported)}"
        )


_SCHEMA_FILES: Dict[str, str] = {
    "evidence_object": "evidence_object.schema.json",
    "evidence_gap": "evidence_gap.schema.json",
}

_SUPPORTED_VERSIONS: Dict[str, Set[str]] = {
    "evidence_object": {"1.0"},
    "evidence_gap": {"1.0"},
}


@lru_cache(maxsize=None)
def _load_schema(schema_key: str) -> Dict[str, Any]:
    if schema_key not in _SCHEMA_FILES:
        raise SchemaError(f"Unknown schema key '{schema_key}'")

    filename = _SCHEMA_FILES[schema_key]

    try:
        data = (
            pkg_resources.files("aletheia_forensis.schema.schemas")
            .joinpath(filename)
            .read_bytes()
        )
    except FileNotFoundError as e:
        raise SchemaError(f"Schema file not found for '{schema_key}': {filename}") from e

    return json.loads(data.decode("utf-8"))


def validate_schema_strict(schema_key: str, obj: Dict[str, Any]) -> None:
    schema_version = obj.get("schema_version")
    if not isinstance(schema_version, str):
        raise SchemaError("Missing or non-string 'schema_version'")

    supported = _SUPPORTED_VERSIONS.get(schema_key)
    if supported is None:
        raise SchemaError(f"No supported versions configured for '{schema_key}'")
    reject_unknown_version(schema_version, supported)

    schema = _load_schema(schema_key)

    try:
        jsonschema.validate(instance=obj, schema=schema)
    except jsonschema.ValidationError as e:
        raise SchemaError(str(e)) from e

```

## Payload 7

- Message: `338c1374-6d7f-42a7-993b-10e36a1828d3` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_dev_smoke_subsystem1.py`
- Redactions: 0

```python
from __future__ import annotations

from pathlib import Path
import subprocess
import sys


def test_subsystem1_dev_smoke_runs_ok():
    project_root = Path(__file__).resolve().parents[3]
    env = dict(**{k: v for k, v in dict(**__import__("os").environ).items()})
    env["PYTHONPATH"] = str(project_root / "src")

    p = subprocess.run(
        [sys.executable, "-m", "aletheia_forensis.dev_smoke"],
        cwd=str(project_root),
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert p.returncode == 0, p.stderr
    assert "SMOKE_OK" in p.stdout

```

## Payload 9

- Message: `465a9a72-7d68-45c3-be41-20f49ec778af` (assistant, channel final)
- Language: `json`
- Nearby path hints: none
- Redactions: 0

```json
{
  "$id": "aletheia-forensis/schemas/evidence_object.schema.json",
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "EvidenceObject (header-only)",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "object_type",
    "evidence_object_id",
    "evidence_snapshot_id",
    "policy_snapshot_id",
    "file_hash",
    "extractor_binary_hash",
    "extractor_config_hash"
  ],
  "properties": {
    "schema_version": { "type": "string", "pattern": "^1\\.0$" },
    "object_type": { "type": "string", "const": "EvidenceObject" },

    "evidence_object_id": {
      "type": "string",
      "pattern": "^blake3:[a-f0-9]{64}$"
    },

    "evidence_snapshot_id": {
      "type": "string",
      "pattern": "^blake3:[a-f0-9]{64}$"
    },
    "policy_snapshot_id": {
      "type": "string",
      "pattern": "^blake3:[a-f0-9]{64}$"
    },

    "file_hash": {
      "type": "string",
      "pattern": "^blake3:[a-f0-9]{64}$"
    },
    "file_size": { "type": "integer", "minimum": 0 },

    "extractor_binary_hash": {
      "type": "string",
      "pattern": "^blake3:[a-f0-9]{64}$"
    },
    "extractor_config_hash": {
      "type": "string",
      "pattern": "^blake3:[a-f0-9]{64}$"
    }
  }
}

```

## Payload 11

- Message: `5b92a1b2-b4a7-4270-906e-8ebe109f3904` (assistant, channel final)
- Language: `python`
- Nearby path hints: `ids/primitives.py`
- Redactions: 0

```python
# src/aletheia_forensis/evidence/object.py

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Optional

from aletheia_forensis.ids.primitives import blake3_id as blake3_hex
from aletheia_forensis.schema.validate import validate_schema_strict
from aletheia_forensis.storage.atomic import atomic_write_bytes
from aletheia_forensis.storage.locks import file_lock
from aletheia_forensis.util.canonical_json import canonical_json_bytes

SCHEMA_VERSION = "1.0"
OBJECT_TYPE = "EvidenceObject"


@dataclass(frozen=True)
class EvidenceObject:
    schema_version: str
    object_type: str
    evidence_object_id: str

    evidence_snapshot_id: str
    policy_snapshot_id: str

    file_hash: str
    extractor_binary_hash: str
    extractor_config_hash: str

    file_size: Optional[int] = None

    def to_dict(self) -> Dict[str, Any]:
        d: Dict[str, Any] = {
            "schema_version": self.schema_version,
            "object_type": self.object_type,
            "evidence_object_id": self.evidence_object_id,
            "evidence_snapshot_id": self.evidence_snapshot_id,
            "policy_snapshot_id": self.policy_snapshot_id,
            "file_hash": self.file_hash,
            "extractor_binary_hash": self.extractor_binary_hash,
            "extractor_config_hash": self.extractor_config_hash,
        }
        if self.file_size is not None:
            d["file_size"] = self.file_size
        return d

    @staticmethod
    def _material_dict(
        *,
        evidence_snapshot_id: str,
        policy_snapshot_id: str,
        file_hash: str,
        extractor_binary_hash: str,
        extractor_config_hash: str,
        file_size: Optional[int],
    ) -> Dict[str, Any]:
        d: Dict[str, Any] = {
            "schema_version": SCHEMA_VERSION,
            "object_type": OBJECT_TYPE,
            "evidence_snapshot_id": evidence_snapshot_id,
            "policy_snapshot_id": policy_snapshot_id,
            "file_hash": file_hash,
            "extractor_binary_hash": extractor_binary_hash,
            "extractor_config_hash": extractor_config_hash,
        }
        if file_size is not None:
            d["file_size"] = file_size
        return d

    @classmethod
    def build(
        cls,
        *,
        evidence_snapshot_id: str,
        policy_snapshot_id: str,
        file_hash: str,
        extractor_binary_hash: str,
        extractor_config_hash: str,
        file_size: Optional[int] = None,
    ) -> "EvidenceObject":
        material = cls._material_dict(
            evidence_snapshot_id=evidence_snapshot_id,
            policy_snapshot_id=policy_snapshot_id,
            file_hash=file_hash,
            extractor_binary_hash=extractor_binary_hash,
            extractor_config_hash=extractor_config_hash,
            file_size=file_size,
        )

        evidence_object_id = blake3_hex(canonical_json_bytes(material))

        obj = cls(
            schema_version=SCHEMA_VERSION,
            object_type=OBJECT_TYPE,
            evidence_object_id=evidence_object_id,
            evidence_snapshot_id=evidence_snapshot_id,
            policy_snapshot_id=policy_snapshot_id,
            file_hash=file_hash,
            extractor_binary_hash=extractor_binary_hash,
            extractor_config_hash=extractor_config_hash,
            file_size=file_size,
        )

        validate_schema_strict("evidence_object", obj.to_dict())
        return obj


def _object_path(evidence_store_root: Path, evidence_object_id: str) -> Path:
    shard = evidence_object_id[:2]
    return (
        evidence_store_root
        / "objects"
        / "blake3"
        / shard
        / f"{evidence_object_id}.json"
    )


def persist_evidence_object_immutable(
    *,
    evidence_store_root: Path,
    obj: EvidenceObject,
) -> Path:
    path = _object_path(evidence_store_root, obj.evidence_object_id)
    path.parent.mkdir(parents=True, exist_ok=True)

    data = canonical_json_bytes(obj.to_dict())

    lock_path = path.with_suffix(path.suffix + ".lock")
    with file_lock(lock_path):
        if path.exists():
            existing = path.read_bytes()
            if existing != data:
                raise RuntimeError(
                    "IMMUTABILITY VIOLATION: EvidenceObject exists with different bytes "
                    f"(evidence_object_id={obj.evidence_object_id})"
                )
            return path

        atomic_write_bytes(path, data)
        return path

```

## Payload 13

- Message: `5c111616-6829-420a-b530-1414cf94b2af` (assistant, channel final)
- Language: `python`
- Nearby path hints: `schema/validate.py`, `src/aletheia_forensis/schema/validate.py`
- Redactions: 0

```python
from __future__ import annotations

import json
from functools import lru_cache
from typing import Any, Dict, Set

import jsonschema
import importlib.resources as pkg_resources


class SchemaError(ValueError):
    pass


def require_fields(obj: dict, required: set[str], schema_version: str):
    missing = required - obj.keys()
    if missing:
        raise SchemaError(
            f"Schema {schema_version}: missing required fields: {sorted(missing)}"
        )


def reject_unknown_version(version: str, supported: set[str]):
    if version not in supported:
        raise SchemaError(
            f"Unsupported schema_version '{version}', supported={sorted(supported)}"
        )


# --- NEW: schema registry (keys are what callers pass to validate_schema_strict)
_SCHEMA_FILES: Dict[str, str] = {
    # Keep adding here as you migrate schemas into schema/schemas/.
    "evidence_object": "evidence_object.schema.json",
}

# --- NEW: supported versions per schema key (governance: unsupported => hard fail)
_SUPPORTED_VERSIONS: Dict[str, Set[str]] = {
    "evidence_object": {"1.0"},
}


@lru_cache(maxsize=None)
def _load_schema(schema_key: str) -> Dict[str, Any]:
    if schema_key not in _SCHEMA_FILES:
        raise SchemaError(f"Unknown schema key '{schema_key}'")

    filename = _SCHEMA_FILES[schema_key]

    try:
        data = (
            pkg_resources.files("aletheia_forensis.schema.schemas")
            .joinpath(filename)
            .read_bytes()
        )
    except FileNotFoundError as e:
        raise SchemaError(f"Schema file not found for '{schema_key}': {filename}") from e

    return json.loads(data.decode("utf-8"))


def validate_schema_strict(schema_key: str, obj: Dict[str, Any]) -> None:
    # Governance: required fields strict, unsupported schema_version hard fail
    schema_version = obj.get("schema_version")
    if not isinstance(schema_version, str):
        raise SchemaError("Missing or non-string 'schema_version'")

    supported = _SUPPORTED_VERSIONS.get(schema_key)
    if supported is None:
        raise SchemaError(f"No supported versions configured for '{schema_key}'")
    reject_unknown_version(schema_version, supported)

    schema = _load_schema(schema_key)

    # jsonschema enforces required + additionalProperties false from the schema file
    try:
        jsonschema.validate(instance=obj, schema=schema)
    except jsonschema.ValidationError as e:
        raise SchemaError(str(e)) from e

```

## Payload 14

- Message: `6053d7b3-f243-4035-b18e-ed76e930baa3` (assistant, channel final)
- Language: `python`
- Nearby path hints: none
- Redactions: 0

```python
# src/aletheia_forensis/evidence/object.py

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Optional

from aletheia_forensis.ids.primitives import blake3_hex
from aletheia_forensis.schema.validate import validate_schema_strict
from aletheia_forensis.storage.atomic import atomic_write_bytes
from aletheia_forensis.storage.locks import file_lock
from aletheia_forensis.util.canonical_json import canonical_json_bytes

SCHEMA_VERSION = "1.0"
OBJECT_TYPE = "EvidenceObject"


@dataclass(frozen=True)
class EvidenceObject:
    schema_version: str
    object_type: str
    evidence_object_id: str

    evidence_snapshot_id: str
    policy_snapshot_id: str

    file_hash: str
    extractor_binary_hash: str
    extractor_config_hash: str

    file_size: Optional[int] = None

    def to_dict(self) -> Dict[str, Any]:
        d: Dict[str, Any] = {
            "schema_version": self.schema_version,
            "object_type": self.object_type,
            "evidence_object_id": self.evidence_object_id,
            "evidence_snapshot_id": self.evidence_snapshot_id,
            "policy_snapshot_id": self.policy_snapshot_id,
            "file_hash": self.file_hash,
            "extractor_binary_hash": self.extractor_binary_hash,
            "extractor_config_hash": self.extractor_config_hash,
        }
        if self.file_size is not None:
            d["file_size"] = self.file_size
        return d

    @staticmethod
    def _material_dict(
        *,
        evidence_snapshot_id: str,
        policy_snapshot_id: str,
        file_hash: str,
        extractor_binary_hash: str,
        extractor_config_hash: str,
        file_size: Optional[int],
    ) -> Dict[str, Any]:
        d: Dict[str, Any] = {
            "schema_version": SCHEMA_VERSION,
            "object_type": OBJECT_TYPE,
            "evidence_snapshot_id": evidence_snapshot_id,
            "policy_snapshot_id": policy_snapshot_id,
            "file_hash": file_hash,
            "extractor_binary_hash": extractor_binary_hash,
            "extractor_config_hash": extractor_config_hash,
        }
        if file_size is not None:
            d["file_size"] = file_size
        return d

    @classmethod
    def build(
        cls,
        *,
        evidence_snapshot_id: str,
        policy_snapshot_id: str,
        file_hash: str,
        extractor_binary_hash: str,
        extractor_config_hash: str,
        file_size: Optional[int] = None,
    ) -> "EvidenceObject":
        material = cls._material_dict(
            evidence_snapshot_id=evidence_snapshot_id,
            policy_snapshot_id=policy_snapshot_id,
            file_hash=file_hash,
            extractor_binary_hash=extractor_binary_hash,
            extractor_config_hash=extractor_config_hash,
            file_size=file_size,
        )

        evidence_object_id = blake3_hex(canonical_json_bytes(material))

        obj = cls(
            schema_version=SCHEMA_VERSION,
            object_type=OBJECT_TYPE,
            evidence_object_id=evidence_object_id,
            evidence_snapshot_id=evidence_snapshot_id,
            policy_snapshot_id=policy_snapshot_id,
            file_hash=file_hash,
            extractor_binary_hash=extractor_binary_hash,
            extractor_config_hash=extractor_config_hash,
            file_size=file_size,
        )

        validate_schema_strict("evidence_object", obj.to_dict())
        return obj


def _object_path(evidence_store_root: Path, evidence_object_id: str) -> Path:
    shard = evidence_object_id[:2]
    return (
        evidence_store_root
        / "objects"
        / "blake3"
        / shard
        / f"{evidence_object_id}.json"
    )


def persist_evidence_object_immutable(
    *,
    evidence_store_root: Path,
    obj: EvidenceObject,
) -> Path:
    path = _object_path(evidence_store_root, obj.evidence_object_id)
    path.parent.mkdir(parents=True, exist_ok=True)

    data = canonical_json_bytes(obj.to_dict())

    lock_path = path.with_suffix(path.suffix + ".lock")
    with file_lock(lock_path):
        if path.exists():
            existing = path.read_bytes()
            if existing != data:
                raise RuntimeError(
                    "IMMUTABILITY VIOLATION: EvidenceObject exists with different bytes "
                    f"(evidence_object_id={obj.evidence_object_id})"
                )
            return path

        atomic_write_bytes(path, data)
        return path

```

## Payload 20

- Message: `7d1c9514-af5d-48f0-bd68-75b081b805da` (assistant, channel final)
- Language: `python`
- Nearby path hints: none
- Redactions: 0

```python
# src/aletheia_forensis/dev_smoke.py

from __future__ import annotations

from pathlib import Path

from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot
from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot

from aletheia_forensis.evidence.object import EvidenceObject, persist_evidence_object_immutable
from aletheia_forensis.evidence.gap import EvidenceGap, persist_evidence_gap_immutable


def main() -> None:
    project_root = Path(__file__).resolve().parents[2]
    root_config_dir = project_root / "config"
    root_evidence_dir = project_root / "evidence_store"

    # 1) PolicySnapshot (idempotent)
    policy_obj = {
        "policy_snapshot_version": "1.0",
        "expected_probes": [],
        "notes": "smoke test",
    }
    policy_rec = persist_policy_snapshot(
        root_config_dir=root_config_dir,
        schema_version="PolicySnapshotSchema:1",
        policy_obj=policy_obj,
    )

    # 2) EvidenceSnapshot (minimal, no probes)
    extractor = {
        "schema_version": "ExtractorProvenanceSchema:1",
        "extractor_name": "smoke",
        "extractor_binary_hash": "blake3:" + ("1" * 64),
        "extractor_binary_hash_method": "manifest_v1",
        "extractor_config_hash": "blake3:" + ("2" * 64),
    }
    file_id = "blake3:" + ("3" * 64)
    files = [(file_id, 0)]

    snap1 = persist_evidence_snapshot(
        root_evidence_dir=root_evidence_dir,
        policy_snapshot_id=policy_rec.policy_snapshot_id,
        extractors=[extractor],
        files=files,
    )
    snap2 = persist_evidence_snapshot(
        root_evidence_dir=root_evidence_dir,
        policy_snapshot_id=policy_rec.policy_snapshot_id,
        extractors=[extractor],
        files=files,
    )
    assert snap1["evidence_snapshot_id"] == snap2["evidence_snapshot_id"]

    # 3) EvidenceObject (header-only, immutable persistence)
    ev_obj = EvidenceObject.build(
        evidence_snapshot_id=snap1["evidence_snapshot_id"],
        policy_snapshot_id=policy_rec.policy_snapshot_id,
        file_hash=file_id,
        extractor_binary_hash=extractor["extractor_binary_hash"],
        extractor_config_hash=extractor["extractor_config_hash"],
        file_size=0,
    )
    p1 = persist_evidence_object_immutable(evidence_store_root=root_evidence_dir, obj=ev_obj)
    p2 = persist_evidence_object_immutable(evidence_store_root=root_evidence_dir, obj=ev_obj)
    assert p1 == p2

    # 4) EvidenceGap (HALT_STRUCTURAL, immutable persistence)
    gap = EvidenceGap.build(
        evidence_snapshot_id=snap1["evidence_snapshot_id"],
        policy_snapshot_id=policy_rec.policy_snapshot_id,
        reason="smoke: deliberate gap example",
    )
    g1 = persist_evidence_gap_immutable(evidence_store_root=root_evidence_dir, gap=gap)
    g2 = persist_evidence_gap_immutable(evidence_store_root=root_evidence_dir, gap=gap)
    assert g1 == g2

    print("SMOKE_OK")
    print("policy_snapshot_id:", policy_rec.policy_snapshot_id)
    print("evidence_snapshot_id:", snap1["evidence_snapshot_id"])
    print("evidence_object_id:", ev_obj.evidence_object_id)
    print("gap_id:", gap.gap_id)
    print("evidence_object_path:", p1)
    print("evidence_gap_path:", g1)


if __name__ == "__main__":
    main()

```

## Payload 27

- Message: `89cb00fe-4e6e-4e3b-b1dd-90fb21eb0796` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/schema/schemas/__init__.py`, `schema/validate.py`
- Redactions: 0

```python
# src/aletheia_forensis/schema/validate.py

from __future__ import annotations

import json
from functools import lru_cache
from typing import Any, Dict

import jsonschema
import importlib.resources as pkg_resources

# If you have a schema_version hard-fail rule, keep it.
# If you already have validate_schema_strict(name, obj), just extend registry.

_SCHEMA_REGISTRY: Dict[str, str] = {
    # existing entries...
    # "policy_snapshot": "policy_snapshot.schema.json",
    # "evidence_snapshot": "evidence_snapshot.schema.json",
    "evidence_object": "evidence_object.schema.json",
}


@lru_cache(maxsize=None)
def _load_schema(schema_name: str) -> Dict[str, Any]:
    if schema_name not in _SCHEMA_REGISTRY:
        raise ValueError(f"Unknown schema key: {schema_name}")

    filename = _SCHEMA_REGISTRY[schema_name]

    # IMPORTANT: load from aletheia_forensis.schema.schemas package resources
    with pkg_resources.files("aletheia_forensis.schema.schemas").joinpath(filename).open("rb") as f:
        return json.loads(f.read().decode("utf-8"))


def validate_schema_strict(schema_name: str, obj: Dict[str, Any]) -> None:
    schema = _load_schema(schema_name)

    # Your existing strict rules go here. This is the minimum strict validator:
    jsonschema.validate(instance=obj, schema=schema)

```

## Payload 31

- Message: `982f8583-87ad-4c95-b6ec-63950a041c86` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_evidence_object.py`
- Redactions: 0

```python
from pathlib import Path

from aletheia_forensis.evidence.object import EvidenceObject, persist_evidence_object_immutable


def test_evidence_object_id_deterministic():
    o1 = EvidenceObject.build(
        evidence_snapshot_id="a" * 64,
        policy_snapshot_id="b" * 64,
        file_hash="c" * 64,
        extractor_binary_hash="d" * 64,
        extractor_config_hash="e" * 64,
        file_size=123,
    )
    o2 = EvidenceObject.build(
        evidence_snapshot_id="a" * 64,
        policy_snapshot_id="b" * 64,
        file_hash="c" * 64,
        extractor_binary_hash="d" * 64,
        extractor_config_hash="e" * 64,
        file_size=123,
    )
    assert o1.evidence_object_id == o2.evidence_object_id
    assert o1.to_dict() == o2.to_dict()


def test_evidence_object_persist_idempotent(tmp_path: Path):
    obj = EvidenceObject.build(
        evidence_snapshot_id="a" * 64,
        policy_snapshot_id="b" * 64,
        file_hash="c" * 64,
        extractor_binary_hash="d" * 64,
        extractor_config_hash="e" * 64,
        file_size=123,
    )

    p1 = persist_evidence_object_immutable(evidence_store_root=tmp_path, obj=obj)
    p2 = persist_evidence_object_immutable(evidence_store_root=tmp_path, obj=obj)

    assert p1 == p2
    assert p1.exists()

```

## Payload 44

- Message: `aa9e0cc9-0d32-4beb-a45d-9f5731b3b96f` (assistant, channel final)
- Language: `json`
- Nearby path hints: `src/aletheia_forensis/schema/validate.py`, `src/aletheia_forensis/schema/schemas/evidence_object.schema.json`, `src/aletheia_forensis/schema/evidence_object.schema.json`, `validate.py`
- Redactions: 0

```json
{
  "$id": "aletheia-forensis/schemas/evidence_object.schema.json",
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "EvidenceObject (header-only)",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "object_type",
    "evidence_object_id",
    "evidence_snapshot_id",
    "policy_snapshot_id",
    "file_hash",
    "extractor_binary_hash",
    "extractor_config_hash"
  ],
  "properties": {
    "schema_version": { "type": "string", "pattern": "^1\\.0$" },
    "object_type": { "type": "string", "const": "EvidenceObject" },

    "evidence_object_id": { "type": "string", "pattern": "^[a-f0-9]{64}$" },

    "evidence_snapshot_id": { "type": "string", "pattern": "^[a-f0-9]{64}$" },
    "policy_snapshot_id": { "type": "string", "pattern": "^[a-f0-9]{64}$" },

    "file_hash": { "type": "string", "pattern": "^[a-f0-9]{64}$" },
    "file_size": { "type": "integer", "minimum": 0 },

    "extractor_binary_hash": { "type": "string", "pattern": "^[a-f0-9]{64}$" },
    "extractor_config_hash": { "type": "string", "pattern": "^[a-f0-9]{64}$" }
  }
}

```

## Payload 45

- Message: `aa9e0cc9-0d32-4beb-a45d-9f5731b3b96f` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_evidence_object.py`
- Redactions: 0

```python
from pathlib import Path

from aletheia_forensis.evidence.object import EvidenceObject, persist_evidence_object_immutable


def test_evidence_object_id_deterministic():
    o1 = EvidenceObject.build(
        evidence_snapshot_id="a" * 64,
        policy_snapshot_id="b" * 64,
        file_hash="c" * 64,
        extractor_binary_hash="d" * 64,
        extractor_config_hash="e" * 64,
        file_size=123,
    )
    o2 = EvidenceObject.build(
        evidence_snapshot_id="a" * 64,
        policy_snapshot_id="b" * 64,
        file_hash="c" * 64,
        extractor_binary_hash="d" * 64,
        extractor_config_hash="e" * 64,
        file_size=123,
    )
    assert o1.evidence_object_id == o2.evidence_object_id
    assert o1.to_dict() == o2.to_dict()


def test_evidence_object_persist_idempotent(tmp_path: Path):
    # tmp_path is acting as evidence_store_root here
    obj = EvidenceObject.build(
        evidence_snapshot_id="a" * 64,
        policy_snapshot_id="b" * 64,
        file_hash="c" * 64,
        extractor_binary_hash="d" * 64,
        extractor_config_hash="e" * 64,
        file_size=123,
    )

    p1 = persist_evidence_object_immutable(evidence_store_root=tmp_path, obj=obj)
    p2 = persist_evidence_object_immutable(evidence_store_root=tmp_path, obj=obj)

    assert p1 == p2
    assert p1.exists()

```

## Payload 47

- Message: `b51d177e-1f01-4406-9cb1-717158fdb433` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/schema/validate.py`
- Redactions: 0

```python
_SCHEMA_FILES["evidence_gap"] = "evidence_gap.schema.json"
_SUPPORTED_VERSIONS["evidence_gap"] = {"1.0"}

```

## Payload 48

- Message: `b51d177e-1f01-4406-9cb1-717158fdb433` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/schema/validate.py`, `evidence_gap.schema.json`, `src/aletheia_forensis/tests/test_evidence_gap.py`
- Redactions: 0

```python
from pathlib import Path

from aletheia_forensis.evidence.gap import EvidenceGap, persist_evidence_gap_immutable


def test_evidence_gap_id_deterministic():
    g1 = EvidenceGap.build(
        evidence_snapshot_id="blake3:" + ("a" * 64),
        policy_snapshot_id="blake3:" + ("b" * 64),
        reason="missing required probe output",
    )
    g2 = EvidenceGap.build(
        evidence_snapshot_id="blake3:" + ("a" * 64),
        policy_snapshot_id="blake3:" + ("b" * 64),
        reason="missing required probe output",
    )
    assert g1.gap_id == g2.gap_id
    assert g1.to_dict() == g2.to_dict()
    assert g1.stop_state == "HALT_STRUCTURAL"


def test_evidence_gap_persist_idempotent(tmp_path: Path):
    gap = EvidenceGap.build(
        evidence_snapshot_id="blake3:" + ("a" * 64),
        policy_snapshot_id="blake3:" + ("b" * 64),
        reason="cannot read file bytes",
    )

    p1 = persist_evidence_gap_immutable(evidence_store_root=tmp_path, gap=gap)
    p2 = persist_evidence_gap_immutable(evidence_store_root=tmp_path, gap=gap)

    assert p1 == p2
    assert p1.exists()

```

## Payload 54

- Message: `cc4eb873-6ecb-4aeb-b7e8-9830071b3ec5` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/evidence/object.py`
- Redactions: 0

```python
@classmethod
def build(
    cls,
    *,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    file_hash: str,
    extractor_binary_hash: str,
    extractor_config_hash: str,
    file_size: Optional[int] = None,
) -> "EvidenceObject":
    material = cls._material_dict(
        evidence_snapshot_id=evidence_snapshot_id,
        policy_snapshot_id=policy_snapshot_id,
        file_hash=file_hash,
        extractor_binary_hash=extractor_binary_hash,
        extractor_config_hash=extractor_config_hash,
        file_size=file_size,
    )

    evidence_object_id = blake3_hex(canonical_json_bytes(material))

    obj = cls(
        schema_version=SCHEMA_VERSION,
        object_type=OBJECT_TYPE,
        evidence_object_id=evidence_object_id,
        evidence_snapshot_id=evidence_snapshot_id,
        policy_snapshot_id=policy_snapshot_id,
        file_hash=file_hash,
        extractor_binary_hash=extractor_binary_hash,
        extractor_config_hash=extractor_config_hash,
        file_size=file_size,
    )

    validate_schema_strict("evidence_object", obj.to_dict())
    return obj

```

## Payload 55

- Message: `cf1a7e89-f678-4451-a67b-6cbb9ee8df82` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_evidence_object.py`
- Redactions: 0

```python
from pathlib import Path

from aletheia_forensis.evidence.object import EvidenceObject, persist_evidence_object_immutable


def test_evidence_object_id_deterministic():
    o1 = EvidenceObject.build(
        evidence_snapshot_id="a" * 64,
        policy_snapshot_id="b" * 64,
        file_hash="c" * 64,
        extractor_binary_hash="d" * 64,
        extractor_config_hash="e" * 64,
        file_size=123,
    )
    o2 = EvidenceObject.build(
        evidence_snapshot_id="a" * 64,
        policy_snapshot_id="b" * 64,
        file_hash="c" * 64,
        extractor_binary_hash="d" * 64,
        extractor_config_hash="e" * 64,
        file_size=123,
    )
    assert o1.evidence_object_id == o2.evidence_object_id
    assert o1.to_dict() == o2.to_dict()


def test_evidence_object_persist_idempotent(tmp_path: Path):
    obj = EvidenceObject.build(
        evidence_snapshot_id="a" * 64,
        policy_snapshot_id="b" * 64,
        file_hash="c" * 64,
        extractor_binary_hash="d" * 64,
        extractor_config_hash="e" * 64,
        file_size=123,
    )

    p1 = persist_evidence_object_immutable(evidence_store_root=tmp_path, obj=obj)
    p2 = persist_evidence_object_immutable(evidence_store_root=tmp_path, obj=obj)

    assert p1 == p2
    assert p1.exists()

```

## Payload 57

- Message: `e0e226f1-06e9-4693-937b-f4500cda479e` (assistant, channel final)
- Language: `json`
- Nearby path hints: `src/aletheia_forensis/schema/schemas/evidence_object.schema.json`
- Redactions: 0

```json
"pattern": "^blake3:[a-f0-9]{64}$"

```

## Chronological payload register

| Payload | Ancestry position | Message |
|---:|---:|---|
| 22 | 4 | 836e7ab6-858d-46b1-b62f-2c4e05961298 |
| 23 | 4 | 836e7ab6-858d-46b1-b62f-2c4e05961298 |
| 24 | 4 | 836e7ab6-858d-46b1-b62f-2c4e05961298 |
| 50 | 6 | c05ae0f7-219c-432c-834c-bed239347d23 |
| 51 | 6 | c05ae0f7-219c-432c-834c-bed239347d23 |
| 43 | 10 | aa9e0cc9-0d32-4beb-a45d-9f5731b3b96f |
| 44 | 10 | aa9e0cc9-0d32-4beb-a45d-9f5731b3b96f |
| 45 | 10 | aa9e0cc9-0d32-4beb-a45d-9f5731b3b96f |
| 46 | 10 | aa9e0cc9-0d32-4beb-a45d-9f5731b3b96f |
| 27 | 14 | 89cb00fe-4e6e-4e3b-b1dd-90fb21eb0796 |
| 28 | 14 | 89cb00fe-4e6e-4e3b-b1dd-90fb21eb0796 |
| 29 | 14 | 89cb00fe-4e6e-4e3b-b1dd-90fb21eb0796 |
| 30 | 14 | 89cb00fe-4e6e-4e3b-b1dd-90fb21eb0796 |
| 13 | 18 | 5c111616-6829-420a-b530-1414cf94b2af |
| 52 | 20 | cc4eb873-6ecb-4aeb-b7e8-9830071b3ec5 |
| 53 | 20 | cc4eb873-6ecb-4aeb-b7e8-9830071b3ec5 |
| 54 | 20 | cc4eb873-6ecb-4aeb-b7e8-9830071b3ec5 |
| 39 | 22 | a38bc02c-1fa4-4918-8dc5-0d84adbca28d |
| 40 | 22 | a38bc02c-1fa4-4918-8dc5-0d84adbca28d |
| 14 | 26 | 6053d7b3-f243-4035-b18e-ed76e930baa3 |
| 55 | 28 | cf1a7e89-f678-4451-a67b-6cbb9ee8df82 |
| 56 | 28 | cf1a7e89-f678-4451-a67b-6cbb9ee8df82 |
| 33 | 30 | 9a11a7c3-0ebb-4cb3-b7bc-5e1a9b229839 |
| 34 | 30 | 9a11a7c3-0ebb-4cb3-b7bc-5e1a9b229839 |
| 35 | 30 | 9a11a7c3-0ebb-4cb3-b7bc-5e1a9b229839 |
| 36 | 30 | 9a11a7c3-0ebb-4cb3-b7bc-5e1a9b229839 |
| 37 | 30 | 9a11a7c3-0ebb-4cb3-b7bc-5e1a9b229839 |
| 38 | 30 | 9a11a7c3-0ebb-4cb3-b7bc-5e1a9b229839 |
| 4 | 32 | 2b79811e-4443-404d-ac18-e0f6f07e7472 |
| 5 | 32 | 2b79811e-4443-404d-ac18-e0f6f07e7472 |
| 6 | 32 | 2b79811e-4443-404d-ac18-e0f6f07e7472 |
| 31 | 34 | 982f8583-87ad-4c95-b6ec-63950a041c86 |
| 32 | 34 | 982f8583-87ad-4c95-b6ec-63950a041c86 |
| 17 | 36 | 78a73183-5162-4616-9f67-8d60ca72d13b |
| 18 | 36 | 78a73183-5162-4616-9f67-8d60ca72d13b |
| 19 | 36 | 78a73183-5162-4616-9f67-8d60ca72d13b |
| 11 | 38 | 5b92a1b2-b4a7-4270-906e-8ebe109f3904 |
| 12 | 38 | 5b92a1b2-b4a7-4270-906e-8ebe109f3904 |
| 25 | 40 | 83abc594-5892-42ba-bf34-ad87b79042d8 |
| 26 | 40 | 83abc594-5892-42ba-bf34-ad87b79042d8 |
| 57 | 42 | e0e226f1-06e9-4693-937b-f4500cda479e |
| 58 | 42 | e0e226f1-06e9-4693-937b-f4500cda479e |
| 9 | 44 | 465a9a72-7d68-45c3-be41-20f49ec778af |
| 15 | 46 | 6f0cef9a-e4da-46d0-9074-3b8ffdf7c7ba |
| 16 | 46 | 6f0cef9a-e4da-46d0-9074-3b8ffdf7c7ba |
| 59 | 50 | e25510db-a535-4d37-9c10-c53005a6ea42 |
| 60 | 50 | e25510db-a535-4d37-9c10-c53005a6ea42 |
| 47 | 52 | b51d177e-1f01-4406-9cb1-717158fdb433 |
| 48 | 52 | b51d177e-1f01-4406-9cb1-717158fdb433 |
| 49 | 52 | b51d177e-1f01-4406-9cb1-717158fdb433 |
| 3 | 54 | 1bdd39ca-373d-4214-ba18-f32fd37dbd9d |
| 1 | 56 | 06da409b-666d-433e-8dc3-19675eb8f3a7 |
| 2 | 56 | 06da409b-666d-433e-8dc3-19675eb8f3a7 |
| 10 | 60 | 4856c76d-d758-4de6-bd03-0b799f42519f |
| 20 | 66 | 7d1c9514-af5d-48f0-bd68-75b081b805da |
| 21 | 66 | 7d1c9514-af5d-48f0-bd68-75b081b805da |
| 61 | 68 | e97d835b-6406-4205-9344-98f95829d3bd |
| 62 | 68 | e97d835b-6406-4205-9344-98f95829d3bd |
| 7 | 70 | 338c1374-6d7f-42a7-993b-10e36a1828d3 |
| 8 | 70 | 338c1374-6d7f-42a7-993b-10e36a1828d3 |
| 41 | 74 | a997cf3c-bbca-426e-af07-e6a695452e4c |
| 42 | 74 | a997cf3c-bbca-426e-af07-e6a695452e4c |
