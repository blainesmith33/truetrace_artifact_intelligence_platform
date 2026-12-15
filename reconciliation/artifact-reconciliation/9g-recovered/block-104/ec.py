from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Mapping, Optional, Tuple

from .errors import PolicyPenaltyConfigError


@dataclass(frozen=True)
class ECResult:
    # EC is a normalized cost score in [0.0, 1.0], where 1.0 is best (no penalties).
    ec: float
    penalties_applied: Tuple[Dict[str, Any], ...]
    reasons: Tuple[str, ...]  # explanatory only


def _as_mapping(x: Any) -> Optional[Mapping[str, Any]]:
    return x if isinstance(x, Mapping) else None


def _get_ec_penalties(policy_snapshot: Any) -> Mapping[str, Any]:
    """
    Accept ec_penalties in these locations:

      - policy_snapshot.ec_penalties  (object-like)
      - policy_snapshot["ec_penalties"]  (dict-like legacy)
      - policy_snapshot["policy"]["ec_penalties"]  (PolicySnapshotRecord shape)

    Missing => hard-fail (EC is policy-defined).
    """
    penalties: Optional[Any] = None

    # dict-like record
    if isinstance(policy_snapshot, dict):
        if "ec_penalties" in policy_snapshot:
            penalties = policy_snapshot.get("ec_penalties")
        else:
            pol = policy_snapshot.get("policy")
            if isinstance(pol, dict) and "ec_penalties" in pol:
                penalties = pol.get("ec_penalties")
    else:
        # object-like
        penalties = getattr(policy_snapshot, "ec_penalties", None)

    if penalties is None:
        raise PolicyPenaltyConfigError("PolicySnapshot missing required key 'ec_penalties'.")

    m = _as_mapping(penalties)
    if m is None:
        raise PolicyPenaltyConfigError("PolicySnapshot ec_penalties must be a mapping.")
    return m


def compute_ec(*, evidence_object: Any, policy_snapshot: Any) -> ECResult:
    """
    Compute EC (Edit/Correction cost) from authoritative EvidenceObject facts,
    using only policy-provided penalty weights.

    EC starts at 1.0 and subtracts configured penalties when the corresponding
    missing/unknown evidence condition is true. Clamped to [0.0, 1.0].
    """
    penalties = _get_ec_penalties(policy_snapshot)

    def get_attr(obj: Any, name: str) -> Any:
        if isinstance(obj, dict):
            return obj.get(name)
        return getattr(obj, name, None)

    ec = 1.0
    applied: list[Dict[str, Any]] = []
    reasons: list[str] = []

    def apply(code: str, condition: bool) -> None:
        nonlocal ec
        if not condition:
            return
        if code not in penalties:
            return
        w = penalties.get(code)
        try:
            weight = float(w)
        except Exception as e:
            raise PolicyPenaltyConfigError(
                f"ec_penalties value for '{code}' must be float-like, got {w!r}"
            ) from e
        ec = max(0.0, ec - weight)
        applied.append({"code": code, "weight": weight})
        reasons.append(f"penalty_applied:{code}")

    video = get_attr(evidence_object, "primary_video_stream")
    audio = get_attr(evidence_object, "primary_audio_stream")

    apply("missing_primary_video_stream", video is None)

    if video is not None:
        apply("missing_video_decode_error_probe", get_attr(video, "decode_errors") is None)
        apply("missing_video_corruption_probe", get_attr(video, "corruption_detected") is None)

    apply("missing_primary_audio_stream", audio is None)

    if audio is not None:
        apply("missing_audio_decode_error_probe", get_attr(audio, "decode_errors") is None)
        apply("missing_audio_dropout_probe", get_attr(audio, "dropouts_detected") is None)

    return ECResult(ec=float(ec), penalties_applied=tuple(applied), reasons=tuple(reasons))
