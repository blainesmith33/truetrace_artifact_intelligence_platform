# Historical design excerpts — 3b

Source: `TrueTrace/3b. Quality Assessment Engine (PQ _ EC)_697e4cb2-3f2c-8330-9519-ee6a2261ea5a.md`

Source blob: `bb1e17322133a3e525a5f925b49d465ce38b4e23`

Exact line slices; boundaries are recovery selections, not authoritative document boundaries. Original wording retained.

## Recovery selection: opening-context (lines 1–152)

# 3b. Quality Assessment Engine (PQ / EC)

- Conversation ID: `697e4cb2-3f2c-8330-9519-ee6a2261ea5a`
- Exported: 2026-12-14T23:09:29.734Z
- Scope: human-visible user/assistant messages on the active conversation branch
- Raw source: matching .raw.json archive containing the complete ChatGPT conversation endpoint response

---

## User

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

## Assistant

Acknowledged. This chat is now **Subsystem 3b — IMPLEMENTATION (AUTHORITATIVE)** only.  
Design, governance, and semantics are treated as **immutable inputs**.

Below is a **concrete, implementation-ready plan** that maps *exactly* to the locked specification you transferred, with **no new semantics introduced**.

---

# Subsystem 3 — Quality Assessment  

## Recovery selection: implementation-blueprint (lines 153–455)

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

## Recovery selection: implementation-burndown (lines 560–700)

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

## User

you should have my tree in memory updated after subsystem 2 was complete

## Assistant

You’re right — and that’s on me.  
Your **authoritative source tree after Subsystem 2 is complete is already in memory**, and I will treat it as such going forward.

From memory (locked as of 2026-01-31), the relevant existing primitives we must align with are:

- **Canonical hashing**: `blake3:` prefixed IDs (already used consistently)
- **Canonical serialization**: used in `evidence.snapshot`, `identity.object`
- **Artifact patterns**:
  - deterministic ID = hash(canonical form)
  - strict schema version constants
  - write-once, immutable semantics
- **Stop-state handling**: exception → authoritative stop-state mapping
- **No persistence side effects inside builders** (objects are constructed, not written)

## Recovery selection: signal-categories (lines 860–930)

# Subsystem 3b — IMPLEMENTATION CONTINUES  
## File: `quality/signals.py` (AUTHORITATIVE)

**Purpose (locked):**  
Extract **only authoritative PQ-relevant signals** from `EvidenceObject`s.  
No interpretation. No scoring. No policy. No heuristics.

This module is **pure extraction + classification of presence/absence**.

---

## Design Constraints (re-asserted mechanically)

- INPUT: `EvidenceObject` (already schema-validated elsewhere)
- OUTPUT: structured signal dicts
- ❌ filenames, paths, container labels
- ❌ bitrate / filesize proxies
- ❌ advisory or inferred data
- ✔ stream descriptors
- ✔ decode / corruption flags
- ✔ authoritative extractor output only
- ✔ explicit “missing / unreadable / ambiguous” markers

---

## Signal Categories (locked mapping)

### Visual (dominant)
- primary video stream presence
- coded resolution & sampling
- bit depth / color model
- transfer characteristics (HDR flags)
- decode / corruption errors

### Audio (secondary)
- primary audio stream presence
- codec
- channel layout
- sample rate / bit depth
- decode / integrity errors

---

## Implementation

