# Historical source artifact — src/aletheia_forensis/provenance/extractor_config.py

Conversation: 1b (69793642-8adc-8326-82e6-56d4e22431c8)
Raw JSON message ID: 4e77dcf2-75f4-4758-9628-9c4e0c0883df
Raw fenced payload ordinal: 74
Language: python
Disposition: Complete file explicitly labeled as entire file.

The code below is preserved as recovered historical content. It is not declared the current canonical version and has not been executed in this repository.

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict

from aletheia_forensis.ids.primitives import compute_extractor_config_hash

SUPPORTED_EXTRACTOR_CONFIG_SCHEMA_VERSIONS = {"ExtractorConfigSchema:1"}


class ExtractorConfigError(ValueError):
    pass


@dataclass(frozen=True)
class ExtractorConfig:
    """
    AUTHORITATIVE extractor configuration.

    LOCKED schema:
      {
        "schema_version": "ExtractorConfigSchema:1",
        "settings": {}
      }

    Notes:
    - 'settings' MUST exist even if empty
    - No floats / non-JSON-native types are permitted (enforced via canonical_json)
    """
    schema_version: str
    settings: Dict[str, Any]

    def to_json_obj(self) -> dict:
        return {
            "schema_version": self.schema_version,
            "settings": self.settings,
        }

    @staticmethod
    def validate_json_obj(obj: Any) -> None:
        if not isinstance(obj, dict):
            raise ExtractorConfigError("ExtractorConfig must be a JSON object")

        sv = obj.get("schema_version")
        if sv not in SUPPORTED_EXTRACTOR_CONFIG_SCHEMA_VERSIONS:
            raise ExtractorConfigError(f"Unsupported ExtractorConfig schema_version: {sv!r}")

        if "settings" not in obj:
            raise ExtractorConfigError("ExtractorConfig missing required field: settings")

        settings = obj["settings"]
        if not isinstance(settings, dict):
            raise ExtractorConfigError("ExtractorConfig.settings must be a JSON object")

        # Keys must be strings; values validated indirectly by canonical_json during hashing/serialization
        for k in settings.keys():
            if not isinstance(k, str):
                raise ExtractorConfigError("ExtractorConfig.settings keys must be strings")

    @classmethod
    def from_json_obj(cls, obj: Any) -> "ExtractorConfig":
        cls.validate_json_obj(obj)
        return cls(schema_version=obj["schema_version"], settings=obj["settings"])

    def config_hash(self) -> str:
        """
        LOCKED hash:
          blake3("ExtractorConfig:v1\\n" + canonical_json(config_obj) + "\\n")
        """
        return compute_extractor_config_hash(self.to_json_obj())
