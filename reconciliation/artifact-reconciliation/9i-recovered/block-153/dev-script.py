import json
from pathlib import Path
from aletheia_forensis.runners.correction_plan_snapshot import persist_correction_plan_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
evidence_store_root = repo_root / "evidence_store"

plan_path = Path("/tmp/correction_plan.json")
assert plan_path.exists(), "missing /tmp/correction_plan.json"

plan = json.loads(plan_path.read_text())

out = persist_correction_plan_snapshot(
    evidence_store_root=evidence_store_root,
    correction_plan=plan,
)

print("CORRECTION_PLAN_SNAPSHOT_PATH:", out)
