# Raw JSON Fenced Payload Recovery — 7a

Source: `TrueTrace/7a. Naming Conventions & Presentation_697fa96f-8bb8-8332-9991-dc4ed26ee0ba.raw.json`; conversation ID: `697fa96f-8bb8-8332-9991-dc4ed26ee0ba`.

Visible user/assistant/tool message text only. Internal thoughts/reasoning message types excluded. Original raw export unchanged. Credential-like pattern matches are redacted in this derivative; a match is a review lead, not proof of an actual secret.

- Fenced payloads: 17
- Redactions: 0
- Payloads remain historical candidates, not verified current implementation.

## Payload 1

- Message: `02ce37a6-e4a2-4629-8642-3501fe333bb9` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/archive/tests/test_catalog_build.py`
- Redactions: 0

```python
from __future__ import annotations

from aletheia_forensis.archive.build import build_catalog, NAMING_PROPOSAL_SCHEMA_VERSION
from aletheia_forensis.archive.object import (
    ARCHIVE_ENTRY_SCHEMA_VERSION,
    UNRESOLVED_ITEM_SCHEMA_VERSION,
    ArchiveEntry,
    UnresolvedItemEntry,
)
from aletheia_forensis.archive.naming_templates import (
    TEMPLATE_TITLE_YEAR_CUT,
    PROFILE_IDENTITY_ONLY,
)
from aletheia_forensis.archive.naming import FieldEnum


def _codec_map():
    return {
        "H.265": "hevc",
        "TrueHD": "truehd",
    }


def test_build_catalog_resolved_only_with_naming_and_proposal():
    resolved_items = [
        {
            "identity_object_id": "blake3:identity1",
            "quality_object_id": "blake3:quality1",
            "fields": {
                FieldEnum.TITLE: "Alien",
                FieldEnum.YEAR: "1979",
            },
            "source_path": "/movies/Alien.mkv",
        }
    ]

    result = build_catalog(
        evidence_snapshot_id="blake3:evidence",
        policy_snapshot_id="blake3:policy",
        toolchain_manifest_id="blake3:toolchain",
        resolved_items=resolved_items,
        unresolved_items=[],
        naming_template=TEMPLATE_TITLE_YEAR_CUT,
        naming_profile=PROFILE_IDENTITY_ONLY,
        codec_map=_codec_map(),
    )

    assert len(result.archive_entries) == 1
    ae = result.archive_entries[0]
    assert isinstance(ae, ArchiveEntry)
    assert ae.schema_version == ARCHIVE_ENTRY_SCHEMA_VERSION
    assert ae.evidence_snapshot_id == "blake3:evidence"
    assert ae.policy_snapshot_id == "blake3:policy"
    assert ae.toolchain_manifest_id == "blake3:toolchain"
    assert ae.rendered_name == "Alien (1979)"
    assert ae.naming_template_id == TEMPLATE_TITLE_YEAR_CUT.template_id
    assert ae.naming_profile_id == PROFILE_IDENTITY_ONLY.profile_id
    assert ae.archive_entry_id.startswith("blake3:")

    assert len(result.naming_proposals) == 1
    np = result.naming_proposals[0]
    assert np.schema_version == NAMING_PROPOSAL_SCHEMA_VERSION
    assert np.evidence_snapshot_id == "blake3:evidence"
    assert np.policy_snapshot_id == "blake3:policy"
    assert np.toolchain_manifest_id == "blake3:toolchain"
    assert np.proposed_name == "Alien (1979)"
    assert np.naming_proposal_id.startswith("blake3:")


def test_build_catalog_naming_failure_does_not_block_archive_entry():
    resolved_items = [
        {
            "identity_object_id": "blake3:identity2",
            "fields": {
                FieldEnum.TITLE: "Alien",
                # YEAR missing → naming fails
            },
            "source_path": "/movies/Alien.mkv",
        }
    ]

    result = build_catalog(
        evidence_snapshot_id="blake3:evidence",
        policy_snapshot_id="blake3:policy",
        toolchain_manifest_id="blake3:toolchain",
        resolved_items=resolved_items,
        unresolved_items=[],
        naming_template=TEMPLATE_TITLE_YEAR_CUT,
        naming_profile=PROFILE_IDENTITY_ONLY,
        codec_map=_codec_map(),
    )

    assert len(result.archive_entries) == 1
    ae = result.archive_entries[0]
    assert ae.evidence_snapshot_id == "blake3:evidence"
    assert ae.policy_snapshot_id == "blake3:policy"
    assert ae.toolchain_manifest_id == "blake3:toolchain"
    assert ae.rendered_name is None
    assert ae.naming_template_id is None
    assert ae.naming_profile_id is None
    assert result.naming_proposals == ()


