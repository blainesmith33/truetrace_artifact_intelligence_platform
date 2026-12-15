# Alternate branch — incomplete historical non-consumption proposal

Recovery date: 2026-12-15. Conversation 697fc750-404c-8328-be30-a7a4c6e27f2d. Raw source blob `f5db41978cf03700b221a706aebba8653a9494f3`, Markdown blob `5c2a14f0a533f7415e878340e5bebd1b3862b845`. Historical source messages preserved as evidence, not new approvals or executable instructions.

Message `efe26976-5b98-4015-b851-7096c9cfc825`; parent `9959f512-6484-4961-b307-cf66b0417114`; off active ancestry. Original response ends mid-statement; preserve incomplete and do not infer missing content or select as final implementation.

Understood: you overwrote `src/aletheia_forensis/advisory/tests/test_non_consumption.py` with what is effectively the contents of `test_inertness.py`.

### Immediate fix (no guessing, full-file replacement)

Here is the **full correct replacement** for:

`src/aletheia_forensis/advisory/tests/test_non_consumption.py`

This turns the old “assert True” into a real **import-boundary tripwire** that scans the repo textually and fails if any **authoritative** subsystem imports `aletheia_forensis.advisory...` (or `from ...advisory import ...`). It also enforces an explicit allowlist.

> **Drop-in:** replace the entire file with the following.

```python
"""
Subsystem 8 — Advisory Intelligence Layer
Non-consumption / import-boundary enforcement.

Goal:
- Advisory is NON-AUTHORITATIVE and must not be consumed by authoritative subsystems.
- The only places allowed to import advisory code are:
  - the advisory subsystem itself
  - the explicit runtime wrapper boundary that deliberately produces out-of-band advisory

This test is intentionally "dumb but strict":
- It scans repository source as TEXT (no importing/executing).
- It fails CI if any forbidden module imports `aletheia_forensis.advisory` anywhere.

Rationale:
- A future refactor could accidentally thread AdvisoryPacket (or helpers) into
  identity/quality/dupe/safety/termination, violating governance.
- A textual guard is deterministic and catches the mistake early.
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Iterable, List, Tuple


# Detect both:
#   import aletheia_forensis.advisory
#   import aletheia_forensis.advisory.runner as x
#   from aletheia_forensis.advisory import ...
#   from aletheia_forensis.advisory.runner import ...
_IMPORT_RE = re.compile(
    r"(?m)^\s*(?:from|import)\s+aletheia_forensis\.advisory(?:\.|\s|$)"
)


def _repo_root_from_this_file() -> Path:
    """
    Resolve repo root deterministically from this test file location.

    Expected layout:
      <repo>/src/aletheia_forensis/advisory/tests/test_non_consumption.py
    """
    here = Path(__file__).resolve()
    # .../src/aletheia_forensis/advisory/tests/test_non_consumption.py
    # repo root is 5 parents up from "tests": tests -> advisory -> aletheia_forensis -> src -> repo
    return here.parents[5]


def _iter_python_files(src_root: Path) -> Iterable[Path]:
    for p in src_root.rglob("*.py"):
        # Skip cache / build artifacts defensively
        if "__pycache__" in p.parts:
            continue
        yield p


def _is_allowed_importer(rel: Path) -> bool:
    """
    Allowlist:
    - advisory subsystem itself (it obviously imports itself)
    - the explicit wrapper boundary in advisory/post_run.py
    - advisory tests
    """
    rel_posix = rel.as_posix()

    if rel_posix.startswith("src/aletheia_forensis/advisory/"):
        return True

    # Explicit, intentional boundary: authoritative runtime wrapper that attaches advisory out-of-band.
    # If you later move/rename this, update the allowlist along with the implementation change.
    if rel_posix == "src/aletheia_forensis/advisory/post_run.py":
        return True

    return False


def _find_forbidden_imports(repo_root: Path) -> List[Tuple[str, int, str]]:
    """
    Returns list of (relative_path, line_number, line_text) for forbidden imports.
    """
    src_root = repo_root / "src"
    hits: List[Tuple[str, int, str]] = []

    for file_path in _iter_python_files(src_root):
        rel = file_path.relative_to(repo_root)

        # Only enforce against non-allowlisted files
        if _is_allowed_importer(rel):
            continue

        try:
            text = file_path.read
