from __future__ import annotations
import os
from pathlib import Path

d = Path(".").resolve()
bad = d / "blake3:colon_test.txt"
good = d / "blake3_colon_test.txt"

def try_create(p: Path) -> None:
    try:
        p.write_bytes(b"x")
        print("create_ok:", p.name)
        p.unlink()
    except Exception as e:
        print("create_err:", p.name, repr(e))

try_create(good)
try_create(bad)

# Also test rename INTO a colon filename
src = d / "rename_src.txt"
src.write_bytes(b"y")
try:
    os.replace(src, bad)
    print("replace_into_colon_ok:", bad.exists())
    if bad.exists():
        bad.unlink()
except Exception as e:
    print("replace_into_colon_err:", repr(e))
    if src.exists():
        src.unlink()
