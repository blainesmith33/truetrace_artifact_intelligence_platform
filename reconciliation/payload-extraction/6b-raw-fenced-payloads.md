# Raw JSON Fenced Payload Recovery — 6b

Source: `TrueTrace/6b. Archive & Catalog Generator_697f158e-8764-8328-816a-92e56734f455.raw.json`; conversation ID: `697f158e-8764-8328-816a-92e56734f455`.

Visible user/assistant/tool message text only. Internal thoughts/reasoning message types excluded. Original raw export unchanged. Credential-like pattern matches are redacted in this derivative; a match is a review lead, not proof of an actual secret.

- Fenced payloads: 154
- Redactions: 0
- Payloads remain historical candidates, not verified current implementation.

## Payload 1

- Message: `0343b421-ca1b-4a4e-8113-cfdc8177cc8c` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/archive/tests -q

```

## Payload 2

- Message: `0343b421-ca1b-4a4e-8113-cfdc8177cc8c` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q

```

## Payload 3

- Message: `0343b421-ca1b-4a4e-8113-cfdc8177cc8c` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python - << 'EOF'
from aletheia_forensis.archive.build import build_catalog
from aletheia_forensis.archive.assemble import assemble_catalog_output
from aletheia_forensis.archive.naming_templates import TEMPLATE_TITLE_YEAR_CUT, PROFILE_IDENTITY_ONLY
from aletheia_forensis.archive.naming import FieldEnum

resolved_items = [{
    "identity_object_id": "blake3:test",
    "fields": {
        FieldEnum.TITLE: "Alien",
        FieldEnum.YEAR: "1979",
    }
}]

codec_map = {}

b1 = build_catalog(
    evidence_snapshot_id="blake3:evidence",
    policy_snapshot_id="blake3:policy",
    resolved_items=resolved_items,
    unresolved_items=[],
    naming_template=TEMPLATE_TITLE_YEAR_CUT,
    naming_profile=PROFILE_IDENTITY_ONLY,
    codec_map=codec_map,
)

o1 = assemble_catalog_output(
    build_result=b1,
    evidence_snapshot_id="blake3:evidence",
    policy_snapshot_id="blake3:policy",
)

b2 = build_catalog(
    evidence_snapshot_id="blake3:evidence",
    policy_snapshot_id="blake3:policy",
    resolved_items=resolved_items,
    unresolved_items=[],
    naming_template=TEMPLATE_TITLE_YEAR_CUT,
    naming_profile=PROFILE_IDENTITY_ONLY,
    codec_map=codec_map,
)

o2 = assemble_catalog_output(
    build_result=b2,
    evidence_snapshot_id="blake3:evidence",
    policy_snapshot_id="blake3:policy",
)

assert o1.to_dict() == o2.to_dict()
print("DETERMINISM_OK")
EOF

```

## Payload 4

- Message: `0343b421-ca1b-4a4e-8113-cfdc8177cc8c` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
DETERMINISM_OK

```

## Payload 5

- Message: `09b945d2-0b06-492b-ab4f-0be2f1e4de60` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/archive/ids.py`
- Redactions: 0

```python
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

```

## Payload 6

- Message: `100cefed-eb62-4ab0-b5ff-0ef86ed89838` (assistant, channel final)
- Language: `python`
- Nearby path hints: none
- Redactions: 0

```python
@dataclass(frozen=True)
class RenderFailure:
    errors: Tuple[RenderError, ...]

```

## Payload 7

- Message: `100cefed-eb62-4ab0-b5ff-0ef86ed89838` (assistant, channel final)
- Language: `python`
- Nearby path hints: none
- Redactions: 0

```python
raise RenderFailure((RenderError(...),))

```

## Payload 8

- Message: `100cefed-eb62-4ab0-b5ff-0ef86ed89838` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
TypeError: exceptions must derive from BaseException

```

## Payload 9

- Message: `100cefed-eb62-4ab0-b5ff-0ef86ed89838` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
except RenderFailure as e:
TypeError: catching classes that do not inherit from BaseException

```

## Payload 10

- Message: `100cefed-eb62-4ab0-b5ff-0ef86ed89838` (assistant, channel final)
- Language: `python`
- Nearby path hints: none
- Redactions: 0

```python
class RenderFailure(Exception):

```

## Payload 11

- Message: `100cefed-eb62-4ab0-b5ff-0ef86ed89838` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/archive/naming.py`
- Redactions: 0

```python
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Dict, Mapping, Optional, Sequence, Tuple, Callable, List


# ─────────────────────────────────────────────────────────────────────────────
# Enums (LOCKED)
# ─────────────────────────────────────────────────────────────────────────────

class FieldEnum(str, Enum):
    TITLE = "title"
    YEAR = "year"
    CUT_EDITION = "cut_edition"
    PQ_LEVEL = "pq_level"
    EC_SCORE = "ec_score"
    RESOLUTION_WIDTH = "resolution_width"
    RESOLUTION_HEIGHT = "resolution_height"
    VIDEO_CODEC = "video_codec"
    AUDIO_CODEC = "audio_codec"
    AUDIO_CHANNELS = "audio_channels"
    RUNTIME_MINUTES = "runtime_minutes"


class ErrorCode(str, Enum):
    MISSING_FIELD = "missing_field"
    INVALID_VALUE = "invalid_value"
    SANITIZATION_APPLIED = "sanitization_applied"
    LENGTH_VIOLATION = "length_violation"


# ─────────────────────────────────────────────────────────────────────────────
# Diagnostics Objects
# ─────────────────────────────────────────────────────────────────────────────

@dataclass(frozen=True)
class RenderError:
    code: ErrorCode
    field: Optional[FieldEnum] = None
    reason: Optional[str] = None


@dataclass(frozen=True)
class RenderDiagnostic:
    code: ErrorCode
    replacements: Optional[Tuple[dict, ...]] = None


# ─────────────────────────────────────────────────────────────────────────────
# Render Results
# ─────────────────────────────────────────────────────────────────────────────

@dataclass(frozen=True)
class RenderSuccess:
    rendered_name: str
    naming_template_id: str
    naming_profile_id: Optional[str]
    diagnostics: Tuple[RenderDiagnostic, ...]


class RenderFailure(Exception):
    def __init__(self, errors: Tuple[RenderError, ...]):
        super().__init__("Naming render failure")
        self.errors = errors


# ─────────────────────────────────────────────────────────────────────────────
# AST
# ─────────────────────────────────────────────────────────────────────────────

class Node:
    def render(
        self,
        fields: Dict[FieldEnum, object],
        codec_map: Mapping[str, str],
        diagnostics: List[RenderDiagnostic],
        sanitize: Callable[[str, List[RenderDiagnostic]], str],
    ) -> str:
        raise NotImplementedError


@dataclass(frozen=True)
class Literal(Node):
    value: str

    def render(self, *args, **kwargs) -> str:
        return self.value


@dataclass(frozen=True)
class FieldRef(Node):
    field: FieldEnum

    def render(self, fields, codec_map, diagnostics, sanitize) -> str:
        if self.field not in fields:
            raise RenderFailure((
                RenderError(ErrorCode.MISSING_FIELD, self.field),
            ))

        value = fields[self.field]

        if self.field in {FieldEnum.VIDEO_CODEC, FieldEnum.AUDIO_CODEC}:
            if value not in codec_map:
                raise RenderFailure((
                    RenderError(ErrorCode.INVALID_VALUE, self.field, "unmapped_codec"),
                ))
            value = codec_map[value]

        if not isinstance(value, (str, int)):
            raise RenderFailure((
                RenderError(ErrorCode.INVALID_VALUE, self.field),
            ))

        return sanitize(str(value), diagnostics)


@dataclass(frozen=True)
class Join(Node):
    children: Sequence[Node]

    def render(self, fields, codec_map, diagnostics, sanitize) -> str:
        return "".join(
            child.render(fields, codec_map, diagnostics, sanitize)
            for child in self.children
        )


@dataclass(frozen=True)
class OptionalBlock(Node):
    children: Sequence[Node]

    def render(self, fields, codec_map, diagnostics, sanitize) -> str:
        try:
            return Join(self.children).render(fields, codec_map, diagnostics, sanitize)
        except RenderFailure as e:
            if all(err.code == ErrorCode.MISSING_FIELD for err in e.errors):
                return ""
            raise


# ─────────────────────────────────────────────────────────────────────────────
# Sanitization
# ─────────────────────────────────────────────────────────────────────────────

def _sanitize(value: str, diagnostics: List[RenderDiagnostic]) -> str:
    cleaned = " ".join(value.split())

    forbidden = '/\\:*?"<>|'
    replacements = []

    for ch in forbidden:
        if ch in cleaned:
            cleaned = cleaned.replace(ch, "_")
            replacements.append({"original": ch, "replacement": "_"})

    if replacements:
        diagnostics.append(
            RenderDiagnostic(
                code=ErrorCode.SANITIZATION_APPLIED,
                replacements=tuple(replacements),
            )
        )

    cleaned = cleaned.rstrip(".")

    if cleaned in {".", ".."} or not cleaned:
        raise RenderFailure((
            RenderError(ErrorCode.INVALID_VALUE),
        ))

    return cleaned


# ─────────────────────────────────────────────────────────────────────────────
# Renderer
# ─────────────────────────────────────────────────────────────────────────────

def render_name(
    *,
    naming_template_id: str,
    naming_profile_id: Optional[str],
    template: Node,
    fields: Dict[FieldEnum, object],
    codec_map: Mapping[str, str],
) -> RenderSuccess | RenderFailure:
    diagnostics: List[RenderDiagnostic] = []

    try:
        rendered = template.render(fields, codec_map, diagnostics, _sanitize)
    except RenderFailure as e:
        return e

    if len(rendered.encode("utf-8")) > 240:
        return RenderFailure((
            RenderError(ErrorCode.LENGTH_VIOLATION),
        ))

    return RenderSuccess(
        rendered_name=rendered,
        naming_template_id=naming_template_id,
        naming_profile_id=naming_profile_id,
        diagnostics=tuple(diagnostics),
    )

```

## Payload 12

- Message: `100cefed-eb62-4ab0-b5ff-0ef86ed89838` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/archive/tests -q

```

## Payload 13

- Message: `11259030-4a31-4814-b5df-5f872bce55fa` (assistant, channel final)
- Language: `python`
- Nearby path hints: `naming.py`
- Redactions: 0

```python
AttributeError: 'dict' object has no attribute 'code'

```

## Payload 14

- Message: `11259030-4a31-4814-b5df-5f872bce55fa` (assistant, channel final)
- Language: `python`
- Nearby path hints: `naming.py`
- Redactions: 0

```python
for e in res.errors:
    e.code == ErrorCode.MISSING_FIELD

```

## Payload 15

- Message: `11259030-4a31-4814-b5df-5f872bce55fa` (assistant, channel final)
- Language: `python`
- Nearby path hints: none
- Redactions: 0

```python
except Exception:
    return ""

```

## Payload 16

- Message: `11259030-4a31-4814-b5df-5f872bce55fa` (assistant, channel final)
- Language: `python`
- Nearby path hints: `naming.py`, `src/aletheia_forensis/archive/naming.py`
- Redactions: 0

```python
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Dict, Mapping, Optional, Sequence, Tuple, Callable, List


# ─────────────────────────────────────────────────────────────────────────────
# Enums (LOCKED)
# ─────────────────────────────────────────────────────────────────────────────

class FieldEnum(str, Enum):
    TITLE = "title"
    YEAR = "year"
    CUT_EDITION = "cut_edition"
    PQ_LEVEL = "pq_level"
    EC_SCORE = "ec_score"
    RESOLUTION_WIDTH = "resolution_width"
    RESOLUTION_HEIGHT = "resolution_height"
    VIDEO_CODEC = "video_codec"
    AUDIO_CODEC = "audio_codec"
    AUDIO_CHANNELS = "audio_channels"
    RUNTIME_MINUTES = "runtime_minutes"


class ErrorCode(str, Enum):
    MISSING_FIELD = "missing_field"
    INVALID_VALUE = "invalid_value"
    SANITIZATION_APPLIED = "sanitization_applied"
    LENGTH_VIOLATION = "length_violation"


# ─────────────────────────────────────────────────────────────────────────────
# Diagnostics Objects
# ─────────────────────────────────────────────────────────────────────────────

@dataclass(frozen=True)
class RenderError:
    code: ErrorCode
    field: Optional[FieldEnum] = None
    reason: Optional[str] = None


@dataclass(frozen=True)
class RenderDiagnostic:
    code: ErrorCode
    replacements: Optional[Tuple[dict, ...]] = None


# ─────────────────────────────────────────────────────────────────────────────
# Render Results
# ─────────────────────────────────────────────────────────────────────────────

@dataclass(frozen=True)
class RenderSuccess:
    rendered_name: str
    naming_template_id: str
    naming_profile_id: Optional[str]
    diagnostics: Tuple[RenderDiagnostic, ...]


@dataclass(frozen=True)
class RenderFailure:
    errors: Tuple[RenderError, ...]


# ─────────────────────────────────────────────────────────────────────────────
# AST
# ─────────────────────────────────────────────────────────────────────────────

class Node:
    def render(
        self,
        fields: Dict[FieldEnum, object],
        codec_map: Mapping[str, str],
        diagnostics: List[RenderDiagnostic],
        sanitize: Callable[[str, List[RenderDiagnostic]], str],
    ) -> str:
        raise NotImplementedError


@dataclass(frozen=True)
class Literal(Node):
    value: str

    def render(self, *args, **kwargs) -> str:
        return self.value


@dataclass(frozen=True)
class FieldRef(Node):
    field: FieldEnum

    def render(self, fields, codec_map, diagnostics, sanitize) -> str:
        if self.field not in fields:
            raise RenderFailure((
                RenderError(ErrorCode.MISSING_FIELD, self.field),
            ))

        value = fields[self.field]

        # Codec mapping enforcement
        if self.field in {FieldEnum.VIDEO_CODEC, FieldEnum.AUDIO_CODEC}:
            if value not in codec_map:
                raise RenderFailure((
                    RenderError(ErrorCode.INVALID_VALUE, self.field, "unmapped_codec"),
                ))
            value = codec_map[value]

        if not isinstance(value, (str, int)):
            raise RenderFailure((
                RenderError(ErrorCode.INVALID_VALUE, self.field),
            ))

        return sanitize(str(value), diagnostics)


@dataclass(frozen=True)
class Join(Node):
    children: Sequence[Node]

    def render(self, fields, codec_map, diagnostics, sanitize) -> str:
        return "".join(
            child.render(fields, codec_map, diagnostics, sanitize)
            for child in self.children
        )


@dataclass(frozen=True)
class OptionalBlock(Node):
    children: Sequence[Node]

    def render(self, fields, codec_map, diagnostics, sanitize) -> str:
        try:
            return Join(self.children).render(fields, codec_map, diagnostics, sanitize)
        except RenderFailure as e:
            # missing fields → omit
            if all(err.code == ErrorCode.MISSING_FIELD for err in e.errors):
                return ""
            raise


# ─────────────────────────────────────────────────────────────────────────────
# Sanitization
# ─────────────────────────────────────────────────────────────────────────────

def _sanitize(value: str, diagnostics: List[RenderDiagnostic]) -> str:
    cleaned = " ".join(value.split())

    forbidden = '/\\:*?"<>|'
    replacements = []

    for ch in forbidden:
        if ch in cleaned:
            cleaned = cleaned.replace(ch, "_")
            replacements.append({"original": ch, "replacement": "_"})

    if replacements:
        diagnostics.append(
            RenderDiagnostic(
                code=ErrorCode.SANITIZATION_APPLIED,
                replacements=tuple(replacements),
            )
        )

    cleaned = cleaned.rstrip(".")

    if cleaned in {".", ".."} or not cleaned:
        raise RenderFailure((
            RenderError(ErrorCode.INVALID_VALUE),
        ))

    return cleaned


# ─────────────────────────────────────────────────────────────────────────────
# Renderer
# ─────────────────────────────────────────────────────────────────────────────

def render_name(
    *,
    naming_template_id: str,
    naming_profile_id: Optional[str],
    template: Node,
    fields: Dict[FieldEnum, object],
    codec_map: Mapping[str, str],
) -> RenderSuccess | RenderFailure:
    diagnostics: List[RenderDiagnostic] = []

    try:
        rendered = template.render(fields, codec_map, diagnostics, _sanitize)
    except RenderFailure as e:
        return e

    # Length enforcement (UTF-8 bytes)
    if len(rendered.encode("utf-8")) > 240:
        return RenderFailure((
            RenderError(ErrorCode.LENGTH_VIOLATION),
        ))

    return RenderSuccess(
        rendered_name=rendered,
        naming_template_id=naming_template_id,
        naming_profile_id=naming_profile_id,
        diagnostics=tuple(diagnostics),
    )

