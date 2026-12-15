"""
Subsystem 6 — Termination Layer
Authoritative Termination Orchestrator

This module is the ONLY legal runtime exit path for Aletheia Forensis.

All evaluated claims, absences, and stop-states MUST pass through this
orchestrator to produce a terminal outcome.

No subsystem, runner, or caller is permitted to terminate execution
without invoking this module.
"""

from dataclasses import dataclass
from typing import Dict, Iterable, List, Mapping, Sequence

from .claims import Claim
from .outcomes import ClaimOutcome
from .absence import ClaimAbsenceReason
from .dependencies import resolve_dependencies
from .propagate import propagate_stop_state, forbid_evaluation_after_halt
from .terminal import assemble_terminal_output, TerminalOutput


class TerminationOrchestrationError(RuntimeError):
    """
    Raised when runtime termination invariants are violated.
    """
    pass


@dataclass(frozen=True)
class TerminationResult:
    """
    AUTHORITATIVE — IMMUTABLE

    Complete, non-interpretive termination record.
    """

    claims: Dict[str, Claim]
    absences: Dict[str, ClaimAbsenceReason]
    terminal_output: TerminalOutput


def orchestrate_termination(
    *,
    evaluated_claims: Sequence[Claim],
    all_claim_ids: Iterable[str],
) -> TerminationResult:
    """
    Orchestrate forensic termination exactly as mandated by Subsystem 6c.

    Inputs:
    - evaluated_claims:
        Claims that have been evaluated by upstream subsystems.
        These MUST already have outcomes.
    - all_claim_ids:
        The complete set of claim IDs that were expected within scope.

    Returns:
    - TerminationResult containing:
        - evaluated claims
        - explicit absence records
        - exactly one terminal output

    This function is:
    - mandatory
    - non-optional
    - non-bypassable
    """

    # ─────────────────────────────────────────────────────────
    # Index evaluated claims
    # ─────────────────────────────────────────────────────────

    claims_by_id: Dict[str, Claim] = {}
    for claim in evaluated_claims:
        if claim.claim_id in claims_by_id:
            raise TerminationOrchestrationError(
                f"Duplicate claim_id detected: {claim.claim_id}"
            )
        claims_by_id[claim.claim_id] = claim

    # ─────────────────────────────────────────────────────────
    # Enforce halt dominance (no post-halt evaluation)
    # ─────────────────────────────────────────────────────────

    forbid_evaluation_after_halt(
        prior_outcomes={
            cid: c.outcome for cid, c in claims_by_id.items()
        }
    )

    # ─────────────────────────────────────────────────────────
    # Dependency gating & propagation
    # ─────────────────────────────────────────────────────────

    resolved_outcomes: Dict[str, ClaimOutcome] = {
        cid: c.outcome for cid, c in claims_by_id.items()
    }

    absences: Dict[str, ClaimAbsenceReason] = {}

    for cid in all_claim_ids:
        if cid in claims_by_id:
            continue

        dep_resolution = resolve_dependencies(
            dependency_ids=tuple(),  # dependency graph already resolved upstream
            resolved_claim_outcomes=resolved_outcomes,
        )

        if dep_resolution.absence_reason is not None:
            absences[cid] = dep_resolution.absence_reason

    # ─────────────────────────────────────────────────────────
    # Stop-state propagation
    # ─────────────────────────────────────────────────────────

    pending_ids = set(all_claim_ids) - set(claims_by_id.keys())
    propagated = propagate_stop_state(
        prior_outcomes=resolved_outcomes,
        pending_claim_ids=pending_ids,
    )
    absences.update(propagated)

    # ─────────────────────────────────────────────────────────
    # Assemble terminal output (exactly one)
    # ─────────────────────────────────────────────────────────

    terminal_output = assemble_terminal_output(
        claim_outcomes=resolved_outcomes,
        all_claim_ids=all_claim_ids,
    )

    return TerminationResult(
        claims=claims_by_id,
        absences=absences,
        terminal_output=terminal_output,
    )