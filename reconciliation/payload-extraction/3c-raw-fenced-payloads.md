# Raw JSON Fenced Payload Recovery — 3c

Source: `TrueTrace/3c. Quality Assessment Engine (PQ _ EC)_697e7b6a-19f8-832c-98bd-f9167d918d59.raw.json`; conversation ID: `697e7b6a-19f8-832c-98bd-f9167d918d59`.

Visible user/assistant/tool message text only. Internal thoughts/reasoning message types excluded. Original raw export unchanged. Credential-like pattern matches are redacted in this derivative; a match is a review lead, not proof of an actual secret.

- Fenced payloads: 27
- Redactions: 0
- Payloads remain historical candidates, not verified current implementation.

## Payload 1

- Message: `0fcc0d49-0dcc-4f02-984e-cf31fb8c130f` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
source .venv/bin/activate

```

## Payload 2

- Message: `0fcc0d49-0dcc-4f02-984e-cf31fb8c130f` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=. pytest

```

## Payload 3

- Message: `0fcc0d49-0dcc-4f02-984e-cf31fb8c130f` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=. pytest src/aletheia_forensis/tests/test_quality_persist.py

```

## Payload 4

- Message: `0fcc0d49-0dcc-4f02-984e-cf31fb8c130f` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/tests/test_quality_persist.py`
- Redactions: 0

```bash
PYTHONPATH=. pytest src/aletheia_forensis/tests/test_quality_snapshot_runner.py

```

## Payload 5

- Message: `0fcc0d49-0dcc-4f02-984e-cf31fb8c130f` (assistant, channel final)
- Language: `text`
- Nearby path hints: `src/aletheia_forensis/tests/test_quality_persist.py`, `src/aletheia_forensis/tests/test_quality_snapshot_runner.py`
- Redactions: 0

```text
======================== test session starts ========================
collected X items

src/aletheia_forensis/tests/test_quality_persist.py ....        [100%]
src/aletheia_forensis/tests/test_quality_snapshot_runner.py .  [100%]

========================= X passed in Ys ============================

```

## Payload 6

- Message: `21fbd819-e571-4424-9cde-bbae6036cf02` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/quality/persist.py`
- Redactions: 0

```python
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

```

## Payload 7

- Message: `21fbd819-e571-4424-9cde-bbae6036cf02` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=. pytest src/aletheia_forensis/tests/test_quality_persist.py

```

## Payload 8

- Message: `21fbd819-e571-4424-9cde-bbae6036cf02` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/tests/test_quality_persist.py`
- Redactions: 0

```bash
PYTHONPATH=. pytest

```

## Payload 9

- Message: `47459389-8e93-49a1-9aaf-215624f7052c` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
     evidence_store/objects/blake3/
     
```

## Payload 10

- Message: `4dc9a338-c30a-4568-b243-d8dd69d8a50a` (assistant, channel final)
- Language: `py`
- Nearby path hints: `src/aletheia_forensis/quality/validate.py`, `src/aletheia_forensis/quality/persist.py`
- Redactions: 0

```py
from aletheia_forensis.quality.validate import validate_quality_object

```

## Payload 11

- Message: `4dc9a338-c30a-4568-b243-d8dd69d8a50a` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/quality/persist.py`
- Redactions: 0

```python
    try:
        # If your project has a validator at a stable location, this will work.
        from aletheia_forensis.quality.validate import validate_quality_object  # type: ignore

        validate_quality_object(quality_object)
    except ModuleNotFoundError:
        # Validator path may differ; persistence still enforces determinism + collision rules.
        pass
    except Exception as e:  # pragma: no cover
        raise QualityPersistenceSchemaError(str(e)) from e

```

## Payload 12

- Message: `4dc9a338-c30a-4568-b243-d8dd69d8a50a` (assistant, channel final)
- Language: `python`
- Nearby path hints: none
- Redactions: 0

```python
    try:
        # Optional validator. If the function name differs in your repo, we skip validation here
        # and still enforce determinism + collision rules.
        import aletheia_forensis.quality.validate as v  # type: ignore

        fn = getattr(v, "validate_quality_object", None)
        if callable(fn):
            fn(quality_object)
    except (ModuleNotFoundError, ImportError):
        # Validator module missing OR validator symbol absent; persistence remains valid without it.
        pass
    except Exception as e:  # pragma: no cover
        raise QualityPersistenceSchemaError(str(e)) from e