def test_build_catalog_unresolved_items():
    unresolved_items = [
        {
            "stop_state": "CONFLICT",
            "reason_codes": ("ambiguous_identity",),
            "related_object_ids": ("blake3:id2", "blake3:id1"),
        }
    ]

    result = build_catalog(
        evidence_snapshot_id="blake3:evidence",
        policy_snapshot_id="blake3:policy",
        toolchain_manifest_id="blake3:toolchain",
        resolved_items=[],
        unresolved_items=unresolved_items,
        naming_template=None,
        naming_profile=None,
        codec_map={},
    )

    assert result.archive_entries == ()
    assert len(result.unresolved_entries) == 1
    ue = result.unresolved_entries[0]
    assert isinstance(ue, UnresolvedItemEntry)
    assert ue.schema_version == UNRESOLVED_ITEM_SCHEMA_VERSION
    assert ue.evidence_snapshot_id == "blake3:evidence"
    assert ue.policy_snapshot_id == "blake3:policy"
    assert ue.toolchain_manifest_id == "blake3:toolchain"
    assert ue.stop_state == "CONFLICT"

    # Canonicalization hardening: related_object_ids are sorted deterministically.
    assert ue.related_object_ids == ("blake3:id1", "blake3:id2")
    assert ue.unresolved_item_entry_id.startswith("blake3:")

```

## Payload 2

- Message: `0a213737-cec2-413f-a3ee-9b58567b6717` (assistant, channel final)
- Language: `json`
- Nearby path hints: `src/aletheia_forensis/archive/schemas/UnresolvedItemEntrySchema_1.json`
- Redactions: 0

```json
{
  "$id": "UnresolvedItemEntrySchema:1",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "evidence_snapshot_id",
    "policy_snapshot_id",
    "toolchain_manifest_id",
    "stop_state",
    "reason_codes"
  ],
  "properties": {
    "schema_version": {
      "const": "UnresolvedItemEntrySchema:1"
    },
    "evidence_snapshot_id": {
      "type": "string",
      "minLength": 1
    },
    "policy_snapshot_id": {
      "type": "string",
      "minLength": 1
    },
    "toolchain_manifest_id": {
      "type": "string",
      "minLength": 1
    },
    "stop_state": {
      "type": "string",
      "enum": [
        "RESOLVED",
        "UNKNOWN",
        "UNKNOWN_PENDING",
        "BLOCKED_HUMAN",
        "CONFLICT",
        "HALT_CONFLICT",
        "HALT_STRUCTURAL"
      ]
    },
    "reason_codes": {
      "type": "array",
      "minItems": 1,
      "items": {
        "type": "string",
        "minLength": 1
      }
    },
    "related_object_ids": {
      "type": "array",
      "items": {
        "type": "string",
        "minLength": 1
      }
    },
    "unresolved_item_entry_id": {
      "type": "string",
      "minLength": 1
    }
  }
}

```

## Payload 3

- Message: `19b59c9c-be30-48e3-b5b4-d7c337e463e3` (assistant, channel final)
- Language: `json`
- Nearby path hints: `src/aletheia_forensis/archive/schemas/ArchiveListSchema_1.json`
- Redactions: 0

```json
{
  "$id": "ArchiveListSchema:1",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "evidence_snapshot_id",
    "policy_snapshot_id",
    "toolchain_manifest_id",
    "rows"
  ],
  "properties": {
    "schema_version": {
      "const": "ArchiveListSchema:1"
    },
    "evidence_snapshot_id": {
      "type": "string",
      "minLength": 1
    },
    "policy_snapshot_id": {
      "type": "string",
      "minLength": 1
    },
    "toolchain_manifest_id": {
      "type": "string",
      "minLength": 1
    },
    "rows": {
      "type": "array",
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": [
          "identity_object_id",
          "evidence_snapshot_id",
          "policy_snapshot_id",
          "toolchain_manifest_id"
        ],
        "properties": {
          "identity_object_id": {
            "type": "string",
            "minLength": 1
          },
          "quality_object_id": {
            "type": ["string", "null"],
            "minLength": 1
          },
          "rendered_name": {
            "type": ["string", "null"],
            "minLength": 1
          },
          "evidence_snapshot_id": {
            "type": "string",
            "minLength": 1
          },
          "policy_snapshot_id": {
            "type": "string",
            "minLength": 1
          },
          "toolchain_manifest_id": {
            "type": "string",
            "minLength": 1
          },
          "metadata": {
            "type": "object",
            "additionalProperties": true
          }
        }
      }
    }
  }
}

