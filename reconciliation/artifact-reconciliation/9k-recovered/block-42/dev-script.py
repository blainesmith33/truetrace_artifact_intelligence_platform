from __future__ import annotations

import io, json
from contextlib import redirect_stdout
from pathlib import Path

from aletheia_forensis.runners import dupe_mislabel_snapshot

repo = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")

argv = [
    "--repo-root", str(repo),
    "--policy-snapshot-id", "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1",
    "--evidence-snapshot-id", "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954",
    "--toolchain-manifest-id", "blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe",
]

buf = io.StringIO()
with redirect_stdout(buf):
    rc = dupe_mislabel_snapshot.main(argv)

out = buf.getvalue().strip()
if rc != 0:
    raise SystemExit(f"runner returned non-zero: {rc}")
if not out:
    raise SystemExit("runner produced no output")

plan = json.loads(out)

pid = plan["plan_id"]
dst = repo / "evidence_store/plans/correction_plans/blake3" / ("blake3_" + pid.split(":",1)[1] + ".json")
dst.write_text(json.dumps(plan, indent=2) + "\n", encoding="utf-8")

print("RUNNER_RC:", rc)
print("PLAN_ID:", pid)
print("WROTE_PLAN:", dst)
print("PLAN_ITEMS_LEN:", len(plan.get("plan_items", [])))
