# Archive original user source and historical replacement variants

Historical source recovery, 2026-12-15. Raw: `TrueTrace/Aletheia Forensis c_ The Reel Forensics Engine – Project Index_697f88b6-f8e4-8327-9c2e-01ddef72d0c0.raw.json` (blob `23aec198f9baad64f420a74f9e41944837fd790c`); Markdown blob `b2a5cd11bda076cb360a119327405e96ebf33fad`. Historical evidence only, not new authorization or runtime certification.

## Source user message `bbe45085-f6e2-4825-ba89-08b8960239da`

I have vs code open to my project, it is VERY easy to get and replace contents of ANY file. I'll give them to you one at a time, after each paste just tell me the next file till this is complete.

README.md
# Subsystem 6b — Archive: Naming & Presentation (Implementation)

This directory contains the **implementation-only** artifacts for
**Subsystem 6b — Naming & Presentation Policy**, as defined and locked in
**Subsystem 6a**.

No design logic lives here. No governance interpretation occurs here.
All behavior is deterministic and schema-enforced.

---

## Scope

This implementation provides:

- A **pure naming renderer** (`render_name`)
- **Locked templates and profiles** (AST-based)
- **Strict filesystem sanitization**
- **Structured diagnostics and hard-fail errors**
- **JSON schemas (v1)** for all inputs and outputs
- **Exhaustive tests** validating policy invariants

This code does **not**:
- Resolve filename collisions
- Apply counters, hashes, or suffixes
- Guess missing fields
- Introduce placeholders
- Perform filesystem I/O
- Execute rename or move actions

---

## Determinism & Governance Binding

Every render is explicitly bound to:

- `naming_template_id` (required)
- `naming_profile_id` (optional)

These identifiers are part of the **determinism envelope**.
Any change to either:
- invalidates prior approvals
- requires a new dry-run plan
- requires explicit human approval via Subsystem 5

The renderer is **pure and side-effect free**.

---

## Renderer Contract

### Input
- Authoritative field values only
- No inference, defaults, or fallback logic
- Missing or empty required fields → **hard-fail**

### Output
Exactly one of:

- **RenderSuccess**
  - `rendered_name`
  - bound template/profile IDs
  - optional structured diagnostics
- **RenderFailure**
  - non-empty list of structured errors
  - no partial success

No free-text messages are ever emitted.

---

## Optional Blocks

Optional blocks are **all-or-nothing**:

- If *any* referenced field inside an optional block is missing or empty,
  the **entire block is omitted**, including all literals and separators.
- No dangling separators are ever produced.

---

## Filesystem Safety

Enforced rules (v1):

- Unicode normalized to **NFC**
- Forbidden characters replaced with `_`
- ASCII control characters removed
- Whitespace collapsed and trimmed
- Trailing dots trimmed
- `"."` or `".."` → hard-fail
- UTF-8 byte length ≤ **240 bytes** (no truncation)

Any sanitization produces structured diagnostics.

---

## Profiles vs Templates

- **Templates** define structure and ordering only
- **Profiles** select which template is used
- Profiles may differ in included fields/order
- Profiles may NOT change semantics or policy rules

---

## Integration Notes

- Naming outputs are **descriptive only**
- They do **not** affect identity, quality, or truth decisions
- Any rename or move action must be routed through:
  **Subsystem 5 — Safety, Dry-Run & Human Approval**

---

## Status

- Design: **LOCKED**
- Implementation: **COMPLETE**
- Tests: **PASSING**
- Safe to integrate into:
  - ArchiveEntry generation
  - NamingProposal (dry-run only)
  - Catalog presentation layers

No further work is required in this directory unless
Subsystem 6a is explicitly amended.


---

## Source assistant message `00eb7b68-6e60-421a-9eed-3764f9925652`

Below is the **full replacement** for:

**`src/aletheia_forensis/archive/README.md`**

All subchat/subletter references are removed (`6b`, `6a`, etc.). No behavior impact—docs only.

