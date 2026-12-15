# Conversation 9k — AI Operator / Library Doctor

Source: `TrueTrace/9k. AI Operator _ Library Doctor_698befcb-1abc-832f-80a5-70fbfa7eda43.md`
Source blob: `47fc6516c1b69c8e13ffe17b3f767a31477f16e6`

Historical evidence; not current implementation authority. Line references are 1-based.

## Complete payload — Assistant, lines 576–581

```bash
ls -lh \
evidence_store/reports/safety_bundle/blake3/blake3_a68c5ee92e17b7dfae8f688163183c4aacdb59b7d351b2670c57221df6c1f1cc.safety_plan.json \
evidence_store/reports/safety_bundle/blake3/blake3_66e3bea3c7864e4448c0a3691cf9e5bc33b9eef288eaec8444498991c0f39b94.dry_run.json \
evidence_store/reports/safety_bundle/blake3/blake3_d0a3ba60a8dc59d14cacf661f35a50d05fe66380aac906298334561648c6f434.approval_request.json
```

## Complete payload — Assistant, lines 599–601

```bash
sed -n '1,200p' evidence_store/reports/safety_bundle/blake3/blake3_66e3bea3c7864e4448c0a3691cf9e5bc33b9eef288eaec8444498991c0f39b94.dry_run.json
```

## Complete payload — Assistant, lines 647–649

```bash
sed -n '1,200p' evidence_store/plans/correction_plans/blake3/blake3_ab753515e62b8292c24f4874ea10ecad908ff37795266471815ab006ca8a0d7f.json
```

## Complete payload — Assistant, lines 698–700

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && rg -n --hidden --no-ignore-vcs "target_file_id|0000000000000000000000000000000000000000000000000000000000000000|blake3:0{64}" src/aletheia_forensis
```

## Complete payload — Assistant, lines 766–768

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && sed -n '1,240p' src/aletheia_forensis/runners/dupe_mislabel_snapshot.py
```

## Complete payload — Assistant, lines 995–997

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && cat src/aletheia_forensis/dupe_mislabel/schemas/correction_plan.schema.json
```

## Complete payload — Assistant, lines 1147–1149

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && rg -n --hidden --no-ignore-vcs "DUMMY_ZERO_FILE_ID|NO_OP_NO_TIER1_DUPLICATES_DETECTED|\"minItems\": 1|plan_items.*minItems|NO_DUPLICATES_DETECTED" src/aletheia_forensis
```

## Complete payload — Assistant, lines 1246–1248

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && cat src/aletheia_forensis/safety/schemas/DryRunReportSchema_1.json
```

## Complete payload — Assistant, lines 1372–1374

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && sed -n '1,220p' src/aletheia_forensis/safety/from_correction_plan.py
```

## Complete payload — Assistant, lines 1603–1605

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && sed -n '1,220p' src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan_invariants.py
```

## Complete payload — Assistant, lines 1672–1674

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && sed -n '1,260p' src/aletheia_forensis/dupe_mislabel/correction_plan.py
```

## Complete payload — Assistant, lines 1852–1854

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && sed -n '1,260p' src/aletheia_forensis/dupe_mislabel/validate.py
```

## Complete payload — Assistant, lines 1962–1970

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && python3 - <<'PY'
from importlib import resources

p = resources.files("aletheia_forensis.dupe_mislabel.schemas").joinpath("correction_plan.schema.json")
print(str(p))
print(p.read_text(encoding="utf-8"))
PY
```

## Complete payload — Assistant, lines 1981–1990

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && python3 - <<'PY'
from importlib import resources

p = resources.files("aletheia_forensis.dupe_mislabel.schemas").joinpath("correction_plan.schema.json")
data = p.read_bytes()
print("PACKAGED_SCHEMA_PATH:", str(p))
print("PACKAGED_SCHEMA_BYTES:", len(data))
PY
```

## Unmatched fragment — User, lines 2009–2032

                        ~~~~~~~^^^^^^^^
  File "/usr/lib/python3.13/functools.py", line 931, in wrapper
    return dispatch(args[0].__class__)(*args, **kw)
           ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^
  File "/usr/lib/python3.13/importlib/resources/_common.py", line 82, in _
    return importlib.import_module(cand)
           ~~~~~~~~~~~~~~~~~~~~~~~^^^^^^
  File "/usr/lib/python3.13/importlib/__init__.py", line 88, in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<frozen importlib._bootstrap>", line 1387, in _gcd_import
  File "<frozen importlib._bootstrap>", line 1360, in _find_and_load
  File "<frozen importlib._bootstrap>", line 1310, in _find_and_load_unlocked
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "<frozen importlib._bootstrap>", line 1387, in _gcd_import
  File "<frozen importlib._bootstrap>", line 1360, in _find_and_load
  File "<frozen importlib._bootstrap>", line 1310, in _find_and_load_unlocked
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "<frozen importlib._bootstrap>", line 1387, in _gcd_import
  File "<frozen importlib._bootstrap>", line 1360, in _find_and_load
  File "<frozen importlib._bootstrap>", line 1324, in _find_and_load_unlocked
ModuleNotFoundError: No module named 'aletheia_forensis'
(1)(deck@steamdeck aletheia-forensis)$


## Complete payload — Assistant, lines 2038–2047

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && PYTHONPATH=src python3 - <<'PY'
from importlib import resources

p = resources.files("aletheia_forensis.dupe_mislabel.schemas").joinpath("correction_plan.schema.json")
data = p.read_bytes()
print("PACKAGED_SCHEMA_PATH:", str(p))
print("PACKAGED_SCHEMA_BYTES:", len(data))
PY
```

