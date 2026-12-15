from __future__ import annotations

"""
Archive Subsystem — Objects (IMPLEMENTATION ONLY)

Implements:
- ArchiveEntry v1
- UnresolvedItemEntry v1

LOCKED GOVERNANCE ENFORCED:
- Evidence snapshot binding (required)
- Policy snapshot binding (required)
- Toolchain manifest binding (required for persisted artifacts)
- Schema version tagging (hard fail on unknown/unsupported)
- Stop-state algebra enforcement for unresolved items
- Deterministic ID payloads (no descriptive metadata influence)
"""

from dataclasses import dataclass, field
from typing import Any, Dict, Optional, Tuple

from aletheia_forensis.archive.ids import (
    archive_entry_id,
    unresolved_item_entry_id,
)


ARCHIVE_ENTRY_SCHEMA_VERSION = "ArchiveEntrySchema:1"
UNRESOLVED_ITEM_SCHEMA_VERSION = "UnresolvedItemEntrySchema:1"

# Authoritative stop-state algebra (LOCKED)
_ALLOWED_STOP_STATES: Tuple[str, ...] = (
    "RESOLVED",
    "UNKNOWN",
    "UNKNOWN_PENDING",
    "BLOCKED_HUMAN",
    "CONFLICT",
    "HALT_CONFLICT",
    "HALT_STRUCTURAL",
)


def _require_non_empty(name: str, value: str) -> None:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Missing or invalid {name}")


def _require_non_empty_str_tuple(name: str, values: Tuple[str, ...], *, min_items: int = 0) -> None:
    if not isinstance(values, tuple):
        raise ValueError(f"Invalid {name}: expected tuple")
    if len(values) < min_items:
        raise ValueError(f"Invalid {name}: requires at least {min_items} item(s)")
    for v in values:
        if not isinstance(v, str) or not v.strip():
            raise ValueError(f"Invalid {name}: contains empty item")


def _canonicalize_string_tuple(values: Tuple[str, ...]) -> Tuple[str, ...]:
    # Stable canonical order; also strips whitespace-only values earlier via validation.
    return tuple(sorted(values))


@dataclass(frozen=True)
class ArchiveEntry:
    schema_version: str
    evidence_snapshot_id: str
    policy_snapshot_id: str
    toolchain_manifest_id: str

    identity_object_id: str
    quality_object_id: Optional[str]

    rendered_name: Optional[str]
    naming_template_id: Optional[str]
    naming_profile_id: Optional[str]

    # Descriptive-only; must not affect identity-bearing IDs.
    metadata: Dict[str, Any] = field(default_factory=dict)

    archive_entry_id: str = field(init=False)

    def __post_init__(self) -> None:
        if self.schema_version != ARCHIVE_ENTRY_SCHEMA_VERSION:
            raise ValueError(f"Unsupported schema_version: {self.schema_version}")

        _require_non_empty("evidence_snapshot_id", self.evidence_snapshot_id)
        _require_non_empty("policy_snapshot_id", self.policy_snapshot_id)
        _require_non_empty("toolchain_manifest_id", self.toolchain_manifest_id)
        _require_non_empty("identity_object_id", self.identity_object_id)

        if self.quality_object_id is not None and (not isinstance(self.quality_object_id, str) or not self.quality_object_id.strip()):
            raise ValueError("Invalid quality_object_id")

        # Compute ID from a deterministic, governance-compliant payload (metadata excluded).
        object.__setattr__(
            self,
            "archive_entry_id",
            archive_entry_id(self._id_payload()),
        )

    def _id_payload(self) -> Dict[str, Any]:
        # IMPORTANT: metadata is descriptive and must not influence IDs.
        return {
            "schema_version": self.schema_version,
            "evidence_snapshot_id": self.evidence_snapshot_id,
            "policy_snapshot_id": self.policy_snapshot_id,
            "toolchain_manifest_id": self.toolchain_manifest_id,
            "identity_object_id": self.identity_object_id,
            "quality_object_id": self.quality_object_id,
            "rendered_name": self.rendered_name,
            "naming_template_id": self.naming_template_id,
            "naming_profile_id": self.naming_profile_id,
        }

    def to_dict(self, *, include_id: bool = True) -> Dict[str, Any]:
        d: Dict[str, Any] = {
            "schema_version": self.schema_version,
            "evidence_snapshot_id": self.evidence_snapshot_id,
            "policy_snapshot_id": self.policy_snapshot_id,
            "toolchain_manifest_id": self.toolchain_manifest_id,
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


@dataclass(frozen=True)
class UnresolvedItemEntry:
    schema_version: str
    evidence_snapshot_id: str
    policy_snapshot_id: str
    toolchain_manifest_id: str

    stop_state: str
    reason_codes: Tuple[str, ...]

    related_object_ids: Tuple[str, ...] = ()

    unresolved_item_entry_id: str = field(init=False)

    def __post_init__(self) -> None:
        if self.schema_version != UNRESOLVED_ITEM_SCHEMA_VERSION:
            raise ValueError(f"Unsupported schema_version: {self.schema_version}")

        _require_non_empty("evidence_snapshot_id", self.evidence_snapshot_id)
        _require_non_empty("policy_snapshot_id", self.policy_snapshot_id)
        _require_non_empty("toolchain_manifest_id", self.toolchain_manifest_id)

        _require_non_empty("stop_state", self.stop_state)
        if self.stop_state not in _ALLOWED_STOP_STATES:
            raise ValueError(f"Invalid stop_state: {self.stop_state}")

        _require_non_empty_str_tuple("reason_codes", self.reason_codes, min_items=1)
        _require_non_empty_str_tuple("related_object_ids", self.related_object_ids, min_items=0)

        # Canonicalize set-like fields for determinism.
        object.__setattr__(self, "reason_codes", _canonicalize_string_tuple(self.reason_codes))
        object.__setattr__(self, "related_object_ids", _canonicalize_string_tuple(self.related_object_ids))

        object.__setattr__(
            self,
            "unresolved_item_entry_id",
            unresolved_item_entry_id(self._id_payload()),
        )

    def _id_payload(self) -> Dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "evidence_snapshot_id": self.evidence_snapshot_id,
            "policy_snapshot_id": self.policy_snapshot_id,
            "toolchain_manifest_id": self.toolchain_manifest_id,
            "stop_state": self.stop_state,
            "reason_codes": list(self.reason_codes),
            "related_object_ids": list(self.related_object_ids),
        }

    def to_dict(self, *, include_id: bool = True) -> Dict[str, Any]:
        d: Dict[str, Any] = {
            "schema_version": self.schema_version,
            "evidence_snapshot_id": self.evidence_snapshot_id,
            "policy_snapshot_id": self.policy_snapshot_id,
            "toolchain_manifest_id": self.toolchain_manifest_id,
            "stop_state": self.stop_state,
            "reason_codes": list(self.reason_codes),
            "related_object_ids": list(self.related_object_ids),
        }
        if include_id:
            d["unresolved_item_entry_id"] = self.unresolved_item_entry_id
        return d