from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict
import json
import re

import jsonschema

from aletheia_forensis.toolchain.schema import SUPPORTED_TOOLCHAIN_MANIFEST_SCHEMA_VERSIONS

_ID_RE = re.compile(r"^blake3:[0-9a-f]{64}$")


class ToolchainManifestValidationError(ValueError):
    code = "TOOLCHAIN_MANIFEST_VALIDATION_ERROR"


@dataclass(frozen=True)
class _SchemaCache:
    schema: Dict[str, Any]


_SCHEMA_CACHE: _SchemaCache | None = None


def _load_schema() -> Dict[str, Any]:
    global _SCHEMA_CACHE
    if _SCHEMA_CACHE is not None:
        return _SCHEMA_CACHE.schema

    here = Path(__file__).resolve().parent
    schema_path = here / "schemas" / "toolchain_manifest.schema.json"
    if not schema_path.exists():
        raise ToolchainManifestValidationError(f"Missing schema file: {schema_path}")

    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    _SCHEMA_CACHE = _SchemaCache(schema=schema)
    return schema


def validate_toolchain_manifest_strict(obj: Dict[str, Any]) -> None:
    """
    Strict validation:
    - unknown schema_version hard-fails
    - JSON Schema validation enforced
    - required IDs must match blake3:<hex> pattern
    """
    if not isinstance(obj, dict):
        raise ToolchainManifestValidationError("ToolchainManifest must be a dict")

    sv = obj.get("schema_version")
    if sv not in SUPPORTED_TOOLCHAIN_MANIFEST_SCHEMA_VERSIONS:
        raise ToolchainManifestValidationError(f"Unsupported schema_version: {sv!r}")

    schema = _load_schema()
    try:
        jsonschema.validate(instance=obj, schema=schema)
    except jsonschema.ValidationError as e:
        raise ToolchainManifestValidationError(str(e)) from e

    tid = obj.get("toolchain_manifest_id")
    if not (isinstance(tid, str) and _ID_RE.match(tid)):
        raise ToolchainManifestValidationError("toolchain_manifest_id must be 'blake3:<hex>'")

    pid = obj.get("policy_snapshot_id")
    if not (isinstance(pid, str) and _ID_RE.match(pid)):
        raise ToolchainManifestValidationError("policy_snapshot_id must be 'blake3:<hex>'")

    # tools[].binary_hash and tools[].config_hash patterns are enforced by schema, but keep
    # this explicit guardrail in case of schema changes.
    tools = obj.get("tools", [])
    if not isinstance(tools, list):
        raise ToolchainManifestValidationError("tools must be a list")
    for t in tools:
        if not isinstance(t, dict):
            raise ToolchainManifestValidationError("tools entries must be objects")
        bh = t.get("binary_hash")
        if not (isinstance(bh, str) and _ID_RE.match(bh)):
            raise ToolchainManifestValidationError("tools[].binary_hash must be 'blake3:<hex>'")
        ch = t.get("config_hash")
        if ch is not None and not (isinstance(ch, str) and _ID_RE.match(ch)):
            raise ToolchainManifestValidationError("tools[].config_hash must be 'blake3:<hex>' or null")
