from __future__ import annotations

import inspect
import aletheia_forensis.toolchain.persist as p

print("persist module:", p.__file__)
print("persist_toolchain_manifest repr:", p.persist_toolchain_manifest)
print("signature:", inspect.signature(p.persist_toolchain_manifest))
print("\nsource:\n")
print(inspect.getsource(p.persist_toolchain_manifest))
