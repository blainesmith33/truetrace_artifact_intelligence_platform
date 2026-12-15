# Raw JSON Fenced Payload Recovery — Index-c

Source: `TrueTrace/Aletheia Forensis c_ The Reel Forensics Engine – Project Index_697f88b6-f8e4-8327-9c2e-01ddef72d0c0.raw.json`; conversation ID: `697f88b6-f8e4-8327-9c2e-01ddef72d0c0`.

Visible user/assistant/tool message text only. Internal thoughts/reasoning message types excluded. Original raw export unchanged. Credential-like pattern matches are redacted in this derivative; a match is a review lead, not proof of an actual secret.

- Fenced payloads: 67
- Redactions: 0
- Payloads remain historical candidates, not verified current implementation.

## Payload 1

- Message: `00eb7b68-6e60-421a-9eed-3764f9925652` (assistant, channel final)
- Language: `markdown`
- Nearby path hints: `src/aletheia_forensis/archive/README.md`
- Redactions: 0

```markdown
# Subsystem 7 — Naming & Archive: Naming Renderer & Presentation (Implementation)

This directory contains the **implementation-only** artifacts for
**Subsystem 7 — Naming & Archive**.

No design logic lives here. No governance interpretation occurs here.
All behavior is deterministic and schema-enforced.

---

## Scope

This implementation provides:

- A **pure naming renderer** (`render_name`)
- **Locked templates and profiles** (AST-based)
- **Strict filesystem sanitization**
- **Structured diagnostics and hard-fail errors**
- **JSON schemas (v1)** for all inputs and outputs
- **Exhaustive tests** validating policy invariants

This code does **not**:
- Resolve filename collisions
- Apply counters, hashes, or suffixes
- Guess missing fields
- Introduce placeholders
- Perform filesystem I/O
- Execute rename or move actions

---

## Determinism & Governance Binding

Every render is explicitly bound to:

- `naming_template_id` (required)
- `naming_profile_id` (optional)

These identifiers are part of the **determinism envelope**.
Any change to either:
- invalidates prior approvals
- requires a new dry-run plan
- requires explicit human approval via Subsystem 5

The renderer is **pure and side-effect free**.

---

## Renderer Contract

### Input
- Authoritative field values only
- No inference, defaults, or fallback logic
- Missing or empty required fields → **hard-fail**

### Output
Exactly one of:

- **RenderSuccess**
  - `rendered_name`
  - bound template/profile IDs
  - optional structured diagnostics
- **RenderFailure**
  - non-empty list of structured errors
  - no partial success

No free-text messages are ever emitted.

---

## Optional Blocks

Optional blocks are **all-or-nothing**:

- If *any* referenced field inside an optional block is missing or empty,
  the **entire block is omitted**, including all literals and separators.
- No dangling separators are ever produced.

---

## Filesystem Safety

Enforced rules (v1):

- Unicode normalized to **NFC**
- Forbidden characters replaced with `_`
- ASCII control characters removed
- Whitespace collapsed and trimmed
- Trailing dots trimmed
- `"."` or `".."` → hard-fail
- UTF-8 byte length ≤ **240 bytes** (no truncation)

Any sanitization produces structured diagnostics.

---

## Profiles vs Templates

- **Templates** define structure and ordering only
- **Profiles** select which template is used
- Profiles may differ in included fields/order
- Profiles may NOT change semantics or policy rules

---

## Integration Notes

- Naming outputs are **descriptive only**
- They do **not** affect identity, quality, or truth decisions
- Any rename or move action must be routed through:
  **Subsystem 5 — Safety, Dry-Run & Human Approval**

---

## Status

- Design: **LOCKED**
- Implementation: **COMPLETE**
- Tests: **PASSING**
- Safe to integrate into:
  - ArchiveEntry generation
  - NamingProposal (dry-run only)
  - Catalog presentation layers

No further work is required in this directory unless the governing
naming contract is explicitly amended.

```

## Payload 2

- Message: `0ddf4e1d-348c-4aa7-b82b-df81849fc6b9` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/termination/absence.py`
- Redactions: 0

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

## Payload 3

- Message: `1048a37f-f126-45de-854c-ecaeedb4d504` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `src/aletheia_forensis/archive/README.md`, `src/aletheia_forensis/archive/__init__.py`, `src/aletheia_forensis/archive/ids.py`, `src/aletheia_forensis/archive/output.py`, `src/aletheia_forensis/archive/assemble.py`
- Redactions: 0

```text
===== FILE: src/aletheia_forensis/archive/README.md =====
<sed output here>

===== FILE: src/aletheia_forensis/archive/__init__.py =====
<sed output here>
...

```

## Payload 4

- Message: `134ba3c1-fb32-4aba-ae9f-4a94534d7fe9` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/termination/outcomes.py`
- Redactions: 0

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

## Payload 5

- Message: `15fe314b-7ea1-4a03-8240-c42c2293ef1a` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
tree -a -L 5 src/aletheia_forensis

