from __future__ import annotations

"""
Archive Subsystem — Objects (IMPLEMENTATION ONLY)

Implements:
- ArchiveEntry v1
- UnresolvedItemEntry v1

LOCKED GOVERNANCE ENFORCED:
- Evidence snapshot binding (required)
- Policy snapshot binding (required)
- Schema version enforcement (hard-fail)
- Stop-state algebra (no new states)
- Authoritative vs descriptive separation
- Deterministic IDs via archive.ids
- No side effects, no I/O
"""

from dataclasses import dataclass, field
from typing import Any, Dict, Optional, Tuple

from aletheia_forensis.archive.ids import (
    archive_entry_id,
    unresolved_item_entry_id,
)
from aletheia_forensis.schema.registry import validate_schema
from aletheia_forensis.core.constants import STOP_STATES


# ─────────────────────────────────────────────────────────────────────────────
# Schema versions (LOCKED)
# ─────────────────────────────────────────────────────────────────────────────

ARCHIVE_ENTRY_SCHEMA_VERSION = "ArchiveEntrySchema:1"
UNRESOLVED_ITEM_SCHEMA_VERSION = "UnresolvedItemEntrySchema:1"


# ─────────────────────────────────────────────────────────────────────────────
# ArchiveEntry
# ─────────────────────────────────────────────────────────────────────────────

@dataclass(frozen=True)
class ArchiveEntry:
    """
    Canonical, resolved archive entry.

    Represents a single, resolved movie identity
    with its selected quality instance.

    Descriptive fields (names, paths) are non-authoritative.
    """
    schema_version: str
    evidence_snapshot_id: str
    policy_snapshot_id: str

    identity_object_id: str
    quality_object_id: Optional[str]

    rendered_name: Optional[str]
    naming_template_id: Optional[str]
    naming_profile_id: Optional[str]

    metadata: Dict[str, Any] = field(default_factory=dict)

    archive_entry_id: str = field(init=False)

    def __post_init__(self):
        # Schema version enforcement
        if self.schema_version != ARCHIVE_ENTRY_SCHEMA_VERSION:
            raise ValueError(f"Unsupported schema_version: {self.schema_version}")

        # Required bindings
        if not self.evidence_snapshot_id or not self.policy_snapshot_id:
            raise ValueError("Missing evidence_snapshot_id or policy_snapshot_id")

        if not self.identity_object_id:
            raise ValueError("Missing identity_object_id")

        # Validate schema
        validate_schema(self.to_dict(), ARCHIVE_ENTRY_SCHEMA_VERSION)

        # Deterministic ID
        object.__setattr__(
            self,
            "archive_entry_id",
            archive_entry_id(self.to_dict(include_id=False)),
        )

    def to_dict(self, *, include_id: bool = True) -> Dict[str, Any]:
        d = {
            "schema_version": self.schema_version,
            "evidence_snapshot_id": self.evidence_snapshot_id,
            "policy_snapshot_id": self.policy_snapshot_id,
            "identity_object_id": self.identity_object_id,
            "quality_object_id": self.quality_object_id,
            "rendered_name": self.rendered_name,
            "naming_template_id": self.naming_template_id,
            "naming_profile_id": self.naming_profile_id,
            "metadata": self.metadata,
        }
        if include_id:
            d["archive_entry_id"] = self.archive_entry_id
        return d


# ─────────────────────────────────────────────────────────────────────────────
# UnresolvedItemEntry
# ─────────────────────────────────────────────────────────────────────────────

@dataclass(frozen=True)
class UnresolvedItemEntry:
    """
    Canonical unresolved catalog entry.

    Represents an identity or quality decision that
    could not be resolved due to:
    - insufficient evidence
    - conflict
    - structural halt
    """
    schema_version: str
    evidence_snapshot_id: str
    policy_snapshot_id: str

    stop_state: str
    reason_codes: Tuple[str, ...]

    related_object_ids: Tuple[str, ...] = ()

    unresolved_item_entry_id: str = field(init=False)

    def __post_init__(self):
        # Schema version enforcement
        if self.schema_version != UNRESOLVED_ITEM_SCHEMA_VERSION:
            raise ValueError(f"Unsupported schema_version: {self.schema_version}")

        # Required bindings
        if not self.evidence_snapshot_id or not self.policy_snapshot_id:
            raise ValueError("Missing evidence_snapshot_id or policy_snapshot_id")

        # Stop-state algebra enforcement
        if self.stop_state not in STOP_STATES:
            raise ValueError(f"Invalid stop_state: {self.stop_state}")

        if not self.reason_codes:
            raise ValueError("UnresolvedItemEntry requires at least one reason_code")

        # Validate schema
        validate_schema(self.to_dict(), UNRESOLVED_ITEM_SCHEMA_VERSION)

        # Deterministic ID
        object.__setattr__(
            self,
            "unresolved_item_entry_id",
            unresolved_item_entry_id(self.to_dict(include_id=False)),
        )

    def to_dict(self, *, include_id: bool = True) -> Dict[str, Any]:
        d = {
            "schema_version": self.schema_version,
            "evidence_snapshot_id": self.evidence_snapshot_id,
            "policy_snapshot_id": self.policy_snapshot_id,
            "stop_state": self.stop_state,
            "reason_codes": list(self.reason_codes),
            "related_object_ids": list(self.related_object_ids),
        }
        if include_id:
            d["unresolved_item_entry_id"] = self.unresolved_item_entry_id
        return d