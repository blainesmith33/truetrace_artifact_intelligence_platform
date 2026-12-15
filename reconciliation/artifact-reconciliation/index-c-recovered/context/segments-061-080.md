## Assistant

Good — that means the file paths are correct and we’re ready to do the **full-file replacements**.

But I **still don’t have the file contents** (the `sed` output didn’t come through here), and your workflow requirement is:

- **You do not edit**
- **I must return complete replacement files**
- **No patch blocks**

So the next step is mechanical:

## Paste the `sed` outputs (in chunks)

Please paste the output for these files **first** (this removes the most visible “subchat/subletter” stink immediately):

1) `src/aletheia_forensis/archive/README.md`  
2) `src/aletheia_forensis/archive/__init__.py`  
3) `src/aletheia_forensis/archive/ids.py`  
4) `src/aletheia_forensis/archive/output.py`  
5) `src/aletheia_forensis/archive/assemble.py`

### Easiest way to paste without losing your place
Paste them one file at a time like:

```
===== FILE: src/aletheia_forensis/archive/README.md =====
<sed output here>

===== FILE: src/aletheia_forensis/archive/__init__.py =====
<sed output here>
...
```

If any are long, it’s fine to split a single file across multiple messages—just repeat the `===== FILE: ... =====` header so I can reassemble it exactly.

## What I will return (immediately after you paste)
For each file you paste, I will respond with **one complete replacement file** (entire contents), with:

- all `6b`, `6c`, `5d`, `5e`, `6a`, “chat b/c/a”, etc. **removed**
- replaced with stable subsystem numbers only:
  - `Subsystem 7` for archive/naming
  - `Subsystem 6` for termination/governance
  - `Subsystem 5` for safety
- **no behavior changes**
- no incidental wording drift beyond removing those references

Once the archive files are done, we’ll do the termination + safety files next.

Paste the first file (`archive/README.md`) and we’ll start.

## User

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

## Assistant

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

## User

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

## Assistant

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

## User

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

## Assistant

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

## User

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

## Assistant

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

## User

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

## Assistant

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

## User

"""
Subsystem 6 — Termination Layer
Claim Outcomes (Authoritative, Closed Set)

This module encodes the ONLY permitted outcomes for forensic claims,
exactly as specified in Subsystem 6c.

No additional outcomes may exist.
No aliases are permitted.
No semantic meaning may be inferred beyond explicit usage.
"""

from enum import Enum


class ClaimOutcome(str, Enum):
    """
    CLOSED SET — AUTHORITATIVE

    Every claim MUST emit exactly one of these outcomes.
    No other values are permitted.

    Any attempt to introduce, infer, or coerce another outcome
    constitutes a structural violation and MUST result in HALT_STRUCTURAL
    at a higher enforcement layer.
    """

    TRUE = "TRUE"
    FALSE = "FALSE"
    UNKNOWN = "UNKNOWN"
    HALT_STRUCTURAL = "HALT_STRUCTURAL"
    HALT_CONFLICT = "HALT_CONFLICT"

    @classmethod
    def is_terminal(cls, outcome: "ClaimOutcome") -> bool:
        """
        Indicates whether this outcome represents a terminal halt.

        Terminal outcomes:
        - HALT_STRUCTURAL
        - HALT_CONFLICT

        This method is purely declarative and introduces no control flow.
        """
        return outcome in {
            cls.HALT_STRUCTURAL,
            cls.HALT_CONFLICT,
        }

    @classmethod
    def is_non_halt(cls, outcome: "ClaimOutcome") -> bool:
        """
        Indicates whether this outcome is non-halting.

        Non-halting outcomes:
        - TRUE
        - FALSE
        - UNKNOWN

        This method does NOT imply continuation is permitted;
        that decision is governed elsewhere.
        """
        return outcome in {
            cls.TRUE,
            cls.FALSE,
            cls.UNKNOWN,
        }

## Assistant

Here is the **full replacement** for:

