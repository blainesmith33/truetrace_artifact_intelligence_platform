"""
Subsystem 6 — Termination Layer
Executable Governance: Explicit Absence Recording
"""

import pytest

from aletheia_forensis.termination.absence import ClaimAbsenceReason
from aletheia_forensis.termination.validate import (
    validate_absence_record,
    StructuralValidationError,
)


def test_absence_reason_closed_set_exact():
    """
    ClaimAbsenceReason MUST be a closed set.
    """
    expected = {
        "OUT_OF_SCOPE",
        "PREREQUISITE_UNMET",
        "HALT_PROPAGATED",
        "INSUFFICIENT_ADMISSIBLE_EVIDENCE",
    }

    actual = {r.value for r in ClaimAbsenceReason}
    assert actual == expected

    with pytest.raises(ValueError):
        ClaimAbsenceReason("NOT_RECORDED")


def test_absence_record_requires_reason():
    """
    Absence records without a reason are illegal.
    """
    instance = {
        "claim_id": "c1",
    }

    with pytest.raises(StructuralValidationError):
        validate_absence_record(instance)


def test_valid_absence_record_accepted():
    """
    Valid absence records MUST pass validation.
    """
    instance = {
        "claim_id": "c1",
        "absence_reason": "PREREQUISITE_UNMET",
    }

    validate_absence_record(instance)