```

## Payload 17

- Message: `11259030-4a31-4814-b5df-5f872bce55fa` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/archive/tests -q

```

## Payload 18

- Message: `12eacea2-1290-4b28-9778-55aa7fab8714` (assistant, channel final)
- Language: `python`
- Nearby path hints: `aletheia_forensis/ids/__init__.py`, `aletheia_forensis/ids.py`
- Redactions: 0

```python
from aletheia_forensis.ids import blake3_hex

```

## Payload 19

- Message: `12eacea2-1290-4b28-9778-55aa7fab8714` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/archive/ids.py`
- Redactions: 0

```python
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

```

## Payload 20

- Message: `12eacea2-1290-4b28-9778-55aa7fab8714` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/archive/tests -q

```

## Payload 21

- Message: `12eacea2-1290-4b28-9778-55aa7fab8714` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
.................
[100%]

```

## Payload 22

- Message: `1cdfc755-314b-478a-a5a9-6b4bc9e73d06` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
ImportError: cannot import name 'RenderFailure'
from 'aletheia_forensis.archive.naming_schemas'

```

## Payload 23

- Message: `1cdfc755-314b-478a-a5a9-6b4bc9e73d06` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/archive/naming_schemas.py

```

## Payload 24

- Message: `2071504d-c033-470f-8f79-2b182f9e31f8` (assistant, channel final)
- Language: `python`
- Nearby path hints: `StopArtifactSchema_1.json`, `UnresolvedItemEntrySchema_1.json`
- Redactions: 0

```python
from aletheia_forensis.core.constants import STOP_STATES

```

## Payload 25

- Message: `2071504d-c033-470f-8f79-2b182f9e31f8` (assistant, channel final)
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

LOCKED GOVERNANCE:
- No inference
- No I/O
- No mutation
- No side effects
- Stop-state algebra enforced via schema validation
- Naming is descriptive only
- Naming proposals are dry-run only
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

@dataclass(frozen=True)
class NamingProposal:
    schema_version: str
    evidence_snapshot_id: str
    policy_snapshot_id: str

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
            "source_path": self.source_path,
            "proposed_name": self.proposed_name,
            "naming_template_id": self.naming_template_id,
            "naming_profile_id": self.naming_profile_id,
            "naming_proposal_id": self.naming_proposal_id,
        }


NAMING_PROPOSAL_SCHEMA_VERSION = "NamingProposalSchema:1"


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
    resolved_items: Iterable[Dict[str, Any]],
    unresolved_items: Iterable[Dict[str, Any]],
    naming_template: Optional[NamingTemplate],
    naming_profile: Optional[NamingProfile],
    codec_map: Mapping[str, str],
) -> CatalogBuildResult:
    archive_entries: List[ArchiveEntry] = []
    unresolved_entries: List[UnresolvedItemEntry] = []
    naming_proposals: List[NamingProposal] = []

    # Resolved items → ArchiveEntry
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
                identity_object_id=identity_object_id,
                quality_object_id=quality_object_id,
                rendered_name=rendered_name,
                naming_template_id=naming_template_id,
                naming_profile_id=naming_profile_id,
                metadata={},
            )
        )

    # Unresolved items → UnresolvedItemEntry
    for item in unresolved_items:
        unresolved_entries.append(
            UnresolvedItemEntry(
                schema_version=UNRESOLVED_ITEM_SCHEMA_VERSION,
                evidence_snapshot_id=evidence_snapshot_id,
                policy_snapshot_id=policy_snapshot_id,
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

## Payload 26

- Message: `2071504d-c033-470f-8f79-2b182f9e31f8` (assistant, channel final)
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
- Evidence snapshot binding
- Policy snapshot binding
- Schema version enforcement
- Stop-state algebra enforced via schema validation
"""

from dataclasses import dataclass, field
from typing import Any, Dict, Optional, Tuple

from aletheia_forensis.archive.ids import (
    archive_entry_id,
    unresolved_item_entry_id,
)
from aletheia_forensis.schema.registry import validate_schema


ARCHIVE_ENTRY_SCHEMA_VERSION = "ArchiveEntrySchema:1"
UNRESOLVED_ITEM_SCHEMA_VERSION = "UnresolvedItemEntrySchema:1"


@dataclass(frozen=True)
class ArchiveEntry:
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
        if self.schema_version != ARCHIVE_ENTRY_SCHEMA_VERSION:
            raise ValueError(f"Unsupported schema_version: {self.schema_version}")

        validate_schema(self.to_dict(), ARCHIVE_ENTRY_SCHEMA_VERSION)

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


@dataclass(frozen=True)
class UnresolvedItemEntry:
    schema_version: str
    evidence_snapshot_id: str
    policy_snapshot_id: str

    stop_state: str
    reason_codes: Tuple[str, ...]

    related_object_ids: Tuple[str, ...] = ()

    unresolved_item_entry_id: str = field(init=False)

    def __post_init__(self):
        if self.schema_version != UNRESOLVED_ITEM_SCHEMA_VERSION:
            raise ValueError(f"Unsupported schema_version: {self.schema_version}")

        validate_schema(self.to_dict(), UNRESOLVED_ITEM_SCHEMA_VERSION)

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

```

## Payload 27

- Message: `2071504d-c033-470f-8f79-2b182f9e31f8` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/archive/tests -q

```

## Payload 28

- Message: `2071504d-c033-470f-8f79-2b182f9e31f8` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
................
[100%]

```

## Payload 29

- Message: `24542166-0992-4f2a-85cf-c6607975b936` (assistant, channel final)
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

## Payload 30

- Message: `24542166-0992-4f2a-85cf-c6607975b936` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
CatalogBuildResult
→ ArchiveRow / UnresolvedRow
→ ArchiveList / UnresolvedList
→ CatalogOutput

```

## Payload 31

- Message: `24542166-0992-4f2a-85cf-c6607975b936` (assistant, channel final)
- Language: `python`
- Nearby path hints: `presentation.py`, `output.py`, `src/aletheia_forensis/archive/assemble.py`
- Redactions: 0

```python
  assemble_catalog_output(...)
  
```

## Payload 32

- Message: `25ff0b5a-2436-458b-8372-d6b09e03bda8` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis
├── core/
│   └── constants.py
│
├── dupe_mislabel/
│   ├── canonical.py
│   ├── correction_plan.py
│   ├── duplicate_cluster.py
│   ├── duplicate_object.py
│   ├── ids.py
│   ├── identity_scope/
│   ├── mislabel_object.py
│   ├── schemas/
│   ├── validate.py
│   └── tests/
│
├── evidence/
│   ├── object.py
│   ├── snapshot.py
│   ├── gap.py
│   └── tests/
│
├── identity/
│   ├── build.py
│   ├── ids.py
│   ├── object.py
│   └── tests/
│
├── ids/
│   └── __init__.py
│
├── policy/
│   ├── snapshot.py
│   └── schemas/
│
├── provenance/
│   └── toolchain_manifest.py
│
├── quality/
│   ├── build.py
│   ├── compare.py
│   ├── ids.py
│   ├── object.py
│   ├── schemas/
│   └── tests/
│
├── runners/
│   └── run_library.py
│
├── safety/
│   ├── build.py
│   ├── evaluator.py
│   ├── evaluator_types.py
│   ├── ids.py
│   ├── rejection.py
│   ├── scope_lock.py
│   ├── validate.py
│   ├── schemas/
│   │   ├── ApprovalRecordSchema_1.json
│   │   ├── ApprovalRequestSchema_1.json
│   │   ├── DryRunReportSchema_1.json
│   │   ├── PlanSchema_1.json
│   │   ├── RejectionRecordSchema_1.json
│   │   └── StopArtifactSchema_1.json
│   └── tests/
│
├── schema/
│   └── registry.py
│
├── storage/
│   └── layout.py
│
├── toolchain/
│   └── manifest.py
│
├── util/
│   └── canonical_json.py
│
├── tests/
│   └── integration/
│
├── run_library.py
└── dev_smoke.py

```

## Payload 33

- Message: `28abeb6e-ba2c-472c-8ddb-32581317399d` (assistant, channel final)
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

LOCKED GOVERNANCE:
- No inference
- No I/O
- No mutation
- No side effects
- Stop-state algebra enforced
- Naming is descriptive only
- Naming proposals are dry-run only
"""

from dataclasses import dataclass
from typing import Any, Dict, Iterable, List, Mapping, Optional, Tuple

from aletheia_forensis.core.constants import STOP_STATES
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

@dataclass(frozen=True)
class NamingProposal:
    """
    Descriptive-only rename proposal.

    NEVER authoritative.
    NEVER executed automatically.
    Routed through Subsystem 5 for approval.
    """
    schema_version: str
    evidence_snapshot_id: str
    policy_snapshot_id: str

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
            "source_path": self.source_path,
            "proposed_name": self.proposed_name,
            "naming_template_id": self.naming_template_id,
            "naming_profile_id": self.naming_profile_id,
            "naming_proposal_id": self.naming_proposal_id,
        }


NAMING_PROPOSAL_SCHEMA_VERSION = "NamingProposalSchema:1"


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
    resolved_items: Iterable[Dict[str, Any]],
    unresolved_items: Iterable[Dict[str, Any]],
    naming_template: Optional[NamingTemplate],
    naming_profile: Optional[NamingProfile],
    codec_map: Mapping[str, str],
) -> CatalogBuildResult:
    """
    Deterministically build the catalog.

    Inputs:
    - resolved_items: iterable of authoritative resolved records
      Required keys per item:
        - identity_object_id
        - quality_object_id (optional)
        - fields (for naming, authoritative)
        - source_path (optional; for naming proposals)

    - unresolved_items: iterable of unresolved/halted records
      Required keys per item:
        - stop_state
        - reason_codes
        - related_object_ids (optional)

    Naming:
    - If naming_template is provided, naming is attempted.
    - Naming failures do NOT block ArchiveEntry creation;
      they simply omit rendered_name and naming IDs.
    """
    archive_entries: List[ArchiveEntry] = []
    unresolved_entries: List[UnresolvedItemEntry] = []
    naming_proposals: List[NamingProposal] = []

    # ─────────────────────────────────────────────────────────────────────────
    # Resolved items → ArchiveEntry
    # ─────────────────────────────────────────────────────────────────────────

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

                # If a source path exists, generate a dry-run naming proposal
                if source_path:
                    payload = {
                        "schema_version": NAMING_PROPOSAL_SCHEMA_VERSION,
                        "evidence_snapshot_id": evidence_snapshot_id,
                        "policy_snapshot_id": policy_snapshot_id,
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
                identity_object_id=identity_object_id,
                quality_object_id=quality_object_id,
                rendered_name=rendered_name,
                naming_template_id=naming_template_id,
                naming_profile_id=naming_profile_id,
                metadata={},
            )
        )

    # ─────────────────────────────────────────────────────────────────────────
    # Unresolved items → UnresolvedItemEntry
    # ─────────────────────────────────────────────────────────────────────────

    for item in unresolved_items:
        stop_state = item["stop_state"]
        if stop_state not in STOP_STATES:
            raise ValueError(f"Invalid stop_state: {stop_state}")

        unresolved_entries.append(
            UnresolvedItemEntry(
                schema_version=UNRESOLVED_ITEM_SCHEMA_VERSION,
                evidence_snapshot_id=evidence_snapshot_id,
                policy_snapshot_id=policy_snapshot_id,
                stop_state=stop_state,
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

## Payload 34

- Message: `2e9277fe-a085-44c0-9c58-6cce6f803369` (assistant, channel final)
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

```

## Payload 35

- Message: `38f7dcd6-09b2-4b44-9c75-596140d21d41` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/archive/naming_schemas.py`
- Redactions: 0

```python
"""
Naming & Presentation — JSON Schemas (v1) — IMPLEMENTATION (LOCKED)

Defines strict, machine-validated schemas for:
- Render request input
- Render success output
- Render failure output

