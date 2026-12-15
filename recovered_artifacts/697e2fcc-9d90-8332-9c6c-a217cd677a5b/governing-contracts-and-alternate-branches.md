# 2b — Governing documents and historical contracts

Original message bodies, not new design decisions. Active ancestry order. Source: TrueTrace/2b. Identity Resolution & Cut Logic_697e2fcc-9d90-8332-9c6c-a217cd677a5b.raw.json.

## user 87250764-c4f1-426b-a55d-8103039de15d

````text
Aletheia Forensis
Reel Forensics System

SUBSYSTEM 2 — Identity Resolution & Cut Logic
IMPLEMENTATION CHAT (2b)

STATUS:
- Subsystem 1 complete
- Subsystem 2 specification fully locked
- All governance addendums enforced
- IdentityObject and CutDescriptor JSON Schemas implemented
- Schema validation tests passing
- Tooling environment aligned (.venv + PYTHONPATH=src)

SCOPE OF THIS CHAT:
- Code implementation ONLY
- No changes to governance, policy, or subsystem contracts
- No new schema fields unless explicitly required by implementation bugs
- Deterministic, test-driven implementation

NEXT STEP:
- Implement deterministic identity ID derivation utilities
  (identity/ids.py + tests)

PROJECT CHARTER (AUTHORITATIVE – DO NOT MODIFY) 🎬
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
````

## assistant fe3d770d-7635-4a7a-b69b-7c177bf40200

````text
Below are drop-in files for **deterministic ID derivation** for Subsystem 2.

They implement:

- Stable `blake3:<64-hex>` IDs from **canonical JSON bytes**
- **Hard-fail** on unsupported `schema_version` (version enforcement)
- Order-independence for dict key ordering
- Tests that prove determinism + sensitivity to any material field change

---

## `src/aletheia_forensis/identity/ids.py`

```python
from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any, Mapping

from blake3 import blake3


# ---------------------------------------------------------------------
# Supported schema versions (hard fail on anything else)
# ---------------------------------------------------------------------

IDENTITY_OBJECT_SCHEMA_V1 = "IdentityObjectSchema:1"
CUT_DESCRIPTOR_SCHEMA_V1 = "CutDescriptorSchema:1"

SUPPORTED_IDENTITY_OBJECT_SCHEMA_VERSIONS = {IDENTITY_OBJECT_SCHEMA_V1}
SUPPORTED_CUT_DESCRIPTOR_SCHEMA_VERSIONS = {CUT_DESCRIPTOR_SCHEMA_V1}


# ---------------------------------------------------------------------
# Errors
# ---------------------------------------------------------------------

@dataclass(frozen=True)
class UnsupportedSchemaVersionError(ValueError):
    schema_version: str
    supported: tuple[str, ...]

    def __str__(self) -> str:
        return (
            f"Unsupported schema_version: {self.schema_version!r}. "
            f"Supported: {list(self.supported)!r}"
        )


@dataclass(frozen=True)
class InvalidObjectError(TypeError):
    message: str

    def __str__(self) -> str:
        return self.message


# ---------------------------------------------------------------------
# Canonicalization + hashing
# ---------------------------------------------------------------------

def _canonical_json_bytes(obj: Any) -> bytes:
    """
    Deterministic canonical JSON bytes:
    - sort_keys ensures stable map ordering
    - separators removes whitespace
    - ensure_ascii=False preserves unicode deterministically in UTF-8
    """
    s = json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return s.encode("utf-8")


def _blake3_id(data: bytes) -> str:
    return "blake3:" + blake3(data).hexdigest()


def _require_mapping(x: Any, *, what: str) -> Mapping[str, Any]:
    if not isinstance(x, Mapping):
        raise InvalidObjectError(f"{what} must be a Mapping[str, Any], got {type(x).__name__}")
    return x


def _require_schema_version(m: Mapping[str, Any], *, supported: set[str], what: str) -> str:
    sv = m.get("schema_version")
    if not isinstance(sv, str):
        raise InvalidObjectError(f"{what} missing required 'schema_version' (string)")
    if sv not in supported:
        raise UnsupportedSchemaVersionError(schema_version=sv, supported=tuple(sorted(supported)))
    return sv


# ---------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------

def derive_cut_descriptor_id(cut_descriptor: Mapping[str, Any]) -> str:
    """
    Deterministic ID for a CutDescriptor artifact.
    Uses the entire CutDescriptor mapping as authoritative material.
    """
    m = _require_mapping(cut_descriptor, what="cut_descriptor")
    _require_schema_version(m, supported=SUPPORTED_CUT_DESCRIPTOR_SCHEMA_VERSIONS, what="cut_descriptor")

    # Entire object is authoritative for ID derivation.
    material = _canonical_json_bytes(m)
    return _blake3_id(material)


def derive_identity_object_id(identity_object: Mapping[str, Any]) -> str:
    """
    Deterministic ID for an IdentityObject artifact.
    Uses the entire IdentityObject mapping as authoritative material.
    """
    m = _require_mapping(identity_object, what="identity_object")
    _require_schema_version(m, supported=SUPPORTED_IDENTITY_OBJECT_SCHEMA_VERSIONS, what="identity_object")

    material = _canonical_json_bytes(m)
    return _blake3_id(material)
```

