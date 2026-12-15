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
