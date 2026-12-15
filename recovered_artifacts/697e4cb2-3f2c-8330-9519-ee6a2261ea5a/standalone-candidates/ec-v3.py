# Historical standalone artifact — src/aletheia_forensis/quality/ec.py

Conversation: 3b (697e4cb2-3f2c-8330-9519-ee6a2261ea5a)
Raw JSON message ID: 3f3d7efd-d250-45a3-930f-423565fe59db
Payload ordinal: 21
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
    penalties_applied: Tuple[Dict[str, Any], ...]  # explanatory only; policy-driven


def _clamp01(x: float) -> float:
    if x < 0.0:
        return 0.0
    if x > 1.0:
        return 1.0
    return x


def _get_ec_penalties_from_policy(policy_snapshot: Any) -> Dict[str, float]:
    """
    Policy-driven penalty table retrieval.

    This function is intentionally strict:
    - If policy doesn't expose penalties, we hard-stop.
    - No defaults are permitted (locked governance).
    """
    # Preferred: policy_snapshot.ec_penalties (dict[str, float])
    if hasattr(policy_snapshot, "ec_penalties"):
        val = getattr(policy_snapshot, "ec_penalties")
        if isinstance(val, dict):
            return val

    # Alternative: policy_snapshot.get("ec_penalties") if it's dict-like
    if isinstance(policy_snapshot, dict) and "ec_penalties" in policy_snapshot:
        val = policy_snapshot["ec_penalties"]
        if isinstance(val, dict):
            return val

    raise PolicyPenaltyConfigError(
        "PolicySnapshot does not expose EC penalties (expected .ec_penalties or ['ec_penalties'])."
    )


def compute_ec(
    *,
    evidence_object: Any,
    policy_snapshot: Any,
) -> ECResult:
    """
    Evidence Completeness (EC):
    - Starts at 1.0
    - Applies ONLY policy-defined penalties for missing/ambiguous/unreadable evidence
    - Penalizes: missing probes, missing primary streams, missing defect probes, ambiguity markers
    """
    penalties = _get_ec_penalties_from_policy(policy_snapshot)

    visual = extract_visual_signals(evidence_object)
    audio = extract_audio_signals(evidence_object)

    applied: list[Dict[str, Any]] = []
    ec = 1.0

    def apply(code: str, meta: Dict[str, Any] | None = None) -> None:
        nonlocal ec
        if code not in penalties:
            # If policy omits a code, we treat it as "no penalty" (policy choice).
            return
        p = float(penalties[code])
        ec = _clamp01(ec - p)
        item = {"code": code, "penalty": p}
        if meta:
            item["meta"] = meta
        applied.append(item)

    # Visual primary stream missing
    vps = visual.get("primary_stream", {})
    if not isinstance(vps, dict) or not vps.get("present", False):
        apply("missing_primary_video_stream", {"reason": vps.get("reason") if isinstance(vps, dict) else "unknown"})

    # Visual defect probes missing
    vdec = visual.get("decode_errors", {})
    if isinstance(vdec, dict) and not vdec.get("present", False):
        apply("missing_video_decode_error_probe", {"reason": vdec.get("reason")})

    vcorr = visual.get("corruption", {})
    if isinstance(vcorr, dict) and not vcorr.get("present", False):
        apply("missing_video_corruption_probe", {"reason": vcorr.get("reason")})

    # Audio primary stream missing (secondary, but still completeness)
    aps = audio.get("primary_stream", {})
    if not isinstance(aps, dict) or not aps.get("present", False):
        apply("missing_primary_audio_stream", {"reason": aps.get("reason") if isinstance(aps, dict) else "unknown"})

    # Audio defect probes missing
    adec = audio.get("decode_errors", {})
    if isinstance(adec, dict) and not adec.get("present", False):
        apply("missing_audio_decode_error_probe", {"reason": adec.get("reason")})

    adrop = audio.get("dropouts", {})
    if isinstance(adrop, dict) and not adrop.get("present", False):
        apply("missing_audio_dropout_probe", {"reason": adrop.get("reason")})

    return ECResult(ec=ec, penalties_applied=tuple(applied))