**`src/aletheia_forensis/termination/outcomes.py`**

All subchat / subletter references (`6`, `6c`) are removed.  
No semantic, enum, or behavioral changes.

```python
"""
Termination Layer
Claim Outcomes (Authoritative, Closed Set)

This module encodes the ONLY permitted outcomes for forensic claims.

No additional outcomes may exist.
No aliases are permitted.
No semantic meaning may be inferred beyond explicit usage.
"""

from enum import Enum


class ClaimOutcome(str, Enum):
    """
    CLOSED SET — AUTHORITATIVE

    Every claim MUST emit exactly one of these outcomes.
    No other values are permitted.

    Any attempt to introduce, infer, or coerce another outcome
    constitutes a structural violation and MUST result in HALT_STRUCTURAL
    at a higher enforcement layer.
    """

    TRUE = "TRUE"
    FALSE = "FALSE"
    UNKNOWN = "UNKNOWN"
    HALT_STRUCTURAL = "HALT_STRUCTURAL"
    HALT_CONFLICT = "HALT_CONFLICT"

    @classmethod
    def is_terminal(cls, outcome: "ClaimOutcome") -> bool:
        """
        Indicates whether this outcome represents a terminal halt.

        Terminal outcomes:
        - HALT_STRUCTURAL
        - HALT_CONFLICT

        This method is purely declarative and introduces no control flow.
        """
        return outcome in {
            cls.HALT_STRUCTURAL,
            cls.HALT_CONFLICT,
        }

    @classmethod
    def is_non_halt(cls, outcome: "ClaimOutcome") -> bool:
        """
        Indicates whether this outcome is non-halting.

        Non-halting outcomes:
        - TRUE
        - FALSE
        - UNKNOWN

        This method does NOT imply continuation is permitted;
        that decision is governed elsewhere.
        """
        return outcome in {
            cls.TRUE,
            cls.FALSE,
            cls.UNKNOWN,
        }
```

### Next file  
Paste: **`src/aletheia_forensis/termination/stop_states.py`**

## User

"""
Subsystem 6 — Termination Layer
Stop-States (Terminal, Authoritative)

This module encodes the ONLY permitted stop-states for Subsystem 6,
exactly as specified in Subsystem 6c.

Stop-states are terminal within scope.
No fallthrough, recovery, or continuation is permitted.
"""

from enum import Enum


class StopState(str, Enum):
    """
    CLOSED SET — AUTHORITATIVE

    Stop-states represent terminal halts.
    Once entered, no further reasoning may occur within scope.
    """

    HALT_STRUCTURAL = "HALT_STRUCTURAL"
    HALT_CONFLICT = "HALT_CONFLICT"

    @classmethod
    def is_terminal(cls, state: "StopState") -> bool:
        """
        Indicates whether the provided state is terminal.

        All StopState values are terminal by definition.
        """
        return state in {
            cls.HALT_STRUCTURAL,
            cls.HALT_CONFLICT,
        }

    @classmethod
    def requires_immediate_termination(cls, state: "StopState") -> bool:
        """
        Declarative helper indicating that execution MUST cease.

        This introduces no control flow; it only encodes policy.
        """
        return cls.is_terminal(state)

## Assistant

Here is the **full replacement** for:

**`src/aletheia_forensis/termination/stop_states.py`**

All subsystem / subletter references are removed.  
No enum values, semantics, or behavior changed.

```python
"""
Termination Layer
Stop-States (Terminal, Authoritative)

This module encodes the ONLY permitted stop-states.

Stop-states are terminal within scope.
No fallthrough, recovery, or continuation is permitted.
"""

from enum import Enum


class StopState(str, Enum):
    """
    CLOSED SET — AUTHORITATIVE

    Stop-states represent terminal halts.
    Once entered, no further reasoning may occur within scope.
    """

    HALT_STRUCTURAL = "HALT_STRUCTURAL"
    HALT_CONFLICT = "HALT_CONFLICT"

    @classmethod
    def is_terminal(cls, state: "StopState") -> bool:
        """
        Indicates whether the provided state is terminal.

        All StopState values are terminal by definition.
        """
        return state in {
            cls.HALT_STRUCTURAL,
            cls.HALT_CONFLICT,
        }

    @classmethod
    def requires_immediate_termination(cls, state: "StopState") -> bool:
        """
        Declarative helper indicating that execution MUST cease.

        This introduces no control flow; it only encodes policy.
        """
        return cls.is_terminal(state)
```

