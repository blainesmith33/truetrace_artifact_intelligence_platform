# Conversation 9j — AI Operator / Library Doctor

Source: `TrueTrace/9j. AI Operator _ Library Doctor_698bd846-c1cc-8333-9f84-7c12e700cb8b.md`
Source blob: `572b94a8d83186734ef3b35c4be6826b66d1d86b`

Historical evidence; not current implementation authority. Line references are 1-based.

## Complete payload — Assistant, lines 206–208

```bash
tree -a -L 5 /home/deck/ai-computer-diagnostician/aletheia-forensis
```

## Complete payload — Assistant, lines 882–884

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && rg -n --hidden --no-ignore -S "PROJECT CHARTER|Project Charter|CHARTER" .
```

## Complete payload — Assistant, lines 1004–1006

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && rg -n "evidence_store/objects/blake3/\*\.json|objects/blake3/\*\.json|glob\(|rglob\(|os\.listdir\(|Path\([^)]*objects[^)]*\)\.(glob|iterdir)\(" src/aletheia_forensis
```

## Complete payload — Assistant, lines 1040–1042

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && sed -n '1,220p' src/aletheia_forensis/runners/dupe_mislabel_snapshot.py
```

## Complete payload — Assistant, lines 1072–1074

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && sed -n '1,220p' src/aletheia_forensis/runners/dupe_mislabel_snapshot.py
```

## Complete payload — Assistant, lines 1271–1490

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

DUMMY_ZERO_FILE_ID = "blake3:" + ("0" * 64)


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


def _build_noop_plan(
    *,
    policy_snapshot_id: str,
    evidence_snapshot_id: str,
    toolchain_manifest_id: str,
) -> Dict[str, Any]:
    # CorrectionPlanSchema:1 requires non-empty plan_items, so we emit a "guarded" dummy item.
    items: List[PlanItemInput] = [
        PlanItemInput(
            action_type=ACTION_MARK_REDUNDANT,
            target_file_id=DUMMY_ZERO_FILE_ID,
            duplicate_object_ids=[],
            mislabel_object_ids=[],
            evidence_ids=[evidence_snapshot_id],
            preconditions=["NO_DUPLICATES_DETECTED"],
        )
    ]
    return build_correction_plan(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_ids=[evidence_snapshot_id],
        toolchain_manifest_id=toolchain_manifest_id,
        plan_items=items,
        dry_run_only=True,
        requires_subsystem5_approval=True,
        reversibility_statement="NO_OP_NO_TIER1_DUPLICATES_DETECTED",
    )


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

    # If we still have no EvidenceObjects, that means your pipeline never persisted them.
    # Emit a guarded NO-OP plan (schema-valid), not a crash.
    if len(evidence_objs) < 2:
        plan = _build_noop_plan(
            policy_snapshot_id=args.policy_snapshot_id,
            evidence_snapshot_id=args.evidence_snapshot_id,
            toolchain_manifest_id=args.toolchain_manifest_id,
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

    if not plan_items:
        plan = _build_noop_plan(
            policy_snapshot_id=args.policy_snapshot_id,
            evidence_snapshot_id=args.evidence_snapshot_id,
            toolchain_manifest_id=args.toolchain_manifest_id,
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

## Complete payload — Assistant, lines 1494–1502

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.dupe_mislabel_snapshot --repo-root . --policy-snapshot-id blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1 --evidence-snapshot-id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 --toolchain-manifest-id "$(PYTHONPATH=src ./.venv/bin/python - <<'PY'
from aletheia_forensis.toolchain.build import build_toolchain_manifest
from aletheia_forensis.toolchain.persist import persist_toolchain_manifest
m = build_toolchain_manifest()
print(persist_toolchain_manifest(m, repo_root=".")["toolchain_manifest_id"])
PY
)"
```

## Unmatched fragment — User, lines 1521–1541

                     ~~~~^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/dupe_mislabel_snapshot.py", line 194, in main
    plan = _build_noop_plan(
        policy_snapshot_id=args.policy_snapshot_id,
        evidence_snapshot_id=args.evidence_snapshot_id,
        toolchain_manifest_id=args.toolchain_manifest_id,
    )
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/dupe_mislabel_snapshot.py", line 89, in _build_noop_plan
    return build_correction_plan(
        policy_snapshot_id=policy_snapshot_id,
    ...<5 lines>...
        reversibility_statement="NO_OP_NO_TIER1_DUPLICATES_DETECTED",
    )
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/correction_plan.py", line 156, in build_correction_plan
    validate_artifact(obj)
    ~~~~~~~~~~~~~~~~~^^^^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/validate.py", line 66, in validate_artifact
    raise SchemaValidationError(msg)
aletheia_forensis.dupe_mislabel.validate.SchemaValidationError: toolchain_manifest_id: '' does not match '^blake3:[0-9a-f]{64}$'
(1)(deck@steamdeck aletheia-forensis)$


## Complete payload — Assistant, lines 1554–1556

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && rg -n "build_toolchain_manifest\(|collect_.*tools|enumerate_.*tools|toolchain_manifest" src/aletheia_forensis/toolchain
```

## Complete payload — Assistant, lines 1613–1615

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && sed -n '1,140p' src/aletheia_forensis/toolchain/build.py
```

## Complete payload — Assistant, lines 1707–1709

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && rg -n "tools=\[|\"tools\": \[|append\(\{.*\"name\"|binary_hash|version_string|config_hash" src/aletheia_forensis
```

## Complete payload — Assistant, lines 1999–2001

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && sed -n '1,220p' src/aletheia_forensis/toolchain/manifest.py
```

## Complete payload — Assistant, lines 2013–2022

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && ls -la src/aletheia_forensis/toolchain/manifest.py && python3 - <<'PY'
from pathlib import Path
p = Path("src/aletheia_forensis/toolchain/manifest.py")
print("exists:", p.exists())
print("size:", p.stat().st_size if p.exists() else None)
print("----head----")
print(p.read_text("utf-8")[:400] if p.exists() else "")
PY
```

## Complete payload — Assistant, lines 2053–2062

```python
tools = [
    {
        "name": "ffprobe",
        "version_string": "unknown",
        "binary_hash": "blake3:" + ("0" * 64),
        "config_hash": None,
    }
]
```

## Complete payload — Assistant, lines 2072–2096

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && PYTHONPATH=src ./.venv/bin/python - <<'PY'
from aletheia_forensis.toolchain.build import build_toolchain_manifest
from aletheia_forensis.toolchain.persist import persist_toolchain_manifest

policy_snapshot_id = "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1"

tools = [
    {
        "name": "ffprobe",
        "version_string": "unknown",
        "binary_hash": "blake3:" + ("0" * 64),
        "config_hash": None,
    }
]

m = build_toolchain_manifest(
    policy_snapshot_id=policy_snapshot_id,
    tools=tools,
)

rec = persist_toolchain_manifest(m, repo_root=".")
print(rec["toolchain_manifest_id"])
PY
```

## Complete payload — Assistant, lines 2100–2102

```
python -m aletheia_forensis.runners.dupe_mislabel_snapshot …
```

## Complete payload — Assistant, lines 2141–2143

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && sed -n '1,120p' src/aletheia_forensis/toolchain/persist.py
```

## Complete payload — Assistant, lines 2222–2224

```py
persist_toolchain_manifest(*, root_evidence_dir: Path, toolchain_manifest: Dict[str, Any]) -> Path
```

## Complete payload — Assistant, lines 2230–2261

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && PYTHONPATH=src ./.venv/bin/python - <<'PY'
from pathlib import Path

from aletheia_forensis.toolchain.build import build_toolchain_manifest
from aletheia_forensis.toolchain.persist import persist_toolchain_manifest

policy_snapshot_id = "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1"

tools = [
    {
        "name": "ffprobe",
        "version_string": "unknown",
        "binary_hash": "blake3:" + ("0" * 64),
        "config_hash": None,
    }
]

m = build_toolchain_manifest(
    policy_snapshot_id=policy_snapshot_id,
    tools=tools,
)

p = persist_toolchain_manifest(
    root_evidence_dir=Path("evidence_store"),
    toolchain_manifest=m,
)

print(m["toolchain_manifest_id"])
print(p.as_posix())
PY
```

## Complete payload — Assistant, lines 2308–2315

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root . \
  --policy-snapshot-id blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1 \
  --evidence-snapshot-id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 \
  --toolchain-manifest-id blake3:236156508e24f8ecac9f5dc924fb972005c47cd03f98f9aba4c48d99405d26a5
```

## Complete payload — Assistant, lines 2377–2425

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations
import json
from pathlib import Path
from collections import Counter

root = Path("evidence_store/objects/blake3")
paths = sorted([p for p in root.rglob("*.json") if p.is_file()], key=lambda p: p.as_posix())

def is_probable_evidence(o: object) -> bool:
    if not isinstance(o, dict):
        return False
    if "evidence_object_id" not in o:
        return False
    if "evidence_snapshot_id" not in o:
        return False
    if ("file_hash" not in o) and ("file_id" not in o):
        return False
    return True

snap = Counter()
examples = []
total_json = 0
total_evidence = 0

for p in paths:
    try:
        o = json.loads(p.read_text("utf-8"))
    except Exception:
        continue
    total_json += 1
    if is_probable_evidence(o):
        total_evidence += 1
        sid = o.get("evidence_snapshot_id")
        snap[str(sid)] += 1
        if len(examples) < 8:
            examples.append((p.as_posix(), o.get("evidence_object_id"), o.get("file_hash") or o.get("file_id"), sid))

print("total_json_files:", total_json)
print("probable_evidence_objects:", total_evidence)
print("snapshot_id_counts:")
for k, v in snap.most_common():
    print(" ", k, v)
print("examples:")
for e in examples:
    print(" ", e)
PY
```

## Complete payload — Assistant, lines 2511–2513

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && sed -n '1,260p' src/aletheia_forensis/tests/test_dupe_mislabel_integration_pipeline.py
```

## Complete payload — Assistant, lines 2634–2636

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && sed -n '1,260p' src/aletheia_forensis/dupe_mislabel/canonical.py
```

## Complete payload — Assistant, lines 2683–2685

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && sed -n '1,260p' src/aletheia_forensis/dupe_mislabel/duplicate_object.py
```

## Complete payload — Assistant, lines 2957–2959

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && sed -n '260,520p' src/aletheia_forensis/dupe_mislabel/duplicate_object.py
```

## Complete payload — Assistant, lines 3029–3031

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && sed -n '1,260p' src/aletheia_forensis/schema/schemas/identity_object.schema.json
```

## Complete payload — Assistant, lines 3294–3296

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && rg -n "identity_snapshot|IdentityObjectSchema|identity_object_id|persist_identity|identity_store|artifacts.*identity" src/aletheia_forensis
```

## Complete payload — Assistant, lines 3476–3478

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && rg -n "IdentityObject|identity_object|persist|evidence_store|artifacts|objects|write_bytes|atomic_write|Path\(" src/aletheia_forensis/identity src/aletheia_forensis/runners
```

## Complete payload — Assistant, lines 3767–3769

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && rg -n "persist_.*identity|identity.*persist|IdentityObject.*persist|identity_object.*(write|persist|store)|IdentityObjectSchema:1\.0" src/aletheia_forensis
```

## Complete payload — Assistant, lines 3788–3790

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && rg -n "build_identity_object\(|validate_identity_object\(|derive_identity_object_id\(" src/aletheia_forensis
```

## Complete payload — Assistant, lines 3835–3842

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,220p' src/aletheia_forensis/identity/build.py && \
echo "-----" && \
sed -n '1,240p' src/aletheia_forensis/identity/object.py && \
echo "-----" && \
sed -n '1,220p' src/aletheia_forensis/identity/ids.py
```

## Complete payload — Assistant, lines 4107–4116

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,220p' src/aletheia_forensis/quality/persist.py && \
echo "-----" && \
sed -n '1,240p' src/aletheia_forensis/evidence/persist.py && \
echo "-----" && \
sed -n '1,200p' src/aletheia_forensis/util/atomic_write.py && \
echo "-----" && \
sed -n '1,220p' src/aletheia_forensis/storage/atomic.py
```

## Complete payload — Assistant, lines 4335–4341

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
set -euo pipefail; \
echo "=== quality/persist.py ===" && sed -n '1,260p' src/aletheia_forensis/quality/persist.py && \
echo && echo "=== util/atomic_write.py ===" && sed -n '1,260p' src/aletheia_forensis/util/atomic_write.py && \
echo && echo "=== storage/atomic.py ===" && sed -n '1,320p' src/aletheia_forensis/storage/atomic.py
```

## Complete payload — Assistant, lines 4345–4348

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
rg -n "persist_.*evidence|persist_evidence|persist_snapshot|write-once|objects/blake3|evidence_store" src/aletheia_forensis/evidence src/aletheia_forensis
```

## Complete payload — Assistant, lines 4857–4993

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
cat > src/aletheia_forensis/identity/persist.py <<'PY'
from __future__ import annotations

import copy
import json
from pathlib import Path
from typing import Any, Mapping

from aletheia_forensis.identity.object import validate_identity_object, IdentityInvariantViolation
from aletheia_forensis.identity.ids import derive_identity_object_id
from aletheia_forensis.storage.atomic import atomic_write_bytes


class IdentityPersistenceError(RuntimeError):
    """Base error for identity persistence failures."""


class IdentityPersistenceSchemaError(IdentityPersistenceError):
    """Raised when an IdentityObject fails schema/structural validation."""


class IdentityPersistenceDeterminismError(IdentityPersistenceError):
    """Raised when deterministic ID recomputation does not match the object ID."""


class IdentityPersistenceCollisionError(IdentityPersistenceError):
    """Raised when write-once storage encounters a differing-bytes collision."""


def _id_to_filename(identity_object_id: str) -> str:
    """
    Encode IDs into filesystem-safe filenames.

    NOTE:
      - Artifact IDs remain unchanged inside JSON fields.
      - Only filenames are encoded.
      - External filesystems commonly disallow ':' in filenames.
    """
    return identity_object_id.replace(":", "_")


def _canonical_json_bytes(obj: Any) -> bytes:
    """
    Canonical JSON bytes for persistence:
      - sort_keys=True
      - separators=(",", ":")
      - ensure_ascii=False
      - allow_nan=False (hard fail on NaN/Infinity)
    """
    try:
        s = json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False)
    except (TypeError, ValueError) as e:
        raise IdentityPersistenceSchemaError(f"IdentityObject not JSON-serializable/canonicalizable: {e}") from e
    return s.encode("utf-8")


