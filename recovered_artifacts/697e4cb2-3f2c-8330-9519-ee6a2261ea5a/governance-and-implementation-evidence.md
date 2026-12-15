# 3b — Governing declarations and implementation history

Original message bodies, not new authorization. Source: TrueTrace/3b. Quality Assessment Engine (PQ _ EC)_697e4cb2-3f2c-8330-9519-ee6a2261ea5a.raw.json.

## user 0689b56b-1063-476b-a4a0-fd7229d6523d

````text
PROJECT: Aletheia Forensis
SUBSYSTEM: Subsystem 3 — Quality Assessment (PQ / EC)
CHAT: Subsystem 3b — IMPLEMENTATION (AUTHORITATIVE)

STATUS:
- DESIGN COMPLETE
- GOVERNANCE LOCKED
- THIS CHAT IS FOR IMPLEMENTATION ONLY

AUTHORITATIVE DESIGN SOURCE:
- Subsystem 3 Design / Specification Chat (Chat 3)
- No new design decisions permitted here
- Any deviation requires reopening Chat 3 explicitly

────────────────────────────────────────
CORE PURPOSE (LOCKED)
────────────────────────────────────────
Subsystem 3 determines objective audiovisual quality for files of the
same movie identity, using only authoritative, immutable evidence.

It answers:
“Given the same movie identity, which version is better, and why?”

It does NOT:
- determine identity
- detect duplicates
- perform actions
- use metadata as a quality proxy
- force decisions under uncertainty

────────────────────────────────────────
GLOBAL GOVERNANCE (APPLIES IN FULL)
────────────────────────────────────────
The following governance rules are fully enforced:

- Evidence Snapshot Binding (LOCKED)
- Schema Compatibility & Version Enforcement (LOCKED)
- Stop-State Algebra (LOCKED)
- Authoritative vs Descriptive Data (LOCKED)
- Advisory Non-Authority (LOCKED)
- Determinism Envelope & Reproducibility (LOCKED)
- No Raw Logs as Authority (LOCKED)

────────────────────────────────────────
QUALITY MODEL (LOCKED)
────────────────────────────────────────

Playback Quality (PQ):
- Objective, ordinal: HIGH | MEDIUM | LOW | UNKNOWN
- Derived ONLY from authoritative EvidenceObjects
- Visual quality dominates audio quality
- Monotonic: once assigned, PQ MUST NOT downgrade
- Downgrade attempt ⇒ HARD_STOP (PQ_MONOTONICITY_VIOLATION)

Evidence Completeness (EC):
- Penalty-based confidence measure
- Driven entirely by PolicySnapshot (no hardcoded penalties)
- Penalizes missing probes, ambiguity, unreadable streams, conflicts
- EC may change as evidence changes

────────────────────────────────────────
PQ SIGNAL ENUMERATION (LOCKED)
────────────────────────────────────────

Visual PQ signals (dominant):
- Resolution & sampling
- Dynamic range & color fidelity (HDR, bit depth, transfer)
- Compression / encode fidelity (only when authoritatively reported)
- Structural correctness (primary stream presence)
- Observable defects (decode errors, corruption)

Audio PQ signals (secondary):
- Codec fidelity
- Channel layout
- Sample rate / bit depth (when meaningful)
- Integrity defects (dropouts, decode errors)

PROHIBITED:
- filenames, paths, metadata tags
- file size or bitrate as proxy (unless policy allows narrowly)
- release/source labels
- advisory or heuristic scores

Minimum evidence required per channel; otherwise PQ = UNKNOWN.

────────────────────────────────────────
COMPARISON RULES (LOCKED)
────────────────────────────────────────
When comparing files of the same identity:

1. If PQ is decisively different → higher PQ wins
2. If PQ equal or not comparable → higher EC wins
3. If PQ and EC both equal → INDISTINGUISHABLE
4. If evidence insufficient → UNKNOWN

Allowed outcomes:
- WINNER
- LOSER
- INDISTINGUISHABLE
- UNKNOWN

No forced winner under ambiguity.

────────────────────────────────────────
SAFETY-COMPATIBLE OUTPUTS (LOCKED)
────────────────────────────────────────
QualityObjects MUST be safe for Subsystem 5 consumption.

QualityObjects MUST declare:
- evidence_ids
- evidence_snapshot_id
- policy_snapshot_id
- comparison outcome
- safety_disposition ∈ { SAFE_FOR_ACTION, REQUIRES_ESCALATION }

Ambiguity, insufficiency, or conflict ⇒ REQUIRES_ESCALATION.

Subsystem 5 may only approve actions when consuming QualityObjects
that are unambiguous, authoritative, and escalation-free.

────────────────────────────────────────
IMPLEMENTATION CONSTRAINTS
────────────────────────────────────────
- Advisory data MUST NOT influence PQ, EC, comparisons, or rankings
- Removing advisory functionality MUST NOT change behavior
- All artifacts MUST validate schema_version strictly
- All artifacts MUST bind determinism envelope inputs
- All failures MUST map to authoritative stop-states