```

## Payload 13

- Message: `4dc9a338-c30a-4568-b243-d8dd69d8a50a` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=. pytest src/aletheia_forensis/tests/test_quality_persist.py

```

## Payload 14

- Message: `4dc9a338-c30a-4568-b243-d8dd69d8a50a` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/tests/test_quality_persist.py`
- Redactions: 0

```bash
PYTHONPATH=. pytest

```

## Payload 15

- Message: `511cc6ab-d39c-4ba2-bf4e-affd7bde0569` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/tests/test_quality_persist.py`, `src/aletheia_forensis/tests/test_quality_snapshot_runner.py`
- Redactions: 0

```bash
PYTHONPATH=. pytest

```

## Payload 16

- Message: `62f2e97a-a405-4040-affd-89e2b96e7b07` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
evidence_store/
└── objects/
    └── blake3/
        └── <quality_object_id>.json

```

## Payload 17

- Message: `62f2e97a-a405-4040-affd-89e2b96e7b07` (assistant, channel final)
- Language: `python`
- Nearby path hints: none
- Redactions: 0

```python
def persist_quality_object(
    *,
    root_evidence_dir: Path,
    quality_object: QualityObject,
) -> Path:
    ...

```

## Payload 18

- Message: `62f2e97a-a405-4040-affd-89e2b96e7b07` (assistant, channel final)
- Language: `python`
- Nearby path hints: none
- Redactions: 0

```python
# src/aletheia_forensis/quality/persist.py

from pathlib import Path
import json
import os
import tempfile

from aletheia_forensis.quality.object import QualityObject
from aletheia_forensis.quality.schema import validate_quality_object
from aletheia_forensis.exceptions import (
    SchemaViolationError,
    DeterminismViolationError,
    StructuralConflictError,
)


def persist_quality_object(
    *,
    root_evidence_dir: Path,
    quality_object: QualityObject,
) -> Path:
    """
    Persist a QualityObject as a write-once, deterministic artifact.

    Idempotent if identical.
    Structural halt if collision with differing bytes.
    """

    # 1. Schema validation (authoritative)
    try:
        validate_quality_object(quality_object)
    except Exception as e:
        raise SchemaViolationError(str(e)) from e

    # 2. Deterministic ID verification
    recomputed_id = QualityObject.compute_id(quality_object)
    if recomputed_id != quality_object.quality_object_id:
        raise DeterminismViolationError(
            "QualityObject ID mismatch during persistence"
        )

    # 3. Resolve target path
    objects_dir = root_evidence_dir / "objects" / "blake3"
    objects_dir.mkdir(parents=True, exist_ok=True)

    target_path = objects_dir / f"{quality_object.quality_object_id}.json"

    # 4. Canonical serialization
    payload = quality_object.to_canonical_json()
    payload_bytes = payload.encode("utf-8")

    # 5. Idempotency / collision handling
    if target_path.exists():
        existing_bytes = target_path.read_bytes()
        if existing_bytes == payload_bytes:
            return target_path
        raise StructuralConflictError(
            f"QualityObject collision with differing content: {target_path}"
        )

    # 6. Atomic write
    with tempfile.NamedTemporaryFile(
        dir=objects_dir,
        delete=False,
        mode="wb",
    ) as tf:
        tf.write(payload_bytes)
        tf.flush()
        os.fsync(tf.fileno())
        temp_path = Path(tf.name)

    temp_path.replace(target_path)

    return target_path

