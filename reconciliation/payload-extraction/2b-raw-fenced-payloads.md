# Raw JSON Fenced Payload Recovery — 2b

Source: `TrueTrace/2b. Identity Resolution & Cut Logic_697e2fcc-9d90-8332-9c6c-a217cd677a5b.raw.json`; conversation ID: `697e2fcc-9d90-8332-9c6c-a217cd677a5b`.

Visible user/assistant/tool message text only. Internal thoughts/reasoning message types excluded. Original raw export unchanged. Credential-like pattern matches are redacted in this derivative; a match is a review lead, not proof of an actual secret.

- Fenced payloads: 75
- Redactions: 0
- Payloads remain historical candidates, not verified current implementation.

## Payload 1

- Message: `01c78c2b-8404-4976-b092-6944c1bda765` (assistant, channel final)
- Language: `python`
- Nearby path hints: none
- Redactions: 0

```python
obj["identity_object_id"] = derive_identity_object_id(obj)

```

## Payload 2

- Message: `01c78c2b-8404-4976-b092-6944c1bda765` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_identity_object_invariants.py`
- Redactions: 0

```python
import copy
import pytest

from aletheia_forensis.identity.object import (
    validate_identity_object,
    IdentityInvariantViolation,
)
from aletheia_forensis.identity.ids import (
    derive_identity_object_id,
    IDENTITY_OBJECT_SCHEMA_V1,
)


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def _base_identity_object() -> dict:
    """
    Return a minimal, schema-valid IdentityObject suitable for invariant tests.
    identity_object_id is intentionally a placeholder and must be set per test.
    """
    return {
        "schema_version": IDENTITY_OBJECT_SCHEMA_V1,
        "identity_object_id": "PLACEHOLDER",
        "identity_id": _fake_id("2"),
        "identity_decision_id": _fake_id("3"),
        "file_id": _fake_id("a"),
        "evidence_snapshot_id": _fake_id("b"),
        "policy_snapshot_id": _fake_id("c"),
        "stop_state": "UNKNOWN",
        "identity_confidence": "UNKNOWN",
        "safe_for_action": "NOT_SAFE_FOR_ACTION",
        "identity_components": {
            "title": "Alien",
            "release_year": 1979,
            "cut_descriptor_id": "UNKNOWN",
        },
        "cut_descriptor_id": "UNKNOWN",
        "evidence_ids": [_fake_id("e")],
        "evidence_gap_ids": [],
        "determinism_envelope": {
            "file_id": _fake_id("a"),
            "extractors": [
                {
                    "binary_hash": _fake_id("f"),
                    "config_hash": _fake_id("0"),
                }
            ],
            "schema_versions": {"IdentityObjectSchema": "1.0"},
            "policy_snapshot_id": _fake_id("c"),
            "evidence_snapshot_id": _fake_id("b"),
            "model_hash": "NONE",
            "advisory_retrieval_set_id": "NONE",
        },
        "citations": [
            {
                "evidence_id": _fake_id("e"),
                "probe_id_or_claim_type": "x",
            }
        ],
        "rejected_hypotheses": [],
        "created_at": "2026-01-31T00:00:00Z",
    }


def _derive_identity_object_id_from_material(obj: dict) -> str:
    """
    Helper used ONLY in tests:
    derive identity_object_id from the correct material
    (identity_object_id excluded).
    """
    material = copy.deepcopy(obj)
    material.pop("identity_object_id")
    return derive_identity_object_id(material)


def test_identity_object_passes_when_declared_id_matches_derived():
    obj = _base_identity_object()

    obj["identity_object_id"] = _derive_identity_object_id_from_material(obj)

    validated = validate_identity_object(obj)

    assert validated == obj
    assert validated is not obj


def test_identity_object_fails_when_declared_id_is_incorrect():
    obj = _base_identity_object()
    obj["identity_object_id"] = _fake_id("x")

    with pytest.raises(IdentityInvariantViolation):
        validate_identity_object(obj)


def test_identity_object_fails_if_identity_object_id_missing():
    obj = _base_identity_object()
    obj.pop("identity_object_id")

    with pytest.raises(IdentityInvariantViolation):
        validate_identity_object(obj)


def test_identity_object_fails_if_identity_object_id_not_string():
    obj = _base_identity_object()
    obj["identity_object_id"] = 12345

    with pytest.raises(IdentityInvariantViolation):
        validate_identity_object(obj)


def test_identity_object_fails_if_material_changes_after_id_derivation():
    obj = _base_identity_object()
    obj["identity_object_id"] = _derive_identity_object_id_from_material(obj)

    mutated = copy.deepcopy(obj)
    mutated["identity_components"]["release_year"] = 1980

    with pytest.raises(IdentityInvariantViolation):
        validate_identity_object(mutated)

```

## Payload 3

- Message: `01c78c2b-8404-4976-b092-6944c1bda765` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q

```

## Payload 4

- Message: `2957a2e7-4182-4c24-8aa3-b65ff33103e3` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/schema/schemas/identity_object.schema.json`
- Redactions: 0

```bash
sed -n '95,120p' src/aletheia_forensis/schema/schemas/identity_object.schema.json

```

## Payload 5

- Message: `3981a7ac-a68d-40a5-a7a0-3841fec9eab7` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/schemas/identity_object.schema.json`
- Redactions: 0

```python
schema = _load_schema("identity_object.schema.json")

```

## Payload 6

- Message: `3981a7ac-a68d-40a5-a7a0-3841fec9eab7` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/schemas/identity_object.schema.json`, `identity_object.schema.json`
- Redactions: 0

```bash
rg -n "identity_object.schema.json"

```

## Payload 7

- Message: `3981a7ac-a68d-40a5-a7a0-3841fec9eab7` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/schemas/identity_object.schema.json`, `identity_object.schema.json`
- Redactions: 0

```bash
find . -name "identity_object.schema.json"

```

## Payload 8

- Message: `3981a7ac-a68d-40a5-a7a0-3841fec9eab7` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `ntity_object.schema.json`, `identity_object.schema.json`
- Redactions: 0

```text
config/schemas/identity_object.schema.json
schemas/identity_object.schema.json
src/aletheia_forensis/schema/identity_object.schema.json
config/policies/schemas/identity_object.schema.json

```

## Payload 9

- Message: `3981a7ac-a68d-40a5-a7a0-3841fec9eab7` (assistant, channel final)
- Language: `text`
- Nearby path hints: `identity_object.schema.json`, `config/schemas/identity_object.schema.json`, `schemas/identity_object.schema.json`, `src/aletheia_forensis/schema/identity_object.schema.json`, `config/policies/schemas/identity_object.schema.json`
- Redactions: 0

```text
config/schemas/identity_object.schema.json

```

## Payload 10

- Message: `3981a7ac-a68d-40a5-a7a0-3841fec9eab7` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `identity_object.schema.json`, `config/schemas/identity_object.schema.json`, `schemas/identity_object.schema.json`, `src/aletheia_forensis/schema/identity_object.schema.json`, `config/policies/schemas/identity_object.schema.json`
- Redactions: 0

```bash
rg -n '"UNKNOWN"' config/schemas/identity_object.schema.json
rg -n '"oneOf"'  config/schemas/identity_object.schema.json

```

## Payload 11

- Message: `3981a7ac-a68d-40a5-a7a0-3841fec9eab7` (assistant, channel final)
- Language: `json`
- Nearby path hints: `config/schemas/identity_object.schema.json`, `schemas/identity_object.schema.json`, `src/aletheia_forensis/schema/identity_object.schema.json`, `config/policies/schemas/identity_object.schema.json`
- Redactions: 0

```json
"oneOf": [
  { "type": "string", "enum": ["UNKNOWN"] },
  { "type": "string" }
]

```

## Payload 12

- Message: `3981a7ac-a68d-40a5-a7a0-3841fec9eab7` (assistant, channel final)
- Language: `json`
- Nearby path hints: `src/aletheia_forensis/schema/identity_object.schema.json`, `config/policies/schemas/identity_object.schema.json`, `config/schemas/identity_object.schema.json`
- Redactions: 0

```json
"oneOf": [
  { "enum": ["UNKNOWN"] },
  { "pattern": "^blake3:" }
]

```

## Payload 13

