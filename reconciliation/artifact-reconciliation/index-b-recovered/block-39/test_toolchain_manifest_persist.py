from __future__ import annotations

from pathlib import Path
import tempfile

import pytest

from aletheia_forensis.toolchain.build import build_toolchain_manifest
from aletheia_forensis.toolchain.persist import (
    persist_toolchain_manifest,
    ToolchainManifestPersistError,
)


def _fake_id(hexch: str) -> str:
    # Must be lowercase hex for schema: [0-9a-f]
    assert hexch in "0123456789abcdef"
    return "blake3:" + (hexch * 64)


def test_toolchain_manifest_persist_write_once_and_idempotent():
    m = build_toolchain_manifest(
        policy_snapshot_id=_fake_id("a"),
        tools=[{"name": "ffprobe", "version_string": "1", "binary_hash": _fake_id("b"), "config_hash": None}],
        platform_fp={"os": "Linux", "kernel": "k", "arch": "x86_64"},
        created_utc="2026-01-31T00:00:00Z",
    )

    with tempfile.TemporaryDirectory() as td:
        root = Path(td) / "evidence_store"
        p1 = persist_toolchain_manifest(root_evidence_dir=root, toolchain_manifest=m)
        p2 = persist_toolchain_manifest(root_evidence_dir=root, toolchain_manifest=m)
        assert p1 == p2
        assert p1.exists()


def test_toolchain_manifest_persist_collision_different_bytes_hard_fails():
    m1 = build_toolchain_manifest(
        policy_snapshot_id=_fake_id("a"),
        tools=[{"name": "ffprobe", "version_string": "1", "binary_hash": _fake_id("b"), "config_hash": None}],
        platform_fp={"os": "Linux", "kernel": "k", "arch": "x86_64"},
        created_utc="2026-01-31T00:00:00Z",
    )

    # Same core => same ID, but different created_utc => different bytes => collision.
    m2 = dict(m1)
    m2["created_utc"] = "2026-01-31T00:00:01Z"

    with tempfile.TemporaryDirectory() as td:
        root = Path(td) / "evidence_store"
        persist_toolchain_manifest(root_evidence_dir=root, toolchain_manifest=m1)
        with pytest.raises(ToolchainManifestPersistError):
            persist_toolchain_manifest(root_evidence_dir=root, toolchain_manifest=m2)
