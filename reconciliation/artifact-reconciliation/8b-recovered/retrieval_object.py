"""
Subsystem 8 — Advisory Intelligence Layer
Typed wrapper for RetrievalSet artifacts (READ-ONLY).
"""

from __future__ import annotations
from typing import Dict, Any, List


class RetrievalSet:
    __slots__ = ("_data",)

    def __init__(self, data: Dict[str, Any]):
        self._data = data

    @property
    def retrieval_set_id(self) -> str:
        return self._data["retrieval_set_id"]

    @property
    def sources(self) -> List[Dict[str, Any]]:
        return list(self._data["sources"])

    @property
    def items(self) -> List[Dict[str, Any]]:
        return list(self._data["items"])

    def to_dict(self) -> Dict[str, Any]:
        return dict(self._data)