## Complete payload — Assistant, lines 2068–2140

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && python3 - <<'PY'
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
PY
```

## Complete payload — Assistant, lines 2216–2414

```bash
cat > /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/dupe_mislabel_snapshot.py <<'PY'
# src/aletheia_forensis/runners/dupe_mislabel_snapshot.py
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Dict, List

from aletheia_forensis.dupe_mislabel.duplicate_object import (
    TIER_1,
    build_duplicate_object,
)
from aletheia_forensis.dupe_mislabel.correction_plan import (
    ACTION_MARK_REDUNDANT,
    PlanItemInput,
    build_correction_plan,
)


def _is_probable_evidence_object(obj: Dict[str, Any]) -> bool:
    # We cannot rely on object_type (your objects have it NULL / absent).
    # So: EvidenceObjects reliably contain an evidence_object_id AND a file_hash (or file_id).
    if not isinstance(obj, dict):
        return False
    if "evidence_object_id" not in obj:
        return False
    if "evidence_snapshot_id" not in obj:
        return False
    if ("file_hash" not in obj) and ("file_id" not in obj):
        return False
    return True


def _file_id_from_evidence_obj(obj: Dict[str, Any]) -> str:
    # Locked convention elsewhere: file_id == file_hash (blake3:...)
    if "file_hash" in obj and isinstance(obj["file_hash"], str):
        return obj["file_hash"]
    if "file_id" in obj and isinstance(obj["file_id"], str):
        return obj["file_id"]
    raise KeyError("EvidenceObject missing file_hash/file_id")