```

## Payload 6

- Message: `1cb8b73b-9f65-4e96-b400-b986a02a8d87` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis
├── core/
│   ├── __init__.py
│   ├── errors.py
│   ├── invariants.py
│   └── types.py
│
├── dev_smoke.py
├── dev_smoke_quality.py
│
├── dupe_mislabel/
│   ├── __init__.py
│   ├── canonical.py
│   ├── correction_plan.py
│   ├── duplicate_cluster.py
│   ├── duplicate_object.py
│   ├── ids.py
│   ├── identity_scope.py
│   ├── mislabel_object.py
│   ├── schemas/
│   ├── validate.py
│   └── tests/
│
├── evidence/
│   ├── __init__.py
│   ├── build.py
│   ├── extractor.py
│   ├── fingerprint.py
│   ├── ids.py
│   ├── object.py
│   ├── snapshot.py
│   ├── schemas/
│   └── tests/
│
├── identity/
│   ├── __init__.py
│   ├── build.py
│   ├── ids.py
│   ├── object.py
│   ├── schemas/
│   └── tests/
│
├── ids/
│   ├── __init__.py
│   └── blake3_ids.py
│
├── policy/
│   ├── __init__.py
│   ├── snapshot.py
│   ├── schemas/
│   └── tests/
│
├── provenance/
│   ├── __init__.py
│   ├── determinism.py
│   └── schemas/
│
├── quality/
│   ├── __init__.py
│   ├── build.py
│   ├── compare.py
│   ├── ids.py
│   ├── object.py
│   ├── schemas/
│   ├── validate.py
│   └── tests/
│
├── runners/
│   ├── __init__.py
│   ├── quality_snapshot.py
│   └── scan_runner.py
│
├── schema/
│   ├── __init__.py
│   └── registry.py
│
├── storage/
│   ├── __init__.py
│   ├── persist.py
│   └── write_once.py
│
├── termination/                     # 🔒 Subsystem 6 (LOCKED)
│   ├── __init__.py
│   ├── absence.py
│   ├── admissibility.py
│   ├── claims.py
│   ├── dependencies.py
│   ├── determinism.py
│   ├── outcomes.py
│   ├── propagate.py
│   ├── scope.py
│   ├── stop_states.py
│   ├── terminal.py
│   ├── validate.py
│   ├── schemas/
│   └── tests/
│
├── toolchain/                       # 🔒 Toolchain Manifest Infra
│   ├── __init__.py
│   ├── build.py
│   ├── ids.py
│   ├── manifest.py
│   ├── persist.py
│   ├── schemas/
│   └── tests/
│
├── util/
│   ├── __init__.py
│   ├── canonical_json.py
│   ├── clock.py
│   └── hashing.py
│
├── run_library.py                   # Primary operational entrypoint
│
└── tests/
    ├── test_determinism_envelope.py
    ├── test_schema_enforcement.py
    └── test_stop_state_algebra.py

```

## Payload 7

- Message: `1ded611b-05b8-409a-9384-ec8471e07ba0` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/termination/terminal.py`
- Redactions: 0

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

## Payload 8

- Message: `20193463-3402-4894-b422-5df3c09090d9` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/termination/propagate.py`
- Redactions: 0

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

## Payload 9

- Message: `21543d70-fdb4-40f6-83b1-a9587734b3b2` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
tree -a -L 5 src/aletheia_forensis

```

## Payload 10

- Message: `23845464-5b8c-4137-ad5a-412b25cdedb3` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `run_library.py`, `src/aletheia_forensis/run_library.py`
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m aletheia_forensis.run_library --help

```

## Payload 11

- Message: `23845464-5b8c-4137-ad5a-412b25cdedb3` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `run_library.py`, `src/aletheia_forensis/run_library.py`
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python src/aletheia_forensis/run_library.py --help

```

## Payload 12

- Message: `23845464-5b8c-4137-ad5a-412b25cdedb3` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/run_library.py`, `run_library.py`
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m aletheia_forensis.dev_smoke
PYTHONPATH=src .venv/bin/python -m aletheia_forensis.dev_smoke_quality

```

## Payload 13

- Message: `23845464-5b8c-4137-ad5a-412b25cdedb3` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
rg -n --hidden --no-ignore-vcs -S "apply_plan|execute_plan|executor|apply_rename|apply_move|os\.rename|Path\.rename|shutil\.move|unlink\(" src/aletheia_forensis

```

## Payload 14

- Message: `23845464-5b8c-4137-ad5a-412b25cdedb3` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
rg -n --hidden --no-ignore-vcs -S "PlanSchema|plan_id|would_happen|DryRunReportSchema|ApprovalRequestSchema" src/aletheia_forensis

```

## Payload 15

- Message: `23845464-5b8c-4137-ad5a-412b25cdedb3` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `run_library.py`
- Redactions: 0

```bash
rg -n --hidden --no-ignore-vcs -S "CatalogOutput|assemble_catalog_output|archive\.build|archive\.assemble" src/aletheia_forensis/run_library.py src/aletheia_forensis/runners

```

## Payload 16

- Message: `23845464-5b8c-4137-ad5a-412b25cdedb3` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m aletheia_forensis.run_library --help

```

## Payload 17

- Message: `23bcdd5a-c963-4b1c-bd2d-6e515ba44cac` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/termination/scope.py`
- Redactions: 0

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

## Payload 18

- Message: `41cf2790-4039-4906-84ef-f5e03dec6d23` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/termination/stop_states.py`
- Redactions: 0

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

## Payload 19

- Message: `503b3bc8-298a-4872-9777-2a27c77b193e` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/termination/claims.py`
- Redactions: 0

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

## Payload 20

- Message: `56ae52f0-af8e-49a0-8e60-f37b76291c4e` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
Aletheia Forensis 9a — Naming & Execution Layer
(Descriptive / Non-Authoritative)

```

## Payload 21

- Message: `5ca479bf-eaab-4ddf-9018-6427b7b71b59` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
rg -n --hidden --no-ignore-vcs "validate_artifact\(" src/aletheia_forensis

```

## Payload 22

- Message: `5ca479bf-eaab-4ddf-9018-6427b7b71b59` (assistant, channel final)
- Language: `python`
- Nearby path hints: none
- Redactions: 0

```python
validate_schema_strict("<schema_key>", artifact_dict)

