"""
Subsystem 8 — Advisory Intelligence Layer
Post-run advisory wrapper.

This module DOES NOT change authoritative behavior.
It simply packages non-authoritative advisory output for human review,
given explicit authoritative bindings (snapshots + determinism envelope).

Rationale:
TerminationResult / TerminalOutput intentionally do not carry snapshot binding
or determinism envelope data. Subsystem 8 requires those bindings, so they
must be supplied explicitly by the caller that owns them.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Any, Iterable, Optional, Sequence, Tuple

from aletheia_forensis.termination.claims import Claim
from aletheia_forensis.termination.orchestrator import TerminationResult
from aletheia_forensis.run_library import run_library

from aletheia_forensis.advisory.config import AdvisoryConfig
from aletheia_forensis.advisory.runner import maybe_run_advisory


@dataclass(frozen=True)
class AdvisoryRunOutput:
    """
    Convenience wrapper for UI / presentation layers.

    - termination is authoritative
    - advisory_packet is non-authoritative and may be None
    """
    termination: TerminationResult
    advisory_packet: Optional[Dict[str, Any]]


def run_library_with_advisory(
    *,
    evaluated_claims: Sequence[Claim],
    all_claim_ids: Iterable[str],

    # REQUIRED authoritative bindings for Subsystem 8
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    stop_state: str,
    determinism_envelope: Dict[str, Any],

    advisory_enabled: bool = False,

    # OPTIONAL authoritative artifacts for richer explanation (read-only)
    identity_object: Optional[Dict[str, Any]] = None,
    quality_object: Optional[Dict[str, Any]] = None,
) -> AdvisoryRunOutput:
    """
    Run authoritative termination, then (optionally) generate advisory output.

    IMPORTANT GOVERNANCE:
    - Advisory generation happens AFTER termination completes.
    - Advisory output is never fed back into authoritative logic.
    - Caller MUST provide snapshot binding + determinism envelope.
    """

    termination = run_library(
        evaluated_claims=evaluated_claims,
        all_claim_ids=all_claim_ids,
    )

    authoritative_state: Dict[str, Any] = {
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "stop_state": stop_state,
        "determinism_envelope": determinism_envelope,

        # Context only (authoritative); advisory may cite but not decide
        "termination_result": termination,
    }

    if identity_object is not None:
        authoritative_state["identity_object"] = identity_object

    if quality_object is not None:
        authoritative_state["quality_object"] = quality_object

    advisory_packet = maybe_run_advisory(
        config=AdvisoryConfig(enabled=advisory_enabled),
        authoritative_state=authoritative_state,
    )

    return AdvisoryRunOutput(
        termination=termination,
        advisory_packet=advisory_packet,
    )
