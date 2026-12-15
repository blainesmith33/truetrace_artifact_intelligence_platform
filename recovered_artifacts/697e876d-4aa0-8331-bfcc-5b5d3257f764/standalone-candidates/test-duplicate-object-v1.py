# Historical standalone artifact — src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_object.py

Conversation: 4b (697e876d-4aa0-8331-bfcc-5b5d3257f764)
Raw JSON message ID: caa47c1e-5cf9-402e-98f6-a013fb2eb59b
Payload ordinal: 65
Original path: src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_object.py

Historical versioned candidate. Not current canonical implementation and not executed here.

from aletheia_forensis.dupe_mislabel.duplicate_object import (
    TIER_1,
    TIER_2,
    TIER_3,
    STATE_DUP,
    STATE_NOT,
    STATE_UNK,
    STOP_RESOLVED,
    STOP_UNKNOWN,
    Tier3Inputs,
    build_duplicate_object,
)


def _fake_id(ch: str) -> str:
    hexch = format(ord(ch) % 16, "x")
    return "blake3:" + (hexch * 64)


def test_tier1_duplicate_when_hashes_equal():
    obj = build_duplicate_object(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=_fake_id("t"),
        file_a_id=_fake_id("1"),
        file_b_id=_fake_id("2"),
        tier=TIER_1,
        file_hash_a=_fake_id("h"),
        file_hash_b=_fake_id("h"),
        evidence_ids=[_fake_id("x")],
    )
    assert obj["state"] == STATE_DUP
    assert obj["stop_state"] == STOP_RESOLVED


def test_tier1_not_duplicate_when_hashes_differ_and_present():
    obj = build_duplicate_object(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=_fake_id("t"),
        file_a_id=_fake_id("1"),
        file_b_id=_fake_id("2"),
        tier=TIER_1,
        file_hash_a=_fake_id("a"),
        file_hash_b=_fake_id("b"),
    )
    assert obj["state"] == STATE_NOT
    assert obj["stop_state"] == STOP_RESOLVED


def test_tier1_unknown_when_missing_evidence_never_yields_not_duplicate():
    obj = build_duplicate_object(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=_fake_id("t"),
        file_a_id=_fake_id("1"),
        file_b_id=_fake_id("2"),
        tier=TIER_1,
        file_hash_a=None,
        file_hash_b=_fake_id("h"),
    )
    assert obj["state"] == STATE_UNK
    assert obj["confidence"] == "NONE"
    assert obj["stop_state"] == STOP_UNKNOWN


def test_tier2_duplicate_when_both_stream_hashes_match():
    obj = build_duplicate_object(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=_fake_id("t"),
        file_a_id=_fake_id("1"),
        file_b_id=_fake_id("2"),
        tier=TIER_2,
        video_stream_hash_a=_fake_id("v"),
        video_stream_hash_b=_fake_id("v"),
        audio_stream_hash_a=_fake_id("a"),
        audio_stream_hash_b=_fake_id("a"),
    )
    assert obj["state"] == STATE_DUP
    assert obj["stop_state"] == STOP_RESOLVED


def test_tier2_not_duplicate_when_any_stream_hash_differs_and_all_present():
    obj = build_duplicate_object(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=_fake_id("t"),
        file_a_id=_fake_id("1"),
        file_b_id=_fake_id("2"),
        tier=TIER_2,
        video_stream_hash_a=_fake_id("v"),
        video_stream_hash_b=_fake_id("x"),
        audio_stream_hash_a=_fake_id("a"),
        audio_stream_hash_b=_fake_id("a"),
    )
    assert obj["state"] == STATE_NOT
    assert obj["stop_state"] == STOP_RESOLVED


def test_tier3_never_returns_not_duplicate_and_requires_all_requirements():
    obj = build_duplicate_object(
        policy_snapshot_id=_fake_id("p"),
        evidence_snapshot_id=_fake_id("e"),
        toolchain_manifest_id=_fake_id("t"),
        file_a_id=_fake_id("1"),
        file_b_id=_fake_id("2"),
        tier=TIER_3,
        tier3=Tier3Inputs(
            identity_resolved_both=True,
            same_canonical_identity=False,  # missing => UNKNOWN
            no_authoritative_conflicts=True,
            runtime_within_tolerance=True,
            independent_signals_met=True,
        ),
        identity_stop_state_a="RESOLVED",
        identity_stop_state_b="RESOLVED",
        identity_object_id=_fake_id("i"),
        cut_descriptor_id=_fake_id("c"),
        policy_lineage_compatible=True,
    )
    assert obj["state"] == STATE_UNK
    assert obj["stop_state"] == STOP_UNKNOWN
    assert obj["confidence"] == "NONE"
