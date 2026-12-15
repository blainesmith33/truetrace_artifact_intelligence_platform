from __future__ import annotations

import pytest

from aletheia_forensis.quality.ec import compute_ec
from aletheia_forensis.quality.errors import PolicyPenaltyConfigError


class _FakeVideo:
    def __init__(self, *, present: bool):
        if present:
            # minimal fields required by extract_visual_signals
            self.codec = "h264"
            self.width = 1920
            self.height = 1080
            self.pixel_format = "yuv420p"
            self.bit_depth = 8
            self.color_space = None
            self.color_transfer = None
            self.color_primaries = None
            self.decode_errors = None
            self.corruption_detected = None
        else:
            # evidence_object.primary_video_stream == None triggers missing
            pass


class _FakeEvidence:
    def __init__(self, *, has_video: bool):
        self.primary_video_stream = _FakeVideo(present=True) if has_video else None
        self.primary_audio_stream = None  # not used in EC min


class _PolicyAttr:
    def __init__(self, penalties):
        self.ec_penalties = penalties


def test_ec_applies_missing_primary_video_stream_penalty_when_configured():
    ev = _FakeEvidence(has_video=False)
    policy = _PolicyAttr({"missing_primary_video_stream": 0.25})

    r = compute_ec(evidence_object=ev, policy_snapshot=policy)

    assert r.ec == 0.75
    assert len(r.penalties_applied) == 1
    assert r.penalties_applied[0]["code"] == "missing_primary_video_stream"


def test_ec_does_not_apply_penalty_if_policy_omits_code():
    ev = _FakeEvidence(has_video=False)
    policy = _PolicyAttr({})  # no penalty for this code

    r = compute_ec(evidence_object=ev, policy_snapshot=policy)

    assert r.ec == 1.0
    assert r.penalties_applied == ()


def test_ec_hard_stops_if_policy_has_no_ec_penalties():
    ev = _FakeEvidence(has_video=False)
    policy = {}  # dict-like but missing ec_penalties

    with pytest.raises(PolicyPenaltyConfigError):
        compute_ec(evidence_object=ev, policy_snapshot=policy)
