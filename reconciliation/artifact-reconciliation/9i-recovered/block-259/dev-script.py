import inspect
from aletheia_forensis.dupe_mislabel import duplicate_object
print("build_duplicate_object signature:")
print(inspect.signature(duplicate_object.build_duplicate_object))
print("\n---\nDocstring (first ~40 lines):")
doc = (duplicate_object.build_duplicate_object.__doc__ or "").strip().splitlines()
for line in doc[:40]:
    print(line)
