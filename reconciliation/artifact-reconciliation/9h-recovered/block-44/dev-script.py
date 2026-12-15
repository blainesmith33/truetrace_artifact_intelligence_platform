from __future__ import annotations
import os, tempfile
from pathlib import Path

d = Path(".").resolve()
print("dir:", d)

fd, name = tempfile.mkstemp(dir=d, prefix="tmp_probe_", suffix=".bin")
os.write(fd, b"abc")
os.fsync(fd)
os.close(fd)

p = Path(name)
print("tmp_exists_after_close:", p.exists(), "path:", p)

target = d / "tmp_probe_target.bin"
try:
    os.replace(p, target)
    print("replace_ok:", target.exists())
except Exception as e:
    print("replace_error:", repr(e))
    print("tmp_exists_at_replace_time:", p.exists())