```

## Payload 23

- Message: `663eef81-dc58-4d62-9404-5e5a4a24ea8c` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/archive/ids.py`
- Redactions: 0

```python
from __future__ import annotations

"""
Archive Subsystem — IDs (IMPLEMENTATION ONLY)

Deterministic ID generation for **Subsystem 7 — Naming & Archive** artifacts.

GOVERNANCE:
- Content-addressed
- Canonical JSON bytes
- Blake3 hashing
- No shared/global ID helpers
"""

from typing import Any, Dict

from blake3 import blake3

from aletheia_forensis.util.canonical_json import canonical_json_bytes


def _canonical_id(payload: Dict[str, Any]) -> str:
    data = canonical_json_bytes(payload)
    h = blake3(data).hexdigest()
    return f"blake3:{h}"


def archive_entry_id(payload: Dict[str, Any]) -> str:
    return _canonical_id(payload)


def unresolved_item_entry_id(payload: Dict[str, Any]) -> str:
    return _canonical_id(payload)


def naming_proposal_id(payload: Dict[str, Any]) -> str:
    return _canonical_id(payload)

```

## Payload 24

- Message: `78427172-90bf-49fb-8562-0e4f6a44c969` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/archive/__init__.py`
- Redactions: 0

```python
"""
Archive Subsystem — Public Surface

This package exposes only the stable, implementation-approved
interfaces for **Subsystem 7 — Naming & Archive**.

Naming & Presentation (v1) is design-locked and deterministic.
"""

from .naming import (
    render_name,
    FieldEnum,
    ErrorCode,
    RenderSuccess,
    RenderFailure,
)

from .naming_templates import (
    NamingTemplate,
    NamingProfile,
    NAMING_TEMPLATES,
    NAMING_PROFILES,
    get_template,
    get_profile,
)

__all__ = [
    # Naming renderer
    "render_name",
    "FieldEnum",
    "ErrorCode",
    "RenderSuccess",
    "RenderFailure",
    # Templates / profiles
    "NamingTemplate",
    "NamingProfile",
    "NAMING_TEMPLATES",
    "NAMING_PROFILES",
    "get_template",
    "get_profile",
]

```

## Payload 25

- Message: `7998f43e-4154-47a7-835e-9e5f102428ee` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
pytest -q
[100%]

```

## Payload 26

- Message: `8d2f9f92-d79c-4425-91cb-ece9a735dfb0` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/archive/output.py`
- Redactions: 0

```python
from __future__ import annotations

"""
Archive Subsystem — Canonical Output Artifacts (IMPLEMENTATION ONLY)

Defines the final, consumable outputs of **Subsystem 7 — Naming & Archive**.

LOCKED GOVERNANCE:
- Outputs are descriptive, not authoritative
- Deterministic ordering
- Evidence- and policy-bound
- Schema version tagging (validation handled elsewhere)
"""

from dataclasses import dataclass, field
from typing import Any, Dict, Tuple

from aletheia_forensis.archive.presentation import (
    ArchiveRow,
    UnresolvedRow,
)


ARCHIVE_LIST_SCHEMA_VERSION = "ArchiveListSchema:1"
UNRESOLVED_LIST_SCHEMA_VERSION = "UnresolvedListSchema:1"
CATALOG_OUTPUT_SCHEMA_VERSION = "CatalogOutputSchema:1"


@dataclass(frozen=True)
class ArchiveList:
    """
    Canonical resolved archive list.
    """
    schema_version: str
    evidence_snapshot_id: str
    policy_snapshot_id: str

    rows: Tuple[ArchiveRow, ...]

    def __post_init__(self):
        if self.schema_version != ARCHIVE_LIST_SCHEMA_VERSION:
            raise ValueError(f"Unsupported schema_version: {self.schema_version}")

        if not self.evidence_snapshot_id or not self.policy_snapshot_id:
            raise ValueError("Missing snapshot binding")

    def to_dict(self) -> Dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "evidence_snapshot_id": self.evidence_snapshot_id,
            "policy_snapshot_id": self.policy_snapshot_id,
            "rows": [row.__dict__ for row in self.rows],
        }


@dataclass(frozen=True)
class UnresolvedList:
    """
    Canonical unresolved / halted archive list.
    """
    schema_version: str
    evidence_snapshot_id: str
    policy_snapshot_id: str

    rows: Tuple[UnresolvedRow, ...]

    def __post_init__(self):
        if self.schema_version != UNRESOLVED_LIST_SCHEMA_VERSION:
            raise ValueError(f"Unsupported schema_version: {self.schema_version}")

        if not self.evidence_snapshot_id or not self.policy_snapshot_id:
            raise ValueError("Missing snapshot binding")

    def to_dict(self) -> Dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "evidence_snapshot_id": self.evidence_snapshot_id,
            "policy_snapshot_id": self.policy_snapshot_id,
            "rows": [row.__dict__ for row in self.rows],
        }


