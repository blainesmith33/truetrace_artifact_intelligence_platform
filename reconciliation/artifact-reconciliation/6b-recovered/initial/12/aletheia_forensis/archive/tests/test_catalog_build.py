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