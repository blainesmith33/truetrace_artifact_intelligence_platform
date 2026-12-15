from __future__ import annotations

"""
Archive Subsystem — Presentation Models (IMPLEMENTATION ONLY)

Defines presentation-layer views derived from authoritative archive objects.

LOCKED GOVERNANCE:
- Presentation is descriptive only
- No authority, no decisions, no inference
- Deterministic ordering
- No filesystem or UI assumptions
- No naming logic beyond passthrough of rendered_name
- toolchain_manifest_id propagated for persisted artifact graph completeness
"""

from dataclasses import dataclass
from typing import Any, Dict, Iterable, List, Tuple

from aletheia_forensis.archive.object import ArchiveEntry, UnresolvedItemEntry


# ─────────────────────────────────────────────────────────────────────────────
# Presentation Models
# ─────────────────────────────────────────────────────────────────────────────

@dataclass(frozen=True)
class ArchiveRow:
    """
    Read-only presentation row for a resolved archive entry.
    """
    identity_object_id: str
    quality_object_id: str | None
    rendered_name: str | None

    evidence_snapshot_id: str
    policy_snapshot_id: str
    toolchain_manifest_id: str

    metadata: Dict[str, Any]


@dataclass(frozen=True)
class UnresolvedRow:
    """
    Read-only presentation row for unresolved or halted items.
    """
    stop_state: str
    reason_codes: Tuple[str, ...]

    evidence_snapshot_id: str
    policy_snapshot_id: str
    toolchain_manifest_id: str

    related_object_ids: Tuple[str, ...]


# ─────────────────────────────────────────────────────────────────────────────
# Deterministic Ordering Keys
# ─────────────────────────────────────────────────────────────────────────────

def _archive_row_sort_key(row: ArchiveRow) -> Tuple:
    """
    Deterministic ordering for resolved archive rows.

    Ordering priority (LOCKED):
    1. identity_object_id (primary, stable)
    2. rendered_name (if present)
    3. quality_object_id (stable fallback)
    """
    return (
        row.identity_object_id,
        row.rendered_name or "",
        row.quality_object_id or "",
    )


def _unresolved_row_sort_key(row: UnresolvedRow) -> Tuple:
    """
    Deterministic ordering for unresolved rows.

    Ordering priority:
    1. stop_state
    2. sorted reason_codes
    3. related_object_ids
    """
    return (
        row.stop_state,
        tuple(sorted(row.reason_codes)),
        row.related_object_ids,
    )


# ─────────────────────────────────────────────────────────────────────────────
# Builders
# ─────────────────────────────────────────────────────────────────────────────

def build_archive_rows(
    entries: Iterable[ArchiveEntry],
) -> Tuple[ArchiveRow, ...]:
    """
    Convert ArchiveEntry objects into sorted ArchiveRow presentation objects.

    Guarantees:
    - One row per ArchiveEntry
    - No mutation
    - Deterministic ordering
    """
    rows: List[ArchiveRow] = []
    for e in entries:
        rows.append(
            ArchiveRow(
                identity_object_id=e.identity_object_id,
                quality_object_id=e.quality_object_id,
                rendered_name=e.rendered_name,
                evidence_snapshot_id=e.evidence_snapshot_id,
                policy_snapshot_id=e.policy_snapshot_id,
                toolchain_manifest_id=e.toolchain_manifest_id,
                metadata=e.metadata,
            )
        )
    rows.sort(key=_archive_row_sort_key)
    return tuple(rows)


def build_unresolved_rows(
    entries: Iterable[UnresolvedItemEntry],
) -> Tuple[UnresolvedRow, ...]:
    """
    Convert UnresolvedItemEntry objects into sorted UnresolvedRow presentation objects.
    """
    rows: List[UnresolvedRow] = []
    for e in entries:
        rows.append(
            UnresolvedRow(
                stop_state=e.stop_state,
                reason_codes=tuple(e.reason_codes),
                evidence_snapshot_id=e.evidence_snapshot_id,
                policy_snapshot_id=e.policy_snapshot_id,
                toolchain_manifest_id=e.toolchain_manifest_id,
                related_object_ids=tuple(e.related_object_ids),
            )
        )
    rows.sort(key=_unresolved_row_sort_key)
    return tuple(rows)