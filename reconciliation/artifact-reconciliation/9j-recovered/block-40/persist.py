from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, Mapping
import os
import tempfile

from aletheia_forensis.storage.atomic import atomic_write_bytes
from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.identity.object import validate_identity_object


class IdentityPersistenceError(RuntimeError):
    """Base error for identity persistence failures."""


class IdentityPersistenceSchemaError(IdentityPersistenceError):
    """Raised when schema/structural validation fails (when enforced)."""


class IdentityPersistenceDeterminismError(IdentityPersistenceError):
    """Raised when deterministic ID recomputation does not match declared ID."""


class IdentityPersistenceCollisionError(IdentityPersistenceError):
    """Raised when write-once storage encounters a differing-bytes collision."""


def _id_to_filename(obj_id: str) -> str:
    # filenames must be FS-safe (':' breaks on exFAT/NTFS-like)
    return obj_id.replace(":", "_")


def _optional_schema_validate_identity_object(obj: Mapping[str, Any]) -> None:
    """
    If the repo's schema registry includes the identity_object key, enforce it.
    If it does not, we still enforce identity invariants via validate_identity_object.

    IMPORTANT:
      - Some repos intentionally do NOT register identity_object in the global schema registry.
      - In that case validate_schema_strict("identity_object", ...) raises:
          "No supported versions configured for 'identity_object'"
        which MUST be treated as "schema registry not configured", not a hard failure.
    """
    try:
        from aletheia_forensis.schema.validate import validate_schema_strict  # type: ignore
        from aletheia_forensis.schema.validate import SchemaError  # type: ignore

        try:
            validate_schema_strict("identity_object", dict(obj))
        except SchemaError as e:
            msg = str(e)
            if "No supported versions configured for 'identity_object'" in msg:
                return
            raise
    except (ModuleNotFoundError, ImportError):
        return
    except Exception as e:
        raise IdentityPersistenceSchemaError(str(e)) from e


def persist_identity_object_immutable(
    *,
    evidence_store_root: Path,
    identity_object: Mapping[str, Any],
) -> Path:
    """
    Write-once, idempotent persistence for IdentityObject artifacts.

    Storage:
      <evidence_store_root>/objects/blake3/<encoded_identity_object_id>.json

    Rules:
      - Enforce identity invariants (deterministic identity_object_id) ALWAYS.
      - If schema registry supports identity_object: enforce schema strict.
      - Write-once: if file exists with same bytes -> OK, else collision HARD FAIL.
    """
    if not isinstance(identity_object, Mapping):
        raise IdentityPersistenceSchemaError("identity_object must be a mapping")

    validated = validate_identity_object(identity_object)
    _optional_schema_validate_identity_object(validated)

    obj_id = validated.get("identity_object_id")
    if not isinstance(obj_id, str) or not obj_id:
        raise IdentityPersistenceSchemaError("IdentityObject missing/invalid identity_object_id")

    payload = canonical_json_bytes(dict(validated))

    out_dir = Path(evidence_store_root) / "objects" / "blake3"
    out_dir.mkdir(parents=True, exist_ok=True)

    out_path = out_dir / f"{_id_to_filename(obj_id)}.json"

    if out_path.exists():
        existing = out_path.read_bytes()
        if existing == payload:
            return out_path
        raise IdentityPersistenceCollisionError(f"Write-once collision with differing bytes: {out_path}")

    # atomic write (byte-exact)
    atomic_write_bytes(out_path, payload)
    return out_path
