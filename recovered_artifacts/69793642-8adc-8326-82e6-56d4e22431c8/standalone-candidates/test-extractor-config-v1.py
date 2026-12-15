# Historical test artifact — src/aletheia_forensis/tests/test_extractor_config.py

Conversation: 1b (69793642-8adc-8326-82e6-56d4e22431c8)
Raw JSON message ID: 4e77dcf2-75f4-4758-9628-9c4e0c0883df
Raw fenced payload ordinal: 76
Original path: src/aletheia_forensis/tests/test_extractor_config.py

Historical test payload, not executed in the current repository. Preserve as a versioned candidate.

import blake3

from aletheia_forensis.provenance.extractor_config import ExtractorConfig
from aletheia_forensis.util.canonical_json import canonical_json_bytes


def test_extractor_config_hash_protocol():
    cfg = ExtractorConfig(schema_version="ExtractorConfigSchema:1", settings={})
    obj = cfg.to_json_obj()

    payload = b"ExtractorConfig:v1\n" + canonical_json_bytes(obj) + b"\n"
    expected = "blake3:" + blake3.blake3(payload).hexdigest()

    assert cfg.config_hash() == expected
