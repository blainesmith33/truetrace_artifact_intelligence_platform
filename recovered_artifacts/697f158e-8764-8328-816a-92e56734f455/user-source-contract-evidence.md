## Original message 5fa8a9c4-24c4-481e-b053-5575889a4be0

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Optional, Sequence, Literal, Union


JsonDict = Dict[str, Any]


@dataclass(frozen=True)
class SafetyEvaluatorInputs:
    """
    Authoritative inputs for Safety Evaluator (Subsystem 5d).

    Decision-driving:
    - policy_snapshot_id
    - evidence_snapshot_id
    - plan (SafetyPlanSchema:1)

    Non-decision-driving (explanation / trace only):
    - upstream_artifacts
    - inputs (opaque input echo for DryRunReport.inputs)
    """
    policy_snapshot_id: str
    evidence_snapshot_id: str

    # Optional but supported throughout Safety artifacts.
    toolchain_manifest_id: Optional[str]

    # Canonical, schema-validated SafetyPlan (PlanSchema_1.json)
    plan: JsonDict

    # Optional: echo of evaluator inputs for auditability. Must be treated as descriptive.
    # We keep it explicit rather than reusing upstream_artifacts for clarity.
    inputs: Optional[JsonDict] = None

    # Optional: upstream artifacts included only for traceability / explanation.
    upstream_artifacts: Optional[Sequence[JsonDict]] = None


@dataclass(frozen=True)
class SafetyDryRunResult:
    kind: Literal["DRY_RUN"]
    dry_run_report: JsonDict
    approval_request: Optional[JsonDict]


@dataclass(frozen=True)
class SafetyStopResult:
    kind: Literal["STOP"]
    stop_artifact: JsonDict


@dataclass(frozen=True)
class SafetyRejectionResult:
    kind: Literal["REJECT"]
    rejection_record: JsonDict


SafetyEvaluationResult = Union[SafetyDryRunResult, SafetyStopResult, SafetyRejectionResult]

---

## Original message e5751bee-1f4d-4af0-8ea5-999ce84df920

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

---

## Original message 5823b8a9-fc97-4141-9c58-2ed7cf48ceec

from __future__ import annotations

import json
from functools import lru_cache
from typing import Any, Dict, Set

import importlib.resources as pkg_resources
import jsonschema


class SchemaError(ValueError):
    pass


def require_fields(obj: dict, required: set[str], schema_version: str):
    missing = required - obj.keys()
    if missing:
        raise SchemaError(
            f"Schema {schema_version}: missing required fields: {sorted(missing)}"
        )


def reject_unknown_version(version: str, supported: set[str]):
    if version not in supported:
        raise SchemaError(
            f"Unsupported schema_version '{version}', supported={sorted(supported)}"
        )


_SCHEMA_FILES: Dict[str, str] = {
    "evidence_object": "evidence_object.schema.json",
    "evidence_gap": "evidence_gap.schema.json",
}

_SUPPORTED_VERSIONS: Dict[str, Set[str]] = {
    "evidence_object": {"1.0"},
    "evidence_gap": {"1.0"},
}


@lru_cache(maxsize=None)
def _load_schema(schema_key: str) -> Dict[str, Any]:
    if schema_key not in _SCHEMA_FILES:
        raise SchemaError(f"Unknown schema key '{schema_key}'")

    filename = _SCHEMA_FILES[schema_key]

    try:
        data = (
            pkg_resources.files("aletheia_forensis.schema.schemas")
            .joinpath(filename)
            .read_bytes()
        )
    except FileNotFoundError as e:
        raise SchemaError(f"Schema file not found for '{schema_key}': {filename}") from e

    return json.loads(data.decode("utf-8"))


def validate_schema_strict(schema_key: str, obj: Dict[str, Any]) -> None:
    schema_version = obj.get("schema_version")
    if not isinstance(schema_version, str):
        raise SchemaError("Missing or non-string 'schema_version'")

    supported = _SUPPORTED_VERSIONS.get(schema_key)
    if supported is None:
        raise SchemaError(f"No supported versions configured for '{schema_key}'")
    reject_unknown_version(schema_version, supported)

    schema = _load_schema(schema_key)

    try:
        jsonschema.validate(instance=obj, schema=schema)
    except jsonschema.ValidationError as e:
        raise SchemaError(str(e)) from e

---

## Original message 1ab5a255-48a9-4755-8a39-099a575eb835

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

---

## Original message dfc610ae-2868-48a2-8f42-540704723b16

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