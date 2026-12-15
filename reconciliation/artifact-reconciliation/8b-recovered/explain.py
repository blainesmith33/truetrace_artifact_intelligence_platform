"""
Subsystem 8 — Advisory Intelligence Layer
Explanation-only adapters over authoritative artifacts.

This module:
- READS authoritative objects
- EXPLAINS outcomes
- NEVER computes, ranks, selects, or decides
"""

from __future__ import annotations
from typing import Dict, Any, List

from aletheia_forensis.advisory.build import (
    AdvisorySection,
    AdvisorySectionBlock,
)


def explain_identity(identity_obj: Dict[str, Any]) -> AdvisorySection:
    """
    Explain identity resolution outcome.

    identity_obj is assumed FINAL and authoritative.
    """
    stop_state = identity_obj["stop_state"]

    blocks = [
        AdvisorySectionBlock(
            kind="summary",
            text=(
                "Identity resolution has completed under authoritative rules. "
                "This section explains the outcome without re-evaluating it."
            ),
            citations=[identity_obj["identity_object_id"]],
        )
    ]

    if stop_state != "RESOLVED":
        blocks.append(
            AdvisorySectionBlock(
                kind="warnings",
                text=(
                    "Identity resolution did not reach RESOLVED. "
                    "No advisory conclusion can be drawn beyond restating the state."
                ),
            )
        )

    return AdvisorySection(
        section_id="identity_explanation",
        title="Identity Resolution Explanation",
        local_stop_state=stop_state,
        content=blocks,
    )


def explain_quality(quality_obj: Dict[str, Any]) -> AdvisorySection:
    """
    Explain quality assessment outcome.

    This function MUST NOT recompute PQ/EC.
    It may only restate Subsystem 3 conclusions.
    """
    stop_state = quality_obj["stop_state"]

    blocks: List[AdvisorySectionBlock] = [
        AdvisorySectionBlock(
            kind="summary",
            text=(
                "Quality assessment results are summarized below. "
                "All numeric values and rankings originate from Subsystem 3."
            ),
            citations=[quality_obj["quality_object_id"]],
        )
    ]

    if stop_state == "RESOLVED":
        blocks.append(
            AdvisorySectionBlock(
                kind="explanation",
                text=(
                    "The winning version was determined by objective playback quality "
                    "metrics (PQ/EC) under locked policy rules."
                ),
            )
        )
    else:
        blocks.append(
            AdvisorySectionBlock(
                kind="hypotheses",
                text=(
                    "Quality assessment did not fully resolve. "
                    "Additional authoritative evidence may be required "
                    "to distinguish versions."
                ),
            )
        )

    return AdvisorySection(
        section_id="quality_explanation",
        title="Quality Assessment Explanation",
        local_stop_state=stop_state,
        content=blocks,
    )


def suggest_next_probes(reason: str) -> AdvisorySection:
    """
    Suggest human-directed probes ONLY.

    This does NOT recommend actions or plans.
    """
    return AdvisorySection(
        section_id="next_probes",
        title="Suggested Next Probes (Non-Binding)",
        local_stop_state="UNKNOWN_PENDING",
        content=[
            AdvisorySectionBlock(
                kind="next_probes",
                text=reason,
            )
        ],
    )
