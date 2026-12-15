# Historical standalone artifact — src/aletheia_forensis/quality/compare.py

Conversation: 3b (697e4cb2-3f2c-8330-9519-ee6a2261ea5a)
Raw JSON message ID: 3f3d7efd-d250-45a3-930f-423565fe59db
Payload ordinal: 22
Original path: src/aletheia_forensis/quality/compare.py

Versioned historical candidate. Preserve separately; not current canonical implementation and not executed in this repository.

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

from .enums import PQLevel, ComparisonOutcome
from .pq import _pq_rank  # internal rank helper is deterministic


@dataclass(frozen=True)
class ComparableQuality:
    pq: PQLevel
    ec: float


def compare_quality(
    *,
    left: ComparableQuality,
    right: ComparableQuality,
) -> ComparisonOutcome:
    """
    Locked comparison rules:
    1) If PQ decisively different → higher PQ wins/loses
    2) If PQ equal or not comparable → higher EC wins
    3) If PQ and EC both equal → INDISTINGUISHABLE
    4) If evidence insufficient → UNKNOWN
    """
    # Evidence insufficient (locked): PQ UNKNOWN means not comparable
    if left.pq == PQLevel.UNKNOWN or right.pq == PQLevel.UNKNOWN:
        return ComparisonOutcome.UNKNOWN

    # 1) PQ decisively different
    lr = _pq_rank(left.pq)
    rr = _pq_rank(right.pq)
    if lr != rr:
        return ComparisonOutcome.WINNER if lr > rr else ComparisonOutcome.LOSER

    # 2) PQ equal → EC
    if left.ec > right.ec:
        return ComparisonOutcome.WINNER
    if left.ec < right.ec:
        return ComparisonOutcome.LOSER

    # 3) both equal
    return ComparisonOutcome.INDISTINGUISHABLE
