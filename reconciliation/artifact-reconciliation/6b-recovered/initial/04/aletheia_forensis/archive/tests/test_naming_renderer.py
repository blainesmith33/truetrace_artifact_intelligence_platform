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