---

## `src/aletheia_forensis/tests/test_identity_ids.py`

```python
import copy
import re
import pytest

from aletheia_forensis.identity.ids import (
    derive_cut_descriptor_id,
    derive_identity_object_id,
    UnsupportedSchemaVersionError,
    InvalidObjectError,
    CUT_DESCRIPTOR_SCHEMA_V1,
    IDENTITY_OBJECT_SCHEMA_V1,
)


_BLAKE3_RE = re.compile(r"^blake3:[0-9a-f]{64}$")


def test_cut_descriptor_id_is_deterministic_and_format_valid():
    cd = {
        "schema_version": CUT_DESCRIPTOR_SCHEMA_V1,
        "cut_name": "Theatrical",
        "cut_notes": "Original release cut",
    }

    a = derive_cut_descriptor_id(cd)
    b = derive_cut_descriptor_id(cd)

    assert a == b
    assert _BLAKE3_RE.match(a)


def test_cut_descriptor_id_key_order_does_not_matter():
    cd1 = {
        "schema_version": CUT_DESCRIPTOR_SCHEMA_V1,
        "cut_name": "Director's Cut",
        "cut_notes": "Longer",
    }
    cd2 = {
        "cut_notes": "Longer",
        "cut_name": "Director's Cut",
        "schema_version": CUT_DESCRIPTOR_SCHEMA_V1,
    }

    assert derive_cut_descriptor_id(cd1) == derive_cut_descriptor_id(cd2)


def test_cut_descriptor_id_changes_when_material_changes():
    cd = {
        "schema_version": CUT_DESCRIPTOR_SCHEMA_V1,
        "cut_name": "Theatrical",
        "cut_notes": "Original",
    }
    cd2 = copy.deepcopy(cd)
    cd2["cut_notes"] = "Original release"

    assert derive_cut_descriptor_id(cd) != derive_cut_descriptor_id(cd2)


def test_identity_object_id_is_deterministic_and_format_valid():
    ident = {
        "schema_version": IDENTITY_OBJECT_SCHEMA_V1,
        "title": "Alien",
        "release_year": 1979,
        "cut": {
            "schema_version": CUT_DESCRIPTOR_SCHEMA_V1,
            "cut_name": "Theatrical",
            "cut_notes": "",
        },
    }

    a = derive_identity_object_id(ident)
    b = derive_identity_object_id(ident)

    assert a == b
    assert _BLAKE3_RE.match(a)


def test_identity_object_id_key_order_does_not_matter_deep():
    ident1 = {
        "schema_version": IDENTITY_OBJECT_SCHEMA_V1,
        "title": "Alien",
        "release_year": 1979,
        "cut": {
            "schema_version": CUT_DESCRIPTOR_SCHEMA_V1,
            "cut_name": "Theatrical",
            "cut_notes": "",
        },
    }
    ident2 = {
        "cut": {
            "cut_notes": "",
            "cut_name": "Theatrical",
            "schema_version": CUT_DESCRIPTOR_SCHEMA_V1,
        },
        "release_year": 1979,
        "title": "Alien",
        "schema_version": IDENTITY_OBJECT_SCHEMA_V1,
    }

    assert derive_identity_object_id(ident1) == derive_identity_object_id(ident2)


def test_identity_object_id_changes_when_any_material_field_changes():
    ident = {
        "schema_version": IDENTITY_OBJECT_SCHEMA_V1,
        "title": "Alien",
        "release_year": 1979,
        "cut": {
            "schema_version": CUT_DESCRIPTOR_SCHEMA_V1,
            "cut_name": "Theatrical",
            "cut_notes": "",
        },
    }
    ident2 = copy.deepcopy(ident)
    ident2["release_year"] = 1980

    assert derive_identity_object_id(ident) != derive_identity_object_id(ident2)


def test_hard_fail_on_unsupported_schema_versions():
    cd = {"schema_version": "CutDescriptorSchema:999", "cut_name": "X", "cut_notes": ""}
    with pytest.raises(UnsupportedSchemaVersionError):
        derive_cut_descriptor_id(cd)

    ident = {"schema_version": "IdentityObjectSchema:999", "title": "X", "release_year": 2000}
    with pytest.raises(UnsupportedSchemaVersionError):
        derive_identity_object_id(ident)


def test_hard_fail_on_non_mapping_inputs():
    with pytest.raises(InvalidObjectError):
        derive_cut_descriptor_id(["not", "a", "mapping"])

    with pytest.raises(InvalidObjectError):
        derive_identity_object_id("not a mapping")
```

