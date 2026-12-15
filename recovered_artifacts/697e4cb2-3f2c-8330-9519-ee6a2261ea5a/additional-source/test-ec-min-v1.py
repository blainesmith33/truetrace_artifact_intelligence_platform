from __future__ import annotations

import pytest

from aletheia_forensis.quality.ec import compute_ec
from aletheia_forensis.quality.errors import PolicyPenaltyConfigError


class _FakeVideo:
    def __init__(self):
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


class _FakeAudio:
    def __init__(self):
        # minimal fields required by extract_audio_signals
        self.codec = "aac"
        self.channels = 2
        self.channel_layout = "stereo"
        self.sample_rate = 48000
        self.bit_depth = 16
        self.decode_errors = None
        self.dropouts_detected = None


class _FakeEvidence:
    def __init__(self, *, has_video: bool, has_audio: bool):
        self.primary_video_stream = _FakeVideo() if has_video else None
        self.primary_audio_stream = _FakeAudio() if has_audio else None


class _PolicyAttr:
    def __init__(self, penalties):
        self.ec_penalties = penalties


def test_ec_applies_missing_primary_video_stream_penalty_when_configured():
    ev = _FakeEvidence(has_video=False, has_audio=False)
    policy = _PolicyAttr({"missing_primary_video_stream": 0.25})

    r = compute_ec(evidence_object=ev, policy_snapshot=policy)

    assert r.ec == 0.75
    assert len(r.penalties_applied) == 1
    assert r.penalties_applied[0]["code"] == "missing_primary_video_stream"


def test_ec_does_not_apply_penalty_if_policy_omits_code():
    ev = _FakeEvidence(has_video=False, has_audio=False)
    policy = _PolicyAttr({})  # no penalty for this code

    r = compute_ec(evidence_object=ev, policy_snapshot=policy)

    assert r.ec == 1.0
    assert r.penalties_applied == ()


def test_ec_hard_stops_if_policy_has_no_ec_penalties():
    ev = _FakeEvidence(has_video=False, has_audio=False)
    policy = {}  # dict-like but missing ec_penalties

    with pytest.raises(PolicyPenaltyConfigError):
        compute_ec(evidence_object=ev, policy_snapshot=policy)


def test_ec_applies_missing_video_decode_error_probe_penalty_when_configured():
    # has video stream, but decode_errors probe missing (FakeVideo.decode_errors=None)
    ev = _FakeEvidence(has_video=True, has_audio=False)
    policy = _PolicyAttr({"missing_video_decode_error_probe": 0.10})

    r = compute_ec(evidence_object=ev, policy_snapshot=policy)

    assert r.ec == 0.90
    assert len(r.penalties_applied) == 1
    assert r.penalties_applied[0]["code"] == "missing_video_decode_error_probe"


def test_ec_applies_missing_video_corruption_probe_penalty_when_configured():
    # has video stream, but corruption probe missing (FakeVideo.corruption_detected=None)
    ev = _FakeEvidence(has_video=True, has_audio=False)
    policy = _PolicyAttr({"missing_video_corruption_probe": 0.10})

    r = compute_ec(evidence_object=ev, policy_snapshot=policy)

    assert r.ec == 0.90
    assert len(r.penalties_applied) == 1
    assert r.penalties_applied[0]["code"] == "missing_video_corruption_probe"


def test_ec_applies_missing_primary_audio_stream_penalty_when_configured():
    ev = _FakeEvidence(has_video=True, has_audio=False)  # no audio stream
    policy = _PolicyAttr({"missing_primary_audio_stream": 0.20})

    r = compute_ec(evidence_object=ev, policy_snapshot=policy)

    assert r.ec == 0.80
    assert len(r.penalties_applied) == 1
    assert r.penalties_applied[0]["code"] == "missing_primary_audio_stream"


def test_ec_applies_missing_audio_decode_error_probe_penalty_when_configured():
    # audio stream exists, but decode_errors probe missing (FakeAudio.decode_errors=None)
    ev = _FakeEvidence(has_video=True, has_audio=True)
    policy = _PolicyAttr({"missing_audio_decode_error_probe": 0.15})

    r = compute_ec(evidence_object=ev, policy_snapshot=policy)

    assert r.ec == 0.85
    assert len(r.penalties_applied) == 1
    assert r.penalties_applied[0]["code"] == "missing_audio_decode_error_probe"
