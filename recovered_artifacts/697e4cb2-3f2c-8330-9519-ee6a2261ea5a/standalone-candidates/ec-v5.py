# Historical standalone artifact — src/aletheia_forensis/quality/ec.py

Conversation: 3b (697e4cb2-3f2c-8330-9519-ee6a2261ea5a)
Raw JSON message ID: b3521bd0-e1d4-4caa-aae2-7e722a15a2e6
Payload ordinal: 64
Original path: src/aletheia_forensis/quality/ec.py

Versioned historical candidate. Preserve separately; not current canonical implementation and not executed in this repository.

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Tuple

from .errors import PolicyPenaltyConfigError
from .signals import extract_visual_signals, extract_audio_signals


@dataclass(frozen=True)
class ECResult:
    ec: float
    penalties_applied: Tuple[Dict[str, Any], ...]


def _clamp01(x: float) -> float:
    if x < 0.0:
        return 0.0
    if x > 1.0:
        return 1.0
    return x


def _get_ec_penalties(policy_snapshot: Any) -> Dict[str, float]:
    if hasattr(policy_snapshot, "ec_penalties"):
        val = getattr(policy_snapshot, "ec_penalties")
        if isinstance(val, dict):
            return val

    if isinstance(policy_snapshot, dict) and "ec_penalties" in policy_snapshot:
        val = policy_snapshot["ec_penalties"]
        if isinstance(val, dict):
            return val

    raise PolicyPenaltyConfigError(
        "PolicySnapshot does not expose ec_penalties (expected .ec_penalties or ['ec_penalties'])."
    )


def compute_ec(*, evidence_object: Any, policy_snapshot: Any) -> ECResult:
    penalties = _get_ec_penalties(policy_snapshot)

    visual = extract_visual_signals(evidence_object)
    audio = extract_audio_signals(evidence_object)

    ec = 1.0
    applied: list[Dict[str, Any]] = []

    def apply(code: str, meta: Dict[str, Any]) -> None:
        nonlocal ec
        if code not in penalties:
            return
        p = float(penalties[code])
        ec = _clamp01(ec - p)
        applied.append({"code": code, "penalty": p, "meta": meta})

    # missing_primary_video_stream
    vps = visual.get("primary_stream", {})
    if not (isinstance(vps, dict) and vps.get("present", False)):
        apply(
            "missing_primary_video_stream",
            {"reason": vps.get("reason") if isinstance(vps, dict) else "unknown"},
        )

    # missing_video_decode_error_probe
    vdec = visual.get("decode_errors", {})
    if isinstance(vdec, dict) and not vdec.get("present", False):
        apply("missing_video_decode_error_probe", {"reason": vdec.get("reason")})

    # missing_video_corruption_probe
    vcorr = visual.get("corruption", {})
    if isinstance(vcorr, dict) and not vcorr.get("present", False):
        apply("missing_video_corruption_probe", {"reason": vcorr.get("reason")})

    # missing_primary_audio_stream
    aps = audio.get("primary_stream", {})
    if not (isinstance(aps, dict) and aps.get("present", False)):
        apply(
            "missing_primary_audio_stream",
            {"reason": aps.get("reason") if isinstance(aps, dict) else "unknown"},
        )

    # missing_audio_decode_error_probe
    adec = audio.get("decode_errors", {})
    if isinstance(adec, dict) and not adec.get("present", False):
        apply("missing_audio_decode_error_probe", {"reason": adec.get("reason")})

    # missing_audio_dropout_probe  (NEW IN STEP 10)
    adrop = audio.get("dropouts", {})
    if isinstance(adrop, dict) and not adrop.get("present", False):
        apply("missing_audio_dropout_probe", {"reason": adrop.get("reason")})

    return ECResult(ec=ec, penalties_applied=tuple(applied))