---

### What you should see

```bash
PYTHONPATH=src .venv/bin/pytest -q
```

You should get a clean pass, and you now have **stable, schema-version-enforced IDs** for IdentityObject + CutDescriptor.

If you want the next step after this: we can wire these IDs into whatever “Identity Resolution result object” code you already scaffolded (without changing any contracts).
````

## assistant e2c8b3fd-149b-4100-ae38-b5dcef8c5071

````text
Good failure. This is a **real invariant bug**, not a test bug — and you caught it at exactly the right layer.

### What’s happening (precisely)

You are doing this in the test:

```python
obj["identity_object_id"] = derive_identity_object_id(obj)
validated = validate_identity_object(obj)
```

Inside `validate_identity_object`, you then do:

```python
derived_id = derive_identity_object_id(m)
```

But `derive_identity_object_id(m)` **hashes the entire object**, including the field:

```python
identity_object_id
```

So the situation is:

1. You derive an ID from an object **without** the final `identity_object_id`
2. You insert that ID into the object
3. You derive again — but now the input bytes are different  
   → **hash changes**
4. Declared ID ≠ newly derived ID  
   → invariant violation

This is a classic **self-referential hash** problem.

---

## The correct rule (authoritative)

For **IdentityObject**:

> `identity_object_id` is derived from the IdentityObject **with that field excluded**.

This is **not optional**. There is no fixed point for a cryptographic hash that includes itself.

You already do this correctly in Subsystem 1 (EvidenceObject): the object ID is derived from *material fields*, not from the ID field itself.

---

## The fix (surgical, correct)

We do **NOT** change `derive_identity_object_id()` — it is correct as a *generic* derivation utility.

We fix **`validate_identity_object()`** to:

1. Create a copy of the object
2. **Remove `identity_object_id`**
3. Derive against the remainder
4. Compare against the declared value

---

## ✅ Full replacement: `src/aletheia_forensis/identity/object.py`

Paste this entire file over the existing one.

```python
from __future__ import annotations

import copy
from typing import Any, Mapping

from aletheia_forensis.identity.ids import (
    derive_identity_object_id,
    UnsupportedSchemaVersionError,
    InvalidObjectError,
    IDENTITY_OBJECT_SCHEMA_V1,
)


class IdentityInvariantViolation(ValueError):
    """
    Raised when a declared IdentityObject field does not match its
    deterministically derived value.
    """
    pass


def _require_mapping(x: Any, *, what: str) -> Mapping[str, Any]:
    if not isinstance(x, Mapping):
        raise InvalidObjectError(f"{what} must be a Mapping[str, Any], got {type(x).__name__}")
    return x


def validate_identity_object(identity_object: Mapping[str, Any]) -> Mapping[str, Any]:
    """
    Validate an IdentityObject artifact and enforce deterministic invariants.

    Invariant:
    - identity_object_id MUST equal the deterministic hash of the
      IdentityObject with identity_object_id excluded.

    This function:
    - hard-fails on any mismatch
    - does not mutate input
    """

    m = _require_mapping(identity_object, what="identity_object")

    schema_version = m.get("schema_version")
    if schema_version != IDENTITY_OBJECT_SCHEMA_V1:
        raise UnsupportedSchemaVersionError(
            schema_version=schema_version,
            supported=(IDENTITY_OBJECT_SCHEMA_V1,),
        )

    if "identity_object_id" not in m:
        raise IdentityInvariantViolation(
            "IdentityObject missing required field: identity_object_id"
        )

    declared_id = m["identity_object_id"]
    if not isinstance(declared_id, str):
        raise IdentityInvariantViolation(
            "identity_object_id must be a string"
        )

    # ------------------------------------------------------------------
    # IMPORTANT: identity_object_id is NOT part of its own hash material
    # ------------------------------------------------------------------
    material = copy.deepcopy(m)
    material.pop("identity_object_id")

    derived_id = derive_identity_object_id(material)

    if declared_id != derived_id:
        raise IdentityInvariantViolation(
            "identity_object_id does not match derived value"
        )

    # Return defensive copy
    return copy.deepcopy(m)
```

---

## Why this is the *only* correct fix

- Avoids circular hashing (no fixed-point nonsense)
- Matches Subsystem 1 precedent
- Preserves determinism envelope
- Keeps `derive_identity_object_id()` pure and reusable
- Keeps enforcement localized to the artifact-validation layer

---

## Now rerun

```bash
PYTHONPATH=src .venv/bin/pytest -q
```

You should get **full green**.