```markdown
# Subsystem 7 — Naming & Archive: Naming Renderer & Presentation (Implementation)

This directory contains the **implementation-only** artifacts for
**Subsystem 7 — Naming & Archive**.

No design logic lives here. No governance interpretation occurs here.
All behavior is deterministic and schema-enforced.

---

## Scope

This implementation provides:

- A **pure naming renderer** (`render_name`)
- **Locked templates and profiles** (AST-based)
- **Strict filesystem sanitization**
- **Structured diagnostics and hard-fail errors**
- **JSON schemas (v1)** for all inputs and outputs
- **Exhaustive tests** validating policy invariants

This code does **not**:
- Resolve filename collisions
- Apply counters, hashes, or suffixes
- Guess missing fields
- Introduce placeholders
- Perform filesystem I/O
- Execute rename or move actions

---

## Determinism & Governance Binding

Every render is explicitly bound to:

- `naming_template_id` (required)
- `naming_profile_id` (optional)

These identifiers are part of the **determinism envelope**.
Any change to either:
- invalidates prior approvals
- requires a new dry-run plan
- requires explicit human approval via Subsystem 5

The renderer is **pure and side-effect free**.

---

## Renderer Contract

### Input
- Authoritative field values only
- No inference, defaults, or fallback logic
- Missing or empty required fields → **hard-fail**

### Output
Exactly one of:

- **RenderSuccess**
  - `rendered_name`
  - bound template/profile IDs
  - optional structured diagnostics
- **RenderFailure**
  - non-empty list of structured errors
  - no partial success

No free-text messages are ever emitted.

---

## Optional Blocks

Optional blocks are **all-or-nothing**:

- If *any* referenced field inside an optional block is missing or empty,
  the **entire block is omitted**, including all literals and separators.
- No dangling separators are ever produced.

---

## Filesystem Safety

Enforced rules (v1):

- Unicode normalized to **NFC**
- Forbidden characters replaced with `_`
- ASCII control characters removed
- Whitespace collapsed and trimmed
- Trailing dots trimmed
- `"."` or `".."` → hard-fail
- UTF-8 byte length ≤ **240 bytes** (no truncation)

Any sanitization produces structured diagnostics.

---

## Profiles vs Templates

- **Templates** define structure and ordering only
- **Profiles** select which template is used
- Profiles may differ in included fields/order
- Profiles may NOT change semantics or policy rules

---

## Integration Notes

- Naming outputs are **descriptive only**
- They do **not** affect identity, quality, or truth decisions
- Any rename or move action must be routed through:
  **Subsystem 5 — Safety, Dry-Run & Human Approval**

---

## Status

- Design: **LOCKED**
- Implementation: **COMPLETE**
- Tests: **PASSING**
- Safe to integrate into:
  - ArchiveEntry generation
  - NamingProposal (dry-run only)
  - Catalog presentation layers

No further work is required in this directory unless the governing
naming contract is explicitly amended.
```

### Next file
Paste: **`src/aletheia_forensis/archive/__init__.py`**

---

## Source user message `96bcbe87-a69a-4881-b84b-d59ffd90c342`

"""
Archive Subsystem — Public Surface

This package exposes only the stable, implementation-approved
interfaces for Subsystem 6b (Archive & Catalog Generator).

Naming & Presentation (v1) is design-locked and deterministic.
"""

from .naming import (
    render_name,
    FieldEnum,
    ErrorCode,
    RenderSuccess,
    RenderFailure,
)

from .naming_templates import (
    NamingTemplate,
    NamingProfile,
    NAMING_TEMPLATES,
    NAMING_PROFILES,
    get_template,
    get_profile,
)

__all__ = [
    # Naming renderer
    "render_name",
    "FieldEnum",
    "ErrorCode",
    "RenderSuccess",
    "RenderFailure",
    # Templates / profiles
    "NamingTemplate",
    "NamingProfile",
    "NAMING_TEMPLATES",
    "NAMING_PROFILES",
    "get_template",
    "get_profile",
]

---

## Source assistant message `78427172-90bf-49fb-8562-0e4f6a44c969`