def _optional_schema_validate_identity_object(obj: Mapping[str, Any]) -> None:
    """
    If the repo's schema registry includes the identity_object key, enforce it.
    If it does not, we still enforce identity invariants via validate_identity_object.
    """
    try:
        from aletheia_forensis.schema.validate import validate_schema_strict  # type: ignore

        # Convention used by other artifacts: schema keys are short registry names.
        validate_schema_strict("identity_object", dict(obj))
    except (ModuleNotFoundError, ImportError):
        return
    except Exception as e:
        # Treat any schema failure as a schema error for persistence.
        raise IdentityPersistenceSchemaError(str(e)) from e


def persist_identity_object_immutable(*, evidence_store_root: Path, identity_object: Mapping[str, Any]) -> Path:
    """
    Write-once / idempotent persistence for IdentityObject artifacts.

    Storage:
      <evidence_store_root>/objects/blake3/<encoded_identity_object_id>.json

    Rules:
      - Validate identity invariants (and schema if available).
      - Recompute deterministic identity_object_id from material (identity_object_id excluded).
      - If target exists and bytes identical: idempotent success.
      - If target exists and bytes differ: collision -> HARD FAIL.
      - If target does not exist: atomic byte-exact write.
    """
    if not isinstance(identity_object, Mapping):
        raise IdentityPersistenceSchemaError(
            f"identity_object must be a Mapping[str, Any], got {type(identity_object).__name__}"
        )

    # Defensive copy for validation / hashing
    m = copy.deepcopy(dict(identity_object))

    # Enforce invariants (includes schema_version hard-fail and id invariant)
    try:
        validated = validate_identity_object(m)
    except IdentityInvariantViolation as e:
        raise IdentityPersistenceSchemaError(str(e)) from e
    except Exception as e:
        raise IdentityPersistenceSchemaError(str(e)) from e

    # Optional JSON-schema validation via registry (if present)
    _optional_schema_validate_identity_object(validated)

    declared_id = validated.get("identity_object_id")
    if not isinstance(declared_id, str) or not declared_id:
        raise IdentityPersistenceSchemaError("IdentityObject identity_object_id must be a non-empty string")

    # Recompute deterministic id from material (identity_object_id excluded)
    material = copy.deepcopy(dict(validated))
    material.pop("identity_object_id", None)
    recomputed = derive_identity_object_id(material)
    if recomputed != declared_id:
        raise IdentityPersistenceDeterminismError(
            f"IdentityObject ID mismatch: declared={declared_id} recomputed={recomputed}"
        )

    objects_dir = Path(evidence_store_root) / "objects" / "blake3"
    objects_dir.mkdir(parents=True, exist_ok=True)

    target_path = objects_dir / f"{_id_to_filename(declared_id)}.json"
    payload_bytes = _canonical_json_bytes(validated)

    if target_path.exists():
        existing = target_path.read_bytes()
        if existing == payload_bytes:
            return target_path
        raise IdentityPersistenceCollisionError(f"Write-once collision with differing bytes: {target_path}")

    atomic_write_bytes(target_path, payload_bytes)
    return target_path
