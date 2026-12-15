# Historical standalone artifact — src/aletheia_forensis/dev_smoke_quality.py

Conversation: 3b (697e4cb2-3f2c-8330-9519-ee6a2261ea5a)
Raw JSON message ID: 631a0488-5d2b-4c45-b64a-fefc61251bf0
Payload ordinal: 37
Original path: src/aletheia_forensis/dev_smoke_quality.py

Versioned historical candidate. Preserve separately; not current canonical implementation and not executed in this repository.

from __future__ import annotations

from aletheia_forensis.quality.build import build_quality_object
from aletheia_forensis.quality.schema import QUALITY_SCHEMA_VERSION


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


class _FakePolicy:
    def __init__(self):
        self.ec_penalties = {
            # safe defaults for smoke: include keys but zero them
            "missing_primary_video_stream": 0.0,
            "missing_video_decode_error_probe": 0.0,
            "missing_video_corruption_probe": 0.0,
            "missing_primary_audio_stream": 0.0,
            "missing_audio_decode_error_probe": 0.0,
            "missing_audio_dropout_probe": 0.0,
        }


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def main() -> None:
    ev = _FakeEvidence()
    policy = _FakePolicy()

    determinism = {
        "schema_version": QUALITY_SCHEMA_VERSION,
        "evidence_snapshot_id": _fake_id("e"),
        "policy_snapshot_id": _fake_id("p"),
        "extractor_binary_hash": _fake_id("b"),
        "extractor_config_hash": _fake_id("c"),
    }

    qo = build_quality_object(
        evidence_object=ev,
        evidence_object_id=_fake_id("a"),
        evidence_snapshot_id=determinism["evidence_snapshot_id"],
        policy_snapshot_id=determinism["policy_snapshot_id"],
        policy_snapshot=policy,
        prior_pq=None,
        comparison_outcome=None,
        determinism_envelope=determinism,
    )

    print("SMOKE_OK")
    print("quality_object_id:", qo.quality_object_id)
    print("pq:", qo.pq.value)
    print("ec:", qo.ec)
    print("safety_disposition:", qo.safety_disposition.value)


if __name__ == "__main__":
    main()