Here is the **full replacement** for:

**`src/aletheia_forensis/archive/__init__.py`**

All subchat / subletter references are removed. Authority is stated cleanly. No code behavior changes.

```python
"""
Archive Subsystem — Public Surface

This package exposes only the stable, implementation-approved
interfaces for **Subsystem 7 — Naming & Archive**.

Naming & Presentation (v1) is design-locked and deterministic.
"""

from .naming import (
    render_name,
    FieldEnum,
    ErrorCode,
    RenderSuccess,
    RenderFailure,
)

from .naming_templates import (
    NamingTemplate,
    NamingProfile,
    NAMING_TEMPLATES,
    NAMING_PROFILES,
    get_template,
    get_profile,
)

__all__ = [
    # Naming renderer
    "render_name",
    "FieldEnum",
    "ErrorCode",
    "RenderSuccess",
    "RenderFailure",
    # Templates / profiles
    "NamingTemplate",
    "NamingProfile",
    "NAMING_TEMPLATES",
    "NAMING_PROFILES",
    "get_template",
    "get_profile",
]
```

### Next file  
Paste: **`src/aletheia_forensis/archive/ids.py`**

---

## Source user message `9afbf84d-1cb6-4102-972e-39acc85f72dc`

from __future__ import annotations

"""
Archive Subsystem — IDs (IMPLEMENTATION ONLY)

Deterministic ID generation for Subsystem 6b artifacts.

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

---

## Source assistant message `663eef81-dc58-4d62-9404-5e5a4a24ea8c`

Here is the **full replacement** for:

**`src/aletheia_forensis/archive/ids.py`**

All subchat/subletter references are removed. No logic changes.

```python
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
```

### Next file  
Paste: **`src/aletheia_forensis/archive/output.py`**

---

## Source user message `06c7b125-6886-43c7-a4ce-3c6de9ec7502`

from __future__ import annotations

"""
Archive Subsystem — Canonical Output Artifacts (IMPLEMENTATION ONLY)

Defines the final, consumable outputs of Subsystem 6b.

LOCKED GOVERNANCE:
- Outputs are descriptive, not authoritative
- Deterministic ordering
- Evidence- and policy-bound
- Schema version tagging (validation handled elsewhere)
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

    rows: Tuple[ArchiveRow, ...]

    def __post_init__(self):
        if self.schema_version != ARCHIVE_LIST_SCHEMA_VERSION:
            raise ValueError(f"Unsupported schema_version: {self.schema_version}")

        if not self.evidence_snapshot_id or not self.policy_snapshot_id:
            raise ValueError("Missing snapshot binding")

    def to_dict(self) -> Dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "evidence_snapshot_id": self.evidence_snapshot_id,
            "policy_snapshot_id": self.policy_snapshot_id,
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

    rows: Tuple[UnresolvedRow, ...]

    def __post_init__(self):
        if self.schema_version != UNRESOLVED_LIST_SCHEMA_VERSION:
            raise ValueError(f"Unsupported schema_version: {self.schema_version}")

        if not self.evidence_snapshot_id or not self.policy_snapshot_id:
            raise ValueError("Missing snapshot binding")

    def to_dict(self) -> Dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "evidence_snapshot_id": self.evidence_snapshot_id,
            "policy_snapshot_id": self.policy_snapshot_id,
            "rows": [row.__dict__ for row in self.rows],
        }