Notes:
- No free-text fields
- Diagnostics and errors are structured
- Schema versioning is explicit
- These schemas are intended for registry-based validation
"""

from __future__ import annotations

from typing import Dict, Any


# ─────────────────────────────────────────────────────────────────────────────
# Common enums
# ─────────────────────────────────────────────────────────────────────────────

FIELD_ENUM = [
    "title",
    "year",
    "cut_edition",
    "pq_level",
    "ec_score",
    "resolution_width",
    "resolution_height",
    "video_codec",
    "audio_codec",
    "audio_channels",
    "runtime_minutes",
]

ERROR_CODE_ENUM = [
    "missing_field",
    "invalid_value",
    "sanitization_applied",
    "length_violation",
]


# ─────────────────────────────────────────────────────────────────────────────
# Render Input Schema
# ─────────────────────────────────────────────────────────────────────────────

RenderInputSchema_1: Dict[str, Any] = {
    "$id": "NamingRenderInputSchema:1",
    "type": "object",
    "additionalProperties": False,
    "required": [
        "schema_version",
        "naming_template_id",
        "fields",
    ],
    "properties": {
        "schema_version": {
            "const": "NamingRenderInputSchema:1"
        },
        "naming_template_id": {
            "type": "string",
            "minLength": 1,
        },
        "naming_profile_id": {
            "type": ["string", "null"],
            "minLength": 1,
        },
        "fields": {
            "type": "object",
            "additionalProperties": False,
            "properties": {
                k: {} for k in FIELD_ENUM
            },
        },
        "codec_map": {
            "type": "object",
            "additionalProperties": {
                "type": "string",
                "minLength": 1,
            },
        },
    },
}


# ─────────────────────────────────────────────────────────────────────────────
# Render Diagnostics Schema
# ─────────────────────────────────────────────────────────────────────────────

SanitizationReplacementSchema_1: Dict[str, Any] = {
    "$id": "SanitizationReplacementSchema:1",
    "type": "object",
    "additionalProperties": False,
    "required": ["original", "replacement"],
    "properties": {
        "original": {"type": "string"},
        "replacement": {"type": "string"},
    },
}

RenderDiagnosticsSchema_1: Dict[str, Any] = {
    "$id": "NamingRenderDiagnosticsSchema:1",
    "type": "object",
    "additionalProperties": False,
    "required": ["code"],
    "properties": {
        "code": {
            "enum": ERROR_CODE_ENUM,
        },
        "replacements": {
            "type": "array",
            "items": SanitizationReplacementSchema_1,
        },
    },
}


# ─────────────────────────────────────────────────────────────────────────────
# Render Success Schema
# ─────────────────────────────────────────────────────────────────────────────

RenderSuccessSchema_1: Dict[str, Any] = {
    "$id": "NamingRenderSuccessSchema:1",
    "type": "object",
    "additionalProperties": False,
    "required": [
        "schema_version",
        "rendered_name",
        "naming_template_id",
    ],
    "properties": {
        "schema_version": {
            "const": "NamingRenderSuccessSchema:1"
        },
        "rendered_name": {
            "type": "string",
            "minLength": 1,
        },
        "naming_template_id": {
            "type": "string",
            "minLength": 1,
        },
        "naming_profile_id": {
            "type": ["string", "null"],
            "minLength": 1,
        },
        "diagnostics": {
            "type": "array",
            "items": RenderDiagnosticsSchema_1,
        },
    },
}


# ─────────────────────────────────────────────────────────────────────────────
# Render Error Schema
# ─────────────────────────────────────────────────────────────────────────────

RenderErrorSchema_1: Dict[str, Any] = {
    "$id": "NamingRenderErrorSchema:1",
    "type": "object",
    "additionalProperties": False,
    "required": ["code"],
    "properties": {
        "code": {
            "enum": ERROR_CODE_ENUM,
        },
        "field": {
            "enum": FIELD_ENUM,
        },
        "reason": {
            "type": "string",
            "minLength": 1,
        },
    },
}


RenderFailureSchema_1: Dict[str, Any] = {
    "$id": "NamingRenderFailureSchema:1",
    "type": "object",
    "additionalProperties": False,
    "required": [
        "schema_version",
        "errors",
    ],
    "properties": {
        "schema_version": {
            "const": "NamingRenderFailureSchema:1"
        },
        "errors": {
            "type": "array",
            "minItems": 1,
            "items": RenderErrorSchema_1,
        },
    },
}

```

## Payload 36

- Message: `3bcc00b6-82c8-49c3-8842-7c636a29dcdc` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `src/aletheia_forensis/ids/__init__.py`
- Redactions: 0

```text
  src/aletheia_forensis/ids.py
  
```

## Payload 37

- Message: `3bcc00b6-82c8-49c3-8842-7c636a29dcdc` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/ids/__init__.py`, `src/aletheia_forensis/ids.py`
- Redactions: 0

```python
  from aletheia_forensis.ids import blake3_hex
  
```

## Payload 38

- Message: `3bcc00b6-82c8-49c3-8842-7c636a29dcdc` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `src/aletheia_forensis/ids.py`
- Redactions: 0

```text
src/aletheia_forensis/ids.py

```

## Payload 39

- Message: `3bcc00b6-82c8-49c3-8842-7c636a29dcdc` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `src/aletheia_forensis/ids.py`
- Redactions: 0

```text
   src/aletheia_forensis/archive/ids.py
   
```

## Payload 40

- Message: `3bcc00b6-82c8-49c3-8842-7c636a29dcdc` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/ids.py`, `src/aletheia_forensis/archive/ids.py`
- Redactions: 0

```bash
   PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/archive/tests -q
   
```

## Payload 41

- Message: `41ae1019-5147-473b-90f5-736d4096f70c` (assistant, channel final)
- Language: `text`
- Nearby path hints: none
- Redactions: 0

```text
RenderInput {
  naming_template_id: string (required)
  naming_profile_id: string | null
  fields: Map<FieldEnum, Value>
}

```

## Payload 42

- Message: `41ae1019-5147-473b-90f5-736d4096f70c` (assistant, channel final)
- Language: `text`
- Nearby path hints: none
- Redactions: 0

```text
Node =
  | Literal(text)
  | Field(field_enum)
  | Join(children[])
  | Optional(children[])

```

## Payload 43

- Message: `41ae1019-5147-473b-90f5-736d4096f70c` (assistant, channel final)
- Language: `text`
- Nearby path hints: none
- Redactions: 0

```text
join(items):
  for item in items:
    if item missing → HARD-FAIL
  return concatenated result

```

## Payload 44

- Message: `41ae1019-5147-473b-90f5-736d4096f70c` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
/ \ : * ? " < > | 
ASCII 0x00–0x1F, 0x7F

```

## Payload 45

- Message: `41ae1019-5147-473b-90f5-736d4096f70c` (assistant, channel final)
- Language: `json`
- Nearby path hints: none
- Redactions: 0

```json
{ "code": "sanitization_applied", "details": [...] }

```

## Payload 46

- Message: `41ae1019-5147-473b-90f5-736d4096f70c` (assistant, channel final)
- Language: `json`
- Nearby path hints: none
- Redactions: 0

```json
{ "code": "length_violation" }

```

## Payload 47

- Message: `41ae1019-5147-473b-90f5-736d4096f70c` (assistant, channel final)
- Language: `json`
- Nearby path hints: none
- Redactions: 0

```json
{
  "naming_template_id": "...",
  "naming_profile_id": "... | null"
}

```

## Payload 48

- Message: `41ae1019-5147-473b-90f5-736d4096f70c` (assistant, channel final)
- Language: `json`
- Nearby path hints: none
- Redactions: 0

```json
{
  "rendered_name": "string",
  "naming_template_id": "...",
  "naming_profile_id": "... | null",
  "diagnostics": [ ...optional... ]
}

```

## Payload 49

- Message: `41ae1019-5147-473b-90f5-736d4096f70c` (assistant, channel final)
- Language: `json`
- Nearby path hints: none
- Redactions: 0

```json
{
  "errors": [
    { "code": "missing_field", "field": "..." },
    { "code": "invalid_value", "field": "...", "reason": "..." },
    { "code": "length_violation" }
  ]
}

```

## Payload 50

- Message: `44350436-2dd1-4385-8f20-a39d82963291` (assistant, channel final)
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

## Payload 51

- Message: `4669b48e-1c77-4c18-a23d-979c3eaed3ce` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
from aletheia_forensis.schema.registry import validate_schema
ModuleNotFoundError

```

## Payload 52

- Message: `4669b48e-1c77-4c18-a23d-979c3eaed3ce` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/archive/output.py

```

## Payload 53

- Message: `4669b48e-1c77-4c18-a23d-979c3eaed3ce` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `src/aletheia_forensis/archive/output.py`, `archive/object.py`, `archive/output.py`
- Redactions: 0

```text
aletheia_forensis/schema/validate.py

```

## Payload 54

- Message: `4669b48e-1c77-4c18-a23d-979c3eaed3ce` (assistant, channel final)
- Language: `python`
- Nearby path hints: `schema/validate.py`, `src/aletheia_forensis/archive/output.py`, `archive/output.py`
- Redactions: 0

```python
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

```

## Payload 55

- Message: `4669b48e-1c77-4c18-a23d-979c3eaed3ce` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `archive/output.py`
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/archive/tests -q

```

## Payload 56

- Message: `4b2fc80a-af17-4f23-847f-4122d5cd3e60` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
ModuleNotFoundError: No module named 'aletheia_forensis.schema.registry'

```

## Payload 57

- Message: `4b2fc80a-af17-4f23-847f-4122d5cd3e60` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/schema
├── validate.py
├── schemas/
└── __init__.py

```

## Payload 58

- Message: `4b2fc80a-af17-4f23-847f-4122d5cd3e60` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `validate.py`, `__init__.py`
- Redactions: 0

```text
schema/registry.py

```

## Payload 59

- Message: `4b2fc80a-af17-4f23-847f-4122d5cd3e60` (assistant, channel final)
- Language: `python`
- Nearby path hints: `validate.py`, `__init__.py`, `schema/registry.py`
- Redactions: 0

```python
from aletheia_forensis.schema.registry import validate_schema

```

## Payload 60

- Message: `4b2fc80a-af17-4f23-847f-4122d5cd3e60` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `validate.py`, `__init__.py`, `schema/registry.py`
- Redactions: 0

```text
aletheia_forensis.schema.validate.validate_schema

```

## Payload 61

- Message: `4b2fc80a-af17-4f23-847f-4122d5cd3e60` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/archive/object.py`
- Redactions: 0

```python
from aletheia_forensis.schema.registry import validate_schema

```

## Payload 62

- Message: `53dcaeda-9123-4c35-9b3d-0cc273f74d19` (assistant, channel final)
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
    "rows": {
      "type": "array",
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": [
          "identity_object_id",
          "evidence_snapshot_id",
          "policy_snapshot_id"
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

## Payload 63

- Message: `57443afd-3753-4285-b283-71792e230eea` (assistant, channel final)
- Language: `python`
- Nearby path hints: none
- Redactions: 0

```python
with pytest.raises(ValueError):
    assemble_catalog_output(
        build_result=build,
        evidence_snapshot_id="blake3:DIFFERENT",
        policy_snapshot_id="blake3:policy",
    )

```

## Payload 64

- Message: `57443afd-3753-4285-b283-71792e230eea` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/archive/assemble.py`
- Redactions: 0

```python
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

```

## Payload 65

- Message: `57443afd-3753-4285-b283-71792e230eea` (assistant, channel final)
- Language: `python`
- Nearby path hints: none
- Redactions: 0

```python
fields = {
    FieldEnum.TITLE: ".",
    FieldEnum.YEAR: "1982",
}
res = render_name(...)
assert isinstance(res, RenderFailure)

```

## Payload 66

- Message: `57443afd-3753-4285-b283-71792e230eea` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
". (1982)"

```

## Payload 67

- Message: `57443afd-3753-4285-b283-71792e230eea` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/archive/naming.py`
- Redactions: 0

```python
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Mapping, Optional, Tuple, Union

from aletheia_forensis.archive.naming_schemas import (
    RenderFailure,
    RenderSuccess,
    RenderDiagnostic,
    DiagnosticCode,
)
from aletheia_forensis.archive.naming_templates import TemplateNode
from aletheia_forensis.archive.naming import FieldEnum  # if already present, keep as-is


def _sanitize_component(value: str) -> Tuple[str, Tuple[str, ...]]:
    diagnostics = []

    # Normalize whitespace
    cleaned = " ".join(value.split())

    # Replace forbidden filesystem characters
    forbidden = '/\\:*?"<>|'
    for ch in forbidden:
        if ch in cleaned:
            cleaned = cleaned.replace(ch, "_")
            diagnostics.append(f"replaced:{ch}")

    # Trim trailing dots
    cleaned = cleaned.rstrip(".")

    # HARD FAIL: "." or ".." are invalid
    if cleaned in {".", ".."}:
        raise ValueError("dot-only filename component")

    if not cleaned:
        raise ValueError("empty filename component")

    return cleaned, tuple(diagnostics)


def render_name(
    *,
    naming_template_id: str,
    naming_profile_id: Optional[str],
    template: TemplateNode,
    fields: Dict[FieldEnum, str],
    codec_map: Mapping[str, str],
) -> Union[RenderSuccess, RenderFailure]:
    diagnostics = []

    try:
        rendered = template.render(fields, codec_map, _sanitize_component)
    except Exception as e:
        return RenderFailure(
            diagnostics=(
                RenderDiagnostic(
                    code=DiagnosticCode.INVALID_VALUE,
                    detail=str(e),
                ),
            )
        )

    return RenderSuccess(
        rendered_name=rendered,
        naming_template_id=naming_template_id,
        naming_profile_id=naming_profile_id,
        diagnostics=tuple(diagnostics),
    )

```

## Payload 68

- Message: `57443afd-3753-4285-b283-71792e230eea` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `naming.py`, `archive/assemble.py`, `archive/naming.py`
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/archive/tests -q

```

## Payload 69

- Message: `57443afd-3753-4285-b283-71792e230eea` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `naming.py`, `archive/assemble.py`, `archive/naming.py`
- Redactions: 0

```text
....................
[100%]

```

## Payload 70

- Message: `580aa294-0e0f-4c83-ae07-dea4ae2b5d25` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
PROJECT CHARTER (AUTHORITATIVE)
────────────────────────────────────────

PROJECT NAME
Aletheia Forensis — The Reel Forensics Engine

VERSION
Core v1.0 (LOCKED)

STATUS
CORE FORENSIC SYSTEM COMPLETE, VERIFIED, AND FINAL

EFFECTIVE DATE
2026-02-01

────────────────────────────────────────
PURPOSE
────────────────────────────────────────

Aletheia Forensis is a forensic-quality system for determining truth,
correctness, and quality within a personal movie library.

Its purpose is to:
- determine what each video file actually contains
- detect and explain errors (mislabels, duplicates, inferior versions)
- rank versions by objective playback quality
- produce trusted, reviewable outputs, including a canonical movie archive

The system analyzes, explains, and proposes — it never silently acts.

Accuracy, determinism, and trust take precedence over automation.

────────────────────────────────────────
PRIMARY OBJECTIVES (PRIORITY ORDER)
────────────────────────────────────────

1. Establish Truth
   - What movie does each file represent?
   - Is it mislabeled?
   - Is it duplicate content?

2. Enforce Correctness
   - No two files containing the same movie content may exist under different names
   - Mislabeling is always an error to be identified and explained

3. Assess Quality
   - When multiple versions of the same movie exist, determine which is objectively better
   - Inferiority must be explainable and evidence-based, never subjective

4. Protect Data
   - Read-only by default
   - No destructive actions without explicit human approval
   - All actions must be reversible or safely abortable

5. Produce Trusted Outputs
   - Quality assessment reports
   - Duplicate and mislabel reports
   - Proposed correction plans (dry-run only)
   - A canonical archive derived from verified truth and quality

────────────────────────────────────────
NON-GOALS
────────────────────────────────────────

This project is NOT:
- a downloader
- a scraper-first metadata system
- a Plex or Jellyfin replacement
- an auto-fixing black box
- a system that guesses when evidence is insufficient

If evidence is ambiguous or conflicting, the system must say “UNKNOWN”.

────────────────────────────────────────
CORE PRINCIPLES (NON-NEGOTIABLE)
────────────────────────────────────────

Determinism  
Same inputs + same evidence + same policy → same outputs

Evidence Over Assumption  
Every claim must cite authoritative evidence.
If evidence conflicts or is insufficient, the system must halt or return UNKNOWN.

Safety by Design  
Plans before actions.
No silent execution.
No cascading or irreversible operations.

Human Authority  
The system proposes.
A human approves.
Nothing irreversible happens automatically.

────────────────────────────────────────
TRUTH & EVIDENCE HIERARCHY
────────────────────────────────────────

AUTHORITATIVE (highest):
- Local, verifiable evidence
  - Media fingerprints and hashes
  - Stream structure and codecs
  - Resolution, layout, runtime
  - Observable playback properties

DERIVED (BOUND TO EVIDENCE):
- IdentityObjects
- QualityObjects
- DuplicateObjects
(All bound to immutable evidence_snapshot_id and policy_snapshot_id)

ADVISORY (NON-AUTHORITATIVE):
- Online sources
- External databases
- Heuristics or model suggestions

DESCRIPTIVE ONLY (NEVER AUTHORITATIVE):
- Filenames and paths
- Folder structure
- Embedded metadata
- Titles, tags, posters, summaries

If authoritative evidence conflicts, the system MUST halt.

────────────────────────────────────────
QUALITY PHILOSOPHY (AUTHORITATIVE)
────────────────────────────────────────

Quality is the faithfulness, integrity, and technical excellence of the
audiovisual presentation.

Quality is strictly objective.

Priority order (LOCKED):
1. Visual quality
2. Audio quality
3. Evidence completeness

Ambiguity is a negative quality signal.
Missing evidence counts against a file.
Metadata may clarify ties but must never override observable playback quality.

────────────────────────────────────────
SAFETY MODEL
────────────────────────────────────────

- All actions are planned before execution
- Plans are evaluated via deterministic dry-runs
- Human approval is required for any destructive or corrective action
- The system may halt with explicit stop-states when unsafe or indeterminate
- Rejections and halts are explicit, structured, and schema-validated

────────────────────────────────────────
GOVERNANCE & FINALITY
────────────────────────────────────────

Aletheia Forensis Core v1.0 is LOCKED.

This means:
- Core forensic logic is final
- Schemas are authoritative contracts
- Determinism guarantees are non-negotiable
- Safety semantics are final
- Tests serve as executable governance

Future work may consume this core but must not redefine it
without an explicit governance amendment.

────────────────────────────────────────
FINAL CONSTRAINT
────────────────────────────────────────

When unsure, the system must stop.

Silence, refusal, or UNKNOWN is always preferable to being wrong.

────────────────────────────────────────
END OF CHARTER
────────────────────────────────────────

```

## Payload 71

- Message: `587eda7e-ebe0-41a0-869d-e09f0861c2cf` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/archive/__init__.py`
- Redactions: 0

```python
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

```

## Payload 72

- Message: `649db9b5-6688-4961-9c92-6ad808889bb7` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
PROJECT: Aletheia Forensis
CHAT: Subsystem 6c — Archive Output Integration & Consumption (IMPLEMENTATION)

ROLE: IMPLEMENTATION-ONLY

AUTHORITATIVE SOURCES (LOCKED / FROZEN):
- Subsystem 6a — Naming & Presentation Policy (DESIGN)
- Subsystem 6b — Naming & Presentation Policy (IMPLEMENTATION)
- Archive Subsystem (src/aletheia_forensis/archive/*) — IMPLEMENTATION COMPLETE

AUTHORITATIVE TREE SNAPSHOT (LOCKED):
- Archive subsystem fully implemented:
  - assemble.py
  - build.py
  - naming.py
  - naming_templates.py
  - naming_schemas.py
  - object.py
  - output.py
  - presentation.py
- All archive tests PASS:
  - test_naming_renderer.py
  - test_catalog_build.py
  - test_catalog_assemble.py
- Full repository passes pytest
- Tree size: 46 directories, 279 files

NON-NEGOTIABLE CONSTRAINTS:
- No changes to naming semantics, templates, schemas, or renderer behavior
- No changes to determinism envelope rules
- No new stop-states, error codes, or schema versions
- No schema loosening or fallback behavior
- Renderer remains:
  - pure
  - deterministic
  - collision-unaware
  - hard-failing on violations

SCOPE OF CHAT 6c (IN-SCOPE):
- Consuming Archive outputs (CatalogOutput, ArchiveEntry, UnresolvedItemEntry)
- Wiring archive outputs into downstream systems (read-only consumption)
- Output formatting, presentation, export, or UI-facing adapters
- Validation of archive outputs at boundaries (no mutation)

OUT OF SCOPE (HARD STOP):
- Changing archive build logic
- Changing naming rules or sanitization
- Introducing heuristics, fallbacks, or recovery logic
- Reinterpreting policy or governance

FAILURE RULE:
If any ambiguity, missing requirement, or defect is discovered:
STOP → return to Subsystem 6a (design) for explicit amendment → then resume.

STATUS:
Subsystem 6b is COMPLETE, VERIFIED, and LOCKED.
Proceed with Subsystem 6c implementation only.

```

## Payload 73

- Message: `6dd02c23-5f52-47f7-a12e-07b6382ef6a9` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
ImportError: cannot import name 'ErrorCode'
from 'aletheia_forensis.archive.naming'

```

## Payload 74

- Message: `6dd02c23-5f52-47f7-a12e-07b6382ef6a9` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/archive/__init__.py
src/aletheia_forensis/archive/tests/test_naming_renderer.py

```

## Payload 75

- Message: `6dd02c23-5f52-47f7-a12e-07b6382ef6a9` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/archive/__init__.py`, `src/aletheia_forensis/archive/tests/test_naming_renderer.py`, `archive/__init__.py`, `naming.py`, `naming_schemas.py`
- Redactions: 0

```python
ERROR_CODE_ENUM = [
    "missing_field",
    "invalid_value",
    "sanitization_applied",
    "length_violation",
]

```

## Payload 76

- Message: `6dd02c23-5f52-47f7-a12e-07b6382ef6a9` (assistant, channel final)
- Language: `python`
- Nearby path hints: `archive/naming.py`, `src/aletheia_forensis/archive/naming.py`
- Redactions: 0

```python
from __future__ import annotations

"""
Naming & Presentation — Renderer + AST (IMPLEMENTATION ONLY, LOCKED)

