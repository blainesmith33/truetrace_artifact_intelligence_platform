from __future__ import annotations

import pytest

from aletheia_forensis.quality.pq import derive_pq
from aletheia_forensis.quality.enums import PQLevel
from aletheia_forensis.quality.errors import PQMonotonicityViolation


class _FakeVideo:
    def __init__(self):
        # Force LOW by making resolution very small but still "minimum evidence met"
        self.codec = "h264"
        self.width = 640
        self.height = 360
        self.pixel_format = "yuv420p"
        self.bit_depth = 8
        self.color_space = None
        self.color_transfer = None
        self.color_primaries = None
        self.decode_errors = 0
        self.corruption_detected = False


class _FakeEvidence:
    def __init__(self):
        self.primary_video_stream = _FakeVideo()
        self.primary_audio_stream = None


def test_pq_monotonicity_violation_hard_stops_on_downgrade_attempt():
    ev = _FakeEvidence()
    policy = {}  # policy is unused by derive_pq (signature consistency only)

    with pytest.raises(PQMonotonicityViolation):
        derive_pq(
            evidence_object=ev,
            policy_snapshot=policy,
            prior_pq=PQLevel.HIGH,
        )
