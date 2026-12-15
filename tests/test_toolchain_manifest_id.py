from __future__ import annotations

from aletheia_forensis.ids.primitives import compute_toolchain_manifest_id


def _fake_id(hexch: str) -> str:
    # Must be lowercase hex for schema: [0-9a-f]
    assert hexch in "0123456789abcdef"
    return "blake3:" + (hexch * 64)


def test_toolchain_manifest_id_is_deterministic_for_equivalent_objects():
    core_a = {
        "schema_version": "ToolchainManifestSchema:1",
        "policy_snapshot_id": _fake_id("a"),
        "platform_fingerprint": {"os": "Linux", "kernel": "k", "arch": "x86_64"},
        "tools": [
            {"name": "ffprobe", "version_string": "1", "binary_hash": _fake_id("b"), "config_hash": None},
        ],
    }

    # Same data, different dict identity
    core_b = dict(core_a)

    assert compute_toolchain_manifest_id(core_a) == compute_toolchain_manifest_id(core_b)


def test_toolchain_manifest_id_changes_if_created_utc_is_included_in_core():
    core = {
        "schema_version": "ToolchainManifestSchema:1",
        "policy_snapshot_id": _fake_id("a"),
        "platform_fingerprint": {"os": "Linux", "kernel": "k", "arch": "x86_64"},
        "tools": [
            {"name": "ffprobe", "version_string": "1", "binary_hash": _fake_id("b"), "config_hash": None},
        ],
    }

    base = compute_toolchain_manifest_id(core)

    core_with_ts = dict(core)
    core_with_ts["created_utc"] = "2026-01-31T00:00:00Z"
    assert compute_toolchain_manifest_id(core_with_ts) != base
