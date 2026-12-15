import json
from pathlib import Path

plan_path = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/plans/correction_plans/blake3/blake3_1eb7a3dee12c9e35de08f5d92d48c89a25c7a11c99fec44ba83e763ddee5c0f0.json")
dry_path  = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/correction_dry_run/blake3/blake3_2fd7ea0cb84a209ba369e73cb22eaf166a019bc1b94105f2f7f0e4af14a9b827.json")

plan = json.loads(plan_path.read_text(encoding="utf-8"))
dry  = json.loads(dry_path.read_text(encoding="utf-8"))

print("PLAN:")
print("  plan_id:", plan.get("plan_id"))
pis = plan.get("plan_items") or []
print("  plan_items_len:", len(pis))
if pis:
    # show first few items deterministically
    for i, it in enumerate(pis[:10], 1):
        print(f"  item{i}: action_type={it.get('action_type')} target_file_id={it.get('target_file_id')} dup_ids={len(it.get('duplicate_object_ids') or [])}")

print("\nDRY RUN:")
print("  artifact_id:", dry.get("artifact_id"))
print("  stop_state:", dry.get("stop_state"))
print("  approval_request_allowed:", dry.get("approval_request_allowed"))
wh = dry.get("would_happen") or []
print("  would_happen_len:", len(wh))
for i, a in enumerate(wh[:10], 1):
    print(f"  act{i}: action={a.get('action')} notes={a.get('notes')} reversible={a.get('reversible')} targets={len(a.get('target_ids') or [])}")
