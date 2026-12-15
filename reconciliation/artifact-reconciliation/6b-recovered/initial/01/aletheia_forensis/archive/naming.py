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