END OF TRANSFER BLOCK
```

## assistant f13d0cc0-2de4-4dab-b24b-86833e4c3dbb

````text
Acknowledged. This chat is now **Subsystem 3b — IMPLEMENTATION (AUTHORITATIVE)** only.  
Design, governance, and semantics are treated as **immutable inputs**.

Below is a **concrete, implementation-ready plan** that maps *exactly* to the locked specification you transferred, with **no new semantics introduced**.

---

# Subsystem 3 — Quality Assessment  
## Implementation Blueprint (Authoritative)

---

## 1. Module Layout (Authoritative)

**Location**
```
src/aletheia_forensis/quality/
```

**Files**
```
quality/
├── __init__.py
├── enums.py              # PQ levels, outcomes, safety dispositions
├── signals.py            # Signal extraction from EvidenceObjects
├── pq.py                 # PQ derivation + monotonicity enforcement
├── ec.py                 # EC penalty computation (policy-driven)
├── compare.py            # Comparison logic (PQ → EC → tie/unknown)
├── object.py             # QualityObject construction & validation
├── errors.py             # Hard-stop exceptions mapped to stop-states
└── schema.py             # Schema version constants + validators
```

No cross-subsystem imports except:
- `evidence.object`
- `evidence.snapshot`
- `core.constants`
- `policies.snapshot` (read-only)

---

## 2. Enums (Locked Vocabulary)

```python
# enums.py

from enum import Enum

class PQLevel(str, Enum):
    HIGH = "HIGH"
    MEDIUM = "MEDIUM"
    LOW = "LOW"
    UNKNOWN = "UNKNOWN"


class ComparisonOutcome(str, Enum):
    WINNER = "WINNER"
    LOSER = "LOSER"
    INDISTINGUISHABLE = "INDISTINGUISHABLE"
    UNKNOWN = "UNKNOWN"


class SafetyDisposition(str, Enum):
    SAFE_FOR_ACTION = "SAFE_FOR_ACTION"
    REQUIRES_ESCALATION = "REQUIRES_ESCALATION"
```

No aliases. No extensions. No defaults.

---

## 3. Signal Extraction (Authoritative-Only)

```python
# signals.py

def extract_visual_signals(evidence_object):
    """
    Returns a dict of visual PQ signals derived ONLY from EvidenceObject.
    Missing required signals must be explicitly marked missing.
    """
    ...


def extract_audio_signals(evidence_object):
    """
    Secondary signals. Must not override visual dominance.
    """
    ...
```

Rules enforced here:
- ❌ filenames, paths, tags
- ❌ bitrate or size unless policy explicitly enables
- ❌ advisory or heuristic data
- ✔ decode errors, corruption flags
- ✔ authoritative stream descriptors only

---

## 4. Playback Quality (PQ) Derivation

```python
# pq.py

from .enums import PQLevel
from .errors import PQMonotonicityViolation

def derive_pq(
    *,
    evidence_object,
    prior_pq: PQLevel | None,
    policy_snapshot
) -> PQLevel:
    """
    - Uses visual signals as dominant
    - Returns UNKNOWN if minimum evidence unmet
    - Enforces monotonicity
    """
```

### Monotonicity Enforcement (Hard Stop)

```python
if prior_pq and new_pq < prior_pq:
    raise PQMonotonicityViolation(
        prior=prior_pq,
        attempted=new_pq
    )
```

This exception **must** map to:
```
HALT_STRUCTURAL
```

No silent downgrade. No override flag. No policy escape hatch.

---

## 5. Evidence Completeness (EC)

```python
# ec.py

def compute_ec(
    *,
    evidence_object,
    policy_snapshot
) -> float:
    """
    - Starts from 1.0
    - Applies penalties ONLY defined in policy
    - Missing probes, ambiguity, unreadable streams
    - No hardcoded penalty values
    """
```

Notes:
- EC is **not ordinal**
- EC may change across snapshots
- EC NEVER overrides PQ

---

## 6. Comparison Logic (Deterministic)

```python
# compare.py

from .enums import ComparisonOutcome

def compare_quality(
    *,
    left_qo,
    right_qo
) -> ComparisonOutcome:
    """
    Applies locked comparison rules in strict order.
    """
```

Exact logic:
1. PQ decisively different → higher PQ wins
2. PQ equal or incomparable → higher EC wins
3. PQ & EC equal → INDISTINGUISHABLE
4. Insufficient evidence → UNKNOWN

No tie-breaking heuristics. No fallback ranking.

---

## 7. QualityObject Construction

```python
# object.py

from .enums import SafetyDisposition

def build_quality_object(
    *,
    evidence_object,
    evidence_snapshot_id,
    policy_snapshot_id,
    pq,
    ec,
    comparison_outcome=None
):
    """
    Produces a schema-valid, deterministic QualityObject.
    """
```

### Mandatory Fields
- `schema_version`
- `quality_object_id` (hash of canonical form)
- `evidence_ids`
- `evidence_snapshot_id`
- `policy_snapshot_id`
- `pq`
- `ec`
- `comparison_outcome`
- `safety_disposition`

### Safety Disposition Rules
```python
SAFE_FOR_ACTION:
    pq != UNKNOWN
    comparison_outcome in {WINNER, LOSER}
    no conflicts
    no ambiguity

Else:
    REQUIRES_ESCALATION
```

---

## 8. Errors → Stop-State Mapping

```python
# errors.py

class PQMonotonicityViolation(Exception):
    stop_state = "HALT_STRUCTURAL"

class SchemaVersionError(Exception):
    stop_state = "HALT_STRUCTURAL"

class PolicyMismatchError(Exception):
    stop_state = "HALT_STRUCTURAL"
```

Every raised error **must declare** its authoritative stop-state.

---

## 9. Schema & Version Enforcement

```python
# schema.py

QUALITY_SCHEMA_VERSION = "QualityObjectSchema:1"

def validate_schema(obj):
    ...
