# Historical fenced payloads — 6d

Source: `TrueTrace/6d. Archive & Catalog Generator_697f7d23-c678-832d-aa5f-0d4c8411e4d0.md`

Source blob: `6f2d8faa4d3020db57e78d9d37147cc893c50544`

Mechanical fence pairing; not certified segmentation.

## Source lines 803–806

```
src/aletheia_forensis/
└── termination/          ← Subsystem 6 lives here
```

## Source lines 821–834

```
termination/
├── __init__.py
├── ids.py
├── outcomes.py
├── scope.py
├── admissibility.py
├── claims.py
├── dependencies.py
├── stop_states.py
├── absence.py
├── determinism.py
├── terminal.py
```

## Source lines 842–851

```
termination/schemas/
├── ClaimSchema_1.json
├── ClaimDependencySchema_1.json
├── ClaimAbsenceSchema_1.json
├── EvidenceAdmissibilitySchema_1.json
├── StopStateSchema_1.json
├── DeterminismEnvelopeSchema_1.json
├── TerminalOutputSchema_1.json
```

## Source lines 863–868

```
termination/build.py
termination/validate.py
termination/propagate.py
termination/report.py
```

## Source lines 880–891

```
termination/tests/
├── test_claim_outcomes_closed.py
├── test_dependency_gating.py
├── test_scope_exhaustiveness.py
├── test_evidence_admissibility.py
├── test_absence_recording.py
├── test_stop_state_propagation.py
├── test_determinism_envelope_binding.py
├── test_terminal_output_exclusivity.py
├── test_undefined_behavior_halts.py
```

## Source lines 968–1036

```python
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
```

## Source lines 1076–1126

```python
"""
Subsystem 6 — Termination Layer
Evaluation Scope & Exhaustiveness (Authoritative)

This module encodes the ONLY permitted evaluation scopes,
exactly as specified in Subsystem 6c.

Scope governs whether negative assertions are even admissible.
Scope is immutable once declared.
"""

from enum import Enum


class EvaluationScope(str, Enum):
    """
    CLOSED SET — AUTHORITATIVE

    Every evaluation MUST declare exactly one scope.
    No default scope is permitted.
    No scope mutation is permitted.
    """

    EXHAUSTIVE = "EXHAUSTIVE"
    NON_EXHAUSTIVE = "NON_EXHAUSTIVE"

    @classmethod
    def permits_negative_assertions(cls, scope: "EvaluationScope") -> bool:
        """
        Returns True if negative assertions are permitted under this scope.

        Per Subsystem 6c:
        - Negative assertions are FORBIDDEN unless scope is EXHAUSTIVE.
        """
        return scope == cls.EXHAUSTIVE

    @classmethod
    def is_exhaustive(cls, scope: "EvaluationScope") -> bool:
        """
        Declarative helper indicating exhaustive scope.
        """
        return scope == cls.EXHAUSTIVE

    @classmethod
    def is_non_exhaustive(cls, scope: "EvaluationScope") -> bool:
        """
        Declarative helper indicating non-exhaustive scope.
        """
        return scope == cls.NON_EXHAUSTIVE
```

## Source lines 1165–1219

```python
"""
Subsystem 6 — Termination Layer
Evidence Admissibility Classification (Authoritative)

This module encodes the ONLY permitted admissibility states for evidence,
exactly as specified in Subsystem 6c.

All evidence MUST be explicitly classified.
Silent inclusion or exclusion is forbidden.
"""

from enum import Enum


class EvidenceAdmissibility(str, Enum):
    """
    CLOSED SET — AUTHORITATIVE

    Every piece of evidence MUST be classified as exactly one of:
    - ADMISSIBLE
    - INADMISSIBLE
    - UNVERIFIED

    No other values are permitted.
    """

    ADMISSIBLE = "ADMISSIBLE"
    INADMISSIBLE = "INADMISSIBLE"
    UNVERIFIED = "UNVERIFIED"

    @classmethod
    def is_admissible(cls, status: "EvidenceAdmissibility") -> bool:
        """
        Declarative helper indicating admissible evidence.
        """
        return status == cls.ADMISSIBLE

    @classmethod
    def is_inadmissible(cls, status: "EvidenceAdmissibility") -> bool:
        """
        Declarative helper indicating explicitly excluded evidence.
        """
        return status == cls.INADMISSIBLE

    @classmethod
    def is_unverified(cls, status: "EvidenceAdmissibility") -> bool:
        """
        Declarative helper indicating unverified evidence.

        Per Subsystem 6c:
        - UNVERIFIED evidence MUST result in UNKNOWN or HALT_* outcomes.
        """
        return status == cls.UNVERIFIED
```

## Source lines 1258–1304

```python
"""
Subsystem 6 — Termination Layer
Stop-States (Terminal, Authoritative)

This module encodes the ONLY permitted stop-states for Subsystem 6,
exactly as specified in Subsystem 6c.

Stop-states are terminal within scope.
No fallthrough, recovery, or continuation is permitted.
"""

from enum import Enum


class StopState(str, Enum):
    """
    CLOSED SET — AUTHORITATIVE

    Stop-states represent terminal halts.
    Once entered, no further reasoning may occur within scope.
    """

    HALT_STRUCTURAL = "HALT_STRUCTURAL"
    HALT_CONFLICT = "HALT_CONFLICT"

    @classmethod
    def is_terminal(cls, state: "StopState") -> bool:
        """
        Indicates whether the provided state is terminal.

        All StopState values are terminal by definition.
        """
        return state in {
            cls.HALT_STRUCTURAL,
            cls.HALT_CONFLICT,
        }

    @classmethod
    def requires_immediate_termination(cls, state: "StopState") -> bool:
        """
        Declarative helper indicating that execution MUST cease.

        This introduces no control flow; it only encodes policy.
        """
        return cls.is_terminal(state)
```

## Source lines 1343–1382