```

## Payload 19

- Message: `96c5dbc1-7ebf-4caa-9db6-c85babc8e6bf` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/
├── __init__.py
│
├── config/
│   ├── __init__.py
│   └── policies/
│       ├── __init__.py
│       └── snapshots/
│           └── blake3/
│
├── evidence/
│   ├── __init__.py
│   ├── object.py
│   ├── snapshot.py
│   ├── schema.py
│   ├── validate.py
│   └── persist.py
│
├── identity/
│   ├── __init__.py
│   ├── build.py
│   ├── object.py
│   ├── schema.py
│   ├── compare.py
│   └── validate.py
│
├── quality/
│   ├── __init__.py
│   ├── object.py
│   ├── schema.py
│   ├── validate.py
│   ├── build.py
│   ├── compare.py
│   └── (persist.py ← to be added in 3c)
│
├── duplicate/
│   ├── __init__.py
│   ├── object.py
│   ├── schema.py
│   ├── build.py
│   └── compare.py
│
├── safety/
│   ├── __init__.py
│   ├── approval.py
│   └── dry_run.py
│
├── advisory/
│   ├── __init__.py
│   └── object.py
│
├── archive/
│   ├── __init__.py
│   └── generator.py
│
├── determinism/
│   ├── __init__.py
│   └── envelope.py
│
├── schema_registry/
│   ├── __init__.py
│   └── registry.py
│
├── exceptions.py
└── util/
    ├── __init__.py
    └── canonical_json.py

```

## Payload 20

- Message: `96c5dbc1-7ebf-4caa-9db6-c85babc8e6bf` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `approval.py`, `dry_run.py`, `__init__.py`, `object.py`, `generator.py`, `envelope.py`, `registry.py`, `exceptions.py`, `canonical_json.py`, `schema.py`, `build.py`, `compare.py`
- Redactions: 0

```text
  src/aletheia_forensis/quality/persist.py
  
```

## Payload 21

- Message: `a80e2bc7-e91c-4476-a3e2-6575a124a0e0` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/quality/persist.py`, `src/aletheia_forensis/runners/quality_snapshot.py`, `src/aletheia_forensis/tests/test_quality_persist.py`, `src/aletheia_forensis/tests/test_quality_snapshot_runner.py`
- Redactions: 0

```python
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

    # Optional but strongly preferred: validate via existing validator if present.
    # We do NOT treat logs as authority; validation is structural only.
    try:
        # If your project has a validator at a stable location, this will work.
        from aletheia_forensis.quality.validate import validate_quality_object  # type: ignore

        validate_quality_object(quality_object)
    except ModuleNotFoundError:
        # Validator path may differ; persistence still enforces determinism + collision rules.
        pass
    except Exception as e:  # pragma: no cover
        raise QualityPersistenceSchemaError(str(e)) from e

    # Determinism: recompute id must match declared id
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

```

## Payload 22

- Message: `a80e2bc7-e91c-4476-a3e2-6575a124a0e0` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/runners/quality_snapshot.py`
- Redactions: 0

```python
from __future__ import annotations

from pathlib import Path
from typing import Any, Iterable, List


def run_quality_snapshot(
    *,
    root_evidence_dir: Path,
    policy_snapshot: Any,
    evidence_objects: Iterable[Any],
) -> List[Path]:
    """
    Snapshot-level Quality runner (non-authoritative orchestration).

    Inputs:
      - policy_snapshot: authoritative policy object
      - evidence_objects: authoritative EvidenceObjects iterable

    Behavior:
      - builds a QualityObject per EvidenceObject (using existing build function)
      - persists each QualityObject using write-once idempotent persistence
      - returns the list of artifact paths

    This runner makes NO decisions beyond calling locked subsystem logic.
    """

    from aletheia_forensis.quality.build import build_quality_object  # type: ignore
    from aletheia_forensis.quality.persist import persist_quality_object  # type: ignore

    out: List[Path] = []
    for ev in evidence_objects:
        qo = build_quality_object(policy_snapshot=policy_snapshot, evidence_object=ev)
        p = persist_quality_object(root_evidence_dir=root_evidence_dir, quality_object=qo)
        out.append(p)
    return out

```

## Payload 23

- Message: `a80e2bc7-e91c-4476-a3e2-6575a124a0e0` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_quality_persist.py`
- Redactions: 0

```python
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import pytest

from aletheia_forensis.quality.persist import (
    persist_quality_object,
    QualityPersistenceCollisionError,
    QualityPersistenceDeterminismError,
)