@dataclass(frozen=True)
class CatalogOutput:
    """
    Final output artifact of Subsystem 6b.

    This is the ONLY object that downstream systems should consume.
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

        # Cross-check snapshot binding
        if self.archive.evidence_snapshot_id != self.evidence_snapshot_id:
            raise ValueError("Archive snapshot mismatch")

        if self.unresolved.evidence_snapshot_id != self.evidence_snapshot_id:
            raise ValueError("Unresolved snapshot mismatch")

        if self.archive.policy_snapshot_id != self.policy_snapshot_id:
            raise ValueError("Archive policy mismatch")

        if self.unresolved.policy_snapshot_id != self.policy_snapshot_id:
            raise ValueError("Unresolved policy mismatch")

    def to_dict(self) -> Dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "evidence_snapshot_id": self.evidence_snapshot_id,
            "policy_snapshot_id": self.policy_snapshot_id,
            "archive": self.archive.to_dict(),
            "unresolved": self.unresolved.to_dict(),
            "metadata": self.metadata,
        }

---

## Source assistant message `8d2f9f92-d79c-4425-91cb-ece9a735dfb0`

Here is the **full replacement** for:

**`src/aletheia_forensis/archive/output.py`**

All subchat / subletter references are removed (`6b`). No behavior or API changes.

```python
from __future__ import annotations

"""
Archive Subsystem — Canonical Output Artifacts (IMPLEMENTATION ONLY)

Defines the final, consumable outputs of **Subsystem 7 — Naming & Archive**.

LOCKED GOVERNANCE:
- Outputs are descriptive, not authoritative
- Deterministic ordering
- Evidence- and policy-bound
- Schema version tagging (validation handled elsewhere)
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

    rows: Tuple[ArchiveRow, ...]

    def __post_init__(self):
        if self.schema_version != ARCHIVE_LIST_SCHEMA_VERSION:
            raise ValueError(f"Unsupported schema_version: {self.schema_version}")

        if not self.evidence_snapshot_id or not self.policy_snapshot_id:
            raise ValueError("Missing snapshot binding")

    def to_dict(self) -> Dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "evidence_snapshot_id": self.evidence_snapshot_id,
            "policy_snapshot_id": self.policy_snapshot_id,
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

    rows: Tuple[UnresolvedRow, ...]

    def __post_init__(self):
        if self.schema_version != UNRESOLVED_LIST_SCHEMA_VERSION:
            raise ValueError(f"Unsupported schema_version: {self.schema_version}")

        if not self.evidence_snapshot_id or not self.policy_snapshot_id:
            raise ValueError("Missing snapshot binding")

    def to_dict(self) -> Dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "evidence_snapshot_id": self.evidence_snapshot_id,
            "policy_snapshot_id": self.policy_snapshot_id,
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

    archive: ArchiveList
    unresolved: UnresolvedList

    metadata: Dict[str, Any] = field(default_factory=dict)

    def __post_init__(self):
        if self.schema_version != CATALOG_OUTPUT_SCHEMA_VERSION:
            raise ValueError(f"Unsupported schema_version: {self.schema_version}")

        # Cross-check snapshot binding
        if self.archive.evidence_snapshot_id != self.evidence_snapshot_id:
            raise ValueError("Archive snapshot mismatch")

        if self.unresolved.evidence_snapshot_id != self.evidence_snapshot_id:
            raise ValueError("Unresolved snapshot mismatch")

        if self.archive.policy_snapshot_id != self.policy_snapshot_id:
            raise ValueError("Archive policy mismatch")

        if self.unresolved.policy_snapshot_id != self.policy_snapshot_id:
            raise ValueError("Unresolved policy mismatch")

    def to_dict(self) -> Dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "evidence_snapshot_id": self.evidence_snapshot_id,
            "policy_snapshot_id": self.policy_snapshot_id,
            "archive": self.archive.to_dict(),
            "unresolved": self.unresolved.to_dict(),
            "metadata": self.metadata,
        }