### Next file  
Paste: **`src/aletheia_forensis/termination/determinism.py`**

## User

"""
Subsystem 6 — Termination Layer
Determinism Envelope (Authoritative)

This module encodes the mandatory determinism envelope bindings
required for every Subsystem 6 artifact, exactly as specified in
Subsystem 6c.

Artifacts are correct ONLY within their determinism envelope.
Any change to any envelope component requires a NEW artifact ID.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class DeterminismEnvelope:
    """
    AUTHORITATIVE — IMMUTABLE

    Every artifact MUST bind to this envelope.
    No fields are optional unless explicitly marked as such.
    """

    # Authoritative media binding
    file_hash: str
    file_bytes_hash: Optional[str]

    # Extraction tooling
    extractor_binary_hash: str
    extractor_config_hash: str

    # Governance bindings
    schema_version: str
    policy_snapshot_id: str
    evidence_snapshot_id: str

    # Optional but explicit bindings
    model_hash: Optional[str] = None
    advisory_retrieval_set_id: Optional[str] = None

    def requires_new_artifact(self, other: "DeterminismEnvelope") -> bool:
        """
        Returns True if any component of the determinism envelope differs.

        Per Subsystem 6c:
        ANY change requires a new artifact.
        """
        return self != other

## Assistant

Here is the **full replacement** for:

**`src/aletheia_forensis/termination/determinism.py`**

All **Subsystem / subletter references are removed**, while **semantics, fields, and tests remain unchanged**.

```python
"""
Termination Layer
Determinism Envelope (Authoritative)

This module encodes the mandatory determinism envelope bindings
required for every termination-layer artifact.

Artifacts are correct ONLY within their determinism envelope.
Any change to any envelope component requires a NEW artifact ID.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class DeterminismEnvelope:
    """
    AUTHORITATIVE — IMMUTABLE

    Every artifact MUST bind to this envelope.
    No fields are optional unless explicitly marked as such.
    """

    # Authoritative media binding
    file_hash: str
    file_bytes_hash: Optional[str]

    # Extraction tooling
    extractor_binary_hash: str
    extractor_config_hash: str

    # Governance bindings
    schema_version: str
    policy_snapshot_id: str
    evidence_snapshot_id: str

    # Optional but explicit bindings
    model_hash: Optional[str] = None
    advisory_retrieval_set_id: Optional[str] = None

    def requires_new_artifact(self, other: "DeterminismEnvelope") -> bool:
        """
        Returns True if any component of the determinism envelope differs.

        ANY change requires a new artifact.
        """
        return self != other
