# src/aletheia_forensis/quality/signals.py

from __future__ import annotations

from typing import Any, Dict


# ──────────────────────────────────────────────────────────────
# Helpers
# ──────────────────────────────────────────────────────────────

def _missing(reason: str) -> Dict[str, Any]:
    return {
        "present": False,
        "reason": reason,
    }


def _present(**fields: Any) -> Dict[str, Any]:
    d = {"present": True}
    d.update(fields)
    return d


def _get_field(obj: Any, name: str) -> Any:
    """
    EvidenceObjects may be:
      - dict-like (canonical JSON artifacts)
      - object-like (dataclass / SimpleNamespace / rich model)

    This helper keeps signal extraction permissive for dev harnesses while
    remaining strictly read-only (no inference).
    """
    if isinstance(obj, dict):
        return obj.get(name)
    return getattr(obj, name, None)


def _get_stream_field(stream: Any, name: str) -> Any:
    if stream is None:
        return None
    if isinstance(stream, dict):
        return stream.get(name)
    return getattr(stream, name, None)


# ──────────────────────────────────────────────────────────────
# Visual signal extraction
# ──────────────────────────────────────────────────────────────

def extract_visual_signals(evidence_object: Any) -> Dict[str, Any]:
    """
    Extract authoritative visual PQ signals from an EvidenceObject.

    Returns a dict with explicit presence / absence markers.
    No normalization, ranking, or scoring occurs here.

    IMPORTANT:
    - If the EvidenceObject does not carry stream metadata (minimal EvidenceObject),
      this must return "present: False" markers rather than raising.
    """
    video = _get_field(evidence_object, "primary_video_stream")

    if video is None:
        return {
            "primary_stream": _missing("no_primary_video_stream"),
        }

    signals: Dict[str, Any] = {
        "primary_stream": _present(
            codec=_get_stream_field(video, "codec"),
            width=_get_stream_field(video, "width"),
            height=_get_stream_field(video, "height"),
            pixel_format=_get_stream_field(video, "pixel_format"),
            bit_depth=_get_stream_field(video, "bit_depth"),
            color_space=_get_stream_field(video, "color_space"),
            color_transfer=_get_stream_field(video, "color_transfer"),
            color_primaries=_get_stream_field(video, "color_primaries"),
        )
    }

    # Structural / integrity defects
    decode_errors = _get_stream_field(video, "decode_errors")
    if decode_errors is not None:
        signals["decode_errors"] = _present(count=decode_errors)
    else:
        signals["decode_errors"] = _missing("decode_error_probe_missing")

    corruption_detected = _get_stream_field(video, "corruption_detected")
    if corruption_detected is not None:
        signals["corruption"] = _present(detected=bool(corruption_detected))
    else:
        signals["corruption"] = _missing("corruption_probe_missing")

    return signals


# ──────────────────────────────────────────────────────────────
# Audio signal extraction (secondary)
# ──────────────────────────────────────────────────────────────

def extract_audio_signals(evidence_object: Any) -> Dict[str, Any]:
    """
    Extract authoritative audio PQ signals from an EvidenceObject.

    Audio is secondary and must never override visual dominance.

    IMPORTANT:
    - If the EvidenceObject does not carry stream metadata (minimal EvidenceObject),
      this must return "present: False" markers rather than raising.
    """
    audio = _get_field(evidence_object, "primary_audio_stream")

    if audio is None:
        return {
            "primary_stream": _missing("no_primary_audio_stream"),
        }

    signals: Dict[str, Any] = {
        "primary_stream": _present(
            codec=_get_stream_field(audio, "codec"),
            channels=_get_stream_field(audio, "channels"),
            channel_layout=_get_stream_field(audio, "channel_layout"),
            sample_rate=_get_stream_field(audio, "sample_rate"),
            bit_depth=_get_stream_field(audio, "bit_depth"),
        )
    }

    # Integrity defects
    decode_errors = _get_stream_field(audio, "decode_errors")
    if decode_errors is not None:
        signals["decode_errors"] = _present(count=decode_errors)
    else:
        signals["decode_errors"] = _missing("decode_error_probe_missing")

    dropouts_detected = _get_stream_field(audio, "dropouts_detected")
    if dropouts_detected is not None:
        signals["dropouts"] = _present(detected=bool(dropouts_detected))
    else:
        signals["dropouts"] = _missing("dropout_probe_missing")

    return signals
