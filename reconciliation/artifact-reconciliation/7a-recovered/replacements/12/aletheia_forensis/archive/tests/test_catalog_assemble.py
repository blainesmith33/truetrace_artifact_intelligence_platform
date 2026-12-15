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