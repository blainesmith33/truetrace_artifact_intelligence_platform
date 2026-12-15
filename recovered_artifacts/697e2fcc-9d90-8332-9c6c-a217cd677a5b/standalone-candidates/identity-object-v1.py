# Historical standalone artifact — src/aletheia_forensis/identity/object.py

Conversation: 2b (697e2fcc-9d90-8332-9c6c-a217cd677a5b)
Raw JSON message ID: ba9c6c3d-e3e7-44f7-90af-8ca3e5e62702
Payload ordinal: 59
Original path: src/aletheia_forensis/identity/object.py

Versioned historical candidate. Preserve separately; not current canonical implementation and not executed here.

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
