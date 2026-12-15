# Historical standalone artifact — src/aletheia_forensis/identity/object.py

Conversation: 2b (697e2fcc-9d90-8332-9c6c-a217cd677a5b)
Raw JSON message ID: e2c8b3fd-149b-4100-ae38-b5dcef8c5071
Payload ordinal: 64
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
