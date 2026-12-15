"""
Subsystem 6 — Termination Layer
Executable Governance: Evidence Admissibility
"""

import pytest

from aletheia_forensis.termination.admissibility import EvidenceAdmissibility
from aletheia_forensis.termination.validate import (
    validate_absence_record,
    StructuralValidationError,
)


def test_evidence_admissibility_closed_set_exact():
    """
    EvidenceAdmissibility MUST be a closed set.
    """
    expected = {
        "ADMISSIBLE",
        "INADMISSIBLE",
        "UNVERIFIED",
    }

    actual = {a.value for a in EvidenceAdmissibility}
    assert actual == expected

    with pytest.raises(ValueError):
        EvidenceAdmissibility("UNKNOWN_STATUS")


def test_unverified_evidence_is_distinct():
    """
    UNVERIFIED evidence must be distinct from admissible and inadmissible.
    """
    assert EvidenceAdmissibility.is_unverified(EvidenceAdmissibility.UNVERIFIED)
    assert not EvidenceAdmissibility.is_unverified(EvidenceAdmissibility.ADMISSIBLE)
    assert not EvidenceAdmissibility.is_unverified(EvidenceAdmissibility.INADMISSIBLE)


def test_invalid_absence_reason_rejected():
    """
    Absence records must use only valid, closed-set reasons.
    """
    instance = {
        "claim_id": "c1",
        "absence_reason": "GUESSING",
    }

    with pytest.raises(StructuralValidationError):
        validate_absence_record(instance)