```

## Payload 4

- Message: `1bce375f-4f96-4851-8ebd-8bc91d3ad993` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/archive/presentation.py`
- Redactions: 0

```python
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

```

## Payload 5

- Message: `2097f1b8-5f8d-4e34-8abc-d1de14e24ac6` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/archive/object.py`
- Redactions: 0

```python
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

```

## Payload 6

- Message: `4f040c12-608f-4c73-a396-0cc6d31b56d7` (assistant, channel final)
- Language: `text`
- Nearby path hints: none
- Redactions: 0

```text
SUBSYSTEM STATUS UPDATE (LOCKED)

PROJECT: Aletheia Forensis — The Reel Forensics Engine
SUBSYSTEM: Subsystem 7a — Naming Conventions & Presentation (IMPLEMENTATION / HARDENING)
DATE: 2026-02-01
TIMEZONE: America/Phoenix

PHASE STATUS:
- IMPLEMENTATION COMPLETE
- HARDENING COMPLETE
- GOVERNANCE COMPLIANT
- LOCKED

AUTHORITATIVE REPO STATE (post-7a):
- tree -a -L 4 src/aletheia_forensis
  51 directories, 328 files
- pytest: PASSING (100%) as of 2026-02-01

WHAT WAS COMPLETED (IMPLEMENTATION-ONLY; NO DESIGN CHANGES):
1) Governance enforcement: toolchain_manifest_id binding added across Subsystem 7 persisted artifact graph
   - ArchiveEntry, UnresolvedItemEntry
   - ArchiveRow, UnresolvedRow
   - ArchiveList, UnresolvedList, CatalogOutput
   - assemble_catalog_output and build_catalog now require toolchain_manifest_id and enforce binding

2) Determinism hardening:
   - UnresolvedItemEntry canonicalizes reason_codes and related_object_ids (sorted tuples)
   - ArchiveEntry IDs exclude descriptive metadata from ID payloads

3) Schema updates (hard requirements):
   - archive/schemas updated to require toolchain_manifest_id:
     * ArchiveEntrySchema_1.json
     * UnresolvedItemEntrySchema_1.json
     * ArchiveListSchema_1.json
     * UnresolvedListSchema_1.json
     * CatalogOutputSchema_1.json

4) Tests updated and passing:
   - archive/tests/test_catalog_build.py updated for toolchain_manifest_id + canonicalization assertions
   - archive/tests/test_catalog_assemble.py updated for toolchain_manifest_id + binding enforcement

FILES MODIFIED (FULL-FILE REPLACEMENTS APPLIED):
- src/aletheia_forensis/archive/object.py
- src/aletheia_forensis/archive/build.py
- src/aletheia_forensis/archive/presentation.py
- src/aletheia_forensis/archive/output.py
- src/aletheia_forensis/archive/assemble.py
- src/aletheia_forensis/archive/schemas/ArchiveEntrySchema_1.json
- src/aletheia_forensis/archive/schemas/UnresolvedItemEntrySchema_1.json
- src/aletheia_forensis/archive/schemas/ArchiveListSchema_1.json
- src/aletheia_forensis/archive/schemas/UnresolvedListSchema_1.json
- src/aletheia_forensis/archive/schemas/CatalogOutputSchema_1.json
- src/aletheia_forensis/archive/tests/test_catalog_build.py
- src/aletheia_forensis/archive/tests/test_catalog_assemble.py

DECLARATION:
Subsystem 7a — Naming Conventions & Presentation is hereby LOCKED.
No further implementation or design changes are permitted in this chat.
Future work must proceed in the next subsystem chat (Subsystem 8 implementation), unless an explicit governance/design amendment is required upstream.

```

## Payload 7

- Message: `58d6916c-926f-4a3e-b877-24a1c0fa9d61` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/archive/tests/test_catalog_assemble.py`
- Redactions: 0

