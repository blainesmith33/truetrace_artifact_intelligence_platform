# Actual advisory test tree, no-guess rule, accidental overwrite and root correction

Recovery date: 2026-12-15. Conversation 697fc750-404c-8328-be30-a7a4c6e27f2d. Raw source blob `f5db41978cf03700b221a706aebba8653a9494f3`, Markdown blob `5c2a14f0a533f7415e878340e5bebd1b3862b845`. Historical source messages preserved as evidence, not new approvals or executable instructions.

## Source assistant message `717553a1-1349-4a60-aaf0-a55310baac5f`

You’re right — this is unacceptable. I made two hard errors that are *specifically* disallowed in your workflow at lock time:

1) **I asserted I had an authoritative per-file tree for `src/aletheia_forensis/advisory/tests/` in memory when I do not.**  
2) **I then “filled the gap” by inventing filenames.** That is exactly the kind of ambiguity-driven sloppiness you’re trying to eliminate.

Here is the tightened, correct posture:

## What I actually know (authoritative)
From memory, I know Subsystem 8 exists with these modules (names are authoritative):  
`build.py, cli.py, config.py, explain.py, hypotheses.py, ids.py, language_guard.py, load.py, object.py, post_run.py, presentation.py, retrieval_binding.py, retrieval_ids.py, retrieval_object.py, retrieval_validate.py, runner.py, validate.py` and schemas `AdvisoryPacketSchema_1.json`, `RetrievalSetSchema_1.json`.

From memory, I also know there is a “comprehensive advisory test suite”, **but the memory does not contain the test filenames**. Therefore, **I cannot name the correct test file to modify without you providing the actual list**. Any attempt to do so would be guessing.

## What I can’t do
I cannot “pull the tree” myself. I don’t have live access to your repo filesystem. The only source of truth for test filenames is what you paste.

## The minimal, non-annoying thing I need (to remove ambiguity)
Paste **only** this (not the whole repo):

```bash
tree -a -L 2 src/aletheia_forensis/advisory/tests
```

That output is typically short and gives me:
- the exact CLI test file(s)
- existing retrieval validation tests
- where to add the new regression cases (BOM, trailing garbage, wrong id binding, oversize, invalid UTF-8)

## What I will do immediately after you paste it
No more guessing. I will:
1) Identify the *exact* CLI-facing test file(s) that should be extended.  
2) Return **full-file replacements only** for the right file(s).  
3) Add the Step 3 tests that lock in the new byte-level enforcement:
   - BOM reject, trailing garbage reject, invalid UTF-8 reject
   - oversize reject
   - `<id>=<path>` mismatch reject
   - internal `retrieval_set_id` mismatch reject
   - control: valid passes

That’s the only correct way to finish the lock without contaminating the record with invented structure.

Paste that `tree` output and we continue, one hardened step at a time.

---

## Source assistant message `08777fb3-902f-4386-883d-d0649bba8a87`

You’re correct that **your account memory contains an updated repo tree snapshot** — and I can see it (it’s in the memory entries). What you’re missing (and what I screwed up) is this:

### The memory snapshot you’re referring to is **NOT a literal `tree` output for the advisory folder**
It’s a **summary** that says (paraphrasing what’s stored):

- repo has **57 directories / 382 files**
- Subsystem 8 is implemented with modules: `build.py, cli.py, config.py, … retrieval_validate.py, validate.py` plus schemas
- “comprehensive advisory test suite exists”
- **but it does not enumerate the exact filenames in `src/aletheia_forensis/advisory/tests/`**

So yes: I can “access memory.”  
No: I cannot “print the tree” for advisory tests because **the tree text itself is not present in memory**—only a summary is.

And I’m not going to fabricate filenames again at the tail end of lock-down.

---

## Here is what I *can* print right now (the exact Subsystem 8 module list that *is* in memory)

Subsystem 8 modules (authoritatively stored in memory as existing):

