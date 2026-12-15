# src/aletheia_forensis/quality/signals.py

from __future__ import annotations

from typing import Any, Dict, Optional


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


# ──────────────────────────────────────────────────────────────
# Visual signal extraction
# ──────────────────────────────────────────────────────────────

def extract_visual_signals(evidence_object) -> Dict[str, Any]:
    """
    Extract authoritative visual PQ signals from an EvidenceObject.

    Returns a dict with explicit presence / absence markers.
    No normalization, ranking, or scoring occurs here.
    """

    video = evidence_object.primary_video_stream

    if video is None:
        return {
            "primary_stream": _missing("no_primary_video_stream"),
        }

    signals: Dict[str, Any] = {
        "primary_stream": _present(
            codec=video.codec,
            width=video.width,
            height=video.height,
            pixel_format=video.pixel_format,
            bit_depth=video.bit_depth,
            color_space=video.color_space,
            color_transfer=video.color_transfer,
            color_primaries=video.color_primaries,
        )
    }

    # Structural / integrity defects
    if video.decode_errors is not None:
        signals["decode_errors"] = _present(
            count=video.decode_errors
        )
    else:
        signals["decode_errors"] = _missing("decode_error_probe_missing")

    if video.corruption_detected is not None:
        signals["corruption"] = _present(
            detected=bool(video.corruption_detected)
        )
    else:
        signals["corruption"] = _missing("corruption_probe_missing")

    return signals


# ──────────────────────────────────────────────────────────────
# Audio signal extraction (secondary)
# ──────────────────────────────────────────────────────────────

def extract_audio_signals(evidence_object) -> Dict[str, Any]:
    """
    Extract authoritative audio PQ signals from an EvidenceObject.

    Audio is secondary and must never override visual dominance.
    """

    audio = evidence_object.primary_audio_stream

    if audio is None:
        return {
            "primary_stream": _missing("no_primary_audio_stream"),
        }

    signals: Dict[str, Any] = {
        "primary_stream": _present(
            codec=audio.codec,
            channels=audio.channels,
            channel_layout=audio.channel_layout,
            sample_rate=audio.sample_rate,
            bit_depth=audio.bit_depth,
        )
    }

    # Integrity defects
    if audio.decode_errors is not None:
        signals["decode_errors"] = _present(
            count=audio.decode_errors
        )
    else:
        signals["decode_errors"] = _missing("decode_error_probe_missing")

    if audio.dropouts_detected is not None:
        signals["dropouts"] = _present(
            detected=bool(audio.dropouts_detected)
        )
    else:
        signals["dropouts"] = _missing("dropout_probe_missing")

    return signals