```

### Next file  
Paste: **`src/aletheia_forensis/termination/admissibility.py`**

## User

"""
Subsystem 6 — Termination Layer
Evidence Admissibility Classification (Authoritative)

This module encodes the ONLY permitted admissibility states for evidence,
exactly as specified in Subsystem 6c.

All evidence MUST be explicitly classified.
Silent inclusion or exclusion is forbidden.
"""

from enum import Enum


class EvidenceAdmissibility(str, Enum):
    """
    CLOSED SET — AUTHORITATIVE

    Every piece of evidence MUST be classified as exactly one of:
    - ADMISSIBLE
    - INADMISSIBLE
    - UNVERIFIED

    No other values are permitted.
    """

    ADMISSIBLE = "ADMISSIBLE"
    INADMISSIBLE = "INADMISSIBLE"
    UNVERIFIED = "UNVERIFIED"

    @classmethod
    def is_admissible(cls, status: "EvidenceAdmissibility") -> bool:
        """
        Declarative helper indicating admissible evidence.
        """
        return status == cls.ADMISSIBLE

    @classmethod
    def is_inadmissible(cls, status: "EvidenceAdmissibility") -> bool:
        """
        Declarative helper indicating explicitly excluded evidence.
        """
        return status == cls.INADMISSIBLE

    @classmethod
    def is_unverified(cls, status: "EvidenceAdmissibility") -> bool:
        """
        Declarative helper indicating unverified evidence.

        Per Subsystem 6c:
        - UNVERIFIED evidence MUST result in UNKNOWN or HALT_* outcomes.
        """
        return status == cls.UNVERIFIED

## Assistant

Here is the **full replacement** for:

**`src/aletheia_forensis/termination/admissibility.py`**

All **Subsystem / subletter references are removed**, with **no semantic, behavioral, or test impact**.

```python
"""
Termination Layer
Evidence Admissibility Classification (Authoritative)

This module encodes the ONLY permitted admissibility states for evidence.

All evidence MUST be explicitly classified.
Silent inclusion or exclusion is forbidden.
"""

from enum import Enum


class EvidenceAdmissibility(str, Enum):
    """
    CLOSED SET — AUTHORITATIVE

    Every piece of evidence MUST be classified as exactly one of:
    - ADMISSIBLE
    - INADMISSIBLE
    - UNVERIFIED

    No other values are permitted.
    """

    ADMISSIBLE = "ADMISSIBLE"
    INADMISSIBLE = "INADMISSIBLE"
    UNVERIFIED = "UNVERIFIED"

    @classmethod
    def is_admissible(cls, status: "EvidenceAdmissibility") -> bool:
        """
        Declarative helper indicating admissible evidence.
        """
        return status == cls.ADMISSIBLE

    @classmethod
    def is_inadmissible(cls, status: "EvidenceAdmissibility") -> bool:
        """
        Declarative helper indicating explicitly excluded evidence.
        """
        return status == cls.INADMISSIBLE

    @classmethod
    def is_unverified(cls, status: "EvidenceAdmissibility") -> bool:
        """
        Declarative helper indicating unverified evidence.

        UNVERIFIED evidence MUST result in UNKNOWN or HALT_* outcomes.
        """
        return status == cls.UNVERIFIED
```

### Next file  
Paste: **`src/aletheia_forensis/termination/scope.py`**

## User

"""
Subsystem 6 — Termination Layer
Evaluation Scope & Exhaustiveness (Authoritative)

This module encodes the ONLY permitted evaluation scopes,
exactly as specified in Subsystem 6c.

Scope governs whether negative assertions are even admissible.
Scope is immutable once declared.
"""

from enum import Enum


class EvaluationScope(str, Enum):
    """
    CLOSED SET — AUTHORITATIVE

    Every evaluation MUST declare exactly one scope.
    No default scope is permitted.
    No scope mutation is permitted.
    """

    EXHAUSTIVE = "EXHAUSTIVE"
    NON_EXHAUSTIVE = "NON_EXHAUSTIVE"

    @classmethod
    def permits_negative_assertions(cls, scope: "EvaluationScope") -> bool:
        """
        Returns True if negative assertions are permitted under this scope.

        Per Subsystem 6c:
        - Negative assertions are FORBIDDEN unless scope is EXHAUSTIVE.
        """
        return scope == cls.EXHAUSTIVE

    @classmethod
    def is_exhaustive(cls, scope: "EvaluationScope") -> bool:
        """
        Declarative helper indicating exhaustive scope.
        """
        return scope == cls.EXHAUSTIVE

    @classmethod
    def is_non_exhaustive(cls, scope: "EvaluationScope") -> bool:
        """
        Declarative helper indicating non-exhaustive scope.
        """
        return scope == cls.NON_EXHAUSTIVE

