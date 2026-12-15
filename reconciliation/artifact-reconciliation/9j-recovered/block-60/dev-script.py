import json
p = "evidence_store/plans/correction_plans/blake3/blake3_ab753515e62b8292c24f4874ea10ecad908ff37795266471815ab006ca8a0d7f.json"
obj = json.loads(open(p, "r", encoding="utf-8").read())
print(obj["plan_id"])
