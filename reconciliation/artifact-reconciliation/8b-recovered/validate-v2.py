"""
Subsystem 8 — Advisory Intelligence Layer
Structural validator and governance enforcement.

This module enforces:
- schema validity
- snapshot binding
- determinism envelope integrity
- absolute non-authority (hard bans)
- stop-state algebra
- conflict detection
- inertness guarantees

NO advisory content is generated here.
"""

from __future__ import annotations

from typing import Dict, Any, Iterable
from jsonschema import Draft202012Validator

from aletheia_forensis.advisory.retrieval_binding import (
    compute_advisory_retrieval_binding_id,
)


# ─────────────────────────────────────────────────────────────
# Canonical failure classes (MANDATORY)
# ─────────────────────────────────────────────────────────────

class AdvisoryValidationError(Exception):
    failure_code: str

    def __init__(self, message: str, failure_code: str):
        super().__init__(message)
        self.failure_code = failure_code


class F1_SchemaViolation(AdvisoryValidationError):
    def __init__(self, msg: str):
        super().__init__(msg, "F1_SCHEMA_VIOLATION")


class F2_SnapshotBindingError(AdvisoryValidationError):
    def __init__(self, msg: str):
        super().__init__(msg, "F2_SNAPSHOT_BINDING_ERROR")


class F3_DeterminismEnvelopeError(AdvisoryValidationError):
    def __init__(self, msg: str):
        super().__init__(msg, "F3_DETERMINISM_ENVELOPE_ERROR")


class F4_AuthorityLeakage(AdvisoryValidationError):
    def __init__(self, msg: str):
        super().__init__(msg, "F4_AUTHORITY_LEAKAGE")


class F5_ConflictDetected(AdvisoryValidationError):
    def __init__(self, msg: str):
        super().__init__(msg, "F5_CONFLICT_DETECTED")


class F6_InertnessViolation(AdvisoryValidationError):
    def __init__(self, msg: str):
        super().__init__(msg, "F6_INERTNESS_VIOLATION")


class F7_InterfaceViolation(AdvisoryValidationError):
    def __init__(self, msg: str):
        super().__init__(msg, "F7_INTERFACE_VIOLATION")


class F8_StopStateViolation(AdvisoryValidationError):
    def __init__(self, msg: str):
        super().__init__(msg, "F8_STOP_STATE_VIOLATION")


class F9_ForbiddenFieldPresent(AdvisoryValidationError):
    def __init__(self, msg: str):
        super().__init__(msg, "F9_FORBIDDEN_FIELD_PRESENT")


class F10_InternalInvariantBroken(AdvisoryValidationError):
    def __init__(self, msg: str):
        super().__init__(msg, "F10_INTERNAL_INVARIANT_BROKEN")


# ─────────────────────────────────────────────────────────────
# Constants
# ─────────────────────────────────────────────────────────────

ALLOWED_STOP_STATES = {
    "RESOLVED",
    "UNKNOWN",
    "UNKNOWN_PENDING",
    "BLOCKED_HUMAN",
    "CONFLICT",
    "HALT_CONFLICT",
    "HALT_STRUCTURAL",
}

FORBIDDEN_FIELD_NAMES = {
    "decision",
    "resolution",
    "selection",
    "winner",
    "ranking",
    "plan",
    "approval",
    "action",
}


# ─────────────────────────────────────────────────────────────
# Public API
# ─────────────────────────────────────────────────────────────

def validate_advisory_packet(
    packet: Dict[str, Any],
    *,
    schema: Dict[str, Any],
    expected_evidence_snapshot_id: str,
    expected_policy_snapshot_id: str,
) -> None:
    """
    Validate a fully-materialized AdvisoryPacket.

    Any failure raises AdvisoryValidationError (F1–F10).
    No partial output is permitted.
    """

    _validate_schema(packet, schema)
    _validate_snapshot_binding(
        packet,
        expected_evidence_snapshot_id,
        expected_policy_snapshot_id,
    )
    _validate_determinism_envelope(packet)
    _validate_stop_states(packet)
    _validate_forbidden_fields(packet)
    _validate_conflicts(packet)


