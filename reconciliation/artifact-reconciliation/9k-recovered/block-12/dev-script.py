from importlib import resources

p = resources.files("aletheia_forensis.dupe_mislabel.schemas").joinpath("correction_plan.schema.json")
print(str(p))
print(p.read_text(encoding="utf-8"))