@dataclass(frozen=True)
class CatalogOutput:
    """
    Final output artifact of **Subsystem 7 — Naming & Archive**.

    This is the ONLY object that downstream systems should consume.
    """
    schema_version: str
    evidence_snapshot_id: str
    policy_snapshot_id: str

    archive: ArchiveList
    unresolved: UnresolvedList

    metadata: Dict[str, Any] = field(default_factory=dict)

    def __post_init__(self):
        if self.schema_version != CATALOG_OUTPUT_SCHEMA_VERSION:
            raise ValueError(f"Unsupported schema_version: {self.schema_version}")

        # Cross-check snapshot binding
        if self.archive.evidence_snapshot_id != self.evidence_snapshot_id:
            raise ValueError("Archive snapshot mismatch")

        if self.unresolved.evidence_snapshot_id != self.evidence_snapshot_id:
            raise ValueError("Unresolved snapshot mismatch")

        if self.archive.policy_snapshot_id != self.policy_snapshot_id:
            raise ValueError("Archive policy mismatch")

        if self.unresolved.policy_snapshot_id != self.policy_snapshot_id:
            raise ValueError("Unresolved policy mismatch")

    def to_dict(self) -> Dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "evidence_snapshot_id": self.evidence_snapshot_id,
            "policy_snapshot_id": self.policy_snapshot_id,
            "archive": self.archive.to_dict(),
            "unresolved": self.unresolved.to_dict(),
            "metadata": self.metadata,
        }

```

## Payload 27

- Message: `91e52a27-5f43-4044-be1b-fe85539d8fb0` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
sed -n '1,220p' src/aletheia_forensis/archive/README.md
sed -n '1,140p' src/aletheia_forensis/archive/__init__.py
sed -n '1,220p' src/aletheia_forensis/archive/output.py
sed -n '1,220p' src/aletheia_forensis/archive/assemble.py
sed -n '1,220p' src/aletheia_forensis/archive/ids.py

```

## Payload 28

- Message: `91e52a27-5f43-4044-be1b-fe85539d8fb0` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/archive/README.md`, `src/aletheia_forensis/archive/__init__.py`, `src/aletheia_forensis/archive/output.py`, `src/aletheia_forensis/archive/assemble.py`, `src/aletheia_forensis/archive/ids.py`
- Redactions: 0

```bash
sed -n '1,220p' src/aletheia_forensis/termination/outcomes.py
sed -n '1,220p' src/aletheia_forensis/termination/stop_states.py
sed -n '1,260p' src/aletheia_forensis/termination/dependencies.py
sed -n '1,260p' src/aletheia_forensis/termination/scope.py
sed -n '1,220p' src/aletheia_forensis/termination/propagate.py
sed -n '1,220p' src/aletheia_forensis/termination/determinism.py
sed -n '1,260p' src/aletheia_forensis/termination/orchestrator.py
sed -n '1,220p' src/aletheia_forensis/termination/terminal.py
sed -n '1,220p' src/aletheia_forensis/termination/claims.py
sed -n '1,220p' src/aletheia_forensis/termination/admissibility.py
sed -n '1,120p' src/aletheia_forensis/termination/tests/test_claim_outcomes_closed.py

```

## Payload 29

- Message: `91e52a27-5f43-4044-be1b-fe85539d8fb0` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `eia_forensis/termination/dependencies.py`, `src/aletheia_forensis/termination/scope.py`, `src/aletheia_forensis/termination/propagate.py`, `src/aletheia_forensis/termination/determinism.py`, `src/aletheia_forensis/termination/orchestrator.py`, `src/aletheia_forensis/termination/terminal.py`, `src/aletheia_forensis/termination/claims.py`, `src/aletheia_forensis/termination/admissibility.py`, `src/aletheia_forensis/termination/tests/test_claim_outcomes_closed.py`
- Redactions: 0

```bash
sed -n '1,120p' src/aletheia_forensis/termination/schemas/ClaimSchema_1.json

```

## Payload 30

- Message: `91e52a27-5f43-4044-be1b-fe85539d8fb0` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/termination/propagate.py`, `src/aletheia_forensis/termination/determinism.py`, `src/aletheia_forensis/termination/orchestrator.py`, `src/aletheia_forensis/termination/terminal.py`, `src/aletheia_forensis/termination/claims.py`, `src/aletheia_forensis/termination/admissibility.py`, `src/aletheia_forensis/termination/tests/test_claim_outcomes_closed.py`, `src/aletheia_forensis/termination/schemas/ClaimSchema_1.json`
- Redactions: 0

```bash
sed -n '1,220p' src/aletheia_forensis/safety/evaluator_types.py
sed -n '1,260p' src/aletheia_forensis/safety/evaluator.py
sed -n '1,220p' src/aletheia_forensis/safety/rejection.py

```

## Payload 31

- Message: `9cd06c3a-c57d-4cc9-9ecc-ca47ac699762` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/termination/admissibility.py`
- Redactions: 0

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

## Payload 32

- Message: `9cd06c3a-c57d-4cc9-9ecc-ca47ac699762` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/termination/propagate.py`
- Redactions: 0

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

## Payload 33

- Message: `9cd06c3a-c57d-4cc9-9ecc-ca47ac699762` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/termination/orchestrator.py`
- Redactions: 0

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

## Payload 34

- Message: `9cd06c3a-c57d-4cc9-9ecc-ca47ac699762` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/termination/claims.py`
- Redactions: 0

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

## Payload 35

- Message: `9cd06c3a-c57d-4cc9-9ecc-ca47ac699762` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/termination/terminal.py`
- Redactions: 0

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

## Payload 36

- Message: `9cd06c3a-c57d-4cc9-9ecc-ca47ac699762` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/termination/scope.py`
- Redactions: 0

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

## Payload 37

