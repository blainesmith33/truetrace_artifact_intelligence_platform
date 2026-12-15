"""
Advisory import-boundary guard

Goal:
- Prove advisory code does NOT import authoritative subsystems it must never consume.
- Allow only a narrow allowlist of internal packages (plus stdlib / third-party libs).

This is a governance hardening test. It does not change runtime behavior; it
prevents accidental coupling from advisory -> authoritative decision layers.
"""

from __future__ import annotations

import ast
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, Iterator


# ──────────────────────────────────────────────────────────────────────────────
# Policy
# ──────────────────────────────────────────────────────────────────────────────

_INTERNAL_ROOT = "aletheia_forensis"

# Advisory is permitted to import itself, plus a minimal set of shared utilities
# and governance/termination layers that are explicitly allowed for display/explain.
#
# Note: `run_library` is a top-level module (aletheia_forensis/run_library.py)
# that provides a library-style entrypoint/harness into the core pipeline. It is
# not itself an authoritative decision subsystem; it is an orchestrator surface
# used for runtime integration and post-run packaging/inertness checks.
_ALLOWED_INTERNAL_TOPLEVEL: set[str] = {
    "advisory",
    "core",
    "util",
    "schema",
    "policy",
    "termination",
    "run_library",
}

# These are explicitly NOT allowed because they represent authoritative forensic
# decision-making layers, content truth/quality logic, or output mutation planning.
# (This list is intentionally conservative.)
_FORBIDDEN_INTERNAL_TOPLEVEL: set[str] = {
    "identity",
    "quality",
    "dupe_mislabel",
    "evidence",
    "archive",
    "safety",
    "runners",
    "storage",
    "provenance",
    # If new authoritative subsystems are added later, update this list.
}


# ──────────────────────────────────────────────────────────────────────────────
# Implementation
# ──────────────────────────────────────────────────────────────────────────────

@dataclass(frozen=True)
class ImportHit:
    file: str
    lineno: int
    import_stmt: str
    internal_toplevel: str


def _repo_root_from_this_file() -> Path:
    """
    Resolve repository root by walking up from:
      src/aletheia_forensis/advisory/tests/test_advisory_import_boundary.py
    to:
      <repo>/src
    """
    p = Path(__file__).resolve()
    # .../src/aletheia_forensis/advisory/tests/test_*.py
    # parents:
    # 0 tests
    # 1 advisory
    # 2 aletheia_forensis
    # 3 src
    return p.parents[3]


def _iter_advisory_python_files(repo_src_root: Path) -> Iterator[Path]:
    """
    Yield all .py files under src/aletheia_forensis/advisory excluding:
    - __pycache__
    - tests/
    """
    advisory_root = repo_src_root / _INTERNAL_ROOT / "advisory"
    for path in advisory_root.rglob("*.py"):
        parts = set(path.parts)
        if "__pycache__" in parts:
            continue
        # Exclude tests; this guard is about production advisory code boundaries.
        if "tests" in path.parts:
            continue
        yield path


def _extract_import_module_strings(tree: ast.AST) -> Iterable[tuple[int, str]]:
    """
    Return (lineno, module_string) for all imports in an AST.

    For `import a.b.c as x` → module_string = "a.b.c"
    For `from a.b import c`  → module_string = "a.b"
    For relative imports (`from . import x`) → module_string = "" (ignored here)
    """
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name:
                    yield (getattr(node, "lineno", 0) or 0, alias.name)
        elif isinstance(node, ast.ImportFrom):
            # Skip relative imports; those should resolve within advisory anyway.
            if node.level and node.level > 0:
                continue
            mod = node.module or ""
            if mod:
                yield (getattr(node, "lineno", 0) or 0, mod)


def _internal_toplevel_from_module(mod: str) -> str | None:
    """
    If `mod` is an internal import (aletheia_forensis.<toplevel>....),
    return "<toplevel>", else None.
    """
    if not mod.startswith(_INTERNAL_ROOT + "."):
        return None
    rest = mod[len(_INTERNAL_ROOT) + 1 :]
    if not rest:
        return None
    return rest.split(".", 1)[0]


def _check_file_for_boundary_violations(py_file: Path, repo_src_root: Path) -> list[ImportHit]:
    text = py_file.read_text(encoding="utf-8")
    tree = ast.parse(text, filename=str(py_file))
    rel = py_file.relative_to(repo_src_root)

    hits: list[ImportHit] = []
    for lineno, mod in _extract_import_module_strings(tree):
        top = _internal_toplevel_from_module(mod)
        if top is None:
            continue  # stdlib / third-party
        if top in _ALLOWED_INTERNAL_TOPLEVEL:
            continue
        # Anything internal that isn't explicitly allowed is treated as forbidden.
        # This is "default deny" for internal imports.
        hits.append(
            ImportHit(
                file=str(rel),
                lineno=lineno,
                import_stmt=mod,
                internal_toplevel=top,
            )
        )
    return hits


# ──────────────────────────────────────────────────────────────────────────────
# Tests
# ──────────────────────────────────────────────────────────────────────────────

def test_advisory_import_boundary_default_deny_internal_imports() -> None:
    """
    Advisory must not import internal packages outside the allowlist.

    This enforces "formal inertness" at the dependency layer:
    advisory can format/explain/render, but must not depend on the
    authoritative decision engines directly.
    """
    repo_src_root = _repo_root_from_this_file()
    violations: list[ImportHit] = []

    for py_file in _iter_advisory_python_files(repo_src_root):
        violations.extend(_check_file_for_boundary_violations(py_file, repo_src_root))

    if not violations:
        return

    # Provide a high-signal failure message with exact locations.
    lines: list[str] = []
    lines.append("Advisory import boundary violated: internal imports outside allowlist detected.")
    lines.append("")
    lines.append(f"Allowed internal toplevels: {sorted(_ALLOWED_INTERNAL_TOPLEVEL)}")
    lines.append(f"Explicit forbidden toplevels: {sorted(_FORBIDDEN_INTERNAL_TOPLEVEL)}")
    lines.append("Note: internal imports are default-deny (must be explicitly allowlisted).")
    lines.append("")
    lines.append("Violations:")
    for v in sorted(violations, key=lambda x: (x.file, x.lineno, x.import_stmt)):
        lines.append(f"  - {v.file}:{v.lineno}: imports '{v.import_stmt}' (toplevel='{v.internal_toplevel}')")

    raise AssertionError("\n".join(lines))


def test_advisory_import_boundary_forbidden_list_is_disjoint_from_allowlist() -> None:
    """
    Sanity check: policy sets must not overlap.
    """
    overlap = _ALLOWED_INTERNAL_TOPLEVEL.intersection(_FORBIDDEN_INTERNAL_TOPLEVEL)
    assert not overlap, f"Policy error: allowlist and forbidden list overlap: {sorted(overlap)}"
