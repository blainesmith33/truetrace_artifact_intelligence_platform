from __future__ import annotations

from typing import Any, Dict

from aletheia_forensis.core.hashing import blake3_hash
from aletheia_forensis.util.canonical_json import canonical_json_bytes


def safety_artifact_id(payload: Dict[str, Any]) -> str:
    """
    Compute a deterministic safety artifact ID.

    ID = "blake3:" + blake3_hash(canonical_json_bytes(payload))

    The payload MUST already include:
    - schema_version
    - artifact_type
    - evidence_snapshot_id
    - policy_snapshot_id
    """
    data = canonical_json_bytes(payload)
    return "blake3:" + blake3_hash(data)