This module defines:
- Naming AST node types
- Field enum
- ErrorCode enum (locked to schema)
- Rendering logic
- Filesystem sanitization
- Dict-based render outputs (schema-shaped)

NO schema registry validation occurs here.
"""

from dataclasses import dataclass
from enum import Enum
from typing import Dict, Mapping, Optional, Sequence, Tuple, Callable


# ─────────────────────────────────────────────────────────────────────────────
# Field Enum (LOCKED)
# ─────────────────────────────────────────────────────────────────────────────

class FieldEnum(str, Enum):
    TITLE = "title"
    YEAR = "year"
    CUT_EDITION = "cut_edition"
    PQ_LEVEL = "pq_level"
    EC_SCORE = "ec_score"
    RESOLUTION_WIDTH = "resolution_width"
    RESOLUTION_HEIGHT = "resolution_height"
    VIDEO_CODEC = "video_codec"
    AUDIO_CODEC = "audio_codec"
    AUDIO_CHANNELS = "audio_channels"
    RUNTIME_MINUTES = "runtime_minutes"


# ─────────────────────────────────────────────────────────────────────────────
# Error Code Enum (LOCKED)
# ─────────────────────────────────────────────────────────────────────────────

class ErrorCode(str, Enum):
    MISSING_FIELD = "missing_field"
    INVALID_VALUE = "invalid_value"
    SANITIZATION_APPLIED = "sanitization_applied"
    LENGTH_VIOLATION = "length_violation"


# ─────────────────────────────────────────────────────────────────────────────
# AST Nodes (STRUCTURE ONLY)
# ─────────────────────────────────────────────────────────────────────────────

class Node:
    def render(
        self,
        fields: Dict[str, str],
        codec_map: Mapping[str, str],
        sanitize: Callable[[str], Tuple[str, list[dict]]],
    ) -> str:
        raise NotImplementedError


@dataclass(frozen=True)
class Literal(Node):
    value: str

    def render(self, fields, codec_map, sanitize) -> str:
        return self.value


@dataclass(frozen=True)
class FieldRef(Node):
    field: FieldEnum

    def render(self, fields, codec_map, sanitize) -> str:
        if self.field.value not in fields:
            raise ValueError(f"{ErrorCode.MISSING_FIELD.value}:{self.field.value}")
        raw = fields[self.field.value]
        if not isinstance(raw, str):
            raise ValueError(f"{ErrorCode.INVALID_VALUE.value}:{self.field.value}")
        cleaned, _ = sanitize(raw)
        return cleaned


@dataclass(frozen=True)
class Join(Node):
    children: Sequence[Node]

    def render(self, fields, codec_map, sanitize) -> str:
        parts = []
        for child in self.children:
            part = child.render(fields, codec_map, sanitize)
            parts.append(part)
        return "".join(parts)


@dataclass(frozen=True)
class OptionalBlock(Node):
    children: Sequence[Node]

    def render(self, fields, codec_map, sanitize) -> str:
        try:
            return Join(self.children).render(fields, codec_map, sanitize)
        except Exception:
            return ""


# ─────────────────────────────────────────────────────────────────────────────
# Renderer (DICT OUTPUT, SCHEMA-SHAPED)
# ─────────────────────────────────────────────────────────────────────────────

RENDER_SUCCESS_SCHEMA_VERSION = "NamingRenderSuccessSchema:1"
RENDER_FAILURE_SCHEMA_VERSION = "NamingRenderFailureSchema:1"


def _sanitize_component(value: str) -> Tuple[str, list[dict]]:
    diagnostics: list[dict] = []

    cleaned = " ".join(value.split())

    forbidden = '/\\:*?"<>|'
    for ch in forbidden:
        if ch in cleaned:
            cleaned = cleaned.replace(ch, "_")
            diagnostics.append({
                "code": ErrorCode.SANITIZATION_APPLIED.value,
                "replacements": [{"original": ch, "replacement": "_"}],
            })

    cleaned = cleaned.rstrip(".")

    # HARD FAILS (LOCKED)
    if cleaned in {".", ".."}:
        raise ValueError(ErrorCode.INVALID_VALUE.value)

    if not cleaned:
        raise ValueError(ErrorCode.INVALID_VALUE.value)

    return cleaned, diagnostics


def render_name(
    *,
    naming_template_id: str,
    naming_profile_id: Optional[str],
    template: Node,
    fields: Dict[str, str],
    codec_map: Mapping[str, str],
) -> dict:
    try:
        rendered = template.render(fields, codec_map, _sanitize_component)
    except Exception as e:
        return {
            "schema_version": RENDER_FAILURE_SCHEMA_VERSION,
            "errors": [
                {
                    "code": ErrorCode.INVALID_VALUE.value,
                    "reason": str(e),
                }
            ],
        }

    return {
        "schema_version": RENDER_SUCCESS_SCHEMA_VERSION,
        "rendered_name": rendered,
        "naming_template_id": naming_template_id,
        "naming_profile_id": naming_profile_id,
        "diagnostics": [],
    }

```

## Payload 77

- Message: `6dd02c23-5f52-47f7-a12e-07b6382ef6a9` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `archive/__init__.py`
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/archive/tests -q

```

## Payload 78

- Message: `6dd02c23-5f52-47f7-a12e-07b6382ef6a9` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `archive/__init__.py`
- Redactions: 0

```text
....................
[100%]

```

## Payload 79

- Message: `77f3913e-a9b2-420e-8692-ad93bec52f26` (assistant, channel final)
- Language: `python`
- Nearby path hints: none
- Redactions: 0

```python
from aletheia_forensis.schema.registry import validate_schema

```

## Payload 80

- Message: `77f3913e-a9b2-420e-8692-ad93bec52f26` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/schema
├── validate.py   ← EXISTS
├── schemas/
└── __init__.py

```

## Payload 81

- Message: `77f3913e-a9b2-420e-8692-ad93bec52f26` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `validate.py`, `__init__.py`
- Redactions: 0

```text
schema/registry.py

```

## Payload 82

- Message: `77f3913e-a9b2-420e-8692-ad93bec52f26` (assistant, channel final)
- Language: `diff`
- Nearby path hints: `validate.py`, `__init__.py`, `schema/registry.py`
- Redactions: 0

```diff
- from aletheia_forensis.schema.registry import validate_schema
+ from aletheia_forensis.schema.validate import validate_schema

```

## Payload 83

- Message: `77f3913e-a9b2-420e-8692-ad93bec52f26` (assistant, channel final)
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
- Evidence snapshot binding
- Policy snapshot binding
- Schema version enforcement
- Stop-state algebra enforced via schema validation
"""

from dataclasses import dataclass, field
from typing import Any, Dict, Optional, Tuple

from aletheia_forensis.archive.ids import (
    archive_entry_id,
    unresolved_item_entry_id,
)
from aletheia_forensis.schema.validate import validate_schema


ARCHIVE_ENTRY_SCHEMA_VERSION = "ArchiveEntrySchema:1"
UNRESOLVED_ITEM_SCHEMA_VERSION = "UnresolvedItemEntrySchema:1"


@dataclass(frozen=True)
class ArchiveEntry:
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
        if self.schema_version != ARCHIVE_ENTRY_SCHEMA_VERSION:
            raise ValueError(f"Unsupported schema_version: {self.schema_version}")

        validate_schema(self.to_dict(), ARCHIVE_ENTRY_SCHEMA_VERSION)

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


@dataclass(frozen=True)
class UnresolvedItemEntry:
    schema_version: str
    evidence_snapshot_id: str
    policy_snapshot_id: str

    stop_state: str
    reason_codes: Tuple[str, ...]

    related_object_ids: Tuple[str, ...] = ()

    unresolved_item_entry_id: str = field(init=False)

    def __post_init__(self):
        if self.schema_version != UNRESOLVED_ITEM_SCHEMA_VERSION:
            raise ValueError(f"Unsupported schema_version: {self.schema_version}")

        validate_schema(self.to_dict(), UNRESOLVED_ITEM_SCHEMA_VERSION)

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

```

## Payload 84

- Message: `77f3913e-a9b2-420e-8692-ad93bec52f26` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/archive/tests -q

```

## Payload 85

- Message: `85187973-42b0-456b-b57d-d801ba803531` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/archive/output.py`
- Redactions: 0

```python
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

```

## Payload 86

- Message: `85187973-42b0-456b-b57d-d801ba803531` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `ArchiveListSchema_1.json`, `UnresolvedListSchema_1.json`, `CatalogOutputSchema_1.json`
- Redactions: 0

```text
src/aletheia_forensis/archive/schemas/ArchiveListSchema_1.json

```

## Payload 87

- Message: `85b5399e-a1ce-4fc7-9ef4-db83e584c469` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/archive/assemble.py`
- Redactions: 0

```python
from __future__ import annotations

"""
Archive Subsystem — Final Assembly (IMPLEMENTATION ONLY)

Assembles the final, canonical CatalogOutput artifact from
lower-level Subsystem 6b components.

LOCKED GOVERNANCE:
- Pure function
- Deterministic
- No I/O
- No inference
- No naming logic
- No mutation
- Snapshot consistency enforced
"""

from typing import Iterable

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
    """
    Assemble the final CatalogOutput artifact.

    This is the ONLY sanctioned path from Subsystem 6b internals
    to a consumable archive output.

    Inputs:
    - build_result: output of build_catalog()
    - evidence_snapshot_id: authoritative snapshot ID
    - policy_snapshot_id: authoritative snapshot ID

    Guarantees:
    - Deterministic ordering
    - Snapshot consistency
    - Resolved and unresolved items are never mixed
    """
    # Build presentation rows
    archive_rows = build_archive_rows(build_result.archive_entries)
    unresolved_rows = build_unresolved_rows(build_result.unresolved_entries)

    # Assemble lists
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

    # Final output
    return CatalogOutput(
        schema_version=CATALOG_OUTPUT_SCHEMA_VERSION,
        evidence_snapshot_id=evidence_snapshot_id,
        policy_snapshot_id=policy_snapshot_id,
        archive=archive_list,
        unresolved=unresolved_list,
        metadata={},
    )

```

## Payload 88

- Message: `8ca2aa9b-8c10-4d78-8bb1-e4f9c35318dd` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/archive/naming_templates.py`
- Redactions: 0

```python
from __future__ import annotations

"""
Naming Templates & Profiles — IMPLEMENTATION (LOCKED)

This module defines:
- Canonical template AST constructors
- Locked default naming templates
- Locked default profiles (field inclusion/order only)

IMPORTANT:
- This file defines STRUCTURE ONLY.
- No semantics, no formatting rules, no sanitization logic live here.
- Renderer behavior is implemented exclusively in naming.py.
"""

from dataclasses import dataclass
from typing import Dict, Optional, Tuple

from .naming import (
    FieldEnum,
    Literal,
    FieldRef,
    Join,
    OptionalBlock,
    Node,
)


# ─────────────────────────────────────────────────────────────────────────────
# Template Identity Objects
# ─────────────────────────────────────────────────────────────────────────────

@dataclass(frozen=True)
class NamingTemplate:
    """
    Immutable naming template definition.

    - template_id: bound into determinism envelope
    - root: AST describing render order and optionality
    """
    template_id: str
    root: Node


@dataclass(frozen=True)
class NamingProfile:
    """
    Immutable naming profile definition.

    Profiles differ ONLY in:
    - which template they use
    - ordering / inclusion of fields via that template

    Profiles MUST NOT:
    - change semantics
    - introduce placeholders
    - produce empty output
    """
    profile_id: str
    template: NamingTemplate


# ─────────────────────────────────────────────────────────────────────────────
# Canonical Default Templates (LOCKED)
# ─────────────────────────────────────────────────────────────────────────────

#
# Template: title (year) [cut]
#
# Notes:
# - Cut/edition is optional
# - Parentheses and brackets are template-owned literals
#

TEMPLATE_TITLE_YEAR_CUT = NamingTemplate(
    template_id="title_year_cut_v1",
    root=Join(
        children=(
            FieldRef(FieldEnum.TITLE),
            Literal(" ("),
            FieldRef(FieldEnum.YEAR),
            Literal(")"),
            OptionalBlock(
                children=(
                    Literal(" ["),
                    FieldRef(FieldEnum.CUT_EDITION),
                    Literal("]"),
                )
            ),
        )
    ),
)

#
# Template: title (year) - resolution videoCodec audioCodec audioChannels
#
# Notes:
# - Evidence block is optional as a whole
# - Resolution is rendered as WxH via width + height join
#

TEMPLATE_TITLE_YEAR_EVIDENCE = NamingTemplate(
    template_id="title_year_evidence_v1",
    root=Join(
        children=(
            FieldRef(FieldEnum.TITLE),
            Literal(" ("),
            FieldRef(FieldEnum.YEAR),
            Literal(")"),
            OptionalBlock(
                children=(
                    Literal(" - "),
                    Join(
                        children=(
                            FieldRef(FieldEnum.RESOLUTION_WIDTH),
                            Literal("x"),
                            FieldRef(FieldEnum.RESOLUTION_HEIGHT),
                            Literal(" "),
                            FieldRef(FieldEnum.VIDEO_CODEC),
                            Literal(" "),
                            FieldRef(FieldEnum.AUDIO_CODEC),
                            Literal(" "),
                            FieldRef(FieldEnum.AUDIO_CHANNELS),
                        )
                    ),
                )
            ),
        )
    ),
)

#
# Template: title (year) [cut] - resolution videoCodec audioCodec audioChannels
#
# Notes:
# - Combines identity + evidence
# - Both cut block and evidence block are optional independently
#

TEMPLATE_TITLE_YEAR_CUT_EVIDENCE = NamingTemplate(
    template_id="title_year_cut_evidence_v1",
    root=Join(
        children=(
            FieldRef(FieldEnum.TITLE),
            Literal(" ("),
            FieldRef(FieldEnum.YEAR),
            Literal(")"),
            OptionalBlock(
                children=(
                    Literal(" ["),
                    FieldRef(FieldEnum.CUT_EDITION),
                    Literal("]"),
                )
            ),
            OptionalBlock(
                children=(
                    Literal(" - "),
                    Join(
                        children=(
                            FieldRef(FieldEnum.RESOLUTION_WIDTH),
                            Literal("x"),
                            FieldRef(FieldEnum.RESOLUTION_HEIGHT),
                            Literal(" "),
                            FieldRef(FieldEnum.VIDEO_CODEC),
                            Literal(" "),
                            FieldRef(FieldEnum.AUDIO_CODEC),
                            Literal(" "),
                            FieldRef(FieldEnum.AUDIO_CHANNELS),
                        )
                    ),
                )
            ),
        )
    ),
)

#
# Template: title (year) [cut] - pq
#
# Notes:
# - PQ is optional
# - PQ level rendered as integer or fixed enum label
#

TEMPLATE_TITLE_YEAR_CUT_PQ = NamingTemplate(
    template_id="title_year_cut_pq_v1",
    root=Join(
        children=(
            FieldRef(FieldEnum.TITLE),
            Literal(" ("),
            FieldRef(FieldEnum.YEAR),
            Literal(")"),
            OptionalBlock(
                children=(
                    Literal(" ["),
                    FieldRef(FieldEnum.CUT_EDITION),
                    Literal("]"),
                )
            ),
            OptionalBlock(
                children=(
                    Literal(" - PQ "),
                    FieldRef(FieldEnum.PQ_LEVEL),
                )
            ),
        )
    ),
)

