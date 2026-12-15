from __future__ import annotations

from blake3 import blake3


def blake3_hash(data: bytes) -> str:
    """
    Returns lowercase hex digest of blake3(data).
    Deterministic and stable.
    """
    if not isinstance(data, (bytes, bytearray, memoryview)):
        raise TypeError(f"blake3_hash expects bytes-like, got {type(data)}")
    return blake3(bytes(data)).hexdigest()
