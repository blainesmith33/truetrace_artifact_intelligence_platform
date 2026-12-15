# Historical standalone artifact — src/aletheia_forensis/quality/ec.py

Conversation: 3b (697e4cb2-3f2c-8330-9519-ee6a2261ea5a)
Raw JSON message ID: 26d1690f-9074-4e88-9cde-67fb045c50bd
Payload ordinal: 13
Original path: src/aletheia_forensis/quality/ec.py

Versioned historical candidate. Preserve separately; not current canonical implementation and not executed in this repository.

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Tuple

from .errors import PolicyPenaltyConfigError
from .signals import extract_visual_signals, extract_audio_signals


@dataclass(frozen=True)
class ECResult:
    """
    Evidence Completeness (EC) result.

    - ec is a penalty-based confidence measure in [0.0, 1.0]
    - penalties_applied is explanatory only (policy-driven)
    """
    ec: float
    penalties_applied: Tuple[Dict[str, Any], ...]


def _clamp01(x: float) -> float:
    if x < 0.0:
        return 0.0
    if x > 1.0:
        return 1.0
    return x


def _get_ec_penalties(policy_snapshot: Any) -> Dict[str, float]:
    """
    EC penalties are policy-driven (LOCKED). No hardcoded penalties.

    Expected:
      - policy_snapshot.ec_penalties  (attribute), OR
      - policy_snapshot["ec_penalties"] (dict-like)
    """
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
    """
    Stepwise EC implementation:
    - Start ec at 1.0
    - Apply penalties (policy-driven) for:
        - missing_primary_video_stream
        - missing_video_decode_error_probe
        - missing_video_corruption_probe
        - missing_primary_audio_stream
        - missing_audio_decode_error_probe
    """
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

    # 1) Missing primary video stream
    vps = visual.get("primary_stream", {})
    missing_primary_video = not (isinstance(vps, dict) and vps.get("present", False))
    if missing_primary_video:
        apply(
            "missing_primary_video_stream",
            {"reason": vps.get("reason") if isinstance(vps, dict) else "unknown"},
        )

    # 2) Missing video decode error probe
    vdec = visual.get("decode_errors", {})
    missing_video_decode_probe = isinstance(vdec, dict) and not vdec.get("present", False)
    if missing_video_decode_probe:
        apply(
            "missing_video_decode_error_probe",
            {"reason": vdec.get("reason")},
        )

    # 3) Missing video corruption probe
    vcorr = visual.get("corruption", {})
    missing_video_corruption_probe = isinstance(vcorr, dict) and not vcorr.get("present", False)
    if missing_video_corruption_probe:
        apply(
            "missing_video_corruption_probe",
            {"reason": vcorr.get("reason")},
        )

    # 4) Missing primary audio stream
    aps = audio.get("primary_stream", {})
    missing_primary_audio = not (isinstance(aps, dict) and aps.get("present", False))
    if missing_primary_audio:
        apply(
            "missing_primary_audio_stream",
            {"reason": aps.get("reason") if isinstance(aps, dict) else "unknown"},
        )

    # 5) Missing audio decode error probe
    adec = audio.get("decode_errors", {})
    missing_audio_decode_probe = isinstance(adec, dict) and not adec.get("present", False)
    if missing_audio_decode_probe:
        apply(
            "missing_audio_decode_error_probe",
            {"reason": adec.get("reason")},
        )

    return ECResult(ec=ec, penalties_applied=tuple(applied))