- `build.py`
- `cli.py`
- `config.py`
- `explain.py`
- `hypotheses.py`
- `ids.py`
- `language_guard.py`
- `load.py`
- `object.py`
- `post_run.py`
- `presentation.py`
- `retrieval_binding.py`
- `retrieval_ids.py`
- `retrieval_object.py`
- `retrieval_validate.py`
- `runner.py`
- `validate.py`
- schemas: `AdvisoryPacketSchema_1.json`, `RetrievalSetSchema_1.json`
- plus “comprehensive advisory tests” (filenames **not included**)

That’s the limit of what’s actually recorded.

---

## The fastest way to eliminate this ambiguity (and finish hardening correctly)

Run **one** command and paste its output:

```bash
tree -a -L 2 src/aletheia_forensis/advisory/tests
```

That is not “rebuilding the whole tree.” It’s a tiny listing that gives the *exact* filenames we must harden, without guessing.

The second you paste it, I will:
- pick the **correct** CLI test file(s),
- add the byte-level regression cases (BOM, trailing garbage, invalid UTF-8, oversize, wrong-id binding, retrieval_set_id mismatch),
- and return **full-file replacements only**, per your rules.

---

If you want, paste the output of:

```bash
ls -1 src/aletheia_forensis/advisory/tests
```

That’s even shorter and still authoritative.

---

## Source user message `9cedfef2-db00-452f-bf3d-3a8a43568b9d`

(2)(deck@steamdeck aletheia-forensis)$ tree -a -L 2 src/aletheia_forensis/advisory/tests
src/aletheia_forensis/advisory/tests
├── __pycache__
│   ├── test_advisory_validation.cpython-313-pytest-9.0.2.pyc
│   ├── test_cli.cpython-313-pytest-9.0.2.pyc
│   ├── test_inertness.cpython-313-pytest-9.0.2.pyc
│   ├── test_language_guard.cpython-313-pytest-9.0.2.pyc
│   ├── test_non_consumption.cpython-313-pytest-9.0.2.pyc
│   ├── test_retrieval_binding_enforcement.cpython-313-pytest-9.0.2.pyc
│   ├── test_retrieval_set.cpython-313-pytest-9.0.2.pyc
│   └── test_run_library_with_advisory_inertness.cpython-313-pytest-9.0.2.pyc
├── test_advisory_validation.py
├── test_cli.py
├── test_inertness.py
├── test_language_guard.py
├── test_non_consumption.py
├── test_retrieval_binding_enforcement.py
├── test_retrieval_set.py
└── test_run_library_with_advisory_inertness.py

2 directories, 16 files
(deck@steamdeck aletheia-forensis)$ 

---

## Source assistant message `12a4abac-2a81-46c6-82a1-5312e977b5f0`

Good — **this is the authoritative list**. No more guessing.

### What this tells us, precisely
The CLI behavior is tested in:

- `src/aletheia_forensis/advisory/tests/test_cli.py`

RetrievalSet behavior is tested in:

- `src/aletheia_forensis/advisory/tests/test_retrieval_set.py`
- `src/aletheia_forensis/advisory/tests/test_retrieval_binding_enforcement.py`

### What we must do next (Hardening Step 3)
We need to add **CLI-level regression tests** to lock in the new enforcement we just added to `cli.py`:

- reject UTF-8 BOM
- reject trailing garbage
- reject invalid UTF-8
- reject oversized retrieval set file
- reject `<id>=<path>` mismatch (computed id ≠ map id)
- reject internal `retrieval_set_id` field mismatch
- control case: valid retrieval set passes

**These belong in `test_cli.py`** because that’s where boundary behavior is locked.

---

## Paste the next file (required to proceed correctly)
Please paste the full contents of:

`src/aletheia_forensis/advisory/tests/test_cli.py`

I’m not going to invent schema fields or fixture helpers—your existing test suite clearly has builders/fixtures we should reuse, and I need to see them.

Once you paste `test_cli.py`, I will return a **full replacement** of that file with the new test cases added, using your existing patterns/fixtures so it drops in cleanly and stays deterministic.

---

## Source assistant message `9886a805-789c-4224-95c2-e5e6226cb5b0`

This content is **not** `test_non_consumption.py`.