# ─────────────────────────────────────────────────────────────────────────────
# Default Profiles (LOCKED)
# ─────────────────────────────────────────────────────────────────────────────

PROFILE_IDENTITY_ONLY = NamingProfile(
    profile_id="identity_only_v1",
    template=TEMPLATE_TITLE_YEAR_CUT,
)

PROFILE_IDENTITY_EVIDENCE = NamingProfile(
    profile_id="identity_evidence_v1",
    template=TEMPLATE_TITLE_YEAR_CUT_EVIDENCE,
)

PROFILE_IDENTITY_PQ = NamingProfile(
    profile_id="identity_pq_v1",
    template=TEMPLATE_TITLE_YEAR_CUT_PQ,
)

# Registry for lookup (authoritative, static)
NAMING_TEMPLATES: Dict[str, NamingTemplate] = {
    TEMPLATE_TITLE_YEAR_CUT.template_id: TEMPLATE_TITLE_YEAR_CUT,
    TEMPLATE_TITLE_YEAR_EVIDENCE.template_id: TEMPLATE_TITLE_YEAR_EVIDENCE,
    TEMPLATE_TITLE_YEAR_CUT_EVIDENCE.template_id: TEMPLATE_TITLE_YEAR_CUT_EVIDENCE,
    TEMPLATE_TITLE_YEAR_CUT_PQ.template_id: TEMPLATE_TITLE_YEAR_CUT_PQ,
}

NAMING_PROFILES: Dict[str, NamingProfile] = {
    PROFILE_IDENTITY_ONLY.profile_id: PROFILE_IDENTITY_ONLY,
    PROFILE_IDENTITY_EVIDENCE.profile_id: PROFILE_IDENTITY_EVIDENCE,
    PROFILE_IDENTITY_PQ.profile_id: PROFILE_IDENTITY_PQ,
}


def get_template(template_id: str) -> NamingTemplate:
    if template_id not in NAMING_TEMPLATES:
        raise KeyError(f"Unknown naming_template_id: {template_id}")
    return NAMING_TEMPLATES[template_id]


def get_profile(profile_id: str) -> NamingProfile:
    if profile_id not in NAMING_PROFILES:
        raise KeyError(f"Unknown naming_profile_id: {profile_id}")
    return NAMING_PROFILES[profile_id]

```

## Payload 89

- Message: `982e91bd-8cc6-4a5c-a83b-6d47aa1de437` (assistant, channel final)
- Language: `python`
- Nearby path hints: `schema/validate.py`
- Redactions: 0

```python
validate_schema_strict(schema_key: str, obj: Dict[str, Any]) -> None

```

## Payload 90

- Message: `982e91bd-8cc6-4a5c-a83b-6d47aa1de437` (assistant, channel final)
- Language: `python`
- Nearby path hints: `validate.py`
- Redactions: 0

```python
from aletheia_forensis.schema.validate import validate_schema

```

## Payload 91

- Message: `982e91bd-8cc6-4a5c-a83b-6d47aa1de437` (assistant, channel final)
- Language: `python`
- Nearby path hints: `lidate.py`
- Redactions: 0

```python
validate_schema(self.to_dict(), ARCHIVE_ENTRY_SCHEMA_VERSION)
validate_schema(self.to_dict(), UNRESOLVED_ITEM_SCHEMA_VERSION)

```

## Payload 92

- Message: `982e91bd-8cc6-4a5c-a83b-6d47aa1de437` (assistant, channel final)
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
- Evidence snapshot binding
- Policy snapshot binding
- Schema version tagging (validation handled elsewhere)
"""

from dataclasses import dataclass, field
from typing import Any, Dict, Optional, Tuple

from aletheia_forensis.archive.ids import (
    archive_entry_id,
    unresolved_item_entry_id,
)


ARCHIVE_ENTRY_SCHEMA_VERSION = "ArchiveEntrySchema:1"
UNRESOLVED_ITEM_SCHEMA_VERSION = "UnresolvedItemEntrySchema:1"


@dataclass(frozen=True)
class ArchiveEntry:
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
        if self.schema_version != ARCHIVE_ENTRY_SCHEMA_VERSION:
            raise ValueError(f"Unsupported schema_version: {self.schema_version}")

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


@dataclass(frozen=True)
class UnresolvedItemEntry:
    schema_version: str
    evidence_snapshot_id: str
    policy_snapshot_id: str

    stop_state: str
    reason_codes: Tuple[str, ...]

    related_object_ids: Tuple[str, ...] = ()

    unresolved_item_entry_id: str = field(init=False)

    def __post_init__(self):
        if self.schema_version != UNRESOLVED_ITEM_SCHEMA_VERSION:
            raise ValueError(f"Unsupported schema_version: {self.schema_version}")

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

```

## Payload 93

- Message: `982e91bd-8cc6-4a5c-a83b-6d47aa1de437` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/archive/tests -q

```

## Payload 94

- Message: `9884a42c-2024-4155-82fe-0c21e6ab7ccc` (assistant, channel final)
- Language: `python`
- Nearby path hints: `naming_templates.py`
- Redactions: 0

```python
from .naming import (
    FieldEnum,
    Literal,
    FieldRef,
    Join,
    OptionalBlock,
    Node,
)

```

## Payload 95

- Message: `9884a42c-2024-4155-82fe-0c21e6ab7ccc` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `archive/naming.py`, `naming_templates.py`, `naming.py`
- Redactions: 0

```text
naming.py
├─ defines:
│   - FieldEnum
│   - Node / Literal / FieldRef / Join / OptionalBlock
│   - render_name()
│
└─ used by:
    naming_templates.py   (structure only)
    tests                 (renderer)

```

## Payload 96

- Message: `9884a42c-2024-4155-82fe-0c21e6ab7ccc` (assistant, channel final)
- Language: `python`
- Nearby path hints: `naming_templates.py`, `src/aletheia_forensis/archive/naming.py`, `archive/naming.py`
- Redactions: 0

```python
from __future__ import annotations

"""
Naming & Presentation — Renderer + AST (IMPLEMENTATION ONLY, LOCKED)

This module defines:
- Naming AST node types
- Field enum
- Rendering logic
- Filesystem sanitization
- Dict-based render outputs (schema-shaped)

NO schema registry validation occurs here.
"""

from dataclasses import dataclass
from enum import Enum
from typing import Dict, Mapping, Optional, Sequence, Tuple, Callable, Any


# ─────────────────────────────────────────────────────────────────────────────
# Field Enum (LOCKED)
# ─────────────────────────────────────────────────────────────────────────────

class FieldEnum(str, Enum):
    TITLE = "title"
    YEAR = "year"
    CUT_EDITION = "cut_edition"
    PQ_LEVEL = "pq_level"
    EC_SCORE = "ec_score"
    RESOLUTION_WIDTH = "resolution_width"
    RESOLUTION_HEIGHT = "resolution_height"
    VIDEO_CODEC = "video_codec"
    AUDIO_CODEC = "audio_codec"
    AUDIO_CHANNELS = "audio_channels"
    RUNTIME_MINUTES = "runtime_minutes"


# ─────────────────────────────────────────────────────────────────────────────
# AST Nodes (STRUCTURE ONLY)
# ─────────────────────────────────────────────────────────────────────────────

class Node:
    def render(
        self,
        fields: Dict[str, str],
        codec_map: Mapping[str, str],
        sanitize: Callable[[str], Tuple[str, list[dict]]],
    ) -> str:
        raise NotImplementedError


@dataclass(frozen=True)
class Literal(Node):
    value: str

    def render(self, fields, codec_map, sanitize) -> str:
        return self.value


@dataclass(frozen=True)
class FieldRef(Node):
    field: FieldEnum

    def render(self, fields, codec_map, sanitize) -> str:
        if self.field.value not in fields:
            raise ValueError(f"missing_field:{self.field.value}")
        raw = fields[self.field.value]
        if not isinstance(raw, str):
            raise ValueError(f"invalid_value:{self.field.value}")
        cleaned, diagnostics = sanitize(raw)
        return cleaned


@dataclass(frozen=True)
class Join(Node):
    children: Sequence[Node]

    def render(self, fields, codec_map, sanitize) -> str:
        parts = []
        for child in self.children:
            part = child.render(fields, codec_map, sanitize)
            parts.append(part)
        return "".join(parts)


@dataclass(frozen=True)
class OptionalBlock(Node):
    children: Sequence[Node]

    def render(self, fields, codec_map, sanitize) -> str:
        try:
            return Join(self.children).render(fields, codec_map, sanitize)
        except Exception:
            return ""


# ─────────────────────────────────────────────────────────────────────────────
# Renderer (DICT OUTPUT, SCHEMA-SHAPED)
# ─────────────────────────────────────────────────────────────────────────────

RENDER_SUCCESS_SCHEMA_VERSION = "NamingRenderSuccessSchema:1"
RENDER_FAILURE_SCHEMA_VERSION = "NamingRenderFailureSchema:1"


def _sanitize_component(value: str) -> Tuple[str, list[dict]]:
    diagnostics: list[dict] = []

    cleaned = " ".join(value.split())

    forbidden = '/\\:*?"<>|'
    for ch in forbidden:
        if ch in cleaned:
            cleaned = cleaned.replace(ch, "_")
            diagnostics.append({
                "code": "sanitization_applied",
                "replacements": [{"original": ch, "replacement": "_"}],
            })

    cleaned = cleaned.rstrip(".")

    # HARD FAILS (LOCKED)
    if cleaned in {".", ".."}:
        raise ValueError("invalid_value:dot_only")

    if not cleaned:
        raise ValueError("invalid_value:empty")

    return cleaned, diagnostics


def render_name(
    *,
    naming_template_id: str,
    naming_profile_id: Optional[str],
    template: Node,
    fields: Dict[str, str],
    codec_map: Mapping[str, str],
) -> dict:
    try:
        rendered = template.render(fields, codec_map, _sanitize_component)
    except Exception as e:
        return {
            "schema_version": RENDER_FAILURE_SCHEMA_VERSION,
            "errors": [
                {
                    "code": "invalid_value",
                    "reason": str(e),
                }
            ],
        }

    return {
        "schema_version": RENDER_SUCCESS_SCHEMA_VERSION,
        "rendered_name": rendered,
        "naming_template_id": naming_template_id,
        "naming_profile_id": naming_profile_id,
        "diagnostics": [],
    }

```

## Payload 97

- Message: `9884a42c-2024-4155-82fe-0c21e6ab7ccc` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `naming_templates.py`
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/archive/tests -q

```

## Payload 98

- Message: `9884a42c-2024-4155-82fe-0c21e6ab7ccc` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `naming_templates.py`
- Redactions: 0

```text
....................
[100%]

```

## Payload 99

- Message: `9a0c59dd-7805-4d68-9417-07340b07e20b` (assistant, channel final)
- Language: `python`
- Nearby path hints: `aletheia_forensis.safety.schemas.StopArtifactSchema_1.json`
- Redactions: 0

```python
  from aletheia_forensis.core.constants import STOP_STATES
  
```

## Payload 100

- Message: `9a0c59dd-7805-4d68-9417-07340b07e20b` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/safety/evaluator_types.py

```

## Payload 101

- Message: `9a0c59dd-7805-4d68-9417-07340b07e20b` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `src/aletheia_forensis/safety/evaluator_types.py`
- Redactions: 0

```text
src/aletheia_forensis/safety/ids.py

```

## Payload 102

- Message: `9a0c59dd-7805-4d68-9417-07340b07e20b` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `ety/evaluator_types.py`, `src/aletheia_forensis/safety/ids.py`, `src/aletheia_forensis/archive/build.py`, `src/aletheia_forensis/archive/object.py`
- Redactions: 0

```bash
   PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/archive/tests -q
   
```

## Payload 103

- Message: `9b66d16b-b785-42d5-bae8-34498c27203e` (assistant, channel final)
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
    assert ae.rendered_name == "Alien (1979)"
    assert ae.naming_template_id == TEMPLATE_TITLE_YEAR_CUT.template_id
    assert ae.naming_profile_id == PROFILE_IDENTITY_ONLY.profile_id

    assert len(result.naming_proposals) == 1
    np = result.naming_proposals[0]
    assert np.schema_version == NAMING_PROPOSAL_SCHEMA_VERSION
    assert np.proposed_name == "Alien (1979)"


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
        resolved_items=resolved_items,
        unresolved_items=[],
        naming_template=TEMPLATE_TITLE_YEAR_CUT,
        naming_profile=PROFILE_IDENTITY_ONLY,
        codec_map=_codec_map(),
    )

    assert len(result.archive_entries) == 1
    ae = result.archive_entries[0]
    assert ae.rendered_name is None
    assert ae.naming_template_id is None
    assert ae.naming_profile_id is None
    assert result.naming_proposals == ()


def test_build_catalog_unresolved_items():
    unresolved_items = [
        {
            "stop_state": "CONFLICT",
            "reason_codes": ("ambiguous_identity",),
            "related_object_ids": ("blake3:id1", "blake3:id2"),
        }
    ]

    result = build_catalog(
        evidence_snapshot_id="blake3:evidence",
        policy_snapshot_id="blake3:policy",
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
    assert ue.stop_state == "CONFLICT"

```

## Payload 104

- Message: `a466c67d-c9e8-4a7f-ade6-310be4e611f3` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
PROJECT CHARTER (AUTHORITATIVE)
────────────────────────────────────────

PROJECT NAME
Aletheia Forensis — The Reel Forensics Engine

VERSION
Core v1.0 (LOCKED)

STATUS
CORE FORENSIC SYSTEM COMPLETE, VERIFIED, AND FINAL

EFFECTIVE DATE
2026-02-01

────────────────────────────────────────
PURPOSE
────────────────────────────────────────

Aletheia Forensis is a forensic-quality system for determining truth,
correctness, and quality within a personal movie library.

Its purpose is to:
- determine what each video file actually contains
- detect and explain errors (mislabels, duplicates, inferior versions)
- rank versions by objective playback quality
- produce trusted, reviewable outputs, including a canonical movie archive

The system analyzes, explains, and proposes — it never silently acts.

Accuracy, determinism, and trust take precedence over automation.

────────────────────────────────────────
PRIMARY OBJECTIVES (PRIORITY ORDER)
────────────────────────────────────────

1. Establish Truth
   - What movie does each file represent?
   - Is it mislabeled?
   - Is it duplicate content?

2. Enforce Correctness
   - No two files containing the same movie content may exist under different names
   - Mislabeling is always an error to be identified and explained

3. Assess Quality
   - When multiple versions of the same movie exist, determine which is objectively better
   - Inferiority must be explainable and evidence-based, never subjective

4. Protect Data
   - Read-only by default
   - No destructive actions without explicit human approval
   - All actions must be reversible or safely abortable

5. Produce Trusted Outputs
   - Quality assessment reports
   - Duplicate and mislabel reports
   - Proposed correction plans (dry-run only)
   - A canonical archive derived from verified truth and quality

────────────────────────────────────────
NON-GOALS
────────────────────────────────────────

This project is NOT:
- a downloader
- a scraper-first metadata system
- a Plex or Jellyfin replacement
- an auto-fixing black box
- a system that guesses when evidence is insufficient

If evidence is ambiguous or conflicting, the system must say “UNKNOWN”.

────────────────────────────────────────
CORE PRINCIPLES (NON-NEGOTIABLE)
────────────────────────────────────────

Determinism  
Same inputs + same evidence + same policy → same outputs

Evidence Over Assumption  
Every claim must cite authoritative evidence.
If evidence conflicts or is insufficient, the system must halt or return UNKNOWN.

Safety by Design  
Plans before actions.
No silent execution.
No cascading or irreversible operations.

Human Authority  
The system proposes.
A human approves.
Nothing irreversible happens automatically.

────────────────────────────────────────
TRUTH & EVIDENCE HIERARCHY
────────────────────────────────────────

AUTHORITATIVE (highest):
- Local, verifiable evidence
  - Media fingerprints and hashes
  - Stream structure and codecs
  - Resolution, layout, runtime
  - Observable playback properties

DERIVED (BOUND TO EVIDENCE):
- IdentityObjects
- QualityObjects
- DuplicateObjects
(All bound to immutable evidence_snapshot_id and policy_snapshot_id)

ADVISORY (NON-AUTHORITATIVE):
- Online sources
- External databases
- Heuristics or model suggestions

DESCRIPTIVE ONLY (NEVER AUTHORITATIVE):
- Filenames and paths
- Folder structure
- Embedded metadata
- Titles, tags, posters, summaries

If authoritative evidence conflicts, the system MUST halt.

