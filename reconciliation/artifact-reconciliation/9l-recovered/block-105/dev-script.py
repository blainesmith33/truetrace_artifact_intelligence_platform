from pathlib import Path
from blake3 import blake3

a = Path("/run/media/deck/20 TB/diagnosis_test/10,000 BC (2008)/10,000 BC (2008).mp4")
b = Path("/run/media/deck/20 TB/diagnosis_test/10,000 BC_2008_PG-13/10,000 BC_2008_PG-13.mp4")

def digest(p: Path) -> str:
    h = blake3()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

da = digest(a)
db = digest(b)

print("A:", a.stat().st_size, da)
print("B:", b.stat().st_size, db)
print("BYTE_IDENTICAL:", da == db)