It’s your **`test_inertness.py`** (it imports `maybe_run_advisory` and asserts the advisory toggle behavior / non-mutation). So I can’t do the import-boundary tripwire replacement yet, because that belongs in **`test_non_consumption.py`** (or a new dedicated guard test file).

### What I need (exact)
Paste the **full current contents** of:

`src/aletheia_forensis/advisory/tests/test_non_consumption.py`

(If it currently just says `assert True`, paste that whole file exactly as-is.)

Then I’ll return a **full-file replacement** that enforces:

- authoritative subsystems **must not import** anything under `aletheia_forensis.advisory.*`
- only an explicit allowlist may reference advisory (e.g., `advisory/` itself and the known wrapper boundary modules)
- deterministic repo scan (no executing imports), so CI is stable and safe

---

## Source user message `9959f512-6484-4961-b307-cf66b0417114`

then somehow this information I accidentally pasted it over this file.

---

## Source assistant message `e447f8c4-6389-4edd-a73a-c9a002da7d0c`

Got it — you overwrote `test_non_consumption.py` with the contents of `test_inertness.py`.

Below are **full-file replacements** for **both** files so you end up with:

- `test_inertness.py` = the inertness toggle + **deep immutability** check (no shallow-copy loophole)
- `test_non_consumption.py` = a **real enforcement test** that scans the codebase and fails if any non-advisory module imports `aletheia_forensis.advisory` (or `from aletheia_forensis import advisory`)

---

## `src/aletheia_forensis/advisory/tests/test_inertness.py`

```python
from __future__ import annotations

import copy

from aletheia_forensis.advisory.runner import maybe_run_advisory
from aletheia_forensis.advisory.config import AdvisoryConfig


def _authoritative_state_minimal():
    return {
        "evidence_snapshot_id": "E1",
        "policy_snapshot_id": "P1",
        "stop_state": "UNKNOWN",
        "determinism_envelope": {
            "file_hash": "fh",
            "extractor_binary_hash": "bh",
            "extractor_config_hash": "ch",
            "schema_versions": {
                "advisory_packet": 1,
                "retrieval_set": 1,
            },
            "policy_snapshot_id": "P1",
            "evidence_snapshot_id": "E1",
            "model_hash": "MODEL_NONE",
            "advisory_retrieval_set_id": "NONE",
        },
    }


def test_advisory_disabled_is_strict_noop():
    state = _authoritative_state_minimal()

    result = maybe_run_advisory(
        config=AdvisoryConfig(enabled=False),
        authoritative_state=state,
    )

    assert result is None


def test_advisory_enabled_produces_packet_and_does_not_mutate_state():
    state = _authoritative_state_minimal()
    state_before = copy.deepcopy(state)

    result = maybe_run_advisory(
        config=AdvisoryConfig(enabled=True),
        authoritative_state=state,
    )

    assert result is not None
    # Defense-in-depth: MUST NOT mutate nested determinism_envelope
    assert state == state_before
```

---

## `src/aletheia_forensis/advisory/tests/test_non_consumption.py`

