# Historical standalone artifact — src/aletheia_forensis/identity/ids.py

Conversation: 2b (697e2fcc-9d90-8332-9c6c-a217cd677a5b)
Raw JSON message ID: fe3d770d-7635-4a7a-b69b-7c177bf40200
Payload ordinal: 73
Original path: src/aletheia_forensis/identity/ids.py

Versioned historical candidate. Preserve separately; not current canonical implementation and not executed here.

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
