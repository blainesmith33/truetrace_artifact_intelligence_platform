from __future__ import annotations
from pathlib import Path

p = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/safety/from_correction_plan.py")
s = p.read_text(encoding="utf-8")

old = '    plan_items = correction_plan.get("plan_items")\n    if not isinstance(plan_items, list) or not plan_items:\n        raise ValueError("correction_plan missing/invalid plan_items")\n'
new = '    plan_items = correction_plan.get("plan_items")\n    if not isinstance(plan_items, list):\n        raise ValueError("correction_plan missing/invalid plan_items")\n'
if old not in s:
    raise SystemExit("Expected plan_items validation block not found; refusing to edit blindly.")
p.write_text(s.replace(old, new), encoding="utf-8")
print("UPDATED:", str(p))
