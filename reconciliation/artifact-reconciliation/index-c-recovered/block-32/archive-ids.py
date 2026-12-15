from __future__ import annotations

"""
Archive Subsystem — IDs (IMPLEMENTATION ONLY)

Deterministic ID generation for **Subsystem 7 — Naming & Archive** artifacts.

GOVERNANCE:
- Content-addressed
- Canonical JSON bytes
- Blake3 hashing
- No shared/global ID helpers
"""

from typing import Any, Dict

from blake3 import blake3

from aletheia_forensis.util.canonical_json import canonical_json_bytes


def _canonical_id(payload: Dict[str, Any]) -> str:
    data = canonical_json_bytes(payload)
    h = blake3(data).hexdigest()
    return f"blake3:{h}"


def archive_entry_id(payload: Dict[str, Any]) -> str:
    return _canonical_id(payload)


def unresolved_item_entry_id(payload: Dict[str, Any]) -> str:
    return _canonical_id(payload)


def naming_proposal_id(payload: Dict[str, Any]) -> str:
    return _canonical_id(payload)
