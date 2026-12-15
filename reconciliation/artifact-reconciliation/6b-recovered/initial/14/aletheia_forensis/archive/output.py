from __future__ import annotations

"""
Archive Subsystem — Canonical Output Artifacts (IMPLEMENTATION ONLY)

Defines the final, consumable outputs of Subsystem 6b.

LOCKED GOVERNANCE:
- Outputs are descriptive, not authoritative
- Deterministic ordering
- Evidence- and policy-bound
- No filesystem paths imply authority
- No decisions or inference performed here
"""

from dataclasses import dataclass, field
from typing import Any, Dict, Tuple

from aletheia_forensis.archive.presentation import (
    ArchiveRow,
    UnresolvedRow,
)
from aletheia_forensis.schema.registry import validate_schema


# ─────────────────────────────────────────────────────────────────────────────
# Schema versions (LOCKED)
# ─────────────────────────────────────────────────────────────────────────────

ARCHIVE_LIST_SCHEMA_VERSION = "ArchiveListSchema:1"
UNRESOLVED_LIST_SCHEMA_VERSION = "UnresolvedListSchema:1"
CATALOG_OUTPUT_SCHEMA_VERSION = "CatalogOutputSchema:1"


# ─────────────────────────────────────────────────────────────────────────────
# ArchiveList
# ─────────────────────────────────────────────────────────────────────────────

@dataclass(frozen=True)
class ArchiveList:
    """
    Canonical resolved archive list.

    Exactly one row per resolved identity.
    Deterministically ordered.
    """
    schema_version: str
    evidence_snapshot_id: str
    policy_snapshot_id: str

    rows: Tuple[ArchiveRow, ...]

    def __post_init__(self):
        if self.schema_version != ARCHIVE_LIST_SCHEMA_VERSION:
            raise ValueError(f"Unsupported schema_version: {self.schema_version}")

        if not self.evidence_snapshot_id or not self.policy_snapshot_id:
            raise ValueError("Missing evidence_snapshot_id or policy_snapshot_id")

        validate_schema(self.to_dict(), ARCHIVE_LIST_SCHEMA_VERSION)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "evidence_snapshot_id": self.evidence_snapshot_id,
            "policy_snapshot_id": self.policy_snapshot_id,
            "rows": [row.__dict__ for row in self.rows],
        }


# ─────────────────────────────────────────────────────────────────────────────
# UnresolvedList
# ─────────────────────────────────────────────────────────────────────────────

@dataclass(frozen=True)
class UnresolvedList:
    """
    Canonical unresolved / halted archive list.

    Contains all unresolved, blocked, or halted items.
    Deterministically ordered.
    """
    schema_version: str
    evidence_snapshot_id: str
    policy_snapshot_id: str

    rows: Tuple[UnresolvedRow, ...]

    def __post_init__(self):
        if self.schema_version != UNRESOLVED_LIST_SCHEMA_VERSION:
            raise ValueError(f"Unsupported schema_version: {self.schema_version}")

        if not self.evidence_snapshot_id or not self.policy_snapshot_id:
            raise ValueError("Missing evidence_snapshot_id or policy_snapshot_id")

        validate_schema(self.to_dict(), UNRESOLVED_LIST_SCHEMA_VERSION)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "evidence_snapshot_id": self.evidence_snapshot_id,
            "policy_snapshot_id": self.policy_snapshot_id,
            "rows": [row.__dict__ for row in self.rows],
        }


# ─────────────────────────────────────────────────────────────────────────────
# CatalogOutput (final Subsystem 6b artifact)
# ─────────────────────────────────────────────────────────────────────────────

@dataclass(frozen=True)
class CatalogOutput:
    """
    Final output artifact of Subsystem 6b.

    This is the ONLY object that downstream systems
    (including run_library) should consume.

    It contains:
    - Canonical resolved archive list
    - Canonical unresolved list
    """
    schema_version: str
    evidence_snapshot_id: str
    policy_snapshot_id: str

    archive: ArchiveList
    unresolved: UnresolvedList

    metadata: Dict[str, Any] = field(default_factory=dict)

    def __post_init__(self):
        if self.schema_version != CATALOG_OUTPUT_SCHEMA_VERSION:
            raise ValueError(f"Unsupported schema_version: {self.schema_version}")

        if not self.evidence_snapshot_id or not self.policy_snapshot_id:
            raise ValueError("Missing evidence_snapshot_id or policy_snapshot_id")

        # Cross-check binding consistency
        if (
            self.archive.evidence_snapshot_id != self.evidence_snapshot_id
            or self.unresolved.evidence_snapshot_id != self.evidence_snapshot_id
        ):
            raise ValueError("Evidence snapshot mismatch in CatalogOutput")

        if (
            self.archive.policy_snapshot_id != self.policy_snapshot_id
            or self.unresolved.policy_snapshot_id != self.policy_snapshot_id
        ):
            raise ValueError("Policy snapshot mismatch in CatalogOutput")

        validate_schema(self.to_dict(), CATALOG_OUTPUT_SCHEMA_VERSION)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "evidence_snapshot_id": self.evidence_snapshot_id,
            "policy_snapshot_id": self.policy_snapshot_id,
            "archive": self.archive.to_dict(),
            "unresolved": self.unresolved.to_dict(),
            "metadata": self.metadata,
        }