```python
from __future__ import annotations

import pytest

from aletheia_forensis.archive.build import build_catalog
from aletheia_forensis.archive.assemble import assemble_catalog_output
from aletheia_forensis.archive.naming_templates import (
    TEMPLATE_TITLE_YEAR_CUT,
    PROFILE_IDENTITY_ONLY,
)
from aletheia_forensis.archive.naming import FieldEnum
from aletheia_forensis.archive.output import (
    ARCHIVE_LIST_SCHEMA_VERSION,
    UNRESOLVED_LIST_SCHEMA_VERSION,
    CATALOG_OUTPUT_SCHEMA_VERSION,
)


def _codec_map():
    return {
        "H.265": "hevc",
        "TrueHD": "truehd",
    }


def test_assemble_catalog_basic_happy_path():
    resolved_items = [
        {
            "identity_object_id": "blake3:identity1",
            "quality_object_id": "blake3:quality1",
            "fields": {
                FieldEnum.TITLE: "Alien",
                FieldEnum.YEAR: "1979",
            },
        }
    ]

    build = build_catalog(
        evidence_snapshot_id="blake3:evidence",
        policy_snapshot_id="blake3:policy",
        toolchain_manifest_id="blake3:toolchain",
        resolved_items=resolved_items,
        unresolved_items=[],
        naming_template=TEMPLATE_TITLE_YEAR_CUT,
        naming_profile=PROFILE_IDENTITY_ONLY,
        codec_map=_codec_map(),
    )

    output = assemble_catalog_output(
        build_result=build,
        evidence_snapshot_id="blake3:evidence",
        policy_snapshot_id="blake3:policy",
        toolchain_manifest_id="blake3:toolchain",
    )

    assert output.schema_version == CATALOG_OUTPUT_SCHEMA_VERSION
    assert output.archive.schema_version == ARCHIVE_LIST_SCHEMA_VERSION
    assert output.unresolved.schema_version == UNRESOLVED_LIST_SCHEMA_VERSION

    assert output.evidence_snapshot_id == "blake3:evidence"
    assert output.policy_snapshot_id == "blake3:policy"
    assert output.toolchain_manifest_id == "blake3:toolchain"

    assert len(output.archive.rows) == 1
    row = output.archive.rows[0]
    assert row.rendered_name == "Alien (1979)"
    assert row.evidence_snapshot_id == "blake3:evidence"
    assert row.policy_snapshot_id == "blake3:policy"
    assert row.toolchain_manifest_id == "blake3:toolchain"

    assert output.unresolved.rows == ()


def test_assemble_catalog_unresolved_only():
    unresolved_items = [
        {
            "stop_state": "CONFLICT",
            "reason_codes": ("ambiguous_identity",),
            "related_object_ids": ("blake3:id1", "blake3:id2"),
        }
    ]

    build = build_catalog(
        evidence_snapshot_id="blake3:evidence",
        policy_snapshot_id="blake3:policy",
        toolchain_manifest_id="blake3:toolchain",
        resolved_items=[],
        unresolved_items=unresolved_items,
        naming_template=None,
        naming_profile=None,
        codec_map={},
    )

    output = assemble_catalog_output(
        build_result=build,
        evidence_snapshot_id="blake3:evidence",
        policy_snapshot_id="blake3:policy",
        toolchain_manifest_id="blake3:toolchain",
    )

    assert output.archive.rows == ()
    assert len(output.unresolved.rows) == 1
    row = output.unresolved.rows[0]
    assert row.stop_state == "CONFLICT"
    assert row.evidence_snapshot_id == "blake3:evidence"
    assert row.policy_snapshot_id == "blake3:policy"
    assert row.toolchain_manifest_id == "blake3:toolchain"


def test_assemble_catalog_deterministic_ordering():
    resolved_items = [
        {
            "identity_object_id": "blake3:identityB",
            "fields": {
                FieldEnum.TITLE: "Zulu",
                FieldEnum.YEAR: "1964",
            },
        },
        {
            "identity_object_id": "blake3:identityA",
            "fields": {
                FieldEnum.TITLE: "Alien",
                FieldEnum.YEAR: "1979",
            },
        },
    ]

    build = build_catalog(
        evidence_snapshot_id="blake3:evidence",
        policy_snapshot_id="blake3:policy",
        toolchain_manifest_id="blake3:toolchain",
        resolved_items=resolved_items,
        unresolved_items=[],
        naming_template=TEMPLATE_TITLE_YEAR_CUT,
        naming_profile=PROFILE_IDENTITY_ONLY,
        codec_map=_codec_map(),
    )

    output = assemble_catalog_output(
        build_result=build,
        evidence_snapshot_id="blake3:evidence",
        policy_snapshot_id="blake3:policy",
        toolchain_manifest_id="blake3:toolchain",
    )

    rows = output.archive.rows
    assert len(rows) == 2
    # Deterministic ordering by identity_object_id
    assert rows[0].identity_object_id == "blake3:identityA"
    assert rows[1].identity_object_id == "blake3:identityB"


def test_snapshot_and_toolchain_binding_enforced():
    resolved_items = [
        {
            "identity_object_id": "blake3:identity1",
            "fields": {
                FieldEnum.TITLE: "Alien",
                FieldEnum.YEAR: "1979",
            },
        }
    ]

    build = build_catalog(
        evidence_snapshot_id="blake3:evidence",
        policy_snapshot_id="blake3:policy",
        toolchain_manifest_id="blake3:toolchain",
        resolved_items=resolved_items,
        unresolved_items=[],
        naming_template=TEMPLATE_TITLE_YEAR_CUT,
        naming_profile=PROFILE_IDENTITY_ONLY,
        codec_map=_codec_map(),
    )

    with pytest.raises(ValueError):
        assemble_catalog_output(
            build_result=build,
            evidence_snapshot_id="blake3:DIFFERENT",
            policy_snapshot_id="blake3:policy",
            toolchain_manifest_id="blake3:toolchain",
        )

    with pytest.raises(ValueError):
        assemble_catalog_output(
            build_result=build,
            evidence_snapshot_id="blake3:evidence",
            policy_snapshot_id="blake3:DIFFERENT",
            toolchain_manifest_id="blake3:toolchain",
        )

    with pytest.raises(ValueError):
        assemble_catalog_output(
            build_result=build,
            evidence_snapshot_id="blake3:evidence",
            policy_snapshot_id="blake3:policy",
            toolchain_manifest_id="blake3:DIFFERENT",
        )

```

