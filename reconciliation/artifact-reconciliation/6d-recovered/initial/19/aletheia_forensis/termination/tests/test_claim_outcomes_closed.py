"""
Subsystem 6 — Termination Layer
Executable Governance: ClaimOutcome Closed Set
"""

import pytest

from aletheia_forensis.termination.outcomes import ClaimOutcome


def test_claim_outcome_closed_set_exact():
    """
    The ClaimOutcome enum MUST match the frozen Subsystem 6c specification
    exactly. No additions, no removals, no aliases.
    """
    expected = {
        "TRUE",
        "FALSE",
        "UNKNOWN",
        "HALT_STRUCTURAL",
        "HALT_CONFLICT",
    }

    actual = {o.value for o in ClaimOutcome}

    assert actual == expected


def test_invalid_claim_outcome_rejected():
    """
    Any attempt to construct or coerce an invalid outcome MUST fail.
    """
    with pytest.raises(ValueError):
        ClaimOutcome("MAYBE")

    with pytest.raises(ValueError):
        ClaimOutcome("COMPLETE")


def test_terminal_outcomes_identified_correctly():
    """
    HALT outcomes MUST be terminal.
    Non-halt outcomes MUST NOT be terminal.
    """
    assert ClaimOutcome.is_terminal(ClaimOutcome.HALT_STRUCTURAL)
    assert ClaimOutcome.is_terminal(ClaimOutcome.HALT_CONFLICT)

    assert not ClaimOutcome.is_terminal(ClaimOutcome.TRUE)
    assert not ClaimOutcome.is_terminal(ClaimOutcome.FALSE)
    assert not ClaimOutcome.is_terminal(ClaimOutcome.UNKNOWN)