def _load_objects(objects_root: Path) -> List[Dict[str, Any]]:
    """
    Load all JSON objects under the EvidenceObject store root.

    CRITICAL:
    EvidenceObjects are sharded under subdirectories (e.g. bl/), so discovery MUST be recursive.
    Determinism: iterate paths in sorted order.
    """
    out: List[Dict[str, Any]] = []
    if not objects_root.exists():
        return out

    # Deterministic recursive scan (supports sharded directories like bl/).
    paths = sorted(
        (p for p in objects_root.rglob("*.json") if p.is_file()),
        key=lambda p: p.as_posix(),
    )

    for p in paths:
        try:
            out.append(json.loads(p.read_text("utf-8")))
        except Exception:
            # Ignore corrupt/non-json entries
            continue
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="python -m aletheia_forensis.runners.dupe_mislabel_snapshot")
    ap.add_argument("--repo-root", required=True)
    ap.add_argument("--policy-snapshot-id", required=True)
    ap.add_argument("--evidence-snapshot-id", required=True)
    ap.add_argument("--toolchain-manifest-id", required=True)
    args = ap.parse_args(argv)

    repo_root = Path(args.repo_root)
    objects_root = repo_root / "evidence_store" / "objects" / "blake3"

    all_objs = _load_objects(objects_root)

    evidence_objs = [
        o
        for o in all_objs
        if _is_probable_evidence_object(o) and o.get("evidence_snapshot_id") == args.evidence_snapshot_id
    ]

    # Deterministic ordering so that "keep first, mark rest redundant" is stable.
    evidence_objs = sorted(
        evidence_objs,
        key=lambda o: (
            str(o.get("file_hash") or o.get("file_id") or ""),
            str(o.get("evidence_object_id") or ""),
        ),
    )

    # If we still have <2 EvidenceObjects, there's no basis to propose redundancy actions.
    # Emit a schema-valid NO-OP plan with empty plan_items (per CorrectionPlanSchema:1 plan_items.minItems=0).
    if len(evidence_objs) < 2:
        plan = build_correction_plan(
            policy_snapshot_id=args.policy_snapshot_id,
            evidence_snapshot_ids=[args.evidence_snapshot_id],
            toolchain_manifest_id=args.toolchain_manifest_id,
            plan_items=[],
            dry_run_only=True,
            requires_subsystem5_approval=True,
            reversibility_statement="NO_OP_NO_TIER1_DUPLICATES_DETECTED",
        )
        print(json.dumps(plan, indent=2))
        return 0

    # Tier-1 duplicate detection: same authoritative file_id/file_hash.
    by_file_id: Dict[str, List[Dict[str, Any]]] = {}
    for eo in evidence_objs:
        fid = _file_id_from_evidence_obj(eo)
        by_file_id.setdefault(fid, []).append(eo)

    duplicate_objects: List[Dict[str, Any]] = []
    plan_items: List[PlanItemInput] = []

    for fid, group in sorted(by_file_id.items(), key=lambda kv: kv[0]):
        if len(group) < 2:
            continue

        # Deterministic: compare all pairs in the group
        for i in range(len(group)):
            for j in range(i + 1, len(group)):
                a = group[i]
                b = group[j]

                dup = build_duplicate_object(
                    policy_snapshot_id=args.policy_snapshot_id,
                    evidence_snapshot_id=args.evidence_snapshot_id,
                    toolchain_manifest_id=args.toolchain_manifest_id,
                    file_a_id=fid,
                    file_b_id=fid,
                    tier=TIER_1,
                    file_hash_a=fid,
                    file_hash_b=fid,
                    identity_stop_state_a="UNKNOWN",
                    identity_stop_state_b="UNKNOWN",
                    policy_lineage_compatible=True,
                    evidence_ids=[args.evidence_snapshot_id],
                )
                duplicate_objects.append(dup)

        # Deterministic redundant choice: keep first, mark the rest redundant
        keep = group[0]
        _ = keep  # explicitly unused; keep exists to document intent
        for redundant in group[1:]:
            plan_items.append(
                PlanItemInput(
                    action_type=ACTION_MARK_REDUNDANT,
                    target_file_id=_file_id_from_evidence_obj(redundant),
                    duplicate_object_ids=[
                        d.get("duplicate_object_id")
                        for d in duplicate_objects
                        if d.get("file_a_id") == fid
                    ],
                    mislabel_object_ids=[],
                    evidence_ids=[args.evidence_snapshot_id],
                    preconditions=[],
                )
            )

    # If no duplicates were detected, emit a schema-valid NO-OP plan with empty plan_items.
    if not plan_items:
        plan = build_correction_plan(
            policy_snapshot_id=args.policy_snapshot_id,
            evidence_snapshot_ids=[args.evidence_snapshot_id],
            toolchain_manifest_id=args.toolchain_manifest_id,
            plan_items=[],
            dry_run_only=True,
            requires_subsystem5_approval=True,
            reversibility_statement="NO_OP_NO_TIER1_DUPLICATES_DETECTED",
        )
        print(json.dumps(plan, indent=2))
        return 0

    plan = build_correction_plan(
        policy_snapshot_id=args.policy_snapshot_id,
        evidence_snapshot_ids=[args.evidence_snapshot_id],
        toolchain_manifest_id=args.toolchain_manifest_id,
        plan_items=plan_items,
        dry_run_only=True,
        requires_subsystem5_approval=True,
        reversibility_statement="DRY_RUN_ONLY_LOCAL_DUPLICATE_RESOLUTION",
    )
    print(json.dumps(plan, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
PY
```

## Complete payload — Assistant, lines 2488–2681

```bash
cat > /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/dupe_mislabel_snapshot.py <<'PY'
# src/aletheia_forensis/runners/dupe_mislabel_snapshot.py
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Dict, List

from aletheia_forensis.dupe_mislabel.duplicate_object import (
    TIER_1,
    build_duplicate_object,
)
from aletheia_forensis.dupe_mislabel.correction_plan import (
    ACTION_MARK_REDUNDANT,
    PlanItemInput,
    build_correction_plan,
)


def _is_probable_evidence_object(obj: Dict[str, Any]) -> bool:
    # We cannot rely on object_type (your objects have it NULL / absent).
    # So: EvidenceObjects reliably contain an evidence_object_id AND a file_hash (or file_id).
    if not isinstance(obj, dict):
        return False
    if "evidence_object_id" not in obj:
        return False
    if "evidence_snapshot_id" not in obj:
        return False
    if ("file_hash" not in obj) and ("file_id" not in obj):
        return False
    return True


def _file_id_from_evidence_obj(obj: Dict[str, Any]) -> str:
    # Locked convention elsewhere: file_id == file_hash (blake3:...)
    if "file_hash" in obj and isinstance(obj["file_hash"], str):
        return obj["file_hash"]
    if "file_id" in obj and isinstance(obj["file_id"], str):
        return obj["file_id"]
    raise KeyError("EvidenceObject missing file_hash/file_id")


def _load_objects(objects_root: Path) -> List[Dict[str, Any]]:
    """
    Load all JSON objects under the EvidenceObject store root.

    CRITICAL:
    EvidenceObjects are sharded under subdirectories (e.g. bl/), so discovery MUST be recursive.
    Determinism: iterate paths in sorted order.
    """
    out: List[Dict[str, Any]] = []
    if not objects_root.exists():
        return out

    # Deterministic recursive scan (supports sharded directories like bl/).
    paths = sorted(
        (p for p in objects_root.rglob("*.json") if p.is_file()),
        key=lambda p: p.as_posix(),
    )

    for p in paths:
        try:
            out.append(json.loads(p.read_text("utf-8")))
        except Exception:
            # Ignore corrupt/non-json entries
            continue
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="python -m aletheia_forensis.runners.dupe_mislabel_snapshot")
    ap.add_argument("--repo-root", required=True)
    ap.add_argument("--policy-snapshot-id", required=True)
    ap.add_argument("--evidence-snapshot-id", required=True)
    ap.add_argument("--toolchain-manifest-id", required=True)
    args = ap.parse_args(argv)

    repo_root = Path(args.repo_root)
    objects_root = repo_root / "evidence_store" / "objects" / "blake3"

    all_objs = _load_objects(objects_root)

    evidence_objs = [
        o
        for o in all_objs
        if _is_probable_evidence_object(o) and o.get("evidence_snapshot_id") == args.evidence_snapshot_id
    ]

    # Deterministic ordering so that "keep first, mark rest redundant" is stable.
    evidence_objs = sorted(
        evidence_objs,
        key=lambda o: (
            str(o.get("file_hash") or o.get("file_id") or ""),
            str(o.get("evidence_object_id") or ""),
        ),
    )

    # If we still have <2 EvidenceObjects, there's no basis to propose redundancy actions.
    # Emit a schema-valid NO-OP plan with empty plan_items (per CorrectionPlanSchema:1 plan_items.minItems=0).
    if len(evidence_objs) < 2:
        plan = build_correction_plan(
            policy_snapshot_id=args.policy_snapshot_id,
            evidence_snapshot_ids=[args.evidence_snapshot_id],
            toolchain_manifest_id=args.toolchain_manifest_id,
            plan_items=[],
            dry_run_only=True,
            requires_subsystem5_approval=True,
            reversibility_statement="NO_OP_NO_TIER1_DUPLICATES_DETECTED",
        )
        print(json.dumps(plan, indent=2))
        return 0

    # Tier-1 duplicate detection: same authoritative file_id/file_hash.
    by_file_id: Dict[str, List[Dict[str, Any]]] = {}
    for eo in evidence_objs:
        fid = _file_id_from_evidence_obj(eo)
        by_file_id.setdefault(fid, []).append(eo)

    duplicate_objects: List[Dict[str, Any]] = []
    plan_items: List[PlanItemInput] = []

    for fid, group in sorted(by_file_id.items(), key=lambda kv: kv[0]):
        if len(group) < 2:
            continue

        # Deterministic: compare all pairs in the group
        for i in range(len(group)):
            for j in range(i + 1, len(group)):
                dup = build_duplicate_object(
                    policy_snapshot_id=args.policy_snapshot_id,
                    evidence_snapshot_id=args.evidence_snapshot_id,
                    toolchain_manifest_id=args.toolchain_manifest_id,
                    file_a_id=fid,
                    file_b_id=fid,
                    tier=TIER_1,
                    file_hash_a=fid,
                    file_hash_b=fid,
                    identity_stop_state_a="UNKNOWN",
                    identity_stop_state_b="UNKNOWN",
                    policy_lineage_compatible=True,
                    evidence_ids=[args.evidence_snapshot_id],
                )
                duplicate_objects.append(dup)

        # Deterministic redundant choice: keep first, mark the rest redundant
        for redundant in group[1:]:
            plan_items.append(
                PlanItemInput(
                    action_type=ACTION_MARK_REDUNDANT,
                    target_file_id=_file_id_from_evidence_obj(redundant),
                    duplicate_object_ids=[
                        d.get("duplicate_object_id")
                        for d in duplicate_objects
                        if d.get("file_a_id") == fid
                    ],
                    mislabel_object_ids=[],
                    evidence_ids=[args.evidence_snapshot_id],
                    preconditions=[],
                )
            )

    # If no duplicates were detected, emit a schema-valid NO-OP plan with empty plan_items.
    if not plan_items:
        plan = build_correction_plan(
            policy_snapshot_id=args.policy_snapshot_id,
            evidence_snapshot_ids=[args.evidence_snapshot_id],
            toolchain_manifest_id=args.toolchain_manifest_id,
            plan_items=[],
            dry_run_only=True,
            requires_subsystem5_approval=True,
            reversibility_statement="NO_OP_NO_TIER1_DUPLICATES_DETECTED",
        )
        print(json.dumps(plan, indent=2))
        return 0

    plan = build_correction_plan(
        policy_snapshot_id=args.policy_snapshot_id,
        evidence_snapshot_ids=[args.evidence_snapshot_id],
        toolchain_manifest_id=args.toolchain_manifest_id,
        plan_items=plan_items,
        dry_run_only=True,
        requires_subsystem5_approval=True,
        reversibility_statement="DRY_RUN_ONLY_LOCAL_DUPLICATE_RESOLUTION",
    )
    print(json.dumps(plan, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
PY
```

## Complete payload — Assistant, lines 2692–2694

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Complete payload — Assistant, lines 2708–2715

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root "/home/deck/ai-computer-diagnostician/aletheia-forensis" \
  --policy-snapshot-id "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1" \
  --evidence-snapshot-id "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954" \
  --toolchain-manifest-id "blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe" | sed -n '1,120p'
```

## Complete payload — Assistant, lines 2748–2773

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && PYTHONPATH=src ./.venv/bin/python - <<'PY'
import json
from aletheia_forensis.safety.from_correction_plan import build_dry_run_report

plan = {
  "schema_version": "CorrectionPlanSchema:1",
  "policy_snapshot_id": "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1",
  "evidence_snapshot_ids": [
    "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954"
  ],
  "toolchain_manifest_id": "blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe",
  "created_timestamp_utc": "2026-02-11T03:06:54Z",
  "dry_run_only": True,
  "requires_subsystem5_approval": True,
  "reversibility_statement": "NO_OP_NO_TIER1_DUPLICATES_DETECTED",
  "plan_items": [],
  "stop_state": "RESOLVED",
  "plan_hash": "blake3:e7e4d926d4fa64245d66d85666be1dc06fe35556e4efcbb6297b630f3d2093c6",
  "plan_id": "blake3:e7e4d926d4fa64245d66d85666be1dc06fe35556e4efcbb6297b630f3d2093c6"
}

dry = build_dry_run_report(correction_plan=plan)
print(json.dumps(dry, indent=2))
PY | sed -n '1,200p'
```

## Complete payload — Assistant, lines 2808–2833

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && PYTHONPATH=src ./.venv/bin/python - <<'PY' | sed -n '1,200p'
import json
from aletheia_forensis.safety.from_correction_plan import build_dry_run_report

plan = {
  "schema_version": "CorrectionPlanSchema:1",
  "policy_snapshot_id": "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1",
  "evidence_snapshot_ids": [
    "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954"
  ],
  "toolchain_manifest_id": "blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe",
  "created_timestamp_utc": "2026-02-11T03:06:54Z",
  "dry_run_only": True,
  "requires_subsystem5_approval": True,
  "reversibility_statement": "NO_OP_NO_TIER1_DUPLICATES_DETECTED",
  "plan_items": [],
  "stop_state": "RESOLVED",
  "plan_hash": "blake3:e7e4d926d4fa64245d66d85666be1dc06fe35556e4efcbb6297b630f3d2093c6",
  "plan_id": "blake3:e7e4d926d4fa64245d66d85666be1dc06fe35556e4efcbb6297b630f3d2093c6"
}

dry = build_dry_run_report(correction_plan=plan)
print(json.dumps(dry, indent=2))
PY
```

## Complete payload — Assistant, lines 2873–2888

```bash
python3 - <<'PY'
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
PY
```

## Complete payload — Assistant, lines 2913–2915

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Complete payload — Assistant, lines 2929–2954

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && PYTHONPATH=src ./.venv/bin/python - <<'PY' | sed -n '1,200p'
import json
from aletheia_forensis.safety.from_correction_plan import build_dry_run_report

plan = {
  "schema_version": "CorrectionPlanSchema:1",
  "policy_snapshot_id": "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1",
  "evidence_snapshot_ids": [
    "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954"
  ],
  "toolchain_manifest_id": "blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe",
  "created_timestamp_utc": "2026-02-11T03:06:54Z",
  "dry_run_only": True,
  "requires_subsystem5_approval": True,
  "reversibility_statement": "NO_OP_NO_TIER1_DUPLICATES_DETECTED",
  "plan_items": [],
  "stop_state": "RESOLVED",
  "plan_hash": "blake3:e7e4d926d4fa64245d66d85666be1dc06fe35556e4efcbb6297b630f3d2093c6",
  "plan_id": "blake3:e7e4d926d4fa64245d66d85666be1dc06fe35556e4efcbb6297b630f3d2093c6"
}

dry = build_dry_run_report(correction_plan=plan)
print(json.dumps(dry, indent=2))
PY
```

## Complete payload — Assistant, lines 3023–3029

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.run_library \
  --media-root "/run/media/deck/20 TB/diagnosis_test" \
  --policy-snapshot-id "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1" \
  --toolchain-manifest-id "toolchain_dev_diagnosis_test_v1"
```

## Complete payload — Assistant, lines 3045–3051

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
ls -lt logs/sessions | head -n 10 && \
echo "---- newest correction plans ----" && ls -lt evidence_store/plans/correction_plans/blake3 | head -n 10 && \
echo "---- newest correction dry runs ----" && ls -lt evidence_store/reports/correction_dry_run/blake3 | head -n 10 && \
echo "---- newest safety bundles ----" && ls -lt evidence_store/reports/safety_bundle/blake3 | head -n 10
```

## Complete payload — Assistant, lines 3083–3097

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
ts="$(date -u +%Y%m%dT%H%M%SZ)" && \
set -x && \
PYTHONUNBUFFERED=1 PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.run_library \
  --media-root "/run/media/deck/20 TB/diagnosis_test" \
  --policy-snapshot-id "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1" \
  --toolchain-manifest-id "toolchain_dev_diagnosis_test_v1" \
  > "logs/sessions/run_library_${ts}.out.log" \
  2> "logs/sessions/run_library_${ts}.err.log" ; \
echo "EXIT=$?" && \
echo "STDERR_LOG=logs/sessions/run_library_${ts}.err.log" && \
echo "STDOUT_LOG=logs/sessions/run_library_${ts}.out.log" && \
ls -lh "logs/sessions/run_library_${ts}.out.log" "logs/sessions/run_library_${ts}.err.log"
```

## Complete payload — Assistant, lines 3143–3145

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && sed -n '1,240p' src/aletheia_forensis/run_library.py
```

## Complete payload — Assistant, lines 3230–3232

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && tail -n 80 src/aletheia_forensis/run_library.py
```

## Complete payload — Assistant, lines 3317–3319

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && rg -n --hidden --no-ignore-vcs --fixed-strings "--media-root" src/aletheia_forensis
```

## Complete payload — Assistant, lines 3345–3347

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && rg -n --hidden --no-ignore-vcs --fixed-strings -- "--media-root" src/aletheia_forensis
```

## Complete payload — Assistant, lines 3358–3360

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && rg -n --hidden --no-ignore-vcs "argparse.ArgumentParser" src/aletheia_forensis
```

## Complete payload — Assistant, lines 3391–3393

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && sed -n '480,620p' src/aletheia_forensis/dev_diagnosis_test.py
```

## Complete payload — Assistant, lines 3545–3548

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.dev_diagnosis_test "/run/media/deck/20 TB/diagnosis_test"
```

## Complete payload — Assistant, lines 3578–3598

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root "/home/deck/ai-computer-diagnostician/aletheia-forensis" \
  --policy-snapshot-id "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1" \
  --evidence-snapshot-id "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954" \
  --toolchain-manifest-id "blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe" \
| tee "/tmp/dupe_mislabel_plan.json" >/dev/null && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from pathlib import Path
import json

repo = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
out = json.loads(Path("/tmp/dupe_mislabel_plan.json").read_text(encoding="utf-8"))
pid = out["plan_id"]
dst = repo / "evidence_store/plans/correction_plans/blake3" / ("blake3_" + pid.split(":",1)[1] + ".json")
dst.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
print("WROTE_PLAN:", str(dst))
PY && \
ls -lt evidence_store/plans/correction_plans/blake3 | head -n 5
```

## Complete payload — Assistant, lines 3628–3666

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import io
import json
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
PY
```

## Complete payload — Assistant, lines 3717–3758

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path

from aletheia_forensis.safety.from_correction_plan import build_safety_bundle_from_correction_plan

repo = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")

plan_path = repo / "evidence_store/plans/correction_plans/blake3/blake3_e7e4d926d4fa64245d66d85666be1dc06fe35556e4efcbb6297b630f3d2093c6.json"
plan = json.loads(plan_path.read_text(encoding="utf-8"))

bundle = build_safety_bundle_from_correction_plan(
    correction_plan=plan,
    evidence_snapshot_id="blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954",
    policy_snapshot_id="blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1",
    toolchain_manifest_id="blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe",
)

out_dir = repo / "evidence_store/reports/safety_bundle/blake3"
out_dir.mkdir(parents=True, exist_ok=True)

dry_id = bundle.dry_run_report["artifact_id"].split(":",1)[1]
plan_id = bundle.safety_plan["plan_id"].split(":",1)[1]
apr_id = bundle.approval_request["artifact_id"].split(":",1)[1]

dry_path = out_dir / f"blake3_{dry_id}.dry_run.json"
plan_path2 = out_dir / f"blake3_{plan_id}.safety_plan.json"
apr_path = out_dir / f"blake3_{apr_id}.approval_request.json"

dry_path.write_text(json.dumps(bundle.dry_run_report, indent=2) + "\n", encoding="utf-8")
plan_path2.write_text(json.dumps(bundle.safety_plan, indent=2) + "\n", encoding="utf-8")
apr_path.write_text(json.dumps(bundle.approval_request, indent=2) + "\n", encoding="utf-8")

print("WROTE_DRY_RUN:", dry_path)
print("WROTE_SAFETY_PLAN:", plan_path2)
print("WROTE_APPROVAL_REQUEST:", apr_path)
PY && \
ls -lt evidence_store/reports/safety_bundle/blake3 | head -n 10
```

## Complete payload — Assistant, lines 3808–3848

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path

from aletheia_forensis.safety.from_correction_plan import build_safety_bundle_from_correction_plan

repo = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")

plan_path = repo / "evidence_store/plans/correction_plans/blake3/blake3_e7e4d926d4fa64245d66d85666be1dc06fe35556e4efcbb6297b630f3d2093c6.json"
plan = json.loads(plan_path.read_text(encoding="utf-8"))

bundle = build_safety_bundle_from_correction_plan(
    correction_plan=plan,
    evidence_snapshot_id="blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954",
    policy_snapshot_id="blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1",
    toolchain_manifest_id="blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe",
)

out_dir = repo / "evidence_store/reports/safety_bundle/blake3"
out_dir.mkdir(parents=True, exist_ok=True)

dry_id = bundle.dry_run_report["artifact_id"].split(":", 1)[1]
sp_id  = bundle.safety_plan["plan_id"].split(":", 1)[1]
apr_id = bundle.approval_request["artifact_id"].split(":", 1)[1]

dry_path = out_dir / f"blake3_{dry_id}.dry_run.json"
sp_path  = out_dir / f"blake3_{sp_id}.safety_plan.json"
apr_path = out_dir / f"blake3_{apr_id}.approval_request.json"

dry_path.write_text(json.dumps(bundle.dry_run_report, indent=2) + "\n", encoding="utf-8")
sp_path.write_text(json.dumps(bundle.safety_plan, indent=2) + "\n", encoding="utf-8")
apr_path.write_text(json.dumps(bundle.approval_request, indent=2) + "\n", encoding="utf-8")

print("WROTE_DRY_RUN:", dry_path)
print("WROTE_SAFETY_PLAN:", sp_path)
print("WROTE_APPROVAL_REQUEST:", apr_path)
PY
```

## Complete payload — Assistant, lines 3900–3903

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,220p' evidence_store/reports/safety_bundle/blake3/blake3_a9f0456ba99883b2163d5d646417a2dbf0d93271441507323e088f2d0dc1999e.dry_run.json
```

## Complete payload — Assistant, lines 3949–3953

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
rg -n --hidden --no-ignore-vcs --fixed-strings -- "blake3:0000000000000000000000000000000000000000000000000000000000000000" \
  src/aletheia_forensis evidence_store || true
```

## Complete payload — Assistant, lines 4110–4124

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
set -euo pipefail && \
for f in \
  evidence_store/plans/correction_plans/blake3/*.json \
  evidence_store/reports/correction_dry_run/blake3/*.json \
  evidence_store/reports/safety_bundle/blake3/*.json \
; do
  [ -f "$f" ] || continue
  if rg -q --fixed-strings -- "blake3:0000000000000000000000000000000000000000000000000000000000000000" "$f"; then
    echo "DELETE_STALE_ARTIFACT: $f"
    rm -f -- "$f"
  fi
done
```

## Complete payload — Assistant, lines 4154–4195

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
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
PY
```

## Complete payload — Assistant, lines 4198–4242

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path

from aletheia_forensis.safety.from_correction_plan import build_safety_bundle_from_correction_plan

repo = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
plans_dir = repo / "evidence_store/plans/correction_plans/blake3"

# newest plan by mtime
plan_path = sorted(plans_dir.glob("blake3_*.json"), key=lambda p: p.stat().st_mtime, reverse=True)[0]
plan = json.loads(plan_path.read_text(encoding="utf-8"))

bundle = build_safety_bundle_from_correction_plan(
    correction_plan=plan,
    evidence_snapshot_id="blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954",
    policy_snapshot_id="blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1",
    toolchain_manifest_id="blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe",
)

out_dir = repo / "evidence_store/reports/safety_bundle/blake3"
out_dir.mkdir(parents=True, exist_ok=True)

dry_id = bundle.dry_run_report["artifact_id"].split(":", 1)[1]
sp_id  = bundle.safety_plan["plan_id"].split(":", 1)[1]
apr_id = bundle.approval_request["artifact_id"].split(":", 1)[1]

dry_path = out_dir / f"blake3_{dry_id}.dry_run.json"
sp_path  = out_dir / f"blake3_{sp_id}.safety_plan.json"
apr_path = out_dir / f"blake3_{apr_id}.approval_request.json"

dry_path.write_text(json.dumps(bundle.dry_run_report, indent=2) + "\n", encoding="utf-8")
sp_path.write_text(json.dumps(bundle.safety_plan, indent=2) + "\n", encoding="utf-8")
apr_path.write_text(json.dumps(bundle.approval_request, indent=2) + "\n", encoding="utf-8")

print("INPUT_PLAN_PATH:", plan_path)
print("WROTE_DRY_RUN:", dry_path)
print("WROTE_SAFETY_PLAN:", sp_path)
print("WROTE_APPROVAL_REQUEST:", apr_path)
PY
```

## Complete payload — Assistant, lines 4245–4252

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
rg -n --hidden --no-ignore-vcs --fixed-strings -- \
"blake3:0000000000000000000000000000000000000000000000000000000000000000" \
evidence_store/plans/correction_plans/blake3 \
evidence_store/reports/correction_dry_run/blake3 \
evidence_store/reports/safety_bundle/blake3 || true
```

## Complete payload — Assistant, lines 4373–4377

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
ls -la src/aletheia_forensis/__main__.py && \
sed -n '1,240p' src/aletheia_forensis/__main__.py
```

## Complete payload — Assistant, lines 4388–4390

```bash
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis ...
```

## Complete payload — Assistant, lines 4394–4396

```bash
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.run_library ...
```

## Complete payload — Assistant, lines 4426–4441

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from pathlib import Path
import aletheia_forensis

pkg_dir = Path(aletheia_forensis.__file__).resolve().parent
main_py = pkg_dir / "__main__.py"
print("PACKAGE_DIR:", pkg_dir)
print("__main__.py exists:", main_py.exists())
if main_py.exists():
    txt = main_py.read_text(encoding="utf-8")
    print("__main__.py first 40 lines:")
    print("\n".join(txt.splitlines()[:40]))
PY
```

## Complete payload — Assistant, lines 4478–4613

```bash
cat > /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/run_library.py <<'PY'
"""
Aletheia Forensis — Authoritative Runtime Entry Point

This module is the ONLY supported execution entry point for the system.

Rules enforced:
- No runner may return results directly
- All execution paths MUST terminate through Subsystem 6
- Exactly one TerminalOutput is always produced
- Bypass attempts HARD FAIL

NOTE (CLI behavior):
This file primarily defines the *library* entry point `run_library(...)`.
If invoked as a module (python -m aletheia_forensis.run_library), we provide
a *minimal* CLI shim that FAILS FAST with an explicit message unless/ until
a full "claim evaluation pipeline" is wired in.

This prevents silent exit-0 no-op runs that appear to "do nothing" and avoids
terminal spam/crashes from accidental misuse.
"""

from __future__ import annotations

import argparse
import sys
from typing import Iterable, Sequence

from aletheia_forensis.termination.orchestrator import (
    orchestrate_termination,
    TerminationResult,
    TerminationOrchestrationError,
)
from aletheia_forensis.termination.claims import Claim


class RuntimeExecutionError(RuntimeError):
    """
    Raised when runtime execution violates termination governance.
    """
    pass


def run_library(
    *,
    evaluated_claims: Sequence[Claim],
    all_claim_ids: Iterable[str],
) -> TerminationResult:
    """
    Execute the Aletheia Forensis runtime and FORCE termination.

    This function is intentionally narrow:
    - It accepts evaluated claims only
    - It always returns a TerminationResult
    - It is not permitted to return intermediate data

    Any attempt to bypass termination is illegal.
    """
    # Defensive: claims must already be evaluated
    for claim in evaluated_claims:
        if not isinstance(claim, Claim):
            raise RuntimeExecutionError("run_library received non-Claim object")

    try:
        return orchestrate_termination(
            evaluated_claims=evaluated_claims,
            all_claim_ids=all_claim_ids,
        )
    except TerminationOrchestrationError as e:
        raise RuntimeExecutionError(f"Termination orchestration failed: {e}") from e


def _build_arg_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(
        prog="python -m aletheia_forensis.run_library",
        add_help=True,
        description=(
            "Aletheia Forensis runtime entry point.\n\n"
            "This module is a LIBRARY entry point. It requires evaluated Claim objects.\n"
            "A full CLI pipeline (media_root -> EvidenceSnapshot -> evaluated claims -> Termination)\n"
            "is not wired in this repo state.\n\n"
            "This shim exists to prevent silent no-op exit-0 runs."
        ),
    )
    ap.add_argument(
        "--media-root",
        type=str,
        default=None,
        help="(reserved) Media root for a future integrated pipeline. Not implemented.",
    )
    ap.add_argument(
        "--policy-snapshot-id",
        type=str,
        default=None,
        help="(reserved) Policy snapshot id for a future integrated pipeline. Not implemented.",
    )
    ap.add_argument(
        "--toolchain-manifest-id",
        type=str,
        default=None,
        help="(reserved) Toolchain manifest id for a future integrated pipeline. Not implemented.",
    )
    ap.add_argument(
        "--repo-root",
        type=str,
        default=None,
        help="(reserved) Repo root for a future integrated pipeline. Not implemented.",
    )
    return ap


def main(argv: list[str] | None = None) -> int:
    # Parse args only to provide a clean UX; we do not execute a pipeline here.
    _ = _build_arg_parser().parse_args(argv)

    msg = (
        "ERROR: aletheia_forensis.run_library is not a runnable CLI pipeline in this repo state.\n"
        "\n"
        "What you can run right now (these DO have CLIs):\n"
        "  - python -m aletheia_forensis.dev_diagnosis_test <media_root>\n"
        "  - python -m aletheia_forensis.runners.quality_snapshot ...\n"
        "  - python -m aletheia_forensis.runners.dupe_mislabel_snapshot ...\n"
        "  - python -m aletheia_forensis.runners.correction_dry_run ...\n"
        "\n"
        "To make run_library executable, we need to add a package-level CLI (__main__.py)\n"
        "or a dedicated runner that performs: snapshot load -> claim evaluation -> run_library(...).\n"
    )
    sys.stderr.write(msg)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
PY
```

## Complete payload — Assistant, lines 4620–4623

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.run_library --help | sed -n '1,160p'
```

## Complete payload — Assistant, lines 5825–5831

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
set -euo pipefail && \
echo "RUN_LIBRARY_PATH: src/aletheia_forensis/run_library.py" && \
rg -n --fixed-strings -- "not a runnable CLI pipeline" src/aletheia_forensis/run_library.py || true && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.run_library --help | sed -n '1,200p'
```

## Complete payload — Assistant, lines 5845–5849

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
set -euo pipefail && \
sed -n '1,260p' src/aletheia_forensis/run_library.py
```

## Complete payload — Assistant, lines 5859–5861

```bash
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.run_library ...
```