```

Rules:
- Unsupported schema ⇒ **hard fail**
- No coercion
- No silent upgrade/downgrade

---

## 10. Determinism Envelope (Mandatory Inputs)

Every QualityObject hash MUST bind:

- evidence_snapshot_id
- policy_snapshot_id
- evidence_object_id(s)
- extractor_binary_hash
- extractor_config_hash
- schema_version

Change any ⇒ new QualityObject ID.

---

## 11. Test Requirements (Non-Negotiable)

You must have tests for:

- PQ monotonicity violation ⇒ HALT_STRUCTURAL
- Missing visual evidence ⇒ PQ.UNKNOWN
- Policy-driven EC penalties only
- Advisory data removal ⇒ **identical outputs**
- Deterministic ID reproduction
- Comparison outcome exhaustiveness

---

## 12. What You Should Implement First (Recommended Order)

1. `enums.py`
2. `errors.py`
3. `schema.py`
4. `signals.py`
5. `pq.py`
6. `ec.py`
7. `object.py`
8. `compare.py`
9. Tests

---

## Final Authority Statement

Everything above is a **direct mechanical transcription** of the locked design you provided.  
No new interpretation, flexibility, or heuristic has been added.

When ready, say **one** of the following and we proceed immediately:

- `START IMPLEMENTATION: enums.py`
- `START IMPLEMENTATION: signals.py`
- `START IMPLEMENTATION: pq.py`
- `START IMPLEMENTATION: full subsystem skeleton`

No design discussion will occur in this chat.
```

## assistant 7af94b7b-c1fe-4dc9-ab70-cb16f33fcd63

````text
Acknowledged — and thank you for the correction. You’re right, and this is now **formally aligned**.

---

## 🔒 AUTHORITATIVE CHAT DECLARATION

**PROJECT:** Aletheia Forensis  
**SUBSYSTEM:** Subsystem 3 — Quality Assessment (PQ / EC)  
**CHAT:** **3b — Quality Assessment Engine (PQ / EC) — IMPLEMENTATION (AUTHORITATIVE)**  

**STATUS**
- DESIGN COMPLETE  
- GOVERNANCE LOCKED  
- IMPLEMENTATION ONLY  
- NO DESIGN MODIFICATIONS PERMITTED  

**AUTHORITATIVE SOURCES**
- Subsystem 3 Design / Specification Chat (Chat 3)
- The transfer block you pasted **in full** is binding and complete

This chat now **inherits that block verbatim as its governing contract**.  
Nothing from earlier drafts, summaries, or interpretations supersedes it.

---

## 🧭 Operational Reset (Important)

To be explicit and unambiguous:

- The copy/paste transfer block **is accepted as-is**
- It is now the **sole authoritative definition** for Subsystem 3 behavior
- I will **not re-summarize, reinterpret, or restate** it unless you ask
- All further responses will assume:
  - PQ / EC semantics are final
  - Stop-states, monotonicity, and policy binding are enforced
  - Advisory data is permanently non-authoritative
  - This chat is implementation-only

If I violate this again, that’s on me — not ambiguity in your instructions.

---

## Next Step (Your Control)

Tell me exactly how you want to proceed, for example:

- `Implement Subsystem 3 module skeleton`
- `Implement PQ derivation code`
- `Implement EC penalty engine`
- `Define QualityObject schema + builder`
- `Write tests first`

I will:
- Work **only** inside Subsystem 3
- Respect the locked governance without reinterpretation
- Produce code that is mechanically traceable to Chat 3

You have the floor.
```

## assistant 4daf97e6-9799-4f33-bfac-baa8d8fea974

````text
Got it. We’ll treat this as a **systematic implementation burn-down**: we keep iterating until Subsystem 3 is fully implemented, validated, and test-complete.

One important governance housekeeping item first:

## Charter insertion requirement
Your project memory says: **“The authoritative Project Charter … must always be included verbatim at the start of each subsystem chat before subsystem-specific content.”**  
I **don’t have the verbatim charter text in this chat**, so I can’t satisfy “verbatim” without you pasting it. I won’t invent it.

**Action for you:** paste the locked Project Charter block at the top of this chat (exactly as-is from the charter chat).  
**Meanwhile**, we can still continue implementing Subsystem 3 code; the charter paste is a documentation/governance formality.

---

# Subsystem 3b Implementation Burn-down Plan
We’ll “drill down through everything” in this order, producing code + tests at each stage:

1. **Authoritative surface area**
   - Add `quality/` package, enums, errors, schema version constant.
2. **QualityObject schema + validation**
   - Define `QualityObjectSchema:1` JSON schema
   - Strict validation function (hard-fail unsupported versions)
3. **Canonical serialization + IDs**
   - Canonical JSON bytes
   - `quality_object_id = blake3(canonical_bytes)` with your existing `blake3:` prefix conventions
4. **Signal extraction**
   - Extract ONLY from EvidenceObjects (no descriptive data)
   - Represent missing/ambiguous evidence explicitly (for EC + PQ UNKNOWN)
5. **PQ derivation**
   - Minimum evidence gating → PQ=UNKNOWN
   - Visual-dominant logic
   - Monotonicity check → HARD_STOP / HALT_STRUCTURAL
6. **EC computation**
   - 100% policy-driven penalties
   - No hardcoded values
7. **Comparison**
   - Locked rules: PQ → EC → indistinguishable → unknown
8. **Safety disposition**
   - SAFE_FOR_ACTION only when unambiguous and escalation-free
9. **Tests**
   - Determinism + idempotence
   - Schema strictness
   - PQ unknown gating
   - PQ monotonicity hard-stop
   - EC policy-only penalties
   - Comparison outcomes exhaustiveness
   - “Remove advisory code → identical outputs” (regression invariant)

---

# Start with concrete code: package skeleton (drop-in)
Below is a **minimal, compiling skeleton** you can paste in. It intentionally does **not** introduce new semantics; it just creates the authoritative scaffolding we’ll fill in next.

## 1) Create folder
```bash
mkdir -p src/aletheia_forensis/quality
```

## 2) `src/aletheia_forensis/quality/__init__.py`
```python
"""
Subsystem 3 — Quality Assessment (PQ / EC)

IMPLEMENTATION ONLY.
All behavior is governed by the locked Subsystem 3 design/spec chat.
"""
```

## 3) `src/aletheia_forensis/quality/enums.py`
```python
from enum import Enum


