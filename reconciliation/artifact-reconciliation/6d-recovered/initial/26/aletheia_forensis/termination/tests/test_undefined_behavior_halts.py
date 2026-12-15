"""
Subsystem 6 — Termination Layer
Executable Governance: Undefined Behavior Rule
"""

import pytest

from aletheia_forensis.termination.validate import (
    validate_claim_structural_invariants,
    StructuralValidationError,
)


def test_missing_required_fields_is_structural_halt():
    """
    Any structurally incomplete artifact MUST hard-fail.
    Undefined behavior is forbidden.
    """
    incomplete_claim = {
        # Missing scope, outcome, determinism envelope, etc.
        "claim_id": "c1",
    }

    with pytest.raises(StructuralValidationError):
        validate_claim_structural_invariants(incomplete_claim)


def test_unknown_fields_are_rejected():
    """
    Any unknown or extra field constitutes undefined behavior and MUST fail.
    """
    instance = {
        "claim_id": "c1",
        "scope": "EXHAUSTIVE",
        "outcome": "TRUE",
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
        "unexpected_field": "this is illegal",
    }

    with pytest.raises(StructuralValidationError):
        validate_claim_structural_invariants(instance)


def test_interpretation_is_forbidden():
    """
    The validator MUST NOT attempt to interpret missing or malformed data.
    It must fail immediately.
    """
    malformed = {
        "claim_id": "",
        "scope": "MAYBE",
        "outcome": "LIKELY",
        "dependencies": "not-a-list",
    }

    with pytest.raises(StructuralValidationError):
        validate_claim_structural_invariants(malformed)