- Message: `3981a7ac-a68d-40a5-a7a0-3841fec9eab7` (assistant, channel final)
- Language: `json`
- Nearby path hints: `config/schemas/identity_object.schema.json`
- Redactions: 0

```json
"oneOf": [
  { "type": "string", "enum": ["UNKNOWN"] },
  { "type": "string", "not": { "enum": ["UNKNOWN"] } }
]

```

## Payload 14

- Message: `3981a7ac-a68d-40a5-a7a0-3841fec9eab7` (assistant, channel final)
- Language: `json`
- Nearby path hints: `hemas/identity_object.schema.json`
- Redactions: 0

```json
"oneOf": [
  { "type": "string", "enum": ["UNKNOWN"] },
  {
    "type": "string",
    "pattern": "^blake3:[0-9a-f]{64}$",
    "not": { "enum": ["UNKNOWN"] }
  }
]

```

## Payload 15

- Message: `3981a7ac-a68d-40a5-a7a0-3841fec9eab7` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q

```

## Payload 16

- Message: `3db0461f-a8dd-4ade-b6a3-69efd91a65fa` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
tree -a -L 5 src/aletheia_forensis

```

## Payload 17

- Message: `3db0461f-a8dd-4ade-b6a3-69efd91a65fa` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
tree -a -L 6 .

```

## Payload 18

- Message: `4a49a7b4-b942-46f8-9f39-e4a980ba47f7` (assistant, channel final)
- Language: `json`
- Nearby path hints: `src/aletheia_forensis/schema/schemas/identity_object.schema.json`
- Redactions: 0

```json
        "cut_descriptor_id": {
          "oneOf": [
            { "type": "string" },
            { "type": "string", "enum": ["UNKNOWN"] }
          ]
        }

```

## Payload 19

- Message: `4a49a7b4-b942-46f8-9f39-e4a980ba47f7` (assistant, channel final)
- Language: `json`
- Nearby path hints: `src/aletheia_forensis/schema/schemas/identity_object.schema.json`
- Redactions: 0

```json
        "cut_descriptor_id": {
          "oneOf": [
            { "type": "string", "not": { "enum": ["UNKNOWN"] } },
            { "type": "string", "enum": ["UNKNOWN"] }
          ]
        }

```

## Payload 20

- Message: `4a49a7b4-b942-46f8-9f39-e4a980ba47f7` (assistant, channel final)
- Language: `json`
- Nearby path hints: none
- Redactions: 0

```json
    "evidence_ids": {
      "type": "array",
      "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
      "minItems": 1
    },

```

## Payload 21

- Message: `4a49a7b4-b942-46f8-9f39-e4a980ba47f7` (assistant, channel final)
- Language: `json`
- Nearby path hints: none
- Redactions: 0

```json
    "evidence_ids": {
      "type": "array",
      "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
      "minItems": 1
    },

```

## Payload 22

- Message: `4e9ff437-839f-4d5e-a4d1-6381fc4420c4` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/identity/ids.py`
- Redactions: 0

```python
from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any, Mapping

from blake3 import blake3


# ---------------------------------------------------------------------
# Supported schema versions (hard fail on anything else)
# ---------------------------------------------------------------------

IDENTITY_OBJECT_SCHEMA_V1 = "IdentityObjectSchema:1.0"
CUT_DESCRIPTOR_SCHEMA_V1 = "CutDescriptorSchema:1.0"

SUPPORTED_IDENTITY_OBJECT_SCHEMA_VERSIONS = {IDENTITY_OBJECT_SCHEMA_V1}
SUPPORTED_CUT_DESCRIPTOR_SCHEMA_VERSIONS = {CUT_DESCRIPTOR_SCHEMA_V1}


# ---------------------------------------------------------------------
# Errors
# ---------------------------------------------------------------------

@dataclass(frozen=True)
class UnsupportedSchemaVersionError(ValueError):
    schema_version: str
    supported: tuple[str, ...]

    def __str__(self) -> str:
        return (
            f"Unsupported schema_version: {self.schema_version!r}. "
            f"Supported: {list(self.supported)!r}"
        )


@dataclass(frozen=True)
class InvalidObjectError(TypeError):
    message: str

    def __str__(self) -> str:
        return self.message


# ---------------------------------------------------------------------
# Canonicalization + hashing
# ---------------------------------------------------------------------

def _canonical_json_bytes(obj: Any) -> bytes:
    """
    Deterministic canonical JSON bytes:
    - sort_keys ensures stable map ordering
    - separators removes whitespace
    - ensure_ascii=False preserves unicode deterministically in UTF-8
    """
    s = json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return s.encode("utf-8")


def _blake3_id(data: bytes) -> str:
    return "blake3:" + blake3(data).hexdigest()


def _require_mapping(x: Any, *, what: str) -> Mapping[str, Any]:
    if not isinstance(x, Mapping):
        raise InvalidObjectError(f"{what} must be a Mapping[str, Any], got {type(x).__name__}")
    return x


def _require_schema_version(m: Mapping[str, Any], *, supported: set[str], what: str) -> str:
    sv = m.get("schema_version")
    if not isinstance(sv, str):
        raise InvalidObjectError(f"{what} missing required 'schema_version' (string)")
    if sv not in supported:
        raise UnsupportedSchemaVersionError(schema_version=sv, supported=tuple(sorted(supported)))
    return sv


# ---------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------

def derive_cut_descriptor_id(cut_descriptor: Mapping[str, Any]) -> str:
    """
    Deterministic ID for a CutDescriptor artifact.
    Uses the entire CutDescriptor mapping as authoritative material.
    """
    m = _require_mapping(cut_descriptor, what="cut_descriptor")
    _require_schema_version(m, supported=SUPPORTED_CUT_DESCRIPTOR_SCHEMA_VERSIONS, what="cut_descriptor")

    material = _canonical_json_bytes(m)
    return _blake3_id(material)


def derive_identity_object_id(identity_object: Mapping[str, Any]) -> str:
    """
    Deterministic ID for an IdentityObject artifact.
    Uses the entire IdentityObject mapping as authoritative material.
    """
    m = _require_mapping(identity_object, what="identity_object")
    _require_schema_version(m, supported=SUPPORTED_IDENTITY_OBJECT_SCHEMA_VERSIONS, what="identity_object")

    material = _canonical_json_bytes(m)
    return _blake3_id(material)

```

## Payload 23

- Message: `51f2e1f7-0d48-4193-aa0b-c690913d8eab` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/identity/object.py

```

## Payload 24

- Message: `62933281-5922-4711-ace5-ddfd91d624b5` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/identity/build.py

```

## Payload 25

- Message: `62933281-5922-4711-ace5-ddfd91d624b5` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/identity/build.py`, `evidence/object.py`, `snapshot.py`
- Redactions: 0

```python
from __future__ import annotations

import copy
from typing import Mapping, Any

from aletheia_forensis.identity.ids import (
    derive_identity_object_id,
    IDENTITY_OBJECT_SCHEMA_V1,
)
from aletheia_forensis.identity.object import (
    validate_identity_object,
    IdentityInvariantViolation,
)
from aletheia_forensis.identity.ids import InvalidObjectError


def build_identity_object(material: Mapping[str, Any]) -> Mapping[str, Any]:
    """
    Construct a validated IdentityObject from authoritative material fields.

    Rules (LOCKED):
    - Caller MUST NOT provide identity_object_id
    - identity_object_id is derived deterministically
    - Returned artifact is schema-valid and invariant-checked
    - Input material is not mutated

    This function:
    - derives identity_object_id
    - inserts it
    - validates invariants
    - returns a defensive copy

    This function does NOT:
    - infer identity
    - apply policy logic
    - consult advisory data
    """

    if not isinstance(material, Mapping):
        raise InvalidObjectError(
            f"material must be a Mapping[str, Any], got {type(material).__name__}"
        )

    if "identity_object_id" in material:
        raise IdentityInvariantViolation(
            "identity_object_id must not be supplied by caller"
        )

    obj = copy.deepcopy(material)

    # Enforce schema version presence (do not guess)
    if obj.get("schema_version") != IDENTITY_OBJECT_SCHEMA_V1:
        raise IdentityInvariantViolation(
            f"schema_version must be {IDENTITY_OBJECT_SCHEMA_V1!r}"
        )

    # ------------------------------------------------------------------
    # Derive identity_object_id from material (self excluded by design)
    # ------------------------------------------------------------------
    derived_id = derive_identity_object_id(obj)
    obj["identity_object_id"] = derived_id

    # Validate invariants and return a defensive copy
    return validate_identity_object(obj)

