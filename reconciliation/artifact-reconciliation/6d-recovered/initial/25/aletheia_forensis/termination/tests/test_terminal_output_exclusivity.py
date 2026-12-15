"""
Subsystem 6 — Termination Layer
Executable Governance: Terminal Output Exclusivity
"""

from aletheia_forensis.termination.outcomes import ClaimOutcome
from aletheia_forensis.termination.terminal import (
    assemble_terminal_output,
    TerminalState,
)


def test_structural_halt_dominates_all():
    """
    HALT_STRUCTURAL MUST dominate all other outcomes.
    """
    outcomes = {
        "c1": ClaimOutcome.TRUE,
        "c2": ClaimOutcome.HALT_STRUCTURAL,
        "c3": ClaimOutcome.FALSE,
    }

    terminal = assemble_terminal_output(
        claim_outcomes=outcomes,
        all_claim_ids=outcomes.keys(),
    )

    assert terminal.terminal_state == TerminalState.HALTED_STRUCTURAL


def test_conflict_halt_dominates_non_structural():
    """
    HALT_CONFLICT MUST dominate non-halt and UNKNOWN outcomes.
    """
    outcomes = {
        "c1": ClaimOutcome.UNKNOWN,
        "c2": ClaimOutcome.HALT_CONFLICT,
    }

    terminal = assemble_terminal_output(
        claim_outcomes=outcomes,
        all_claim_ids=outcomes.keys(),
    )

    assert terminal.terminal_state == TerminalState.HALTED_CONFLICT


def test_no_claims_results_in_out_of_scope():
    """
    If no claims are evaluated, the run MUST terminate as OUT_OF_SCOPE.
    """
    terminal = assemble_terminal_output(
        claim_outcomes={},
        all_claim_ids=[],
    )

    assert terminal.terminal_state == TerminalState.OUT_OF_SCOPE


def test_unknown_results_in_complete_with_unknown():
    """
    UNKNOWN without halts MUST result in COMPLETE_WITH_UNKNOWN.
    """
    outcomes = {
        "c1": ClaimOutcome.TRUE,
        "c2": ClaimOutcome.UNKNOWN,
    }

    terminal = assemble_terminal_output(
        claim_outcomes=outcomes,
        all_claim_ids=outcomes.keys(),
    )

    assert terminal.terminal_state == TerminalState.COMPLETE_WITH_UNKNOWN


def test_all_resolved_results_in_complete_with_results():
    """
    Fully resolved, non-halt, non-UNKNOWN outcomes MUST result in COMPLETE_WITH_RESULTS.
    """
    outcomes = {
        "c1": ClaimOutcome.TRUE,
        "c2": ClaimOutcome.FALSE,
    }

    terminal = assemble_terminal_output(
        claim_outcomes=outcomes,
        all_claim_ids=outcomes.keys(),
    )

    assert terminal.terminal_state == TerminalState.COMPLETE_WITH_RESULTS