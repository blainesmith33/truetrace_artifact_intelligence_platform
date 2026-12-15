from __future__ import annotations

import subprocess
import sys
from pathlib import Path


REPO = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
ENV = {
    **dict(**__import__("os").environ),
    "PYTHONPATH": str(REPO / "src"),
}


def _run(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, *args],
        cwd=str(REPO),
        env=ENV,
        text=True,
        capture_output=True,
    )


def test_help_renders() -> None:
    p = _run("-m", "aletheia_forensis", "--help")
    assert p.returncode == 0, (p.stdout, p.stderr)
    assert "run-library" in p.stdout


def test_no_command_returns_usage_error() -> None:
    p = _run("-m", "aletheia_forensis")
    assert p.returncode == 2, (p.stdout, p.stderr)
    # help should be shown
    assert "python -m aletheia_forensis" in p.stdout


def test_unknown_command_is_error() -> None:
    p = _run("-m", "aletheia_forensis", "nope")
    # argparse will treat unknown token as invalid choice and return 2
    assert p.returncode == 2, (p.stdout, p.stderr)
