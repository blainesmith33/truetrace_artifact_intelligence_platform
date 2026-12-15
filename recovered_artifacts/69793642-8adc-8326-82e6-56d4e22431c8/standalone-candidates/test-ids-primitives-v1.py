# Historical test artifact — src/aletheia_forensis/tests/test_ids_primitives.py

Conversation: 1b (69793642-8adc-8326-82e6-56d4e22431c8)
Raw JSON message ID: 302b34b4-18eb-4ea3-be0e-bc28a287509b
Raw fenced payload ordinal: 37
Original path: src/aletheia_forensis/tests/test_ids_primitives.py

Historical test payload, not executed in the current repository. Preserve as a versioned candidate.

from aletheia_forensis.ids.primitives import (
    compute_policy_snapshot_id,
    compute_extractor_config_hash,
    compute_extractor_manifest_binary_hash,
)
from aletheia_forensis.util.canonical_json import canonical_json_bytes
import blake3


def test_policy_snapshot_id_bytes_protocol():
    policy = {"b": 2, "a": 1}
    cj = canonical_json_bytes(policy)
    assert cj == b'{"a":1,"b":2}'

    payload = b"PolicySnapshot:v1\n" + cj + b"\n"
    expected = "blake3:" + blake3.blake3(payload).hexdigest()
    assert compute_policy_snapshot_id(policy) == expected


def test_extractor_config_hash_bytes_protocol():
    cfg = {"schema_version": "ExtractorConfigSchema:1", "settings": {}}
    payload = b"ExtractorConfig:v1\n" + canonical_json_bytes(cfg) + b"\n"
    expected = "blake3:" + blake3.blake3(payload).hexdigest()
    assert compute_extractor_config_hash(cfg) == expected


def test_extractor_manifest_hash_bytes_protocol():
    manifest = {"files": [{"path": "x.py", "hash": "blake3:00"}]}
    payload = b"ExtractorManifest:v1\n" + canonical_json_bytes(manifest) + b"\n"
    expected = "blake3:" + blake3.blake3(payload).hexdigest()
    assert compute_extractor_manifest_binary_hash(manifest) == expected
