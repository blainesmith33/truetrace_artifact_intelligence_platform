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


def _material_for_id(retrieval_set: Dict[str, Any]) -> Dict[str, Any]:
    """
    Extract the exact ID material for a RetrievalSet.

    ID material includes:
    - schema_version
    - sources (entire structure)
    - items (entire structure)
    Explicitly excludes audit-only fields (e.g., retrieval_timestamp).
    """
    if not isinstance(retrieval_set, dict):
        raise TypeError("retrieval_set must be a dict")

    if "schema_version" not in retrieval_set:
        raise KeyError("retrieval_set missing schema_version")
    if "sources" not in retrieval_set:
        raise KeyError("retrieval_set missing sources")
    if "items" not in retrieval_set:
        raise KeyError("retrieval_set missing items")

    return {
        "schema_version": retrieval_set["schema_version"],
        "sources": retrieval_set["sources"],
        "items": retrieval_set["items"],
    }


def compute_retrieval_set_id(retrieval_set: Dict[str, Any]) -> str:
    """
    Deterministic RetrievalSet ID.

    The ID is derived from a canonical JSON encoding of the ID material:
    - sort_keys=True
    - separators=(",", ":")
    """
    material = _material_for_id(retrieval_set)

    canonical = json.dumps(
        material,
        sort_keys=True,
        separators=(",", ":"),
    )

    return _blake3_hex(canonical.encode("utf-8"))
