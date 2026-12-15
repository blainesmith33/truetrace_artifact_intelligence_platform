# Historical source artifact — src/aletheia_forensis/util/canonical_json.py

Conversation: 1b (69793642-8adc-8326-82e6-56d4e22431c8)
Raw JSON message ID: 56fc60d5-2242-4c36-802d-dced022c5854
Raw fenced payload ordinal: 86
Language: python
Disposition: Complete file explicitly introduced as the file to add.

The code below is preserved as recovered historical content. It is not declared the current canonical version and has not been executed in this repository.

import json
import math
from typing import Any


class CanonicalJSONError(ValueError):
    pass


def _reject_non_finite_and_bad_keys(obj: Any) -> None:
    # Hard-fail on NaN/Infinity and non-string dict keys (drift-proof).
    if isinstance(obj, float):
        if not math.isfinite(obj):
            raise CanonicalJSONError(f"Non-finite float not allowed in canonical JSON: {obj}")
    elif isinstance(obj, dict):
        for k, v in obj.items():
            if not isinstance(k, str):
                raise CanonicalJSONError(
                    f"Non-string dict key not allowed in canonical JSON: {type(k).__name__}"
                )
            _reject_non_finite_and_bad_keys(v)
    elif isinstance(obj, (list, tuple)):
        for v in obj:
            _reject_non_finite_and_bad_keys(v)


def canonical_json(data: Any) -> str:
    """
    Canonical JSON serialization (strict).
    - Sorted keys
    - No insignificant whitespace
    - UTF-8 (via canonical_json_bytes)
    - Hard-fail on NaN/Infinity
    - Hard-fail on non-string dict keys
    """
    _reject_non_finite_and_bad_keys(data)
    try:
        return json.dumps(
            data,
            sort_keys=True,
            separators=(",", ":"),
            ensure_ascii=False,
            allow_nan=False,  # critical
        )
    except (TypeError, ValueError) as e:
        raise CanonicalJSONError(str(e)) from e


def canonical_json_bytes(data: Any) -> bytes:
    """
    The ONLY bytes representation allowed for hashing.
    """
    return canonical_json(data).encode("utf-8")
