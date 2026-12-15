"""
Subsystem 8 — Advisory Intelligence Layer
Inert runner shim.

This module MUST NOT:
- modify authoritative objects
- influence stop-states
- affect plans, approvals, or outputs

It may only observe finalized authoritative artifacts
and emit AdvisoryPacket(s) for human review.
"""

from __future__ import annotations
from typing import Optional, Dict, Any

from aletheia_forensis.advisory.config import AdvisoryConfig


def maybe_run_advisory(
    *,
    config: AdvisoryConfig,
    authoritative_state: Dict[str, Any],
) -> Optional[Dict[str, Any]]:
    """
    Conditionally run Subsystem 8.

    If disabled, this MUST be a no-op.
    """
    if not config.enabled:
        return None

    # IMPORTANT:
    # Actual advisory generation logic will be plugged in later,
    # but MUST ONLY read authoritative_state.
    # For now, explicitly return None to prove inertness.
    return None