```

## Payload 26

- Message: `70d049d2-f5a5-45ed-abf3-d9787b0ccdce` (assistant, channel final)
- Language: `python`
- Nearby path hints: `test_identity_ids.py`
- Redactions: 0

```python
import copy
import re
import pytest

from aletheia_forensis.identity.ids import (
    derive_cut_descriptor_id,
    derive_identity_object_id,
    UnsupportedSchemaVersionError,
    InvalidObjectError,
    CUT_DESCRIPTOR_SCHEMA_V1,
    IDENTITY_OBJECT_SCHEMA_V1,
)


_BLAKE3_RE = re.compile(r"^blake3:[0-9a-f]{64}$")


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def test_cut_descriptor_id_is_deterministic_and_format_valid():
    cd = {
        "schema_version": CUT_DESCRIPTOR_SCHEMA_V1,
        "cut_name": "Theatrical",
        "cut_notes": "Original release cut",
    }

    a = derive_cut_descriptor_id(cd)
    b = derive_cut_descriptor_id(cd)

    assert a == b
    assert _BLAKE3_RE.match(a)


def test_cut_descriptor_id_key_order_does_not_matter():
    cd1 = {
        "schema_version": CUT_DESCRIPTOR_SCHEMA_V1,
        "cut_name": "Director's Cut",
        "cut_notes": "Longer",
    }
    cd2 = {
        "cut_notes": "Longer",
        "cut_name": "Director's Cut",
        "schema_version": CUT_DESCRIPTOR_SCHEMA_V1,
    }

    assert derive_cut_descriptor_id(cd1) == derive_cut_descriptor_id(cd2)


def test_cut_descriptor_id_changes_when_material_changes():
    cd = {
        "schema_version": CUT_DESCRIPTOR_SCHEMA_V1,
        "cut_name": "Theatrical",
        "cut_notes": "Original",
    }
    cd2 = copy.deepcopy(cd)
    cd2["cut_notes"] = "Original release"

    assert derive_cut_descriptor_id(cd) != derive_cut_descriptor_id(cd2)


def test_identity_object_id_is_deterministic_and_format_valid():
    ident = {
        "schema_version": IDENTITY_OBJECT_SCHEMA_V1,
        "identity_object_id": _fake_id("1"),
        "identity_id": _fake_id("2"),
        "identity_decision_id": _fake_id("3"),
        "file_id": _fake_id("a"),
        "evidence_snapshot_id": _fake_id("b"),
        "policy_snapshot_id": _fake_id("c"),
        "stop_state": "UNKNOWN",
        "identity_confidence": "UNKNOWN",
        "safe_for_action": "NOT_SAFE_FOR_ACTION",
        "identity_components": {
            "title": "Alien",
            "release_year": 1979,
            "cut_descriptor_id": "UNKNOWN",
        },
        "cut_descriptor_id": "UNKNOWN",
        "evidence_ids": [_fake_id("e")],
        "evidence_gap_ids": [],
        "determinism_envelope": {
            "file_id": _fake_id("a"),
            "extractors": [{"binary_hash": _fake_id("f"), "config_hash": _fake_id("0")}],
            "schema_versions": {"IdentityObjectSchema": "1.0"},
            "policy_snapshot_id": _fake_id("c"),
            "evidence_snapshot_id": _fake_id("b"),
            "model_hash": "NONE",
            "advisory_retrieval_set_id": "NONE",
        },
        "citations": [{"evidence_id": _fake_id("e"), "probe_id_or_claim_type": "x"}],
        "rejected_hypotheses": [],
        "created_at": "2026-01-31T00:00:00Z",
    }

    a = derive_identity_object_id(ident)
    b = derive_identity_object_id(ident)

    assert a == b
    assert _BLAKE3_RE.match(a)


def test_identity_object_id_key_order_does_not_matter_deep():
    ident1 = {
        "schema_version": IDENTITY_OBJECT_SCHEMA_V1,
        "identity_object_id": _fake_id("1"),
        "identity_id": _fake_id("2"),
        "identity_decision_id": _fake_id("3"),
        "file_id": _fake_id("a"),
        "evidence_snapshot_id": _fake_id("b"),
        "policy_snapshot_id": _fake_id("c"),
        "stop_state": "UNKNOWN",
        "identity_confidence": "UNKNOWN",
        "safe_for_action": "NOT_SAFE_FOR_ACTION",
        "identity_components": {
            "title": "Alien",
            "release_year": 1979,
            "cut_descriptor_id": "UNKNOWN",
        },
        "cut_descriptor_id": "UNKNOWN",
        "evidence_ids": [_fake_id("e")],
        "evidence_gap_ids": [],
        "determinism_envelope": {
            "file_id": _fake_id("a"),
            "extractors": [{"binary_hash": _fake_id("f"), "config_hash": _fake_id("0")}],
            "schema_versions": {"IdentityObjectSchema": "1.0"},
            "policy_snapshot_id": _fake_id("c"),
            "evidence_snapshot_id": _fake_id("b"),
            "model_hash": "NONE",
            "advisory_retrieval_set_id": "NONE",
        },
        "citations": [{"evidence_id": _fake_id("e"), "probe_id_or_claim_type": "x"}],
        "rejected_hypotheses": [],
        "created_at": "2026-01-31T00:00:00Z",
    }

    # Same content, different insertion orders at multiple levels
    ident2 = {
        "created_at": "2026-01-31T00:00:00Z",
        "rejected_hypotheses": [],
        "citations": [{"probe_id_or_claim_type": "x", "evidence_id": _fake_id("e")}],
        "determinism_envelope": {
            "advisory_retrieval_set_id": "NONE",
            "model_hash": "NONE",
            "evidence_snapshot_id": _fake_id("b"),
            "policy_snapshot_id": _fake_id("c"),
            "schema_versions": {"IdentityObjectSchema": "1.0"},
            "extractors": [{"config_hash": _fake_id("0"), "binary_hash": _fake_id("f")}],
            "file_id": _fake_id("a"),
        },
        "evidence_gap_ids": [],
        "evidence_ids": [_fake_id("e")],
        "cut_descriptor_id": "UNKNOWN",
        "identity_components": {
            "cut_descriptor_id": "UNKNOWN",
            "release_year": 1979,
            "title": "Alien",
        },
        "safe_for_action": "NOT_SAFE_FOR_ACTION",
        "identity_confidence": "UNKNOWN",
        "stop_state": "UNKNOWN",
        "policy_snapshot_id": _fake_id("c"),
        "evidence_snapshot_id": _fake_id("b"),
        "file_id": _fake_id("a"),
        "identity_decision_id": _fake_id("3"),
        "identity_id": _fake_id("2"),
        "identity_object_id": _fake_id("1"),
        "schema_version": IDENTITY_OBJECT_SCHEMA_V1,
    }

    assert derive_identity_object_id(ident1) == derive_identity_object_id(ident2)


def test_identity_object_id_changes_when_any_material_field_changes():
    ident = {
        "schema_version": IDENTITY_OBJECT_SCHEMA_V1,
        "identity_object_id": _fake_id("1"),
        "identity_id": _fake_id("2"),
        "identity_decision_id": _fake_id("3"),
        "file_id": _fake_id("a"),
        "evidence_snapshot_id": _fake_id("b"),
        "policy_snapshot_id": _fake_id("c"),
        "stop_state": "UNKNOWN",
        "identity_confidence": "UNKNOWN",
        "safe_for_action": "NOT_SAFE_FOR_ACTION",
        "identity_components": {
            "title": "Alien",
            "release_year": 1979,
            "cut_descriptor_id": "UNKNOWN",
        },
        "cut_descriptor_id": "UNKNOWN",
        "evidence_ids": [_fake_id("e")],
        "evidence_gap_ids": [],
        "determinism_envelope": {
            "file_id": _fake_id("a"),
            "extractors": [{"binary_hash": _fake_id("f"), "config_hash": _fake_id("0")}],
            "schema_versions": {"IdentityObjectSchema": "1.0"},
            "policy_snapshot_id": _fake_id("c"),
            "evidence_snapshot_id": _fake_id("b"),
            "model_hash": "NONE",
            "advisory_retrieval_set_id": "NONE",
        },
        "citations": [{"evidence_id": _fake_id("e"), "probe_id_or_claim_type": "x"}],
        "rejected_hypotheses": [],
        "created_at": "2026-01-31T00:00:00Z",
    }

    ident2 = copy.deepcopy(ident)
    ident2["identity_components"]["release_year"] = 1980

    assert derive_identity_object_id(ident) != derive_identity_object_id(ident2)


