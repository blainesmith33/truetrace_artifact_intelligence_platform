"""
Subsystem 6 — Termination Layer
Executable Governance: Scope & Exhaustiveness
"""

import pytest

from aletheia_forensis.termination.scope import EvaluationScope
from aletheia_forensis.termination.outcomes import ClaimOutcome
from aletheia_forensis.termination.validate import (
    validate_claim_structural_invariants,
    StructuralValidationError,
)


def _minimal_claim_instance(scope: str, outcome: str):
    """
    Construct a minimal claim-like dict sufficient to exercise
    structural validation rules.
    """
    return {
        "claim_id": "c1",
        "scope": scope,
        "outcome": outcome,
        "evidence_snapshot_id": "e1",
        "policy_snapshot_id": "p1",
        "determinism_envelope": {
            "file_hash": "fh",
            "extractor_binary_hash": "bh",
            "extractor_config_hash": "ch",
            "schema_version": "1",
            "policy_snapshot_id": "p1",
            "evidence_snapshot_id": "e1",
        },
        "dependencies": [],
    }


def test_scope_closed_set_exact():
    """
    Scope MUST be a closed set.
    """
    assert {s.value for s in EvaluationScope} == {
        "EXHAUSTIVE",
        "NON_EXHAUSTIVE",
    }

    with pytest.raises(ValueError):
        EvaluationScope("PARTIAL")


def test_negative_assertion_forbidden_under_non_exhaustive_scope():
    """
    FALSE outcomes are forbidden unless scope is EXHAUSTIVE.
    """
    instance = _minimal_claim_instance(
        scope="NON_EXHAUSTIVE",
        outcome="FALSE",
    )

    with pytest.raises(StructuralValidationError):
        validate_claim_structural_invariants(instance)


def test_negative_assertion_permitted_under_exhaustive_scope():
    """
    FALSE outcomes are permitted when scope is EXHAUSTIVE.
    """
    instance = _minimal_claim_instance(
        scope="EXHAUSTIVE",
        outcome="FALSE",
    )

    # Should not raise
    validate_claim_structural_invariants(instance)


def test_unknown_permitted_under_any_scope():
    """
    UNKNOWN outcomes are always permitted.
    """
    for scope in ("EXHAUSTIVE", "NON_EXHAUSTIVE"):
        instance = _minimal_claim_instance(
            scope=scope,
            outcome="UNKNOWN",
        )
        validate_claim_structural_invariants(instance)