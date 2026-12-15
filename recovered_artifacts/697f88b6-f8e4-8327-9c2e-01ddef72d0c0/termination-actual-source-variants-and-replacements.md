# Termination original user source and historical replacements

Historical source recovery, 2026-12-15. Raw: `TrueTrace/Aletheia Forensis c_ The Reel Forensics Engine – Project Index_697f88b6-f8e4-8327-9c2e-01ddef72d0c0.raw.json` (blob `23aec198f9baad64f420a74f9e41944837fd790c`); Markdown blob `b2a5cd11bda076cb360a119327405e96ebf33fad`. Historical evidence only, not new authorization or runtime certification.

## Source user message `e4f2e525-4084-4868-9d1d-232ee074156a`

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

---

## Source assistant message `134ba3c1-fb32-4aba-ae9f-4a94534d7fe9`

Here is the **full replacement** for:

**`src/aletheia_forensis/termination/outcomes.py`**

All subchat / subletter references (`6`, `6c`) are removed.  
No semantic, enum, or behavioral changes.

```python
"""
Termination Layer
Claim Outcomes (Authoritative, Closed Set)

This module encodes the ONLY permitted outcomes for forensic claims.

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

### Next file  
Paste: **`src/aletheia_forensis/termination/stop_states.py`**

---

## Source user message `49800642-947f-4468-b97d-0a521e3e40cc`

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

---

## Source assistant message `41cf2790-4039-4906-84ef-f5e03dec6d23`

Here is the **full replacement** for:

**`src/aletheia_forensis/termination/stop_states.py`**

All subsystem / subletter references are removed.  
No enum values, semantics, or behavior changed.

```python
"""
Termination Layer
Stop-States (Terminal, Authoritative)

This module encodes the ONLY permitted stop-states.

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

### Next file  
Paste: **`src/aletheia_forensis/termination/determinism.py`**

---

## Source user message `99c62cfe-159f-40d1-a6d8-0d3c0e44b129`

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

---

## Source assistant message `dbe78059-0ddf-435c-a5bf-b29098dd237c`

Here is the **full replacement** for:

**`src/aletheia_forensis/termination/determinism.py`**

All **Subsystem / subletter references are removed**, while **semantics, fields, and tests remain unchanged**.

```python
"""
Termination Layer
Determinism Envelope (Authoritative)

This module encodes the mandatory determinism envelope bindings
required for every termination-layer artifact.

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

        ANY change requires a new artifact.
        """
        return self != other
```

### Next file  
Paste: **`src/aletheia_forensis/termination/admissibility.py`**

---

## Source user message `846e3cb5-43d3-400c-96ba-d778248c1e2c`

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

---

## Source assistant message `ea01493a-c72f-4214-b42c-a09fd0ea6c45`

Here is the **full replacement** for:

**`src/aletheia_forensis/termination/admissibility.py`**

All **Subsystem / subletter references are removed**, with **no semantic, behavioral, or test impact**.

```python
"""
Termination Layer
Evidence Admissibility Classification (Authoritative)

This module encodes the ONLY permitted admissibility states for evidence.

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

        UNVERIFIED evidence MUST result in UNKNOWN or HALT_* outcomes.
        """
        return status == cls.UNVERIFIED
```

### Next file  
Paste: **`src/aletheia_forensis/termination/scope.py`**

---

## Source user message `186cc47f-0597-4cae-ad4f-4bee6ce19710`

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

---

## Source assistant message `23bcdd5a-c963-4b1c-bd2d-6e515ba44cac`

Here is the **full replacement** for:

**`src/aletheia_forensis/termination/scope.py`**

All **subsystem / subletter references are removed**, with **zero behavioral change** and **no test impact**.

```python
"""
Termination Layer
Evaluation Scope & Exhaustiveness (Authoritative)

This module encodes the ONLY permitted evaluation scopes.

Scope governs whether negative assertions are admissible.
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

        Negative assertions are FORBIDDEN unless scope is EXHAUSTIVE.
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

### Next file  
Paste: **`src/aletheia_forensis/termination/dependencies.py`**

---

## Source user message `7c5713a6-e37a-4074-8688-f5dc4fda0adb`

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

---

## Source assistant message `a8de32e6-9624-411d-84b3-6cbd47e29e48`

Here is the **full replacement** for:

**`src/aletheia_forensis/termination/dependencies.py`**

All **subsystem / subletter references are removed**, semantics are **unchanged**, and this remains **purely declarative and deterministic**.

