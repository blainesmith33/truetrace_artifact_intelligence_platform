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