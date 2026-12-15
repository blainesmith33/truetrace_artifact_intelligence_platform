from __future__ import annotations

from pathlib import Path
from blake3 import blake3

p = Path("src/aletheia_forensis/tests/test_quality_persist.py")
h = blake3(p.read_bytes()).hexdigest()
print(f"blake3:{h}  {p}")
