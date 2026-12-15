"""
Subsystem 8 — Advisory Intelligence Layer
Deterministic ID generation for RetrievalSet artifacts.
"""

from __future__ import annotations

import json
from typing import Dict, Any

from blake3 import blake3


def _blake3_hex(data: bytes) -> str:
    return blake3(data).hexdigest()


def compute_retrieval_set_id(retrieval_set: Dict[str, Any]) -> str:
    """
    Deterministic RetrievalSet ID.

    ID material includes:
    - schema_version
    - sources (entire structure)
    - items (excerpt_hash, excerpt_text, rationale)
    - retrieval_timestamp EXCLUDED (audit-only)
    """

    material = {
        "schema_version": retrieval_set["schema_version"],
        "sources": retrieval_set["sources"],
        "items": retrieval_set["items"],
    }

    canonical = json.dumps(
        material,
        sort_keys=True,
        separators=(",", ":"),
    )

    return _blake3_hex(canonical.encode("utf-8"))