class PQLevel(str, Enum):
    HIGH = "HIGH"
    MEDIUM = "MEDIUM"
    LOW = "LOW"
    UNKNOWN = "UNKNOWN"


class ComparisonOutcome(str, Enum):
    WINNER = "WINNER"
    LOSER = "LOSER"
    INDISTINGUISHABLE = "INDISTINGUISHABLE"
    UNKNOWN = "UNKNOWN"


class SafetyDisposition(str, Enum):
    SAFE_FOR_ACTION = "SAFE_FOR_ACTION"
    REQUIRES_ESCALATION = "REQUIRES_ESCALATION"
```

## 4) `src/aletheia_forensis/quality/schema.py`
```python
QUALITY_SCHEMA_VERSION = "QualityObjectSchema:1"
```

## 5) `src/aletheia_forensis/quality/errors.py`
```python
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
```

---

# Next drill-down item (we do this immediately)
**Next file to implement:** `quality/object.py` (QualityObject structure, canonical serialization, deterministic ID, and strict schema validation hook).

To do that correctly, I need to match your existing project conventions for:
- `blake3:` id formatting helper (where it lives)
- canonical JSON function (if you already have one in core/identity/evidence)
- how you structure persisted artifacts (folder layout and write-once rules)

If you paste **the current `tree -a -L 3 src/aletheia_forensis`** (or at least show me where the hash/canonical-json helpers live), I’ll write `object.py` and the first test module in the same message.

No design questions — just wiring to your existing conventions so we don’t fork patterns.
```

## user 27d4ae31-71db-45eb-8667-764597958bfa

````text
from __future__ import annotations

from typing import Any, Dict, Iterable, Optional
import json

from aletheia_forensis.core.constants import HASH_PREFIX
from aletheia_forensis.core.hashing import blake3_hash
from aletheia_forensis.core.serialization import canonical_json_bytes

from .schema import QUALITY_SCHEMA_VERSION
from .enums import PQLevel, ComparisonOutcome, SafetyDisposition
from .errors import SchemaVersionError


class QualityObject:
    """
    Authoritative QualityObject for Subsystem 3 (PQ / EC).

    Immutable, deterministic, schema-bound.
    """

    def __init__(
        self,
        *,
        schema_version: str,
        evidence_ids: Iterable[str],
        evidence_snapshot_id: str,
        policy_snapshot_id: str,
        pq: PQLevel,
        ec: float,
        comparison_outcome: Optional[ComparisonOutcome],
        safety_disposition: SafetyDisposition,
        determinism_envelope: Dict[str, Any],
    ):
        if schema_version != QUALITY_SCHEMA_VERSION:
            raise SchemaVersionError(
                f"Unsupported QualityObject schema_version: {schema_version}"
            )

        self.schema_version = schema_version
        self.evidence_ids = tuple(sorted(evidence_ids))
        self.evidence_snapshot_id = evidence_snapshot_id
        self.policy_snapshot_id = policy_snapshot_id
        self.pq = pq
        self.ec = float(ec)
        self.comparison_outcome = comparison_outcome
        self.safety_disposition = safety_disposition
        self.determinism_envelope = determinism_envelope

        self.quality_object_id = self._compute_id()

    # ──────────────────────────────────────────────────────────────
    # Deterministic identity
    # ──────────────────────────────────────────────────────────────

    def _canonical_dict(self) -> Dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "evidence_ids": self.evidence_ids,
            "evidence_snapshot_id": self.evidence_snapshot_id,
            "policy_snapshot_id": self.policy_snapshot_id,
            "pq": self.pq.value,
            "ec": self.ec,
            "comparison_outcome": (
                self.comparison_outcome.value
                if self.comparison_outcome is not None
                else None
            ),
            "safety_disposition": self.safety_disposition.value,
            "determinism_envelope": self.determinism_envelope,
        }

    def _compute_id(self) -> str:
        canonical_bytes = canonical_json_bytes(self._canonical_dict())
        digest = blake3_hash(canonical_bytes)
        return f"{HASH_PREFIX}{digest}"

    # ──────────────────────────────────────────────────────────────
    # Serialization
    # ──────────────────────────────────────────────────────────────

    def to_dict(self) -> Dict[str, Any]:
        d = self._canonical_dict()
        d["quality_object_id"] = self.quality_object_id
        return d

    def to_json(self) -> str:
        return json.dumps(self.to_dict(), indent=2, sort_keys=True)
```

## user c50c6aa2-e702-4390-8f07-683574fb7ba7

````text
you keep violating my rules. one at a time, step by step. not do these 15 things...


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
```

## user dca9aad4-b9c0-4c0e-b441-f860a2c6c2ef

