# src/aletheia_forensis/core/hashing.py

from __future__ import annotations

from blake3 import blake3


def blake3_hash(data: bytes) -> str:
    """
    Deterministic blake3 hex digest for bytes-like input.
    """
    if not isinstance(data, (bytes, bytearray, memoryview)):
        raise TypeError(f"blake3_hash expects bytes-like, got {type(data)}")
    return blake3(bytes(data)).hexdigest()
