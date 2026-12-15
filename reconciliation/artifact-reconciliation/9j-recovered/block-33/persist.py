from __future__ import annotations

import copy
import json
from pathlib import Path
from typing import Any, Mapping

from aletheia_forensis.identity.object import validate_identity_object, IdentityInvariantViolation
from aletheia_forensis.identity.ids import derive_identity_object_id
from aletheia_forensis.storage.atomic import atomic_write_bytes


class IdentityPersistenceError(RuntimeError):
    """Base error for identity persistence failures."""


class IdentityPersistenceSchemaError(IdentityPersistenceError):
    """Raised when an IdentityObject fails schema/structural validation."""


class IdentityPersistenceDeterminismError(IdentityPersistenceError):
    """Raised when deterministic ID recomputation does not match the object ID."""


class IdentityPersistenceCollisionError(IdentityPersistenceError):
    """Raised when write-once storage encounters a differing-bytes collision."""


def _id_to_filename(identity_object_id: str) -> str:
    """
    Encode IDs into filesystem-safe filenames.

    NOTE:
      - Artifact IDs remain unchanged inside JSON fields.
      - Only filenames are encoded.
      - External filesystems commonly disallow ':' in filenames.
    """
    return identity_object_id.replace(":", "_")


def _canonical_json_bytes(obj: Any) -> bytes:
    """
    Canonical JSON bytes for persistence:
      - sort_keys=True
      - separators=(",", ":")
      - ensure_ascii=False
      - allow_nan=False (hard fail on NaN/Infinity)
    """
    try:
        s = json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False)
    except (TypeError, ValueError) as e:
        raise IdentityPersistenceSchemaError(f"IdentityObject not JSON-serializable/canonicalizable: {e}") from e
    return s.encode("utf-8")


def _optional_schema_validate_identity_object(obj: Mapping[str, Any]) -> None:
    """
    If the repo's schema registry includes the identity_object key, enforce it.
    If it does not, we still enforce identity invariants via validate_identity_object.
    """
    try:
        from aletheia_forensis.schema.validate import validate_schema_strict  # type: ignore

        # Convention used by other artifacts: schema keys are short registry names.
        validate_schema_strict("identity_object", dict(obj))
    except (ModuleNotFoundError, ImportError):
        return
    except Exception as e:
        # Treat any schema failure as a schema error for persistence.
        raise IdentityPersistenceSchemaError(str(e)) from e


def persist_identity_object_immutable(*, evidence_store_root: Path, identity_object: Mapping[str, Any]) -> Path:
    """
    Write-once / idempotent persistence for IdentityObject artifacts.

    Storage:
      <evidence_store_root>/objects/blake3/<encoded_identity_object_id>.json

    Rules:
      - Validate identity invariants (and schema if available).
      - Recompute deterministic identity_object_id from material (identity_object_id excluded).
      - If target exists and bytes identical: idempotent success.
      - If target exists and bytes differ: collision -> HARD FAIL.
      - If target does not exist: atomic byte-exact write.
    """
    if not isinstance(identity_object, Mapping):
        raise IdentityPersistenceSchemaError(
            f"identity_object must be a Mapping[str, Any], got {type(identity_object).__name__}"
        )

    # Defensive copy for validation / hashing
    m = copy.deepcopy(dict(identity_object))

    # Enforce invariants (includes schema_version hard-fail and id invariant)
    try:
        validated = validate_identity_object(m)
    except IdentityInvariantViolation as e:
        raise IdentityPersistenceSchemaError(str(e)) from e
    except Exception as e:
        raise IdentityPersistenceSchemaError(str(e)) from e

    # Optional JSON-schema validation via registry (if present)
    _optional_schema_validate_identity_object(validated)

    declared_id = validated.get("identity_object_id")
    if not isinstance(declared_id, str) or not declared_id:
        raise IdentityPersistenceSchemaError("IdentityObject identity_object_id must be a non-empty string")

    # Recompute deterministic id from material (identity_object_id excluded)
    material = copy.deepcopy(dict(validated))
    material.pop("identity_object_id", None)
    recomputed = derive_identity_object_id(material)
    if recomputed != declared_id:
        raise IdentityPersistenceDeterminismError(
            f"IdentityObject ID mismatch: declared={declared_id} recomputed={recomputed}"
        )

    objects_dir = Path(evidence_store_root) / "objects" / "blake3"
    objects_dir.mkdir(parents=True, exist_ok=True)

    target_path = objects_dir / f"{_id_to_filename(declared_id)}.json"
    payload_bytes = _canonical_json_bytes(validated)

    if target_path.exists():
        existing = target_path.read_bytes()
        if existing == payload_bytes:
            return target_path
        raise IdentityPersistenceCollisionError(f"Write-once collision with differing bytes: {target_path}")

    atomic_write_bytes(target_path, payload_bytes)
    return target_path