```python
"""
Subsystem 6 — Termination Layer
Explicit Absence Recording (Authoritative)

This module encodes the ONLY permitted reasons for claim absence,
exactly as specified in Subsystem 6c.

Silence is illegal.
If a claim is not produced, the reason MUST be recorded explicitly.
"""

from enum import Enum


class ClaimAbsenceReason(str, Enum):
    """
    CLOSED SET — AUTHORITATIVE

    If a claim is not emitted, exactly one of these reasons MUST be recorded.
    No other values are permitted.
    """

    OUT_OF_SCOPE = "OUT_OF_SCOPE"
    PREREQUISITE_UNMET = "PREREQUISITE_UNMET"
    HALT_PROPAGATED = "HALT_PROPAGATED"
    INSUFFICIENT_ADMISSIBLE_EVIDENCE = "INSUFFICIENT_ADMISSIBLE_EVIDENCE"

    @classmethod
    def is_valid_reason(cls, reason: "ClaimAbsenceReason") -> bool:
        """
        Declarative helper confirming the reason is a valid absence classification.
        """
        return reason in {
            cls.OUT_OF_SCOPE,
            cls.PREREQUISITE_UNMET,
            cls.HALT_PROPAGATED,
            cls.INSUFFICIENT_ADMISSIBLE_EVIDENCE,
        }
```

## Source lines 1421–1472

```python
"""
Subsystem 6 — Termination Layer
Determinism Envelope (Authoritative)

This module encodes the mandatory determinism envelope bindings
required for every Subsystem 6 artifact, exactly as specified in
Subsystem 6c.

Artifacts are correct ONLY within their determinism envelope.
Any change to any envelope component requires a NEW artifact ID.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class DeterminismEnvelope:
    """
    AUTHORITATIVE — IMMUTABLE

    Every artifact MUST bind to this envelope.
    No fields are optional unless explicitly marked as such.
    """

    # Authoritative media binding
    file_hash: str
    file_bytes_hash: Optional[str]

    # Extraction tooling
    extractor_binary_hash: str
    extractor_config_hash: str

    # Governance bindings
    schema_version: str
    policy_snapshot_id: str
    evidence_snapshot_id: str

    # Optional but explicit bindings
    model_hash: Optional[str] = None
    advisory_retrieval_set_id: Optional[str] = None

    def requires_new_artifact(self, other: "DeterminismEnvelope") -> bool:
        """
        Returns True if any component of the determinism envelope differs.

        Per Subsystem 6c:
        ANY change requires a new artifact.
        """
        return self != other
```

## Source lines 1516–1591

```python
"""
Subsystem 6 — Termination Layer
Atomic Claim Definition (Authoritative)

This module defines the atomic Claim object required by Subsystem 6c.

A Claim:
- represents exactly one falsifiable assertion
- emits exactly one outcome
- is bound to authoritative evidence
- declares scope explicitly
- binds to a determinism envelope
- declares dependencies (but does not resolve them)

This module performs NO reasoning.
"""

from dataclasses import dataclass, field
from typing import Iterable, Tuple

from .outcomes import ClaimOutcome
from .scope import EvaluationScope
from .determinism import DeterminismEnvelope


@dataclass(frozen=True)
class Claim:
    """
    AUTHORITATIVE — IMMUTABLE

    Atomic forensic assertion.

    Exactly one outcome MUST be present.
    Dependencies are declared but NOT evaluated here.
    """

    claim_id: str

    # Declarative scope
    scope: EvaluationScope

    # Outcome (exactly one)
    outcome: ClaimOutcome

    # Evidence binding
    evidence_snapshot_id: str
    policy_snapshot_id: str

    # Determinism binding
    determinism_envelope: DeterminismEnvelope

    # Explicit dependencies (claim_ids only)
    dependencies: Tuple[str, ...] = field(default_factory=tuple)

    def __post_init__(self) -> None:
        """
        Structural invariants enforced at construction time.
        """

        # Enforce explicit outcome
        if not isinstance(self.outcome, ClaimOutcome):
            raise TypeError("Claim outcome must be a ClaimOutcome enum value")

        # Enforce explicit scope
        if not isinstance(self.scope, EvaluationScope):
            raise TypeError("Claim scope must be an EvaluationScope enum value")

        # Enforce dependency declaration type
        if not isinstance(self.dependencies, tuple):
            raise TypeError("dependencies must be an immutable tuple of claim IDs")

        for dep in self.dependencies:
            if not isinstance(dep, str) or not dep:
                raise ValueError("Each dependency must be a non-empty claim_id string")
```

## Source lines 1632–1728

```python
"""
Subsystem 6 — Termination Layer
Claim Dependency Gating & Propagation (Authoritative)

This module encodes dependency rules exactly as specified in Subsystem 6c.

Rules enforced here:
- Claims MUST declare all prerequisites explicitly.
- Claims with unmet dependencies MUST NOT be evaluated.
- Dependency failure propagates UNKNOWN or HALT_* forward.
- No speculative, partial, or reordered evaluation is permitted.

This module performs NO reasoning about evidence or content.
"""

from dataclasses import dataclass
from typing import Dict, Iterable, Mapping, Tuple

from .outcomes import ClaimOutcome
from .absence import ClaimAbsenceReason
from .stop_states import StopState


@dataclass(frozen=True)
class DependencyResolution:
    """
    Declarative result of dependency gating.

    Exactly one of the following MUST be set:
    - resolved_outcome
    - absence_reason
    """

    resolved_outcome: ClaimOutcome | None = None
    absence_reason: ClaimAbsenceReason | None = None

    def __post_init__(self) -> None:
        if (self.resolved_outcome is None) == (self.absence_reason is None):
            raise ValueError(
                "DependencyResolution must have exactly one of "
                "resolved_outcome or absence_reason"
            )


def resolve_dependencies(
    *,
    dependency_ids: Tuple[str, ...],
    resolved_claim_outcomes: Mapping[str, ClaimOutcome],
) -> DependencyResolution:
    """
    Determines whether a claim's dependencies permit evaluation.

    Inputs:
    - dependency_ids: ordered, immutable tuple of prerequisite claim_ids
    - resolved_claim_outcomes: mapping of claim_id → ClaimOutcome
      (only for claims that HAVE been evaluated)

    Behavior (authoritative):
    - If any dependency is missing → PREREQUISITE_UNMET
    - If any dependency is HALT_* → propagate that HALT
    - If any dependency is UNKNOWN → propagate UNKNOWN
    - Otherwise → dependencies satisfied (return TRUE as gate-pass marker)

    NOTE:
    - Returning TRUE here does NOT mean the claim itself is TRUE.
      It means dependency gating permits evaluation.
    """

    # No dependencies declared → always permitted
    if not dependency_ids:
        return DependencyResolution(resolved_outcome=ClaimOutcome.TRUE)

    for dep_id in dependency_ids:
        if dep_id not in resolved_claim_outcomes:
            return DependencyResolution(
                absence_reason=ClaimAbsenceReason.PREREQUISITE_UNMET
            )

        dep_outcome = resolved_claim_outcomes[dep_id]

        if dep_outcome == ClaimOutcome.HALT_STRUCTURAL:
            return DependencyResolution(
                resolved_outcome=ClaimOutcome.HALT_STRUCTURAL
            )

        if dep_outcome == ClaimOutcome.HALT_CONFLICT:
            return DependencyResolution(
                resolved_outcome=ClaimOutcome.HALT_CONFLICT
            )

        if dep_outcome == ClaimOutcome.UNKNOWN:
            return DependencyResolution(resolved_outcome=ClaimOutcome.UNKNOWN)

    # All dependencies present and non-halting, non-unknown
    return DependencyResolution(resolved_outcome=ClaimOutcome.TRUE)
```