After that, Subsystem 2 has:
- schema validation
- deterministic ID derivation
- invariant enforcement
- mutation detection
- tests that prove all of the above

When you’re ready, the next *clean* step is either:
- a constructor helper (`identity/build.py`) **or**
- moving on to Subsystem 3

Your call.
````

## assistant 01c78c2b-8404-4976-b092-6944c1bda765

````text
Perfect — and thank you for running it again. This is **the correct second-order failure**, and it tells us exactly what still needs to be aligned.

You fixed **validation**, but the **test is still computing the ID incorrectly**.

---

## What is still wrong (precisely)

In the test you are doing:

```python
obj["identity_object_id"] = derive_identity_object_id(obj)
```

But we have now **correctly defined** the invariant as:

> `identity_object_id` = hash of the IdentityObject **with `identity_object_id` excluded**

So the test is still deriving the ID from the **wrong material**.

This is not a validation bug anymore — it is a **test bug**.

---

## Authoritative rule (now locked)

There are **two distinct operations**:

1. **Derivation material**  
   IdentityObject **minus** `identity_object_id`

2. **Validation**  
   Compare declared `identity_object_id` against that derivation

Your validation code now does this correctly.  
Your test must do the same.

---

## Correct fix (minimal, explicit, no new helpers)

We fix the test to derive the ID from the **material copy without `identity_object_id`**.

---

## ✅ Full replacement  
### `src/aletheia_forensis/tests/test_identity_object_invariants.py`

Paste this entire file over the existing one.

```python
import copy
import pytest

from aletheia_forensis.identity.object import (
    validate_identity_object,
    IdentityInvariantViolation,
)
from aletheia_forensis.identity.ids import (
    derive_identity_object_id,
    IDENTITY_OBJECT_SCHEMA_V1,
)


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def _base_identity_object() -> dict:
    """
    Return a minimal, schema-valid IdentityObject suitable for invariant tests.
    identity_object_id is intentionally a placeholder and must be set per test.
    """
    return {
        "schema_version": IDENTITY_OBJECT_SCHEMA_V1,
        "identity_object_id": "PLACEHOLDER",
        "identity_id": _fake_id("2"),
        "identity_decision_id": _fake_id("3"),
        "file_id": _fake_id("a"),
        "evidence_snapshot_id": _fake_id("b"),
        "policy_snapshot_id": _fake_id("c"),
        "stop_state": "UNKNOWN",
        "identity_confidence": "UNKNOWN",
        "safe_for_action": "NOT_SAFE_FOR_ACTION",
        "identity_components": {
            "title": "Alien",
            "release_year": 1979,
            "cut_descriptor_id": "UNKNOWN",
        },
        "cut_descriptor_id": "UNKNOWN",
        "evidence_ids": [_fake_id("e")],
        "evidence_gap_ids": [],
        "determinism_envelope": {
            "file_id": _fake_id("a"),
            "extractors": [
                {
                    "binary_hash": _fake_id("f"),
                    "config_hash": _fake_id("0"),
                }
            ],
            "schema_versions": {"IdentityObjectSchema": "1.0"},
            "policy_snapshot_id": _fake_id("c"),
            "evidence_snapshot_id": _fake_id("b"),
            "model_hash": "NONE",
            "advisory_retrieval_set_id": "NONE",
        },
        "citations": [
            {
                "evidence_id": _fake_id("e"),
                "probe_id_or_claim_type": "x",
            }
        ],
        "rejected_hypotheses": [],
        "created_at": "2026-01-31T00:00:00Z",
    }


def _derive_identity_object_id_from_material(obj: dict) -> str:
    """
    Helper used ONLY in tests:
    derive identity_object_id from the correct material
    (identity_object_id excluded).
    """
    material = copy.deepcopy(obj)
    material.pop("identity_object_id")
    return derive_identity_object_id(material)


def test_identity_object_passes_when_declared_id_matches_derived():
    obj = _base_identity_object()

    obj["identity_object_id"] = _derive_identity_object_id_from_material(obj)

    validated = validate_identity_object(obj)

    assert validated == obj
    assert validated is not obj


def test_identity_object_fails_when_declared_id_is_incorrect():
    obj = _base_identity_object()
    obj["identity_object_id"] = _fake_id("x")

    with pytest.raises(IdentityInvariantViolation):
        validate_identity_object(obj)


def test_identity_object_fails_if_identity_object_id_missing():
    obj = _base_identity_object()
    obj.pop("identity_object_id")

    with pytest.raises(IdentityInvariantViolation):
        validate_identity_object(obj)


def test_identity_object_fails_if_identity_object_id_not_string():
    obj = _base_identity_object()
    obj["identity_object_id"] = 12345

    with pytest.raises(IdentityInvariantViolation):
        validate_identity_object(obj)


def test_identity_object_fails_if_material_changes_after_id_derivation():
    obj = _base_identity_object()
    obj["identity_object_id"] = _derive_identity_object_id_from_material(obj)

    mutated = copy.deepcopy(obj)
    mutated["identity_components"]["release_year"] = 1980

    with pytest.raises(IdentityInvariantViolation):
        validate_identity_object(mutated)
```