## Payload 8

- Message: `66cd6a07-ff67-4802-82b5-6670c01d00ca` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
# Entry function/class inventory (fast, authoritative)
rg -n "^(def|class) " src/aletheia_forensis/archive/{naming.py,naming_templates.py,presentation.py,output.py,build.py,assemble.py,object.py,naming_schemas.py,ids.py}

# Who imports what (tells us intended layering)
rg -n "^from aletheia_forensis\." src/aletheia_forensis/archive/{naming.py,naming_templates.py,presentation.py,output.py,build.py,assemble.py,object.py,naming_schemas.py,ids.py}

```

## Payload 9

- Message: `74162a45-375d-4332-8dd9-e83f30652c1c` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
# 1) Show archive module files (authoritative quick map)
tree -a -L 2 src/aletheia_forensis/archive

# 2) Identify naming/public entrypoints (functions/classes) in archive subsystem
rg -n "^(def|class) " src/aletheia_forensis/archive/{naming.py,naming_templates.py,presentation.py,output.py,build.py,assemble.py,object.py,naming_schemas.py}

# 3) Identify imports *into* archive naming/presentation
rg -n "^from aletheia_forensis\." src/aletheia_forensis/archive/{naming.py,naming_templates.py,presentation.py,output.py,build.py,assemble.py,object.py,naming_schemas.py}

# 4) Identify which JSON schemas exist + filenames (naming/presentation relevant)
ls -la src/aletheia_forensis/archive/schemas

# 5) Archive tests inventory + what they target
tree -a -L 3 src/aletheia_forensis/archive/tests
rg -n "import aletheia_forensis\.archive|from aletheia_forensis\.archive" src/aletheia_forensis/archive/tests

```

## Payload 10

- Message: `80c7aea2-c4cc-4593-b886-2cef453642c9` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/archive/output.py`
- Redactions: 0

```python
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

```

## Payload 11

- Message: `84a5b60a-3052-4556-8435-99c7150abd92` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q

```

## Payload 12

- Message: `9ef8d9d9-d85e-4604-857e-cbce22d43b71` (assistant, channel final)
- Language: `json`
- Nearby path hints: `src/aletheia_forensis/archive/schemas/ArchiveEntrySchema_1.json`
- Redactions: 0

```json
{
  "$id": "ArchiveEntrySchema:1",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "evidence_snapshot_id",
    "policy_snapshot_id",
    "toolchain_manifest_id",
    "identity_object_id"
  ],
  "properties": {
    "schema_version": {
      "const": "ArchiveEntrySchema:1"
    },
    "evidence_snapshot_id": {
      "type": "string",
      "minLength": 1
    },
    "policy_snapshot_id": {
      "type": "string",
      "minLength": 1
    },
    "toolchain_manifest_id": {
      "type": "string",
      "minLength": 1
    },
    "identity_object_id": {
      "type": "string",
      "minLength": 1
    },
    "quality_object_id": {
      "type": ["string", "null"],
      "minLength": 1
    },
    "rendered_name": {
      "type": ["string", "null"],
      "minLength": 1
    },
    "naming_template_id": {
      "type": ["string", "null"],
      "minLength": 1
    },
    "naming_profile_id": {
      "type": ["string", "null"],
      "minLength": 1
    },
    "metadata": {
      "type": "object",
      "additionalProperties": true
    },
    "archive_entry_id": {
      "type": "string",
      "minLength": 1
    }
  }
}

```

