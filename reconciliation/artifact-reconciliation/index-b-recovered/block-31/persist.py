from __future__ import annotations

from pathlib import Path
from typing import Any, Dict

from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.ids.primitives import compute_toolchain_manifest_id

from aletheia_forensis.toolchain.build import toolchain_manifest_core_for_id
from aletheia_forensis.toolchain.validate import validate_toolchain_manifest_strict, ToolchainManifestValidationError


class ToolchainManifestPersistError(RuntimeError):
    code = "TOOLCHAIN_MANIFEST_PERSIST_ERROR"


def persist_toolchain_manifest(
    *,
    root_evidence_dir: Path,
    toolchain_manifest: Dict[str, Any],
) -> Path:
    """
    Write-once, idempotent persistence.

    - Validates strict schema
    - Recomputes deterministic ID from core material (excluding created_utc)
    - Requires stored toolchain_manifest_id matches recomputed ID
    - Stores as canonical JSON bytes under:
        evidence_store/objects/blake3/<toolchain_manifest_id>.json
    - If file exists:
        - same bytes => OK (idempotent)
        - different bytes => HARD FAIL (collision)
    """
    validate_toolchain_manifest_strict(toolchain_manifest)

    # Build deterministic core for ID recomputation; exclude created_utc and id itself.
    core = toolchain_manifest_core_for_id(
        policy_snapshot_id=toolchain_manifest["policy_snapshot_id"],
        platform_fp=toolchain_manifest["platform_fingerprint"],
        tools=toolchain_manifest["tools"],
        schema_version=toolchain_manifest["schema_version"],
    )
    recomputed = compute_toolchain_manifest_id(core)
    claimed = toolchain_manifest["toolchain_manifest_id"]
    if recomputed != claimed:
        raise ToolchainManifestPersistError(
            f"Determinism mismatch: recomputed id {recomputed} != claimed id {claimed}"
        )

    payload_bytes = canonical_json_bytes(toolchain_manifest)

    out_dir = Path(root_evidence_dir) / "objects" / "blake3"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"{claimed}.json"

    if out_path.exists():
        existing = out_path.read_bytes()
        if existing == payload_bytes:
            return out_path
        raise ToolchainManifestPersistError(
            f"Collision: {out_path} exists with different bytes for id {claimed}"
        )

    # Atomic-ish: write temp then rename.
    tmp = out_path.with_suffix(out_path.suffix + ".tmp")
    tmp.write_bytes(payload_bytes)
    tmp.replace(out_path)
    return out_path
