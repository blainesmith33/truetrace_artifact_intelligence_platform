"""
Subsystem 8 — Advisory Intelligence Layer
Deterministic binding for retrieval set selection.

This produces the value that MUST appear in:
determinism_envelope["advisory_retrieval_set_id"]
"""

from __future__ import annotations

import json
from typing import List

from blake3 import blake3


def compute_advisory_retrieval_binding_id(retrieval_set_ids: List[str]) -> str:
    """
    Compute a deterministic binding ID for the ordered retrieval_set_ids.

    - Order is significant (intentional)
    - Empty list must be handled by caller as "NONE" (not hashed)
    """
    payload = json.dumps(
        list(retrieval_set_ids),
        separators=(",", ":"),
        ensure_ascii=True,
    ).encode("utf-8")
    return blake3(payload).hexdigest()
