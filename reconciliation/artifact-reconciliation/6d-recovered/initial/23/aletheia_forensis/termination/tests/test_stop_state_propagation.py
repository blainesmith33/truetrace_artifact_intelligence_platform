"""
Subsystem 6 — Termination Layer
Executable Governance: Stop-State Propagation
"""

import pytest

from aletheia_forensis.termination.outcomes import ClaimOutcome
from aletheia_forensis.termination.absence import ClaimAbsenceReason
from aletheia_forensis.termination.propagate import (
    propagate_stop_state,
    forbid_evaluation_after_halt,
    HaltPropagationError,
)


def test_halt_propagates_to_all_pending_claims():
    """
    Any HALT outcome MUST propagate to all pending claims as HALT_PROPAGATED.
    """
    prior_outcomes = {
        "c1": ClaimOutcome.TRUE,
        "c2": ClaimOutcome.HALT_STRUCTURAL,
    }

    pending = {"c3", "c4"}

    result = propagate_stop_state(
        prior_outcomes=prior_outcomes,
        pending_claim_ids=pending,
    )

    assert result == {
        "c3": ClaimAbsenceReason.HALT_PROPAGATED,
        "c4": ClaimAbsenceReason.HALT_PROPAGATED,
    }


def test_no_halt_no_propagation():
    """
    If no halt exists, no propagation must occur.
    """
    prior_outcomes = {
        "c1": ClaimOutcome.TRUE,
        "c2": ClaimOutcome.FALSE,
    }

    pending = {"c3"}

    result = propagate_stop_state(
        prior_outcomes=prior_outcomes,
        pending_claim_ids=pending,
    )

    assert result == {}


def test_evaluation_after_halt_is_forbidden():
    """
    Any attempt to evaluate after a halt MUST hard-fail.
    """
    prior_outcomes = {
        "c1": ClaimOutcome.HALT_CONFLICT,
    }

    with pytest.raises(HaltPropagationError):
        forbid_evaluation_after_halt(prior_outcomes=prior_outcomes)