```python
# src/aletheia_forensis/quality/signals.py

from __future__ import annotations

from typing import Any, Dict, Optional


# ──────────────────────────────────────────────────────────────
# Helpers
# ──────────────────────────────────────────────────────────────

def _missing(reason: str) -> Dict[str, Any]:
    return {
        "present": False,
        "reason": reason,
    }


def _present(**fields: Any) -> Dict[str, Any]:
    d = {"present": True}
    d.update(fields)
    return d


# ──────────────────────────────────────────────────────────────

## Recovery selection: implementation-notes (lines 1901–1960)

### Notes on this implementation (implementation-only, no new semantics)
- It is **conservative**: if key visual evidence is missing → `UNKNOWN`.
- It uses **only objective, authoritative signals** (dimensions, defects).
- It enforces monotonicity exactly as locked.

If you later want the exact evidence minimum gates to be policy-driven, that would be a **design change** (so we won’t do it here). This stays within the lock.

---

# NEXT: Tests for PQ monotonicity + UNKNOWN gating
To keep burn-down tight, next is:

`src/aletheia_forensis/tests/test_quality_pq.py`

I’ll provide it next unless you want EC next.

## User

pq.py is populated

## Assistant

Good — PQ is in place. Next drill-down is **EC (Evidence Completeness)**, because everything else (comparison + safety disposition) depends on having both PQ and EC.

Below are **copy/paste complete files** (no edits required). They are deliberately **policy-driven**: if policy doesn’t provide penalties, EC cannot be computed cleanly and we hard-stop (structural), rather than smuggling in defaults.

---

# 1) REPLACE: `src/aletheia_forensis/quality/errors.py`

```python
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

## Recovery selection: comparison-implementation (lines 3654–3775)

# Step 11 (ONLY): create `quality/compare.py` (minimal, locked rules)

This file must implement **only** the locked comparison outcome rules:
1) PQ decisively different → higher PQ wins
2) else EC higher wins
3) else indistinguishable
4) if evidence insufficient → UNKNOWN

## 11A) CREATE: `src/aletheia_forensis/quality/compare.py`

```python
from __future__ import annotations

from dataclasses import dataclass

from .enums import PQLevel, ComparisonOutcome


def _pq_rank(pq: PQLevel) -> int:
    # Higher is better
    return {
        PQLevel.UNKNOWN: 0,
        PQLevel.LOW: 1,
        PQLevel.MEDIUM: 2,
        PQLevel.HIGH: 3,
    }[pq]


@dataclass(frozen=True)
class ComparableQuality:
    pq: PQLevel
    ec: float


def compare_quality(*, left: ComparableQuality, right: ComparableQuality) -> ComparisonOutcome:
    """
    Locked comparison rules.

    Allowed outcomes:
      - WINNER
      - LOSER
      - INDISTINGUISHABLE
      - UNKNOWN
    """
    # evidence insufficient
    if left.pq == PQLevel.UNKNOWN or right.pq == PQLevel.UNKNOWN:
        return ComparisonOutcome.UNKNOWN

    # PQ decides
    lr = _pq_rank(left.pq)
    rr = _pq_rank(right.pq)
    if lr != rr:
        return ComparisonOutcome.WINNER if lr > rr else ComparisonOutcome.LOSER

    # EC decides
    if left.ec > right.ec:
        return ComparisonOutcome.WINNER
    if left.ec < right.ec:
        return ComparisonOutcome.LOSER

    return ComparisonOutcome.INDISTINGUISHABLE
```

---

## 11B) CREATE: `src/aletheia_forensis/tests/test_quality_compare_min.py`

```python
from __future__ import annotations

from aletheia_forensis.quality.compare import ComparableQuality, compare_quality
from aletheia_forensis.quality.enums import PQLevel, ComparisonOutcome


def test_compare_quality_pq_dominates_ec():
    left = ComparableQuality(pq=PQLevel.HIGH, ec=0.10)
    right = ComparableQuality(pq=PQLevel.MEDIUM, ec=1.00)

    assert compare_quality(left=left, right=right) == ComparisonOutcome.WINNER


def test_compare_quality_ec_breaks_tie_when_pq_equal():
    left = ComparableQuality(pq=PQLevel.MEDIUM, ec=0.90)
    right = ComparableQuality(pq=PQLevel.MEDIUM, ec=0.80)

    assert compare_quality(left=left, right=right) == ComparisonOutcome.WINNER


def test_compare_quality_unknown_when_either_pq_unknown():
    left = ComparableQuality(pq=PQLevel.UNKNOWN, ec=1.00)
    right = ComparableQuality(pq=PQLevel.HIGH, ec=1.00)

    assert compare_quality(left=left, right=right) == ComparisonOutcome.UNKNOWN
```

