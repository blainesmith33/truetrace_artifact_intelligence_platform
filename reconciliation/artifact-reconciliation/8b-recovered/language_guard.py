"""
Subsystem 8 — Advisory Intelligence Layer
Human-language authority leakage guard.

This module enforces that advisory text does NOT:
- assert certainty
- recommend actions
- rank outcomes
- imply decisions

This is intentionally conservative.
"""

from __future__ import annotations
from typing import Iterable

from aletheia_forensis.advisory.validate import F4_AuthorityLeakage


FORBIDDEN_PHRASES = {
    "most likely",
    "best version",
    "best copy",
    "should",
    "must choose",
    "recommend",
    "we recommend",
    "pick this",
    "select this",
    "winner is",
    "clearly",
    "definitive",
    "guaranteed",
}


def enforce_language_safety(text_blocks: Iterable[str]) -> None:
    """
    Scan advisory text blocks for forbidden language.
    """
    for text in text_blocks:
        lower = text.lower()
        for phrase in FORBIDDEN_PHRASES:
            if phrase in lower:
                raise F4_AuthorityLeakage(
                    f"Forbidden advisory language detected: '{phrase}'"
                )