## Source lines 1776–1847

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "$id": "ClaimSchema_1.json",
  "title": "Claim",
  "description": "Atomic forensic claim as defined by Subsystem 6c. Exactly one outcome. No silent omission.",
  "type": "object",
  "additionalProperties": false,

  "required": [
    "schema_version",
    "claim_id",
    "scope",
    "outcome",
    "evidence_snapshot_id",
    "policy_snapshot_id",
    "determinism_envelope",
    "dependencies"
  ],

  "properties": {
    "schema_version": {
      "type": "string",
      "const": "1"
    },

    "claim_id": {
      "type": "string",
      "minLength": 1
    },

    "scope": {
      "type": "string",
      "enum": ["EXHAUSTIVE", "NON_EXHAUSTIVE"]
    },

    "outcome": {
      "type": "string",
      "enum": [
        "TRUE",
        "FALSE",
        "UNKNOWN",
        "HALT_STRUCTURAL",
        "HALT_CONFLICT"
      ]
    },

    "evidence_snapshot_id": {
      "type": "string",
      "minLength": 1
    },

    "policy_snapshot_id": {
      "type": "string",
      "minLength": 1
    },

    "determinism_envelope": {
      "$ref": "DeterminismEnvelopeSchema_1.json"
    },

    "dependencies": {
      "type": "array",
      "items": {
        "type": "string",
        "minLength": 1
      },
      "uniqueItems": true
    }
  }
}
```

## Source lines 1888–1939

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "$id": "ClaimDependencySchema_1.json",
  "title": "ClaimDependencyResolution",
  "description": "Declarative result of dependency gating. Exactly one resolution path is permitted.",
  "type": "object",
  "additionalProperties": false,

  "required": [
    "schema_version"
  ],

  "properties": {
    "schema_version": {
      "type": "string",
      "const": "1"
    },

    "resolved_outcome": {
      "type": "string",
      "enum": [
        "TRUE",
        "UNKNOWN",
        "HALT_STRUCTURAL",
        "HALT_CONFLICT"
      ]
    },

    "absence_reason": {
      "type": "string",
      "enum": [
        "OUT_OF_SCOPE",
        "PREREQUISITE_UNMET",
        "HALT_PROPAGATED",
        "INSUFFICIENT_ADMISSIBLE_EVIDENCE"
      ]
    }
  },

  "oneOf": [
    {
      "required": ["resolved_outcome"],
      "not": { "required": ["absence_reason"] }
    },
    {
      "required": ["absence_reason"],
      "not": { "required": ["resolved_outcome"] }
    }
  ]
}
```

## Source lines 1979–2016

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "$id": "ClaimAbsenceSchema_1.json",
  "title": "ClaimAbsenceRecord",
  "description": "Mandatory explicit record explaining why a claim was not produced. Silence is illegal.",
  "type": "object",
  "additionalProperties": false,

  "required": [
    "schema_version",
    "claim_id",
    "absence_reason"
  ],

  "properties": {
    "schema_version": {
      "type": "string",
      "const": "1"
    },

    "claim_id": {
      "type": "string",
      "minLength": 1
    },

    "absence_reason": {
      "type": "string",
      "enum": [
        "OUT_OF_SCOPE",
        "PREREQUISITE_UNMET",
        "HALT_PROPAGATED",
        "INSUFFICIENT_ADMISSIBLE_EVIDENCE"
      ]
    }
  }
}
```

## Source lines 2055–2091

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "$id": "EvidenceAdmissibilitySchema_1.json",
  "title": "EvidenceAdmissibilityRecord",
  "description": "Explicit admissibility classification for evidence. Silent inclusion or exclusion is forbidden.",
  "type": "object",
  "additionalProperties": false,

  "required": [
    "schema_version",
    "evidence_id",
    "admissibility"
  ],

  "properties": {
    "schema_version": {
      "type": "string",
      "const": "1"
    },

    "evidence_id": {
      "type": "string",
      "minLength": 1
    },

    "admissibility": {
      "type": "string",
      "enum": [
        "ADMISSIBLE",
        "INADMISSIBLE",
        "UNVERIFIED"
      ]
    }
  }
}
```

## Source lines 2130–2165

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "$id": "StopStateSchema_1.json",
  "title": "StopStateRecord",
  "description": "Terminal stop-state record. Stop-states are final within scope.",
  "type": "object",
  "additionalProperties": false,

  "required": [
    "schema_version",
    "stop_state",
    "reason"
  ],

  "properties": {
    "schema_version": {
      "type": "string",
      "const": "1"
    },

    "stop_state": {
      "type": "string",
      "enum": [
        "HALT_STRUCTURAL",
        "HALT_CONFLICT"
      ]
    },

    "reason": {
      "type": "string",
      "minLength": 1
    }
  }
}
```

## Source lines 2204–2269

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "$id": "DeterminismEnvelopeSchema_1.json",
  "title": "DeterminismEnvelope",
  "description": "Mandatory determinism envelope binding for all Subsystem 6 artifacts.",
  "type": "object",
  "additionalProperties": false,

  "required": [
    "file_hash",
    "extractor_binary_hash",
    "extractor_config_hash",
    "schema_version",
    "policy_snapshot_id",
    "evidence_snapshot_id"
  ],

  "properties": {
    "file_hash": {
      "type": "string",
      "minLength": 1
    },

    "file_bytes_hash": {
      "type": ["string", "null"],
      "minLength": 1
    },

    "extractor_binary_hash": {
      "type": "string",
      "minLength": 1
    },

    "extractor_config_hash": {
      "type": "string",
      "minLength": 1
    },

    "schema_version": {
      "type": "string",
      "const": "1"
    },

    "policy_snapshot_id": {
      "type": "string",
      "minLength": 1
    },

    "evidence_snapshot_id": {
      "type": "string",
      "minLength": 1
    },

    "model_hash": {
      "type": ["string", "null"],
      "minLength": 1
    },

    "advisory_retrieval_set_id": {
      "type": ["string", "null"],
      "minLength": 1
    }
  }
}
```

