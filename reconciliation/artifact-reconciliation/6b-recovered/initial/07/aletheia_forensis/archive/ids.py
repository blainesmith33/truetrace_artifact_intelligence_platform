from __future__ import annotations

"""
Archive Subsystem — IDs (IMPLEMENTATION ONLY)

Defines deterministic ID helpers for Subsystem 6b artifacts.

Scope:
- ArchiveEntry IDs
- UnresolvedItemEntry IDs
- NamingProposal IDs (dry-run only)

LOCKED GOVERNANCE:
- IDs are content-addressed (canonical JSON → blake3)
- IDs bind evidence_snapshot_id and policy_snapshot_id upstream
- This module performs NO I/O and NO inference
"""

from dataclasses import dataclass
from typing import Any, Dict

from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.ids import blake3_hex


# ─────────────────────────────────────────────────────────────────────────────
# Canonical ID helpers
# ─────────────────────────────────────────────────────────────────────────────

def _canonical_id(payload: Dict[str, Any]) -> str:
    """
    Produce a deterministic blake3 ID from canonical JSON bytes.
    """
    data = canonical_json_bytes(payload)
    return f"blake3:{blake3_hex(data)}"


# ─────────────────────────────────────────────────────────────────────────────
# ArchiveEntry ID
# ─────────────────────────────────────────────────────────────────────────────

def archive_entry_id(payload: Dict[str, Any]) -> str:
    """
    Deterministic ID for ArchiveEntry v1.

    Payload MUST already include:
    - schema_version
    - evidence_snapshot_id
    - policy_snapshot_id
    - identity_object_id
    - quality_object_id (if resolved)
    - naming_template_id / naming_profile_id (if rendered)

    Any change → new ID.
    """
    return _canonical_id(payload)


# ─────────────────────────────────────────────────────────────────────────────
# UnresolvedItemEntry ID
# ─────────────────────────────────────────────────────────────────────────────

def unresolved_item_entry_id(payload: Dict[str, Any]) -> str:
    """
    Deterministic ID for UnresolvedItemEntry v1.

    Payload MUST already include:
    - schema_version
    - evidence_snapshot_id
    - policy_snapshot_id
    - stop_state
    - reason codes

    Any change → new ID.
    """
    return _canonical_id(payload)


# ─────────────────────────────────────────────────────────────────────────────
# NamingProposal ID (dry-run only)
# ─────────────────────────────────────────────────────────────────────────────

def naming_proposal_id(payload: Dict[str, Any]) -> str:
    """
    Deterministic ID for NamingProposal (dry-run).

    Payload MUST already include:
    - schema_version
    - evidence_snapshot_id
    - policy_snapshot_id
    - source_path
    - proposed_name
    - naming_template_id / naming_profile_id

    Naming proposals are descriptive and non-authoritative.
    """
    return _canonical_id(payload)