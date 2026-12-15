"""
Subsystem 8 — Advisory Intelligence Layer
Non-consumption / non-authority enforcement tests.

Goal:
- AdvisoryPacket artifacts (and advisory code generally) must NEVER be imported
  by authoritative subsystems (identity, quality, dupe/mislabel, safety, termination).

This is enforced structurally by scanning imports in authoritative subsystem modules.
"""

from __future__ import annotations

import ast
from pathlib import Path
from typing import Iterable, List, Tuple


_AUTHORITATIVE_SUBSYSTEM_DIRS = [
    "identity",
    "quality",
    "dupe_mislabel",
    "safety",
    "termination",
]


def _repo_pkg_root() -> Path:
    """
    Resolve src/aletheia_forensis/ from this file's location.
    """
    # .../src/aletheia_forensis/advisory/tests/test_non_consumption.py
    # -> parents[3] == .../src/aletheia_forensis
    return Path(__file__).resolve().parents[3]


def _iter_py_files(pkg_dir: Path) -> Iterable[Path]:
    for p in pkg_dir.rglob("*.py"):
        # Skip __pycache__ or generated artifacts if present
        if "__pycache__" in p.parts:
            continue
        yield p


def _find_advisory_imports(py_path: Path) -> List[Tuple[int, str]]:
    """
    Return list of (lineno, import_string) for any import that references:
      - aletheia_forensis.advisory
      - aletheia_forensis.advisory.*
    """
    text = py_path.read_text(encoding="utf-8")
    tree = ast.parse(text, filename=str(py_path))

    hits: List[Tuple[int, str]] = []

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                name = alias.name
                if name == "aletheia_forensis.advisory" or name.startswith(
                    "aletheia_forensis.advisory."
                ):
                    hits.append((node.lineno, f"import {name}"))
        elif isinstance(node, ast.ImportFrom):
            mod = node.module or ""
            if mod == "aletheia_forensis.advisory" or mod.startswith(
                "aletheia_forensis.advisory."
            ):
                # Render a stable, minimal description
                names = ", ".join(a.name for a in node.names)
                hits.append((node.lineno, f"from {mod} import {names}"))

    return hits


def test_advisory_is_not_imported_by_authoritative_subsystems():
    """
    Advisory must remain formally inert and non-authoritative.

    Enforcement:
    - identity/, quality/, dupe_mislabel/, safety/, termination/ must not import
      aletheia_forensis.advisory.* at all.
    """
    root = _repo_pkg_root()

    violations: List[str] = []

    for subdir in _AUTHORITATIVE_SUBSYSTEM_DIRS:
        pkg = root / subdir
        if not pkg.exists():
            # If a subsystem directory ever disappears, that's a structural change
            # and should be caught explicitly rather than silently passing.
            violations.append(f"Missing authoritative subsystem directory: {pkg}")
            continue

        for py in _iter_py_files(pkg):
            hits = _find_advisory_imports(py)
            for lineno, desc in hits:
                violations.append(f"{py}:{lineno}: {desc}")

    assert not violations, (
        "Authoritative subsystems must not import advisory (non-authoritative guarantee).\n"
        + "\n".join(violations)
    )
