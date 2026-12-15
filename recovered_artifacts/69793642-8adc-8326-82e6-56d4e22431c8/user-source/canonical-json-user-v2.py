# src/aletheia_forensis/util/canonical_json.py
import json
import math
from typing import Any

class CanonicalJSONError(ValueError):
    pass

def _reject_non_finite(obj: Any) -> None:
    if isinstance(obj, float):
        if not math.isfinite(obj):
            raise CanonicalJSONError(f"Non-finite float not allowed in canonical JSON: {obj}")
    elif isinstance(obj, dict):
        for k, v in obj.items():
            if not isinstance(k, str):
                raise CanonicalJSONError(
                    f"Non-string dict key not allowed in canonical JSON: {type(k).__name__}"
                )
            _reject_non_finite(v)
    elif isinstance(obj, (list, tuple)):
        for v in obj:
            _reject_non_finite(v)

def canonical_json(data: Any) -> str:
    """
    Canonical JSON serialization (strict).
    - Sorted keys
    - UTF-8
    - No insignificant whitespace
    - Hard-fail on NaN/Infinity
    - Hard-fail on non-string dict keys
    """
    _reject_non_finite(data)
    try:
        return json.dumps(
            data,
            sort_keys=True,
            separators=(",", ":"),
            ensure_ascii=False,
            allow_nan=False,
        )
    except (TypeError, ValueError) as e:
        raise CanonicalJSONError(str(e)) from e

def canonical_json_bytes(data: Any) -> bytes:
    return canonical_json(data).encode("utf-8")