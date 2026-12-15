import json
from pathlib import Path

plan_path = Path("evidence_store/plans/correction_plans/blake3/blake3_40fd61884e56aeeb912314aabc1c77e94493b37c012a2ec61d59c8166fd70c87.json")
dry_path  = Path("evidence_store/reports/correction_dry_run/blake3/blake3_1392044912ef04d96bc526d64cec70203192cf692755fc714bdbb804a098dabd.json")

plan = json.loads(plan_path.read_text(encoding="utf-8"))
dry  = json.loads(dry_path.read_text(encoding="utf-8"))

print("PLAN")
print("  plan_id:", plan.get("plan_id"))
pis = plan.get("plan_items") or []
print("  plan_items_len:", len(pis))
for i, it in enumerate(pis[:25], 1):
    print(f"  item{i}: action_type={it.get('action_type')} target_file_id={it.get('target_file_id')}"
          f" dup_ids={len(it.get('duplicate_object_ids') or [])} mislabel_ids={len(it.get('mislabel_object_ids') or [])}")

print("\nDRY RUN")
print("  artifact_id:", dry.get("artifact_id"))
print("  stop_state:", dry.get("stop_state"))
print("  approval_request_allowed:", dry.get("approval_request_allowed"))
wh = dry.get("would_happen") or []
print("  would_happen_len:", len(wh))
for i, a in enumerate(wh[:25], 1):
    print(f"  act{i}: action={a.get('action')} reversible={a.get('reversible')} targets={len(a.get('target_ids') or [])}"
          f" notes={a.get('notes')}")