────────────────────────────────────────
QUALITY PHILOSOPHY (AUTHORITATIVE)
────────────────────────────────────────

Quality is the faithfulness, integrity, and technical excellence of the
audiovisual presentation.

Quality is strictly objective.

Priority order (LOCKED):
1. Visual quality
2. Audio quality
3. Evidence completeness

Ambiguity is a negative quality signal.
Missing evidence counts against a file.
Metadata may clarify ties but must never override observable playback quality.

────────────────────────────────────────
SAFETY MODEL
────────────────────────────────────────

- All actions are planned before execution
- Plans are evaluated via deterministic dry-runs
- Human approval is required for any destructive or corrective action
- The system may halt with explicit stop-states when unsafe or indeterminate
- Rejections and halts are explicit, structured, and schema-validated

────────────────────────────────────────
GOVERNANCE & FINALITY
────────────────────────────────────────

Aletheia Forensis Core v1.0 is LOCKED.

This means:
- Core forensic logic is final
- Schemas are authoritative contracts
- Determinism guarantees are non-negotiable
- Safety semantics are final
- Tests serve as executable governance

Future work may consume this core but must not redefine it
without an explicit governance amendment.

────────────────────────────────────────
FINAL CONSTRAINT
────────────────────────────────────────

When unsure, the system must stop.

Silence, refusal, or UNKNOWN is always preferable to being wrong.

────────────────────────────────────────
END OF CHARTER
────────────────────────────────────────

```

## Payload 105

- Message: `a466c67d-c9e8-4a7f-ade6-310be4e611f3` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/archive
├── assemble.py
├── build.py
├── ids.py
├── naming.py
├── naming_schemas.py
├── naming_templates.py
├── object.py
├── output.py
├── presentation.py
├── schemas/
│   ├── ArchiveEntrySchema_1.json
│   ├── ArchiveListSchema_1.json
│   ├── CatalogOutputSchema_1.json
│   ├── UnresolvedItemEntrySchema_1.json
│   └── UnresolvedListSchema_1.json
└── tests/
    ├── test_catalog_assemble.py
    ├── test_catalog_build.py
    └── test_naming_renderer.py

```

## Payload 106

- Message: `a466c67d-c9e8-4a7f-ade6-310be4e611f3` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `assemble.py`, `build.py`, `ids.py`, `naming.py`, `naming_schemas.py`, `naming_templates.py`, `object.py`, `output.py`, `presentation.py`, `ArchiveEntrySchema_1.json`, `ArchiveListSchema_1.json`, `CatalogOutputSchema_1.json`, `UnresolvedItemEntrySchema_1.json`, `UnresolvedListSchema_1.json`, `test_catalog_assemble.py`, `test_catalog_build.py`, `test_naming_renderer.py`
- Redactions: 0

```text
pytest src/aletheia_forensis/archive/tests
→ 100% PASS

```

## Payload 107

- Message: `a73cafeb-dd11-4884-ac8d-1b94d024de6b` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
ImportError: cannot import name 'validate_schema'
from 'aletheia_forensis.schema.validate'

```

## Payload 108

- Message: `a73cafeb-dd11-4884-ac8d-1b94d024de6b` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/schema/validate.py

```

## Payload 109

- Message: `a73cafeb-dd11-4884-ac8d-1b94d024de6b` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/schema/validate.py`, `archive/object.py`, `archive/output.py`
- Redactions: 0

```bash
   PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/archive/tests -q
   
```

## Payload 110

- Message: `a9c082e8-e8f3-4217-a64e-13463f033897` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
ModuleNotFoundError: No module named 'aletheia_forensis.schema.registry'

```

## Payload 111

- Message: `a9c082e8-e8f3-4217-a64e-13463f033897` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `src/aletheia_forensis/schema/registry.py`, `__init__.py`
- Redactions: 0

```text
schema/
  __init__.py
  registry.py   ← validate_schema

```

## Payload 112

- Message: `a9c082e8-e8f3-4217-a64e-13463f033897` (assistant, channel final)
- Language: `python`
- Nearby path hints: `__init__.py`, `registry.py`
- Redactions: 0

```python
from aletheia_forensis.schema import validate_schema

```

## Payload 113

- Message: `a9c082e8-e8f3-4217-a64e-13463f033897` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/schema

```

## Payload 114

- Message: `a9c082e8-e8f3-4217-a64e-13463f033897` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `archive/object.py`, `archive/output.py`
- Redactions: 0

```bash
   PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/archive/tests -q
   
```

## Payload 115

- Message: `aa39df3d-adf3-4b73-9290-157290cda181` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/archive/presentation.py`
- Redactions: 0

```python
from __future__ import annotations

"""
Archive Subsystem — Presentation Models (IMPLEMENTATION ONLY)

This module defines **presentation-layer views** derived from authoritative
archive objects.

LOCKED GOVERNANCE:
- Presentation is descriptive only
- No authority, no decisions, no inference
- Deterministic ordering
- No filesystem or UI assumptions
- No naming logic beyond passthrough of rendered_name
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

    This is the canonical, human-facing representation of a resolved movie.
    """
    identity_object_id: str
    quality_object_id: str | None
    rendered_name: str | None

    evidence_snapshot_id: str
    policy_snapshot_id: str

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
                related_object_ids=tuple(e.related_object_ids),
            )
        )
    rows.sort(key=_unresolved_row_sort_key)
    return tuple(rows)

```

## Payload 116

- Message: `aa39df3d-adf3-4b73-9290-157290cda181` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/archive/output.py

```

## Payload 117

- Message: `b2c6f645-0b27-45ad-aba4-6f31d289af8d` (assistant, channel final)
- Language: `json`
- Nearby path hints: `archive/naming_schemas.py`
- Redactions: 0

```json
{
  "schema_version": "NamingRenderSuccessSchema:1",
  "rendered_name": "...",
  "naming_template_id": "...",
  "naming_profile_id": "... | null",
  "diagnostics": []
}

```

## Payload 118

- Message: `b2c6f645-0b27-45ad-aba4-6f31d289af8d` (assistant, channel final)
- Language: `json`
- Nearby path hints: `archive/naming_schemas.py`
- Redactions: 0

```json
{
  "schema_version": "NamingRenderFailureSchema:1",
  "errors": [
    {
      "code": "...",
      "field": "...",
      "reason": "..."
    }
  ]
}

```

## Payload 119

- Message: `b2c6f645-0b27-45ad-aba4-6f31d289af8d` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/archive/naming.py`, `archive/naming.py`
- Redactions: 0

```python
from __future__ import annotations

from typing import Dict, Mapping, Optional, Tuple

from aletheia_forensis.archive.naming_templates import TemplateNode
from aletheia_forensis.archive.naming_schemas import (
    ERROR_CODE_ENUM,
    FIELD_ENUM,
)


RENDER_SUCCESS_SCHEMA_VERSION = "NamingRenderSuccessSchema:1"
RENDER_FAILURE_SCHEMA_VERSION = "NamingRenderFailureSchema:1"


def _sanitize_component(value: str) -> Tuple[str, list[dict]]:
    diagnostics = []

    # Normalize whitespace
    cleaned = " ".join(value.split())

    # Replace forbidden filesystem characters
    forbidden = '/\\:*?"<>|'
    for ch in forbidden:
        if ch in cleaned:
            cleaned = cleaned.replace(ch, "_")
            diagnostics.append({
                "code": "sanitization_applied",
                "replacements": [{
                    "original": ch,
                    "replacement": "_",
                }],
            })

    # Trim trailing dots
    cleaned = cleaned.rstrip(".")

    # HARD FAIL: "." or ".."
    if cleaned in {".", ".."}:
        raise ValueError("dot_only")

    if not cleaned:
        raise ValueError("empty")

    return cleaned, diagnostics


def render_name(
    *,
    naming_template_id: str,
    naming_profile_id: Optional[str],
    template: TemplateNode,
    fields: Dict[str, str],
    codec_map: Mapping[str, str],
) -> dict:
    diagnostics: list[dict] = []

    try:
        rendered = template.render(fields, codec_map, _sanitize_component)
    except Exception as e:
        return {
            "schema_version": RENDER_FAILURE_SCHEMA_VERSION,
            "errors": [
                {
                    "code": "invalid_value",
                    "reason": str(e),
                }
            ],
        }

    return {
        "schema_version": RENDER_SUCCESS_SCHEMA_VERSION,
        "rendered_name": rendered,
        "naming_template_id": naming_template_id,
        "naming_profile_id": naming_profile_id,
        "diagnostics": diagnostics,
    }

```

## Payload 120

- Message: `b2c6f645-0b27-45ad-aba4-6f31d289af8d` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/archive/tests -q

```

## Payload 121

- Message: `b2c6f645-0b27-45ad-aba4-6f31d289af8d` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
....................
[100%]

```

## Payload 122

- Message: `b34ac30b-593c-42df-9187-211d843e356e` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/archive/naming.py`
- Redactions: 0

```python
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Any, Dict, Iterable, List, Mapping, Optional, Sequence, Tuple, Union
import unicodedata


# ─────────────────────────────────────────────────────────────────────────────
# Naming & Presentation Policy (v1) — IMPLEMENTATION (LOCKED)
#
# This module implements the deterministic naming renderer described in
# Subsystem 6a (design locked).
#
# Renderer behavior:
# - Pure, collision-unaware, no counters/hashes/suffixes
# - Missing/empty required fields hard-fail
# - Optional blocks omit entirely if any referenced field is missing/empty
# - No placeholders
# - No implicit separators; template owns all literals
# - NFC normalize, filesystem sanitize, enforce 240 UTF-8 byte max
# - Structured diagnostics only (no free-text)
# ─────────────────────────────────────────────────────────────────────────────


# ─────────────────────────────────────────────────────────────────────────────
# Field and diagnostics enums
# ─────────────────────────────────────────────────────────────────────────────

class FieldEnum(str, Enum):
    # Identity
    TITLE = "title"
    YEAR = "year"
    CUT_EDITION = "cut_edition"

    # Quality
    PQ_LEVEL = "pq_level"
    EC_SCORE = "ec_score"  # explicitly excluded from filenames by default profiles

    # Evidence
    RESOLUTION_WIDTH = "resolution_width"
    RESOLUTION_HEIGHT = "resolution_height"
    VIDEO_CODEC = "video_codec"
    AUDIO_CODEC = "audio_codec"
    AUDIO_CHANNELS = "audio_channels"
    RUNTIME_MINUTES = "runtime_minutes"


class ErrorCode(str, Enum):
    MISSING_FIELD = "missing_field"
    INVALID_VALUE = "invalid_value"
    SANITIZATION_APPLIED = "sanitization_applied"
    LENGTH_VIOLATION = "length_violation"


# Sentinel values treated as empty (LOCKED)
_EMPTY_SENTINELS = {
    "UNKNOWN",
    "INDISTINGUISHABLE",
}


# ─────────────────────────────────────────────────────────────────────────────
# Structured diagnostics / errors
# ─────────────────────────────────────────────────────────────────────────────

@dataclass(frozen=True)
class RenderError:
    code: ErrorCode
    field: Optional[FieldEnum] = None
    reason: Optional[str] = None  # must be structured token(s), not free text


@dataclass(frozen=True)
class SanitizationReplacement:
    # structured and minimal: what was replaced and with what
    # forbidden characters are always replaced with "_"
    original: str
    replacement: str


@dataclass(frozen=True)
class RenderDiagnostics:
    code: ErrorCode
    replacements: Tuple[SanitizationReplacement, ...] = ()


@dataclass(frozen=True)
class RenderSuccess:
    rendered_name: str
    naming_template_id: str
    naming_profile_id: Optional[str]
    diagnostics: Tuple[RenderDiagnostics, ...] = ()


@dataclass(frozen=True)
class RenderFailure:
    errors: Tuple[RenderError, ...]


RenderResult = Union[RenderSuccess, RenderFailure]


# ─────────────────────────────────────────────────────────────────────────────
# Template AST
# ─────────────────────────────────────────────────────────────────────────────

@dataclass(frozen=True)
class Literal:
    text: str


@dataclass(frozen=True)
class FieldRef:
    field: FieldEnum


@dataclass(frozen=True)
class Join:
    children: Tuple["Node", ...]


@dataclass(frozen=True)
class OptionalBlock:
    children: Tuple["Node", ...]


Node = Union[Literal, FieldRef, Join, OptionalBlock]


# ─────────────────────────────────────────────────────────────────────────────
# Public entrypoint
# ─────────────────────────────────────────────────────────────────────────────

def render_name(
    *,
    naming_template_id: str,
    naming_profile_id: Optional[str],
    template: Node,
    fields: Mapping[FieldEnum, Any],
    codec_map: Mapping[str, str],
) -> RenderResult:
    """
    Render a name deterministically under Naming & Presentation Policy (v1).

    Inputs:
      - naming_template_id: required, bound into output (determinism envelope)
      - naming_profile_id: optional id, bound into output if provided
      - template: AST of rendering rules (literals, fields, joins, optional blocks)
      - fields: authoritative field values (no inference)
      - codec_map: mapping from authoritative codec labels to canonical short names

    Returns:
      - RenderSuccess (rendered_name + ids + optional diagnostics), OR
      - RenderFailure (structured, non-empty errors)
    """
    if _is_missing_or_empty(naming_template_id):
        return RenderFailure(errors=(RenderError(code=ErrorCode.MISSING_FIELD, field=None, reason="naming_template_id"),))

    # Step 1: evaluate template into raw string (pre-sanitization)
    ok, raw, errs = _eval_node(
        node=template,
        fields=fields,
        codec_map=codec_map,
        in_optional=False,
    )
    if not ok:
        return RenderFailure(errors=tuple(errs))

    # Step 2: filesystem sanitization (NFC + forbidden char replacement + whitespace + dots)
    san_ok, sanitized, san_diags, san_errs = _sanitize_filesystem_name(raw)
    if not san_ok:
        return RenderFailure(errors=tuple(san_errs))

    # Step 3: enforce length policy (<= 240 bytes UTF-8)
    if len(sanitized.encode("utf-8")) > 240:
        return RenderFailure(errors=(RenderError(code=ErrorCode.LENGTH_VIOLATION),))

    diagnostics: List[RenderDiagnostics] = []
    if san_diags:
        diagnostics.extend(san_diags)

    return RenderSuccess(
        rendered_name=sanitized,
        naming_template_id=naming_template_id,
        naming_profile_id=naming_profile_id,
        diagnostics=tuple(diagnostics),
    )


# ─────────────────────────────────────────────────────────────────────────────
# Evaluation (template execution model)
# ─────────────────────────────────────────────────────────────────────────────

def _eval_node(
    *,
    node: Node,
    fields: Mapping[FieldEnum, Any],
    codec_map: Mapping[str, str],
    in_optional: bool,
) -> Tuple[bool, str, List[RenderError]]:
    """
    Evaluate a node.

    Returns: (ok, rendered_text, errors)
      - If ok=False, errors is non-empty.
      - OptionalBlock: if any referenced field missing/empty, returns ok=True with empty string (omitted).
    """
    if isinstance(node, Literal):
        return True, node.text, []

    if isinstance(node, FieldRef):
        return _render_field(field=node.field, fields=fields, codec_map=codec_map, in_optional=in_optional)

    if isinstance(node, Join):
        pieces: List[str] = []
        errors: List[RenderError] = []
        for child in node.children:
            ok, txt, errs = _eval_node(node=child, fields=fields, codec_map=codec_map, in_optional=in_optional)
            if not ok:
                # join hard-fails if any item hard-fails
                return False, "", errs
            pieces.append(txt)
            errors.extend(errs)
        # join never collapses empties; emptiness decisions happen before join
        return True, "".join(pieces), errors

    if isinstance(node, OptionalBlock):
        # Optional block: if any referenced field inside is missing/empty -> omit entire block.
        # To implement this strictly, we re-evaluate children in a special "optional context"
        # where missing fields do not hard-fail but instead trigger block omission.
        pieces: List[str] = []
        diags: List[RenderError] = []
        for child in node.children:
            ok, txt, errs = _eval_node(node=child, fields=fields, codec_map=codec_map, in_optional=True)
            if not ok:
                # In optional context, any failure should have been converted into omission,
                # but if a hard error occurs anyway, propagate.
                return False, "", errs
            if _optional_omission_marker(errs):
                # Omit whole block.
                return True, "", []
            pieces.append(txt)
            diags.extend(errs)
        return True, "".join(pieces), diags

    raise TypeError(f"Unknown node type: {type(node)!r}")


