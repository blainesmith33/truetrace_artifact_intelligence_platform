"""
Subsystem 6 — Termination Layer
Claim Outcomes (Authoritative, Closed Set)

This module encodes the ONLY permitted outcomes for forensic claims,
exactly as specified in Subsystem 6c.

No additional outcomes may exist.
No aliases are permitted.
No semantic meaning may be inferred beyond explicit usage.
"""

from enum import Enum


class ClaimOutcome(str, Enum):
    """
    CLOSED SET — AUTHORITATIVE

    Every claim MUST emit exactly one of these outcomes.
    No other values are permitted.

    Any attempt to introduce, infer, or coerce another outcome
    constitutes a structural violation and MUST result in HALT_STRUCTURAL
    at a higher enforcement layer.
    """

    TRUE = "TRUE"
    FALSE = "FALSE"
    UNKNOWN = "UNKNOWN"
    HALT_STRUCTURAL = "HALT_STRUCTURAL"
    HALT_CONFLICT = "HALT_CONFLICT"

    @classmethod
    def is_terminal(cls, outcome: "ClaimOutcome") -> bool:
        """
        Indicates whether this outcome represents a terminal halt.

        Terminal outcomes:
        - HALT_STRUCTURAL
        - HALT_CONFLICT

        This method is purely declarative and introduces no control flow.
        """
        return outcome in {
            cls.HALT_STRUCTURAL,
            cls.HALT_CONFLICT,
        }

    @classmethod
    def is_non_halt(cls, outcome: "ClaimOutcome") -> bool:
        """
        Indicates whether this outcome is non-halting.

        Non-halting outcomes:
        - TRUE
        - FALSE
        - UNKNOWN

        This method does NOT imply continuation is permitted;
        that decision is governed elsewhere.
        """
        return outcome in {
            cls.TRUE,
            cls.FALSE,
            cls.UNKNOWN,
        }