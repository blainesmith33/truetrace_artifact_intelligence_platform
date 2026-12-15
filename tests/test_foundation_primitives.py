"""Independent tests of the reconstructed Subsystem 1b foundation slice."""
from __future__ import annotations

import json
import math
import blake3
import pytest

from aletheia_forensis.ids.primitives import (
    blake3_id,
    compute_extractor_config_hash,
    compute_extractor_manifest,
    compute_extractor_manifest_binary_hash,
    compute_file_id,
    compute_policy_snapshot_id,
    list_repo_files,
)
from aletheia_forensis.util.canonical_json import (
    CanonicalJSONError,
    canonical_json,
    canonical_json_bytes,
)


def test_canonical_order_and_compact_unicode():
    assert canonical_json({"b": 2, "a": "é"}) == '{"a":"é","b":2}'
    assert canonical_json_bytes({"b": 2, "a": "é"}) == '{"a":"é","b":2}'.encode("utf-8")


@pytest.mark.parametrize("value", [math.nan, math.inf, -math.inf])
def test_nonfinite_nested_values_fail(value):
    with pytest.raises(CanonicalJSONError):
        canonical_json({"nested": [value]})


def test_nonstring_key_fails():
    with pytest.raises(CanonicalJSONError):
        canonical_json({"nested": {1: "value"}})


def test_unserializable_value_fails():
    with pytest.raises(CanonicalJSONError):
        canonical_json({"set": {1, 2}})


def test_blake3_empty_vector():
    assert blake3_id(b"") == "blake3:" + blake3.blake3(b"").hexdigest()
    assert blake3_id(b"") == (
        "blake3:af1349b9f5f9a1a6a0404dea36dcc949"
        "9bcb25c9adc112b7cc9a93cae41f3262"
    )


def test_domain_separation_and_order_independence():
    policy = {"b": [1, 2], "a": "same"}
    reversed_policy = {"a": "same", "b": [1, 2]}
    assert compute_policy_snapshot_id(policy) == compute_policy_snapshot_id(reversed_policy)
    assert compute_policy_snapshot_id(policy) != compute_extractor_config_hash(policy)
    raw = b'PolicySnapshot:v1\n' + canonical_json_bytes(policy) + b'\n'
    assert compute_policy_snapshot_id(policy) == "blake3:" + blake3.blake3(raw).hexdigest()


def test_manifest_sorting_and_file_ids(tmp_path):
    b = tmp_path / "b.py"
    a = tmp_path / "a.py"
    b.write_bytes(b"B")
    a.write_bytes(b"A")
    assert compute_file_id(a, chunk_size=1) == (blake3_id(b"A"), 1)
    manifest = compute_extractor_manifest(tmp_path, [b, a])
    assert manifest == {"files": [
        {"path": "a.py", "hash": blake3_id(b"A")},
        {"path": "b.py", "hash": blake3_id(b"B")},
    ]}
    assert compute_extractor_manifest_binary_hash(manifest) != blake3_id(
        canonical_json_bytes(manifest)
    )
    assert list_repo_files(tmp_path) == [a, b]


def test_manifest_rejects_paths_outside_root_and_duplicates(tmp_path):
    path = tmp_path / "a.py"
    path.write_bytes(b"x")
    with pytest.raises(ValueError):
        compute_extractor_manifest(tmp_path, [path, path])
    elsewhere = tmp_path.parent / (tmp_path.name + ".other")
    elsewhere.write_bytes(b"x")
    try:
        with pytest.raises(ValueError):
            compute_extractor_manifest(tmp_path, [elsewhere])
    finally:
        elsewhere.unlink()


def test_invalid_chunk_size_does_not_read_file(tmp_path):
    path = tmp_path / "example.py"
    path.write_bytes(b"abc")
    with pytest.raises(ValueError):
        compute_file_id(path, chunk_size=0)
