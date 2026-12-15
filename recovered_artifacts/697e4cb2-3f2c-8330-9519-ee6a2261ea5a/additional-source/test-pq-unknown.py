from __future__ import annotations

from aletheia_forensis.quality.pq import derive_pq
from aletheia_forensis.quality.enums import PQLevel


class _FakeEvidence:
    def __init__(self):
        self.primary_video_stream = None  # minimum visual evidence not met
        self.primary_audio_stream = None


def test_pq_unknown_when_minimum_visual_evidence_missing():
    ev = _FakeEvidence()
    policy = {}

    r = derive_pq(evidence_object=ev, policy_snapshot=policy, prior_pq=None)

    assert r.pq == PQLevel.UNKNOWN