- Message: `9cd06c3a-c57d-4cc9-9ecc-ca47ac699762` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/termination/dependencies.py`
- Redactions: 0

```python
"""
Termination Layer
Claim Dependency Gating & Propagation (Authoritative)

This module encodes claim dependency gating and propagation rules.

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

## Payload 38

- Message: `9cd06c3a-c57d-4cc9-9ecc-ca47ac699762` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/termination/absence.py`
- Redactions: 0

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

## Payload 39

- Message: `a3cd0ea9-b6a0-4b8f-ad71-c8224b4f32d6` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
sudo pacman -S ripgrep

```

## Payload 40

- Message: `a3cd0ea9-b6a0-4b8f-ad71-c8224b4f32d6` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
rg -n --hidden --no-ignore-vcs -S "\brename\b|\brenaming\b|\brename_plan\b|\bproposed_name\b" src/aletheia_forensis

```

## Payload 41

- Message: `a3cd0ea9-b6a0-4b8f-ad71-c8224b4f32d6` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
rg -n --hidden --no-ignore-vcs -S "\bnaming\b|\btemplate\b|\brender(er|ing)?\b|\bslug\b|\bcanonical[_ ]name\b" src/aletheia_forensis

```

## Payload 42

- Message: `a3cd0ea9-b6a0-4b8f-ad71-c8224b4f32d6` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `archive/naming.py`, `archive/naming_templates.py`, `archive/naming_schemas.py`, `archive/presentation.py`, `archive/output.py`, `run_library.py`
- Redactions: 0

```bash
rg -n --hidden --no-ignore-vcs -S "from aletheia_forensis\.archive|import aletheia_forensis\.archive" src/aletheia_forensis/{evidence,identity,quality,dupe_mislabel,safety,termination}

```

## Payload 43

- Message: `a3cd0ea9-b6a0-4b8f-ad71-c8224b4f32d6` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `_library.py`, `run_library.py`
- Redactions: 0

```bash
rg -n --hidden --no-ignore-vcs -S "target_(path|name)|destination|new_(name|path)|final_(name|path)|filename|filepath" src/aletheia_forensis/safety

```

## Payload 44

- Message: `a3cd0ea9-b6a0-4b8f-ad71-c8224b4f32d6` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
rg -n --hidden --no-ignore-vcs -S "template|render|slug|canonical[_ ]name|filename|rename" src/aletheia_forensis/dupe_mislabel

```

## Payload 45

- Message: `a3cd0ea9-b6a0-4b8f-ad71-c8224b4f32d6` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `termination/orchestrator.py`
- Redactions: 0

```bash
rg -n --hidden --no-ignore-vcs -S "template|render|naming|filename|rename|destination|target_path" src/aletheia_forensis/termination

```

## Payload 46

- Message: `a3cd0ea9-b6a0-4b8f-ad71-c8224b4f32d6` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `termination/orchestrator.py`, `run_library.py`
- Redactions: 0

```bash
rg -n -S "template|render|slug|canonical[_ ]name|format\(|f\".*\{.*\}.*\"" src/aletheia_forensis/run_library.py

```

## Payload 47

- Message: `a3cd0ea9-b6a0-4b8f-ad71-c8224b4f32d6` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/run_library.py`
- Redactions: 0

```bash
rg -n -S "def (render|build|assemble).*(name|naming|archive)|class .*Archive|ArchiveList|Catalog" src/aletheia_forensis/archive

```

## Payload 48

- Message: `a3cd0ea9-b6a0-4b8f-ad71-c8224b4f32d6` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `run_library.py`
- Redactions: 0

```bash
rg -n --hidden --no-ignore-vcs -S "template|render|slug|canonical[_ ]name|rename_plan|naming_templates" src/aletheia_forensis \
  | rg -v "src/aletheia_forensis/archive/"

```

## Payload 49

- Message: `a8de32e6-9624-411d-84b3-6cbd47e29e48` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/termination/dependencies.py`
- Redactions: 0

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

## Payload 50

- Message: `aaec374b-9252-4a24-8264-9c7196422aca` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/archive/assemble.py`
- Redactions: 0

```python
from __future__ import annotations

"""
Archive Subsystem — Final Assembly (IMPLEMENTATION ONLY)

Assembles the final, canonical CatalogOutput artifact from
lower-level **Subsystem 7 — Naming & Archive** components.

