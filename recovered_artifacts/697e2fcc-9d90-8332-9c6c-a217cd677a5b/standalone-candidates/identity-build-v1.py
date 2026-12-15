# Historical standalone artifact — src/aletheia_forensis/identity/build.py

Conversation: 2b (697e2fcc-9d90-8332-9c6c-a217cd677a5b)
Raw JSON message ID: 62933281-5922-4711-ace5-ddfd91d624b5
Payload ordinal: 25
Original path: src/aletheia_forensis/identity/build.py

Versioned historical candidate. Preserve separately; not current canonical implementation and not executed here.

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
