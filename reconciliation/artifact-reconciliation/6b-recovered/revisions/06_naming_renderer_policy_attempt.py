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