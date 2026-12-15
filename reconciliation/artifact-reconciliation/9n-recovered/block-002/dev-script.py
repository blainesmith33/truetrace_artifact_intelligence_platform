from __future__ import annotations
import subprocess, sys

def run(cmd: list[str]) -> int:
    p = subprocess.run(cmd, text=True)
    return p.returncode

# Prefer ripgrep if present; fall back to grep.
if run(["bash","-lc","command -v rg >/dev/null 2>&1"]) == 0:
    sys.exit(run(["rg","-n","--hidden","--no-ignore","quarantine|REDUNDANT|MARK_REDUNDANT|PROPOSE_MOVE", "src/aletheia_forensis"]))
sys.exit(run(["bash","-lc","grep -RIn --exclude-dir='__pycache__' -E 'quarantine|REDUNDANT|MARK_REDUNDANT|PROPOSE_MOVE' src/aletheia_forensis"]))