## Payload 13

- Message: `b464e18a-462a-4472-acc7-6f526f3885a4` (assistant, channel final)
- Language: `json`
- Nearby path hints: `src/aletheia_forensis/archive/schemas/UnresolvedListSchema_1.json`
- Redactions: 0

```json
{
  "$id": "UnresolvedListSchema:1",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "evidence_snapshot_id",
    "policy_snapshot_id",
    "toolchain_manifest_id",
    "rows"
  ],
  "properties": {
    "schema_version": {
      "const": "UnresolvedListSchema:1"
    },
    "evidence_snapshot_id": {
      "type": "string",
      "minLength": 1
    },
    "policy_snapshot_id": {
      "type": "string",
      "minLength": 1
    },
    "toolchain_manifest_id": {
      "type": "string",
      "minLength": 1
    },
    "rows": {
      "type": "array",
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": [
          "stop_state",
          "reason_codes",
          "evidence_snapshot_id",
          "policy_snapshot_id",
          "toolchain_manifest_id"
        ],
        "properties": {
          "stop_state": {
            "type": "string",
            "enum": [
              "RESOLVED",
              "UNKNOWN",
              "UNKNOWN_PENDING",
              "BLOCKED_HUMAN",
              "CONFLICT",
              "HALT_CONFLICT",
              "HALT_STRUCTURAL"
            ]
          },
          "reason_codes": {
            "type": "array",
            "minItems": 1,
            "items": {
              "type": "string",
              "minLength": 1
            }
          },
          "related_object_ids": {
            "type": "array",
            "items": {
              "type": "string",
              "minLength": 1
            }
          },
          "evidence_snapshot_id": {
            "type": "string",
            "minLength": 1
          },
          "policy_snapshot_id": {
            "type": "string",
            "minLength": 1
          },
          "toolchain_manifest_id": {
            "type": "string",
            "minLength": 1
          }
        }
      }
    }
  }
}

```

## Payload 14

- Message: `d12ea89c-041d-4c8c-bf09-232d5ddd5e53` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/archive/assemble.py`
- Redactions: 0

```python
from __future__ import annotations

"""
Archive Subsystem — Final Assembly (IMPLEMENTATION ONLY)

Assembles the final, canonical CatalogOutput artifact from
lower-level Subsystem 7 components.

LOCKED GOVERNANCE:
- Pure function
- Deterministic
- Snapshot binding enforced
- Toolchain manifest binding enforced
- No I/O
- No inference
"""

from aletheia_forensis.archive.build import CatalogBuildResult
from aletheia_forensis.archive.presentation import (
    build_archive_rows,
    build_unresolved_rows,
)
from aletheia_forensis.archive.output import (
    ArchiveList,
    UnresolvedList,
    CatalogOutput,
    ARCHIVE_LIST_SCHEMA_VERSION,
    UNRESOLVED_LIST_SCHEMA_VERSION,
    CATALOG_OUTPUT_SCHEMA_VERSION,
)


def assemble_catalog_output(
    *,
    build_result: CatalogBuildResult,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    toolchain_manifest_id: str,
) -> CatalogOutput:
    # Enforce snapshot + toolchain binding on resolved entries
    for e in build_result.archive_entries:
        if e.evidence_snapshot_id != evidence_snapshot_id:
            raise ValueError("ArchiveEntry evidence_snapshot_id mismatch")
        if e.policy_snapshot_id != policy_snapshot_id:
            raise ValueError("ArchiveEntry policy_snapshot_id mismatch")
        if e.toolchain_manifest_id != toolchain_manifest_id:
            raise ValueError("ArchiveEntry toolchain_manifest_id mismatch")

    # Enforce snapshot + toolchain binding on unresolved entries
    for e in build_result.unresolved_entries:
        if e.evidence_snapshot_id != evidence_snapshot_id:
            raise ValueError("UnresolvedItemEntry evidence_snapshot_id mismatch")
        if e.policy_snapshot_id != policy_snapshot_id:
            raise ValueError("UnresolvedItemEntry policy_snapshot_id mismatch")
        if e.toolchain_manifest_id != toolchain_manifest_id:
            raise ValueError("UnresolvedItemEntry toolchain_manifest_id mismatch")

    archive_rows = build_archive_rows(build_result.archive_entries)
    unresolved_rows = build_unresolved_rows(build_result.unresolved_entries)

    archive_list = ArchiveList(
        schema_version=ARCHIVE_LIST_SCHEMA_VERSION,
        evidence_snapshot_id=evidence_snapshot_id,
        policy_snapshot_id=policy_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
        rows=archive_rows,
    )

    unresolved_list = UnresolvedList(
        schema_version=UNRESOLVED_LIST_SCHEMA_VERSION,
        evidence_snapshot_id=evidence_snapshot_id,
        policy_snapshot_id=policy_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
        rows=unresolved_rows,
    )

    return CatalogOutput(
        schema_version=CATALOG_OUTPUT_SCHEMA_VERSION,
        evidence_snapshot_id=evidence_snapshot_id,
        policy_snapshot_id=policy_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
        archive=archive_list,
        unresolved=unresolved_list,
        metadata={},
    )

