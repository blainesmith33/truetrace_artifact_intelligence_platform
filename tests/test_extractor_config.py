import blake3

from aletheia_forensis.provenance.extractor_config import ExtractorConfig
from aletheia_forensis.util.canonical_json import canonical_json_bytes


def test_extractor_config_hash_protocol():
    cfg = ExtractorConfig(schema_version="ExtractorConfigSchema:1", settings={})
    obj = cfg.to_json_obj()

    payload = b"ExtractorConfig:v1\n" + canonical_json_bytes(obj) + b"\n"
    expected = "blake3:" + blake3.blake3(payload).hexdigest()

    assert cfg.config_hash() == expected
