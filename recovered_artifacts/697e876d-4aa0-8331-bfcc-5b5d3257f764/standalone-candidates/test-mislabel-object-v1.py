# Historical standalone artifact — src/aletheia_forensis/tests/test_dupe_mislabel_mislabel_object.py

Conversation: 4b (697e876d-4aa0-8331-bfcc-5b5d3257f764)
Raw JSON message ID: 44e3abba-bc90-4954-bda1-54db726270cf
Payload ordinal: 22
Original path: src/aletheia_forensis/tests/test_dupe_mislabel_mislabel_object.py

Historical versioned candidate. Not current canonical implementation and not executed here.

from aletheia_forensis.dupe_mislabel.mislabel_object import (
    ResolvedIdentityView,
    build_mislabel_object,
)

STOP_RESOLVED = "RESOLVED"


def _fake_id(ch: str) -> str:
    hexch = format(ord(ch) % 16, "x")
    return "blake3:" + (hexch * 64)


def test_unresolved_identity_forces_unknown():
    obj = build_mislabel_object(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=_fake_id("t"),
        file_id=_fake_id("f"),
        claimed_title="Movie",
        claimed_year=2001,
        claimed_cut_descriptor="Theatrical",
        claim_source="FILENAME",
        parse_confidence="HIGH",
        identity_object_id=_fake_id("i"),
        identity_stop_state="UNKNOWN",
        resolved=None,
        policy_lineage_compatible=True,
    )
    assert obj["state"] == "UNKNOWN"
    assert obj["confidence"] == "NONE"
    assert obj["stop_state"] == "UNKNOWN"


def test_parse_confidence_not_high_forces_unknown():
    obj = build_mislabel_object(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=_fake_id("t"),
        file_id=_fake_id("f"),
        claimed_title="Movie",
        claimed_year=2001,
        claimed_cut_descriptor="Theatrical",
        claim_source="FILENAME",
        parse_confidence="MEDIUM",
        identity_object_id=_fake_id("i"),
        identity_stop_state=STOP_RESOLVED,
        resolved=ResolvedIdentityView(
            resolved_title="Movie",
            resolved_year=2001,
            resolved_cut_descriptor="Theatrical",
            cut_descriptor_id=_fake_id("c"),
        ),
        policy_lineage_compatible=True,
    )
    assert obj["state"] == "UNKNOWN"
    assert obj["confidence"] == "NONE"
    assert obj["stop_state"] == "UNKNOWN"


def test_exact_match_yields_not_mislabel():
    obj = build_mislabel_object(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=_fake_id("t"),
        file_id=_fake_id("f"),
        claimed_title="Movie",
        claimed_year=2001,
        claimed_cut_descriptor="Theatrical",
        claim_source="FILENAME",
        parse_confidence="HIGH",
        identity_object_id=_fake_id("i"),
        identity_stop_state=STOP_RESOLVED,
        resolved=ResolvedIdentityView(
            resolved_title="Movie",
            resolved_year=2001,
            resolved_cut_descriptor="Theatrical",
            cut_descriptor_id=_fake_id("c"),
        ),
        policy_lineage_compatible=True,
    )
    assert obj["state"] == "NOT_MISLABEL"
    assert obj["confidence"] == "HIGH"
    assert obj["stop_state"] == "RESOLVED"


def test_affirmative_contradiction_yields_mislabel():
    obj = build_mislabel_object(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=_fake_id("t"),
        file_id=_fake_id("f"),
        claimed_title="Wrong Movie",
        claimed_year=2001,
        claimed_cut_descriptor="Theatrical",
        claim_source="FILENAME",
        parse_confidence="HIGH",
        identity_object_id=_fake_id("i"),
        identity_stop_state=STOP_RESOLVED,
        resolved=ResolvedIdentityView(
            resolved_title="Movie",
            resolved_year=2001,
            resolved_cut_descriptor="Theatrical",
            cut_descriptor_id=_fake_id("c"),
        ),
        policy_lineage_compatible=True,
    )
    assert obj["state"] == "MISLABEL"
    assert obj["confidence"] == "HIGH"
    assert obj["stop_state"] == "RESOLVED"


def test_not_exact_and_not_contradiction_yields_unknown():
    # Claimed values are incomplete: not exact match; also no affirmative contradiction.
    obj = build_mislabel_object(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=_fake_id("t"),
        file_id=_fake_id("f"),
        claimed_title="Movie",
        claimed_year=None,  # incomplete
        claimed_cut_descriptor=None,  # incomplete
        claim_source="FILENAME",
        parse_confidence="HIGH",
        identity_object_id=_fake_id("i"),
        identity_stop_state=STOP_RESOLVED,
        resolved=ResolvedIdentityView(
            resolved_title="Movie",
            resolved_year=2001,
            resolved_cut_descriptor="Theatrical",
            cut_descriptor_id=_fake_id("c"),
        ),
        policy_lineage_compatible=True,
    )
    assert obj["state"] == "UNKNOWN"
    assert obj["confidence"] == "NONE"
    assert obj["stop_state"] == "UNKNOWN"