LOCKED GOVERNANCE:
- Pure function
- Deterministic
- Snapshot binding enforced
- No I/O
- No inference
"""

from aletheia_forensis.archive.build import CatalogBuildResult
from aletheia_forensis.archive.presentation import (
    build_archive_rows,
    build_unresolved_rows,
)
from aletheia_forensis.archive.output import (
    ArchiveList,
    UnresolvedList,
    CatalogOutput,
    ARCHIVE_LIST_SCHEMA_VERSION,
    UNRESOLVED_LIST_SCHEMA_VERSION,
    CATALOG_OUTPUT_SCHEMA_VERSION,
)


def assemble_catalog_output(
    *,
    build_result: CatalogBuildResult,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
) -> CatalogOutput:
    # Enforce snapshot binding on resolved entries
    for e in build_result.archive_entries:
        if e.evidence_snapshot_id != evidence_snapshot_id:
            raise ValueError("ArchiveEntry evidence_snapshot_id mismatch")
        if e.policy_snapshot_id != policy_snapshot_id:
            raise ValueError("ArchiveEntry policy_snapshot_id mismatch")

    # Enforce snapshot binding on unresolved entries
    for e in build_result.unresolved_entries:
        if e.evidence_snapshot_id != evidence_snapshot_id:
            raise ValueError("UnresolvedItemEntry evidence_snapshot_id mismatch")
        if e.policy_snapshot_id != policy_snapshot_id:
            raise ValueError("UnresolvedItemEntry policy_snapshot_id mismatch")

    archive_rows = build_archive_rows(build_result.archive_entries)
    unresolved_rows = build_unresolved_rows(build_result.unresolved_entries)

    archive_list = ArchiveList(
        schema_version=ARCHIVE_LIST_SCHEMA_VERSION,
        evidence_snapshot_id=evidence_snapshot_id,
        policy_snapshot_id=policy_snapshot_id,
        rows=archive_rows,
    )

    unresolved_list = UnresolvedList(
        schema_version=UNRESOLVED_LIST_SCHEMA_VERSION,
        evidence_snapshot_id=evidence_snapshot_id,
        policy_snapshot_id=policy_snapshot_id,
        rows=unresolved_rows,
    )

    return CatalogOutput(
        schema_version=CATALOG_OUTPUT_SCHEMA_VERSION,
        evidence_snapshot_id=evidence_snapshot_id,
        policy_snapshot_id=policy_snapshot_id,
        archive=archive_list,
        unresolved=unresolved_list,
        metadata={},
    )

```

## Payload 51

- Message: `c29d7f8d-47ba-4940-b2b6-40ac94c7f542` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
rg -n --hidden --no-ignore-vcs -S "\bsubsystem\s*\d+[a-z]\b|\b\d+[a-z]\b" src/aletheia_forensis

```

## Payload 52

- Message: `c29d7f8d-47ba-4940-b2b6-40ac94c7f542` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
rg -n --hidden --no-ignore-vcs -S "\bchat\s*[a-z]\b|\b[a-z]:\s" src/aletheia_forensis

```

## Payload 53

- Message: `c29d7f8d-47ba-4940-b2b6-40ac94c7f542` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
rg -n --hidden --no-ignore-vcs -S "\(\s*[a-z]\s*\)" src/aletheia_forensis

```

## Payload 54

- Message: `c29d7f8d-47ba-4940-b2b6-40ac94c7f542` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
rg -n --hidden --no-ignore-vcs -S "\b[0-9]+[a-z]\s*—|\b[0-9]+[a-z]\s*-|\b[0-9]+[a-z]\s*:" src/aletheia_forensis

```

## Payload 55

- Message: `c29d7f8d-47ba-4940-b2b6-40ac94c7f542` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/archive/README.md`, `src/aletheia_forensis/archive/__init__.py`
- Redactions: 0

```bash
sed -n '1,200p' PATH/TO/FILE

```

## Payload 56

- Message: `c29d7f8d-47ba-4940-b2b6-40ac94c7f542` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
sed -n '1,220p' src/aletheia_forensis/archive/README.md
sed -n '1,120p' src/aletheia_forensis/archive/__init__.py

```

## Payload 57

- Message: `c40f550c-da14-4b54-82cf-1a8802aff668` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
PROJECT: Aletheia Forensis
CHAT: 7a — Naming Convention Subsystem (Primary / Required)
ROLE: IMPLEMENTATION CHAT (Naming / Presentation Layer)
DATE: 2026-02-01
TIMEZONE: America/Phoenix

NON-NEGOTIABLE RULES FOR THIS CHAT
- Implementation ONLY. No subsystem design changes permitted here.
- Subsystems 1–6 are immutable and LOCKED.
- Subsystem numbering has been reordered by importance:
  - 7: Naming Convention Subsystem (THIS CHAT) — PRIMARY / REQUIRED
  - 8: Advisory Intelligence Layer (local AI intelligence layer) — OPTIONAL
  - 9: Content Filtering & Editing — OPTIONAL
- Full-file replacement only. No patch blocks. User does NOT edit. Assistant must provide complete replacement files.
- Governance is LOCKED. If an implementation defect implies a design issue:
  STOP → escalate to the relevant frozen design chat → return here.

────────────────────────────────────────
PROJECT CHARTER (AUTHORITATIVE – DO NOT MODIFY) 🎬
────────────────────────────────────────
Purpose

Aletheia Forensis defines and enforces truth, quality, and correctness for a personal movie library. Its purpose is to:

determine what each video file actually contains

detect and explain errors (mislabels, duplicates, inferior versions)

rank versions by objective playback quality

produce trusted, reviewable outputs, including a complete movie archive list

The system analyzes, explains, and proposes — it never silently acts.

Primary Objectives (priority order)
Establish truth

What movie does each file represent?

Is it mislabeled?

Is it duplicate content?

Enforce correctness

Duplicate content under different names is always an error

Mislabeling must be identified and explained

Assess quality

Quality is objective, explainable, and evidence-based

Visual quality dominates, audio second

Protect data

Read-only by default

No destructive actions without explicit human approval

All actions reversible

Produce trusted outputs

QC reports

Proposed correction plans (dry-run)

Canonical movie archive list

Core Principles (non-negotiable)

Determinism

Evidence over assumption

Safety by design

Human authority

Silence/refusal is preferable to being wrong

Evidence Hierarchy (highest to lowest authority)

Local, verifiable evidence (fingerprints, hashes, runtime, streams, observable playback)

Derived local inference

Online evidence (advisory only)

Descriptive metadata (never authoritative)

Conflicting authoritative evidence halts action.

Identity Rules

A movie identity is defined by:

Title

Release year

Cut / edition

Different cuts are always separate identities.

Quality Rules (locked)

Quality is objective playback quality

Visual > Audio > Evidence Completeness

Any lack of evidence lowers score

Ambiguity is a negative signal

Playback Quality (PQ) is monotonic

Evidence Completeness (EC) may change as evidence is added

Final Constraint

When unsure, the system must stop.

END PROJECT CHARTER
────────────────────────────────────────

GLOBAL GOVERNANCE (LOCKED; APPLIES TO ALL SUBSYSTEMS)
1) Determinism envelope: outputs deterministic iff all identical:
   - file_hash/file_bytes (authoritative)
   - extractor_binary_hash
   - extractor_config_hash
   - schema_version
   - policy_snapshot_id
   - evidence_snapshot_id
   - toolchain_manifest_id
   - model_hash (if used)
   - advisory_retrieval_set_id (if referenced)
   Any change => new evaluation => new artifact IDs.

2) Evidence snapshot binding required:
   Every persisted artifact must reference immutable evidence_snapshot_id and policy_snapshot_id.

3) Schema compatibility & version enforcement:
   Unknown/unsupported schema_version => HARD FAIL.

4) Stop-state algebra is authoritative and exclusive:
   RESOLVED, UNKNOWN, UNKNOWN_PENDING, BLOCKED_HUMAN, CONFLICT, HALT_CONFLICT, HALT_STRUCTURAL
   No aliases or new states permitted.

5) Authoritative vs descriptive boundary:
   Filenames/folders/tags are NEVER authoritative and cannot drive decisions.

6) Advisory outputs are strictly non-authoritative:
   Advisory data may only explain/display; it must never influence decisions, comparisons, or stop-state transitions.

7) Toolchain Manifest is mandatory for any run producing persisted artifacts:
   - toolchain_manifest_id
   - created_utc
   - platform_fingerprint (OS/kernel/arch)
   - tools[] {name, version_string, binary_hash, config_hash (if any)}
   - policy_snapshot_id
   All persisted artifacts must reference toolchain_manifest_id.
   Missing manifest => HARD FAIL.

IMPLEMENTATION BASELINE STATUS
- Full pytest suite passing (confirmed by user on 2026-02-01).
- Subsystems 1–6 implemented and LOCKED:
  evidence/, identity/, quality/, dupe_mislabel/, safety/, termination/, toolchain/ (+ tests)
- Prior operational run: run_library scan started once and stopped early (no further integration assumed).

AUTHORITATIVE REPO TREE ANCHOR (FROM MEMORY; MUST BE RE-PASTED FRESH IN THIS CHAT)
Top-level modules include:
core/, dupe_mislabel/, evidence/, identity/, ids/, policy/, provenance/, quality/,
runners/, schema/, storage/, termination/, toolchain/, util/, run_library.py,
plus dev_smoke scripts and full tests.

IMPORTANT: The user MUST paste a fresh `tree -a -L 5 src/aletheia_forensis` at the start of work.
No inferred files, packages, or symbols may be assumed beyond that pasted tree.

────────────────────────────────────────
SUBSYSTEM 7 (THIS CHAT) — NAMING CONVENTION SUBSYSTEM
────────────────────────────────────────

STATUS: REQUIRED / PRIMARY
SCOPE: Presentation + deterministic rendering ONLY (descriptive; non-authoritative)

PRIMARY PURPOSE
- Produce trusted, reviewable outputs promised by the charter:
  - Canonical movie archive list
  - Deterministic naming outputs (proposed filenames / folder layout)
  - Human-readable catalogs / reports (presentation layer)
- This subsystem consumes authoritative artifacts produced by subsystems 1–6.
- This subsystem MUST NOT influence identity, quality, duplicate, mislabel decisions.
- This subsystem MUST NOT perform any filesystem mutations.
  (Execution / file operations are handled later in Subsystem 9 and must be safety-gated.)

CORE REQUIREMENTS (MUST IMPLEMENT)
1) Naming Template System (user-configurable)
   - Templates are descriptive only.
   - Templates can select fields from authoritative artifacts (identity, quality, etc.).
   - Templates must be versioned and schema-validated (hard fail on mismatch).
   - Rendering must be deterministic (canonical ordering, stable formatting rules).

2) Deterministic Renderer
   - Converts authoritative decisions into:
     - Proposed filename
     - Proposed folder path
     - Proposed “display title” strings
   - Must produce identical output given identical determinism envelope inputs.

3) Archive / Catalog Output
   - Generate a canonical “movie archive list” artifact/output.
   - Must be reviewable and stable.
   - Must clearly label descriptive vs authoritative data.

4) Safety / Termination Integration (read-only)
   - Must respect stop-states:
     - If upstream terminal output is HALT_* / CONFLICT / UNKNOWN, naming output must be explicit and conservative.
   - Must never “paper over” conflicts.
   - Naming may still render “preview strings,” but must clearly show blocked status.

NON-GOALS (EXPLICITLY OUT OF SCOPE FOR 7a)
- No RAG / LoRA / AI model integration (Subsystem 8, optional)
- No content filtering / editing / transcoding (Subsystem 9, optional)
- No rename/delete/move execution (Subsystem 9; requires approvals + scope lock)
- No changes to schemas or governance of subsystems 1–6
- No heuristic identity guessing from filenames (descriptive never authoritative)

DELIVERABLES FOR THIS CHAT (DEFINITION OF DONE)
A) New module/package for naming/presentation (exact location decided in implementation)
   - Includes strict JSON Schemas for:
     - NamingTemplate
     - RenderedNamePreview (or equivalent)
     - ArchiveList output artifact
   - Includes validation + build helpers
   - Includes deterministic IDs (blake3 over canonical JSON)

B) CLI-visible output path
   - A deterministic command/entrypoint (can be `python -m ...` or integrated runner)
   - Generates:
     - archive list output
     - naming preview outputs

C) Tests
   - Schema hard-fail tests
   - Determinism tests (shuffle/order insensitivity)
   - Invariant tests (no authoritative decisions derived from descriptive input)
   - Snapshot binding tests (policy_snapshot_id, evidence_snapshot_id, toolchain_manifest_id present)

WORKFLOW FOR THIS CHAT
1) User pastes fresh repo tree.
2) Assistant identifies where naming/presentation modules should live without conflicting with locked subsystems.
3) Implement schemas/build/validate/persist (write-once/idempotent).
4) Integrate with run_library output reading (read-only).
5) Produce tests and confirm `pytest -q` passes.

IMMEDIATE NEXT STEP
- User will paste:
  - `tree -a -L 5 src/aletheia_forensis`
  - and (if present) any existing naming/archive-related files
- Then implementation begins.

END HANDOFF FOR 7a

```

## Payload 58

- Message: `cec1f6d2-7d0b-4262-a3fd-5986e0f2ae2e` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/termination/admissibility.py`
- Redactions: 0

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

## Payload 59

- Message: `d4376a16-7be7-4c75-a0ed-0a264824e696` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
Aletheia Forensis — Clean Continuation (Chat D)

PROJECT STATUS (AUTHORITATIVE SNAPSHOT)

All subsystems 1–6 are fully implemented, tested, and LOCKED.
Repository passes pytest 100%.

This project is intentionally forensic-grade, determinism-first, and
governance-hardened across all layers.

CORE PURPOSE (NON-NEGOTIABLE)

The core purpose of Aletheia Forensis is:
- Deterministically identify misnamed files
- Detect duplicates and mislabels
- Propose canonical naming and organization
- Enforce safety, approval, and auditability
- Operate at a standard suitable for regulated environments
  (government, finance, infrastructure, archives)

RENAMING IS CORE, NOT OPTIONAL.
It is intentionally descriptive, proposal-based, and safety-gated.

CURRENT ARCHITECTURE (FACTUAL)

Subsystem 1 — Evidence & Fingerprinting
- Complete, deterministic, snapshot-based

Subsystem 2 — Identity Resolution & Cut Logic
- Complete, LOCKED, design-frozen

Subsystem 3 — Quality Assessment
- Complete, advisory data explicitly non-authoritative

Subsystem 4 — Duplicate & Mislabel Detection
- Complete, deterministic, correction plans generated

Subsystem 5 — Safety, Dry-Run & Human Approval
- Complete
- Plan, DryRunReport, ApprovalRequest, ApprovalRecord, RejectionRecord
- Scope locking enforced
- No execution without approval

Subsystem 6 — Termination & Governance Layer
- Complete, LOCKED
- Determinism envelope enforced
- Explicit outcomes, absences, and halts
- Exactly one terminal output per run

Subsystem 6b — Archive: Naming & Presentation (Implementation)
- COMPLETE
- Pure naming renderer
- Deterministic templates and profiles
- No inference
- No filesystem I/O
- Outputs are descriptive only
- Naming does NOT affect identity, quality, or truth decisions

CRITICAL CONFIRMED FACT

There is currently NO filesystem executor.
No module applies approved plans to disk.
No rename/move/delete actions are performed.

This is intentional so far.

WHAT IS MISSING (AND ONLY THIS)

Subsystem 7 (working name): Execution Layer

Responsibilities:
- Consume an APPROVED plan from Subsystem 5
- Enforce scope lock
- Apply filesystem operations (rename/move/delete)
- Be fully deterministic and auditable
- Produce execution records
- Integrate with Termination Layer
- ZERO inference, ZERO policy decisions

No redesign of prior subsystems is permitted.
No renaming logic belongs here.
No authority leakage is permitted.

CURRENT TASK FOR THIS CHAT

Define and implement Subsystem 7:
- Exact inputs
- Exact outputs
- Where it lives in the tree
- How it consumes ApprovalRecords
- How execution is recorded
- How failures are handled
- How termination is invoked

Constraints:
- All existing subsystems remain unchanged
- Naming renderer stays in archive/
- Safety remains authoritative
- Execution must be reversible only via explicit future runs
- No silent behavior

This chat is IMPLEMENTATION-ORIENTED.
No philosophical debate.
No re-litigation of prior subsystems.
No drift.

Proceed accordingly.

```

## Payload 60

- Message: `d86ef2fa-2655-4318-99a4-4502fa84bca0` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/termination/scope.py`
- Redactions: 0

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

## Payload 61

- Message: `dbe78059-0ddf-435c-a5bf-b29098dd237c` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/termination/determinism.py`
- Redactions: 0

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

## Payload 62

- Message: `dc32e80e-b8ad-43e1-a736-95256c04cca8` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/archive/
├── naming.py
├── naming_templates.py
├── naming_schemas.py
├── assemble.py
├── build.py
├── output.py
├── presentation.py
├── schemas/
│   ├── ArchiveEntrySchema_1.json
│   ├── ArchiveListSchema_1.json
│   ├── CatalogOutputSchema_1.json
│   ├── UnresolvedItemEntrySchema_1.json
│   └── UnresolvedListSchema_1.json
├── ids.py
└── tests/
    ├── test_naming_renderer.py
    ├── test_catalog_build.py
    └── test_catalog_assemble.py

```

## Payload 63

- Message: `e8d335c3-7e8e-414c-bdf5-9f60f890c934` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
Scan → Proposal (Plan) → Approval → Execution (or refusal) → Terminal Outcome

```

## Payload 64

- Message: `ea01493a-c72f-4214-b42c-a09fd0ea6c45` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/termination/admissibility.py`
- Redactions: 0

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

## Payload 65

- Message: `eeb315f6-6d83-4fc6-931b-7f9b4e19d8e2` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/termination/orchestrator.py`
- Redactions: 0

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

## Payload 66

- Message: `efa4d623-5370-458e-a2f0-95516e62b91e` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
PROJECT CHARTER: UNKNOWN (PINNED)

```

## Payload 67

- Message: `fe359033-cc12-4c4b-9d82-58bd5f2a6c53` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
tree -a -L 5 src/aletheia_forensis

```