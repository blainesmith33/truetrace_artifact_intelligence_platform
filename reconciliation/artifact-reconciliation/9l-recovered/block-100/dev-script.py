from __future__ import annotations
from pathlib import Path
from blake3 import blake3

a = Path("PATH_A")
b = Path("PATH_B")

def digest(p: Path) -> str:
    h = blake3()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

da = digest(a)
db = digest(b)

print("A:", a, "size=", a.stat().st_size, "blake3=", da)
print("B:", b, "size=", b.stat().st_size, "blake3=", db)
print("BYTE_IDENTICAL:", da == db)
