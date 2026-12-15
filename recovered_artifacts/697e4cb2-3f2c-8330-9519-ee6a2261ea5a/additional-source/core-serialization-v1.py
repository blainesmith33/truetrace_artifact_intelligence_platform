from __future__ import annotations

import json
from typing import Any


def canonical_json_bytes(obj: Any) -> bytes:
    """
    Canonical JSON serialization:
    - UTF-8
    - sorted keys
    - no insignificant whitespace
    This is the input to deterministic IDs.
    """
    return json.dumps(
        obj,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
    ).encode("utf-8")
