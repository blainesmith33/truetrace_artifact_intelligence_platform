# Historical fenced payloads — 8d

Source: `TrueTrace/8d_ Advisory Intelligence Layer (local AI intelligence layer)_697fe2bd-c4dc-8333-a1c2-c8620e61c77a.md`

Source blob: `ff8e9dfba741144da9434c2c864de94502b2cd0d`

Mechanical fence pairing; not certified segmentation.

## Source lines 169–371

```python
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
_ALLOWED_INTERNAL_TOPLEVEL: set[str] = {
    "advisory",
    "core",
    "util",
    "schema",
    "policy",
    "termination",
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
```

## Source lines 374–377

```bash
PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/advisory/tests -q
PYTHONPATH=src .venv/bin/pytest -q
```

## Source lines 443–651

```python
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
```

## Source lines 655–658

```bash
PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/advisory/tests -q
PYTHONPATH=src .venv/bin/pytest -q
```

## Source lines 793–1081

```python
"""
Advisory import-boundary guard

Goal:
- Prove advisory code does NOT import authoritative subsystems it must never consume.
- Allow only a narrow allowlist of internal packages (plus stdlib / third-party libs).
- Forbid relative imports that escape the advisory package (defense-in-depth).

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


def _advisory_root(repo_src_root: Path) -> Path:
    return repo_src_root / _INTERNAL_ROOT / "advisory"


def _iter_advisory_python_files(repo_src_root: Path) -> Iterator[Path]:
    """
    Yield all .py files under src/aletheia_forensis/advisory excluding:
    - __pycache__
    - tests/
    """
    advisory_root = _advisory_root(repo_src_root)
    for path in advisory_root.rglob("*.py"):
        parts = set(path.parts)
        if "__pycache__" in parts:
            continue
        # Exclude tests; this guard is about production advisory code boundaries.
        if "tests" in path.parts:
            continue
        yield path


def _advisory_subpackage_parts(py_file: Path, repo_src_root: Path) -> list[str]:
    """
    Given a file under src/aletheia_forensis/advisory, return the package parts
    beneath 'advisory' for the file's containing package.

    Examples:
      advisory/post_run.py -> []
      advisory/foo/bar.py  -> ["foo"]
      advisory/foo/baz/qux.py -> ["foo", "baz"]
    """
    advisory_root = _advisory_root(repo_src_root)
    rel = py_file.relative_to(advisory_root)
    # rel parts include filename; drop the filename
    pkg_parts = list(rel.parts[:-1])
    # Exclude any non-package directories implicitly; in this repo, advisory code
    # should be package-structured, but we treat directories as package parts.
    return pkg_parts


def _relative_import_escapes_advisory(*, level: int, current_subpkg_parts: list[str]) -> bool:
    """
    Determine whether a relative import escapes the advisory package.

    Python semantics:
      level=1 means "from ."
      level=2 means "from .." (one parent)
      level=3 means "from ..." (two parents)

    In advisory package context:
      Base is aletheia_forensis.advisory.<current_subpackages...>

    If the relative import climbs above 'advisory', it escapes and is forbidden.
    """
    if level <= 0:
        return False
    climb = level - 1  # level=1 climbs 0; level=2 climbs 1; etc.
    return climb > len(current_subpkg_parts)


def _extract_imports_with_context(
    *, tree: ast.AST, current_subpkg_parts: list[str]
) -> Iterable[tuple[int, str, bool]]:
    """
    Return tuples of:
      (lineno, module_string, is_relative_escape)

    - For `import a.b.c as x` → module_string = "a.b.c", is_relative_escape=False
    - For `from a.b import c`  → module_string = "a.b",   is_relative_escape=False
    - For relative imports:
        - If it escapes advisory → module_string describes the relative import, is_relative_escape=True
        - Otherwise ignored (allowed intra-advisory relative import) → not yielded
    """
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name:
                    yield (getattr(node, "lineno", 0) or 0, alias.name, False)

        elif isinstance(node, ast.ImportFrom):
            level = int(getattr(node, "level", 0) or 0)
            mod = node.module or ""

            if level and level > 0:
                # Relative import: allow only if it stays within advisory.
                if _relative_import_escapes_advisory(level=level, current_subpkg_parts=current_subpkg_parts):
                    desc = f"relative(level={level}, module='{mod}')"
                    yield (getattr(node, "lineno", 0) or 0, desc, True)
                continue

            # Absolute import-from
            if mod:
                yield (getattr(node, "lineno", 0) or 0, mod, False)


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

    current_subpkg_parts = _advisory_subpackage_parts(py_file, repo_src_root)

    hits: list[ImportHit] = []
    for lineno, mod, is_rel_escape in _extract_imports_with_context(
        tree=tree,
        current_subpkg_parts=current_subpkg_parts,
    ):
        if is_rel_escape:
            hits.append(
                ImportHit(
                    file=str(rel),
                    lineno=lineno,
                    import_stmt=mod,
                    internal_toplevel="RELATIVE_ESCAPE",
                )
            )
            continue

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

    Additionally, advisory must not use relative imports that escape the
    advisory package (defense-in-depth).
    """
    repo_src_root = _repo_root_from_this_file()
    violations: list[ImportHit] = []

    for py_file in _iter_advisory_python_files(repo_src_root):
        violations.extend(_check_file_for_boundary_violations(py_file, repo_src_root))

    if not violations:
        return

    # Provide a high-signal failure message with exact locations.
    lines: list[str] = []
    lines.append("Advisory import boundary violated: forbidden imports detected.")
    lines.append("")
    lines.append(f"Allowed internal toplevels: {sorted(_ALLOWED_INTERNAL_TOPLEVEL)}")
    lines.append(f"Explicit forbidden toplevels: {sorted(_FORBIDDEN_INTERNAL_TOPLEVEL)}")
    lines.append("Policy: internal imports are default-deny (must be explicitly allowlisted).")
    lines.append("Policy: relative imports must not escape the advisory package.")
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
```