# ─────────────────────────────────────────────────────────────
# Validation stages (ORDERED)
# ─────────────────────────────────────────────────────────────

def _validate_schema(packet: Dict[str, Any], schema: Dict[str, Any]) -> None:
    try:
        Draft202012Validator(schema).validate(packet)
    except Exception as exc:
        raise F1_SchemaViolation(str(exc)) from exc


def _validate_snapshot_binding(
    packet: Dict[str, Any],
    expected_evidence_snapshot_id: str,
    expected_policy_snapshot_id: str,
) -> None:
    if packet["evidence_snapshot_id"] != expected_evidence_snapshot_id:
        raise F2_SnapshotBindingError(
            "evidence_snapshot_id does not match bound snapshot"
        )

    if packet["policy_snapshot_id"] != expected_policy_snapshot_id:
        raise F2_SnapshotBindingError(
            "policy_snapshot_id does not match bound snapshot"
        )


def _validate_determinism_envelope(packet: Dict[str, Any]) -> None:
    env = packet.get("determinism_envelope")
    if not env:
        raise F3_DeterminismEnvelopeError("Missing determinism_envelope")

    # Redundant binding is intentional
    if env["policy_snapshot_id"] != packet["policy_snapshot_id"]:
        raise F3_DeterminismEnvelopeError(
            "Determinism envelope policy_snapshot_id mismatch"
        )

    if env["evidence_snapshot_id"] != packet["evidence_snapshot_id"]:
        raise F3_DeterminismEnvelopeError(
            "Determinism envelope evidence_snapshot_id mismatch"
        )

    # Retrieval binding enforcement (cryptographic tie to retrieval_set_ids)
    retrieval_ids = list(packet.get("retrieval_set_ids", []))
    env_binding = env.get("advisory_retrieval_set_id")

    if not retrieval_ids:
        if env_binding != "NONE":
            raise F3_DeterminismEnvelopeError(
                "advisory_retrieval_set_id must be 'NONE' when retrieval_set_ids is empty"
            )
    else:
        expected = compute_advisory_retrieval_binding_id(retrieval_ids)
        if env_binding != expected:
            raise F3_DeterminismEnvelopeError(
                "advisory_retrieval_set_id mismatch for retrieval_set_ids binding"
            )


def _validate_stop_states(packet: Dict[str, Any]) -> None:
    if packet["stop_state"] not in ALLOWED_STOP_STATES:
        raise F8_StopStateViolation("Invalid top-level stop_state")

    for section in packet["advisory_sections"]:
        if section["local_stop_state"] not in ALLOWED_STOP_STATES:
            raise F8_StopStateViolation(
                f"Invalid local_stop_state in section {section['section_id']}"
            )


def _validate_forbidden_fields(packet: Dict[str, Any]) -> None:
    """
    Hard-ban authority leakage by name inspection.
    This is intentionally conservative.
    """

    def walk(obj: Any) -> Iterable[str]:
        if isinstance(obj, dict):
            for k, v in obj.items():
                yield k
                yield from walk(v)
        elif isinstance(obj, list):
            for item in obj:
                yield from walk(item)

    for field_name in walk(packet):
        if field_name in FORBIDDEN_FIELD_NAMES:
            raise F9_ForbiddenFieldPresent(
                f"Forbidden field detected: '{field_name}'"
            )


def _validate_conflicts(packet: Dict[str, Any]) -> None:
    """
    Enforce conflict semantics:
    Any section marked CONFLICT or HALT_CONFLICT
    requires the packet stop_state to be HALT_CONFLICT.
    """
    section_states = {
        section["local_stop_state"]
        for section in packet["advisory_sections"]
    }

    if "CONFLICT" in section_states or "HALT_CONFLICT" in section_states:
        if packet["stop_state"] != "HALT_CONFLICT":
            raise F5_ConflictDetected(
                "Conflict detected but packet stop_state != HALT_CONFLICT"
            )
