# Historical test artifact — src/aletheia_forensis/tests/test_extractor_provenance.py

Conversation: 1b (69793642-8adc-8326-82e6-56d4e22431c8)
Raw JSON message ID: bd6d65c3-fca3-443d-91ee-aa8b513efe36
Raw fenced payload ordinal: 188
Original path: src/aletheia_forensis/tests/test_extractor_provenance.py

Historical test payload, not executed in the current repository. Preserve as a versioned candidate.

import pytest

from aletheia_forensis.provenance.extractor_config import ExtractorConfig
from aletheia_forensis.provenance.extractor_provenance import ExtractorProvenance


def test_extractor_provenance_from_parts_binds_config_hash():
    cfg = ExtractorConfig(schema_version="ExtractorConfigSchema:1", settings={})
    prov = ExtractorProvenance.from_parts(
        extractor_name="ffprobe",
        extractor_binary_hash="blake3:" + "0" * 64,
        extractor_binary_hash_method="executable_bytes",
        extractor_config=cfg,
    )
    assert prov.extractor_config_hash == cfg.config_hash()


def test_extractor_provenance_allowlist_enforced():
    cfg = ExtractorConfig(schema_version="ExtractorConfigSchema:1", settings={})
    with pytest.raises(ValueError):
        ExtractorProvenance.from_parts(
            extractor_name="FFPROBE",  # not allowed (case drift)
            extractor_binary_hash="blake3:" + "0" * 64,
            extractor_binary_hash_method="executable_bytes",
            extractor_config=cfg,
        )