````text
(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/tests/test_quality_ec_min.py
......F                                                                                                      [100%]
===================================================== FAILURES =====================================================
_____________________ test_ec_applies_missing_audio_decode_error_probe_penalty_when_configured _____________________

    def test_ec_applies_missing_audio_decode_error_probe_penalty_when_configured():
        ev = _FakeEvidence(has_video=True)  # audio is None, so decode probe is missing
        policy = _PolicyAttr({"missing_audio_decode_error_probe": 0.15})
    
        r = compute_ec(evidence_object=ev, policy_snapshot=policy)
    
>       assert r.ec == 0.85
E       assert 1.0 == 0.85
E        +  where 1.0 = ECResult(ec=1.0, penalties_applied=()).ec

src/aletheia_forensis/tests/test_quality_ec_min.py:104: AssertionError
============================================= short test summary info ==============================================
FAILED src/aletheia_forensis/tests/test_quality_ec_min.py::test_ec_applies_missing_audio_decode_error_probe_penalty_when_configured - assert 1.0 == 0.85
(1)(deck@steamdeck aletheia-forensis)$ 
```

## user c939ff74-be08-4def-ae99-bd75efaa7f31

````text
(1)(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/tests/test_quality_ec_min.py
......F                                                                                                      [100%]
===================================================== FAILURES =====================================================
_____________________ test_ec_applies_missing_audio_decode_error_probe_penalty_when_configured _____________________

    def test_ec_applies_missing_audio_decode_error_probe_penalty_when_configured():
        # audio stream exists, but decode_errors probe missing (FakeAudio.decode_errors=None)
        ev = _FakeEvidence(has_video=True, has_audio=True)
        policy = _PolicyAttr({"missing_audio_decode_error_probe": 0.15})
    
        r = compute_ec(evidence_object=ev, policy_snapshot=policy)
    
>       assert r.ec == 0.85
E       assert 1.0 == 0.85
E        +  where 1.0 = ECResult(ec=1.0, penalties_applied=()).ec

src/aletheia_forensis/tests/test_quality_ec_min.py:118: AssertionError
============================================= short test summary info ==============================================
FAILED src/aletheia_forensis/tests/test_quality_ec_min.py::test_ec_applies_missing_audio_decode_error_probe_penalty_when_configured - assert 1.0 == 0.85
(1)(deck@steamdeck aletheia-forensis)$ 
```

## user b8cec8ac-c039-484e-aac0-a2153c57109c

````text
(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/tests/test_quality_object_schema_v1.py
F                                                                                                            [100%]
===================================================== FAILURES =====================================================
_________________________________ test_quality_object_schema_v1_validation_passes __________________________________

    def test_quality_object_schema_v1_validation_passes():
        ev = _FakeEvidence()
        policy = _FakePolicy()
    
        determinism = {
            "schema_version": QUALITY_SCHEMA_VERSION,
            "evidence_snapshot_id": _fake_id("e"),
            "policy_snapshot_id": _fake_id("p"),
            "extractor_binary_hash": _fake_id("b"),
            "extractor_config_hash": _fake_id("c"),
        }
    
        qo = build_quality_object(
            evidence_object=ev,
            evidence_object_id=_fake_id("a"),
            evidence_snapshot_id=determinism["evidence_snapshot_id"],
            policy_snapshot_id=determinism["policy_snapshot_id"],
            policy_snapshot=policy,
            prior_pq=None,
            comparison_outcome=None,
            determinism_envelope=determinism,
        )
    
>       validate_quality_object_strict(qo.to_dict())

src/aletheia_forensis/tests/test_quality_object_schema_v1.py:79: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/quality/validate.py:18: in validate_quality_object_strict
    jsonschema.validate(instance=obj, schema=schema)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

instance = {'comparison_outcome': None, 'determinism_envelope': {'evidence_snapshot_id': 'blake3:eeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee...p', ...}, 'ec': 1.0, 'evidence_ids': ('blake3:aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa',), ...}
schema = {'$id': 'QualityObjectSchema:1', '$schema': 'https://json-schema.org/draft/2020-12/schema', 'additionalProperties': Fa...nce_ids': {'items': {'pattern': '^blake3:[0-9a-f]{64}$', 'type': 'string'}, 'minItems': 1, 'type': 'array'}, ...}, ...}
cls = <class 'jsonschema.validators.Draft202012Validator'>, args = (), kwargs = {}
validator = Draft202012Validator(schema={'$id': 'QualityObjectSchema:1', '$schema': 'https://json...020-12/schema', 'additionalPro...pattern': '^blake3:[0-9a-f]{64}$', 'type': 'string'}, 'minItems': 1, 'type': 'array'}, ...}, ...}, format_checker=None)
error = <ValidationError: "'blake3:pppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppp' does not match '^blake3:[0-9a-f]{64}$'">

    def validate(instance, schema, cls=None, *args, **kwargs):  # noqa: D417
        """
        Validate an instance under the given schema.
    
            >>> validate([2, 3, 4], {"maxItems": 2})
            Traceback (most recent call last):
                ...
            ValidationError: [2, 3, 4] is too long
    
        :func:`~jsonschema.validators.validate` will first verify that the
        provided schema is itself valid, since not doing so can lead to less
        obvious error messages and fail in less obvious or consistent ways.
    
        If you know you have a valid schema already, especially
        if you intend to validate multiple instances with
        the same schema, you likely would prefer using the
        `jsonschema.protocols.Validator.validate` method directly on a
        specific validator (e.g. ``Draft202012Validator.validate``).
    
    
        Arguments:
    
            instance:
    
                The instance to validate
    
            schema:
    
                The schema to validate with
    
            cls (jsonschema.protocols.Validator):
    
                The class that will be used to validate the instance.
    
        If the ``cls`` argument is not provided, two things will happen
        in accordance with the specification. First, if the schema has a
        :kw:`$schema` keyword containing a known meta-schema [#]_ then the
        proper validator will be used. The specification recommends that
        all schemas contain :kw:`$schema` properties for this reason. If no
        :kw:`$schema` property is found, the default validator class is the
        latest released draft.
    
        Any other provided positional and keyword arguments will be passed
        on when instantiating the ``cls``.
    
        Raises:
    
            `jsonschema.exceptions.ValidationError`:
    
                if the instance is invalid
    
            `jsonschema.exceptions.SchemaError`:
    
                if the schema itself is invalid
    
        .. rubric:: Footnotes
        .. [#] known by a validator registered with
            `jsonschema.validators.validates`
    
        """
        if cls is None:
            cls = validator_for(schema)
    
        cls.check_schema(schema)
        validator = cls(schema, *args, **kwargs)
        error = exceptions.best_match(validator.iter_errors(instance))
        if error is not None:
