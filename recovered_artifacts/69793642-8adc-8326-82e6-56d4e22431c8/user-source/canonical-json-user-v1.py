import json
from typing import Any

def canonical_json(data: Any) -> str:
    """
    Canonical JSON serialization.
    - Sorted keys
    - UTF-8
    - No insignificant whitespace
    """
    return json.dumps(
        data,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
    )