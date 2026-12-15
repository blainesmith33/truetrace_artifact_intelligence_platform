from __future__ import annotations

import pytest

from aletheia_forensis.toolchain.build import build_toolchain_manifest
from aletheia_forensis.toolchain.validate import (
    validate_toolchain_manifest_strict,
    ToolchainManifestValidationError,
)


def _fake_id(hexch: str) -> str:
    # Must be lowercase hex for schema: [0-9a-f]
    assert hexch in "0123456789abcdef"
    return "blake3:" + (hexch * 64)


def test_toolchain_manifest_strict_validate_accepts_valid_manifest():
    m = build_toolchain_manifest(
        policy_snapshot_id=_fake_id("a"),
        tools=[{"name": "ffprobe", "version_string": "1", "binary_hash": _fake_id("b"), "config_hash": None}],
        platform_fp={"os": "Linux", "kernel": "k", "arch": "x86_64"},
        created_utc="2026-01-31T00:00:00Z",
    )
    validate_toolchain_manifest_strict(m)


def test_toolchain_manifest_strict_validate_rejects_unknown_schema_version():
    m = {
        "schema_version": "ToolchainManifestSchema:999",
        "toolchain_manifest_id": _fake_id("c"),
        "created_utc": "2026-01-31T00:00:00Z",
        "platform_fingerprint": {"os": "Linux", "kernel": "k", "arch": "x86_64"},
        "tools": [{"name": "ffprobe", "version_string": "1", "binary_hash": _fake_id("d"), "config_hash": None}],
        "policy_snapshot_id": _fake_id("e"),
    }
    with pytest.raises(ToolchainManifestValidationError):
        validate_toolchain_manifest_strict(m)
