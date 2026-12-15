# Historical standalone artifact — src/aletheia_forensis/tests/test_quality_build_min.py

Conversation: 3b (697e4cb2-3f2c-8330-9519-ee6a2261ea5a)
Raw JSON message ID: b2813b1a-0bb3-48b9-a71c-a95d6185d560
Payload ordinal: 62
Original path: src/aletheia_forensis/tests/test_quality_build_min.py

Versioned historical candidate. Preserve separately; not current canonical implementation and not executed in this repository.

from __future__ import annotations

from aletheia_forensis.quality.build import build_quality_object
from aletheia_forensis.quality.enums import PQLevel, SafetyDisposition
from aletheia_forensis.quality.errors import PolicyPenaltyConfigError


class _FakeVideo:
    def __init__(self):
        self.codec = "h264"
        self.width = 1920
        self.height = 1080
        self.pixel_format = "yuv420p"
        self.bit_depth = 8
        self.color_space = None
        self.color_transfer = None
        self.color_primaries = None
        self.decode_errors = 0
        self.corruption_detected = False


class _FakeAudio:
    def __init__(self):
        self.codec = "aac"
        self.channels = 2
        self.channel_layout = "stereo"
        self.sample_rate = 48000
        self.bit_depth = 16
        self.decode_errors = 0
        self.dropouts_detected = False


class _FakeEvidence:
    def __init__(self):
        self.primary_video_stream = _FakeVideo()
        self.primary_audio_stream = _FakeAudio()


class _PolicyAttr:
    def __init__(self, penalties):
        self.ec_penalties = penalties


def test_build_quality_object_sets_evidence_ids_and_is_deterministic():
    ev = _FakeEvidence()
    policy = _PolicyAttr({})  # no penalties applied
    determinism = {
        "schema_version": "QualityObjectSchema:1",
        "evidence_snapshot_id": "blake3:" + ("e" * 64),
        "policy_snapshot_id": "blake3:" + ("p" * 64),
        "extractor_binary_hash": "blake3:" + ("b" * 64),
        "extractor_config_hash": "blake3:" + ("c" * 64),
    }

    q1 = build_quality_object(
        evidence_object=ev,
        evidence_object_id="blake3:" + ("a" * 64),
        evidence_snapshot_id=determinism["evidence_snapshot_id"],
        policy_snapshot_id=determinism["policy_snapshot_id"],
        policy_snapshot=policy,
        prior_pq=None,
        comparison_outcome=None,
        determinism_envelope=determinism,
    )
    q2 = build_quality_object(
        evidence_object=ev,
        evidence_object_id="blake3:" + ("a" * 64),
        evidence_snapshot_id=determinism["evidence_snapshot_id"],
        policy_snapshot_id=determinism["policy_snapshot_id"],
        policy_snapshot=policy,
        prior_pq=None,
        comparison_outcome=None,
        determinism_envelope=determinism,
    )

    assert q1.evidence_ids == (("blake3:" + ("a" * 64)),)
    assert q2.evidence_ids == (("blake3:" + ("a" * 64)),)

    # Deterministic ID for identical inputs
    assert q1.quality_object_id == q2.quality_object_id

    # With video present and resolution known, PQ should not be UNKNOWN
    assert q1.pq != PQLevel.UNKNOWN

    # Single-object builder: SAFE unless PQ UNKNOWN
    assert q1.safety_disposition == SafetyDisposition.SAFE_FOR_ACTION
