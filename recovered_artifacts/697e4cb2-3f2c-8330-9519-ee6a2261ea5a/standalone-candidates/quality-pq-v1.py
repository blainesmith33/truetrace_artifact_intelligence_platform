# Historical standalone artifact — src/aletheia_forensis/quality/pq.py

Conversation: 3b (697e4cb2-3f2c-8330-9519-ee6a2261ea5a)
Raw JSON message ID: 43dd31fa-fca3-4a68-8cef-8486dc2b6dc1
Payload ordinal: 23
Original path: src/aletheia_forensis/quality/pq.py

Versioned historical candidate. Preserve separately; not current canonical implementation and not executed in this repository.

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Optional

from .enums import PQLevel
from .errors import PQMonotonicityViolation
from .signals import extract_visual_signals, extract_audio_signals


@dataclass(frozen=True)
class PQResult:
    pq: PQLevel
    reasons: tuple[str, ...]  # explanatory only; not authoritative evidence


def _pq_rank(pq: PQLevel) -> int:
    # Higher is better
    return {
        PQLevel.UNKNOWN: 0,
        PQLevel.LOW: 1,
        PQLevel.MEDIUM: 2,
        PQLevel.HIGH: 3,
    }[pq]


def _has_minimum_visual_evidence(v: Dict[str, Any]) -> bool:
    """
    Minimum evidence required per locked spec:
    - primary video stream must be present
    - resolution must be known (width/height)
    - bit depth / transfer info is desirable but not required unless policy says so
      (policy-gating not implemented here; this is purely structural minimum)
    """
    ps = v.get("primary_stream")
    if not isinstance(ps, dict) or not ps.get("present", False):
        return False

    # Require basic resolution
    width = ps.get("width")
    height = ps.get("height")
    if width is None or height is None:
        return False

    return True


def _derive_visual_pq(v: Dict[str, Any]) -> PQLevel:
    """
    Visual dominates.
    Ordinal classification using only authoritative stream facts.
    This implementation is intentionally conservative:
    - UNKNOWN if minimum evidence not met
    - LOW/MEDIUM/HIGH based on resolution + major fidelity indicators when present
    """
    if not _has_minimum_visual_evidence(v):
        return PQLevel.UNKNOWN

    ps = v["primary_stream"]
    width = int(ps["width"])
    height = int(ps["height"])

    # Structural/integrity defects: if corruption detected True, force LOW.
    corr = v.get("corruption")
    if isinstance(corr, dict) and corr.get("present", False) and corr.get("detected", False):
        return PQLevel.LOW

    dec = v.get("decode_errors")
    if isinstance(dec, dict) and dec.get("present", False):
        # If decode errors are present and nonzero, treat as LOW (observable defect).
        try:
            if int(dec.get("count", 0)) > 0:
                return PQLevel.LOW
        except Exception:
            # If count is unreadable, do not guess; fall through.
            pass

    # Resolution buckets (authoritative, objective)
    # Note: These are not "source labels"—just pixel dimensions.
    pixels = width * height

    # Conservative thresholds:
    # - >= ~8.0MP (e.g., 3840x2160) => candidate HIGH
    # - >= ~2.0MP (e.g., 1920x1080) => candidate MEDIUM
    # - otherwise LOW
    if pixels >= 7_900_000:
        base = PQLevel.HIGH
    elif pixels >= 2_000_000:
        base = PQLevel.MEDIUM
    else:
        base = PQLevel.LOW

    # If we can authoritatively see high fidelity characteristics, we keep base.
    # If we can authoritatively see *reduced* fidelity characteristics, we may cap.
    bit_depth = ps.get("bit_depth")
    if bit_depth is not None:
        try:
            bd = int(bit_depth)
            # Very low bit depth is a strong objective downgrade signal.
            if bd <= 8 and base == PQLevel.HIGH:
                base = PQLevel.MEDIUM
        except Exception:
            pass

    return base


def derive_pq(
    *,
    evidence_object: Any,
    policy_snapshot: Any,
    prior_pq: Optional[PQLevel] = None,
) -> PQResult:
    """
    Derive Playback Quality (PQ) from authoritative evidence only.

    - Visual dominates audio.
    - If minimum evidence insufficient => PQ.UNKNOWN.
    - Enforce monotonicity: any downgrade attempt => HARD_STOP.
    """
    # NOTE: policy_snapshot is accepted for signature consistency,
    # but PQ derivation here is not policy-tunable (locked).
    _ = policy_snapshot

    visual = extract_visual_signals(evidence_object)
    audio = extract_audio_signals(evidence_object)  # extracted but not used to override visual

    visual_pq = _derive_visual_pq(visual)

    # Audio is secondary; it can only provide *supporting reasons*,
    # never raise PQ above visual-determined bucket.
    pq = visual_pq

    reasons: list[str] = []
    if pq == PQLevel.UNKNOWN:
        reasons.append("minimum_visual_evidence_not_met")
    else:
        reasons.append(f"visual_bucket:{pq.value}")

    # Monotonicity enforcement
    if prior_pq is not None and _pq_rank(pq) < _pq_rank(prior_pq):
        raise PQMonotonicityViolation(prior=prior_pq.value, attempted=pq.value)

    return PQResult(pq=pq, reasons=tuple(reasons))