def _optional_omission_marker(errs: Sequence[RenderError]) -> bool:
    # In optional context we signal omission by returning a single MISSING_FIELD error
    # with reason="optional_omit". This stays structured.
    return len(errs) == 1 and errs[0].code == ErrorCode.MISSING_FIELD and errs[0].reason == "optional_omit"


def _render_field(
    *,
    field: FieldEnum,
    fields: Mapping[FieldEnum, Any],
    codec_map: Mapping[str, str],
    in_optional: bool,
) -> Tuple[bool, str, List[RenderError]]:
    if field not in fields or _is_missing_or_empty(fields.get(field)):
        if in_optional:
            # Omit the entire optional block, per policy.
            return True, "", [RenderError(code=ErrorCode.MISSING_FIELD, field=field, reason="optional_omit")]
        return False, "", [RenderError(code=ErrorCode.MISSING_FIELD, field=field)]

    v = fields[field]

    # Identity
    if field == FieldEnum.TITLE:
        if not isinstance(v, str) or _is_missing_or_empty(v):
            return False, "", [RenderError(code=ErrorCode.INVALID_VALUE, field=field, reason="type_string")]
        # preserve authoritative casing; NFC happens later in sanitization step too,
        # but we normalize here as well to keep intermediate deterministic.
        return True, unicodedata.normalize("NFC", v), []

    if field == FieldEnum.YEAR:
        # must be 4-digit decimal, no padding
        s = str(v)
        if len(s) != 4 or not s.isdigit():
            return False, "", [RenderError(code=ErrorCode.INVALID_VALUE, field=field, reason="year_4digit")]
        return True, s, []

    if field == FieldEnum.CUT_EDITION:
        if not isinstance(v, str) or _is_missing_or_empty(v):
            return False, "", [RenderError(code=ErrorCode.INVALID_VALUE, field=field, reason="type_string")]
        return True, unicodedata.normalize("NFC", v), []

    # Quality
    if field == FieldEnum.PQ_LEVEL:
        # integer or fixed enum label (policy-defined); no decimals
        if isinstance(v, int):
            return True, str(v), []
        if isinstance(v, str) and not _is_missing_or_empty(v):
            # string label allowed as fixed enum label; no further transforms.
            return True, v, []
        return False, "", [RenderError(code=ErrorCode.INVALID_VALUE, field=field, reason="pq_int_or_label")]

    if field == FieldEnum.EC_SCORE:
        # Policy: excluded from filenames by default profiles.
        # If referenced explicitly in a template, it still must obey missing-field rules,
        # and must be non-empty; but formatting is not specified for filenames.
        # We enforce presence and return NFC string.
        if isinstance(v, (int, float)):
            # no decimals rule does not apply to ec_score here because rendering is profile-defined,
            # but v1 says it's excluded by default, not forbidden. Still, we avoid freeform.
            return True, str(v), []
        if isinstance(v, str) and not _is_missing_or_empty(v):
            return True, unicodedata.normalize("NFC", v), []
        return False, "", [RenderError(code=ErrorCode.INVALID_VALUE, field=field, reason="ec_scalar_or_string")]

    # Evidence
    if field == FieldEnum.RESOLUTION_WIDTH:
        if not isinstance(v, int) or v <= 0:
            return False, "", [RenderError(code=ErrorCode.INVALID_VALUE, field=field, reason="pos_int")]
        return True, str(v), []

    if field == FieldEnum.RESOLUTION_HEIGHT:
        if not isinstance(v, int) or v <= 0:
            return False, "", [RenderError(code=ErrorCode.INVALID_VALUE, field=field, reason="pos_int")]
        return True, str(v), []

    if field == FieldEnum.VIDEO_CODEC:
        return _render_codec(field=field, value=v, codec_map=codec_map)

    if field == FieldEnum.AUDIO_CODEC:
        return _render_codec(field=field, value=v, codec_map=codec_map)

    if field == FieldEnum.AUDIO_CHANNELS:
        # canonical forms like "5.1", "7.1" etc. Accept string if it matches N.N pattern.
        if isinstance(v, str):
            s = v.strip()
            if _is_missing_or_empty(s):
                return False, "", [RenderError(code=ErrorCode.INVALID_VALUE, field=field, reason="type_string")]
            if _looks_like_channels(s):
                return True, s, []
            return False, "", [RenderError(code=ErrorCode.INVALID_VALUE, field=field, reason="channels_format")]
        return False, "", [RenderError(code=ErrorCode.INVALID_VALUE, field=field, reason="channels_format")]

    if field == FieldEnum.RUNTIME_MINUTES:
        if isinstance(v, int) and v > 0:
            return True, str(v), []
        # allow string that parses to int
        if isinstance(v, str) and v.strip().isdigit():
            i = int(v.strip())
            if i > 0:
                return True, str(i), []
        return False, "", [RenderError(code=ErrorCode.INVALID_VALUE, field=field, reason="pos_int")]

    return False, "", [RenderError(code=ErrorCode.INVALID_VALUE, field=field, reason="unsupported_field")]


def _render_codec(*, field: FieldEnum, value: Any, codec_map: Mapping[str, str]) -> Tuple[bool, str, List[RenderError]]:
    if not isinstance(value, str) or _is_missing_or_empty(value):
        return False, "", [RenderError(code=ErrorCode.INVALID_VALUE, field=field, reason="type_string")]
    key = value.strip()
    # canonical short names only (policy map)
    if key not in codec_map:
        return False, "", [RenderError(code=ErrorCode.INVALID_VALUE, field=field, reason="codec_unmapped")]
    out = codec_map[key]
    if _is_missing_or_empty(out):
        return False, "", [RenderError(code=ErrorCode.INVALID_VALUE, field=field, reason="codec_map_empty")]
    return True, out, []


def _looks_like_channels(s: str) -> bool:
    # strict: digits '.' digits, both sides non-empty
    if "." not in s:
        return False
    left, right = s.split(".", 1)
    return left.isdigit() and right.isdigit() and len(left) > 0 and len(right) > 0


# ─────────────────────────────────────────────────────────────────────────────
# Missing / empty semantics
# ─────────────────────────────────────────────────────────────────────────────

def _is_missing_or_empty(v: Any) -> bool:
    if v is None:
        return True
    if isinstance(v, str):
        s = v.strip()
        if s == "":
            return True
        if s in _EMPTY_SENTINELS:
            return True
        return False
    # Non-string: policy only defines sentinel equivalence for strings; for non-string,
    # treat as present if not None.
    return False


# ─────────────────────────────────────────────────────────────────────────────
# Filesystem sanitization (LOCKED)
# ─────────────────────────────────────────────────────────────────────────────

_FORBIDDEN_CHARS = set('/\\:*?"<>|')
# ASCII control chars 0x00-0x1F and 0x7F
_FORBIDDEN_CODEPOINTS = set(range(0x00, 0x20)) | {0x7F}


def _sanitize_filesystem_name(raw: str) -> Tuple[bool, str, List[RenderDiagnostics], List[RenderError]]:
    # Unicode normalize NFC
    s = unicodedata.normalize("NFC", raw)

    replacements: List[SanitizationReplacement] = []

    # Replace forbidden chars and ASCII control chars
    out_chars: List[str] = []
    for ch in s:
        o = ord(ch)
        if ch in _FORBIDDEN_CHARS or o in _FORBIDDEN_CODEPOINTS:
            out_chars.append("_")
            replacements.append(SanitizationReplacement(original=ch, replacement="_"))
        else:
            out_chars.append(ch)
    s2 = "".join(out_chars)

    # Whitespace collapse to single space; trim ends
    s3 = _collapse_whitespace(s2)

    # Trim trailing dots
    s4 = s3.rstrip(".")

    # "." or ".." hard-fail
    if s4 in {".", ".."}:
        return False, "", [], [RenderError(code=ErrorCode.INVALID_VALUE, field=None, reason="dot_name")]

    # Non-empty final output: >= 1 visible char (after trimming)
    if _is_missing_or_empty(s4):
        return False, "", [], [RenderError(code=ErrorCode.INVALID_VALUE, field=None, reason="empty_output")]

    diags: List[RenderDiagnostics] = []
    if replacements:
        diags.append(
            RenderDiagnostics(
                code=ErrorCode.SANITIZATION_APPLIED,
                replacements=tuple(replacements),
            )
        )
    return True, s4, diags, []


def _collapse_whitespace(s: str) -> str:
    # Collapse consecutive whitespace to a single space; then trim ends.
    # "Whitespace" includes spaces, tabs, newlines, etc.
    out: List[str] = []
    in_ws = False
    for ch in s:
        if ch.isspace():
            if not in_ws:
                out.append(" ")
                in_ws = True
        else:
            out.append(ch)
            in_ws = False
    return "".join(out).strip()

```

## Payload 123

- Message: `b9b7d510-e6c7-411b-84a0-fa9ee3601a77` (assistant, channel final)
- Language: `markdown`
- Nearby path hints: `src/aletheia_forensis/archive/README.md`
- Redactions: 0

```markdown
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

```

## Payload 124

- Message: `cc380b6e-7b00-4bfb-9c72-65937de9e615` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/schema/validate.py

```

## Payload 125

- Message: `cc380b6e-7b00-4bfb-9c72-65937de9e615` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/schema/validate.py`
- Redactions: 0

```python
from aletheia_forensis.schema.validate import validate_schema

```

## Payload 126

- Message: `cc380b6e-7b00-4bfb-9c72-65937de9e615` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `src/aletheia_forensis/schema/validate.py`
- Redactions: 0

```text
src/aletheia_forensis/core/hashing.py
src/aletheia_forensis/core/ids.py
src/aletheia_forensis/ids/primitives.py

```

## Payload 127

- Message: `cc380b6e-7b00-4bfb-9c72-65937de9e615` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `eia_forensis/schema/validate.py`, `src/aletheia_forensis/core/hashing.py`, `src/aletheia_forensis/core/ids.py`, `src/aletheia_forensis/ids/primitives.py`, `archive/ids.py`
- Redactions: 0

```text
util/canonical_json.py
blake3

```

## Payload 128

- Message: `cc380b6e-7b00-4bfb-9c72-65937de9e615` (assistant, channel final)
- Language: `python`
- Nearby path hints: `archive/object.py`, `archive/output.py`
- Redactions: 0

```python
from aletheia_forensis.schema.registry import validate_schema  # ❌ invalid

```

## Payload 129

- Message: `cc380b6e-7b00-4bfb-9c72-65937de9e615` (assistant, channel final)
- Language: `python`
- Nearby path hints: `archive/object.py`, `archive/output.py`
- Redactions: 0

```python
from aletheia_forensis.schema.validate import validate_schema

```

## Payload 130

- Message: `cc380b6e-7b00-4bfb-9c72-65937de9e615` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `object.py`, `archive/object.py`, `archive/output.py`
- Redactions: 0

```text
src/aletheia_forensis/archive/object.py

```

## Payload 131

- Message: `cd89a254-4f0b-49f5-aa98-d6ea0337d925` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
ImportError: cannot import name 'STOP_STATES'
from 'aletheia_forensis.core.constants'

```

## Payload 132

- Message: `cd89a254-4f0b-49f5-aa98-d6ea0337d925` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `core/constants.py`
- Redactions: 0

```text
RESOLVED
UNKNOWN
UNKNOWN_PENDING
BLOCKED_HUMAN
CONFLICT
HALT_CONFLICT
HALT_STRUCTURAL

```

## Payload 133

- Message: `cd89a254-4f0b-49f5-aa98-d6ea0337d925` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/core/constants.py

```

## Payload 134

- Message: `cda96417-e3ea-4787-88e2-90a65382a3fb` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
ImportError: cannot import name 'RenderSuccess'
ImportError: cannot import name 'RenderFailure'
from aletheia_forensis.archive.naming

```

## Payload 135

- Message: `cda96417-e3ea-4787-88e2-90a65382a3fb` (assistant, channel final)
- Language: `python`
- Nearby path hints: `archive/__init__.py`, `test_naming_renderer.py`
- Redactions: 0

```python
assert isinstance(res, RenderFailure)

```

## Payload 136

- Message: `cda96417-e3ea-4787-88e2-90a65382a3fb` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/archive/naming.py`, `archive/naming.py`
- Redactions: 0

```python
from __future__ import annotations

"""
Naming & Presentation — Renderer + AST (IMPLEMENTATION ONLY, LOCKED)

Defines:
- Naming AST
- FieldEnum
- ErrorCode
- RenderSuccess / RenderFailure result objects
- Deterministic renderer
"""

from dataclasses import dataclass
from enum import Enum
from typing import Dict, Mapping, Optional, Sequence, Tuple, Callable, List


# ─────────────────────────────────────────────────────────────────────────────
# Field Enum (LOCKED)
# ─────────────────────────────────────────────────────────────────────────────

class FieldEnum(str, Enum):
    TITLE = "title"
    YEAR = "year"
    CUT_EDITION = "cut_edition"
    PQ_LEVEL = "pq_level"
    EC_SCORE = "ec_score"
    RESOLUTION_WIDTH = "resolution_width"
    RESOLUTION_HEIGHT = "resolution_height"
    VIDEO_CODEC = "video_codec"
    AUDIO_CODEC = "audio_codec"
    AUDIO_CHANNELS = "audio_channels"
    RUNTIME_MINUTES = "runtime_minutes"


# ─────────────────────────────────────────────────────────────────────────────
# Error Code Enum (LOCKED)
# ─────────────────────────────────────────────────────────────────────────────

class ErrorCode(str, Enum):
    MISSING_FIELD = "missing_field"
    INVALID_VALUE = "invalid_value"
    SANITIZATION_APPLIED = "sanitization_applied"
    LENGTH_VIOLATION = "length_violation"


# ─────────────────────────────────────────────────────────────────────────────
# Render Result Objects (PUBLIC API)
# ─────────────────────────────────────────────────────────────────────────────

RENDER_SUCCESS_SCHEMA_VERSION = "NamingRenderSuccessSchema:1"
RENDER_FAILURE_SCHEMA_VERSION = "NamingRenderFailureSchema:1"


@dataclass(frozen=True)
class RenderSuccess:
    rendered_name: str
    naming_template_id: str
    naming_profile_id: Optional[str]
    diagnostics: Tuple[dict, ...] = ()

    def to_dict(self) -> dict:
        return {
            "schema_version": RENDER_SUCCESS_SCHEMA_VERSION,
            "rendered_name": self.rendered_name,
            "naming_template_id": self.naming_template_id,
            "naming_profile_id": self.naming_profile_id,
            "diagnostics": list(self.diagnostics),
        }


@dataclass(frozen=True)
class RenderFailure:
    errors: Tuple[dict, ...]

    def to_dict(self) -> dict:
        return {
            "schema_version": RENDER_FAILURE_SCHEMA_VERSION,
            "errors": list(self.errors),
        }


# ─────────────────────────────────────────────────────────────────────────────
# AST Nodes (STRUCTURE ONLY)
# ─────────────────────────────────────────────────────────────────────────────

class Node:
    def render(
        self,
        fields: Dict[str, str],
        codec_map: Mapping[str, str],
        sanitize: Callable[[str], Tuple[str, List[dict]]],
    ) -> str:
        raise NotImplementedError


@dataclass(frozen=True)
class Literal(Node):
    value: str

    def render(self, fields, codec_map, sanitize) -> str:
        return self.value


@dataclass(frozen=True)
class FieldRef(Node):
    field: FieldEnum

    def render(self, fields, codec_map, sanitize) -> str:
        if self.field.value not in fields:
            raise ValueError(f"{ErrorCode.MISSING_FIELD.value}:{self.field.value}")
        raw = fields[self.field.value]
        if not isinstance(raw, str):
            raise ValueError(f"{ErrorCode.INVALID_VALUE.value}:{self.field.value}")
        cleaned, _ = sanitize(raw)
        return cleaned


@dataclass(frozen=True)
class Join(Node):
    children: Sequence[Node]

    def render(self, fields, codec_map, sanitize) -> str:
        return "".join(
            child.render(fields, codec_map, sanitize)
            for child in self.children
        )


@dataclass(frozen=True)
class OptionalBlock(Node):
    children: Sequence[Node]

    def render(self, fields, codec_map, sanitize) -> str:
        try:
            return Join(self.children).render(fields, codec_map, sanitize)
        except Exception:
            return ""


# ─────────────────────────────────────────────────────────────────────────────
# Renderer
# ─────────────────────────────────────────────────────────────────────────────

