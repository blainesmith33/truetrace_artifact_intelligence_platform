from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Tuple

from aletheia_forensis.ids.primitives import compute_toolchain_manifest_id
from aletheia_forensis.toolchain.schema import TOOLCHAIN_MANIFEST_SCHEMA_VERSION
from aletheia_forensis.toolchain.platform import platform_fingerprint


def _tool_sort_key(t: Dict[str, Any]) -> Tuple[str, str, str, str]:
    # Deterministic ordering for tools list
    return (
        str(t.get("name", "")),
        str(t.get("version_string", "")),
        str(t.get("binary_hash", "")),
        str(t.get("config_hash", "")) if t.get("config_hash") is not None else "",
    )


def toolchain_manifest_core_for_id(
    *,
    policy_snapshot_id: str,
    platform_fp: Dict[str, Any],
    tools: List[Dict[str, Any]],
    schema_version: str = TOOLCHAIN_MANIFEST_SCHEMA_VERSION,
) -> Dict[str, Any]:
    """
    Return the deterministic core material for ID derivation.
    IMPORTANT: must EXCLUDE created_utc (and any other nondeterministic fields).
    """
    tools_sorted = sorted((dict(t) for t in tools), key=_tool_sort_key)
    return {
        "schema_version": schema_version,
        "policy_snapshot_id": policy_snapshot_id,
        "platform_fingerprint": platform_fp,
        "tools": tools_sorted,
    }


def build_toolchain_manifest(
    *,
    policy_snapshot_id: str,
    tools: List[Dict[str, Any]],
    platform_fp: Optional[Dict[str, Any]] = None,
    created_utc: Optional[str] = None,
    schema_version: str = TOOLCHAIN_MANIFEST_SCHEMA_VERSION,
) -> Dict[str, Any]:
    """
    Build a ToolchainManifest dict.

    - `created_utc` is allowed nondeterminism (timestamp) and MUST NOT affect ID.
    - tools ordering is normalized deterministically.
    - toolchain_manifest_id is derived from core material using typed payload hashing.
    """
    if platform_fp is None:
        platform_fp = platform_fingerprint()
    if created_utc is None:
        created_utc = datetime.now(timezone.utc).isoformat()

    core = toolchain_manifest_core_for_id(
        policy_snapshot_id=policy_snapshot_id,
        platform_fp=platform_fp,
        tools=tools,
        schema_version=schema_version,
    )
    toolchain_manifest_id = compute_toolchain_manifest_id(core)

    # Persisted artifact includes created_utc and the computed id.
    manifest = dict(core)
    manifest.update(
        {
            "toolchain_manifest_id": toolchain_manifest_id,
            "created_utc": created_utc,
        }
    )
    return manifest