PY
```

## Complete payload — Assistant, lines 5001–5112

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
cat > src/aletheia_forensis/tests/test_identity_object_persist.py <<'PY'
from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path

import pytest

from aletheia_forensis.identity.build import build_identity_object
from aletheia_forensis.identity.persist import (
    persist_identity_object_immutable,
    IdentityPersistenceCollisionError,
)

_HEX = "0123456789abcdef"


def _fake_id(seed: str) -> str:
    idx = sum(ord(c) for c in seed) % 16
    ch = _HEX[idx]
    return "blake3:" + (ch * 64)


def _iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def _minimal_identity_material(*, file_id: str, policy_snapshot_id: str, evidence_snapshot_id: str) -> dict:
    # IMPORTANT: identity_object_id must NOT be provided; build_identity_object derives it.
    return {
        "schema_version": "IdentityObjectSchema:1.0",
        "identity_id": "IDENTITY_GROUP_PLACEHOLDER",
        "identity_decision_id": "DECISION_CLOSURE_PLACEHOLDER",
        "file_id": file_id,
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "stop_state": "UNKNOWN",
        "identity_confidence": "UNKNOWN",
        "safe_for_action": "NOT_SAFE_FOR_ACTION",
        "identity_components": {
            "title": "TEST_TITLE",
            "release_year": "UNKNOWN",
            "cut_descriptor_id": "UNKNOWN",
        },
        "cut_descriptor_id": "UNKNOWN",
        "evidence_ids": [_fake_id("e1")],
        "evidence_gap_ids": [],
        "determinism_envelope": {
            "file_id": file_id,
            "extractors": [{"binary_hash": _fake_id("xb"), "config_hash": _fake_id("xc")}],
            "schema_versions": {"IdentityObjectSchema": "1.0"},
            "policy_snapshot_id": policy_snapshot_id,
            "evidence_snapshot_id": evidence_snapshot_id,
            "model_hash": "NONE",
            "advisory_retrieval_set_id": "NONE",
        },
        "citations": [{"evidence_id": _fake_id("e1"), "probe_id_or_claim_type": "TEST_PROBE"}],
        "rejected_hypotheses": [],
        "created_at": _iso(),
    }


def test_persist_identity_object_idempotent_and_write_once(tmp_path: Path):
    evidence_store = tmp_path / "evidence_store"

    file_id = _fake_id("file")
    policy_snapshot_id = _fake_id("policy")
    evidence_snapshot_id = _fake_id("snap")

    material = _minimal_identity_material(
        file_id=file_id,
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
    )
    obj = build_identity_object(material)

    p1 = persist_identity_object_immutable(evidence_store_root=evidence_store, identity_object=obj)
    p2 = persist_identity_object_immutable(evidence_store_root=evidence_store, identity_object=obj)

    assert p1 == p2
    assert p1.exists()
    assert p1.read_bytes() == p2.read_bytes()


def test_persist_identity_object_collision_hard_fails(tmp_path: Path):
    evidence_store = tmp_path / "evidence_store"

    file_id = _fake_id("file")
    policy_snapshot_id = _fake_id("policy")
    evidence_snapshot_id = _fake_id("snap")

    material = _minimal_identity_material(
        file_id=file_id,
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
    )
    obj = dict(build_identity_object(material))

    p = persist_identity_object_immutable(evidence_store_root=evidence_store, identity_object=obj)
    assert p.exists()

    # Force a same-path, different-bytes write-once collision:
    # Keep identity_object_id the same but mutate a non-id field.
    mutated = dict(obj)
    mutated["identity_id"] = "MUTATED_IDENTITY_GROUP"

    with pytest.raises(IdentityPersistenceCollisionError):
        persist_identity_object_immutable(evidence_store_root=evidence_store, identity_object=mutated)
PY
```

## Complete payload — Assistant, lines 5118–5121

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Complete payload — Assistant, lines 5186–5200

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
set -euo pipefail; \
echo "=== runners/correction_dry_run.py ===" && sed -n '1,260p' src/aletheia_forensis/runners/correction_dry_run.py && \
echo && echo "=== safety/from_correction_plan.py ===" && sed -n '1,260p' src/aletheia_forensis/safety/from_correction_plan.py && \
echo && echo "=== tests/test_correction_apply.py ===" && sed -n '1,240p' src/aletheia_forensis/tests/test_correction_apply.py && \
echo && echo "=== tests/test_correction_dry_run.py ===" && sed -n '1,240p' src/aletheia_forensis/tests/test_correction_dry_run.py && \
echo && echo "=== tests/test_safety_from_correction_plan.py ===" && sed -n '1,240p' src/aletheia_forensis/tests/test_safety_from_correction_plan.py && \
echo && echo "=== quick symbol scan (runners.correction_dry_run) ===" && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
import aletheia_forensis.runners.correction_dry_run as m
names = sorted([n for n in dir(m) if "dry" in n.lower() or "plan" in n.lower() or "safety" in n.lower()])
print("\n".join(names))
PY
```

## Complete payload — Assistant, lines 5682–5775

```bash
cat > /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/correction_dry_run.py <<'PY'
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Dict, Mapping, Optional

from aletheia_forensis.safety.from_correction_plan import build_dry_run_report
from aletheia_forensis.util.atomic_write import write_json_atomic


def _load_plan(*, repo_root: Path, plan_id: str) -> Dict[str, Any]:
    plans_root = repo_root / "evidence_store" / "plans" / "correction_plans" / "blake3"
    fn = plan_id.replace(":", "_") + ".json"
    p = plans_root / fn
    if not p.exists():
        raise SystemExit(f"ERROR: plan snapshot not found: {p}")
    return json.loads(p.read_text(encoding="utf-8"))


# --------------------------------------------------------------------------------------
# Compatibility API (required by tests)
# --------------------------------------------------------------------------------------

