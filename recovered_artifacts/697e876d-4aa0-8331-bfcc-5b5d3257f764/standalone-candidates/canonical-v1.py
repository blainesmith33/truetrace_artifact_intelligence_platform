# Historical standalone artifact — src/aletheia_forensis/dupe_mislabel/canonical.py

Conversation: 4b (697e876d-4aa0-8331-bfcc-5b5d3257f764)
Raw JSON message ID: afbcafeb-7457-4503-8702-d93035dbbcb5
Payload ordinal: 51
Original path: src/aletheia_forensis/dupe_mislabel/canonical.py

Historical versioned candidate. Not current canonical implementation and not executed here.

from __future__ import annotations

import json
from typing import Any


class CanonicalizationError(ValueError):
    pass


def canonical_json_bytes(obj: Any) -> bytes:
    """
    Deterministically serialize an object to canonical JSON bytes.

    Rules:
    - dict keys sorted
    - no insignificant whitespace
    - UTF-8 encoding
    - list order preserved
    - no NaN / Infinity allowed
    """
    try:
        text = json.dumps(
            obj,
            sort_keys=True,
            separators=(",", ":"),
            ensure_ascii=False,
            allow_nan=False,
        )
    except (TypeError, ValueError) as e:
        raise CanonicalizationError(f"Object not canonicalizable: {e}") from e

    return text.encode("utf-8")