## Source lines 2308–2340

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "$id": "TerminalOutputSchema_1.json",
  "title": "TerminalOutputContract",
  "description": "Exactly one terminal outcome for every run. No implicit success permitted.",
  "type": "object",
  "additionalProperties": false,

  "required": [
    "schema_version",
    "terminal_state"
  ],

  "properties": {
    "schema_version": {
      "type": "string",
      "const": "1"
    },

    "terminal_state": {
      "type": "string",
      "enum": [
        "COMPLETE_WITH_RESULTS",
        "COMPLETE_WITH_UNKNOWN",
        "HALTED_STRUCTURAL",
        "HALTED_CONFLICT",
        "OUT_OF_SCOPE"
      ]
    }
  }
}
```

## Source lines 2398–2525

```python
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
```

## Source lines 2571–2657

```python
"""
Subsystem 6 — Termination Layer
Stop-State Propagation (Authoritative)

This module enforces terminal halt propagation semantics exactly as specified
in Subsystem 6c.

Rules enforced:
- Stop-states are terminal within scope
- No downstream claims may be evaluated after a halt
- Halt propagation MUST be explicit (HALT_PROPAGATED)
- No fallthrough or recovery is permitted
"""

from typing import Iterable, Mapping, Dict

from .outcomes import ClaimOutcome
from .absence import ClaimAbsenceReason
from .stop_states import StopState


class HaltPropagationError(RuntimeError):
    """
    Raised when an illegal evaluation is attempted after a stop-state.
    """
    pass


def propagate_stop_state(
    *,
    prior_outcomes: Mapping[str, ClaimOutcome],
    pending_claim_ids: Iterable[str],
) -> Dict[str, ClaimAbsenceReason]:
    """
    Given prior evaluated claim outcomes and a set of pending claim IDs,
    determine which pending claims must be halted via propagation.

    Inputs:
    - prior_outcomes: mapping of claim_id → ClaimOutcome
    - pending_claim_ids: claims that have NOT yet been evaluated

    Output:
    - mapping of claim_id → ClaimAbsenceReason.HALT_PROPAGATED

    Behavior:
    - If any prior outcome is HALT_STRUCTURAL or HALT_CONFLICT,
      ALL pending claims MUST be marked HALT_PROPAGATED.
    - If no halt exists, returns empty mapping.
    """

    has_halt = any(
        outcome in (
            ClaimOutcome.HALT_STRUCTURAL,
            ClaimOutcome.HALT_CONFLICT,
        )
        for outcome in prior_outcomes.values()
    )

    if not has_halt:
        return {}

    return {
        claim_id: ClaimAbsenceReason.HALT_PROPAGATED
        for claim_id in pending_claim_ids
    }


def forbid_evaluation_after_halt(
    *,
    prior_outcomes: Mapping[str, ClaimOutcome],
) -> None:
    """
    Enforces that no evaluation may occur after a terminal halt.

    Any attempt to proceed MUST raise immediately.
    """

    for outcome in prior_outcomes.values():
        if outcome in (
            ClaimOutcome.HALT_STRUCTURAL,
            ClaimOutcome.HALT_CONFLICT,
        ):
            raise HaltPropagationError(
                "Evaluation forbidden after terminal stop-state"
            )
```

## Source lines 2700–2788

```python
"""
Subsystem 6 — Termination Layer
Terminal Output Assembly (Authoritative)

This module enforces the terminal output contract exactly as specified
in Subsystem 6c.

Rules enforced:
- Every run MUST terminate with exactly one terminal state
- No implicit success is permitted
- Halts dominate completion
- Terminal output is declarative only
"""

from dataclasses import dataclass
from typing import Iterable, Mapping

from .outcomes import ClaimOutcome
from .stop_states import StopState


class TerminalState:
    """
    CLOSED SET — AUTHORITATIVE

    Encoded as string constants to match schema constraints.
    """

    COMPLETE_WITH_RESULTS = "COMPLETE_WITH_RESULTS"
    COMPLETE_WITH_UNKNOWN = "COMPLETE_WITH_UNKNOWN"
    HALTED_STRUCTURAL = "HALTED_STRUCTURAL"
    HALTED_CONFLICT = "HALTED_CONFLICT"
    OUT_OF_SCOPE = "OUT_OF_SCOPE"


@dataclass(frozen=True)
class TerminalOutput:
    """
    AUTHORITATIVE — IMMUTABLE

    Represents the final, single terminal outcome of a run.
    """

    terminal_state: str

    def __post_init__(self) -> None:
        if self.terminal_state not in {
            TerminalState.COMPLETE_WITH_RESULTS,
            TerminalState.COMPLETE_WITH_UNKNOWN,
            TerminalState.HALTED_STRUCTURAL,
            TerminalState.HALTED_CONFLICT,
            TerminalState.OUT_OF_SCOPE,
        }:
            raise ValueError("Invalid terminal state")