>           raise error
E           jsonschema.exceptions.ValidationError: 'blake3:pppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppp' does not match '^blake3:[0-9a-f]{64}$'
E           
E           Failed validating 'pattern' in schema['properties']['policy_snapshot_id']:
E               {'type': 'string', 'pattern': '^blake3:[0-9a-f]{64}$'}
E           
E           On instance['policy_snapshot_id']:
E               'blake3:pppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppp'

.venv/lib/python3.13/site-packages/jsonschema/validators.py:1332: ValidationError
============================================= short test summary info ==============================================
FAILED src/aletheia_forensis/tests/test_quality_object_schema_v1.py::test_quality_object_schema_v1_validation_passes - jsonschema.exceptions.ValidationError: 'blake3:pppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppppp...
(1)(deck@steamdeck aletheia-forensis)$ 
```

## user f78eb67f-1580-483c-bbf3-72800cbdcc58

````text
(1)(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/tests/test_quality_object_schema_v1.py
F                                                                                                            [100%]
===================================================== FAILURES =====================================================
_________________________________ test_quality_object_schema_v1_validation_passes __________________________________

    def test_quality_object_schema_v1_validation_passes():
        ev = _FakeEvidence()
        policy = _FakePolicy()
    
        determinism = {
            "schema_version": QUALITY_SCHEMA_VERSION,
            "evidence_snapshot_id": _fake_id("e"),
            "policy_snapshot_id": _fake_id("a"),
            "extractor_binary_hash": _fake_id("b"),
            "extractor_config_hash": _fake_id("c"),
        }
    
        qo = build_quality_object(
            evidence_object=ev,
            evidence_object_id=_fake_id("d"),
            evidence_snapshot_id=determinism["evidence_snapshot_id"],
            policy_snapshot_id=determinism["policy_snapshot_id"],
            policy_snapshot=policy,
            prior_pq=None,
            comparison_outcome=None,
            determinism_envelope=determinism,
        )
    
>       validate_quality_object_strict(qo.to_dict())

src/aletheia_forensis/tests/test_quality_object_schema_v1.py:84: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/quality/validate.py:18: in validate_quality_object_strict
    jsonschema.validate(instance=obj, schema=schema)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

instance = {'comparison_outcome': None, 'determinism_envelope': {'evidence_snapshot_id': 'blake3:eeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee...a', ...}, 'ec': 1.0, 'evidence_ids': ('blake3:dddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddd',), ...}
schema = {'$id': 'QualityObjectSchema:1', '$schema': 'https://json-schema.org/draft/2020-12/schema', 'additionalProperties': Fa...nce_ids': {'items': {'pattern': '^blake3:[0-9a-f]{64}$', 'type': 'string'}, 'minItems': 1, 'type': 'array'}, ...}, ...}
cls = <class 'jsonschema.validators.Draft202012Validator'>, args = (), kwargs = {}
validator = Draft202012Validator(schema={'$id': 'QualityObjectSchema:1', '$schema': 'https://json...020-12/schema', 'additionalPro...pattern': '^blake3:[0-9a-f]{64}$', 'type': 'string'}, 'minItems': 1, 'type': 'array'}, ...}, ...}, format_checker=None)
error = <ValidationError: "('blake3:dddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddd',) is not of type 'array'">

    def validate(instance, schema, cls=None, *args, **kwargs):  # noqa: D417
        """
        Validate an instance under the given schema.
    
            >>> validate([2, 3, 4], {"maxItems": 2})
            Traceback (most recent call last):
                ...
            ValidationError: [2, 3, 4] is too long
    
        :func:`~jsonschema.validators.validate` will first verify that the
        provided schema is itself valid, since not doing so can lead to less
        obvious error messages and fail in less obvious or consistent ways.
    
        If you know you have a valid schema already, especially
        if you intend to validate multiple instances with
        the same schema, you likely would prefer using the
        `jsonschema.protocols.Validator.validate` method directly on a
        specific validator (e.g. ``Draft202012Validator.validate``).
    
    
        Arguments:
    
            instance:
    
                The instance to validate
    
            schema:
    
                The schema to validate with
    
            cls (jsonschema.protocols.Validator):
    
                The class that will be used to validate the instance.
    
        If the ``cls`` argument is not provided, two things will happen
        in accordance with the specification. First, if the schema has a
        :kw:`$schema` keyword containing a known meta-schema [#]_ then the
        proper validator will be used. The specification recommends that
        all schemas contain :kw:`$schema` properties for this reason. If no
        :kw:`$schema` property is found, the default validator class is the
        latest released draft.
    
        Any other provided positional and keyword arguments will be passed
        on when instantiating the ``cls``.
    
        Raises:
    
            `jsonschema.exceptions.ValidationError`:
    
                if the instance is invalid
    
            `jsonschema.exceptions.SchemaError`:
    
                if the schema itself is invalid
    
        .. rubric:: Footnotes
        .. [#] known by a validator registered with
            `jsonschema.validators.validates`
    
        """
        if cls is None:
            cls = validator_for(schema)
    
        cls.check_schema(schema)
        validator = cls(schema, *args, **kwargs)
        error = exceptions.best_match(validator.iter_errors(instance))
        if error is not None:
>           raise error
E           jsonschema.exceptions.ValidationError: ('blake3:dddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddd',) is not of type 'array'
E           
E           Failed validating 'type' in schema['properties']['evidence_ids']:
E               {'type': 'array',
E                'minItems': 1,
E                'items': {'type': 'string', 'pattern': '^blake3:[0-9a-f]{64}$'}}
E           
E           On instance['evidence_ids']:
E               ('blake3:dddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddd',)

.venv/lib/python3.13/site-packages/jsonschema/validators.py:1332: ValidationError
============================================= short test summary info ==============================================
FAILED src/aletheia_forensis/tests/test_quality_object_schema_v1.py::test_quality_object_schema_v1_validation_passes - jsonschema.exceptions.ValidationError: ('blake3:ddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddd...
(1)(deck@steamdeck aletheia-forensis)$ 
```