def test_hard_fail_on_unsupported_schema_versions():
    cd = {"schema_version": "CutDescriptorSchema:999", "cut_name": "X", "cut_notes": ""}
    with pytest.raises(UnsupportedSchemaVersionError):
        derive_cut_descriptor_id(cd)

    ident = {"schema_version": "IdentityObjectSchema:999"}
    with pytest.raises(UnsupportedSchemaVersionError):
        derive_identity_object_id(ident)


def test_hard_fail_on_non_mapping_inputs():
    with pytest.raises(InvalidObjectError):
        derive_cut_descriptor_id(["not", "a", "mapping"])

    with pytest.raises(InvalidObjectError):
        derive_identity_object_id("not a mapping")

```

## Payload 27

- Message: `70d049d2-f5a5-45ed-abf3-d9787b0ccdce` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q

```

## Payload 28

- Message: `84f0197d-48e0-4289-b372-44b42a07ecae` (assistant, channel final)
- Language: `json`
- Nearby path hints: `identity/ids.py`
- Redactions: 0

```json
"oneOf": [
  { "type": "string", "enum": ["UNKNOWN"] },
  { "type": "string" }
]

```

## Payload 29

- Message: `84f0197d-48e0-4289-b372-44b42a07ecae` (assistant, channel final)
- Language: `json`
- Nearby path hints: none
- Redactions: 0

```json
"oneOf": [
  { "type": "string", "enum": ["UNKNOWN"] },
  { "type": "string" }
]

```

## Payload 30

- Message: `84f0197d-48e0-4289-b372-44b42a07ecae` (assistant, channel final)
- Language: `json`
- Nearby path hints: none
- Redactions: 0

```json
"oneOf": [
  { "type": "string", "enum": ["UNKNOWN"] },
  { "type": "string", "not": { "enum": ["UNKNOWN"] } }
]

```

## Payload 31

- Message: `84f0197d-48e0-4289-b372-44b42a07ecae` (assistant, channel final)
- Language: `json`
- Nearby path hints: none
- Redactions: 0

```json
{ "type": "string", "minLength": 1, "not": { "enum": ["UNKNOWN"] } }

```

## Payload 32

- Message: `84f0197d-48e0-4289-b372-44b42a07ecae` (assistant, channel final)
- Language: `json`
- Nearby path hints: none
- Redactions: 0

```json
"oneOf": [
  { "type": "string", "enum": ["UNKNOWN"] },
  { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$", "not": { "enum": ["UNKNOWN"] } }
]

```

## Payload 33

- Message: `84f0197d-48e0-4289-b372-44b42a07ecae` (assistant, channel final)
- Language: `json`
- Nearby path hints: none
- Redactions: 0

```json
"anyOf": [
  { "type": "string", "enum": ["UNKNOWN"] },
  { "type": "string" }
]

```

## Payload 34

- Message: `84f0197d-48e0-4289-b372-44b42a07ecae` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/schemas/identity_object.schema.json`
- Redactions: 0

```bash
rg -n '"UNKNOWN"' src/aletheia_forensis/schemas/identity_object.schema.json
rg -n '"oneOf"' src/aletheia_forensis/schemas/identity_object.schema.json

```

## Payload 35

- Message: `855530d0-96e6-4977-a707-6001cf9f71f8` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `schema/validate.py`
- Redactions: 0

```text
src/aletheia_forensis/identity/object.py

```

## Payload 36

- Message: `92d9570d-3296-4359-b27b-33172582b330` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
pytest -q

```

## Payload 37

- Message: `92d9570d-3296-4359-b27b-33172582b330` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
............................................

```

## Payload 38

- Message: `92feda05-9578-4a5c-a0d7-860a906ea266` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
nano src/aletheia_forensis/schema/schemas/identity_object.schema.json

```

## Payload 39

- Message: `92feda05-9578-4a5c-a0d7-860a906ea266` (assistant, channel final)
- Language: `json`
- Nearby path hints: `src/aletheia_forensis/schema/schemas/identity_object.schema.json`
- Redactions: 0

```json
"oneOf": [
  { "type": "string" },
  { "type": "string", "enum": ["UNKNOWN"] }
]

```

## Payload 40

- Message: `92feda05-9578-4a5c-a0d7-860a906ea266` (assistant, channel final)
- Language: `json`
- Nearby path hints: `src/aletheia_forensis/schema/schemas/identity_object.schema.json`
- Redactions: 0

```json
"oneOf": [
  { "type": "string", "enum": ["UNKNOWN"] },
  { "type": "string" }
]

```

## Payload 41

- Message: `9540d841-3385-4b62-a106-6de9bb4a832f` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_identity_object_build.py`
- Redactions: 0

```python
import copy
import pytest

from aletheia_forensis.identity.build import build_identity_object
from aletheia_forensis.identity.object import (
    validate_identity_object,
    IdentityInvariantViolation,
)
from aletheia_forensis.identity.ids import IDENTITY_OBJECT_SCHEMA_V1


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def _base_material() -> dict:
    """
    Return material fields sufficient to build a schema-valid IdentityObject.
    Note: identity_object_id is intentionally NOT present.
    """
    return {
        "schema_version": IDENTITY_OBJECT_SCHEMA_V1,
        "identity_id": _fake_id("2"),
        "identity_decision_id": _fake_id("3"),
        "file_id": _fake_id("a"),
        "evidence_snapshot_id": _fake_id("b"),
        "policy_snapshot_id": _fake_id("c"),
        "stop_state": "UNKNOWN",
        "identity_confidence": "UNKNOWN",
        "safe_for_action": "NOT_SAFE_FOR_ACTION",
        "identity_components": {
            "title": "Alien",
            "release_year": 1979,
            "cut_descriptor_id": "UNKNOWN",
        },
        "cut_descriptor_id": "UNKNOWN",
        "evidence_ids": [_fake_id("e")],
        "evidence_gap_ids": [],
        "determinism_envelope": {
            "file_id": _fake_id("a"),
            "extractors": [
                {
                    "binary_hash": _fake_id("f"),
                    "config_hash": _fake_id("0"),
                }
            ],
            "schema_versions": {"IdentityObjectSchema": "1.0"},
            "policy_snapshot_id": _fake_id("c"),
            "evidence_snapshot_id": _fake_id("b"),
            "model_hash": "NONE",
            "advisory_retrieval_set_id": "NONE",
        },
        "citations": [
            {
                "evidence_id": _fake_id("e"),
                "probe_id_or_claim_type": "x",
            }
        ],
        "rejected_hypotheses": [],
        "created_at": "2026-01-31T00:00:00Z",
    }


def test_build_identity_object_derives_id_and_validates():
    material = _base_material()

    obj = build_identity_object(material)

    # ID must be present
    assert "identity_object_id" in obj
    assert isinstance(obj["identity_object_id"], str)

    # Must validate cleanly
    validated = validate_identity_object(obj)
    assert validated == obj

    # Builder must not mutate input
    assert "identity_object_id" not in material


def test_build_identity_object_rejects_caller_supplied_id():
    material = _base_material()
    material["identity_object_id"] = _fake_id("x")

    with pytest.raises(IdentityInvariantViolation):
        build_identity_object(material)


def test_build_identity_object_detects_post_build_mutation():
    material = _base_material()
    obj = build_identity_object(material)

    mutated = copy.deepcopy(obj)
    mutated["identity_components"]["release_year"] = 1980

    with pytest.raises(IdentityInvariantViolation):
        validate_identity_object(mutated)

```

## Payload 42

- Message: `9540d841-3385-4b62-a106-6de9bb4a832f` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q

```

