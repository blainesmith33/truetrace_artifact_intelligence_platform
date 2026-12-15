from __future__ import annotations

from typing import Any

import blake3

from .canonical import canonical_json_bytes


def blake3_id_from_bytes(data: bytes) -> str:
    """
    Compute a blake3 content ID from raw bytes.
    """
    h = blake3.blake3(data).hexdigest()
    return f"blake3:{h}"


def blake3_id_from_obj(obj: Any) -> str:
    """
    Compute a blake3 content ID from a canonicalized object.
    """
    data = canonical_json_bytes(obj)
    return blake3_id_from_bytes(data)