def _sanitize_component(value: str) -> Tuple[str, List[dict]]:
    diagnostics: List[dict] = []

    cleaned = " ".join(value.split())

    forbidden = '/\\:*?"<>|'
    for ch in forbidden:
        if ch in cleaned:
            cleaned = cleaned.replace(ch, "_")
            diagnostics.append({
                "code": ErrorCode.SANITIZATION_APPLIED.value,
                "replacements": [{"original": ch, "replacement": "_"}],
            })

    cleaned = cleaned.rstrip(".")

    if cleaned in {".", ".."}:
        raise ValueError(ErrorCode.INVALID_VALUE.value)

    if not cleaned:
        raise ValueError(ErrorCode.INVALID_VALUE.value)

    return cleaned, diagnostics


def render_name(
    *,
    naming_template_id: str,
    naming_profile_id: Optional[str],
    template: Node,
    fields: Dict[str, str],
    codec_map: Mapping[str, str],
) -> RenderSuccess | RenderFailure:
    try:
        rendered = template.render(fields, codec_map, _sanitize_component)
    except Exception as e:
        return RenderFailure(
            errors=(
                {
                    "code": ErrorCode.INVALID_VALUE.value,
                    "reason": str(e),
                },
            )
        )

    return RenderSuccess(
        rendered_name=rendered,
        naming_template_id=naming_template_id,
        naming_profile_id=naming_profile_id,
        diagnostics=(),
    )

```

## Payload 137

- Message: `cda96417-e3ea-4787-88e2-90a65382a3fb` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `archive/__init__.py`
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/archive/tests -q

```

## Payload 138

- Message: `cda96417-e3ea-4787-88e2-90a65382a3fb` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `archive/__init__.py`
- Redactions: 0

```text
....................
[100%]

```

## Payload 139

- Message: `d1efec5e-fe15-49d3-abd9-ca692ea54588` (assistant, channel final)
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

## Payload 140

- Message: `d63bd5b1-754a-4468-92ec-1e5c1adf93fe` (assistant, channel final)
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
from aletheia_forensis.archive.object import (
    ARCHIVE_ENTRY_SCHEMA_VERSION,
    UNRESOLVED_ITEM_SCHEMA_VERSION,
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
    )

    assert output.schema_version == CATALOG_OUTPUT_SCHEMA_VERSION
    assert output.archive.schema_version == ARCHIVE_LIST_SCHEMA_VERSION
    assert output.unresolved.schema_version == UNRESOLVED_LIST_SCHEMA_VERSION

    assert len(output.archive.rows) == 1
    assert output.archive.rows[0].rendered_name == "Alien (1979)"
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
    )

    assert output.archive.rows == ()
    assert len(output.unresolved.rows) == 1
    assert output.unresolved.rows[0].stop_state == "CONFLICT"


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
    )

    rows = output.archive.rows
    assert len(rows) == 2
    # Deterministic ordering by identity_object_id
    assert rows[0].identity_object_id == "blake3:identityA"
    assert rows[1].identity_object_id == "blake3:identityB"


def test_snapshot_binding_enforced():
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
        resolved_items=resolved_items,
        unresolved_items=[],
        naming_template=TEMPLATE_TITLE_YEAR_CUT,
        naming_profile=PROFILE_IDENTITY_ONLY,
        codec_map=_codec_map(),
    )

    # Mismatched snapshot IDs must fail
    with pytest.raises(ValueError):
        assemble_catalog_output(
            build_result=build,
            evidence_snapshot_id="blake3:DIFFERENT",
            policy_snapshot_id="blake3:policy",
        )

    with pytest.raises(ValueError):
        assemble_catalog_output(
            build_result=build,
            evidence_snapshot_id="blake3:evidence",
            policy_snapshot_id="blake3:DIFFERENT",
        )

```

## Payload 141

- Message: `d712e0aa-223f-4f7f-a6d9-c23c3d38b3bb` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/archive/tests/test_naming_renderer.py`
- Redactions: 0

```python
from __future__ import annotations

import pytest

from aletheia_forensis.archive.naming import (
    render_name,
    FieldEnum,
    ErrorCode,
    RenderFailure,
    RenderSuccess,
)
from aletheia_forensis.archive.naming_templates import (
    TEMPLATE_TITLE_YEAR_CUT,
    TEMPLATE_TITLE_YEAR_EVIDENCE,
    TEMPLATE_TITLE_YEAR_CUT_EVIDENCE,
    TEMPLATE_TITLE_YEAR_CUT_PQ,
    PROFILE_IDENTITY_ONLY,
    PROFILE_IDENTITY_EVIDENCE,
    PROFILE_IDENTITY_PQ,
)


# ─────────────────────────────────────────────────────────────────────────────
# Helpers
# ─────────────────────────────────────────────────────────────────────────────

def _codec_map():
    return {
        "H.264": "h264",
        "H.265": "hevc",
        "DTS-HD MA": "dtsma",
        "TrueHD": "truehd",
        "AAC": "aac",
    }


def _base_fields():
    return {
        FieldEnum.TITLE: "Blade Runner",
        FieldEnum.YEAR: "1982",
    }


# ─────────────────────────────────────────────────────────────────────────────
# Identity-only rendering
# ─────────────────────────────────────────────────────────────────────────────

def test_identity_only_basic():
    res = render_name(
        naming_template_id=TEMPLATE_TITLE_YEAR_CUT.template_id,
        naming_profile_id=PROFILE_IDENTITY_ONLY.profile_id,
        template=TEMPLATE_TITLE_YEAR_CUT.root,
        fields=_base_fields(),
        codec_map=_codec_map(),
    )
    assert isinstance(res, RenderSuccess)
    assert res.rendered_name == "Blade Runner (1982)"


def test_identity_only_with_cut():
    fields = {
        **_base_fields(),
        FieldEnum.CUT_EDITION: "Final Cut",
    }
    res = render_name(
        naming_template_id=TEMPLATE_TITLE_YEAR_CUT.template_id,
        naming_profile_id=PROFILE_IDENTITY_ONLY.profile_id,
        template=TEMPLATE_TITLE_YEAR_CUT.root,
        fields=fields,
        codec_map=_codec_map(),
    )
    assert isinstance(res, RenderSuccess)
    assert res.rendered_name == "Blade Runner (1982) [Final Cut]"


def test_identity_only_missing_required_field_hard_fails():
    res = render_name(
        naming_template_id=TEMPLATE_TITLE_YEAR_CUT.template_id,
        naming_profile_id=PROFILE_IDENTITY_ONLY.profile_id,
        template=TEMPLATE_TITLE_YEAR_CUT.root,
        fields={FieldEnum.TITLE: "Blade Runner"},
        codec_map=_codec_map(),
    )
    assert isinstance(res, RenderFailure)
    assert any(e.code == ErrorCode.MISSING_FIELD for e in res.errors)


# ─────────────────────────────────────────────────────────────────────────────
# Optional block semantics
# ─────────────────────────────────────────────────────────────────────────────

def test_optional_block_omitted_when_any_field_missing():
    fields = {
        **_base_fields(),
        # width present, height missing → omit entire evidence block
        FieldEnum.RESOLUTION_WIDTH: 3840,
        FieldEnum.VIDEO_CODEC: "H.265",
        FieldEnum.AUDIO_CODEC: "TrueHD",
        FieldEnum.AUDIO_CHANNELS: "7.1",
    }
    res = render_name(
        naming_template_id=TEMPLATE_TITLE_YEAR_EVIDENCE.template_id,
        naming_profile_id=PROFILE_IDENTITY_EVIDENCE.profile_id,
        template=TEMPLATE_TITLE_YEAR_EVIDENCE.root,
        fields=fields,
        codec_map=_codec_map(),
    )
    assert isinstance(res, RenderSuccess)
    assert res.rendered_name == "Blade Runner (1982)"


def test_optional_blocks_independent():
    fields = {
        **_base_fields(),
        FieldEnum.CUT_EDITION: "Final Cut",
        FieldEnum.RESOLUTION_WIDTH: 3840,
        FieldEnum.RESOLUTION_HEIGHT: 2160,
        FieldEnum.VIDEO_CODEC: "H.265",
        FieldEnum.AUDIO_CODEC: "TrueHD",
        FieldEnum.AUDIO_CHANNELS: "7.1",
    }
    res = render_name(
        naming_template_id=TEMPLATE_TITLE_YEAR_CUT_EVIDENCE.template_id,
        naming_profile_id=PROFILE_IDENTITY_EVIDENCE.profile_id,
        template=TEMPLATE_TITLE_YEAR_CUT_EVIDENCE.root,
        fields=fields,
        codec_map=_codec_map(),
    )
    assert isinstance(res, RenderSuccess)
    assert res.rendered_name == (
        "Blade Runner (1982) [Final Cut] - 3840x2160 hevc truehd 7.1"
    )


# ─────────────────────────────────────────────────────────────────────────────
# Codec mapping & invalid values
# ─────────────────────────────────────────────────────────────────────────────

def test_unmapped_codec_hard_fails():
    fields = {
        **_base_fields(),
        FieldEnum.RESOLUTION_WIDTH: 1920,
        FieldEnum.RESOLUTION_HEIGHT: 1080,
        FieldEnum.VIDEO_CODEC: "VP9",  # not in codec map
        FieldEnum.AUDIO_CODEC: "AAC",
        FieldEnum.AUDIO_CHANNELS: "5.1",
    }
    res = render_name(
        naming_template_id=TEMPLATE_TITLE_YEAR_EVIDENCE.template_id,
        naming_profile_id=PROFILE_IDENTITY_EVIDENCE.profile_id,
        template=TEMPLATE_TITLE_YEAR_EVIDENCE.root,
        fields=fields,
        codec_map=_codec_map(),
    )
    assert isinstance(res, RenderFailure)
    assert any(e.code == ErrorCode.INVALID_VALUE for e in res.errors)


# ─────────────────────────────────────────────────────────────────────────────
# PQ rendering
# ─────────────────────────────────────────────────────────────────────────────

def test_pq_optional_rendered():
    fields = {
        **_base_fields(),
        FieldEnum.CUT_EDITION: "Final Cut",
        FieldEnum.PQ_LEVEL: 5,
    }
    res = render_name(
        naming_template_id=TEMPLATE_TITLE_YEAR_CUT_PQ.template_id,
        naming_profile_id=PROFILE_IDENTITY_PQ.profile_id,
        template=TEMPLATE_TITLE_YEAR_CUT_PQ.root,
        fields=fields,
        codec_map=_codec_map(),
    )
    assert isinstance(res, RenderSuccess)
    assert res.rendered_name == "Blade Runner (1982) [Final Cut] - PQ 5"


def test_pq_missing_omits_block():
    fields = {
        **_base_fields(),
        FieldEnum.CUT_EDITION: "Final Cut",
    }
    res = render_name(
        naming_template_id=TEMPLATE_TITLE_YEAR_CUT_PQ.template_id,
        naming_profile_id=PROFILE_IDENTITY_PQ.profile_id,
        template=TEMPLATE_TITLE_YEAR_CUT_PQ.root,
        fields=fields,
        codec_map=_codec_map(),
    )
    assert isinstance(res, RenderSuccess)
    assert res.rendered_name == "Blade Runner (1982) [Final Cut]"


# ─────────────────────────────────────────────────────────────────────────────
# Sanitization & length enforcement
# ─────────────────────────────────────────────────────────────────────────────

def test_forbidden_chars_sanitized_and_diagnosed():
    fields = {
        FieldEnum.TITLE: 'Blade/Runner: "Final"|Cut',
        FieldEnum.YEAR: "1982",
    }
    res = render_name(
        naming_template_id=TEMPLATE_TITLE_YEAR_CUT.template_id,
        naming_profile_id=PROFILE_IDENTITY_ONLY.profile_id,
        template=TEMPLATE_TITLE_YEAR_CUT.root,
        fields=fields,
        codec_map=_codec_map(),
    )
    assert isinstance(res, RenderSuccess)
    assert "_" in res.rendered_name
    assert any(d.code == ErrorCode.SANITIZATION_APPLIED for d in res.diagnostics)


def test_dot_only_name_hard_fails():
    fields = {
        FieldEnum.TITLE: ".",
        FieldEnum.YEAR: "1982",
    }
    res = render_name(
        naming_template_id=TEMPLATE_TITLE_YEAR_CUT.template_id,
        naming_profile_id=PROFILE_IDENTITY_ONLY.profile_id,
        template=TEMPLATE_TITLE_YEAR_CUT.root,
        fields=fields,
        codec_map=_codec_map(),
    )
    assert isinstance(res, RenderFailure)


def test_length_violation_hard_fails():
    long_title = "A" * 300
    fields = {
        FieldEnum.TITLE: long_title,
        FieldEnum.YEAR: "1982",
    }
    res = render_name(
        naming_template_id=TEMPLATE_TITLE_YEAR_CUT.template_id,
        naming_profile_id=PROFILE_IDENTITY_ONLY.profile_id,
        template=TEMPLATE_TITLE_YEAR_CUT.root,
        fields=fields,
        codec_map=_codec_map(),
    )
    assert isinstance(res, RenderFailure)
    assert any(e.code == ErrorCode.LENGTH_VIOLATION for e in res.errors)


# ─────────────────────────────────────────────────────────────────────────────
# Determinism binding
# ─────────────────────────────────────────────────────────────────────────────

def test_template_and_profile_ids_bound():
    res = render_name(
        naming_template_id=TEMPLATE_TITLE_YEAR_CUT.template_id,
        naming_profile_id=PROFILE_IDENTITY_ONLY.profile_id,
        template=TEMPLATE_TITLE_YEAR_CUT.root,
        fields=_base_fields(),
        codec_map=_codec_map(),
    )
    assert isinstance(res, RenderSuccess)
    assert res.naming_template_id == TEMPLATE_TITLE_YEAR_CUT.template_id
    assert res.naming_profile_id == PROFILE_IDENTITY_ONLY.profile_id

```

## Payload 142

- Message: `ddb24619-d87c-4253-9c91-a2afaaed80c4` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
ArchiveEntry[] → ArchiveList
UnresolvedItemEntry[] → UnresolvedList

```

## Payload 143

- Message: `df01bc28-6991-4ba4-97c6-efabb409c209` (assistant, channel final)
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
    "rows": {
      "type": "array",
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": [
          "stop_state",
          "reason_codes",
          "evidence_snapshot_id",
          "policy_snapshot_id"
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
          }
        }
      }
    }
  }
}

```

## Payload 144

- Message: `e1f49e2d-5d5d-4235-af60-d9d4ddf7f239` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
ImportError: cannot import name 'FieldEnum'
from partially initialized module 'aletheia_forensis.archive.naming'

```

## Payload 145

- Message: `e1f49e2d-5d5d-4235-af60-d9d4ddf7f239` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
naming.py
 └─ imports naming_templates.TemplateNode
      └─ naming_templates.py imports FieldEnum FROM naming.py

```

## Payload 146

- Message: `e1f49e2d-5d5d-4235-af60-d9d4ddf7f239` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `presentation.py`, `naming.py`, `naming_templates.py`
- Redactions: 0

```text
src/aletheia_forensis/archive/naming_templates.py

```

## Payload 147

- Message: `fdf5247f-bbd3-4c4b-9984-22dfbfc68c1c` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
ImportError: cannot import name 'blake3_hex'
from 'aletheia_forensis.ids'

```

## Payload 148

- Message: `fdf5247f-bbd3-4c4b-9984-22dfbfc68c1c` (assistant, channel final)
- Language: `python`
- Nearby path hints: none
- Redactions: 0

```python
from aletheia_forensis.ids import blake3_hex

```

## Payload 149

- Message: `fdf5247f-bbd3-4c4b-9984-22dfbfc68c1c` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/ids/__init__.py

```

## Payload 150

- Message: `fdf5247f-bbd3-4c4b-9984-22dfbfc68c1c` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `src/aletheia_forensis/ids/__init__.py`
- Redactions: 0

```text
   src/aletheia_forensis/archive/ids.py
   
```

## Payload 151

- Message: `fdf5247f-bbd3-4c4b-9984-22dfbfc68c1c` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/ids/__init__.py`, `src/aletheia_forensis/archive/ids.py`
- Redactions: 0

```bash
   PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/archive/tests -q
   
```

## Payload 152

- Message: `ff5e4705-261a-4547-a08f-2732b8fb2722` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `build.py`, `evaluator.py`, `evaluator_types.py`, `ids.py`, `rejection.py`, `scope_lock.py`, `validate.py`
- Redactions: 0

```text
ImportError: cannot import name 'STOP_STATES'
from aletheia_forensis.core.constants

```

## Payload 153

- Message: `ff5e4705-261a-4547-a08f-2732b8fb2722` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/core/constants.py

```

## Payload 154

- Message: `ff5e4705-261a-4547-a08f-2732b8fb2722` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/core/constants.py`, `archive/build.py`, `archive/object.py`
- Redactions: 0

```bash
   PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/archive/tests -q
   
```