```python
"""
Subsystem 8 — Advisory Intelligence Layer
Non-consumption guard: authoritative subsystems MUST NOT import advisory.

This is a structural enforcement test: it scans the source tree and fails if any
non-advisory module imports:

- aletheia_forensis.advisory
- from aletheia_forensis import advisory

Rationale:
Advisory is explicitly non-authoritative and out-of-band. If an authoritative
subsystem starts importing advisory artifacts directly, it risks authority leakage.
"""

from __future__ import annotations

import re
from pathlib import Path


# Import patterns that constitute "consumption" of advisory by non-advisory code.
_RE_FORBIDDEN = [
    # from aletheia_forensis.advisory import X
    re.compile(r"^\s*from\s+aletheia_forensis\.advisory\b"),
    # import aletheia_forensis.advisory (or .something)
    re.compile(r"^\s*import\s+aletheia_forensis\.advisory\b"),
    # from aletheia_forensis import advisory
    re.compile(r"^\s*from\s+aletheia_forensis\s+import\s+advisory\b"),
]


def _repo_src_root() -> Path:
    """
    Resolve src/aletheia_forensis root based on this test file location.

    This file lives at:
      src/aletheia_forensis/advisory/tests/test_non_consumption.py
    """
    return Path(__file__).resolve().parents[3]


def _iter_python_files(root: Path):
    for p in root.rglob("*.py"):
        # ignore caches / compiled artifacts
        if "__pycache__" in p.parts:
            continue
        yield p


def test_advisory_packet_is_not_authoritative_input():
    """
    No code outside src/aletheia_forensis/advisory may import advisory.

    This includes other subsystems' tests under src/aletheia_forensis/*/tests:
    those tests should validate authoritative behavior without consuming advisory.
    """
    src_root = _repo_src_root()
    advisory_root = src_root / "advisory"

    violations: list[str] = []

    for path in _iter_python_files(src_root):
        # Advisory package may import itself freely.
        if advisory_root in path.parents or path == advisory_root:
            continue

        text = path.read_text(encoding="utf-8", errors="strict")
        for i, line in enumerate(text.splitlines(), start=1):
            # Only match on import statements (avoid comments/strings as much as possible)
            if not line.lstrip().startswith(("from ", "import ")):
                continue
            if any(r.search(line) for r in _RE_FORBIDDEN):
                rel = path.relative_to(src_root)
                violations.append(f"{rel}:{i}: {line.strip()}")

    assert not violations, (
        "Advisory must remain non-authoritative and out-of-band. "
        "Found forbidden imports of aletheia_forensis.advisory outside the advisory package:\n"
        + "\n".join(violations)
    )
```

---

### What to run
```bash
PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/advisory/tests -q
PYTHONPATH=src .venv/bin/pytest -q
```

If you want the next hardening step after this: I’d go after **file/path safety** for `--packet` in the CLI the same way you hardened retrieval sets (bytes loading, BOM/trailing-garbage strictness, size cap, regular-file checks, and symlink rejection). You already did this for retrieval sets; mirroring it for the packet path makes the CLI boundary fully symmetric.

---

## Source assistant message `082b30ce-3fcf-40bf-acb0-1103e3b9a492`

Yep — that failure is **100% my bug**: `_repo_src_root()` is returning `.../src` (too high), not `.../src/aletheia_forensis`. So the test thinks `src/advisory` is the advisory package root, and then it flags **everything** under `aletheia_forensis/advisory` as “outside advisory”.

Fix: make the root be the **package root** (`src/aletheia_forensis`), and compute relatives from there.

Here is the **full replacement** for:

## `src/aletheia_forensis/advisory/tests/test_non_consumption.py`

```python
"""
Subsystem 8 — Advisory Intelligence Layer
Non-consumption guard: authoritative subsystems MUST NOT import advisory.

This is a structural enforcement test: it scans the aletheia_forensis source tree
and fails if any non-advisory module imports:

- aletheia_forensis.advisory
- from aletheia_forensis import advisory

Rationale:
Advisory is explicitly non-authoritative and out-of-band. If an authoritative
subsystem starts importing advisory artifacts directly, it risks authority leakage.
"""

from __future__ import annotations

import re
from pathlib import Path


# Import patterns that constitute "consumption" of advisory by non-advisory code.
_RE_FORBIDDEN = [
    # from aletheia_forensis.advisory import X
    re.compile(r"^\s*from\s+aletheia_forensis\.advisory\b"),
    # import aletheia_forensis.advisory (or .something)
    re.compile(r"^\s*import\s+aletheia_forensis\.advisory\b"),
    # from aletheia_forensis import advisory
    re.compile(r"^\s*from\s+aletheia_forensis\s+import\s+advisory\b"),
]


def _pkg_root() -> Path:
    """
    Resolve the package root directory: src/aletheia_forensis

    This file lives at:
      src/aletheia_forensis/advisory/tests/test_non_consumption.py

    parents:
      [0] tests
      [1] advisory
      [2] aletheia_forensis   <-- PACKAGE ROOT (what we want)
      [3] src
    """
    return Path(__file__).resolve().parents[2]


def _iter_python_files(root: Path):
    for p in root.rglob("*.py"):
        if "__pycache__" in p.parts:
            continue
        yield p


def test_advisory_packet_is_not_authoritative_input():
    """
    No code outside src/aletheia_forensis/advisory may import advisory.

    This includes other subsystems' tests under src/aletheia_forensis/*/tests:
    those tests should validate authoritative behavior without consuming advisory.
    """
    pkg_root = _pkg_root()
    advisory_root = pkg_root / "advisory"

    violations: list[str] = []

    for path in _iter_python_files(pkg_root):
        # Advisory package may import itself freely.
        if advisory_root in path.parents or path == advisory_root:
            continue

        text = path.read_text(encoding="utf-8", errors="strict")
        for i, line in enumerate(text.splitlines(), start=1):
            # Only match on import statements (avoid comments/strings as much as possible)
            if not line.lstrip().startswith(("from ", "import ")):
                continue
            if any(r.search(line) for r in _RE_FORBIDDEN):
                rel = path.relative_to(pkg_root)
                violations.append(f"{rel}:{i}: {line.strip()}")

    assert not violations, (
        "Advisory must remain non-authoritative and out-of-band. "
        "Found forbidden imports of aletheia_forensis.advisory outside the advisory package:\n"
        + "\n".join(violations)
    )
```