## assistant 74779a79-a01a-432a-81de-82fe99f9a338

````text
Understood. We **freeze 3b now** and produce a **clean, authoritative transfer block** you can paste verbatim to start **Subsystem 3c**.

Below is a **single copy/paste block**, structured exactly like your other subsystem transitions, with **no implementation steps**, only state, scope, and what is complete vs remaining.

---

```
SUBSYSTEM STATUS UPDATE (LOCKED)

PROJECT: Aletheia Forensis
SUBSYSTEM: Subsystem 3 — Quality Assessment (PQ / EC)
CHAT ROLE: IMPLEMENTATION (3b) — CLOSED / FROZEN

PHASE STATUS:
- DESIGN: COMPLETE (LOCKED)
- IMPLEMENTATION: PARTIALLY COMPLETE
- GOVERNANCE: FULLY APPLIED

AUTHORITATIVE DESIGN SOURCE:
- Subsystem 3 Design / Specification Chat (Chat 3)

GOVERNANCE (ALL ENFORCED):
- Evidence Snapshot Binding
- Schema Compatibility & Version Enforcement
- Stop-State Algebra
- Authoritative vs Descriptive Data
- Advisory Non-Authority
- Determinism Envelope & Reproducibility
- No Raw Logs as Authority

────────────────────────────────────────
IMPLEMENTATION STATE (AS OF CHAT 3b CLOSE)
────────────────────────────────────────

IMPLEMENTED AND VERIFIED (TESTED):

✔ Playback Quality (PQ)
- Visual-dominant PQ derivation
- Minimum evidence gating → PQ.UNKNOWN
- Strict monotonicity enforcement
- PQMonotonicityViolation → HALT_STRUCTURAL
- Tests:
  - PQ downgrade hard-stop
  - PQ.UNKNOWN on missing visual evidence

✔ Evidence Completeness (EC)
- Penalty-based EC computation
- EC driven entirely by PolicySnapshot.ec_penalties
- Implemented penalty codes:
  - missing_primary_video_stream
  - missing_video_decode_error_probe
  - missing_video_corruption_probe
  - missing_primary_audio_stream
  - missing_audio_decode_error_probe
  - missing_audio_dropout_probe
- Tests cover each penalty independently
- No hardcoded penalty values

✔ Comparison Logic
- Locked comparison rules:
  1) PQ dominates
  2) EC breaks ties
  3) INDISTINGUISHABLE when equal
  4) UNKNOWN when insufficient evidence
- Pairwise comparison builder implemented
- Determinism envelope binds comparator QualityObject ID

✔ QualityObject
- Immutable, deterministic QualityObject implementation
- Deterministic ID via canonical JSON + blake3
- evidence_ids serialized as array (schema-compliant)
- Schema version enforced strictly

✔ JSON Schema
- QualityObjectSchema:1 defined
- Strict jsonschema validation implemented
- Schema validation test passes

✔ Builders
- build_quality_object(): single-object assessment
- compare_quality_objects(): pairwise comparison
- Safety disposition rules applied conservatively

✔ Determinism
- Determinism envelope bound into QualityObject
- Deterministic IDs verified by test
- Comparison determinism binds compared-against object ID

✔ Smoke Test
- dev_smoke_quality.py produces deterministic, valid output

────────────────────────────────────────
WHAT IS NOT YET IMPLEMENTED
────────────────────────────────────────

✖ Persistence
- No persist_quality_object() yet
- No write-once / idempotent storage to:
  evidence_store/objects/blake3

✖ Subsystem Entry Integration
- Not yet wired into a higher-level orchestrator
- No batch / snapshot-level runner

✖ Optional Hardening
- Centralized schema registry (if desired)
- Persistence-level locking / collision handling
- CLI or planner-facing entrypoint

────────────────────────────────────────
RULES GOING FORWARD
────────────────────────────────────────

- THIS CHAT (3b) IS FROZEN
- NO FURTHER IMPLEMENTATION HERE
- NO DESIGN CHANGES PERMITTED HERE

NEXT PHASE:
- New chat: “Subsystem 3c — Quality Assessment (PQ / EC) — Implementation Continuation”

ESCALATION RULE:
If a design defect or ambiguity is discovered:
- STOP implementation
- Return to Subsystem 3 Design Chat (Chat 3)
- Apply an explicit design amendment
- Resume only after re-lock

END OF TRANSFER BLOCK
```

---

This block is **ready to paste** as the opening message of **Subsystem 3c**.

When you open 3c, I will:
- Treat everything above as **authoritative state**
- Start exactly where we left off (likely `persist_quality_object`)
- Enforce the same step-by-step discipline

