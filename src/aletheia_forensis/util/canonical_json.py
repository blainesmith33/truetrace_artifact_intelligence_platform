"""Canonical JSON serialization reconstructed from Subsystem 1b.

Original source: recovered_artifacts/69793642-8adc-8326-82e6-56d4e22431c8/
standalone-candidates/canonical-json-v1.py (payload 86).
"""
import json
import math
from typing import Any


class CanonicalJSONError(ValueError):
    """Input cannot be represented by the locked canonical JSON contract."""


def _reject_non_finite_and_bad_keys(obj: Any) -> None:
    if isinstance(obj, float):
        if not math.isfinite(obj):
            raise CanonicalJSONError(f"Non-finite float not allowed: {obj}")
    elif isinstance(obj, dict):
        for key, value in obj.items():
            if not isinstance(key, str):
                raise CanonicalJSONError(
                    f"Non-string dict key not allowed: {type(key).__name__}"
                )
            _reject_non_finite_and_bad_keys(value)
    elif isinstance(obj, (list, tuple)):
        for value in obj:
            _reject_non_finite_and_bad_keys(value)


def canonical_json(data: Any) -> str:
    """Sorted keys; compact separators; UTF-8-compatible text; strict values."""
    _reject_non_finite_and_bad_keys(data)
    try:
        return json.dumps(
            data,
            sort_keys=True,
            separators=(",", ":"),
            ensure_ascii=False,
            allow_nan=False,
        )
    except (TypeError, ValueError) as exc:
        raise CanonicalJSONError(str(exc)) from exc


def canonical_json_bytes(data: Any) -> bytes:
    """Authoritative serialization bytes for content-derived identifiers."""
    return canonical_json(data).encode("utf-8")
