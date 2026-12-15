from __future__ import annotations

"""
Archive Subsystem — Canonical Output Artifacts (IMPLEMENTATION ONLY)

Defines the final, consumable outputs of **Subsystem 7 — Naming & Archive**.

LOCKED GOVERNANCE:
- Outputs are descriptive, not authoritative
- Deterministic ordering
- Evidence-, policy-, and toolchain-bound
- Schema version tagging (hard fail on unknown/unsupported)
"""

from dataclasses import dataclass, field
from typing import Any, Dict, Tuple

from aletheia_forensis.archive.presentation import (
    ArchiveRow,
    UnresolvedRow,
)


ARCHIVE_LIST_SCHEMA_VERSION = "ArchiveListSchema:1"
UNRESOLVED_LIST_SCHEMA_VERSION = "UnresolvedListSchema:1"
CATALOG_OUTPUT_SCHEMA_VERSION = "CatalogOutputSchema:1"


@dataclass(frozen=True)
class ArchiveList:
    """
    Canonical resolved archive list.
    """
    schema_version: str
    evidence_snapshot_id: str
    policy_snapshot_id: str
    toolchain_manifest_id: str

    rows: Tuple[ArchiveRow, ...]

    def __post_init__(self) -> None:
        if self.schema_version != ARCHIVE_LIST_SCHEMA_VERSION:
            raise ValueError(f"Unsupported schema_version: {self.schema_version}")

        if not self.evidence_snapshot_id or not self.policy_snapshot_id or not self.toolchain_manifest_id:
            raise ValueError("Missing required snapshot or toolchain binding")

        for r in self.rows:
            if r.evidence_snapshot_id != self.evidence_snapshot_id:
                raise ValueError("ArchiveRow evidence_snapshot_id mismatch")
            if r.policy_snapshot_id != self.policy_snapshot_id:
                raise ValueError("ArchiveRow policy_snapshot_id mismatch")
            if r.toolchain_manifest_id != self.toolchain_manifest_id:
                raise ValueError("ArchiveRow toolchain_manifest_id mismatch")

    def to_dict(self) -> Dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "evidence_snapshot_id": self.evidence_snapshot_id,
            "policy_snapshot_id": self.policy_snapshot_id,
            "toolchain_manifest_id": self.toolchain_manifest_id,
            "rows": [row.__dict__ for row in self.rows],
        }


@dataclass(frozen=True)
class UnresolvedList:
    """
    Canonical unresolved / halted archive list.
    """
    schema_version: str
    evidence_snapshot_id: str
    policy_snapshot_id: str
    toolchain_manifest_id: str

    rows: Tuple[UnresolvedRow, ...]

    def __post_init__(self) -> None:
        if self.schema_version != UNRESOLVED_LIST_SCHEMA_VERSION:
            raise ValueError(f"Unsupported schema_version: {self.schema_version}")

        if not self.evidence_snapshot_id or not self.policy_snapshot_id or not self.toolchain_manifest_id:
            raise ValueError("Missing required snapshot or toolchain binding")

        for r in self.rows:
            if r.evidence_snapshot_id != self.evidence_snapshot_id:
                raise ValueError("UnresolvedRow evidence_snapshot_id mismatch")
            if r.policy_snapshot_id != self.policy_snapshot_id:
                raise ValueError("UnresolvedRow policy_snapshot_id mismatch")
            if r.toolchain_manifest_id != self.toolchain_manifest_id:
                raise ValueError("UnresolvedRow toolchain_manifest_id mismatch")

    def to_dict(self) -> Dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "evidence_snapshot_id": self.evidence_snapshot_id,
            "policy_snapshot_id": self.policy_snapshot_id,
            "toolchain_manifest_id": self.toolchain_manifest_id,
            "rows": [row.__dict__ for row in self.rows],
        }


@dataclass(frozen=True)
class CatalogOutput:
    """
    Final output artifact of **Subsystem 7 — Naming & Archive**.

    This is the ONLY object that downstream systems should consume.
    """
    schema_version: str
    evidence_snapshot_id: str
    policy_snapshot_id: str
    toolchain_manifest_id: str

    archive: ArchiveList
    unresolved: UnresolvedList

    # Descriptive-only metadata; must not affect determinism or identity.
    metadata: Dict[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if self.schema_version != CATALOG_OUTPUT_SCHEMA_VERSION:
            raise ValueError(f"Unsupported schema_version: {self.schema_version}")

        # Cross-check snapshot and toolchain bindings
        if self.archive.evidence_snapshot_id != self.evidence_snapshot_id:
            raise ValueError("Archive snapshot mismatch")
        if self.unresolved.evidence_snapshot_id != self.evidence_snapshot_id:
            raise ValueError("Unresolved snapshot mismatch")

        if self.archive.policy_snapshot_id != self.policy_snapshot_id:
            raise ValueError("Archive policy mismatch")
        if self.unresolved.policy_snapshot_id != self.policy_snapshot_id:
            raise ValueError("Unresolved policy mismatch")

        if self.archive.toolchain_manifest_id != self.toolchain_manifest_id:
            raise ValueError("Archive toolchain manifest mismatch")
        if self.unresolved.toolchain_manifest_id != self.toolchain_manifest_id:
            raise ValueError("Unresolved toolchain manifest mismatch")

    def to_dict(self) -> Dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "evidence_snapshot_id": self.evidence_snapshot_id,
            "policy_snapshot_id": self.policy_snapshot_id,
            "toolchain_manifest_id": self.toolchain_manifest_id,
            "archive": self.archive.to_dict(),
            "unresolved": self.unresolved.to_dict(),
            "metadata": self.metadata,
        }