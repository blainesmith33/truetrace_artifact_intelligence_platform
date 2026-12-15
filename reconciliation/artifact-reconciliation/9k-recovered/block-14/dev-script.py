from importlib import resources

p = resources.files("aletheia_forensis.dupe_mislabel.schemas").joinpath("correction_plan.schema.json")
data = p.read_bytes()
print("PACKAGED_SCHEMA_PATH:", str(p))
print("PACKAGED_SCHEMA_BYTES:", len(data))