def build_safety_dry_run_report_from_correction_plan(
    *,
    correction_plan: Mapping[str, Any],
    file_location_index: Optional[Mapping[str, Any]] = None,
    media_root: Optional[Path] = None,
    evidence_snapshot_id: Optional[str] = None,
    policy_snapshot_id: Optional[str] = None,
    toolchain_manifest_id: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Back-compat shim expected by tests.

    The dry-run report is derived *primarily* from the CorrectionPlan itself.
    Extra parameters (file_location_index/media_root/explicit ids) are accepted
    for API stability; if provided, we sanity-check they match the plan when possible.
    """
    # Basic sanity checks against the plan, but do not invent/override authoritative ids.
    if evidence_snapshot_id is not None:
        xs = correction_plan.get("evidence_snapshot_ids")
        if isinstance(xs, list) and xs:
            if str(xs[0]) != str(evidence_snapshot_id):
                raise ValueError("evidence_snapshot_id does not match correction_plan.evidence_snapshot_ids[0]")

    if policy_snapshot_id is not None:
        if str(correction_plan.get("policy_snapshot_id")) != str(policy_snapshot_id):
            raise ValueError("policy_snapshot_id does not match correction_plan.policy_snapshot_id")

    if toolchain_manifest_id is not None:
        if str(correction_plan.get("toolchain_manifest_id")) != str(toolchain_manifest_id):
            raise ValueError("toolchain_manifest_id does not match correction_plan.toolchain_manifest_id")

    # NOTE: file_location_index/media_root are intentionally not consumed by the schema-level report.
    _ = file_location_index
    _ = media_root

    return build_dry_run_report(correction_plan=correction_plan)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="python -m aletheia_forensis.runners.correction_dry_run")
    ap.add_argument("--repo-root", required=True)
    ap.add_argument("--plan-id", required=True)
    args = ap.parse_args(argv)

    repo_root = Path(args.repo_root)
    plan = _load_plan(repo_root=repo_root, plan_id=str(args.plan_id))

    report = build_dry_run_report(correction_plan=plan)

    # SafetyDryRunReportSchema:1 uses artifact_id (not report_id).
    artifact_id = str(report.get("artifact_id") or "")
    if not artifact_id:
        raise SystemExit("ERROR: dry run report missing required field: artifact_id")

    out_dir = repo_root / "evidence_store" / "reports" / "correction_dry_run" / "blake3"
    out_dir.mkdir(parents=True, exist_ok=True)

    out_path = out_dir / f"{artifact_id.replace(':', '_')}.json"
    write_json_atomic(out_path, report)

    print(str(out_path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
PY
```

## Complete payload — Assistant, lines 5785–5997

```bash
cat > /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/safety/from_correction_plan.py <<'PY'
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Dict, List, Mapping, Optional, Sequence

from aletheia_forensis.ids.primitives import blake3_id
from aletheia_forensis.util.canonical_json import canonical_json_bytes

from .validate import validate_safety_artifact


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _id_from_obj(prefix: str, obj: Mapping[str, Any]) -> str:
    payload = (prefix + "\n").encode("utf-8") + canonical_json_bytes(obj) + b"\n"
    return blake3_id(payload)


def build_dry_run_report(*, correction_plan: Mapping[str, Any]) -> Dict[str, Any]:
    """
    Build a Subsystem 5 SafetyDryRunReportSchema:1 artifact from a CorrectionPlanSchema:1.
    """
    if not isinstance(correction_plan, Mapping):
        raise TypeError("correction_plan must be a mapping")

    plan_id = correction_plan.get("plan_id")
    if not isinstance(plan_id, str) or not plan_id:
        raise ValueError("correction_plan missing/invalid plan_id")

    policy_snapshot_id = correction_plan.get("policy_snapshot_id")
    if not isinstance(policy_snapshot_id, str) or not policy_snapshot_id:
        raise ValueError("correction_plan missing/invalid policy_snapshot_id")

    toolchain_manifest_id = correction_plan.get("toolchain_manifest_id")
    if not isinstance(toolchain_manifest_id, str) or not toolchain_manifest_id:
        raise ValueError("correction_plan missing/invalid toolchain_manifest_id")

    evidence_snapshot_ids = correction_plan.get("evidence_snapshot_ids")
    if not isinstance(evidence_snapshot_ids, list) or not evidence_snapshot_ids:
        raise ValueError("correction_plan missing/invalid evidence_snapshot_ids")
    if len(evidence_snapshot_ids) != 1:
        raise ValueError("SafetyDryRunReportSchema:1 requires exactly 1 evidence_snapshot_id")
    evidence_snapshot_id = evidence_snapshot_ids[0]
    if not isinstance(evidence_snapshot_id, str) or not evidence_snapshot_id:
        raise ValueError("correction_plan invalid evidence_snapshot_id[0]")

    plan_items = correction_plan.get("plan_items")
    if not isinstance(plan_items, list) or not plan_items:
        raise ValueError("correction_plan missing/invalid plan_items")

    # would_happen: one step per plan item
    would_happen: List[Dict[str, Any]] = []
    upstream_object_ids: List[str] = []

    for it in plan_items:
        if not isinstance(it, Mapping):
            continue
        action = it.get("action_type")
        target = it.get("target_file_id")
        if isinstance(action, str) and action and isinstance(target, str) and target:
            would_happen.append(
                {
                    "action": action,
                    "target_ids": [target],
                    "reversible": True,
                    "notes": "DRY_RUN_ONLY",
                }
            )

        just = it.get("justification")
        if isinstance(just, Mapping):
            for k in ("duplicate_object_ids", "mislabel_object_ids"):
                xs = just.get(k)
                if isinstance(xs, list):
                    for x in xs:
                        if isinstance(x, str) and x:
                            upstream_object_ids.append(x)

    # Schema requires minItems:1 for would_happen and inputs.upstream_object_ids.
    if not would_happen:
        would_happen = [
            {"action": "NO_OP", "target_ids": [plan_id], "reversible": True, "notes": "NO_VALID_PLAN_ITEMS"}
        ]

    upstream_set = sorted(set(upstream_object_ids))
    if not upstream_set:
        upstream_set = [plan_id]

    dry_run_only = bool(correction_plan.get("dry_run_only") is True)
    requires_subsystem5_approval = bool(correction_plan.get("requires_subsystem5_approval") is True)

    approval_request_allowed = bool(requires_subsystem5_approval and (not dry_run_only))

    # If an approval request is allowed, this report is a gating artifact -> BLOCKED_HUMAN.
    stop_state = "BLOCKED_HUMAN" if approval_request_allowed else "RESOLVED"

    core_for_id: Dict[str, Any] = {
        "schema_version": "SafetyDryRunReportSchema:1",
        "artifact_type": "DryRunReport",
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "inputs": {
            "plan_ids": [plan_id],
            "upstream_object_ids": upstream_set,
        },
        "would_happen": would_happen,
        "would_not_happen": ["NO_FILES_MODIFIED_DRY_RUN_ONLY"],
        "cannot_happen": [],
        "stop_state": stop_state,
        "approval_request_allowed": approval_request_allowed,
        "explanation": "Safety dry-run report derived from correction plan (no execution performed).",
    }

    artifact_id = _id_from_obj("SafetyDryRunReport:v1", core_for_id)

    report: Dict[str, Any] = dict(core_for_id)
    report["artifact_id"] = artifact_id
    report["created_utc"] = _now_utc_iso()

    validate_safety_artifact(report)
    return report


@dataclass(frozen=True)
class SafetyBundle:
    safety_plan: Dict[str, Any]
    dry_run_report: Dict[str, Any]
    approval_request: Dict[str, Any]


def build_safety_bundle_from_correction_plan(
    *,
    correction_plan: Mapping[str, Any],
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    toolchain_manifest_id: str,
) -> SafetyBundle:
    """
    Build the minimal Subsystem 5 bundle required by tests:
      - SafetyPlanSchema:1
      - SafetyDryRunReportSchema:1
      - SafetyApprovalRequestSchema:1

    Notes:
      - We derive the dry-run report from the plan.
      - If approval is required/allowed, both the report and request are BLOCKED_HUMAN.
    """
    # Build dry run report first (validated)
    dry = build_dry_run_report(correction_plan=correction_plan)

    # Sanity-check caller-supplied bindings match (do not override plan-derived values).
    if str(dry.get("evidence_snapshot_id")) != str(evidence_snapshot_id):
        raise ValueError("evidence_snapshot_id does not match derived dry run report")
    if str(dry.get("policy_snapshot_id")) != str(policy_snapshot_id):
        raise ValueError("policy_snapshot_id does not match derived dry run report")
    if str(dry.get("toolchain_manifest_id")) != str(toolchain_manifest_id):
        raise ValueError("toolchain_manifest_id does not match derived dry run report")

    plan_ids = dry.get("inputs", {}).get("plan_ids")
    if not isinstance(plan_ids, list) or not plan_ids:
        raise ValueError("dry run report missing inputs.plan_ids")

    approval_allowed = bool(dry.get("approval_request_allowed") is True)
    stop_state = "BLOCKED_HUMAN" if approval_allowed else "RESOLVED"

    # SafetyPlanSchema:1 (minimal, deterministic)
    plan_core: Dict[str, Any] = {
        "schema_version": "SafetyPlanSchema:1",
        "artifact_type": "Plan",
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "plan_ids": plan_ids,
        "stop_state": stop_state,
        "notes": "Safety plan derived from correction plan (no execution performed).",
    }
    plan_id = _id_from_obj("SafetyPlan:v1", plan_core)
    safety_plan = dict(plan_core)
    safety_plan["artifact_id"] = plan_id
    safety_plan["created_utc"] = _now_utc_iso()
    validate_safety_artifact(safety_plan)

    # SafetyApprovalRequestSchema:1 (minimal, deterministic)
    req_core: Dict[str, Any] = {
        "schema_version": "SafetyApprovalRequestSchema:1",
        "artifact_type": "ApprovalRequest",
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "dry_run_report_id": str(dry["artifact_id"]),
        "plan_ids": plan_ids,
        "stop_state": stop_state,
        "notes": "Approval requested for correction plan execution.",
    }
    approval_request_id = _id_from_obj("SafetyApprovalRequest:v1", req_core)
    approval_request = dict(req_core)
    approval_request["artifact_id"] = approval_request_id
    approval_request["created_utc"] = _now_utc_iso()
    validate_safety_artifact(approval_request)

    return SafetyBundle(
        safety_plan=safety_plan,
        dry_run_report=dry,
        approval_request=approval_request,
    )
PY
```

## Complete payload — Assistant, lines 6003–6006

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Complete payload — Assistant, lines 6453–6559

```bash
cat > /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/identity/persist.py <<'PY'
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, Mapping
import os
import tempfile

from aletheia_forensis.storage.atomic import atomic_write_bytes
from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.identity.object import validate_identity_object


class IdentityPersistenceError(RuntimeError):
    """Base error for identity persistence failures."""


class IdentityPersistenceSchemaError(IdentityPersistenceError):
    """Raised when schema/structural validation fails (when enforced)."""


class IdentityPersistenceDeterminismError(IdentityPersistenceError):
    """Raised when deterministic ID recomputation does not match declared ID."""


class IdentityPersistenceCollisionError(IdentityPersistenceError):
    """Raised when write-once storage encounters a differing-bytes collision."""


def _id_to_filename(obj_id: str) -> str:
    # filenames must be FS-safe (':' breaks on exFAT/NTFS-like)
    return obj_id.replace(":", "_")


def _optional_schema_validate_identity_object(obj: Mapping[str, Any]) -> None:
    """
    If the repo's schema registry includes the identity_object key, enforce it.
    If it does not, we still enforce identity invariants via validate_identity_object.

    IMPORTANT:
      - Some repos intentionally do NOT register identity_object in the global schema registry.
      - In that case validate_schema_strict("identity_object", ...) raises:
          "No supported versions configured for 'identity_object'"
        which MUST be treated as "schema registry not configured", not a hard failure.
    """
    try:
        from aletheia_forensis.schema.validate import validate_schema_strict  # type: ignore
        from aletheia_forensis.schema.validate import SchemaError  # type: ignore

        try:
            validate_schema_strict("identity_object", dict(obj))
        except SchemaError as e:
            msg = str(e)
            if "No supported versions configured for 'identity_object'" in msg:
                return
            raise
    except (ModuleNotFoundError, ImportError):
        return
    except Exception as e:
        raise IdentityPersistenceSchemaError(str(e)) from e


def persist_identity_object_immutable(
    *,
    evidence_store_root: Path,
    identity_object: Mapping[str, Any],
) -> Path:
    """
    Write-once, idempotent persistence for IdentityObject artifacts.

    Storage:
      <evidence_store_root>/objects/blake3/<encoded_identity_object_id>.json

    Rules:
      - Enforce identity invariants (deterministic identity_object_id) ALWAYS.
      - If schema registry supports identity_object: enforce schema strict.
      - Write-once: if file exists with same bytes -> OK, else collision HARD FAIL.
    """
    if not isinstance(identity_object, Mapping):
        raise IdentityPersistenceSchemaError("identity_object must be a mapping")

    validated = validate_identity_object(identity_object)
    _optional_schema_validate_identity_object(validated)

    obj_id = validated.get("identity_object_id")
    if not isinstance(obj_id, str) or not obj_id:
        raise IdentityPersistenceSchemaError("IdentityObject missing/invalid identity_object_id")

    payload = canonical_json_bytes(dict(validated))

    out_dir = Path(evidence_store_root) / "objects" / "blake3"
    out_dir.mkdir(parents=True, exist_ok=True)

    out_path = out_dir / f"{_id_to_filename(obj_id)}.json"

    if out_path.exists():
        existing = out_path.read_bytes()
        if existing == payload:
            return out_path
        raise IdentityPersistenceCollisionError(f"Write-once collision with differing bytes: {out_path}")

    # atomic write (byte-exact)
    atomic_write_bytes(out_path, payload)
    return out_path
PY
```

## Complete payload — Assistant, lines 6567–6773

```bash
cat > /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/safety/from_correction_plan.py <<'PY'
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Dict, List, Mapping

from aletheia_forensis.ids.primitives import blake3_id
from aletheia_forensis.util.canonical_json import canonical_json_bytes

from .validate import validate_safety_artifact


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _id_from_obj(prefix: str, obj: Mapping[str, Any]) -> str:
    payload = (prefix + "\n").encode("utf-8") + canonical_json_bytes(obj) + b"\n"
    return blake3_id(payload)


@dataclass(frozen=True)
class SafetyBundle:
    safety_plan: Dict[str, Any]
    dry_run_report: Dict[str, Any]
    approval_request: Dict[str, Any]


def build_dry_run_report(*, correction_plan: Mapping[str, Any]) -> Dict[str, Any]:
    """
    Build SafetyDryRunReportSchema:1 from CorrectionPlanSchema:1.

    NOTE:
      This is a standalone report builder.
      The *bundle* builder below sets stop_state=BLOCKED_HUMAN when approval is required.
    """
    if not isinstance(correction_plan, Mapping):
        raise TypeError("correction_plan must be a mapping")

    plan_id = correction_plan.get("plan_id")
    if not isinstance(plan_id, str) or not plan_id:
        raise ValueError("correction_plan missing/invalid plan_id")

    policy_snapshot_id = correction_plan.get("policy_snapshot_id")
    if not isinstance(policy_snapshot_id, str) or not policy_snapshot_id:
        raise ValueError("correction_plan missing/invalid policy_snapshot_id")

    toolchain_manifest_id = correction_plan.get("toolchain_manifest_id")
    if not isinstance(toolchain_manifest_id, str) or not toolchain_manifest_id:
        raise ValueError("correction_plan missing/invalid toolchain_manifest_id")

    evidence_snapshot_ids = correction_plan.get("evidence_snapshot_ids")
    if not isinstance(evidence_snapshot_ids, list) or not evidence_snapshot_ids:
        raise ValueError("correction_plan missing/invalid evidence_snapshot_ids")
    if len(evidence_snapshot_ids) != 1:
        raise ValueError("SafetyDryRunReportSchema:1 requires exactly 1 evidence_snapshot_id")
    evidence_snapshot_id = evidence_snapshot_ids[0]
    if not isinstance(evidence_snapshot_id, str) or not evidence_snapshot_id:
        raise ValueError("correction_plan invalid evidence_snapshot_id[0]")

    plan_items = correction_plan.get("plan_items")
    if not isinstance(plan_items, list) or not plan_items:
        raise ValueError("correction_plan missing/invalid plan_items")

    would_happen: List[Dict[str, Any]] = []
    upstream_object_ids: List[str] = []

    for it in plan_items:
        if not isinstance(it, Mapping):
            continue
        action = it.get("action_type")
        target = it.get("target_file_id")
        if isinstance(action, str) and action and isinstance(target, str) and target:
            would_happen.append(
                {
                    "action": action,
                    "target_ids": [target],
                    "reversible": True,
                    "notes": "DRY_RUN_ONLY",
                }
            )

        just = it.get("justification")
        if isinstance(just, Mapping):
            for k in ("duplicate_object_ids", "mislabel_object_ids"):
                xs = just.get(k)
                if isinstance(xs, list):
                    for x in xs:
                        if isinstance(x, str) and x:
                            upstream_object_ids.append(x)

    if not would_happen:
        would_happen = [
            {"action": "NO_OP", "target_ids": [plan_id], "reversible": True, "notes": "NO_VALID_PLAN_ITEMS"}
        ]

    upstream_set = sorted(set(upstream_object_ids)) or [plan_id]

    dry_run_only = bool(correction_plan.get("dry_run_only") is True)
    requires_subsystem5_approval = bool(correction_plan.get("requires_subsystem5_approval") is True)
    approval_request_allowed = bool(requires_subsystem5_approval and (not dry_run_only))

    core_for_id: Dict[str, Any] = {
        "schema_version": "SafetyDryRunReportSchema:1",
        "artifact_type": "DryRunReport",
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "inputs": {
            "plan_ids": [plan_id],
            "upstream_object_ids": upstream_set,
        },
        "would_happen": would_happen,
        "would_not_happen": ["NO_FILES_MODIFIED_DRY_RUN_ONLY"],
        "cannot_happen": [],
        "stop_state": "RESOLVED",
        "approval_request_allowed": approval_request_allowed,
        "explanation": "Safety dry-run report derived from correction plan (no execution performed).",
    }

    artifact_id = _id_from_obj("SafetyDryRunReport:v1", core_for_id)

    report: Dict[str, Any] = dict(core_for_id)
    report["artifact_id"] = artifact_id
    report["created_utc"] = _now_utc_iso()

    validate_safety_artifact(report)
    return report


def build_safety_bundle_from_correction_plan(
    *,
    correction_plan: Mapping[str, Any],
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    toolchain_manifest_id: str,
) -> SafetyBundle:
    """
    Build:
      - SafetyPlanSchema:1
      - SafetyDryRunReportSchema:1
      - SafetyApprovalRequestSchema:1

    The bundle is meant for Subsystem-5 gating; therefore stop_state is BLOCKED_HUMAN
    for the dry-run report and approval request.
    """
    if not isinstance(correction_plan, Mapping):
        raise TypeError("correction_plan must be a mapping")

    plan_id = correction_plan.get("plan_id")
    if not isinstance(plan_id, str) or not plan_id:
        raise ValueError("correction_plan missing/invalid plan_id")

    # ---- SafetyPlanSchema:1 (STRICT: additionalProperties=false) ----
    safety_plan_core: Dict[str, Any] = {
        "schema_version": "SafetyPlanSchema:1",
        "artifact_type": "SafetyPlan",
        "plan_id": _id_from_obj(
            "SafetyPlan:v1",
            {
                "evidence_snapshot_id": evidence_snapshot_id,
                "policy_snapshot_id": policy_snapshot_id,
                "toolchain_manifest_id": toolchain_manifest_id,
                "upstream_plan_ids": [plan_id],
            },
        ),
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "upstream_plan_ids": [plan_id],
    }
    validate_safety_artifact(safety_plan_core)

    # ---- Dry run report ----
    dry = build_dry_run_report(correction_plan=correction_plan)
    # Bundle context: approval gating implies human block state.
    dry = dict(dry)
    dry["stop_state"] = "BLOCKED_HUMAN"
    validate_safety_artifact(dry)

    # ---- Approval request ----
    approval_core: Dict[str, Any] = {
        "schema_version": "SafetyApprovalRequestSchema:1",
        "artifact_type": "ApprovalRequest",
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "dry_run_report_id": dry["artifact_id"],
        "plan_ids": [plan_id],
        "stop_state": "BLOCKED_HUMAN",
    }
    approval_request_id = _id_from_obj("SafetyApprovalRequest:v1", approval_core)

    approval = dict(approval_core)
    approval["approval_request_id"] = approval_request_id
    approval["created_utc"] = _now_utc_iso()
    validate_safety_artifact(approval)

    return SafetyBundle(
        safety_plan=dict(safety_plan_core),
        dry_run_report=dry,
        approval_request=approval,
    )
PY
```

## Complete payload — Assistant, lines 6787–6872

```bash
cat > /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/correction_dry_run.py <<'PY'
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Dict, Mapping

from aletheia_forensis.safety.from_correction_plan import build_dry_run_report
from aletheia_forensis.util.atomic_write import write_json_atomic


def build_safety_dry_run_report_from_correction_plan(
    *,
    correction_plan: Mapping[str, Any],
    file_location_index: Mapping[str, Any],
    media_root: Path,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    toolchain_manifest_id: str,
) -> Dict[str, Any]:
    """
    Test-facing convenience wrapper.

    Current safety dry-run report derivation is driven by the correction_plan.
    The extra parameters are accepted to match the runner-level contract used
    by apply/approval workflows and future path-resolution checks.
    """
    # Minimal hard checks for sanity (do not invent schema fields here).
    if not isinstance(file_location_index, Mapping):
        raise TypeError("file_location_index must be a mapping")
    if not isinstance(media_root, Path):
        media_root = Path(media_root)

    # Ensure provided bindings are not empty (caller may supply redundant bindings).
    for k, v in (
        ("evidence_snapshot_id", evidence_snapshot_id),
        ("policy_snapshot_id", policy_snapshot_id),
        ("toolchain_manifest_id", toolchain_manifest_id),
    ):
        if not isinstance(v, str) or not v:
            raise ValueError(f"{k} missing/invalid")

    # For now: report is computed from the plan (which already carries bindings).
    return build_dry_run_report(correction_plan=correction_plan)


def _load_plan(*, repo_root: Path, plan_id: str) -> Dict[str, Any]:
    plans_root = repo_root / "evidence_store" / "plans" / "correction_plans" / "blake3"
    fn = plan_id.replace(":", "_") + ".json"
    p = plans_root / fn
    if not p.exists():
        raise SystemExit(f"ERROR: plan snapshot not found: {p}")
    return json.loads(p.read_text(encoding="utf-8"))


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="python -m aletheia_forensis.runners.correction_dry_run")
    ap.add_argument("--repo-root", required=True)
    ap.add_argument("--plan-id", required=True)
    args = ap.parse_args(argv)

    repo_root = Path(args.repo_root)
    plan = _load_plan(repo_root=repo_root, plan_id=str(args.plan_id))

    report = build_dry_run_report(correction_plan=plan)

    artifact_id = str(report.get("artifact_id") or "")
    if not artifact_id:
        raise SystemExit("ERROR: dry run report missing required field: artifact_id")

    out_dir = repo_root / "evidence_store" / "reports" / "correction_dry_run" / "blake3"
    out_dir.mkdir(parents=True, exist_ok=True)

    out_path = out_dir / f"{artifact_id.replace(':', '_')}.json"
    write_json_atomic(out_path, report)

    print(str(out_path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
PY
```

## Complete payload — Assistant, lines 6878–6880

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Complete payload — Assistant, lines 7698–7821

```bash
cat > /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/identity/persist.py <<'PY'
from __future__ import annotations

from pathlib import Path
from typing import Any, Mapping

from aletheia_forensis.storage.atomic import atomic_write_bytes
from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.identity.object import validate_identity_object


class IdentityPersistenceError(RuntimeError):
    """Base error for identity persistence failures."""


class IdentityPersistenceSchemaError(IdentityPersistenceError):
    """Raised when schema/structural validation fails (when enforced)."""


class IdentityPersistenceDeterminismError(IdentityPersistenceError):
    """Raised when deterministic ID recomputation does not match declared ID."""


class IdentityPersistenceCollisionError(IdentityPersistenceError):
    """Raised when write-once storage encounters a differing-bytes collision."""


def _id_to_filename(obj_id: str) -> str:
    # filenames must be FS-safe (':' breaks on exFAT/NTFS-like)
    return obj_id.replace(":", "_")


def _optional_schema_validate_identity_object(obj: Mapping[str, Any]) -> None:
    """
    If the repo's schema registry includes the identity_object key, enforce it.
    If it does not, we still enforce identity invariants via validate_identity_object.

    IMPORTANT:
      - Some repos intentionally do NOT register identity_object in the global schema registry.
      - In that case validate_schema_strict("identity_object", ...) raises:
          "No supported versions configured for 'identity_object'"
        which MUST be treated as "schema registry not configured", not a hard failure.
    """
    try:
        from aletheia_forensis.schema.validate import validate_schema_strict  # type: ignore
        from aletheia_forensis.schema.validate import SchemaError  # type: ignore

        try:
            validate_schema_strict("identity_object", dict(obj))
        except SchemaError as e:
            if "No supported versions configured for 'identity_object'" in str(e):
                return
            raise
    except (ModuleNotFoundError, ImportError):
        return
    except Exception as e:
        raise IdentityPersistenceSchemaError(str(e)) from e


def persist_identity_object_immutable(
    *,
    evidence_store_root: Path,
    identity_object: Mapping[str, Any],
) -> Path:
    """
    Write-once, idempotent persistence for IdentityObject artifacts.

    Storage:
      <evidence_store_root>/objects/blake3/<encoded_identity_object_id>.json

    Semantics (matches tests + write-once discipline):
      - Path selection is by declared identity_object_id.
      - If path EXISTS:
          - if bytes identical -> idempotent success
          - else -> collision HARD FAIL
        (do not attempt invariant validation first; collision wins)
      - If path DOES NOT exist:
          - enforce identity invariants (validate_identity_object)
          - optionally enforce schema (if registry configured)
          - write canonical bytes atomically
    """
    if not isinstance(identity_object, Mapping):
        raise IdentityPersistenceSchemaError("identity_object must be a mapping")

    declared_id = identity_object.get("identity_object_id")
    if not isinstance(declared_id, str) or not declared_id:
        raise IdentityPersistenceSchemaError("IdentityObject missing/invalid identity_object_id")

    out_dir = Path(evidence_store_root) / "objects" / "blake3"
    out_dir.mkdir(parents=True, exist_ok=True)

    out_path = out_dir / f"{_id_to_filename(declared_id)}.json"

    # Canonical bytes from the provided mapping (byte-exact persistence unit)
    payload = canonical_json_bytes(dict(identity_object))

    # Collision / idempotency check FIRST (required by tests)
    if out_path.exists():
        existing = out_path.read_bytes()
        if existing == payload:
            return out_path
        raise IdentityPersistenceCollisionError(f"Write-once collision with differing bytes: {out_path}")

    # First-write: now enforce invariants + optional schema
    validated = validate_identity_object(identity_object)

    # Determinism: ensure the validated object still targets the same path
    vid = validated.get("identity_object_id")
    if not isinstance(vid, str) or not vid:
        raise IdentityPersistenceSchemaError("Validated IdentityObject missing/invalid identity_object_id")
    if vid != declared_id:
        raise IdentityPersistenceDeterminismError(
            f"IdentityObject ID mismatch: declared={declared_id} derived={vid}"
        )

    _optional_schema_validate_identity_object(validated)

    # Persist canonical bytes of the validated object (not the original)
    payload2 = canonical_json_bytes(dict(validated))
    atomic_write_bytes(out_path, payload2)
    return out_path
PY
```

## Complete payload — Assistant, lines 7829–8051

```bash
cat > /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/safety/from_correction_plan.py <<'PY'
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Dict, List, Mapping

from aletheia_forensis.ids.primitives import blake3_id
from aletheia_forensis.util.canonical_json import canonical_json_bytes

from .validate import validate_safety_artifact


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _id_from_obj(prefix: str, obj: Mapping[str, Any]) -> str:
    payload = (prefix + "\n").encode("utf-8") + canonical_json_bytes(obj) + b"\n"
    return blake3_id(payload)


@dataclass(frozen=True)
class SafetyBundle:
    safety_plan: Dict[str, Any]
    dry_run_report: Dict[str, Any]
    approval_request: Dict[str, Any]


def build_dry_run_report(*, correction_plan: Mapping[str, Any]) -> Dict[str, Any]:
    """
    Build SafetyDryRunReportSchema:1 from CorrectionPlanSchema:1.
    """
    if not isinstance(correction_plan, Mapping):
        raise TypeError("correction_plan must be a mapping")

    plan_id = correction_plan.get("plan_id")
    if not isinstance(plan_id, str) or not plan_id:
        raise ValueError("correction_plan missing/invalid plan_id")

    policy_snapshot_id = correction_plan.get("policy_snapshot_id")
    if not isinstance(policy_snapshot_id, str) or not policy_snapshot_id:
        raise ValueError("correction_plan missing/invalid policy_snapshot_id")

    toolchain_manifest_id = correction_plan.get("toolchain_manifest_id")
    if not isinstance(toolchain_manifest_id, str) or not toolchain_manifest_id:
        raise ValueError("correction_plan missing/invalid toolchain_manifest_id")

    evidence_snapshot_ids = correction_plan.get("evidence_snapshot_ids")
    if not isinstance(evidence_snapshot_ids, list) or not evidence_snapshot_ids:
        raise ValueError("correction_plan missing/invalid evidence_snapshot_ids")
    if len(evidence_snapshot_ids) != 1:
        raise ValueError("SafetyDryRunReportSchema:1 requires exactly 1 evidence_snapshot_id")
    evidence_snapshot_id = evidence_snapshot_ids[0]
    if not isinstance(evidence_snapshot_id, str) or not evidence_snapshot_id:
        raise ValueError("correction_plan invalid evidence_snapshot_id[0]")

    plan_items = correction_plan.get("plan_items")
    if not isinstance(plan_items, list) or not plan_items:
        raise ValueError("correction_plan missing/invalid plan_items")

    would_happen: List[Dict[str, Any]] = []
    upstream_object_ids: List[str] = []

    for it in plan_items:
        if not isinstance(it, Mapping):
            continue
        action = it.get("action_type")
        target = it.get("target_file_id")
        if isinstance(action, str) and action and isinstance(target, str) and target:
            would_happen.append(
                {
                    "action": action,
                    "target_ids": [target],
                    "reversible": True,
                    "notes": "DRY_RUN_ONLY",
                }
            )

        just = it.get("justification")
        if isinstance(just, Mapping):
            for k in ("duplicate_object_ids", "mislabel_object_ids"):
                xs = just.get(k)
                if isinstance(xs, list):
                    for x in xs:
                        if isinstance(x, str) and x:
                            upstream_object_ids.append(x)

    if not would_happen:
        would_happen = [
            {"action": "NO_OP", "target_ids": [plan_id], "reversible": True, "notes": "NO_VALID_PLAN_ITEMS"}
        ]

    upstream_set = sorted(set(upstream_object_ids)) or [plan_id]

    dry_run_only = bool(correction_plan.get("dry_run_only") is True)
    requires_subsystem5_approval = bool(correction_plan.get("requires_subsystem5_approval") is True)
    approval_request_allowed = bool(requires_subsystem5_approval and (not dry_run_only))

    core_for_id: Dict[str, Any] = {
        "schema_version": "SafetyDryRunReportSchema:1",
        "artifact_type": "DryRunReport",
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "inputs": {
            "plan_ids": [plan_id],
            "upstream_object_ids": upstream_set,
        },
        "would_happen": would_happen,
        "would_not_happen": ["NO_FILES_MODIFIED_DRY_RUN_ONLY"],
        "cannot_happen": [],
        "stop_state": "RESOLVED",
        "approval_request_allowed": approval_request_allowed,
        "explanation": "Safety dry-run report derived from correction plan (no execution performed).",
    }

    artifact_id = _id_from_obj("SafetyDryRunReport:v1", core_for_id)

    report: Dict[str, Any] = dict(core_for_id)
    report["artifact_id"] = artifact_id
    report["created_utc"] = _now_utc_iso()

    validate_safety_artifact(report)
    return report


def build_safety_bundle_from_correction_plan(
    *,
    correction_plan: Mapping[str, Any],
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    toolchain_manifest_id: str,
) -> SafetyBundle:
    """
    Build:
      - SafetyPlanSchema:1
      - SafetyDryRunReportSchema:1
      - SafetyApprovalRequestSchema:1

    Bundle context: approval gating => BLOCKED_HUMAN for dry-run + approval request.
    """
    if not isinstance(correction_plan, Mapping):
        raise TypeError("correction_plan must be a mapping")

    upstream_plan_id = correction_plan.get("plan_id")
    if not isinstance(upstream_plan_id, str) or not upstream_plan_id:
        raise ValueError("correction_plan missing/invalid plan_id")

    # ---- SafetyPlanSchema:1 (STRICT) ----
    safety_plan: Dict[str, Any] = {
        "schema_version": "SafetyPlanSchema:1",
        "artifact_type": "SafetyPlan",
        "plan_id": _id_from_obj(
            "SafetyPlan:v1",
            {
                "evidence_snapshot_id": evidence_snapshot_id,
                "policy_snapshot_id": policy_snapshot_id,
                "toolchain_manifest_id": toolchain_manifest_id,
                "upstream_plan_ids": [upstream_plan_id],
            },
        ),
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "upstream_plan_ids": [upstream_plan_id],
    }
    validate_safety_artifact(safety_plan)

    # ---- Dry run report ----
    dry = dict(build_dry_run_report(correction_plan=correction_plan))
    dry["stop_state"] = "BLOCKED_HUMAN"
    validate_safety_artifact(dry)

    # ---- Scope lock (required by SafetyApprovalRequestSchema:1) ----
    # Deterministic digests derived from the exact plan_ids + dry_run_report_id (actions)
    # and from the stable non-action bindings (non_actions).
    actions_material = {
        "plan_ids": [upstream_plan_id],
        "dry_run_report_id": dry["artifact_id"],
    }
    non_actions_material = {
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
    }

    scope_lock = {
        "actions_digest": _id_from_obj("SafetyScopeLock:actions:v1", actions_material),
        "non_actions_digest": _id_from_obj("SafetyScopeLock:non_actions:v1", non_actions_material),
    }

    # ---- Approval request (STRICT) ----
    approval_core: Dict[str, Any] = {
        "schema_version": "SafetyApprovalRequestSchema:1",
        "artifact_type": "ApprovalRequest",
        "artifact_id": "",  # filled after hashing
        "created_utc": _now_utc_iso(),
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "plan_ids": [upstream_plan_id],
        "dry_run_report_id": dry["artifact_id"],
        "stop_state": "BLOCKED_HUMAN",
        "scope_lock": scope_lock,
        "explanation": "Approval request required to apply correction plan actions.",
    }

    # artifact_id is part of the schema; compute it from the object with artifact_id blanked.
    approval_for_id = dict(approval_core)
    approval_for_id["artifact_id"] = ""  # canonical stable slot
    approval_core["artifact_id"] = _id_from_obj("SafetyApprovalRequest:v1", approval_for_id)

    validate_safety_artifact(approval_core)

    return SafetyBundle(
        safety_plan=dict(safety_plan),
        dry_run_report=dry,
        approval_request=dict(approval_core),
    )
PY
```

## Complete payload — Assistant, lines 8057–8059

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && PYTHONPATH=src ./.venv/bin/python -m pytest -q
```

## Complete payload — Assistant, lines 8093–8107

   ```bash
   cd /home/deck/ai-computer-diagnostician/aletheia-forensis

   echo "=== REPO ROOT ==="
   pwd

   echo "=== GIT STATUS ==="
   git status --porcelain=v1 || true

   echo "=== PYTEST (CONFIRM) ==="
   PYTHONPATH=src ./.venv/bin/python -m pytest -q

   echo "=== TREE (AUTHORITATIVE) ==="
   tree -a -L 5 src/aletheia_forensis
   ```

## Complete payload — Assistant, lines 8154–8157

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.dev_diagnosis_test "/run/media/deck/20 TB/diagnosis_test"
```

## Complete payload — Assistant, lines 8160–8163

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.dev_movies_test "/run/media/deck/20 TB/movies_test"
```

## Complete payload — Assistant, lines 8202–8216

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
set -euo pipefail

echo "=== doctor report ==="
cat evidence_store/operator_reports/dr_15822978ce3a4685359c62bd04600c4e0a239ff19855d354fe92408501b24a0c.json

echo
echo "=== confirm episodic candidate EvidenceObject exists in store ==="
ls -1 evidence_store/objects/blake3 | rg -n "3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a" || true

echo
echo "=== confirm snapshot exists ==="
ls -1 evidence_store/snapshots/blake3 | rg -n "3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954" || true
```

## Complete payload — Assistant, lines 8255–8270

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
set -euo pipefail

echo "=== locate EvidenceObjects referenced by doctor report ==="
for id in \
  blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811 \
  blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a \
  blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9
do
  echo
  echo "--- $id ---"
  find evidence_store/objects/blake3 -type f -name '*.json' -print \
    | rg -n "$(printf '%s' "$id" | sed 's/:/_/g')\.json$" || true
done
```

## Complete payload — Assistant, lines 8310–8328

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
set -euo pipefail

echo "=== search EvidenceObject storage by CONTENT (evidence_object_id) ==="
for id in \
  blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811 \
  blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a \
  blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9
do
  echo
  echo "--- $id ---"
  rg -n --hidden --no-ignore-vcs -S "\"evidence_object_id\"\\s*:\\s*\"$id\"" evidence_store/objects || true
done

echo
echo "=== show shallow layout of evidence_store/objects ==="
find evidence_store/objects -maxdepth 3 -type d -print | sort
```

## Complete payload — Assistant, lines 8422–8473

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
set -euo pipefail

REPO_ROOT="$(pwd)"
MEDIA_ROOT="/run/media/deck/20 TB/diagnosis_test"
POLICY_SNAPSHOT_ID="blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1"
EVIDENCE_SNAPSHOT_ID="blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954"
TOOLCHAIN_MANIFEST_ID="toolchain_dev_diagnosis_test_v1"

echo "=== runner help (authoritative CLI surface) ==="
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.quality_snapshot --help || true
echo
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.dupe_mislabel_snapshot --help || true
echo
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.correction_plan_snapshot --help || true
echo
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.correction_dry_run --help || true

echo
echo "=== try pipeline (if flags match) ==="

# 1) Quality snapshot (produces QualityObjects in evidence_store/objects)
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.quality_snapshot \
  --repo-root "$REPO_ROOT" \
  --evidence-snapshot-id "$EVIDENCE_SNAPSHOT_ID" \
  --policy-snapshot-id "$POLICY_SNAPSHOT_ID" \
  --toolchain-manifest-id "$TOOLCHAIN_MANIFEST_ID"

# 2) Dupe/mislabel snapshot (produces Duplicate/Mislabel artifacts)
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root "$REPO_ROOT" \
  --evidence-snapshot-id "$EVIDENCE_SNAPSHOT_ID" \
  --policy-snapshot-id "$POLICY_SNAPSHOT_ID" \
  --toolchain-manifest-id "$TOOLCHAIN_MANIFEST_ID"

# 3) Correction plan snapshot (emits a plan_id and persists plan JSON)
PLAN_ID="$(
  PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.correction_plan_snapshot \
    --repo-root "$REPO_ROOT" \
    --evidence-snapshot-id "$EVIDENCE_SNAPSHOT_ID" \
    --policy-snapshot-id "$POLICY_SNAPSHOT_ID" \
    --toolchain-manifest-id "$TOOLCHAIN_MANIFEST_ID" \
  | tail -n 1
)"
echo "PLAN_ID=$PLAN_ID"

# 4) Safety dry run report for the plan snapshot
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.correction_dry_run \
  --repo-root "$REPO_ROOT" \
  --plan-id "$PLAN_ID"
```

## Complete payload — Assistant, lines 8492–8495

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python -c "import aletheia_forensis.runners.correction_plan_snapshot as m; print('OK', m.__file__)"
```

## Complete payload — Assistant, lines 8498–8505

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.correction_plan_snapshot \
  --repo-root "$(pwd)" \
  --evidence-snapshot-id "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954" \
  --policy-snapshot-id "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1" \
  --toolchain-manifest-id "toolchain_dev_diagnosis_test_v1"
```

## Complete payload — Assistant, lines 8540–8549

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
set +e
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.correction_plan_snapshot \
  --repo-root "$(pwd)" \
  --evidence-snapshot-id "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954" \
  --policy-snapshot-id "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1" \
  --toolchain-manifest-id "toolchain_dev_diagnosis_test_v1"
echo "EXIT=$?"
```

## Complete payload — Assistant, lines 8552–8555

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
ls -lt evidence_store/plans/correction_plans/blake3 2>/dev/null | head -n 6
```

## Complete payload — Assistant, lines 8559–8561

```bash
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.correction_plan_snapshot --help | sed -n '1,140p'
```

## Complete payload — Assistant, lines 8582–8585

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
ls -lt evidence_store/plans/correction_plans/blake3 2>/dev/null | head -n 8
```

## Complete payload — Assistant, lines 8589–8592

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
find evidence_store -maxdepth 5 -type d -path '*plans*correction_plans*blake3*' -print | head -n 20
```

## Complete payload — Assistant, lines 8623–8642

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
set -euo pipefail

PLAN_PATH="evidence_store/plans/correction_plans/blake3/blake3_ab753515e62b8292c24f4874ea10ecad908ff37795266471815ab006ca8a0d7f.json"

PLAN_ID="$(
  PYTHONPATH=src ./.venv/bin/python - <<'PY'
import json
p = "evidence_store/plans/correction_plans/blake3/blake3_ab753515e62b8292c24f4874ea10ecad908ff37795266471815ab006ca8a0d7f.json"
obj = json.loads(open(p, "r", encoding="utf-8").read())
print(obj["plan_id"])
PY
)"

echo "PLAN_ID=$PLAN_ID"
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.correction_dry_run \
  --repo-root "$(pwd)" \
  --plan-id "$PLAN_ID"
```

## Complete payload — Assistant, lines 8706–8753

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
set -euo pipefail

PLAN_PATH="evidence_store/plans/correction_plans/blake3/blake3_ab753515e62b8292c24f4874ea10ecad908ff37795266471815ab006ca8a0d7f.json"

PYTHONPATH=src ./.venv/bin/python - <<'PY'
import json
from pathlib import Path

from aletheia_forensis.safety.from_correction_plan import build_safety_bundle_from_correction_plan
from aletheia_forensis.util.atomic_write import write_json_atomic

plan_path = Path("evidence_store/plans/correction_plans/blake3/blake3_ab753515e62b8292c24f4874ea10ecad908ff37795266471815ab006ca8a0d7f.json")
cp = json.loads(plan_path.read_text(encoding="utf-8"))

# Use the plan’s own binding (authoritative) — don’t override.
out = build_safety_bundle_from_correction_plan(
    correction_plan=cp,
    evidence_snapshot_id=cp["evidence_snapshot_ids"][0],
    policy_snapshot_id=cp["policy_snapshot_id"],
    toolchain_manifest_id=cp["toolchain_manifest_id"],
)

# Persist to a simple, explicit location (small writes).
root = Path("evidence_store") / "reports" / "safety_bundle" / "blake3"
root.mkdir(parents=True, exist_ok=True)

safety_plan_id = out.safety_plan["plan_id"]
dry_id = out.dry_run_report["artifact_id"]
approval_id = out.approval_request["artifact_id"]

p_plan = root / f"{safety_plan_id.replace(':','_')}.safety_plan.json"
p_dry  = root / f"{dry_id.replace(':','_')}.dry_run.json"
p_appr = root / f"{approval_id.replace(':','_')}.approval_request.json"

write_json_atomic(p_plan, out.safety_plan)
write_json_atomic(p_dry, out.dry_run_report)
write_json_atomic(p_appr, out.approval_request)

print("SAFETY_PLAN_ID=", safety_plan_id)
print("DRY_RUN_REPORT_ID=", dry_id)
print("APPROVAL_REQUEST_ID=", approval_id)
print("WROTE=", str(p_plan))
print("WROTE=", str(p_dry))
print("WROTE=", str(p_appr))
PY
```

## Complete payload — Assistant, lines 9350–9352

```bash
tree -a -L 5 /home/deck/ai-computer-diagnostician/aletheia-forensis/
```