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