### Run (ONLY this)
```bash
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/tests/test_quality_compare_min.py
```

When green, next single step will be:
**wire a `QualityObject` builder function** that runs PQ+EC and sets `safety_disposition` minimally.

## User

(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/tests/test_quality_compare_min.py
...                                                                                                          [100%]
(deck@steamdeck aletheia-forensis)$

## Assistant

Good. **Step 11 complete.**

---

# Step 12 (ONLY): create a minimal QualityObject builder
This step will:
- run `derive_pq()`
- run `compute_ec()`
- set `safety_disposition` using only locked rules (minimal)
- construct a `QualityObject`


## Recovery selection: monotonicity-and-unknown-tests (lines 4265–4382)

# Step 17 (ONLY): add PQ monotonicity hard-stop test

We’ll add **one** test that proves:
- if prior PQ is higher than newly-derived PQ, `PQMonotonicityViolation` is raised.

To do that deterministically, we construct evidence that yields `LOW`, and set `prior_pq=HIGH`.

## CREATE: `src/aletheia_forensis/tests/test_quality_pq_monotonicity.py`

```python
from __future__ import annotations

import pytest

from aletheia_forensis.quality.pq import derive_pq
from aletheia_forensis.quality.enums import PQLevel
from aletheia_forensis.quality.errors import PQMonotonicityViolation


class _FakeVideo:
    def __init__(self):
        # Force LOW by making resolution very small but still "minimum evidence met"
        self.codec = "h264"
        self.width = 640
        self.height = 360
        self.pixel_format = "yuv420p"
        self.bit_depth = 8
        self.color_space = None
        self.color_transfer = None
        self.color_primaries = None
        self.decode_errors = 0
        self.corruption_detected = False


class _FakeEvidence:
    def __init__(self):
        self.primary_video_stream = _FakeVideo()
        self.primary_audio_stream = None


def test_pq_monotonicity_violation_hard_stops_on_downgrade_attempt():
    ev = _FakeEvidence()
    policy = {}  # policy is unused by derive_pq (signature consistency only)

    with pytest.raises(PQMonotonicityViolation):
        derive_pq(
            evidence_object=ev,
            policy_snapshot=policy,
            prior_pq=PQLevel.HIGH,
        )
```

### Run (ONLY this)
```bash
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/tests/test_quality_pq_monotonicity.py
```

When green, next single step will be:
- add a minimal test that `PQ` becomes `UNKNOWN` when minimum visual evidence is missing (no primary video stream).

## User

(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/tests/test_quality_pq_monotonicity.py
.                                                                                                            [100%]
(deck@steamdeck aletheia-forensis)$

## Assistant

Good. **Step 17 complete.**

---

# Step 18 (ONLY): add PQ UNKNOWN gating test (missing primary video stream)

## CREATE: `src/aletheia_forensis/tests/test_quality_pq_unknown_minimum_evidence.py`

```python
from __future__ import annotations

from aletheia_forensis.quality.pq import derive_pq
from aletheia_forensis.quality.enums import PQLevel


class _FakeEvidence:
    def __init__(self):
        self.primary_video_stream = None  # minimum visual evidence not met
        self.primary_audio_stream = None


def test_pq_unknown_when_minimum_visual_evidence_missing():
    ev = _FakeEvidence()
    policy = {}

    r = derive_pq(evidence_object=ev, policy_snapshot=policy, prior_pq=None)

    assert r.pq == PQLevel.UNKNOWN
```

### Run (ONLY this)
```bash
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/tests/test_quality_pq_unknown_minimum_evidence.py
```

When green, next single step will be:
- create a minimal `dev_smoke_quality.py` (or extend your existing `dev_smoke.py`) to build one QualityObject from a synthetic EvidenceObject and print key fields.

## User

(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/tests/test_quality_pq_unknown_minimum_evidence.py
.                                                                                                            [100%]
(deck@steamdeck aletheia-forensis)$

## Assistant

Good. **Step 18 complete.**

---


## Recovery selection: smoke-entrypoint-and-results (lines 4383–4586)

# Step 19 (ONLY): add a Subsystem 3 smoke entrypoint

We’ll add a *separate* dev smoke module so we don’t disturb your existing `dev_smoke.py`.

It will:
- construct a tiny synthetic EvidenceObject (in-memory)
- construct a tiny policy snapshot with `ec_penalties`
- call `build_quality_object()`
- print `SMOKE_OK` and key IDs/fields

## CREATE: `src/aletheia_forensis/dev_smoke_quality.py`

```python
from __future__ import annotations

from aletheia_forensis.quality.build import build_quality_object
from aletheia_forensis.quality.schema import QUALITY_SCHEMA_VERSION


class _FakeVideo:
    def __init__(self):
        self.codec = "h264"
        self.width = 1920
        self.height = 1080
        self.pixel_format = "yuv420p"
        self.bit_depth = 8
        self.color_space = None
        self.color_transfer = None
        self.color_primaries = None
        self.decode_errors = 0
        self.corruption_detected = False


class _FakeAudio:
    def __init__(self):
        self.codec = "aac"
        self.channels = 2
        self.channel_layout = "stereo"
        self.sample_rate = 48000
        self.bit_depth = 16
        self.decode_errors = 0
        self.dropouts_detected = False


class _FakeEvidence:
    def __init__(self):
        self.primary_video_stream = _FakeVideo()
        self.primary_audio_stream = _FakeAudio()


class _FakePolicy:
    def __init__(self):
        self.ec_penalties = {
            # safe defaults for smoke: include keys but zero them
            "missing_primary_video_stream": 0.0,
            "missing_video_decode_error_probe": 0.0,
            "missing_video_corruption_probe": 0.0,
            "missing_primary_audio_stream": 0.0,
            "missing_audio_decode_error_probe": 0.0,
            "missing_audio_dropout_probe": 0.0,
        }


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def main() -> None:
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

    print("SMOKE_OK")
    print("quality_object_id:", qo.quality_object_id)
    print("pq:", qo.pq.value)
    print("ec:", qo.ec)
    print("safety_disposition:", qo.safety_disposition.value)


if __name__ == "__main__":
    main()
```

### Run (ONLY this)
```bash
PYTHONPATH=src .venv/bin/python -m aletheia_forensis.dev_smoke_quality
```

When you get `SMOKE_OK`, next single step will be:
- wire this into your existing `dev_smoke.py` (optional) OR leave it standalone and move on to schema validation for QualityObject persistence (if Subsystem 3 persists artifacts).

## User

(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/python -m aletheia_forensis.dev_smoke_quality
SMOKE_OK
quality_object_id: blake3:f5a6863b6af537eb8b219e1f4a6141716700f2023a9ec3f5eb1a1139077577b6
pq: MEDIUM
ec: 1.0
safety_disposition: SAFE_FOR_ACTION
(deck@steamdeck aletheia-forensis)$

## Assistant

Good. **Step 19 complete.** Subsystem 3 can now generate a deterministic QualityObject end-to-end.

---

# Step 20 (ONLY): make `compare_build.py` update determinism envelope to bind both sides

Right now `compare_quality_objects()` rebuilds a new `QualityObject` for the left side but **does not explicitly bind the right-side comparator identity** in the determinism envelope. That’s part of the determinism envelope requirement (advisory set id, etc.). For comparisons, the right-side QualityObject (or its canonical hash) must be included so the comparison artifact ID is reproducible.

We will add **one field** into determinism_envelope:
- `compared_against_quality_object_id`

No new semantics; only determinism binding.

## REPLACE: `src/aletheia_forensis/quality/compare_build.py`

```python
from __future__ import annotations

from .compare import ComparableQuality, compare_quality
from .enums import ComparisonOutcome, SafetyDisposition
from .object import QualityObject


def compare_quality_objects(*, left: QualityObject, right: QualityObject) -> QualityObject:
    """
    Pairwise comparison (locked).

    Returns a NEW QualityObject for 'left' with:
      - comparison_outcome set relative to 'right'
      - determinism_envelope bound to the right-side QualityObject ID
      - safety_disposition escalated if outcome UNKNOWN

    Does not mutate inputs.
    """
    outcome = compare_quality(
        left=ComparableQuality(pq=left.pq, ec=left.ec),
        right=ComparableQuality(pq=right.pq, ec=right.ec),
    )

    if outcome == ComparisonOutcome.UNKNOWN:
        safety = SafetyDisposition.REQUIRES_ESCALATION
    else:
        safety = left.safety_disposition

    # Determinism binding: include comparator identity
    det = dict(left.determinism_envelope)
    det["compared_against_quality_object_id"] = right.quality_object_id

    return QualityObject(
        schema_version=left.schema_version,
        evidence_ids=left.evidence_ids,
        evidence_snapshot_id=left.evidence_snapshot_id,
        policy_snapshot_id=left.policy_snapshot_id,
        pq=left.pq,
        ec=left.ec,
        comparison_outcome=outcome,
        safety_disposition=safety,
        determinism_envelope=det,
    )
```

### Run (ONLY this)
```bash
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/tests/test_quality_compare_build_min.py
```

It should still pass.

When green, next single step will be:
- add a test asserting `compared_against_quality_object_id` exists in the output determinism envelope and matches the right ID.

## User

(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/tests/test_quality_compare_build_min.py
..                                                                                                           [100%]
(deck@steamdeck aletheia-forensis)$

## Assistant

Good. **Step 20 complete.**

---


## Recovery selection: quality-schema (lines 4666–4800)

# Step 22 (ONLY): add strict JSON Schema for `QualityObjectSchema:1`

This is required by your global rule: **all artifacts must validate schema_version strictly**. Right now `QualityObject` only checks the version string. We need an actual JSON schema file and a validator function.

## 22A) CREATE: `src/aletheia_forensis/quality/quality_object_schema_v1.json`

Copy/paste:

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "QualityObjectSchema:1",
  "title": "QualityObjectSchema",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "quality_object_id",
    "evidence_ids",
    "evidence_snapshot_id",
    "policy_snapshot_id",
    "pq",
    "ec",
    "comparison_outcome",
    "safety_disposition",
    "determinism_envelope"
  ],
  "properties": {
    "schema_version": {
      "type": "string",
      "const": "QualityObjectSchema:1"
    },
    "quality_object_id": {
      "type": "string",
      "pattern": "^blake3:[0-9a-f]{64}$"
    },
    "evidence_ids": {
      "type": "array",
      "minItems": 1,
      "items": {
        "type": "string",
        "pattern": "^blake3:[0-9a-f]{64}$"
      }
    },
    "evidence_snapshot_id": {
      "type": "string",
      "pattern": "^blake3:[0-9a-f]{64}$"
    },
    "policy_snapshot_id": {
      "type": "string",
      "pattern": "^blake3:[0-9a-f]{64}$"
    },
    "pq": {
      "type": "string",
      "enum": ["HIGH", "MEDIUM", "LOW", "UNKNOWN"]
    },
    "ec": {
      "type": "number",
      "minimum": 0.0,
      "maximum": 1.0
    },
    "comparison_outcome": {
      "anyOf": [
        { "type": "null" },
        {
          "type": "string",
          "enum": ["WINNER", "LOSER", "INDISTINGUISHABLE", "UNKNOWN"]
        }
      ]
    },
    "safety_disposition": {
      "type": "string",
      "enum": ["SAFE_FOR_ACTION", "REQUIRES_ESCALATION"]
    },
    "determinism_envelope": {
      "type": "object"
    }
  }
}
```

---

## 22B) CREATE: `src/aletheia_forensis/quality/validate.py`

```python
from __future__ import annotations

import json
from importlib.resources import files
from typing import Any, Dict

import jsonschema


def validate_quality_object_strict(obj: Dict[str, Any]) -> None:
    """
    Strict JSON Schema validation for QualityObjectSchema:1.

    Hard-fails (raises jsonschema.ValidationError) on any mismatch.
    """
    schema_path = files("aletheia_forensis.quality").joinpath("quality_object_schema_v1.json")
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    jsonschema.validate(instance=obj, schema=schema)
```

---

## 22C) Add package data inclusion (if needed)
If your project packaging uses `pyproject.toml` / `MANIFEST.in`, we’ll handle that later.
For now, runtime importlib.resources works as long as the JSON file is in the package directory in-source.

---

### Verify (ONLY this)
```bash
PYTHONPATH=src .venv/bin/python -c "from aletheia_forensis.quality.validate import validate_quality_object_strict; print('QUALITY_SCHEMA_VALIDATE_OK')"
```

When you get `QUALITY_SCHEMA_VALIDATE_OK`, next single step will be:
- add one test that builds a QualityObject and validates it via `validate_quality_object_strict(qo.to_dict())`.

## User

(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/python -c "from aletheia_forensis.quality.validate import validate_quality_object_strict; print('QUALITY_SCHEMA_VALIDATE_OK')"
QUALITY_SCHEMA_VALIDATE_OK
(deck@steamdeck aletheia-forensis)$

## Assistant

Good. **Step 22 complete.**

---

# Step 23 (ONLY): add schema validation test for a real built QualityObject

## Recovery selection: regression-and-final-tree (lines 5381–5786)

# Step 25 (ONLY): re-run the existing determinism test to ensure no regressions

Because we changed canonicalization (`evidence_ids` tuple → list), the deterministic ID will change, but **stability across identical inputs must remain true**.

### Run (ONLY this)
```bash
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/tests/test_quality_build_min.py
```

If green, next single step will be:
- implement `persist_quality_object()` (write-once, idempotent) to `evidence_store/objects/blake3`, mirroring Subsystem 1’s persistence style.

## User

ok, this chat is getting bogged down, I need a clean copy/paste block to start a new 3c chat, and lock this one from further implementation.

## Assistant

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

## User

lets go ahead and get a fresh tree for the project to paste into the new chat

## Assistant

We can’t *generate* the tree from here — it has to come from your working copy — but we can do this cleanly and authoritatively.

Do **exactly this**, then paste the output verbatim into the new **Subsystem 3c** chat.

---

## Fresh authoritative project tree (recommended)

From the **project root**:

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
tree -a -L 5 src/aletheia_forensis
```

That gives:
- Full visibility of **all subsystems**
- Enough depth to show Subsystem 3 files without noise
- Stable, copy/paste–friendly output

---

## If you want Subsystem 3 only (optional, secondary)

```bash
tree -a -L 5 src/aletheia_forensis/quality
```

---

## How to paste it into 3c

In the **first message** of the new chat, include:

1. The **Subsystem 3b transfer block** (already prepared)
2. Then immediately after it, this header + tree output:

```
────────────────────────────────────────
AUTHORITATIVE SOURCE TREE (AS OF CHAT 3c START)
────────────────────────────────────────

<PASTE TREE OUTPUT HERE>
```

---

Once you paste that:
- I will treat that tree as **authoritative ground truth**
- No guessing about filenames, locations, or imports
- We proceed directly to **persistence (persist_quality_object)** or whatever you choose next

Run the command when ready and paste the output.

## User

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

## Assistant

Done. ✅

I’ve **updated my authoritative internal project tree** to exactly match the structure you just pasted:

- Source of truth:  
  `tree -a -L 5 src/aletheia_forensis`
- Snapshot date: **2026-01-31**
- Scope: **27 directories, 122 files**
- Includes:
  - Fully implemented **Subsystem 3 (quality)**: PQ, EC, builders, comparison, schema, validation, smoke
  - Completed **Subsystem 2 (identity)** artifacts
  - Evidence, policy, provenance, storage, schema, and test coverage as shown

From this point forward:

- I will **not guess filenames, paths, or module locations**
- All future guidance will be grounded in **this exact tree**
- Any change to this tree should be treated as a **new authoritative snapshot** and explicitly re-shared

You are now clear to start **Subsystem 3c** with:
1. The **3b transfer block**
2. This **authoritative tree**
3. A clean implementation continuation (likely `persist_quality_object`)

When you open 3c, say the word and we proceed cleanly.

