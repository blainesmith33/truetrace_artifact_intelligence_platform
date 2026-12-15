"""
Subsystem 6 — Termination Layer
Executable Governance: Runtime Enforcement

These tests prove that:
- Termination cannot be bypassed
- run_library is the mandatory execution boundary
- All runs produce exactly one TerminalOutput
"""

import pytest

from aletheia_forensis.run_library import run_library, RuntimeExecutionError
from aletheia_forensis.termination.claims import Claim
from aletheia_forensis.termination.outcomes import ClaimOutcome
from aletheia_forensis.termination.scope import EvaluationScope
from aletheia_forensis.termination.determinism import DeterminismEnvelope
from aletheia_forensis.termination.terminal import TerminalState


def _determinism():
    return DeterminismEnvelope(
        file_hash="fh",
        file_bytes_hash=None,
        extractor_binary_hash="bh",
        extractor_config_hash="ch",
        schema_version="1",
        policy_snapshot_id="p1",
        evidence_snapshot_id="e1",
        model_hash=None,
        advisory_retrieval_set_id=None,
    )


def _claim(
    *,
    cid: str,
    outcome: ClaimOutcome,
) -> Claim:
    return Claim(
        claim_id=cid,
        scope=EvaluationScope.EXHAUSTIVE,
        outcome=outcome,
        evidence_snapshot_id="e1",
        policy_snapshot_id="p1",
        determinism_envelope=_determinism(),
        dependencies=(),
    )


def test_run_library_rejects_non_claim_objects():
    """
    run_library MUST reject anything that is not a Claim.
    """
    with pytest.raises(RuntimeExecutionError):
        run_library(
            evaluated_claims=["not-a-claim"],
            all_claim_ids=["c1"],
        )


def test_run_library_always_returns_termination_result():
    """
    A valid run MUST always return a TerminationResult.
    """
    result = run_library(
        evaluated_claims=[
            _claim(cid="c1", outcome=ClaimOutcome.TRUE),
        ],
        all_claim_ids=["c1"],
    )

    assert result.terminal_output is not None
    assert result.terminal_output.terminal_state == TerminalState.COMPLETE_WITH_RESULTS


def test_halt_claim_forces_halted_terminal_output():
    """
    Any HALT outcome MUST propagate to the terminal output.
    """
    result = run_library(
        evaluated_claims=[
            _claim(cid="c1", outcome=ClaimOutcome.HALT_STRUCTURAL),
        ],
        all_claim_ids=["c1"],
    )

    assert result.terminal_output.terminal_state == TerminalState.HALTED_STRUCTURAL


def test_empty_run_forces_out_of_scope_terminal():
    """
    An empty run MUST terminate as OUT_OF_SCOPE.
    """
    result = run_library(
        evaluated_claims=[],
        all_claim_ids=[],
    )

    assert result.terminal_output.terminal_state == TerminalState.OUT_OF_SCOPE