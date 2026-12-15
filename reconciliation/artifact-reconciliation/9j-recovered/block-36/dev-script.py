import aletheia_forensis.runners.correction_dry_run as m
names = sorted([n for n in dir(m) if "dry" in n.lower() or "plan" in n.lower() or "safety" in n.lower()])
print("\n".join(names))