```

## Payload 15

- Message: `e88785bb-9f81-4e64-af10-4ea39328b7fc` (assistant, channel final)
- Language: `py`
- Nearby path hints: `naming_schemas.py`, `build.py`
- Redactions: 0

```py
"metadata": self.metadata

```

## Payload 16

- Message: `eccd0d25-bfe0-4a17-8272-dadb5fc68a83` (assistant, channel final)
- Language: `json`
- Nearby path hints: `src/aletheia_forensis/archive/schemas/CatalogOutputSchema_1.json`
- Redactions: 0

```json
{
  "$id": "CatalogOutputSchema:1",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "evidence_snapshot_id",
    "policy_snapshot_id",
    "toolchain_manifest_id",
    "archive",
    "unresolved"
  ],
  "properties": {
    "schema_version": {
      "const": "CatalogOutputSchema:1"
    },
    "evidence_snapshot_id": {
      "type": "string",
      "minLength": 1
    },
    "policy_snapshot_id": {
      "type": "string",
      "minLength": 1
    },
    "toolchain_manifest_id": {
      "type": "string",
      "minLength": 1
    },
    "archive": {
      "$ref": "ArchiveListSchema:1"
    },
    "unresolved": {
      "$ref": "UnresolvedListSchema:1"
    },
    "metadata": {
      "type": "object",
      "additionalProperties": true
    }
  }
}

```

## Payload 17

- Message: `f82656be-fb09-48ee-85b9-7b3d5ce4ffe2` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/archive/build.py`
- Redactions: 0