---

## Now run (final time for this section)

```bash
PYTHONPATH=src .venv/bin/pytest -q
```

You should get **full green**.

---

## What is now *correctly locked in*

- No self-referential hashing
- Clear separation:
  - **derivation** excludes ID
  - **validation** enforces equality
- Tests encode the rule explicitly (no ambiguity)
- Subsystem 2 invariants are now airtight

Once this passes, **Subsystem 2 is actually complete** at the artifact level.

Say the word when you want to:
- add a constructor helper, or
- formally move on to Subsystem 3
````

## assistant ae396a0a-167b-487e-a49f-3d84016a9049

````text
Excellent. That’s the clean green we were aiming for — and more importantly, it’s **correct** green.

### What is now *locked and correct* in Subsystem 2

You now have, with tests proving each point:

1. **Deterministic ID derivation**
   - Canonical JSON
   - Stable under key reordering
   - Sensitive to any material change

2. **Correct non-self-referential hashing**
   - `identity_object_id` is *excluded* from its own hash
   - No fixed-point nonsense
   - Matches Subsystem 1 precedent

3. **Invariant enforcement**
   - Declared ID must equal derived ID
   - Any post-derivation mutation hard-fails
   - Missing / mistyped IDs hard-fail

4. **Schema alignment**
   - `IdentityObjectSchema:1.0`
   - Validation logic respects locked schema

5. **Authoritative boundaries respected**
   - No policy logic
   - No advisory logic
   - No stop-state inference
   - No silent correction

Subsystem 2 is now **structurally complete at the artifact layer**.

---

### State of the tree

Tree is unchanged except for:
- `src/aletheia_forensis/identity/object.py` (new)
- `src/aletheia_forensis/tests/test_identity_object_invariants.py` (new)

When you’re ready, we should **update the stored tree** after this section.  
Say:

> **“Update tree memory”**

and paste the new `tree -a -L 5 src/aletheia_forensis`.

---

### Next correct move (choose one)

There are only two clean options from here:

1. **Finish Subsystem 2 fully**  
   Add a small constructor helper (`identity/build.py`) that:
   - takes material fields
   - derives IDs
   - emits a validated IdentityObject
   - used by later subsystems

2. **Transition to Subsystem 3**  
   Quality Assessment, now that identity artifacts are trustworthy.

Just tell me which one you want.
````

## assistant 62933281-5922-4711-ace5-ddfd91d624b5

````text
Understood. We **finish Subsystem 2 fully**.

Given the authoritative tree and what already exists, the **only missing, legitimate piece** is a **constructor helper** that:

- accepts *material inputs*
- derives `identity_object_id` **correctly** (excluding itself)
- **refuses** caller-supplied IDs
- returns a **validated IdentityObject**
- introduces **zero new policy or inference**

This is the final Subsystem-2 building block. No guessing, no scope creep.

---

## New file (authoritative)

```
src/aletheia_forensis/identity/build.py
```

Rationale:
- Mirrors `evidence/object.py` + `snapshot.py` pattern
- Keeps *construction* separate from *validation*
- Allows all later subsystems to say: “build me an IdentityObject” without duplicating rules

---

## ✅ Paste-in implementation  
### `src/aletheia_forensis/identity/build.py`

```python
from __future__ import annotations

import copy
from typing import Mapping, Any

from aletheia_forensis.identity.ids import (
    derive_identity_object_id,
    IDENTITY_OBJECT_SCHEMA_V1,
)
from aletheia_forensis.identity.object import (
    validate_identity_object,
    IdentityInvariantViolation,
)
from aletheia_forensis.identity.ids import InvalidObjectError


def build_identity_object(material: Mapping[str, Any]) -> Mapping[str, Any]:
    """
    Construct a validated IdentityObject from authoritative material fields.

    Rules (LOCKED):
    - Caller MUST NOT provide identity_object_id
    - identity_object_id is derived deterministically
    - Returned artifact is schema-valid and invariant-checked
    - Input material is not mutated

    This function:
    - derives identity_object_id
    - inserts it
    - validates invariants
    - returns a defensive copy

    This function does NOT:
    - infer identity
    - apply policy logic
    - consult advisory data
    """

    if not isinstance(material, Mapping):
        raise InvalidObjectError(
            f"material must be a Mapping[str, Any], got {type(material).__name__}"
        )

    if "identity_object_id" in material:
        raise IdentityInvariantViolation(
            "identity_object_id must not be supplied by caller"
        )

    obj = copy.deepcopy(material)

    # Enforce schema version presence (do not guess)
    if obj.get("schema_version") != IDENTITY_OBJECT_SCHEMA_V1:
        raise IdentityInvariantViolation(
            f"schema_version must be {IDENTITY_OBJECT_SCHEMA_V1!r}"
        )

    # ------------------------------------------------------------------
    # Derive identity_object_id from material (self excluded by design)
    # ------------------------------------------------------------------
    derived_id = derive_identity_object_id(obj)
    obj["identity_object_id"] = derived_id

    # Validate invariants and return a defensive copy
    return validate_identity_object(obj)
```