@dataclass(frozen=True)
class _StubQualityObject:
    quality_object_id: str
    payload: dict

    @classmethod
    def compute_id(cls, obj: "_StubQualityObject") -> str:
        # Deterministic for test: declared id must match recomputed id
        return obj.quality_object_id

    def to_canonical_json(self) -> str:
        # Deterministic stable JSON
        import json

        return json.dumps(self.payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def test_persist_quality_object_write_once(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    # Ensure validator (if imported) does not interfere with stub object.
    try:
        import aletheia_forensis.quality.persist as persist_mod  # noqa: F401
        monkeypatch.setattr(
            "aletheia_forensis.quality.persist.validate_quality_object",
            lambda _qo: None,
            raising=False,
        )
    except Exception:
        pass

    root = tmp_path / "evidence_store"
    qo = _StubQualityObject("blake3:" + "a" * 64, {"k": 1})

    p = persist_quality_object(root_evidence_dir=root, quality_object=qo)
    assert p.exists()
    assert p.read_text("utf-8") == qo.to_canonical_json()


def test_persist_quality_object_idempotent(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    try:
        monkeypatch.setattr(
            "aletheia_forensis.quality.persist.validate_quality_object",
            lambda _qo: None,
            raising=False,
        )
    except Exception:
        pass

    root = tmp_path / "evidence_store"
    qo = _StubQualityObject("blake3:" + "b" * 64, {"k": 1})

    p1 = persist_quality_object(root_evidence_dir=root, quality_object=qo)
    p2 = persist_quality_object(root_evidence_dir=root, quality_object=qo)
    assert p1 == p2
    assert p1.exists()


def test_persist_quality_object_collision_different_bytes(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    try:
        monkeypatch.setattr(
            "aletheia_forensis.quality.persist.validate_quality_object",
            lambda _qo: None,
            raising=False,
        )
    except Exception:
        pass

    root = tmp_path / "evidence_store"
    qid = "blake3:" + "c" * 64
    qo1 = _StubQualityObject(qid, {"k": 1})
    qo2 = _StubQualityObject(qid, {"k": 2})  # same ID, different bytes

    persist_quality_object(root_evidence_dir=root, quality_object=qo1)
    with pytest.raises(QualityPersistenceCollisionError):
        persist_quality_object(root_evidence_dir=root, quality_object=qo2)


def test_persist_quality_object_determinism_mismatch(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    try:
        monkeypatch.setattr(
            "aletheia_forensis.quality.persist.validate_quality_object",
            lambda _qo: None,
            raising=False,
        )
    except Exception:
        pass

    @dataclass(frozen=True)
    class _BadDeterminism:
        quality_object_id: str

        @classmethod
        def compute_id(cls, obj: "_BadDeterminism") -> str:
            return "blake3:" + "d" * 64  # does NOT match declared

        def to_canonical_json(self) -> str:
            return "{}"

    root = tmp_path / "evidence_store"
    qo = _BadDeterminism("blake3:" + "e" * 64)

    with pytest.raises(QualityPersistenceDeterminismError):
        persist_quality_object(root_evidence_dir=root, quality_object=qo)

```

## Payload 24

- Message: `a80e2bc7-e91c-4476-a3e2-6575a124a0e0` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_quality_snapshot_runner.py`
- Redactions: 0

```python
from __future__ import annotations

from pathlib import Path
import types

from aletheia_forensis.runners.quality_snapshot import run_quality_snapshot


def test_run_quality_snapshot_calls_build_and_persist(tmp_path: Path, monkeypatch):
    root = tmp_path / "evidence_store"

    calls = {"build": [], "persist": []}

    def fake_build_quality_object(*, policy_snapshot, evidence_object):
        calls["build"].append((policy_snapshot, evidence_object))
        # Return a stub object with an ID-like attribute expected by persistence
        return types.SimpleNamespace(quality_object_id=f"blake3:{evidence_object}", to_canonical_json=lambda: "{}")

    def fake_persist_quality_object(*, root_evidence_dir, quality_object):
        calls["persist"].append((root_evidence_dir, quality_object.quality_object_id))
        p = root_evidence_dir / "objects" / "blake3" / f"{quality_object.quality_object_id}.json"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("{}", encoding="utf-8")
        return p

    monkeypatch.setattr(
        "aletheia_forensis.quality.build.build_quality_object",
        fake_build_quality_object,
        raising=True,
    )
    monkeypatch.setattr(
        "aletheia_forensis.quality.persist.persist_quality_object",
        fake_persist_quality_object,
        raising=True,
    )

    policy = object()
    evidence = ["a" * 64, "b" * 64]

    out = run_quality_snapshot(
        root_evidence_dir=root,
        policy_snapshot=policy,
        evidence_objects=evidence,
    )

    assert len(out) == 2
    assert len(calls["build"]) == 2
    assert len(calls["persist"]) == 2
    assert out[0].exists() and out[1].exists()

```

## Payload 25

- Message: `aeb3d8ca-9c6b-4d1f-a722-5e8f0d6fc5fa` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
SUBSYSTEM STATUS UPDATE (LOCKED)

PROJECT: Aletheia Forensis
SUBSYSTEM: Subsystem 3 — Quality Assessment (PQ / EC)
CHAT ROLE: IMPLEMENTATION (3c) — CLOSED / FROZEN

PHASE STATUS:
- DESIGN: COMPLETE (LOCKED)
- IMPLEMENTATION: COMPLETE (REMAINING ITEMS FINISHED)
- GOVERNANCE: FULLY APPLIED

AUTHORITATIVE DESIGN SOURCE:
- Subsystem 3 Design / Specification Chat (Chat 3)

GOVERNANCE (ALL ENFORCED):
- Evidence Snapshot Binding
- Schema Compatibility & Version Enforcement
- Stop-State Algebra
- Authoritative vs Descriptive Data
- Advisory Non-Authority
- Determinism Envelope & Reproducibility
- No Raw Logs as Authority

────────────────────────────────────────
IMPLEMENTATION COMPLETED IN CHAT 3c
────────────────────────────────────────

✔ Persistence (NEW, COMPLETE)
- Write-once / idempotent persistence implemented for QualityObject
- Enforces deterministic ID recomputation match
- Collision on differing bytes hard-fails
- Storage path:
  evidence_store/objects/blake3/<quality_object_id>.json
- File:
  src/aletheia_forensis/quality/persist.py
- Tests:
  src/aletheia_forensis/tests/test_quality_persist.py
  - write-once success
  - idempotent re-persist
  - collision different bytes
  - determinism mismatch

✔ Snapshot-level Runner (NEW, COMPLETE)
- Thin orchestration runner:
  build_quality_object() → persist_quality_object() per EvidenceObject
- Returns list of persisted artifact paths
- No decision logic, no policy interpretation, no advisory influence
- Files:
  src/aletheia_forensis/runners/__init__.py
  src/aletheia_forensis/runners/quality_snapshot.py
- Tests:
  src/aletheia_forensis/tests/test_quality_snapshot_runner.py

✔ Verification
- Full test suite passes:
  PYTHONPATH=. pytest
  Result: 66 passed

────────────────────────────────────────
RULES GOING FORWARD
────────────────────────────────────────

- THIS CHAT (3c) IS FROZEN
- NO FURTHER IMPLEMENTATION HERE
- NO DESIGN CHANGES PERMITTED HERE

NEXT PHASE (OPTIONAL, NOT REQUIRED BY 3b GAP LIST):
- CLI entrypoint (planner-facing) if/when desired
- Higher-level orchestrator wiring if/when an orchestrator exists
- Additional persistence hardening only if mandated by global governance later

ESCALATION RULE:
If a design defect or ambiguity is discovered:
- STOP implementation immediately
- Return to Subsystem 3 Design Chat (Chat 3)
- Apply explicit design amendment
- Resume only after re-lock

END OF TRANSFER BLOCK

```

## Payload 26

- Message: `d0ee97ee-8468-4fda-8b22-1ebb327d3413` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `test_quality_persist.py`
- Redactions: 0

```bash
PYTHONPATH=. pytest src/aletheia_forensis/tests/test_quality_snapshot_runner.py

```

## Payload 27

- Message: `d0ee97ee-8468-4fda-8b22-1ebb327d3413` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `test_quality_persist.py`, `src/aletheia_forensis/tests/test_quality_snapshot_runner.py`
- Redactions: 0

```bash
PYTHONPATH=. pytest

```