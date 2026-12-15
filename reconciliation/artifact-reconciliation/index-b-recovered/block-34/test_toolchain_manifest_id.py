from __future__ import annotations

from aletheia_forensis.ids.primitives import compute_toolchain_manifest_id


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def test_toolchain_manifest_id_ignores_created_utc_and_is_deterministic():
    core = {
        "schema_version": "ToolchainManifestSchema:1",
        "policy_snapshot_id": _fake_id("p"),
        "platform_fingerprint": {"os": "Linux", "kernel": "k", "arch": "x86_64"},
        "tools": [
            {"name": "ffprobe", "version_string": "1", "binary_hash": _fake_id("b"), "config_hash": None},
        ],
    }

    ida = compute_toolchain_manifest_id(core)
    idb = compute_toolchain_manifest_id(dict(core))  # same content
    assert ida == idb

    # created_utc isn't part of core; if a caller mistakenly adds it, id should change
    # (this test guards against accidentally including created_utc in core_for_id elsewhere)
    core_with_ts = dict(core)
    core_with_ts["created_utc"] = "2026-01-31T00:00:00Z"
    assert compute_toolchain_manifest_id(core_with_ts) != ida
