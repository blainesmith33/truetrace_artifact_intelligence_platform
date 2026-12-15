from __future__ import annotations

from pathlib import Path
from typing import Any, Mapping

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
            if "No supported versions configured for 'identity_object'" in str(e):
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

    Semantics (matches tests + write-once discipline):
      - Path selection is by declared identity_object_id.
      - If path EXISTS:
          - if bytes identical -> idempotent success
          - else -> collision HARD FAIL
        (do not attempt invariant validation first; collision wins)
      - If path DOES NOT exist:
          - enforce identity invariants (validate_identity_object)
          - optionally enforce schema (if registry configured)
          - write canonical bytes atomically
    """
    if not isinstance(identity_object, Mapping):
        raise IdentityPersistenceSchemaError("identity_object must be a mapping")

    declared_id = identity_object.get("identity_object_id")
    if not isinstance(declared_id, str) or not declared_id:
        raise IdentityPersistenceSchemaError("IdentityObject missing/invalid identity_object_id")

    out_dir = Path(evidence_store_root) / "objects" / "blake3"
    out_dir.mkdir(parents=True, exist_ok=True)

    out_path = out_dir / f"{_id_to_filename(declared_id)}.json"

    # Canonical bytes from the provided mapping (byte-exact persistence unit)
    payload = canonical_json_bytes(dict(identity_object))

    # Collision / idempotency check FIRST (required by tests)
    if out_path.exists():
        existing = out_path.read_bytes()
        if existing == payload:
            return out_path
        raise IdentityPersistenceCollisionError(f"Write-once collision with differing bytes: {out_path}")

    # First-write: now enforce invariants + optional schema
    validated = validate_identity_object(identity_object)

    # Determinism: ensure the validated object still targets the same path
    vid = validated.get("identity_object_id")
    if not isinstance(vid, str) or not vid:
        raise IdentityPersistenceSchemaError("Validated IdentityObject missing/invalid identity_object_id")
    if vid != declared_id:
        raise IdentityPersistenceDeterminismError(
            f"IdentityObject ID mismatch: declared={declared_id} derived={vid}"
        )

    _optional_schema_validate_identity_object(validated)

    # Persist canonical bytes of the validated object (not the original)
    payload2 = canonical_json_bytes(dict(validated))
    atomic_write_bytes(out_path, payload2)
    return out_path