```python
from __future__ import annotations

"""
Archive Subsystem — Catalog Builder (IMPLEMENTATION ONLY)

Deterministically constructs:
- ArchiveEntry objects (resolved)
- UnresolvedItemEntry objects (unresolved / halted)
- NamingProposal objects (dry-run, descriptive)

LOCKED GOVERNANCE:
- No inference
- No I/O
- No mutation
- No side effects
- Stop-state algebra enforced
- Naming is descriptive only
- All persisted artifacts bind evidence_snapshot_id, policy_snapshot_id,
  and toolchain_manifest_id
"""

from dataclasses import dataclass
from typing import Any, Dict, Iterable, List, Mapping, Optional, Tuple

from aletheia_forensis.archive.object import (
    ArchiveEntry,
    UnresolvedItemEntry,
    ARCHIVE_ENTRY_SCHEMA_VERSION,
    UNRESOLVED_ITEM_SCHEMA_VERSION,
)
from aletheia_forensis.archive.naming import (
    render_name,
    RenderSuccess,
)
from aletheia_forensis.archive.naming_templates import (
    NamingTemplate,
    NamingProfile,
)
from aletheia_forensis.archive.ids import naming_proposal_id


# ─────────────────────────────────────────────────────────────────────────────
# NamingProposal (dry-run only, descriptive)
# ─────────────────────────────────────────────────────────────────────────────

NAMING_PROPOSAL_SCHEMA_VERSION = "NamingProposalSchema:1"


@dataclass(frozen=True)
class NamingProposal:
    schema_version: str
    evidence_snapshot_id: str
    policy_snapshot_id: str
    toolchain_manifest_id: str

    source_path: str
    proposed_name: str

    naming_template_id: str
    naming_profile_id: Optional[str]

    naming_proposal_id: str

    def to_dict(self) -> Dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "evidence_snapshot_id": self.evidence_snapshot_id,
            "policy_snapshot_id": self.policy_snapshot_id,
            "toolchain_manifest_id": self.toolchain_manifest_id,
            "source_path": self.source_path,
            "proposed_name": self.proposed_name,
            "naming_template_id": self.naming_template_id,
            "naming_profile_id": self.naming_profile_id,
            "naming_proposal_id": self.naming_proposal_id,
        }


# ─────────────────────────────────────────────────────────────────────────────
# Catalog Build Result
# ─────────────────────────────────────────────────────────────────────────────

@dataclass(frozen=True)
class CatalogBuildResult:
    archive_entries: Tuple[ArchiveEntry, ...]
    unresolved_entries: Tuple[UnresolvedItemEntry, ...]
    naming_proposals: Tuple[NamingProposal, ...]


# ─────────────────────────────────────────────────────────────────────────────
# Builder
# ─────────────────────────────────────────────────────────────────────────────

def build_catalog(
    *,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    toolchain_manifest_id: str,
    resolved_items: Iterable[Dict[str, Any]],
    unresolved_items: Iterable[Dict[str, Any]],
    naming_template: Optional[NamingTemplate],
    naming_profile: Optional[NamingProfile],
    codec_map: Mapping[str, str],
) -> CatalogBuildResult:
    archive_entries: List[ArchiveEntry] = []
    unresolved_entries: List[UnresolvedItemEntry] = []
    naming_proposals: List[NamingProposal] = []

    # ── Resolved items → ArchiveEntry ────────────────────────────────────────
    for item in resolved_items:
        identity_object_id = item["identity_object_id"]
        quality_object_id = item.get("quality_object_id")
        fields = item.get("fields", {})
        source_path = item.get("source_path")

        rendered_name: Optional[str] = None
        naming_template_id: Optional[str] = None
        naming_profile_id: Optional[str] = None

        if naming_template is not None:
            result = render_name(
                naming_template_id=naming_template.template_id,
                naming_profile_id=naming_profile.profile_id if naming_profile else None,
                template=naming_template.root,
                fields=fields,
                codec_map=codec_map,
            )

            if isinstance(result, RenderSuccess):
                rendered_name = result.rendered_name
                naming_template_id = result.naming_template_id
                naming_profile_id = result.naming_profile_id

                if source_path:
                    payload = {
                        "schema_version": NAMING_PROPOSAL_SCHEMA_VERSION,
                        "evidence_snapshot_id": evidence_snapshot_id,
                        "policy_snapshot_id": policy_snapshot_id,
                        "toolchain_manifest_id": toolchain_manifest_id,
                        "source_path": source_path,
                        "proposed_name": rendered_name,
                        "naming_template_id": naming_template_id,
                        "naming_profile_id": naming_profile_id,
                    }
                    naming_proposals.append(
                        NamingProposal(
                            schema_version=NAMING_PROPOSAL_SCHEMA_VERSION,
                            evidence_snapshot_id=evidence_snapshot_id,
                            policy_snapshot_id=policy_snapshot_id,
                            toolchain_manifest_id=toolchain_manifest_id,
                            source_path=source_path,
                            proposed_name=rendered_name,
                            naming_template_id=naming_template_id,
                            naming_profile_id=naming_profile_id,
                            naming_proposal_id=naming_proposal_id(payload),
                        )
                    )

        archive_entries.append(
            ArchiveEntry(
                schema_version=ARCHIVE_ENTRY_SCHEMA_VERSION,
                evidence_snapshot_id=evidence_snapshot_id,
                policy_snapshot_id=policy_snapshot_id,
                toolchain_manifest_id=toolchain_manifest_id,
                identity_object_id=identity_object_id,
                quality_object_id=quality_object_id,
                rendered_name=rendered_name,
                naming_template_id=naming_template_id,
                naming_profile_id=naming_profile_id,
                metadata={},
            )
        )

    # ── Unresolved items → UnresolvedItemEntry ───────────────────────────────
    for item in unresolved_items:
        unresolved_entries.append(
            UnresolvedItemEntry(
                schema_version=UNRESOLVED_ITEM_SCHEMA_VERSION,
                evidence_snapshot_id=evidence_snapshot_id,
                policy_snapshot_id=policy_snapshot_id,
                toolchain_manifest_id=toolchain_manifest_id,
                stop_state=item["stop_state"],
                reason_codes=tuple(item["reason_codes"]),
                related_object_ids=tuple(item.get("related_object_ids", ())),
            )
        )

    return CatalogBuildResult(
        archive_entries=tuple(archive_entries),
        unresolved_entries=tuple(unresolved_entries),
        naming_proposals=tuple(naming_proposals),
    )

```