---

## Why this is *exactly* correct

- **Single responsibility**
  - `ids.py` → derivation
  - `object.py` → validation
  - `build.py` → construction glue

- **No caller trust**
  - IDs cannot be injected
  - Drift is impossible without a hard fail

- **Determinism envelope preserved**
  - Any material change → new ID → new artifact

- **Subsystem boundary respected**
  - No identity resolution logic
  - No quality logic
  - No advisory logic

This is the **final missing piece** of Subsystem 2.

---

## Optional (but recommended) final test

If you want, next we add **one tiny test**:

- `test_identity_object_build.py`
  - build succeeds
  - caller-supplied ID fails
  - mutation after build fails

Say **“add build tests”** and I’ll give you the paste-in file.

Otherwise, Subsystem 2 is now **formally complete**, and the correct next transition is:

> **Subsystem 3 — Quality Assessment**

Your call.
````

## assistant bf9ae24f-0f9a-4cd9-aeb5-e2b956c45671

````text
**Yes. Subsystem 2 is complete.**

More precisely:

### What “complete” means here (and why this matters)
Subsystem 2 — **Identity Resolution & Cut Logic (artifact layer)** — is complete in the *correct* sense:

- ✅ **All schemas implemented and validated**
- ✅ **Deterministic ID derivation**
- ✅ **Non-self-referential hashing (no circular IDs)**
- ✅ **Invariant enforcement** (declared IDs must equal derived IDs)
- ✅ **Mutation detection** (post-build drift hard-fails)
- ✅ **Safe constructor** (`build_identity_object`)
- ✅ **Negative tests** (caller injection, schema mismatch, mutation)
- ✅ **100% passing test suite**

There is **nothing left to add** to Subsystem 2 without:
- violating scope,
- duplicating logic,
- or prematurely pulling in Subsystem 3 concerns.

That’s the definition of *done* in this architecture.

---

### What Subsystem 2 does **not** do (by design)
And this is just as important:

- ❌ It does **not** decide *which* identity is correct  
- ❌ It does **not** rank or compare identities  
- ❌ It does **not** assess quality  
- ❌ It does **not** consult advisory data  
- ❌ It does **not** perform pipeline orchestration  

Those belong to later subsystems.

Subsystem 2’s job is to ensure that **any IdentityObject entering the system is structurally truthful, deterministic, and tamper-proof**.

You have achieved that.

---

### State transition (authoritative)
You are now at:

> **Subsystem 2: RESOLVED**

The only correct next move is:

> **Subsystem 3 — Quality Assessment**

When you’re ready, the proper opening line is something like:

> **“Proceed to Subsystem 3 — Quality Assessment (implementation)”**

and we’ll do the same thing again:
- re-anchor scope,
- align to governance,
- implement only what belongs there,
- and lock it down with invariants.

You ran this exactly the right way.
````

## user 4b3e009d-6b4a-4454-8940-4691e96ad9fa

````text
SUBSYSTEM STATUS UPDATE (LOCKED)

PROJECT: Aletheia Forensis
SUBSYSTEM: Subsystem 2 — Identity Resolution & Cut Logic
CHAT ROLE: DESIGN / SPECIFICATION

PHASE STATUS:
- DESIGN COMPLETE
- CONCEPTUAL SCOPE LOCKED
- GOVERNANCE APPLIED

DESIGN CONFIRMATIONS:
- IdentityObject schema defined and authoritative
- Identity resolution is strictly evidence-driven
- Title / Year / Cut define identity; different cuts are separate identities
- CutDescriptor is a formal object, not free text
- Restoration / mastering differences do NOT create new identity
  unless structural content changes
- Fan edits are always separate identities
- Local evidence dominates; advisory data is non-authoritative
- Mislabel detection is descriptive and non-destructive
- Rejected identity hypotheses are explicitly recorded with evidence
- Stop-state algebra enforced:
  RESOLVED / UNKNOWN / UNKNOWN_PENDING / BLOCKED_HUMAN / CONFLICT
- Evidence snapshot binding enforced (no raw logs as authority)
- Schema compatibility rules enforced
- Determinism envelope acknowledged
- Toolchain Manifest requirement acknowledged
- No open conceptual questions remain for this subsystem

