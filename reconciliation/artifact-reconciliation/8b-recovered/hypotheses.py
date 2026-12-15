"""
Subsystem 8 — Advisory Intelligence Layer
Multi-hypothesis formatting helpers.

This module enforces:
- explicit uncertainty
- parallel explanations
- no convergence to a single answer
"""

from __future__ import annotations
from typing import List

from aletheia_forensis.advisory.build import (
    AdvisorySection,
    AdvisorySectionBlock,
)


def build_hypotheses_section(
    *,
    section_id: str,
    title: str,
    hypotheses: List[str],
) -> AdvisorySection:
    if not hypotheses:
        raise ValueError("hypotheses must be non-empty")

    blocks = [
        AdvisorySectionBlock(
            kind="hypotheses",
            text=(
                "Multiple plausible explanations are presented below. "
                "No single hypothesis is endorsed."
            ),
        )
    ]

    for idx, h in enumerate(hypotheses, start=1):
        blocks.append(
            AdvisorySectionBlock(
                kind="hypotheses",
                text=f"Hypothesis {idx}: {h}",
            )
        )

    return AdvisorySection(
        section_id=section_id,
        title=title,
        local_stop_state="UNKNOWN",
        content=blocks,
    )
