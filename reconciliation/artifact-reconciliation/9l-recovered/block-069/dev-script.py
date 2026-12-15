import pkgutil, aletheia_forensis
mods = sorted([m.name for m in pkgutil.walk_packages(aletheia_forensis.__path__, aletheia_forensis.__name__ + ".")])
print("\n".join([m for m in mods if "blake3" in m or "canonical" in m or "ids" in m][:200]))
