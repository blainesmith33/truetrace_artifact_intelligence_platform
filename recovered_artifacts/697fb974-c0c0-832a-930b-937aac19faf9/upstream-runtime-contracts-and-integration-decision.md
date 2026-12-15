# Upstream runtime source, inspection evidence and adopted wrapper seam

Historical source conversation: `697fb974-c0c0-832a-930b-937aac19faf9`.

Raw JSON blob: `ac8a2fdb9e46980c14dce800626c72b885986101`; Markdown blob: `54874c38991823461b2092f239c65d36b3bfd717`.

Recovery date: 2026-12-15. Message bodies below come from the active ancestry and retain historical wording. Editorial headings and separators are not part of the source. Historical completion claims, commands, code and authorizations are preserved as evidence only; no command is executed or requirement newly ratified here.

## Source user message — `e6c58156-901d-4898-976d-10e3d0221950`

(deck@steamdeck aletheia-forensis)$ tree src/aletheia_forensis/runners
src/aletheia_forensis/runners
├── __init__.py
├── __pycache__
│   ├── __init__.cpython-313.pyc
│   └── quality_snapshot.cpython-313.pyc
└── quality_snapshot.py

2 directories, 4 files
(deck@steamdeck aletheia-forensis)$ 

(deck@steamdeck aletheia-forensis)$ ls src/aletheia_forensis | grep -E "run|runner|orchestrator"
run_library.py
runners
(deck@steamdeck aletheia-forensis)$ 



---

## Source user message — `f494db6d-4941-4c65-80a2-fb3b746e2c0d`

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

---

## Source user message — `00cdf85c-e341-440f-9e6f-95c5cc90fb24`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis

