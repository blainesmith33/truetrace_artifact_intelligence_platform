from __future__ import annotations
import inspect
import aletheia_forensis.quality.persist as p
print("persist_module_file:", inspect.getsourcefile(p))
print("persist_module_first_40_lines:")
src = inspect.getsource(p).splitlines()
for i, line in enumerate(src[:40], 1):
    print(f"{i:02d} {line}")