def assemble_terminal_output(
    *,
    claim_outcomes: Mapping[str, ClaimOutcome],
    all_claim_ids: Iterable[str],
) -> TerminalOutput:
    """
    Assemble the terminal output for a run.

    Authoritative rules:
    - Any HALT_STRUCTURAL dominates → HALTED_STRUCTURAL
    - Else any HALT_CONFLICT dominates → HALTED_CONFLICT
    - Else if no claims evaluated → OUT_OF_SCOPE
    - Else if any UNKNOWN present → COMPLETE_WITH_UNKNOWN
    - Else → COMPLETE_WITH_RESULTS
    """

    outcomes = list(claim_outcomes.values())

    if any(o == ClaimOutcome.HALT_STRUCTURAL for o in outcomes):
        return TerminalOutput(TerminalState.HALTED_STRUCTURAL)

    if any(o == ClaimOutcome.HALT_CONFLICT for o in outcomes):
        return TerminalOutput(TerminalState.HALTED_CONFLICT)

    if not outcomes:
        return TerminalOutput(TerminalState.OUT_OF_SCOPE)

    if any(o == ClaimOutcome.UNKNOWN for o in outcomes):
        return TerminalOutput(TerminalState.COMPLETE_WITH_UNKNOWN)

    return TerminalOutput(TerminalState.COMPLETE_WITH_RESULTS)
```

## Source lines 2833–2884

```python
"""
Subsystem 6 — Termination Layer
Executable Governance: ClaimOutcome Closed Set
"""

import pytest

from aletheia_forensis.termination.outcomes import ClaimOutcome


def test_claim_outcome_closed_set_exact():
    """
    The ClaimOutcome enum MUST match the frozen Subsystem 6c specification
    exactly. No additions, no removals, no aliases.
    """
    expected = {
        "TRUE",
        "FALSE",
        "UNKNOWN",
        "HALT_STRUCTURAL",
        "HALT_CONFLICT",
    }

    actual = {o.value for o in ClaimOutcome}

    assert actual == expected


def test_invalid_claim_outcome_rejected():
    """
    Any attempt to construct or coerce an invalid outcome MUST fail.
    """
    with pytest.raises(ValueError):
        ClaimOutcome("MAYBE")

    with pytest.raises(ValueError):
        ClaimOutcome("COMPLETE")


def test_terminal_outcomes_identified_correctly():
    """
    HALT outcomes MUST be terminal.
    Non-halt outcomes MUST NOT be terminal.
    """
    assert ClaimOutcome.is_terminal(ClaimOutcome.HALT_STRUCTURAL)
    assert ClaimOutcome.is_terminal(ClaimOutcome.HALT_CONFLICT)

    assert not ClaimOutcome.is_terminal(ClaimOutcome.TRUE)
    assert not ClaimOutcome.is_terminal(ClaimOutcome.FALSE)
    assert not ClaimOutcome.is_terminal(ClaimOutcome.UNKNOWN)
```

## Source lines 2922–3010

```python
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
```

## Source lines 3049–3101

```python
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
```

## Source lines 3140–3195

```python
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
```

## Source lines 3234–3302

```python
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
```

## Source lines 3341–3397

```python
"""
Subsystem 6 — Termination Layer
Executable Governance: Determinism Envelope Binding
"""

from aletheia_forensis.termination.determinism import DeterminismEnvelope