Say when you’re ready to proceed in **3c**.
```

## user 2980d07f-e3de-4f84-8694-f5350910b3c8

````text
(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis
tree -a -L 5 src/aletheia_forensis
src/aletheia_forensis
├── core
│   ├── constants.py
│   ├── hashing.py
│   ├── ids.py
│   ├── __pycache__
│   │   ├── hashing.cpython-313.pyc
│   │   ├── ids.cpython-313.pyc
│   │   └── serialization.cpython-313.pyc
│   └── serialization.py
├── dev_smoke.py
├── dev_smoke_quality.py
├── evidence
│   ├── gap.py
│   ├── __init__.py
│   ├── object.py
│   ├── __pycache__
│   │   ├── gap.cpython-313.pyc
│   │   ├── __init__.cpython-313.pyc
│   │   ├── object.cpython-313.pyc
│   │   └── snapshot.cpython-313.pyc
│   └── snapshot.py
├── identity
│   ├── build.py
│   ├── ids.py
│   ├── __init__.py
│   ├── object.py
│   ├── __pycache__
│   │   ├── build.cpython-313.pyc
│   │   ├── ids.cpython-313.pyc
│   │   ├── __init__.cpython-313.pyc
│   │   └── object.cpython-313.pyc
│   └── schema
├── ids
│   ├── primitives.py
│   └── __pycache__
│       └── primitives.cpython-313.pyc
├── __init__.py
├── policy
│   ├── __pycache__
│   │   └── snapshot_store.cpython-313.pyc
│   └── snapshot_store.py
├── provenance
│   ├── extractor_config.py
│   ├── extractor_provenance.py
│   ├── __init__.py
│   └── __pycache__
│       ├── extractor_config.cpython-313.pyc
│       ├── extractor_provenance.cpython-313.pyc
│       └── __init__.cpython-313.pyc
├── __pycache__
│   ├── dev_smoke.cpython-313.pyc
│   ├── dev_smoke_quality.cpython-313.pyc
│   └── __init__.cpython-313.pyc
├── quality
│   ├── build.py
│   ├── compare_build.py
│   ├── compare.py
│   ├── ec.py
│   ├── enums.py
│   ├── errors.py
│   ├── __init__.py
│   ├── object.py
│   ├── pq.py
│   ├── __pycache__
│   │   ├── build.cpython-313.pyc
│   │   ├── compare_build.cpython-313.pyc
│   │   ├── compare.cpython-313.pyc
│   │   ├── ec.cpython-313.pyc
│   │   ├── enums.cpython-313.pyc
│   │   ├── errors.cpython-313.pyc
│   │   ├── __init__.cpython-313.pyc
│   │   ├── object.cpython-313.pyc
│   │   ├── pq.cpython-313.pyc
│   │   ├── schema.cpython-313.pyc
│   │   ├── signals.cpython-313.pyc
│   │   └── validate.cpython-313.pyc
│   ├── quality_object_schema_v1.json
│   ├── schema.py
│   ├── signals.py
│   └── validate.py
├── schema
│   ├── __pycache__
│   │   └── validate.cpython-313.pyc
│   ├── schemas
│   │   ├── cut_descriptor.schema.json
│   │   ├── evidence_gap.schema.json
│   │   ├── evidence_object.schema.json
│   │   ├── identity_object.schema.json
│   │   ├── __init__.py
│   │   └── __pycache__
│   │       └── __init__.cpython-313.pyc
│   └── validate.py
├── storage
│   ├── atomic.py
│   ├── locks.py
│   └── __pycache__
│       ├── atomic.cpython-313.pyc
│       └── locks.cpython-313.pyc
├── tests
│   ├── __pycache__
│   │   ├── test_cut_descriptor_schema.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_dev_smoke_subsystem1.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_evidence_gap.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_evidence_object.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_evidence_snapshot_min.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_evidence_snapshot_persist_min.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_exstractor_config.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_extractor_provenance.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_identity_ids.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_identity_object_build.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_identity_object_invariants.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_identity_object_schema.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_ids_primitives.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_policy_snapshot_store.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_primitives.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_quality_build_min.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_quality_compare_build_min.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_quality_compare_min.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_quality_ec_min.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_quality_object_schema_v1.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_quality_pq_monotonicity.cpython-313-pytest-9.0.2.pyc
│   │   └── test_quality_pq_unknown_minimum_evidence.cpython-313-pytest-9.0.2.pyc
│   ├── test_cut_descriptor_schema.py
│   ├── test_dev_smoke_subsystem1.py
│   ├── test_evidence_gap.py
│   ├── test_evidence_object.py
│   ├── test_evidence_snapshot_min.py
│   ├── test_evidence_snapshot_persist_min.py
│   ├── test_exstractor_config.py
│   ├── test_extractor_provenance.py
│   ├── test_identity_ids.py
│   ├── test_identity_object_build.py
│   ├── test_identity_object_invariants.py
│   ├── test_identity_object_schema.py
│   ├── test_ids_primitives.py
│   ├── test_policy_snapshot_store.py
│   ├── test_primitives.py
│   ├── test_quality_build_min.py
│   ├── test_quality_compare_build_min.py
│   ├── test_quality_compare_min.py
│   ├── test_quality_ec_min.py
│   ├── test_quality_object_schema_v1.py
│   ├── test_quality_pq_monotonicity.py
│   └── test_quality_pq_unknown_minimum_evidence.py
└── util
    ├── canonical_json.py
    └── __pycache__
        └── canonical_json.cpython-313.pyc

27 directories, 122 files
(deck@steamdeck aletheia-forensis)$ 

I want you to update your tree in memory with this tree.
```

## assistant 45f7f2fb-5546-4225-9557-457105866609

````text
Authoritative source tree for Aletheia Forensis updated as of 2026-01-31 via `tree -a -L 5 src/aletheia_forensis`, reflecting completed Subsystem 3b implementation state (27 directories, 122 files), including quality subsystem files, schemas, validators, builders, compare logic, and tests.
```