## Payload 43

- Message: `9ca2b6fd-0fe3-4a0c-b5ee-1a6f82a0f438` (assistant, channel final)
- Language: `json`
- Nearby path hints: `src/aletheia_forensis/schema/schemas/identity_object.schema.json`
- Redactions: 0

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://aletheia-forensis.local/schema/identity_object.schema.json",
  "title": "IdentityObject",
  "type": "object",
  "required": [
    "schema_version",
    "identity_object_id",
    "identity_id",
    "identity_decision_id",
    "file_id",
    "evidence_snapshot_id",
    "policy_snapshot_id",
    "stop_state",
    "identity_confidence",
    "safe_for_action",
    "identity_components",
    "cut_descriptor_id",
    "evidence_ids",
    "evidence_gap_ids",
    "determinism_envelope",
    "citations",
    "rejected_hypotheses",
    "created_at"
  ],
  "properties": {
    "schema_version": {
      "type": "string",
      "enum": ["IdentityObjectSchema:1.0"]
    },
    "identity_object_id": {
      "type": "string",
      "description": "Stable content-addressed identifier for this IdentityObject instance (decision artifact)."
    },
    "identity_id": {
      "type": "string",
      "description": "Stable identity grouping node id (title/year/cut boundary + policy/ruleset)."
    },
    "identity_decision_id": {
      "type": "string",
      "description": "Deterministic decision closure hash (identity_id + evidence basis + envelope)."
    },
    "file_id": {
      "type": "string",
      "pattern": "^blake3:[0-9a-f]{64}$",
      "description": "Authoritative bytes hash of the file (which bytes are being evaluated)."
    },
    "evidence_snapshot_id": {
      "type": "string",
      "pattern": "^blake3:[0-9a-f]{64}$",
      "description": "Immutable snapshot binding for all authoritative evidence referenced."
    },
    "policy_snapshot_id": {
      "type": "string",
      "pattern": "^blake3:[0-9a-f]{64}$",
      "description": "Immutable policy binding for the rules used."
    },
    "ruleset_id": {
      "type": "string",
      "description": "Optional: named ruleset within a policy snapshot (if you introduce this concept)."
    },
    "stop_state": {
      "type": "string",
      "enum": [
        "RESOLVED",
        "UNKNOWN",
        "UNKNOWN_PENDING",
        "BLOCKED_HUMAN",
        "CONFLICT",
        "HALT_CONFLICT",
        "HALT_STRUCTURAL"
      ]
    },
    "identity_confidence": {
      "type": "string",
      "enum": ["CONFIRMED", "AMBIGUOUS", "UNKNOWN"]
    },
    "safe_for_action": {
      "type": "string",
      "enum": ["SAFE_FOR_ACTION", "NOT_SAFE_FOR_ACTION"],
      "description": "Safety-compatible gating field for Subsystem 5 consumption."
    },
    "identity_components": {
      "type": "object",
      "required": ["title", "release_year", "cut_descriptor_id"],
      "properties": {
        "title": { "type": "string", "minLength": 1 },
        "release_year": {
          "oneOf": [
            { "type": "integer", "minimum": 1888, "maximum": 2200 },
            { "type": "string", "enum": ["UNKNOWN"] }
          ]
        },
        "cut_descriptor_id": {
          "oneOf": [
            { "type": "string", "not": { "enum": ["UNKNOWN"] } },
            { "type": "string", "enum": ["UNKNOWN"] }
          ]
        }
      },
      "additionalProperties": true
    },
    "cut_descriptor_id": {
      "type": "string",
      "description": "Canonical identity-defining CutDescriptor id. Must exist and be stable when stop_state=RESOLVED."
    },
    "evidence_ids": {
      "type": "array",
      "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
      "minItems": 1
    },
    "evidence_gap_ids": {
      "type": "array",
      "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
      "minItems": 0
    },
    "citations": {
      "type": "array",
      "minItems": 1,
      "items": {
        "type": "object",
        "required": ["evidence_id", "probe_id_or_claim_type"],
        "properties": {
          "evidence_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
          "probe_id_or_claim_type": { "type": "string", "minLength": 1 },
          "mutual_exclusion_group": { "type": "string" },
          "artifact_locator": {
            "type": "object",
            "description": "Optional structured pointer only. No excerpts."
          }
        },
        "additionalProperties": true
      }
    },
    "rejected_hypotheses": {
      "type": "array",
      "description": "Explicit rejected hypotheses list with reasons + evidence ids.",
      "items": {
        "type": "object",
        "required": ["hypothesis", "reason", "evidence_ids"],
        "properties": {
          "hypothesis": { "type": "string", "minLength": 1 },
          "reason": { "type": "string", "minLength": 1 },
          "evidence_ids": {
            "type": "array",
            "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
            "minItems": 1
          }
        },
        "additionalProperties": true
      }
    },
    "determinism_envelope": {
      "type": "object",
      "required": [
        "file_id",
        "extractors",
        "schema_versions",
        "policy_snapshot_id",
        "evidence_snapshot_id",
        "model_hash",
        "advisory_retrieval_set_id"
      ],
      "properties": {
        "file_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
        "extractors": {
          "type": "array",
          "minItems": 1,
          "items": {
            "type": "object",
            "required": ["binary_hash", "config_hash"],
            "properties": {
              "binary_hash": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
              "config_hash": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
            },
            "additionalProperties": true
          }
        },
        "schema_versions": {
          "type": "object",
          "description": "Record schema versions for all referenced artifacts.",
          "additionalProperties": { "type": "string", "minLength": 1 }
        },
        "policy_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
        "evidence_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
        "model_hash": {
          "description": "If no ML is used, set explicitly to 'NONE' (no implicit defaults).",
          "oneOf": [
            { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
            { "type": "string", "enum": ["NONE"] }
          ]
        },
        "advisory_retrieval_set_id": {
          "description": "If no advisory is referenced, set explicitly to 'NONE'.",
          "oneOf": [
            { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
            { "type": "string", "enum": ["NONE"] }
          ]
        }
      },
      "additionalProperties": true
    },
    "created_at": {
      "type": "string",
      "format": "date-time"
    }
  },
  "allOf": [
    {
      "if": {
        "properties": { "stop_state": { "const": "RESOLVED" } },
        "required": ["stop_state"]
      },
      "then": {
        "properties": {
          "identity_confidence": { "const": "CONFIRMED" },
          "safe_for_action": { "const": "SAFE_FOR_ACTION" }
        }
      }
    },
    {
      "if": {
        "properties": {
          "stop_state": {
            "enum": [
              "UNKNOWN",
              "UNKNOWN_PENDING",
              "BLOCKED_HUMAN",
              "CONFLICT",
              "HALT_CONFLICT",
              "HALT_STRUCTURAL"
            ]
          }
        },
        "required": ["stop_state"]
      },
      "then": {
        "properties": {
          "safe_for_action": { "const": "NOT_SAFE_FOR_ACTION" }
        }
      }
    }
  ],
  "additionalProperties": true
}

```

## Payload 44

- Message: `9ca2b6fd-0fe3-4a0c-b5ee-1a6f82a0f438` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q

```

## Payload 45

- Message: `a06ef20a-5948-4447-971b-f8bd4de9b34c` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/schema/schemas/identity_object.schema.json`
- Redactions: 0

```bash
rg -n '"UNKNOWN"' src/aletheia_forensis/schema/schemas/identity_object.schema.json
rg -n '"oneOf"' src/aletheia_forensis/schema/schemas/identity_object.schema.json

```

## Payload 46

- Message: `a06ef20a-5948-4447-971b-f8bd4de9b34c` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/schema/schemas/identity_object.schema.json`
- Redactions: 0

```bash
python - <<'PY'
from pathlib import Path
p = Path("src/aletheia_forensis/schema/schemas/identity_object.schema.json")
txt = p.read_text(encoding="utf-8").splitlines()

hits = []
for i, line in enumerate(txt, start=1):
    if '"oneOf"' in line or '"UNKNOWN"' in line:
        hits.append(i)

for i in hits[:80]:
    lo = max(1, i-4)
    hi = min(len(txt), i+12)
    print(f"\n--- L{i} (showing {lo}-{hi}) ---")
    for j in range(lo, hi+1):
        print(f"{j:5d}: {txt[j-1]}")
PY

```

## Payload 47

- Message: `a06ef20a-5948-4447-971b-f8bd4de9b34c` (assistant, channel final)
- Language: `json`
- Nearby path hints: `src/aletheia_forensis/schema/schemas/identity_object.schema.json`
- Redactions: 0

```json
"oneOf": [
  { "type": "string", "enum": ["UNKNOWN"] },
  { "type": "string" }
]

```

## Payload 48

- Message: `a06ef20a-5948-4447-971b-f8bd4de9b34c` (assistant, channel final)
- Language: `json`
- Nearby path hints: none
- Redactions: 0

```json
"oneOf": [
  { "type": "string", "enum": ["UNKNOWN"] },
  { "type": "string", "not": { "enum": ["UNKNOWN"] } }
]

```

## Payload 49

- Message: `a06ef20a-5948-4447-971b-f8bd4de9b34c` (assistant, channel final)
- Language: `json`
- Nearby path hints: none
- Redactions: 0

```json
"oneOf": [
  { "type": "string", "enum": ["UNKNOWN"] },
  { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
]

```

## Payload 50

- Message: `a06ef20a-5948-4447-971b-f8bd4de9b34c` (assistant, channel final)
- Language: `json`
- Nearby path hints: none
- Redactions: 0

```json
"oneOf": [
  { "type": "string", "enum": ["UNKNOWN"] },
  {
    "type": "string",
    "pattern": "^blake3:[0-9a-f]{64}$",
    "not": { "enum": ["UNKNOWN"] }
  }
]

```

## Payload 51

- Message: `a06ef20a-5948-4447-971b-f8bd4de9b34c` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q

```

## Payload 52

- Message: `ac674a61-1cab-44d4-805a-f94608e3f068` (assistant, channel final)
- Language: `json`
- Nearby path hints: none
- Redactions: 0

```json
"cut_descriptor_id": {
  "oneOf": [
    { "type": "string" },
    { "type": "string", "enum": ["UNKNOWN"] }
  ]
}

```

## Payload 53

- Message: `ac674a61-1cab-44d4-805a-f94608e3f068` (assistant, channel final)
- Language: `json`
- Nearby path hints: none
- Redactions: 0

```json
"cut_descriptor_id": {
  "oneOf": [
    { "type": "string", "not": { "enum": ["UNKNOWN"] } },
    { "type": "string", "enum": ["UNKNOWN"] }
  ]
}

```

## Payload 54

- Message: `ac674a61-1cab-44d4-805a-f94608e3f068` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/schema/schemas/identity_object.schema.json`
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q

```

## Payload 55

- Message: `ac674a61-1cab-44d4-805a-f94608e3f068` (assistant, channel final)
- Language: `json`
- Nearby path hints: `src/aletheia_forensis/schema/schemas/identity_object.schema.json`
- Redactions: 0

```json
"minItems": 1
  "schema_versions": {

```

## Payload 56

- Message: `ba8c8f91-fed9-4803-a531-85df80840afd` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_identity_object_invariants.py`
- Redactions: 0

```python
import copy
import pytest

from aletheia_forensis.identity.object import (
    validate_identity_object,
    IdentityInvariantViolation,
)
from aletheia_forensis.identity.ids import IDENTITY_OBJECT_SCHEMA_V1


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def _base_identity_object() -> dict:
    """
    Return a minimal, schema-valid IdentityObject suitable for invariant tests.
    The identity_object_id is intentionally incorrect and must be fixed per test.
    """
    return {
        "schema_version": IDENTITY_OBJECT_SCHEMA_V1,
        "identity_object_id": "PLACEHOLDER",
        "identity_id": _fake_id("2"),
        "identity_decision_id": _fake_id("3"),
        "file_id": _fake_id("a"),
        "evidence_snapshot_id": _fake_id("b"),
        "policy_snapshot_id": _fake_id("c"),
        "stop_state": "UNKNOWN",
        "identity_confidence": "UNKNOWN",
        "safe_for_action": "NOT_SAFE_FOR_ACTION",
        "identity_components": {
            "title": "Alien",
            "release_year": 1979,
            "cut_descriptor_id": "UNKNOWN",
        },
        "cut_descriptor_id": "UNKNOWN",
        "evidence_ids": [_fake_id("e")],
        "evidence_gap_ids": [],
        "determinism_envelope": {
            "file_id": _fake_id("a"),
            "extractors": [
                {
                    "binary_hash": _fake_id("f"),
                    "config_hash": _fake_id("0"),
                }
            ],
            "schema_versions": {"IdentityObjectSchema": "1.0"},
            "policy_snapshot_id": _fake_id("c"),
            "evidence_snapshot_id": _fake_id("b"),
            "model_hash": "NONE",
            "advisory_retrieval_set_id": "NONE",
        },
        "citations": [
            {
                "evidence_id": _fake_id("e"),
                "probe_id_or_claim_type": "x",
            }
        ],
        "rejected_hypotheses": [],
        "created_at": "2026-01-31T00:00:00Z",
    }


def test_identity_object_passes_when_declared_id_matches_derived():
    obj = _base_identity_object()

    # Compute correct deterministic ID
    from aletheia_forensis.identity.ids import derive_identity_object_id
    obj["identity_object_id"] = derive_identity_object_id(obj)

    validated = validate_identity_object(obj)

    # Must return a defensive copy, not the same object
    assert validated == obj
    assert validated is not obj


def test_identity_object_fails_when_declared_id_is_incorrect():
    obj = _base_identity_object()

    # Intentionally incorrect ID
    obj["identity_object_id"] = _fake_id("x")

    with pytest.raises(IdentityInvariantViolation):
        validate_identity_object(obj)


def test_identity_object_fails_if_identity_object_id_missing():
    obj = _base_identity_object()
    obj.pop("identity_object_id")

    with pytest.raises(IdentityInvariantViolation):
        validate_identity_object(obj)


def test_identity_object_fails_if_identity_object_id_not_string():
    obj = _base_identity_object()
    obj["identity_object_id"] = 12345  # invalid type

    with pytest.raises(IdentityInvariantViolation):
        validate_identity_object(obj)


def test_identity_object_fails_if_material_changes_after_id_derivation():
    obj = _base_identity_object()

    from aletheia_forensis.identity.ids import derive_identity_object_id
    obj["identity_object_id"] = derive_identity_object_id(obj)

    mutated = copy.deepcopy(obj)
    mutated["identity_components"]["release_year"] = 1980

    with pytest.raises(IdentityInvariantViolation):
        validate_identity_object(mutated)

```

## Payload 57

- Message: `ba8c8f91-fed9-4803-a531-85df80840afd` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q

```

## Payload 58

- Message: `ba9c6c3d-e3e7-44f7-90af-8ca3e5e62702` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/identity/object.py

```

## Payload 59

- Message: `ba9c6c3d-e3e7-44f7-90af-8ca3e5e62702` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/identity/object.py`, `evidence/object.py`
- Redactions: 0

```python
from __future__ import annotations

import copy
from typing import Any, Mapping

from aletheia_forensis.identity.ids import (
    derive_identity_object_id,
    UnsupportedSchemaVersionError,
    InvalidObjectError,
    IDENTITY_OBJECT_SCHEMA_V1,
)


class IdentityInvariantViolation(ValueError):
    """
    Raised when a declared IdentityObject field does not match its
    deterministically derived value.
    """
    pass


def _require_mapping(x: Any, *, what: str) -> Mapping[str, Any]:
    if not isinstance(x, Mapping):
        raise InvalidObjectError(f"{what} must be a Mapping[str, Any], got {type(x).__name__}")
    return x


def validate_identity_object(identity_object: Mapping[str, Any]) -> Mapping[str, Any]:
    """
    Validate an IdentityObject artifact and enforce deterministic invariants.

    Guarantees:
    - schema_version is supported
    - identity_object_id equals derived identity_object_id
    - artifact is not mutated
    - hard-fail on any mismatch

    This function does NOT:
    - assign IDs
    - infer identity
    - apply policy logic
    - consult advisory data
    """

    m = _require_mapping(identity_object, what="identity_object")

    schema_version = m.get("schema_version")
    if schema_version != IDENTITY_OBJECT_SCHEMA_V1:
        raise UnsupportedSchemaVersionError(
            schema_version=schema_version,
            supported=(IDENTITY_OBJECT_SCHEMA_V1,),
        )

    if "identity_object_id" not in m:
        raise IdentityInvariantViolation(
            "IdentityObject missing required field: identity_object_id"
        )

    declared_id = m["identity_object_id"]
    if not isinstance(declared_id, str):
        raise IdentityInvariantViolation(
            "identity_object_id must be a string"
        )

    # Derive expected ID from authoritative material
    derived_id = derive_identity_object_id(m)

    if declared_id != derived_id:
        raise IdentityInvariantViolation(
            "identity_object_id does not match derived value",
        )

    # Return a defensive copy to guarantee immutability to callers
    return copy.deepcopy(m)

```

## Payload 60

- Message: `d018ef18-c1dc-4fa5-8d50-655f234bf7ec` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
tree -a -L 5 src/aletheia_forensis

```

## Payload 61

- Message: `e2c8b3fd-149b-4100-ae38-b5dcef8c5071` (assistant, channel final)
- Language: `python`
- Nearby path hints: none
- Redactions: 0

```python
obj["identity_object_id"] = derive_identity_object_id(obj)
validated = validate_identity_object(obj)

```

## Payload 62

- Message: `e2c8b3fd-149b-4100-ae38-b5dcef8c5071` (assistant, channel final)
- Language: `python`
- Nearby path hints: none
- Redactions: 0

```python
derived_id = derive_identity_object_id(m)

```

## Payload 63

- Message: `e2c8b3fd-149b-4100-ae38-b5dcef8c5071` (assistant, channel final)
- Language: `python`
- Nearby path hints: none
- Redactions: 0

```python
identity_object_id

```

## Payload 64

- Message: `e2c8b3fd-149b-4100-ae38-b5dcef8c5071` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/identity/object.py`
- Redactions: 0

```python
from __future__ import annotations

import copy
from typing import Any, Mapping

from aletheia_forensis.identity.ids import (
    derive_identity_object_id,
    UnsupportedSchemaVersionError,
    InvalidObjectError,
    IDENTITY_OBJECT_SCHEMA_V1,
)


class IdentityInvariantViolation(ValueError):
    """
    Raised when a declared IdentityObject field does not match its
    deterministically derived value.
    """
    pass


def _require_mapping(x: Any, *, what: str) -> Mapping[str, Any]:
    if not isinstance(x, Mapping):
        raise InvalidObjectError(f"{what} must be a Mapping[str, Any], got {type(x).__name__}")
    return x


def validate_identity_object(identity_object: Mapping[str, Any]) -> Mapping[str, Any]:
    """
    Validate an IdentityObject artifact and enforce deterministic invariants.

    Invariant:
    - identity_object_id MUST equal the deterministic hash of the
      IdentityObject with identity_object_id excluded.

    This function:
    - hard-fails on any mismatch
    - does not mutate input
    """

    m = _require_mapping(identity_object, what="identity_object")

    schema_version = m.get("schema_version")
    if schema_version != IDENTITY_OBJECT_SCHEMA_V1:
        raise UnsupportedSchemaVersionError(
            schema_version=schema_version,
            supported=(IDENTITY_OBJECT_SCHEMA_V1,),
        )

    if "identity_object_id" not in m:
        raise IdentityInvariantViolation(
            "IdentityObject missing required field: identity_object_id"
        )

    declared_id = m["identity_object_id"]
    if not isinstance(declared_id, str):
        raise IdentityInvariantViolation(
            "identity_object_id must be a string"
        )

    # ------------------------------------------------------------------
    # IMPORTANT: identity_object_id is NOT part of its own hash material
    # ------------------------------------------------------------------
    material = copy.deepcopy(m)
    material.pop("identity_object_id")

    derived_id = derive_identity_object_id(material)

    if declared_id != derived_id:
        raise IdentityInvariantViolation(
            "identity_object_id does not match derived value"
        )

    # Return defensive copy
    return copy.deepcopy(m)

```

## Payload 65

- Message: `e2c8b3fd-149b-4100-ae38-b5dcef8c5071` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q

```

## Payload 66

- Message: `fb809348-6ca0-49b0-9f46-8abb98b8a66b` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
sed -n '95,125p' src/aletheia_forensis/schema/schemas/identity_object.schema.json
sed -n '200,235p' src/aletheia_forensis/schema/schemas/identity_object.schema.json

```

## Payload 67

- Message: `fb809348-6ca0-49b0-9f46-8abb98b8a66b` (assistant, channel final)
- Language: `json`
- Nearby path hints: `src/aletheia_forensis/schema/schemas/identity_object.schema.json`
- Redactions: 0

```json
"oneOf": [
  { "type": "string", "enum": ["UNKNOWN"] },
  { "type": "string" }
]

```

## Payload 68

- Message: `fb809348-6ca0-49b0-9f46-8abb98b8a66b` (assistant, channel final)
- Language: `json`
- Nearby path hints: `src/aletheia_forensis/schema/schemas/identity_object.schema.json`
- Redactions: 0

```json
"oneOf": [
  { "type": "string", "enum": ["UNKNOWN"] },
  { "type": "string", "not": { "enum": ["UNKNOWN"] } }
]

```

## Payload 69

- Message: `fb809348-6ca0-49b0-9f46-8abb98b8a66b` (assistant, channel final)
- Language: `json`
- Nearby path hints: `theia_forensis/schema/schemas/identity_object.schema.json`, `src/aletheia_forensis/schema/schemas/identity_object.schema.json`
- Redactions: 0

```json
"oneOf": [
  { "type": "string", "enum": ["UNKNOWN"] },
  { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
]

```

## Payload 70

- Message: `fb809348-6ca0-49b0-9f46-8abb98b8a66b` (assistant, channel final)
- Language: `json`
- Nearby path hints: none
- Redactions: 0

```json
"oneOf": [
  { "type": "string", "enum": ["UNKNOWN"] },
  {
    "type": "string",
    "pattern": "^blake3:[0-9a-f]{64}$",
    "not": { "enum": ["UNKNOWN"] }
  }
]

```

## Payload 71

- Message: `fb809348-6ca0-49b0-9f46-8abb98b8a66b` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
python - <<'PY'
from __future__ import annotations
import json
from pathlib import Path
from typing import Any

p = Path("src/aletheia_forensis/schema/schemas/identity_object.schema.json")
data = json.loads(p.read_text(encoding="utf-8"))

def fix(node: Any) -> int:
    changed = 0
    if isinstance(node, dict):
        # Fix oneOf overlaps: if any branch is enum ["UNKNOWN"], ensure other string branches exclude UNKNOWN.
        if "oneOf" in node and isinstance(node["oneOf"], list):
            oneof = node["oneOf"]
            has_unknown_enum = any(
                isinstance(s, dict)
                and s.get("type") == "string"
                and s.get("enum") == ["UNKNOWN"]
                for s in oneof
            )
            if has_unknown_enum:
                for s in oneof:
                    if not isinstance(s, dict):
                        continue
                    if s.get("type") == "string" and s.get("enum") != ["UNKNOWN"]:
                        # If branch would accept UNKNOWN, exclude it explicitly.
                        # Add/merge "not": {"enum":["UNKNOWN"]}
                        n = s.get("not")
                        if n is None:
                            s["not"] = {"enum": ["UNKNOWN"]}
                            changed += 1
                        elif isinstance(n, dict):
                            # If already has not, preserve/extend carefully.
                            if n.get("enum") != ["UNKNOWN"]:
                                # If enum not present, set it; if different, wrap is risky, so leave it.
                                if "enum" not in n:
                                    n["enum"] = ["UNKNOWN"]
                                    changed += 1
        # Recurse
        for v in node.values():
            changed += fix(v)
    elif isinstance(node, list):
        for v in node:
            changed += fix(v)
    return changed

n = fix(data)
if n == 0:
    print("No changes made (either already fixed or pattern not present).")
else:
    # Write back with stable pretty JSON formatting.
    p.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Applied {n} fix(es) and wrote updated schema.")
PY

```

## Payload 72

- Message: `fb809348-6ca0-49b0-9f46-8abb98b8a66b` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q

```

## Payload 73

- Message: `fe3d770d-7635-4a7a-b69b-7c177bf40200` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/identity/ids.py`
- Redactions: 0

```python
from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any, Mapping

from blake3 import blake3


# ---------------------------------------------------------------------
# Supported schema versions (hard fail on anything else)
# ---------------------------------------------------------------------

IDENTITY_OBJECT_SCHEMA_V1 = "IdentityObjectSchema:1"
CUT_DESCRIPTOR_SCHEMA_V1 = "CutDescriptorSchema:1"

SUPPORTED_IDENTITY_OBJECT_SCHEMA_VERSIONS = {IDENTITY_OBJECT_SCHEMA_V1}
SUPPORTED_CUT_DESCRIPTOR_SCHEMA_VERSIONS = {CUT_DESCRIPTOR_SCHEMA_V1}


# ---------------------------------------------------------------------
# Errors
# ---------------------------------------------------------------------

@dataclass(frozen=True)
class UnsupportedSchemaVersionError(ValueError):
    schema_version: str
    supported: tuple[str, ...]

    def __str__(self) -> str:
        return (
            f"Unsupported schema_version: {self.schema_version!r}. "
            f"Supported: {list(self.supported)!r}"
        )


@dataclass(frozen=True)
class InvalidObjectError(TypeError):
    message: str

    def __str__(self) -> str:
        return self.message


# ---------------------------------------------------------------------
# Canonicalization + hashing
# ---------------------------------------------------------------------

def _canonical_json_bytes(obj: Any) -> bytes:
    """
    Deterministic canonical JSON bytes:
    - sort_keys ensures stable map ordering
    - separators removes whitespace
    - ensure_ascii=False preserves unicode deterministically in UTF-8
    """
    s = json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return s.encode("utf-8")


def _blake3_id(data: bytes) -> str:
    return "blake3:" + blake3(data).hexdigest()


def _require_mapping(x: Any, *, what: str) -> Mapping[str, Any]:
    if not isinstance(x, Mapping):
        raise InvalidObjectError(f"{what} must be a Mapping[str, Any], got {type(x).__name__}")
    return x


def _require_schema_version(m: Mapping[str, Any], *, supported: set[str], what: str) -> str:
    sv = m.get("schema_version")
    if not isinstance(sv, str):
        raise InvalidObjectError(f"{what} missing required 'schema_version' (string)")
    if sv not in supported:
        raise UnsupportedSchemaVersionError(schema_version=sv, supported=tuple(sorted(supported)))
    return sv


# ---------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------

def derive_cut_descriptor_id(cut_descriptor: Mapping[str, Any]) -> str:
    """
    Deterministic ID for a CutDescriptor artifact.
    Uses the entire CutDescriptor mapping as authoritative material.
    """
    m = _require_mapping(cut_descriptor, what="cut_descriptor")
    _require_schema_version(m, supported=SUPPORTED_CUT_DESCRIPTOR_SCHEMA_VERSIONS, what="cut_descriptor")

    # Entire object is authoritative for ID derivation.
    material = _canonical_json_bytes(m)
    return _blake3_id(material)


def derive_identity_object_id(identity_object: Mapping[str, Any]) -> str:
    """
    Deterministic ID for an IdentityObject artifact.
    Uses the entire IdentityObject mapping as authoritative material.
    """
    m = _require_mapping(identity_object, what="identity_object")
    _require_schema_version(m, supported=SUPPORTED_IDENTITY_OBJECT_SCHEMA_VERSIONS, what="identity_object")

    material = _canonical_json_bytes(m)
    return _blake3_id(material)

```

## Payload 74

- Message: `fe3d770d-7635-4a7a-b69b-7c177bf40200` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_identity_ids.py`
- Redactions: 0

```python
import copy
import re
import pytest

from aletheia_forensis.identity.ids import (
    derive_cut_descriptor_id,
    derive_identity_object_id,
    UnsupportedSchemaVersionError,
    InvalidObjectError,
    CUT_DESCRIPTOR_SCHEMA_V1,
    IDENTITY_OBJECT_SCHEMA_V1,
)


_BLAKE3_RE = re.compile(r"^blake3:[0-9a-f]{64}$")


def test_cut_descriptor_id_is_deterministic_and_format_valid():
    cd = {
        "schema_version": CUT_DESCRIPTOR_SCHEMA_V1,
        "cut_name": "Theatrical",
        "cut_notes": "Original release cut",
    }

    a = derive_cut_descriptor_id(cd)
    b = derive_cut_descriptor_id(cd)

    assert a == b
    assert _BLAKE3_RE.match(a)


def test_cut_descriptor_id_key_order_does_not_matter():
    cd1 = {
        "schema_version": CUT_DESCRIPTOR_SCHEMA_V1,
        "cut_name": "Director's Cut",
        "cut_notes": "Longer",
    }
    cd2 = {
        "cut_notes": "Longer",
        "cut_name": "Director's Cut",
        "schema_version": CUT_DESCRIPTOR_SCHEMA_V1,
    }

    assert derive_cut_descriptor_id(cd1) == derive_cut_descriptor_id(cd2)


def test_cut_descriptor_id_changes_when_material_changes():
    cd = {
        "schema_version": CUT_DESCRIPTOR_SCHEMA_V1,
        "cut_name": "Theatrical",
        "cut_notes": "Original",
    }
    cd2 = copy.deepcopy(cd)
    cd2["cut_notes"] = "Original release"

    assert derive_cut_descriptor_id(cd) != derive_cut_descriptor_id(cd2)


def test_identity_object_id_is_deterministic_and_format_valid():
    ident = {
        "schema_version": IDENTITY_OBJECT_SCHEMA_V1,
        "title": "Alien",
        "release_year": 1979,
        "cut": {
            "schema_version": CUT_DESCRIPTOR_SCHEMA_V1,
            "cut_name": "Theatrical",
            "cut_notes": "",
        },
    }

    a = derive_identity_object_id(ident)
    b = derive_identity_object_id(ident)

    assert a == b
    assert _BLAKE3_RE.match(a)


def test_identity_object_id_key_order_does_not_matter_deep():
    ident1 = {
        "schema_version": IDENTITY_OBJECT_SCHEMA_V1,
        "title": "Alien",
        "release_year": 1979,
        "cut": {
            "schema_version": CUT_DESCRIPTOR_SCHEMA_V1,
            "cut_name": "Theatrical",
            "cut_notes": "",
        },
    }
    ident2 = {
        "cut": {
            "cut_notes": "",
            "cut_name": "Theatrical",
            "schema_version": CUT_DESCRIPTOR_SCHEMA_V1,
        },
        "release_year": 1979,
        "title": "Alien",
        "schema_version": IDENTITY_OBJECT_SCHEMA_V1,
    }

    assert derive_identity_object_id(ident1) == derive_identity_object_id(ident2)


def test_identity_object_id_changes_when_any_material_field_changes():
    ident = {
        "schema_version": IDENTITY_OBJECT_SCHEMA_V1,
        "title": "Alien",
        "release_year": 1979,
        "cut": {
            "schema_version": CUT_DESCRIPTOR_SCHEMA_V1,
            "cut_name": "Theatrical",
            "cut_notes": "",
        },
    }
    ident2 = copy.deepcopy(ident)
    ident2["release_year"] = 1980

    assert derive_identity_object_id(ident) != derive_identity_object_id(ident2)


def test_hard_fail_on_unsupported_schema_versions():
    cd = {"schema_version": "CutDescriptorSchema:999", "cut_name": "X", "cut_notes": ""}
    with pytest.raises(UnsupportedSchemaVersionError):
        derive_cut_descriptor_id(cd)

    ident = {"schema_version": "IdentityObjectSchema:999", "title": "X", "release_year": 2000}
    with pytest.raises(UnsupportedSchemaVersionError):
        derive_identity_object_id(ident)


def test_hard_fail_on_non_mapping_inputs():
    with pytest.raises(InvalidObjectError):
        derive_cut_descriptor_id(["not", "a", "mapping"])

    with pytest.raises(InvalidObjectError):
        derive_identity_object_id("not a mapping")

```

## Payload 75

- Message: `fe3d770d-7635-4a7a-b69b-7c177bf40200` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q

```