```

### Next file  
Paste: **`src/aletheia_forensis/archive/assemble.py`**

---

## Source user message `be1784c8-ffcc-44fe-b1d6-5ccda4d30dc7`

from __future__ import annotations

"""
Archive Subsystem — Final Assembly (IMPLEMENTATION ONLY)

Assembles the final, canonical CatalogOutput artifact from
lower-level Subsystem 6b components.

LOCKED GOVERNANCE:
- Pure function
- Deterministic
- Snapshot binding enforced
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
) -> CatalogOutput:
    # Enforce snapshot binding on resolved entries
    for e in build_result.archive_entries:
        if e.evidence_snapshot_id != evidence_snapshot_id:
            raise ValueError("ArchiveEntry evidence_snapshot_id mismatch")
        if e.policy_snapshot_id != policy_snapshot_id:
            raise ValueError("ArchiveEntry policy_snapshot_id mismatch")

    # Enforce snapshot binding on unresolved entries
    for e in build_result.unresolved_entries:
        if e.evidence_snapshot_id != evidence_snapshot_id:
            raise ValueError("UnresolvedItemEntry evidence_snapshot_id mismatch")
        if e.policy_snapshot_id != policy_snapshot_id:
            raise ValueError("UnresolvedItemEntry policy_snapshot_id mismatch")

    archive_rows = build_archive_rows(build_result.archive_entries)
    unresolved_rows = build_unresolved_rows(build_result.unresolved_entries)

    archive_list = ArchiveList(
        schema_version=ARCHIVE_LIST_SCHEMA_VERSION,
        evidence_snapshot_id=evidence_snapshot_id,
        policy_snapshot_id=policy_snapshot_id,
        rows=archive_rows,
    )

    unresolved_list = UnresolvedList(
        schema_version=UNRESOLVED_LIST_SCHEMA_VERSION,
        evidence_snapshot_id=evidence_snapshot_id,
        policy_snapshot_id=policy_snapshot_id,
        rows=unresolved_rows,
    )

    return CatalogOutput(
        schema_version=CATALOG_OUTPUT_SCHEMA_VERSION,
        evidence_snapshot_id=evidence_snapshot_id,
        policy_snapshot_id=policy_snapshot_id,
        archive=archive_list,
        unresolved=unresolved_list,
        metadata={},
    )

---

## Source assistant message `aaec374b-9252-4a24-8264-9c7196422aca`

Here is the **full replacement** for:

**`src/aletheia_forensis/archive/assemble.py`**

All subchat / subletter references are removed (`6b`). No functional changes.

```python
from __future__ import annotations

"""
Archive Subsystem — Final Assembly (IMPLEMENTATION ONLY)

Assembles the final, canonical CatalogOutput artifact from
lower-level **Subsystem 7 — Naming & Archive** components.

LOCKED GOVERNANCE:
- Pure function
- Deterministic
- Snapshot binding enforced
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
) -> CatalogOutput:
    # Enforce snapshot binding on resolved entries
    for e in build_result.archive_entries:
        if e.evidence_snapshot_id != evidence_snapshot_id:
            raise ValueError("ArchiveEntry evidence_snapshot_id mismatch")
        if e.policy_snapshot_id != policy_snapshot_id:
            raise ValueError("ArchiveEntry policy_snapshot_id mismatch")

    # Enforce snapshot binding on unresolved entries
    for e in build_result.unresolved_entries:
        if e.evidence_snapshot_id != evidence_snapshot_id:
            raise ValueError("UnresolvedItemEntry evidence_snapshot_id mismatch")
        if e.policy_snapshot_id != policy_snapshot_id:
            raise ValueError("UnresolvedItemEntry policy_snapshot_id mismatch")

    archive_rows = build_archive_rows(build_result.archive_entries)
    unresolved_rows = build_unresolved_rows(build_result.unresolved_entries)

    archive_list = ArchiveList(
        schema_version=ARCHIVE_LIST_SCHEMA_VERSION,
        evidence_snapshot_id=evidence_snapshot_id,
        policy_snapshot_id=policy_snapshot_id,
        rows=archive_rows,
    )

    unresolved_list = UnresolvedList(
        schema_version=UNRESOLVED_LIST_SCHEMA_VERSION,
        evidence_snapshot_id=evidence_snapshot_id,
        policy_snapshot_id=policy_snapshot_id,
        rows=unresolved_rows,
    )

    return CatalogOutput(
        schema_version=CATALOG_OUTPUT_SCHEMA_VERSION,
        evidence_snapshot_id=evidence_snapshot_id,
        policy_snapshot_id=policy_snapshot_id,
        archive=archive_list,
        unresolved=unresolved_list,
        metadata={},
    )
```

### Next file  
Paste: **`src/aletheia_forensis/termination/outcomes.py`**
