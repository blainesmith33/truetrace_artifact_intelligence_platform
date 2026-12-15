"""
Subsystem 8 — Advisory Intelligence Layer

IMPORT BOUNDARY LOCK (CI ENFORCED)

Rule:
- AdvisoryPacket / advisory subsystem MUST NOT be imported by any authoritative subsystem.
- Only Subsystem 8 (aletheia_forensis.advisory.*) may import itself.

This is stronger than "passes by construction":
it fails CI automatically if any authoritative module attempts to depend on advisory.
"""

from __future__ import annotations

import ast
from pathlib import Path
from typing import Iterable, List, Tuple


def _repo_root() -> Path:
    """
    Resolve repo root in a test-safe way:
    <repo>/src/aletheia_forensis/advisory/tests/test_import_boundary.py
    """
    return Path(__file__).resolve().parents[5]


def _src_root() -> Path:
    return _repo_root() / "src"


def _pkg_root() -> Path:
    return _src_root() / "aletheia_forensis"


def _iter_python_files(root: Path) -> Iterable[Path]:
    for p in root.rglob("*.py"):
        # exclude caches
        if "__pycache__" in p.parts:
            continue
        yield p


def _is_within(path: Path, parent: Path) -> bool:
    try:
        path.relative_to(parent)
        return True
    except Exception:
        return False


def _scan_forbidden_imports(py_path: Path) -> List[Tuple[int, str]]:
    """
    Return list of (lineno, message) for any forbidden advisory imports in this file.
    Uses AST to avoid matching comments/strings.
    """
    text = py_path.read_text(encoding="utf-8")
    try:
        tree = ast.parse(text, filename=str(py_path))
    except SyntaxError:
        # If this ever triggers, the repo is already broken; surface it clearly.
        return [(1, "SyntaxError while parsing; cannot verify import boundary")]

    findings: List[Tuple[int, str]] = []

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                name = alias.name
                if name == "aletheia_forensis.advisory" or name.startswith("aletheia_forensis.advisory."):
                    findings.append(
                        (getattr(node, "lineno", 1), f"Forbidden import: import {name}")
                    )

        elif isinstance(node, ast.ImportFrom):
            mod = node.module or ""
            # `from aletheia_forensis.advisory import X` or submodules
            if mod == "aletheia_forensis.advisory" or mod.startswith("aletheia_forensis.advisory."):
                findings.append(
                    (getattr(node, "lineno", 1), f"Forbidden import: from {mod} import ...")
                )

    return findings


def test_advisory_is_not_imported_by_authoritative_subsystems():
    """
    Enforce that no code outside aletheia_forensis/advisory imports advisory.

    This prevents:
    - AdvisoryPacket becoming an input to authoritative subsystems
    - accidental circular dependencies
    - "soft authority leakage" via shared helpers
    """
    pkg_root = _pkg_root()
    advisory_root = pkg_root / "advisory"

    violations: List[str] = []

    for py_path in _iter_python_files(pkg_root):
        # Advisory is allowed to import itself.
        if _is_within(py_path, advisory_root):
            continue

        findings = _scan_forbidden_imports(py_path)
        for lineno, msg in findings:
            rel = py_path.relative_to(_repo_root())
            violations.append(f"{rel}:{lineno}: {msg}")

    if violations:
        rendered = "\n".join(violations)
        raise AssertionError(
            "Import boundary violation: authoritative code must not import advisory.\n"
            + rendered
        )
