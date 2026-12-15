# Historical standalone artifact — src/aletheia_forensis/dupe_mislabel/ids.py

Conversation: 4b (697e876d-4aa0-8331-bfcc-5b5d3257f764)
Raw JSON message ID: afbcafeb-7457-4503-8702-d93035dbbcb5
Payload ordinal: 52
Original path: src/aletheia_forensis/dupe_mislabel/ids.py

Historical versioned candidate. Not current canonical implementation and not executed here.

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