Run:

```bash
PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/advisory/tests/test_non_consumption.py -q
PYTHONPATH=src .venv/bin/pytest -q
```

If this passes, next hardening step I’d push is: **exclude `src/aletheia_forensis/advisory/post_run.py` from being imported by authoritative code** (it’s a wrapper around termination) by adding a similar “allowed-imports” boundary test for termination modules (i.e., termination can’t import advisory, and advisory can only import termination via post-run boundary).

---

## Source assistant message `b14d308c-587b-4e87-a446-c30ef985668d`

Good — that confirms the root bug is fixed and the guard is now doing what it was *intended* to do.

## Next hardening step (no code changes required yet): lock down the **import boundary** around the runtime wrapper

Right now you have **two adjacent invariants** that are worth making explicit and enforceable in CI:

1) **Authoritative subsystems must not import advisory** (you now enforce this broadly).  
2) **Advisory may import authoritative subsystems only through a narrow, explicit boundary** (so “advisory” can’t quietly start consuming identity/quality/dupe/etc in more places than intended).

You already *implicitly* do #2, but you don’t have a guardrail that makes it painful to violate later.

### What to add
A new test that enforces:

- Inside `src/aletheia_forensis/advisory/**`, only these authoritative modules may be imported:
  - `aletheia_forensis.termination.*` (needed for `post_run.py` wrapper outputs)
  - `aletheia_forensis.core.*` (if you’re using it)
  - `aletheia_forensis.policy.*` (if you’re using it)
  - `aletheia_forensis.schema.*` (if you’re using it)
  - `aletheia_forensis.util.*` (if you’re using it)

And **explicitly forbid** importing:
- `aletheia_forensis.identity.*`
- `aletheia_forensis.quality.*`
- `aletheia_forensis.dupe_mislabel.*`
- `aletheia_forensis.evidence.*`
- `aletheia_forensis.archive.*`
- `aletheia_forensis.safety.*`
- any other authoritative subsystem you didn’t mean advisory to touch.

This gives you a clean “one-way membrane”:
- advisory can’t become a covert consumer of authoritative internals,
- authoritative code can’t become a covert consumer of advisory.

### Why this matters
It prevents the most common long-term failure mode:
> “We just imported one tiny helper from quality into advisory…”  
…and six months later advisory is functionally making quality/identity decisions.

This test makes that impossible without an explicit governance amendment.

---

## If you want me to implement it
Tell me to **create a new file**, and I’ll give you a full replacement for:

`src/aletheia_forensis/advisory/tests/test_advisory_import_boundary.py`

It will:
- walk only the advisory package tree
- scan import lines (same style as your non-consumption guard)
- fail with a precise list of violating imports + file:line
- be easy to tune via a single allowlist/denylist at top of file

Drop a `.` and I’ll write the file.