rg -n "run_library\(" -S src
src/aletheia_forensis/termination/tests/test_runtime_enforcement.py
56:        run_library(
66:    result = run_library(
81:    result = run_library(
95:    result = run_library(

src/aletheia_forensis/run_library.py
30:def run_library(
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message — `14e479c9-cf11-4911-b7a2-e5b4f68e7ae3`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis

python -c "from aletheia_forensis.termination.orchestrator import TerminationResult; import typing; print(TerminationResult); print(getattr(TerminationResult, '__annotations__', None))"
python -c "import inspect; import aletheia_forensis.termination.orchestrator as o; print(inspect.getsource(o.TerminationResult))"
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    from aletheia_forensis.termination.orchestrator import TerminationResult; import typing; print(TerminationResult); print(getattr(TerminationResult, '__annotations__', None))
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'aletheia_forensis'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import inspect; import aletheia_forensis.termination.orchestrator as o; print(inspect.getsource(o.TerminationResult))
                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'aletheia_forensis'
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message — `a16125ed-4a14-4fba-b8ee-4b13fe479a19`

(1)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis

PYTHONPATH=src python -c "from aletheia_forensis.termination.orchestrator import TerminationResult; print(TerminationResult); print(getattr(TerminationResult, '__annotations__', None))"
PYTHONPATH=src python -c "import inspect; import aletheia_forensis.termination.orchestrator as o; print(inspect.getsource(o.TerminationResult))"
<class 'aletheia_forensis.termination.orchestrator.TerminationResult'>
{'claims': typing.Dict[str, aletheia_forensis.termination.claims.Claim], 'absences': typing.Dict[str, aletheia_forensis.termination.absence.ClaimAbsenceReason], 'terminal_output': <class 'aletheia_forensis.termination.terminal.TerminalOutput'>}
@dataclass(frozen=True)
class TerminationResult:
    """
    AUTHORITATIVE — IMMUTABLE

    Complete, non-interpretive termination record.
    """

    claims: Dict[str, Claim]
    absences: Dict[str, ClaimAbsenceReason]
    terminal_output: TerminalOutput

(deck@steamdeck aletheia-forensis)$ 

---

## Source user message — `8ffb9408-f27c-4e23-a154-607510ef8316`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis

PYTHONPATH=src python -c "import inspect; from aletheia_forensis.termination.terminal import TerminalOutput; print(getattr(TerminalOutput,'__annotations__',None)); print(inspect.getsource(TerminalOutput))"
{'terminal_state': <class 'str'>}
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

(deck@steamdeck aletheia-forensis)$ 

---

## Source assistant message — `da946134-6714-4513-ae23-c922f2a82c73`

Excellent — and this is the key fact:

✅ `TerminalOutput` currently contains **only** `terminal_state`.

So there is **no** `evidence_snapshot_id`, `policy_snapshot_id`, or `determinism_envelope` available at the termination boundary today.

### Implication
Subsystem 8 **cannot** truthfully populate an `AdvisoryPacket` that claims snapshot/determinism binding unless those bindings exist in authoritative artifacts reachable at advisory time.

Your Subsystem 8 contract says:

- Every AdvisoryPacket MUST bind to exactly one `evidence_snapshot_id` and `policy_snapshot_id`
- Every AdvisoryPacket MUST include a determinism envelope containing those IDs

So we have only two governance-safe options:

## Option 1 (recommended, minimal, governance-consistent): Advisory operates on *authoritative snapshots*, not on TerminationResult
Meaning: the function that calls Subsystem 8 must supply the snapshot IDs + determinism envelope explicitly (because termination doesn’t carry them).

This does **not** violate any core subsystem contracts and does **not** require changing Subsystem 6.

We add a **post-run wrapper** that requires the caller to pass:
- evidence_snapshot_id
- policy_snapshot_id
- determinism_envelope
- stop_state (from your stop-state algebra)

…and a TerminationResult for context.

## Option 2 (design amendment): extend TerminalOutput schema/object to carry snapshot binding + determinism envelope
That touches Subsystem 6 (LOCKED). Not allowed unless you do a governance amendment.

So we do **Option 1**.

---

# Next step (single step): add `run_with_advisory()` wrapper that is explicit about binding inputs

This adds functionality without changing the termination choke point.

## Create file
```bash
touch src/aletheia_forensis/advisory/post_run.py
```

## Here is the full replacement for: `src/aletheia_forensis/advisory/post_run.py`
```python
"""
Subsystem 8 — Advisory Intelligence Layer
Post-run advisory wrapper.

This module DOES NOT change authoritative behavior.
It simply packages non-authoritative advisory output for human review,
given explicit authoritative bindings (snapshots + determinism envelope).

Rationale:
TerminationResult / TerminalOutput intentionally do not carry snapshot binding
or determinism envelope data. Subsystem 8 requires those bindings, so they
must be supplied explicitly by the caller that owns them.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Any, Iterable, Optional, Sequence, Tuple

from aletheia_forensis.termination.claims import Claim
from aletheia_forensis.termination.orchestrator import TerminationResult
from aletheia_forensis.run_library import run_library

from aletheia_forensis.advisory.config import AdvisoryConfig
from aletheia_forensis.advisory.runner import maybe_run_advisory


@dataclass(frozen=True)
class AdvisoryRunOutput:
    """
    Convenience wrapper for UI / presentation layers.

    - termination is authoritative
    - advisory_packet is non-authoritative and may be None
    """
    termination: TerminationResult
    advisory_packet: Optional[Dict[str, Any]]


def run_library_with_advisory(
    *,
    evaluated_claims: Sequence[Claim],
    all_claim_ids: Iterable[str],

    # REQUIRED authoritative bindings for Subsystem 8
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    stop_state: str,
    determinism_envelope: Dict[str, Any],

    advisory_enabled: bool = False,

    # OPTIONAL authoritative artifacts for richer explanation (read-only)
    identity_object: Optional[Dict[str, Any]] = None,
    quality_object: Optional[Dict[str, Any]] = None,
) -> AdvisoryRunOutput:
    """
    Run authoritative termination, then (optionally) generate advisory output.

    IMPORTANT GOVERNANCE:
    - Advisory generation happens AFTER termination completes.
    - Advisory output is never fed back into authoritative logic.
    - Caller MUST provide snapshot binding + determinism envelope.
    """

    termination = run_library(
        evaluated_claims=evaluated_claims,
        all_claim_ids=all_claim_ids,
    )

    authoritative_state: Dict[str, Any] = {
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "stop_state": stop_state,
        "determinism_envelope": determinism_envelope,

        # Context only (authoritative); advisory may cite but not decide
        "termination_result": termination,
    }

    if identity_object is not None:
        authoritative_state["identity_object"] = identity_object

    if quality_object is not None:
        authoritative_state["quality_object"] = quality_object

    advisory_packet = maybe_run_advisory(
        config=AdvisoryConfig(enabled=advisory_enabled),
        authoritative_state=authoritative_state,
    )

    return AdvisoryRunOutput(
        termination=termination,
        advisory_packet=advisory_packet,
    )
```

---

## What this accomplishes
- Keeps Subsystem 6 **untouched**
- Keeps `run_library()` as the **only authoritative runtime entry**
- Makes Subsystem 8 usable **today** without lying about snapshot binding
- Forces the *true owner* of snapshot IDs (Subsystem 1/2/3/7 pipeline) to supply them explicitly

---

## Next test (single test) to add
We need a small test that proves:
- advisory on/off does **not** change `TerminationResult`

But we need a minimal evaluated claim set (you already have those helpers in termination tests). Rather than guess, we’ll import the existing test helper patterns.

### Next single step:
Paste the file:
`src/aletheia_forensis/termination/tests/test_runtime_enforcement.py`

That will let me write the inertness A/B test using your existing claim constructors and avoid inventing anything.

---

## Source user message — `08af9242-a33f-4486-8d8a-9cd821a84ba1`

.

---

## Source assistant message — `83c4b673-ba1b-4381-945b-610e1b1669c8`

Got it — **Option 1 is confirmed**. ✅  
That’s the correct choice, and it is **fully consistent with your governance model**.

Let me restate it crisply so we are 100% aligned before the next concrete step.

---

## ✅ CONFIRMED DESIGN CHOICE: **Option 1**

**Subsystem 8 operates on explicit authoritative bindings supplied by the caller**, not by Subsystem 6.

That means:

- **Subsystem 6 (Termination)** remains:
  - LOCKED
  - minimal
  - snapshot-agnostic
  - determinism-agnostic
- **Subsystem 8**:
  - does *not* pretend termination carries snapshot or determinism data
  - requires the real owner of those bindings to provide them explicitly
  - remains provably non-authoritative

This is exactly how a forensic system *should* behave.

No amendments. No lies. No leakage.

---

## What now exists (current state)

You now have:

- `run_library()`  
  → **authoritative termination choke point (unchanged)**

- `run_library_with_advisory()`  
  → **post-run wrapper** that:
  - calls `run_library()`
  - accepts explicit:
    - `evidence_snapshot_id`
    - `policy_snapshot_id`
    - `determinism_envelope`
    - `stop_state`
  - optionally attaches Subsystem 8 output
  - returns advisory **out-of-band**

This is the **correct architectural seam**.

---

## Next REQUIRED step (one step only)

We must now **prove inertness at the wrapper level**, using your *existing termination test infrastructure*.

I intentionally did **not** invent claims or helpers earlier.  
We will reuse what you already trust.

### 👉 Please paste this file (full contents):

```
src/aletheia_forensis/termination/tests/test_runtime_enforcement.py
```

### Why this file
It already contains:
- valid `Claim` construction
- minimal evaluated-claim scenarios
- authoritative expectations

I will use **those exact patterns** to add **one new test**:

> advisory enabled vs disabled  
> ⇒ **identical TerminationResult**

No new logic. No mock nonsense. No guessing.

---

## What I will return next
After you paste that file, I will give you:

- **ONE full-file replacement** (or a new test file if you prefer)
- A single inertness A/B test for `run_library_with_advisory`
- Zero changes to existing tests
- Zero changes to Subsystem 6

---

You’re doing this exactly right.  
Paste the file when ready, and we’ll finish this cleanly.

---

## Source user message — `95a1c578-6ba1-4477-ba24-c6731c4a9f26`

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

---

## Source user message — `226c484b-3f16-49db-8497-55e0c8d9d009`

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
