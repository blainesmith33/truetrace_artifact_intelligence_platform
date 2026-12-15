"""
Subsystem 8 — Advisory Intelligence Layer
Typed wrapper for AdvisoryPacket artifacts.

This object is READ-ONLY and NON-AUTHORITATIVE.
It exists only to:
- provide safe attribute access
- make validation explicit
- support audit / display layers
"""

from __future__ import annotations
from typing import Dict, Any, List


class AdvisoryPacket:
    __slots__ = ("_data",)

    def __init__(self, data: Dict[str, Any]):
        self._data = data

    # ─────────────────────────────────────────────
    # Identity & binding
    # ─────────────────────────────────────────────

    @property
    def advisory_packet_id(self) -> str:
        return self._data["advisory_packet_id"]

    @property
    def evidence_snapshot_id(self) -> str:
        return self._data["evidence_snapshot_id"]

    @property
    def policy_snapshot_id(self) -> str:
        return self._data["policy_snapshot_id"]

    # ─────────────────────────────────────────────
    # Governance
    # ─────────────────────────────────────────────

    @property
    def stop_state(self) -> str:
        return self._data["stop_state"]

    @property
    def advisory_banner(self) -> str:
        return self._data["advisory_banner"]

    # ─────────────────────────────────────────────
    # Content
    # ─────────────────────────────────────────────

    @property
    def sections(self) -> List[Dict[str, Any]]:
        return list(self._data["advisory_sections"])

    @property
    def retrieval_set_ids(self) -> List[str]:
        return list(self._data["retrieval_set_ids"])

    # ─────────────────────────────────────────────
    # Raw access (explicit)
    # ─────────────────────────────────────────────

    def to_dict(self) -> Dict[str, Any]:
        return dict(self._data)