```python
"""
Termination Layer
Claim Dependency Gating & Propagation (Authoritative)

This module encodes dependency gating rules for claims.

Rules enforced here:
- Claims MUST declare all prerequisites explicitly.
- Claims with unmet dependencies MUST NOT be evaluated.
- Dependency failure propagates UNKNOWN or HALT_* forward.
- No speculative, partial, or reordered evaluation is permitted.

This module performs NO reasoning about evidence or content.
"""

from dataclasses import dataclass
from typing import Mapping, Tuple

from .outcomes import ClaimOutcome
from .absence import ClaimAbsenceReason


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

### Next file  
Paste: **`src/aletheia_forensis/termination/absence.py`**

---

## Source user message `a6488a2f-bc5c-438d-9875-32e4cab2316d`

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

---

## Source assistant message `0ddf4e1d-348c-4aa7-b82b-df81849fc6b9`

Got it. Here is the **full replacement** for:

**`src/aletheia_forensis/termination/absence.py`**

All **subsystem / subletter references are removed**, wording is normalized, and **authoritative semantics are unchanged**.

```python
"""
Termination Layer
Explicit Absence Recording (Authoritative)

This module encodes the ONLY permitted reasons for claim absence.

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

### Next file  
Paste **`src/aletheia_forensis/termination/admissibility.py`**

---

## Source user message `c8fba2c5-d2a5-47c1-b9f7-8c7ef7451f31`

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

---

## Source assistant message `cec1f6d2-7d0b-4262-a3fd-5986e0f2ae2e`

Here is the **full replacement** for:

**`src/aletheia_forensis/termination/admissibility.py`**

All **Subsystem / subletter references are removed**, with **no semantic or behavioral changes**.

```python
"""
Termination Layer
Evidence Admissibility Classification (Authoritative)

This module encodes the ONLY permitted admissibility states for evidence.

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

        UNVERIFIED evidence MUST result in UNKNOWN or HALT_* outcomes.
        """
        return status == cls.UNVERIFIED
```

### Next file  
Paste **`src/aletheia_forensis/termination/propagate.py`**

---

## Source user message `57e675af-e2d9-469b-bd06-95ef4ba1c0c5`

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

---

## Source assistant message `20193463-3402-4894-b422-5df3c09090d9`

Here is the **full replacement** for:

**`src/aletheia_forensis/termination/propagate.py`**

All **subsystem / subletter references are removed**, language is normalized, and **halt semantics are unchanged**.

```python
"""
Termination Layer
Stop-State Propagation (Authoritative)

This module enforces terminal halt propagation semantics.

Rules enforced:
- Stop-states are terminal within scope
- No downstream claims may be evaluated after a halt
- Halt propagation MUST be explicit (HALT_PROPAGATED)
- No fallthrough or recovery is permitted
"""

from typing import Iterable, Mapping, Dict

from .outcomes import ClaimOutcome
from .absence import ClaimAbsenceReason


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

### Next file  
Paste **`src/aletheia_forensis/termination/orchestrator.py`**

---

## Source user message `b5b5af02-f53c-4916-9e85-7c6718eec919`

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

---

## Source assistant message `eeb315f6-6d83-4fc6-931b-7f9b4e19d8e2`

Here is the **full replacement** for:

**`src/aletheia_forensis/termination/orchestrator.py`**

All **subsystem / subletter references are removed**. No functional or semantic changes.

```python
"""
Termination Layer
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
    Orchestrate forensic termination.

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

### Next file  
Paste **`src/aletheia_forensis/termination/claims.py`**

---

## Source user message `e455253e-6c89-4e66-95b6-23d944158f33`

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

---

## Source assistant message `503b3bc8-298a-4872-9777-2a27c77b193e`

Here is the **full replacement** for:

**`src/aletheia_forensis/termination/claims.py`**

All **subsystem / subletter references are removed**, wording is normalized, and **no behavior is changed**.

```python
"""
Termination Layer
Atomic Claim Definition (Authoritative)

This module defines the atomic Claim object used by the termination layer.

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
from typing import Tuple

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

### Next file  
Paste **`src/aletheia_forensis/termination/terminal.py`**

---

## Source user message `d594544c-c28c-497a-9d09-9d76fec7d46a`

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

---

## Source assistant message `1ded611b-05b8-409a-9384-ec8471e07ba0`

Here is the **full replacement** for:

**`src/aletheia_forensis/termination/terminal.py`**

All **subsystem / subletter references are removed**, terminology is normalized, and **behavior is unchanged**.

```python
"""
Termination Layer
Terminal Output Assembly (Authoritative)

This module enforces the terminal output contract.

Rules enforced:
- Every run MUST terminate with exactly one terminal state
- No implicit success is permitted
- Halts dominate completion
- Terminal output is declarative only
"""

from dataclasses import dataclass
from typing import Iterable, Mapping

from .outcomes import ClaimOutcome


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

### Next file  
Paste **`src/aletheia_forensis/termination/scope.py`**

---

## Source user message `0a6b4c2c-522e-4f24-b15e-4dfe602b64b6`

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

---

## Source assistant message `d86ef2fa-2655-4318-99a4-4502fa84bca0`

Here is the **full replacement** for:

**`src/aletheia_forensis/termination/scope.py`**

All **subsystem / subletter references are removed**, wording is normalized, and **semantics are unchanged**.

```python
"""
Termination Layer
Evaluation Scope & Exhaustiveness (Authoritative)

This module encodes the ONLY permitted evaluation scopes.

Scope governs whether negative assertions are admissible.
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

        Negative assertions are FORBIDDEN unless scope is EXHAUSTIVE.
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

### Next file  
Paste **`src/aletheia_forensis/termination/absence.py`**
