# Historical standalone artifact — src/aletheia_forensis/quality/errors.py

Conversation: 3b (697e4cb2-3f2c-8330-9519-ee6a2261ea5a)
Raw JSON message ID: 3f3d7efd-d250-45a3-930f-423565fe59db
Payload ordinal: 20
Original path: src/aletheia_forensis/quality/errors.py

Versioned historical candidate. Preserve separately; not current canonical implementation and not executed in this repository.

from __future__ import annotations


class QualityHardStop(Exception):
    """
    Base class for hard-stop failures in Subsystem 3.

    Each hard-stop MUST map to an authoritative stop-state.
    """
    stop_state: str = "HALT_STRUCTURAL"
    code: str = "QUALITY_HARD_STOP"


class SchemaVersionError(QualityHardStop):
    code = "SCHEMA_VERSION_UNSUPPORTED"


class PQMonotonicityViolation(QualityHardStop):
    code = "PQ_MONOTONICITY_VIOLATION"

    def __init__(self, prior: str, attempted: str):
        super().__init__(f"PQ monotonicity violation: prior={prior} attempted={attempted}")
        self.prior = prior
        self.attempted = attempted


class PolicyPenaltyConfigError(QualityHardStop):
    """
    Raised when EC penalties cannot be retrieved from the PolicySnapshot.
    EC must be policy-driven; no hardcoded defaults are permitted.
    """
    code = "EC_POLICY_PENALTY_CONFIG_MISSING"

    def __init__(self, detail: str):
        super().__init__(detail)
        self.detail = detail
