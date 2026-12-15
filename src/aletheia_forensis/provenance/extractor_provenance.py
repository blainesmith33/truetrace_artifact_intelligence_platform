from __future__ import annotations

from dataclasses import dataclass
import re
from typing import Any, Dict, Literal, Optional

from aletheia_forensis.provenance.extractor_config import ExtractorConfig

SUPPORTED_EXTRACTOR_PROVENANCE_SCHEMA_VERSIONS = {"ExtractorProvenanceSchema:1"}

# LOCKED: fixed identifier strings only (drift-proof).
# Extend this set deliberately when you add new extractors.
ALLOWED_EXTRACTOR_NAMES = {
    "ffprobe",
    "ffmpeg",
    "mediainfo",
    "aletheia_forensis_manifest",  # Phase-2 fallback: manifest-hashed "python extractor"
}

BinaryHashMethod = Literal["executable_bytes", "manifest_v1", "wheel_bytes"]


class ExtractorProvenanceError(ValueError):
    pass


@dataclass(frozen=True)
class ExtractorProvenance:
    """
    AUTHORITATIVE provenance for any extractor used to produce evidence.

    LOCKED schema:
      {
        "schema_version": "ExtractorProvenanceSchema:1",
        "extractor_name": "string (allowlist)",
        "extractor_binary_hash": "blake3:<hex>",
        "extractor_binary_hash_method": "executable_bytes|manifest_v1|wheel_bytes",
        "extractor_config_hash": "blake3:<hex>"
      }
    """
    schema_version: str
    extractor_name: str
    extractor_binary_hash: str
    extractor_binary_hash_method: BinaryHashMethod
    extractor_config_hash: str

    def to_json_obj(self) -> dict:
        return {
            "schema_version": self.schema_version,
            "extractor_name": self.extractor_name,
            "extractor_binary_hash": self.extractor_binary_hash,
            "extractor_binary_hash_method": self.extractor_binary_hash_method,
            "extractor_config_hash": self.extractor_config_hash,
        }

    @staticmethod
    def validate_json_obj(obj: Any) -> None:
        if not isinstance(obj, dict):
            raise ExtractorProvenanceError("ExtractorProvenance must be a JSON object")

        sv = obj.get("schema_version")
        if sv not in SUPPORTED_EXTRACTOR_PROVENANCE_SCHEMA_VERSIONS:
            raise ExtractorProvenanceError(f"Unsupported ExtractorProvenance schema_version: {sv!r}")

        for k in (
            "extractor_name",
            "extractor_binary_hash",
            "extractor_binary_hash_method",
            "extractor_config_hash",
        ):
            if k not in obj:
                raise ExtractorProvenanceError(f"ExtractorProvenance missing required field: {k}")

        if set(obj) != {"schema_version", "extractor_name", "extractor_binary_hash", "extractor_binary_hash_method", "extractor_config_hash"}:
            raise ExtractorProvenanceError("Unknown provenance fields")
        name = obj["extractor_name"]
        if not isinstance(name, str):
            raise ExtractorProvenanceError("extractor_name must be a string")
        if name not in ALLOWED_EXTRACTOR_NAMES:
            raise ExtractorProvenanceError(f"extractor_name not in allowlist: {name!r}")

        bh = obj["extractor_binary_hash"]
        if not (isinstance(bh, str) and re.fullmatch(r"blake3:[a-f0-9]{64}", bh)):
            raise ExtractorProvenanceError("extractor_binary_hash must be 'blake3:<hex>'")

        method = obj["extractor_binary_hash_method"]
        if method not in ("executable_bytes", "manifest_v1", "wheel_bytes"):
            raise ExtractorProvenanceError("extractor_binary_hash_method is invalid")

        ch = obj["extractor_config_hash"]
        if not (isinstance(ch, str) and re.fullmatch(r"blake3:[a-f0-9]{64}", ch)):
            raise ExtractorProvenanceError("extractor_config_hash must be 'blake3:<hex>'")

    @classmethod
    def from_json_obj(cls, obj: Any) -> "ExtractorProvenance":
        cls.validate_json_obj(obj)
        return cls(
            schema_version=obj["schema_version"],
            extractor_name=obj["extractor_name"],
            extractor_binary_hash=obj["extractor_binary_hash"],
            extractor_binary_hash_method=obj["extractor_binary_hash_method"],
            extractor_config_hash=obj["extractor_config_hash"],
        )

    @classmethod
    def from_parts(
        cls,
        *,
        extractor_name: str,
        extractor_binary_hash: str,
        extractor_binary_hash_method: BinaryHashMethod,
        extractor_config: ExtractorConfig,
        schema_version: str = "ExtractorProvenanceSchema:1",
    ) -> "ExtractorProvenance":
        """
        Construct provenance while guaranteeing internal consistency:
        - extractor_name allowlist enforced
        - extractor_config_hash derived from ExtractorConfig object
        """
        if schema_version not in SUPPORTED_EXTRACTOR_PROVENANCE_SCHEMA_VERSIONS:
            raise ExtractorProvenanceError(f"Unsupported ExtractorProvenance schema_version: {schema_version!r}")

        if extractor_name not in ALLOWED_EXTRACTOR_NAMES:
            raise ExtractorProvenanceError(f"extractor_name not in allowlist: {extractor_name!r}")

        if not (isinstance(extractor_binary_hash, str) and re.fullmatch(r"blake3:[a-f0-9]{64}", extractor_binary_hash)):
            raise ExtractorProvenanceError("extractor_binary_hash must be 'blake3:<hex>'")

        if extractor_binary_hash_method not in ("executable_bytes", "manifest_v1", "wheel_bytes"):
            raise ExtractorProvenanceError("extractor_binary_hash_method is invalid")

        return cls(
            schema_version=schema_version,
            extractor_name=extractor_name,
            extractor_binary_hash=extractor_binary_hash,
            extractor_binary_hash_method=extractor_binary_hash_method,
            extractor_config_hash=extractor_config.config_hash(),
        )
