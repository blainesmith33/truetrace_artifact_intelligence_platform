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
