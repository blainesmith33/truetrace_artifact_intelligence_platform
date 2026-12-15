from pathlib import Path
p = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/validate.py")
s = p.read_text("utf-8")
print("HAS_V2 =", ("CorrectionPlanSchema:2" in s))
