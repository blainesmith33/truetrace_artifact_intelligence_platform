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