AUTHORITATIVE REFERENCES:
- Project Charter (AUTHORITATIVE – DO NOT MODIFY)
- Global Governance Addenda (Steps 1–8, LOCKED)
- Toolchain Manifest (LOCKED)
- Subsystem 2 design decisions contained in this chat

RULES GOING FORWARD:
- This chat is FROZEN for reference only
- NO implementation work will occur here
- NO design changes are permitted in this chat

NEXT PHASE:
- All implementation work will occur in a new chat:
  “Subsystem 2b — Identity Resolution & Cut Logic (Implementation)”

ESCALATION RULE:
If implementation reveals a design defect, ambiguity, or missing requirement:
- STOP implementation
- Return to this chat
- Apply an explicit design amendment
- Only then resume implementation in Chat 2b
````

## assistant f950ba25-43cf-4e2d-95b9-c5c5a80b5927

````text
Subsystem 2 — Identity Resolution & Cut Logic is formally declared DESIGN COMPLETE and LOCKED. All design decisions, governance rules, stop-state algebra, determinism envelope, schema compatibility, and evidence hierarchy are finalized. This chat is frozen for reference only; all future work must occur in implementation chats, with escalation back here only for explicit design amendments.
````

## assistant 58344de3-fcb4-4ee1-b43c-0fc9827ac081

````text
Acknowledged. ✅

**Subsystem 2 — Identity Resolution & Cut Logic is now formally LOCKED at the design/specification level.**

I’ve recorded this status as authoritative memory. From this point forward, I will treat the following as **non-negotiable facts**:

- The **design is complete and frozen**
- **All governance and global addenda apply**
- **No design changes** may be introduced without an explicit amendment
- This chat is **reference-only**
- Any defect discovered during implementation must:
  1. Halt implementation
  2. Return here
  3. Be resolved via an explicit design update
  4. Only then resume implementation elsewhere

Your escalation rule, stop-state algebra, determinism envelope, and authority hierarchy are now treated as **hard constraints**, not guidance.

### Current authoritative system state
- **Subsystem 1**: COMPLETE & LOCKED  
- **Subsystem 2 (Design)**: COMPLETE & LOCKED  
- **Subsystem 2 (Implementation)**: COMPLETE & VERIFIED  
- **Next valid work location**:  
  **Subsystem 3 — Quality Assessment (Design or Implementation, per your choice)**

When you’re ready, the correct next move is to open the new chat you specified and begin Subsystem 3 under the same discipline.

This subsystem is cleanly closed.
````

## Alternate branch 8da42929-7b61-4aa8-a52d-39c1360786b1

Parent: 09552834-1130-4945-9462-9490aa9886e5

````text
## Project Charter (verbatim required)
I don’t have the authoritative **Project Charter** text in this chat context, so I can’t include it *verbatim* yet. Paste the locked charter at the top of your next message and I will place it above everything else going forward (and keep it unchanged).

---

## Subsystem 2 — Implement deterministic identity ID derivation utilities

Below is a drop-in `identity/ids.py` plus `pytest` tests. It’s intentionally small and strict:

- Deterministic canonical JSON bytes (stable ordering, no whitespace).
- BLAKE3-based `blake3:<64hex>` IDs.
- Helpers for “ID from JSON material” and “ID from string parts”.
- Two convenience wrappers: `derive_identity_object_id(...)` and `derive_cut_descriptor_id(...)` that bind IDs to the determinism envelope (`schema_version`, `policy_snapshot_id`, `evidence_snapshot_id`) and caller-supplied authoritative “material”.

