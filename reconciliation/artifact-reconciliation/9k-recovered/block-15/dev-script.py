from __future__ import annotations
from pathlib import Path
import json
import re

repo = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")

schema_path = repo / "src/aletheia_forensis/dupe_mislabel/schemas/correction_plan.schema.json"
runner_path = repo / "src/aletheia_forensis/runners/dupe_mislabel_snapshot.py"

# --- 1) Update schema: plan_items minItems 1 -> 0 (allow empty no-op plans) ---
schema = json.loads(schema_path.read_text(encoding="utf-8"))
plan_items = schema["properties"]["plan_items"]
if plan_items.get("minItems", None) != 1:
    raise SystemExit(f"Unexpected schema plan_items.minItems={plan_items.get('minItems')}; expected 1")
plan_items["minItems"] = 0
schema_path.write_text(json.dumps(schema, indent=2, sort_keys=False) + "\n", encoding="utf-8")
print("UPDATED:", schema_path, "plan_items.minItems=0")

# --- 2) Update runner: remove dummy zero-id constant + _build_noop_plan,
#       and emit an empty plan when evidence is insufficient or no duplicates found. ---
s = runner_path.read_text(encoding="utf-8")

# Remove DUMMY_ZERO_FILE_ID constant line
s2 = re.sub(r'^DUMMY_ZERO_FILE_ID\s*=\s*"blake3:"\s*\+\s*\("0"\s*\*\s*64\)\s*\n\n', "", s, flags=re.M)

# Remove _build_noop_plan function block entirely
s2 = re.sub(
    r'\n\ndef _build_noop_plan\([\s\S]*?\n\)\n\n',
    "\n\n",
    s2,
    flags=re.M,
)

# Replace the two call sites that used _build_noop_plan(...) with build_correction_plan(..., plan_items=[], ...)
def replace_noop_block(text: str) -> str:
    # There are two identical patterns: plan = _build_noop_plan(...); print(json.dumps(plan...)); return 0
    pattern = re.compile(
        r'plan\s*=\s*_build_noop_plan\(\s*[\s\S]*?\)\s*\n\s*print\(json\.dumps\(plan,\s*indent=2\)\)\s*\n\s*return\s+0',
        re.M
    )
    repl = (
        'plan = build_correction_plan(\n'
        '            policy_snapshot_id=args.policy_snapshot_id,\n'
        '            evidence_snapshot_ids=[args.evidence_snapshot_id],\n'
        '            toolchain_manifest_id=args.toolchain_manifest_id,\n'
        '            plan_items=[],\n'
        '            dry_run_only=True,\n'
        '            requires_subsystem5_approval=True,\n'
        '            reversibility_statement="NO_OP_NO_TIER1_DUPLICATES_DETECTED",\n'
        '        )\n'
        '        print(json.dumps(plan, indent=2))\n'
        '        return 0'
    )
    out, n = pattern.subn(repl, text)
    if n != 2:
        raise SystemExit(f"Expected to replace 2 noop blocks; replaced {n}")
    return out

s2 = replace_noop_block(s2)

# Sanity: ensure no remaining references
if "DUMMY_ZERO_FILE_ID" in s2 or "_build_noop_plan" in s2:
    raise SystemExit("Failed to remove dummy noop plan machinery completely")

runner_path.write_text(s2, encoding="utf-8")
print("UPDATED:", runner_path, "removed dummy zero-id noop plan; emits empty plan_items")

print("DONE")
