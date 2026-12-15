"""
Subsystem 6 — Termination Layer
Structural & Schema Validation (Authoritative)

This module is the single validation gate for Subsystem 6 artifacts.

Rules:
- Unsupported schema versions HARD FAIL
- Additional fields HARD FAIL
- Cross-field structural violations HARD FAIL
- No recovery, no coercion, no defaults

Tests define the full legality envelope.
"""

from typing import Any, Mapping

from jsonschema import Draft7Validator, ValidationError

from .outcomes import ClaimOutcome
from .scope import EvaluationScope
from .absence import ClaimAbsenceReason
from .stop_states import StopState


class SchemaValidationError(RuntimeError):
    pass


class StructuralValidationError(RuntimeError):
    pass


def _load_validator(schema: Mapping[str, Any]) -> Draft7Validator:
    """
    Construct a Draft7 validator with strict checking.
    """
    try:
        return Draft7Validator(schema)
    except Exception as e:
        raise SchemaValidationError(f"Invalid schema definition: {e}") from e


def validate_against_schema(
    *,
    instance: Mapping[str, Any],
    schema: Mapping[str, Any],
) -> None:
    """
    Validate an instance against a JSON schema.

    Any error HARD FAILS.
    """
    validator = _load_validator(schema)

    errors = sorted(validator.iter_errors(instance), key=lambda e: e.path)
    if errors:
        messages = "; ".join(error.message for error in errors)
        raise SchemaValidationError(messages)


def validate_claim_structural_invariants(instance: Mapping[str, Any]) -> None:
    """
    Enforce structural invariants that cannot be expressed in JSON Schema alone.
    """

    # Enforce scope validity
    try:
        scope = EvaluationScope(instance["scope"])
    except Exception:
        raise StructuralValidationError("Invalid evaluation scope")

    # Enforce outcome validity
    try:
        outcome = ClaimOutcome(instance["outcome"])
    except Exception:
        raise StructuralValidationError("Invalid claim outcome")

    # Enforce negative-assertion rule
    if outcome == ClaimOutcome.FALSE and not EvaluationScope.permits_negative_assertions(scope):
        raise StructuralValidationError(
            "Negative assertions forbidden under NON_EXHAUSTIVE scope"
        )

    # Enforce determinism envelope binding presence
    envelope = instance.get("determinism_envelope")
    if not isinstance(envelope, Mapping):
        raise StructuralValidationError("Missing determinism envelope")

    # Enforce dependencies explicitly declared
    deps = instance.get("dependencies")
    if not isinstance(deps, list):
        raise StructuralValidationError("Dependencies must be explicitly declared as a list")


def validate_dependency_resolution(instance: Mapping[str, Any]) -> None:
    """
    Enforce exactly-one-of semantics for dependency resolution.
    """
    has_outcome = "resolved_outcome" in instance
    has_absence = "absence_reason" in instance

    if has_outcome == has_absence:
        raise StructuralValidationError(
            "Dependency resolution must have exactly one of resolved_outcome or absence_reason"
        )


def validate_stop_state(instance: Mapping[str, Any]) -> None:
    """
    Enforce valid stop-state usage.
    """
    try:
        StopState(instance["stop_state"])
    except Exception:
        raise StructuralValidationError("Invalid stop-state value")


def validate_absence_record(instance: Mapping[str, Any]) -> None:
    """
    Enforce valid absence reason usage.
    """
    try:
        ClaimAbsenceReason(instance["absence_reason"])
    except Exception:
        raise StructuralValidationError("Invalid absence reason")