## Source lines 1085–1088

```bash
PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/advisory/tests -q
PYTHONPATH=src .venv/bin/pytest -q
```

## Source lines 2011–2196

```
PROJECT CHARTER (AUTHORITATIVE)
────────────────────────────────────────

PROJECT NAME
Aletheia Forensis — The Reel Forensics Engine

VERSION
Core v1.0 (LOCKED)

STATUS
CORE FORENSIC SYSTEM COMPLETE, VERIFIED, AND FINAL

EFFECTIVE DATE
2026-02-01

────────────────────────────────────────
PURPOSE
────────────────────────────────────────

Aletheia Forensis is a forensic-quality system for determining truth,
correctness, and quality within a personal movie library.

Its purpose is to:
- determine what each video file actually contains
- detect and explain errors (mislabels, duplicates, inferior versions)
- rank versions by objective playback quality
- produce trusted, reviewable outputs, including a canonical movie archive

The system analyzes, explains, proposes, and EXECUTES — it never silently acts.

Accuracy, determinism, trust, and human accountability
take precedence over blind automation.

────────────────────────────────────────
PRIMARY OBJECTIVES (PRIORITY ORDER)
────────────────────────────────────────

1. Establish Truth
   - What movie does each file represent?
   - Is it mislabeled?
   - Is it duplicate content?

2. Enforce Correctness
   - No two files containing the same movie content may exist under different names
   - Mislabeling is always an error to be identified and corrected

3. Assess Quality
   - When multiple versions of the same movie exist, determine which is best by objective playback quality

4. Improve Infrastructure (AI-Driven, Governed)
   - Diagnose problems automatically
   - Propose concrete corrective actions
   - Execute approved changes safely and transparently
   - Preserve full provenance and auditability

────────────────────────────────────────
CORE GOVERNANCE (ALWAYS IN FORCE)
────────────────────────────────────────

- Authoritative vs Descriptive Data
  Descriptive data (filenames, paths, metadata) MUST NOT drive decisions.
  Authoritative evidence always prevails.

- Determinism Envelope
  Outputs are deterministic ONLY when all inputs are identical:
  file_hash (or authoritative file_bytes),
  extractor_binary_hash,
  extractor_config_hash,
  schema_version,
  policy_snapshot_id,
  evidence_snapshot_id,
  model_hash (if used),
  advisory_retrieval_set_id (if referenced).
  Any change requires a new evaluation and new artifact IDs.

- Snapshot Binding
  Every artifact MUST reference immutable evidence_snapshot_id
  and policy_snapshot_id.

- Schema Compatibility
  Every artifact MUST validate against its declared schema version.
  Unsupported or mismatched schemas MUST HARD FAIL.

- Stop-State Algebra (Authoritative Set)
  RESOLVED
  UNKNOWN
  UNKNOWN_PENDING
  BLOCKED_HUMAN
  CONFLICT
  HALT_CONFLICT
  HALT_STRUCTURAL

  No subsystem may invent new states or aliases.
  If no state applies, the system MUST HARD FAIL.

- Advisory Non-Authority
  AI advisory output is NON-AUTHORITATIVE.
  Advisory data may explain, hypothesize, and propose —
  but MUST NEVER influence authoritative decisions directly.

────────────────────────────────────────
MISSION STATEMENT (AUTHORITATIVE)
────────────────────────────────────────

To create AI-powered systems that operate, adapt, and improve
complex real-world infrastructure under strict human approval
and oversight.

────────────────────────────────────────
SUBSYSTEM CONTEXT
────────────────────────────────────────

SUBSYSTEM: 9 — AI Operator / Library Doctor
CHAT ROLE: IMPLEMENTATION / OPERATIONALIZATION

PURPOSE OF SUBSYSTEM 9:
- Turn the completed forensic core into an ACTIVE OPERATOR
- Allow AI (local) to:
  - scan authoritative artifacts
  - diagnose problems
  - generate concrete correction plans
  - submit those plans for approval
  - execute approved changes safely

This subsystem is where AI transitions from
“explaining” → “operating”.

────────────────────────────────────────
CURRENT STATE (AS OF HAND-OFF)
────────────────────────────────────────

- Core forensic system: COMPLETE and LOCKED
- Identity, quality, dupe/mislabel subsystems: COMPLETE
- Safety / approval / dry-run system: COMPLETE
- Termination & governance layer: COMPLETE
- Advisory Intelligence Layer (Subsystem 8):
  - Implemented
  - Hardened
  - Import-boundary enforced
  - Provably inert
  - LOCKED

All pytest tests across the repository are PASSING (100%).

────────────────────────────────────────
WHAT IS EXPLICITLY NOT DONE YET
────────────────────────────────────────

- No AI “doctor” exists yet that:
  - emits correction plans
  - drives execution end-to-end
- No local AI producer is wired to generate:
  - Correction Plans
  - Advisory Packets tied to those plans
- No unified operational loop exists that:
  - scans → diagnoses → proposes → approves → executes

These are INTENTIONALLY deferred to Subsystem 9.

────────────────────────────────────────
STARTING POINT FOR SUBSYSTEM 9a
────────────────────────────────────────

FIRST OBJECTIVE:
Build an AI-driven (or heuristic baseline) Library Doctor that:

1) Reads authoritative artifacts
2) Detects actionable issues
3) Emits a structured Correction Plan
4) Runs the plan through:
   - validation
   - dry-run
   - approval
5) Executes approved filesystem changes
6) Emits full provenance and audit artifacts

NO DESIGN CHANGES to Core v1.0 are permitted.
Only operational and implementation work is allowed.

WORKING CONVENTIONS:
- FULL-FILE REPLACEMENTS ONLY
- NO PATCH BLOCKS
- ONE HARDENING STEP AT A TIME
- STOP IMMEDIATELY if governance rules are violated
```
