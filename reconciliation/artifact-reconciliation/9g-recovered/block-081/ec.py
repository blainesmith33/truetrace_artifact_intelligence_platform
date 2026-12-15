from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping, Optional

from .errors import PolicyPenaltyConfigError


@dataclass(frozen=True)
class ECResult:
    ec: float
    reasons: tuple[str, ...]  # explanatory only; not authoritative evidence


def _get_ec_penalties(policy_snapshot: Any) -> Mapping[str, Any]:
    """
    EC penalties are policy-controlled.

    Test-required behavior:
      - If policy_snapshot is dict-like and missing 'ec_penalties' => HARD FAIL.
      - If policy_snapshot is object-like:
          - if it has .ec_penalties (even empty dict) => accept
          - if it lacks .ec_penalties => HARD FAIL

    If ec_penalties exists but is not a mapping => HARD FAIL.
    """
    penalties: Optional[Any] = None

    if isinstance(policy_snapshot, dict):
        if "ec_penalties" not in policy_snapshot:
            raise PolicyPenaltyConfigError(
                "PolicySnapshot missing required key 'ec_penalties'."
            )
        penalties = policy_snapshot.get("ec_penalties")
    else:
        if not hasattr(policy_snapshot, "ec_penalties"):
            raise PolicyPenaltyConfigError(
                "PolicySnapshot does not expose ec_penalties (expected .ec_penalties or ['ec_penalties'])."
            )
        penalties = getattr(policy_snapshot, "ec_penalties")

    if penalties is None:
        raise PolicyPenaltyConfigError("PolicySnapshot ec_penalties is null/None.")

    if not isinstance(penalties, Mapping):
        raise PolicyPenaltyConfigError(
            "PolicySnapshot ec_penalties must be a mapping when provided."
        )

    return penalties


def compute_ec(*, evidence_object: Any, policy_snapshot: Any) -> ECResult:
    """
    Compute EC as a numeric score in [0.0, 1.0], starting at 1.0 and subtracting
    configured penalties.

    Penalty codes supported (per tests):
      - missing_primary_video_stream
      - missing_video_decode_error_probe
      - missing_video_corruption_probe
      - missing_primary_audio_stream
      - missing_audio_decode_error_probe
      - missing_audio_dropout_probe
    """
    penalties = _get_ec_penalties(policy_snapshot)

    # Start perfect, subtract penalties.
    ec = 1.0
    reasons: list[str] = []

    def get_attr(obj: Any, name: str) -> Any:
        if isinstance(obj, dict):
            return obj.get(name)
        return getattr(obj, name, None)

    video = get_attr(evidence_object, "primary_video_stream")
    audio = get_attr(evidence_object, "primary_audio_stream")

    def apply(code: str, condition: bool) -> None:
        nonlocal ec
        if not condition:
            return
        if code not in penalties:
            return
        try:
            w = float(penalties[code])
        except Exception:
            raise PolicyPenaltyConfigError(
                f"ec_penalties values must be float-like, bad value for '{code}': {penalties[code]!r}"
            )
        ec -= w
        reasons.append(code)

    # Video penalties
    apply("missing_primary_video_stream", video is None)

    if video is not None:
        apply("missing_video_decode_error_probe", get_attr(video, "decode_errors") is None)
        apply("missing_video_corruption_probe", get_attr(video, "corruption_detected") is None)

    # Audio penalties
    apply("missing_primary_audio_stream", audio is None)

    if audio is not None:
        apply("missing_audio_decode_error_probe", get_attr(audio, "decode_errors") is None)
        apply("missing_audio_dropout_probe", get_attr(audio, "dropouts_detected") is None)

    # Clamp into [0.0, 1.0] deterministically
    if ec < 0.0:
        ec = 0.0
    if ec > 1.0:
        ec = 1.0

    return ECResult(ec=float(ec), reasons=tuple(reasons))