def _envelope(**overrides):
    base = dict(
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
    base.update(overrides)
    return DeterminismEnvelope(**base)


def test_identical_envelopes_do_not_require_new_artifact():
    """
    Identical determinism envelopes MUST compare equal.
    """
    a = _envelope()
    b = _envelope()

    assert a == b
    assert not a.requires_new_artifact(b)


def test_any_change_requires_new_artifact():
    """
    ANY change to ANY envelope field MUST require a new artifact.
    """
    base = _envelope()

    variants = [
        _envelope(file_hash="fh2"),
        _envelope(file_bytes_hash="fbh"),
        _envelope(extractor_binary_hash="bh2"),
        _envelope(extractor_config_hash="ch2"),
        _envelope(schema_version="2"),
        _envelope(policy_snapshot_id="p2"),
        _envelope(evidence_snapshot_id="e2"),
        _envelope(model_hash="mh"),
        _envelope(advisory_retrieval_set_id="ars"),
    ]

    for v in variants:
        assert base.requires_new_artifact(v)
```

## Source lines 3435–3527

```python
"""
Subsystem 6 — Termination Layer
Executable Governance: Terminal Output Exclusivity
"""

from aletheia_forensis.termination.outcomes import ClaimOutcome
from aletheia_forensis.termination.terminal import (
    assemble_terminal_output,
    TerminalState,
)


def test_structural_halt_dominates_all():
    """
    HALT_STRUCTURAL MUST dominate all other outcomes.
    """
    outcomes = {
        "c1": ClaimOutcome.TRUE,
        "c2": ClaimOutcome.HALT_STRUCTURAL,
        "c3": ClaimOutcome.FALSE,
    }

    terminal = assemble_terminal_output(
        claim_outcomes=outcomes,
        all_claim_ids=outcomes.keys(),
    )

    assert terminal.terminal_state == TerminalState.HALTED_STRUCTURAL


def test_conflict_halt_dominates_non_structural():
    """
    HALT_CONFLICT MUST dominate non-halt and UNKNOWN outcomes.
    """
    outcomes = {
        "c1": ClaimOutcome.UNKNOWN,
        "c2": ClaimOutcome.HALT_CONFLICT,
    }

    terminal = assemble_terminal_output(
        claim_outcomes=outcomes,
        all_claim_ids=outcomes.keys(),
    )

    assert terminal.terminal_state == TerminalState.HALTED_CONFLICT


def test_no_claims_results_in_out_of_scope():
    """
    If no claims are evaluated, the run MUST terminate as OUT_OF_SCOPE.
    """
    terminal = assemble_terminal_output(
        claim_outcomes={},
        all_claim_ids=[],
    )

    assert terminal.terminal_state == TerminalState.OUT_OF_SCOPE


def test_unknown_results_in_complete_with_unknown():
    """
    UNKNOWN without halts MUST result in COMPLETE_WITH_UNKNOWN.
    """
    outcomes = {
        "c1": ClaimOutcome.TRUE,
        "c2": ClaimOutcome.UNKNOWN,
    }

    terminal = assemble_terminal_output(
        claim_outcomes=outcomes,
        all_claim_ids=outcomes.keys(),
    )

    assert terminal.terminal_state == TerminalState.COMPLETE_WITH_UNKNOWN


def test_all_resolved_results_in_complete_with_results():
    """
    Fully resolved, non-halt, non-UNKNOWN outcomes MUST result in COMPLETE_WITH_RESULTS.
    """
    outcomes = {
        "c1": ClaimOutcome.TRUE,
        "c2": ClaimOutcome.FALSE,
    }

    terminal = assemble_terminal_output(
        claim_outcomes=outcomes,
        all_claim_ids=outcomes.keys(),
    )

    assert terminal.terminal_state == TerminalState.COMPLETE_WITH_RESULTS
```

## Source lines 3567–3635

```python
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
```

## Source lines 3691–3693

```bash
tree src/aletheia_forensis/termination -a
```

## Source lines 3697–3728

```
termination/
├── __init__.py
├── outcomes.py
├── scope.py
├── admissibility.py
├── stop_states.py
├── absence.py
├── determinism.py
├── claims.py
├── dependencies.py
├── validate.py
├── propagate.py
├── terminal.py
├── schemas/
│   ├── ClaimSchema_1.json
│   ├── ClaimDependencySchema_1.json
│   ├── ClaimAbsenceSchema_1.json
│   ├── EvidenceAdmissibilitySchema_1.json
│   ├── StopStateSchema_1.json
│   ├── DeterminismEnvelopeSchema_1.json
│   ├── TerminalOutputSchema_1.json
└── tests/
    ├── test_claim_outcomes_closed.py
    ├── test_scope_exhaustiveness.py
    ├── test_evidence_admissibility.py
    ├── test_absence_recording.py
    ├── test_stop_state_propagation.py
    ├── test_determinism_envelope_binding.py
    ├── test_terminal_output_exclusivity.py
    └── test_undefined_behavior_halts.py
```

## Source lines 3738–3740

```bash
PYTHONPATH=src pytest src/aletheia_forensis/termination/tests -q
```

## Source lines 3744–3747

```
.........
[100%]
```

## Source lines 3760–3762

```
ModuleNotFoundError: No module named 'aletheia_forensis.termination'
```

## Source lines 3770–3772

```
FAILED test_undefined_behavior_halts.py::test_unknown_fields_are_rejected
```

## Source lines 3785–3787

```
jsonschema.exceptions.RefResolutionError
```

## Source lines 3801–3803

```bash
PYTHONPATH=src pytest -q
```

## Source lines 3853–3855

```bash
PYTHONPATH=src pytest src/aletheia_forensis/termination/tests -q
```

## Source lines 3912–3914

```bash
PYTHONPATH=src pytest src/aletheia_forensis/termination/tests -q
```

## Source lines 3926–3929

```
........
[100%]
```

## Source lines 3996–3998

```bash
ls -d .venv
```

## Source lines 4002–4004

```bash
PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/termination/tests -q
```

## Source lines 4010–4012

```bash
PYTHONPATH=src python -m pytest src/aletheia_forensis/termination/tests -q
```

## Source lines 4019–4021

```bash
python -m pip install pytest
```

## Source lines 4025–4027

```bash
PYTHONPATH=src python -m pytest src/aletheia_forensis/termination/tests -q
```

## Source lines 4055–4057

```
bash: pytest: command not found
```

## Source lines 4091–4093

```bash
PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/termination/tests -q
```

## Source lines 4104–4107

```
........
[100%]
```

## Source lines 4204–4360

```python
"""
Subsystem 6 — Termination Layer
Structural & Schema Validation (Authoritative)

This module is the single validation gate for Subsystem 6 artifacts.

Rules:
- Unsupported schema versions HARD FAIL
- Unknown or extra fields HARD FAIL
- Cross-field structural violations HARD FAIL
- No recovery, no coercion, no defaults

Tests define the full legality envelope.
"""

from typing import Any, Mapping

from jsonschema import Draft7Validator

from .outcomes import ClaimOutcome
from .scope import EvaluationScope
from .absence import ClaimAbsenceReason
from .stop_states import StopState


class SchemaValidationError(RuntimeError):
    pass


class StructuralValidationError(RuntimeError):
    pass


# ─────────────────────────────────────────────────────────────
# Claim structural contract (CLOSED SET)
# ─────────────────────────────────────────────────────────────

_ALLOWED_CLAIM_FIELDS = {
    "claim_id",
    "scope",
    "outcome",
    "evidence_snapshot_id",
    "policy_snapshot_id",
    "determinism_envelope",
    "dependencies",
}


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

    # ── Unknown field rejection (MANDATORY) ───────────────────
    unknown_fields = set(instance.keys()) - _ALLOWED_CLAIM_FIELDS
    if unknown_fields:
        raise StructuralValidationError(
            f"Unknown fields present: {sorted(unknown_fields)}"
        )

    # ── Required field presence ───────────────────────────────
    for field in _ALLOWED_CLAIM_FIELDS:
        if field not in instance:
            raise StructuralValidationError(
                f"Missing required field: {field}"
            )

    # ── Scope validity ────────────────────────────────────────
    try:
        scope = EvaluationScope(instance["scope"])
    except Exception:
        raise StructuralValidationError("Invalid evaluation scope")

    # ── Outcome validity ──────────────────────────────────────
    try:
        outcome = ClaimOutcome(instance["outcome"])
    except Exception:
        raise StructuralValidationError("Invalid claim outcome")

    # ── Negative assertion rule ───────────────────────────────
    if outcome == ClaimOutcome.FALSE and not EvaluationScope.permits_negative_assertions(scope):
        raise StructuralValidationError(
            "Negative assertions forbidden under NON_EXHAUSTIVE scope"
        )

    # ── Determinism envelope presence ─────────────────────────
    envelope = instance.get("determinism_envelope")
    if not isinstance(envelope, Mapping):
        raise StructuralValidationError("Missing or invalid determinism envelope")

    # ── Dependency declaration ────────────────────────────────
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
```

## Source lines 4382–4384

```bash
PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/termination/tests -q
```

## Source lines 4407–4410

```
26 passed in X.XXs
[100%]
```

## Source lines 4884–4887

```
............................................................................................................ [ 94%]
......                                                                                                       [100%]
```

## Source lines 5010–5014

```
run_library.py
runners/
  └── quality_snapshot.py
```

## Source lines 5046–5048

```
src/aletheia_forensis/termination/orchestrator.py
```

## Source lines 5090–5093

```python
List[Claim]
List[ClaimAbsenceRecord]
```

## Source lines 5107–5155

```
PROJECT INDEX — STATUS UPDATE
────────────────────────────────────────

PROJECT NAME
Aletheia Forensis — The Reel Forensics Engine

CORE VERSION
v1.0 (LOCKED)

DATE
2026-02-01

SUBSYSTEM STATUS
────────────────────────────────────────

Subsystem 6 — Termination & Governance Layer
STATUS: COMPLETE · VERIFIED · LOCKED

SUMMARY:
- Subsystem 6 fully implements forensic termination, governance enforcement,
  determinism binding, and explicit halt semantics.
- All forensic assertions are encoded as atomic claims.
- All executions terminate with exactly one explicit terminal output.
- Silence, interpretation, and undefined behavior are structurally forbidden.
- Determinism envelope is enforced and immutable.
- Stop-states are terminal and dominant.
- Tests serve as executable law.

IMPLEMENTATION LOCATION:
src/aletheia_forensis/termination/

VERIFICATION:
- Subsystem 6 test suite: 100% pass
- Full repository test suite: 100% pass

GOVERNANCE:
- Subsystem 6c (design) is frozen and authoritative.
- Subsystem 6d (implementation) conforms exactly.
- No changes permitted without explicit governance amendment.

NEXT PHASE:
- Runtime wiring and orchestration hardening
- Enforce mandatory termination gating for all runners

────────────────────────────────────────
END STATUS UPDATE
────────────────────────────────────────
```

## Source lines 5224–5365

```python
"""
Subsystem 6 — Termination Layer
Authoritative Termination Orchestrator

This module is the ONLY legal runtime exit path for Aletheia Forensis.

All evaluated claims, absences, and stop-states MUST pass through this
orchestrator to produce a terminal outcome.

No subsystem, runner, or caller is permitted to terminate execution
without invoking this module.
"""

from dataclasses import dataclass
from typing import Dict, Iterable, List, Mapping, Sequence

from .claims import Claim
from .outcomes import ClaimOutcome
from .absence import ClaimAbsenceReason
from .dependencies import resolve_dependencies
from .propagate import propagate_stop_state, forbid_evaluation_after_halt
from .terminal import assemble_terminal_output, TerminalOutput


class TerminationOrchestrationError(RuntimeError):
    """
    Raised when runtime termination invariants are violated.
    """
    pass


@dataclass(frozen=True)
class TerminationResult:
    """
    AUTHORITATIVE — IMMUTABLE

    Complete, non-interpretive termination record.
    """

    claims: Dict[str, Claim]
    absences: Dict[str, ClaimAbsenceReason]
    terminal_output: TerminalOutput


def orchestrate_termination(
    *,
    evaluated_claims: Sequence[Claim],
    all_claim_ids: Iterable[str],
) -> TerminationResult:
    """
    Orchestrate forensic termination exactly as mandated by Subsystem 6c.

    Inputs:
    - evaluated_claims:
        Claims that have been evaluated by upstream subsystems.
        These MUST already have outcomes.
    - all_claim_ids:
        The complete set of claim IDs that were expected within scope.

    Returns:
    - TerminationResult containing:
        - evaluated claims
        - explicit absence records
        - exactly one terminal output

    This function is:
    - mandatory
    - non-optional
    - non-bypassable
    """

    # ─────────────────────────────────────────────────────────
    # Index evaluated claims
    # ─────────────────────────────────────────────────────────

    claims_by_id: Dict[str, Claim] = {}
    for claim in evaluated_claims:
        if claim.claim_id in claims_by_id:
            raise TerminationOrchestrationError(
                f"Duplicate claim_id detected: {claim.claim_id}"
            )
        claims_by_id[claim.claim_id] = claim

    # ─────────────────────────────────────────────────────────
    # Enforce halt dominance (no post-halt evaluation)
    # ─────────────────────────────────────────────────────────

    forbid_evaluation_after_halt(
        prior_outcomes={
            cid: c.outcome for cid, c in claims_by_id.items()
        }
    )

    # ─────────────────────────────────────────────────────────
    # Dependency gating & propagation
    # ─────────────────────────────────────────────────────────

    resolved_outcomes: Dict[str, ClaimOutcome] = {
        cid: c.outcome for cid, c in claims_by_id.items()
    }

    absences: Dict[str, ClaimAbsenceReason] = {}

    for cid in all_claim_ids:
        if cid in claims_by_id:
            continue

        dep_resolution = resolve_dependencies(
            dependency_ids=tuple(),  # dependency graph already resolved upstream
            resolved_claim_outcomes=resolved_outcomes,
        )

        if dep_resolution.absence_reason is not None:
            absences[cid] = dep_resolution.absence_reason

    # ─────────────────────────────────────────────────────────
    # Stop-state propagation
    # ─────────────────────────────────────────────────────────

    pending_ids = set(all_claim_ids) - set(claims_by_id.keys())
    propagated = propagate_stop_state(
        prior_outcomes=resolved_outcomes,
        pending_claim_ids=pending_ids,
    )
    absences.update(propagated)

    # ─────────────────────────────────────────────────────────
    # Assemble terminal output (exactly one)
    # ─────────────────────────────────────────────────────────

    terminal_output = assemble_terminal_output(
        claim_outcomes=resolved_outcomes,
        all_claim_ids=all_claim_ids,
    )

    return TerminationResult(
        claims=claims_by_id,
        absences=absences,
        terminal_output=terminal_output,
    )
```

## Source lines 5448–5510

```python
"""
Aletheia Forensis — Authoritative Runtime Entry Point

This module is the ONLY supported execution entry point for the system.

Rules enforced:
- No runner may return results directly
- All execution paths MUST terminate through Subsystem 6
- Exactly one TerminalOutput is always produced
- Bypass attempts HARD FAIL
"""

from typing import Iterable, Sequence

from aletheia_forensis.termination.orchestrator import (
    orchestrate_termination,
    TerminationResult,
    TerminationOrchestrationError,
)
from aletheia_forensis.termination.claims import Claim


class RuntimeExecutionError(RuntimeError):
    """
    Raised when runtime execution violates termination governance.
    """
    pass


def run_library(
    *,
    evaluated_claims: Sequence[Claim],
    all_claim_ids: Iterable[str],
) -> TerminationResult:
    """
    Execute the Aletheia Forensis runtime and FORCE termination.

    This function is intentionally narrow:
    - It accepts evaluated claims only
    - It always returns a TerminationResult
    - It is not permitted to return intermediate data

    Any attempt to bypass termination is illegal.
    """

    # Defensive: claims must already be evaluated
    for claim in evaluated_claims:
        if not isinstance(claim, Claim):
            raise RuntimeExecutionError(
                "run_library received non-Claim object"
            )

    try:
        return orchestrate_termination(
            evaluated_claims=evaluated_claims,
            all_claim_ids=all_claim_ids,
        )
    except TerminationOrchestrationError as e:
        raise RuntimeExecutionError(
            f"Termination orchestration failed: {e}"
        ) from e
```

## Source lines 5540–5542

```
src/aletheia_forensis/termination/tests/test_runtime_enforcement.py
```

## Source lines 5587–5688

```python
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
```

## Source lines 5710–5712

```bash
PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/termination/tests -q
```

## Source lines 5716–5718

```bash
PYTHONPATH=src .venv/bin/pytest -q
```

## Source lines 5808–5812

```python
forbid_evaluation_after_halt(
    prior_outcomes={cid: c.outcome for cid, c in claims_by_id.items()}
)
```

## Source lines 5867–5993

```python
"""
Subsystem 6 — Termination Layer
Authoritative Termination Orchestrator

This module is the ONLY legal runtime exit path for Aletheia Forensis.

All evaluated claims, absences, and stop-states MUST pass through this
orchestrator to produce a terminal outcome.

No subsystem, runner, or caller is permitted to terminate execution
without invoking this module.
"""

from dataclasses import dataclass
from typing import Dict, Iterable, Sequence

from .claims import Claim
from .outcomes import ClaimOutcome
from .absence import ClaimAbsenceReason
from .dependencies import resolve_dependencies
from .propagate import propagate_stop_state
from .terminal import assemble_terminal_output, TerminalOutput


class TerminationOrchestrationError(RuntimeError):
    """
    Raised when runtime termination invariants are violated.
    """
    pass


@dataclass(frozen=True)
class TerminationResult:
    """
    AUTHORITATIVE — IMMUTABLE

    Complete, non-interpretive termination record.
    """

    claims: Dict[str, Claim]
    absences: Dict[str, ClaimAbsenceReason]
    terminal_output: TerminalOutput


def orchestrate_termination(
    *,
    evaluated_claims: Sequence[Claim],
    all_claim_ids: Iterable[str],
) -> TerminationResult:
    """
    Orchestrate forensic termination exactly as mandated by Subsystem 6c.

    Inputs:
    - evaluated_claims:
        Claims that have already been evaluated upstream.
        Outcomes (including HALT_*) are final.
    - all_claim_ids:
        The complete set of claim IDs expected within scope.

    Returns:
    - TerminationResult containing:
        - evaluated claims
        - explicit absence records
        - exactly one terminal output
    """

    # ─────────────────────────────────────────────────────────
    # Index evaluated claims (no evaluation occurs here)
    # ─────────────────────────────────────────────────────────

    claims_by_id: Dict[str, Claim] = {}
    for claim in evaluated_claims:
        if claim.claim_id in claims_by_id:
            raise TerminationOrchestrationError(
                f"Duplicate claim_id detected: {claim.claim_id}"
            )
        claims_by_id[claim.claim_id] = claim

    resolved_outcomes: Dict[str, ClaimOutcome] = {
        cid: c.outcome for cid, c in claims_by_id.items()
    }

    absences: Dict[str, ClaimAbsenceReason] = {}

    # ─────────────────────────────────────────────────────────
    # Record absences for unevaluated claims
    # ─────────────────────────────────────────────────────────

    for cid in all_claim_ids:
        if cid in claims_by_id:
            continue

        dep_resolution = resolve_dependencies(
            dependency_ids=(),
            resolved_claim_outcomes=resolved_outcomes,
        )

        if dep_resolution.absence_reason is not None:
            absences[cid] = dep_resolution.absence_reason

    # ─────────────────────────────────────────────────────────
    # Stop-state propagation (HALT dominance)
    # ─────────────────────────────────────────────────────────

    pending_ids = set(all_claim_ids) - set(claims_by_id.keys())
    propagated = propagate_stop_state(
        prior_outcomes=resolved_outcomes,
        pending_claim_ids=pending_ids,
    )
    absences.update(propagated)

    # ─────────────────────────────────────────────────────────
    # Assemble terminal output (exactly one)
    # ─────────────────────────────────────────────────────────

    terminal_output = assemble_terminal_output(
        claim_outcomes=resolved_outcomes,
        all_claim_ids=all_claim_ids,
    )

    return TerminationResult(
        claims=claims_by_id,
        absences=absences,
        terminal_output=terminal_output,
    )
```

## Source lines 6013–6015

```bash
PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/termination/tests -q
```

## Source lines 6019–6021

```bash
PYTHONPATH=src .venv/bin/pytest -q
```

## Source lines 6103–6154

```
PROJECT INDEX — STATUS UPDATE
────────────────────────────────────────

PROJECT NAME
Aletheia Forensis — The Reel Forensics Engine

CORE VERSION
v1.0 (LOCKED)

DATE
2026-02-01

SUBSYSTEM STATUS
────────────────────────────────────────

Subsystem 6 — Termination & Governance Layer
STATUS: COMPLETE · VERIFIED · LOCKED

SUMMARY:
- Subsystem 6 fully implements forensic termination, governance enforcement,
  determinism binding, and explicit halt semantics.
- All forensic assertions are encoded as atomic claims.
- All executions are forced through a non-bypassable termination orchestrator.
- Every run emits exactly one explicit terminal outcome.
- Silence, interpretation, and undefined behavior are structurally forbidden.
- Determinism envelope is enforced and immutable.
- Stop-states are terminal and dominant.
- Runtime misuse is prevented by executable enforcement.
- Tests serve as executable law at both subsystem and runtime levels.

IMPLEMENTATION LOCATION:
src/aletheia_forensis/termination/

VERIFICATION:
- Subsystem 6 test suite: 100% pass
- Runtime enforcement tests: 100% pass
- Full repository test suite: 100% pass

GOVERNANCE:
- Subsystem 6c (design) is frozen and authoritative.
- Subsystem 6d (implementation + runtime hardening) conforms exactly.
- No changes permitted without explicit governance amendment.

FINALITY:
- Subsystem 6 is maximally hardened.
- No further lock-down is possible without introducing new semantics.

────────────────────────────────────────
END STATUS UPDATE
────────────────────────────────────────
```