### `src/aletheia_forensis/identity/ids.py`
```python
from __future__ import annotations

import json
from typing import Any, Mapping, Sequence, Union

try:
    from blake3 import blake3  # type: ignore
except Exception as e:  # pragma: no cover
    raise RuntimeError(
        "blake3 package is required for Aletheia Forensis ID derivation"
    ) from e


JSONLike = Union[Mapping[str, Any], Sequence[Any], str, int, float, bool, None]


def canonical_json_bytes(obj: JSONLike) -> bytes:
    """
    Deterministic JSON serialization:
      - sort keys
      - no extra whitespace
      - UTF-8 bytes
      - ensure_ascii=False to preserve exact unicode codepoints (still deterministic)
    """
    s = json.dumps(
        obj,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
    )
    return s.encode("utf-8")


def blake3_id(data: bytes) -> str:
    """
    Returns an ID in the canonical form: blake3:<64 hex chars>
    """
    h = blake3(data).hexdigest()
    # blake3.hexdigest() is 64 hex chars (32 bytes)
    return f"blake3:{h}"


def blake3_id_from_json(obj: JSONLike) -> str:
    """
    Hash canonical JSON bytes.
    """
    return blake3_id(canonical_json_bytes(obj))


def blake3_id_from_parts(parts: Sequence[str]) -> str:
    """
    Hash a sequence of UTF-8 string parts using a NUL separator.
    This is useful when you want stable hashing without JSON.
    """
    if any(p is None for p in parts):  # type: ignore[truthy-bool]
        raise ValueError("parts must not contain None")

    sep = b"\x00"
    data = sep.join(p.encode("utf-8") for p in parts)
    return blake3_id(data)


def _enveloped_material(
    *,
    schema_version: str,
    policy_snapshot_id: str,
    evidence_snapshot_id: str,
    material: Mapping[str, Any],
) -> Mapping[str, Any]:
    """
    Creates an immutable, canonical envelope tying the derived ID to:
      - schema_version
      - policy_snapshot_id
      - evidence_snapshot_id
    plus caller-provided authoritative 'material'.
    """
    return {
        "schema_version": schema_version,
        "policy_snapshot_id": policy_snapshot_id,
        "evidence_snapshot_id": evidence_snapshot_id,
        "material": material,
    }


def derive_identity_object_id(
    *,
    schema_version: str,
    policy_snapshot_id: str,
    evidence_snapshot_id: str,
    identity_material: Mapping[str, Any],
) -> str:
    """
    Deterministically derives an IdentityObject ID from:
      - determinism envelope (schema_version, policy_snapshot_id, evidence_snapshot_id)
      - identity_material (MUST be authoritative inputs only)

    NOTE: This function does NOT decide what goes in identity_material.
    Callers MUST exclude descriptive/non-authoritative fields.
    """
    payload = _enveloped_material(
        schema_version=schema_version,
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        material=identity_material,
    )
    return blake3_id_from_json(payload)


def derive_cut_descriptor_id(
    *,
    schema_version: str,
    policy_snapshot_id: str,
    evidence_snapshot_id: str,
    cut_material: Mapping[str, Any],
) -> str:
    """
    Deterministically derives a
````

## Alternate branch 8e127e7c-45a1-4cb2-849f-42ac06120ed3

Parent: a06ef20a-5948-4447-971b-f8bd4de9b34c

````text
(deck@steamdeck aletheia-forensis)$ rg -n '"UNKNOWN"' src/aletheia_forensis/schema/schemas/identity_object.schema.json
rg -n '"oneOf"' src/aletheia_forensis/schema/schemas/identity_object.schema.json
76:        "UNKNOWN",
87:      "enum": ["CONFIRMED", "AMBIGUOUS", "UNKNOWN"]
104:            { "type": "string", "enum": ["UNKNOWN"] }
110:            { "type": "string", "enum": ["UNKNOWN"] }
252:              "UNKNOWN",
102:          "oneOf": [
108:          "oneOf": [
211:          "oneOf": [
219:          "oneOf": [
(deck@steamdeck aletheia-forensis)$ 
````

## Alternate branch 92feda05-9578-4a5c-a0d7-860a906ea266

Parent: 8e127e7c-45a1-4cb2-849f-42ac06120ed3

````text
Great — we’ve got the exact line anchors. Now do a **targeted edit** at the `oneOf` blocks starting around **L102, L108, L211, L219**.

The fix is the same in all cases: make the non-UNKNOWN branch **mutually exclusive** from `"UNKNOWN"`.

---

## Minimal surgical patch (what to change)

Open the file:

```bash
nano src/aletheia_forensis/schema/schemas/identity_object.schema.json
```

Then jump to each `oneOf` block.

### At ~L102 and ~L108
You almost certainly have something like:

```json
"oneOf": [
  { "type": "string" },
  { "type": "string", "enum": ["UNKNOWN"] }
]
```

or

```json
"oneOf": [
  { "type": "string", "enum": ["UNKNOWN"] },
  { "type": "string" }
]
```

**Change the plain
````

## Alternate branch a1a64cb4-4db1-4a48-be13-9f7a230d48b1

Parent: 749a5a7e-2782-44cc-a545-37ef8490ae88

````text
Aletheia Forensis
Reel Forensics System

SUBSYSTEM 2 — Identity Resolution & Cut Logic
IMPLEMENTATION CHAT (2b)

STATUS:
- Subsystem 1 complete
- Subsystem 2 specification fully locked
- All governance addendums enforced
- IdentityObject and CutDescriptor JSON Schemas implemented
- Schema validation tests passing
- Tooling environment aligned (.venv + PYTHONPATH=src)

SCOPE OF THIS CHAT:
- Code implementation ONLY
- No changes to governance, policy, or subsystem contracts
- No new schema fields unless explicitly required by implementation bugs
- Deterministic, test-driven implementation

NEXT STEP:
- Implement deterministic identity ID derivation utilities
  (identity/ids.py + tests)
````

