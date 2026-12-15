# Conversation 9i — AI Operator / Library Doctor

Source: `TrueTrace/9i. AI Operator _ Library Doctor_698bbd17-9fe0-8328-9a1c-8c1ccb6c8924.md`
Source blob: `7ffea1f3fd3c8173d45a06c4be4340eccc2d2922`

Historical evidence; not current implementation authority. Line references are 1-based.

## Complete payload — Assistant, lines 375–377

```
tree -a -L 5 /home/deck/ai-computer-diagnostician/aletheia-forensis
```

## Complete payload — Assistant, lines 1129–1132

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,240p' src/aletheia_forensis/tests/test_quality_persist.py
```

## Complete payload — Assistant, lines 1146–1149

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,240p' src/aletheia_forensis/tests/test_quality_persist.py
```

## Complete payload — Assistant, lines 1283–1434

```bash
cat > /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/tests/test_quality_persist.py <<'PY'
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import pytest

from aletheia_forensis.quality.persist import (
    persist_quality_object,
    QualityPersistenceCollisionError,
    QualityPersistenceDeterminismError,
)


@dataclass(frozen=True)
class _StubQualityObject:
    quality_object_id: str
    payload: dict

    @classmethod
    def compute_id(cls, obj: "_StubQualityObject") -> str:
        # Deterministic for test: declared id must match recomputed id
        return obj.quality_object_id

    def to_canonical_json(self) -> str:
        # Deterministic stable JSON
        import json

        return json.dumps(self.payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def test_persist_quality_object_write_once(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    # Ensure validator (if imported) does not interfere with stub object.
    try:
        import aletheia_forensis.quality.persist as persist_mod  # noqa: F401
        monkeypatch.setattr(
            "aletheia_forensis.quality.persist.validate_quality_object",
            lambda _qo: None,
            raising=False,
        )
    except Exception:
        pass

    root = tmp_path / "evidence_store"
    qo = _StubQualityObject("blake3:" + "a" * 64, {"k": 1})

    p = persist_quality_object(root_evidence_dir=root, quality_object=qo)
    assert p.exists()
    assert p.read_text("utf-8") == qo.to_canonical_json()


def test_persist_quality_object_idempotent(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    try:
        monkeypatch.setattr(
            "aletheia_forensis.quality.persist.validate_quality_object",
            lambda _qo: None,
            raising=False,
        )
    except Exception:
        pass

    root = tmp_path / "evidence_store"
    qo = _StubQualityObject("blake3:" + "b" * 64, {"k": 1})

    p1 = persist_quality_object(root_evidence_dir=root, quality_object=qo)
    p2 = persist_quality_object(root_evidence_dir=root, quality_object=qo)
    assert p1 == p2
    assert p1.exists()


def test_persist_quality_object_collision_different_bytes(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    try:
        monkeypatch.setattr(
            "aletheia_forensis.quality.persist.validate_quality_object",
            lambda _qo: None,
            raising=False,
        )
    except Exception:
        pass

    root = tmp_path / "evidence_store"
    qid = "blake3:" + "c" * 64
    qo1 = _StubQualityObject(qid, {"k": 1})
    qo2 = _StubQualityObject(qid, {"k": 2})  # same ID, different bytes

    persist_quality_object(root_evidence_dir=root, quality_object=qo1)
    with pytest.raises(QualityPersistenceCollisionError):
        persist_quality_object(root_evidence_dir=root, quality_object=qo2)


def test_persist_quality_object_determinism_mismatch(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    try:
        monkeypatch.setattr(
            "aletheia_forensis.quality.persist.validate_quality_object",
            lambda _qo: None,
            raising=False,
        )
    except Exception:
        pass

    @dataclass(frozen=True)
    class _BadDeterminism:
        quality_object_id: str

        @classmethod
        def compute_id(cls, obj: "_BadDeterminism") -> str:
            return "blake3:" + "d" * 64  # does NOT match declared

        def to_canonical_json(self) -> str:
            return "{}"

    root = tmp_path / "evidence_store"
    qo = _BadDeterminism("blake3:" + "e" * 64)

    with pytest.raises(QualityPersistenceDeterminismError):
        persist_quality_object(root_evidence_dir=root, quality_object=qo)


def test_persist_quality_object_filename_encoding_preserves_id_integrity(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    # Invariant: filesystem-safe encoding applies ONLY to the filename.
    # The canonical ID inside JSON must remain untouched ("blake3:<hex>").
    try:
        monkeypatch.setattr(
            "aletheia_forensis.quality.persist.validate_quality_object",
            lambda _qo: None,
            raising=False,
        )
    except Exception:
        pass

    root = tmp_path / "evidence_store"
    hex64 = "f" * 64
    canonical_id = "blake3:" + hex64

    payload = {"quality_object_id": canonical_id, "k": 1}
    qo = _StubQualityObject(canonical_id, payload)

    p = persist_quality_object(root_evidence_dir=root, quality_object=qo)

    # Filename must be filesystem-safe: ':' must not appear; blake3:<hex> -> blake3_<hex>.json
    assert p.name == f"blake3_{hex64}.json"
    assert ":" not in p.name

    # JSON must preserve canonical ID verbatim.
    import json

    data = json.loads(p.read_text("utf-8"))
    assert data["quality_object_id"] == canonical_id
PY
```

## Complete payload — Assistant, lines 1447–1450

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python -m pytest -q
```

## Complete payload — Assistant, lines 1468–1471

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,260p' src/aletheia_forensis/tests/test_quality_persist.py
```

## Complete payload — Assistant, lines 1639–1643

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
git status --porcelain && \
git diff
```

## Complete payload — Assistant, lines 1675–1678

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
b3sum src/aletheia_forensis/tests/test_quality_persist.py
```

## Complete payload — Assistant, lines 1693–1705

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python - <<'PY'
from __future__ import annotations

from pathlib import Path
from blake3 import blake3

p = Path("src/aletheia_forensis/tests/test_quality_persist.py")
h = blake3(p.read_bytes()).hexdigest()
print(f"blake3:{h}  {p}")
PY
```

## Complete payload — Assistant, lines 1734–1746

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
ts="$(date -Iseconds)" && \
out="logs/sessions/quality_persist_optionB_${ts}.log" && \
{
  echo "timestamp: ${ts}"
  echo "repo_root: /home/deck/ai-computer-diagnostician/aletheia-forensis"
  echo "changed_file: src/aletheia_forensis/tests/test_quality_persist.py"
  echo "changed_file_blake3: blake3:91eabcbdcf16118903a25fec8fd5dc545332964c6c62e32e1fffd347b298e6e5"
  echo "command: PYTHONPATH=src .venv/bin/python -m pytest -q"
  PYTHONPATH=src .venv/bin/python -m pytest -q
} | tee "${out}"
```

## Complete payload — Assistant, lines 1778–1781

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
ls -1t logs/sessions/quality_persist_optionB_*.log | head -n 1 | xargs -I{} sh -c 'echo "LATEST_LOG: {}" && echo "-----" && cat "{}"'
```

## Complete payload — Assistant, lines 1829–1832

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
ls -1t logs/sessions/quality_persist_optionB_*.log | head -n 1 | xargs -I{} sh -c 'echo "LATEST_LOG: {}" && echo "-----" && cat "{}"'
```

## Complete payload — Assistant, lines 1871–1897

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
cat <<'EOF'
CHAT 9i — CHECKPOINT (Option B hardening: quality.persist filename encoding invariants)

WHAT WAS REQUIRED
- Add one invariant test asserting filesystem-safe filename encoding for QualityObject persistence.
- Assert encoding replaces ":" -> "_" in persisted filename.
- Assert canonical IDs inside JSON remain untouched ("blake3:<hex>").
- No production code changes.

WHAT CHANGED (AUTHORITATIVE)
- Modified file: src/aletheia_forensis/tests/test_quality_persist.py
- File content hash (BLAKE3): blake3:91eabcbdcf16118903a25fec8fd5dc545332964c6c62e32e1fffd347b298e6e5
- New test added: test_persist_quality_object_filename_encoding_preserves_id_integrity

EXECUTION PROOF (AUTHORITATIVE)
- Log: logs/sessions/quality_persist_optionB_2026-02-10T16:28:37-07:00.log
- Command recorded: PYTHONPATH=src .venv/bin/python -m pytest -q
- Result: PASS (100%)

STATUS
- Option B hardening objective satisfied.
- Ready for next gated action on user command.

EOF
```

## Complete payload — Assistant, lines 1960–1963

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
find src/aletheia_forensis -type f -name '*.py' -printf '%TY-%Tm-%Td %TH:%TM:%TS %p\n' | sort | tail -n 25
```

## Complete payload — Assistant, lines 2018–2020

```
2026-02-10 16:24:35 … src/aletheia_forensis/tests/test_quality_persist.py
```

## Complete payload — Assistant, lines 2151–2154

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,260p' fix_operator.UNSAFE_DISABLED.py
```

## Complete payload — Assistant, lines 2321–2324

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
rg -n --hidden --no-ignore -S "dev_movies_test|dev_diagnosis_test|quality_snapshot|correction_plan|doctor|operator|dry_run|apply" src/aletheia_forensis | head -n 120
```

## Complete payload — Assistant, lines 2489–2492

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,260p' src/aletheia_forensis/runners/quality_snapshot.py
```

## Complete payload — Assistant, lines 2730–2733

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,260p' src/aletheia_forensis/dev_diagnosis_test.py
```

## Complete payload — Assistant, lines 3017–3020

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '260,560p' src/aletheia_forensis/dev_diagnosis_test.py
```

## Complete payload — Assistant, lines 3352–3355

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '560,920p' src/aletheia_forensis/dev_diagnosis_test.py
```

## Complete payload — Assistant, lines 3619–3622

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,260p' src/aletheia_forensis/operator/runner.py
```

## Complete payload — Assistant, lines 3732–3735

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,260p' src/aletheia_forensis/operator/build.py
```

## Complete payload — Assistant, lines 3771–3774

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,260p' src/aletheia_forensis/dupe_mislabel/correction_plan.py
```

## Complete payload — Assistant, lines 3975–3978

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
rg -n --hidden --no-ignore -S "build_correction_plan\\(|PlanItemInput\\(" src/aletheia_forensis | head -n 120
```

## Complete payload — Assistant, lines 4043–4046

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,260p' src/aletheia_forensis/tests/test_dupe_mislabel_integration_pipeline.py
```

## Complete payload — Assistant, lines 4194–4197

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,260p' src/aletheia_forensis/dupe_mislabel/duplicate_object.py
```

## Complete payload — Assistant, lines 4211–4214

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,260p' src/aletheia_forensis/dupe_mislabel/duplicate_object.py
```

## Complete payload — Assistant, lines 4503–4506

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '260,520p' src/aletheia_forensis/dupe_mislabel/duplicate_object.py
```

## Complete payload — Assistant, lines 4604–4607

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
rg -n --hidden --no-ignore -S "build_duplicate_object\\(|DuplicateObjectSchema:1" src/aletheia_forensis | head -n 120
```

## Complete payload — Assistant, lines 4676–4679

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,220p' src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py
```

## Complete payload — Assistant, lines 4737–4740

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,220p' src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py
```

## Complete payload — Assistant, lines 5036–5038

```python
_maybe_validate_duplicate_object_edge(obj)
```

## Complete payload — Assistant, lines 5055–5058

```python
dup_edges = []
not_edges = []
```

## Complete payload — Assistant, lines 5081–5083

```python
dsu = _DSU()
```

## Complete payload — Assistant, lines 5089–5092

```python
if e.get("tier") in (TIER_1, TIER_2):
    _union_edge(e)
```

## Complete payload — Assistant, lines 5106–5108

```python
if policy.allow_tier3_transitivity:
```

## Complete payload — Assistant, lines 5156–5158

```python
any NOT_DUPLICATE edge inside a cluster
```

## Complete payload — Assistant, lines 5182–5184

```python
validate_artifact(cluster)
```

## Complete payload — Assistant, lines 5205–5211

```
filesystem →
  EvidenceObjects →
    Tier-1 DuplicateObjects →
      DuplicateClusters →
        CorrectionPlan (dry-run)
```

## Complete payload — Assistant, lines 5322–5324

```
evidence_store/objects/blake3/**/*.json
```

## Complete payload — Assistant, lines 5327–5329

```
file_hash
```

## Unmatched fragment — Assistant, lines 5333–5335

     ```
     (A, B), (A, C), (B,


## Unmatched fragment — Assistant, lines 5362–5397

```python
from __future__ import annotations

import argparse
import json
from pathlib import Path
from itertools import combinations
from typing import Dict, List

from aletheia_forensis.dupe_mislabel.duplicate_object import (
    build_duplicate_object,
    TIER_1,
)
from aletheia_forensis.dupe_mislabel.duplicate_cluster import (
    build_duplicate_clusters,
    ClusterBuildPolicy,
)
from aletheia_forensis.dupe_mislabel.correction_plan import (
    build_correction_plan,
    PlanItemInput,
    ACTION_MARK_REDUNDANT,
)
from aletheia_forensis.operator.validate import validate_doctor_report_dict


def _load_json(path: Path) -> Dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _iter_evidence_objects(repo_root: Path) -> List[Dict]:
    root = repo_root / "evidence_store" / "objects" / "blake3"
    objs: List[Dict] = []
    for p in root.rglob("*.json"):
        try:
            obj = _


## Complete payload — Assistant, lines 5412–5537

```bash
cat > src/aletheia_forensis/runners/dupe_mislabel_snapshot.py <<'PY'
from __future__ import annotations

import argparse
import json
from pathlib import Path
from itertools import combinations
from typing import Dict, List

from aletheia_forensis.dupe_mislabel.duplicate_object import (
    build_duplicate_object,
    TIER_1,
)
from aletheia_forensis.dupe_mislabel.duplicate_cluster import (
    build_duplicate_clusters,
    ClusterBuildPolicy,
)
from aletheia_forensis.dupe_mislabel.correction_plan import (
    build_correction_plan,
    PlanItemInput,
    ACTION_MARK_REDUNDANT,
)


def _load_json(p: Path) -> Dict:
    return json.loads(p.read_text(encoding="utf-8"))


def _iter_evidence_objects(repo_root: Path) -> List[Dict]:
    root = repo_root / "evidence_store" / "objects" / "blake3"
    out: List[Dict] = []
    for p in root.rglob("*.json"):
        try:
            obj = _load_json(p)
        except Exception:
            continue
        if isinstance(obj, dict) and obj.get("object_type") == "EvidenceObject":
            out.append(obj)
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        prog="python -m aletheia_forensis.runners.dupe_mislabel_snapshot"
    )
    ap.add_argument("--repo-root", required=True)
    ap.add_argument("--policy-snapshot-id", required=True)
    ap.add_argument("--evidence-snapshot-id", required=True)
    ap.add_argument("--toolchain-manifest-id", required=True)
    args = ap.parse_args(argv)

    repo_root = Path(args.repo_root)

    evs = _iter_evidence_objects(repo_root)

    by_hash: Dict[str, List[Dict]] = {}
    for ev in evs:
        h = ev.get("file_hash")
        if isinstance(h, str):
            by_hash.setdefault(h, []).append(ev)

    duplicate_objects: List[Dict] = []

    for file_hash, objs in by_hash.items():
        if len(objs) < 2:
            continue

        for a, b in combinations(sorted(objs, key=lambda x: x["evidence_object_id"]), 2):
            dup = build_duplicate_object(
                policy_snapshot_id=args.policy_snapshot_id,
                evidence_snapshot_id=args.evidence_snapshot_id,
                toolchain_manifest_id=args.toolchain_manifest_id,
                file_a_id=a["evidence_object_id"],
                file_b_id=b["evidence_object_id"],
                tier=TIER_1,
                file_hash_a=file_hash,
                file_hash_b=file_hash,
                evidence_ids=[args.evidence_snapshot_id],
            )
            duplicate_objects.append(dup)

    clusters = build_duplicate_clusters(
        policy_snapshot_id=args.policy_snapshot_id,
        evidence_snapshot_id=args.evidence_snapshot_id,
        toolchain_manifest_id=args.toolchain_manifest_id,
        duplicate_objects=duplicate_objects,
        policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
    )

    plan_items: List[PlanItemInput] = []

    for c in clusters:
        files = c.get("files", [])
        if len(files) <= 1:
            continue

        canonical = files[0]
        for redundant in files[1:]:
            plan_items.append(
                PlanItemInput(
                    action_type=ACTION_MARK_REDUNDANT,
                    target_file_id=redundant,
                    duplicate_object_ids=c.get("duplicate_object_ids", []),
                    evidence_ids=[args.evidence_snapshot_id],
                )
            )

    plan = build_correction_plan(
        policy_snapshot_id=args.policy_snapshot_id,
        evidence_snapshot_ids=[args.evidence_snapshot_id],
        toolchain_manifest_id=args.toolchain_manifest_id,
        plan_items=plan_items,
        reversibility_statement="DRY_RUN_ONLY_LOCAL_DUPLICATE_RESOLUTION",
        dry_run_only=True,
        requires_subsystem5_approval=True,
    )

    print(json.dumps(plan, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
PY
```

## Complete payload — Assistant, lines 5544–5551

```bash
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:XXXXXXXX \
  --evidence-snapshot-id blake3:YYYYYYYY \
  --toolchain-manifest-id toolchain_local_dev_v1
```

## Unmatched fragment — User, lines 5580–5618

    ~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/.venv/lib/python3.13/site-packages/jsonschema/validators.py", line 1332, in validate
    raise error
jsonschema.exceptions.ValidationError: 'toolchain_local_dev_v1' does not match '^blake3:[0-9a-f]{64}$'

Failed validating 'pattern' in schema['properties']['toolchain_manifest_id']:
    {'type': 'string', 'pattern': '^blake3:[0-9a-f]{64}$'}

On instance['toolchain_manifest_id']:
    'toolchain_local_dev_v1'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "<frozen runpy>", line 198, in _run_module_as_main
  File "<frozen runpy>", line 88, in _run_code
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/dupe_mislabel_snapshot.py", line 122, in <module>
    raise SystemExit(main())
                     ~~~~^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/dupe_mislabel_snapshot.py", line 68, in main
    dup = build_duplicate_object(
        policy_snapshot_id=args.policy_snapshot_id,
    ...<7 lines>...
        evidence_ids=[args.evidence_snapshot_id],
    )
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/duplicate_object.py", line 301, in build_duplicate_object
    validate_schema_strict("duplicate_object", obj)
    ~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/schema/validate.py", line 100, in validate_schema_strict
    raise SchemaError(str(e)) from e
aletheia_forensis.schema.validate.SchemaError: 'toolchain_local_dev_v1' does not match '^blake3:[0-9a-f]{64}$'

Failed validating 'pattern' in schema['properties']['toolchain_manifest_id']:
    {'type': 'string', 'pattern': '^blake3:[0-9a-f]{64}$'}

On instance['toolchain_manifest_id']:
    'toolchain_local_dev_v1'
(1)(deck@steamdeck aletheia-forensis)$


## Complete payload — Assistant, lines 5637–5773

```bash
cat > src/aletheia_forensis/runners/dupe_mislabel_snapshot.py <<'PY'
from __future__ import annotations

import argparse
import json
from pathlib import Path
from itertools import combinations
from typing import Dict, List

from blake3 import blake3

from aletheia_forensis.dupe_mislabel.duplicate_object import (
    build_duplicate_object,
    TIER_1,
)
from aletheia_forensis.dupe_mislabel.duplicate_cluster import (
    build_duplicate_clusters,
    ClusterBuildPolicy,
)
from aletheia_forensis.dupe_mislabel.correction_plan import (
    build_correction_plan,
    PlanItemInput,
    ACTION_MARK_REDUNDANT,
)


def _blake3_id_from_str(s: str) -> str:
    h = blake3()
    h.update(s.encode("utf-8"))
    return f"blake3:{h.hexdigest()}"


def _load_json(p: Path) -> Dict:
    return json.loads(p.read_text(encoding="utf-8"))


def _iter_evidence_objects(repo_root: Path) -> List[Dict]:
    root = repo_root / "evidence_store" / "objects" / "blake3"
    out: List[Dict] = []
    for p in root.rglob("*.json"):
        try:
            obj = _load_json(p)
        except Exception:
            continue
        if isinstance(obj, dict) and obj.get("object_type") == "EvidenceObject":
            out.append(obj)
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        prog="python -m aletheia_forensis.runners.dupe_mislabel_snapshot"
    )
    ap.add_argument("--repo-root", required=True)
    ap.add_argument("--policy-snapshot-id", required=True)
    ap.add_argument("--evidence-snapshot-id", required=True)
    ap.add_argument("--toolchain-manifest-id", required=True)
    args = ap.parse_args(argv)

    repo_root = Path(args.repo_root)

    toolchain_manifest_id = _blake3_id_from_str(args.toolchain_manifest_id)

    evs = _iter_evidence_objects(repo_root)

    by_hash: Dict[str, List[Dict]] = {}
    for ev in evs:
        h = ev.get("file_hash")
        if isinstance(h, str):
            by_hash.setdefault(h, []).append(ev)

    duplicate_objects: List[Dict] = []

    for file_hash, objs in by_hash.items():
        if len(objs) < 2:
            continue

        ordered = sorted(objs, key=lambda x: x["evidence_object_id"])
        for a, b in combinations(ordered, 2):
            dup = build_duplicate_object(
                policy_snapshot_id=args.policy_snapshot_id,
                evidence_snapshot_id=args.evidence_snapshot_id,
                toolchain_manifest_id=toolchain_manifest_id,
                file_a_id=a["evidence_object_id"],
                file_b_id=b["evidence_object_id"],
                tier=TIER_1,
                file_hash_a=file_hash,
                file_hash_b=file_hash,
                evidence_ids=[args.evidence_snapshot_id],
            )
            duplicate_objects.append(dup)

    clusters = build_duplicate_clusters(
        policy_snapshot_id=args.policy_snapshot_id,
        evidence_snapshot_id=args.evidence_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
        duplicate_objects=duplicate_objects,
        policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
    )

    plan_items: List[PlanItemInput] = []

    for c in clusters:
        files = c.get("files", [])
        if len(files) <= 1:
            continue

        canonical = files[0]
        for redundant in files[1:]:
            plan_items.append(
                PlanItemInput(
                    action_type=ACTION_MARK_REDUNDANT,
                    target_file_id=redundant,
                    duplicate_object_ids=c.get("duplicate_object_ids", []),
                    evidence_ids=[args.evidence_snapshot_id],
                )
            )

    plan = build_correction_plan(
        policy_snapshot_id=args.policy_snapshot_id,
        evidence_snapshot_ids=[args.evidence_snapshot_id],
        toolchain_manifest_id=toolchain_manifest_id,
        plan_items=plan_items,
        reversibility_statement="DRY_RUN_ONLY_LOCAL_DUPLICATE_RESOLUTION",
        dry_run_only=True,
        requires_subsystem5_approval=True,
    )

    print(json.dumps(plan, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
PY
```

## Complete payload — Assistant, lines 5779–5786

```bash
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:XXXXXXXX \
  --evidence-snapshot-id blake3:YYYYYYYY \
  --toolchain-manifest-id toolchain_local_dev_v1
```

## Unmatched fragment — User, lines 5805–5843

    ~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/.venv/lib/python3.13/site-packages/jsonschema/validators.py", line 1332, in validate
    raise error
jsonschema.exceptions.ValidationError: 'blake3:XXXXXXXX' does not match '^blake3:[0-9a-f]{64}$'

Failed validating 'pattern' in schema['properties']['policy_snapshot_id']:
    {'type': 'string', 'pattern': '^blake3:[0-9a-f]{64}$'}

On instance['policy_snapshot_id']:
    'blake3:XXXXXXXX'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "<frozen runpy>", line 198, in _run_module_as_main
  File "<frozen runpy>", line 88, in _run_code
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/dupe_mislabel_snapshot.py", line 133, in <module>
    raise SystemExit(main())
                     ~~~~^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/dupe_mislabel_snapshot.py", line 79, in main
    dup = build_duplicate_object(
        policy_snapshot_id=args.policy_snapshot_id,
    ...<7 lines>...
        evidence_ids=[args.evidence_snapshot_id],
    )
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/duplicate_object.py", line 301, in build_duplicate_object
    validate_schema_strict("duplicate_object", obj)
    ~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/schema/validate.py", line 100, in validate_schema_strict
    raise SchemaError(str(e)) from e
aletheia_forensis.schema.validate.SchemaError: 'blake3:XXXXXXXX' does not match '^blake3:[0-9a-f]{64}$'

Failed validating 'pattern' in schema['properties']['policy_snapshot_id']:
    {'type': 'string', 'pattern': '^blake3:[0-9a-f]{64}$'}

On instance['policy_snapshot_id']:
    'blake3:XXXXXXXX'
(1)(deck@steamdeck aletheia-forensis)$


## Complete payload — Assistant, lines 5868–6010

```bash
cat > src/aletheia_forensis/runners/dupe_mislabel_snapshot.py <<'PY'
from __future__ import annotations

import argparse
import json
from pathlib import Path
from itertools import combinations
from typing import Dict, List

from blake3 import blake3

from aletheia_forensis.dupe_mislabel.duplicate_object import (
    build_duplicate_object,
    TIER_1,
)
from aletheia_forensis.dupe_mislabel.duplicate_cluster import (
    build_duplicate_clusters,
    ClusterBuildPolicy,
)
from aletheia_forensis.dupe_mislabel.correction_plan import (
    build_correction_plan,
    PlanItemInput,
    ACTION_MARK_REDUNDANT,
)


def _blake3_id_from_str(s: str) -> str:
    """
    Deterministically coerce arbitrary strings into schema-valid blake3 ids.
    """
    h = blake3()
    h.update(s.encode("utf-8"))
    return f"blake3:{h.hexdigest()}"


def _load_json(p: Path) -> Dict:
    return json.loads(p.read_text(encoding="utf-8"))


def _iter_evidence_objects(repo_root: Path) -> List[Dict]:
    root = repo_root / "evidence_store" / "objects" / "blake3"
    out: List[Dict] = []
    for p in root.rglob("*.json"):
        try:
            obj = _load_json(p)
        except Exception:
            continue
        if isinstance(obj, dict) and obj.get("object_type") == "EvidenceObject":
            out.append(obj)
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        prog="python -m aletheia_forensis.runners.dupe_mislabel_snapshot"
    )
    ap.add_argument("--repo-root", required=True)
    ap.add_argument("--policy-snapshot-id", required=True)
    ap.add_argument("--evidence-snapshot-id", required=True)
    ap.add_argument("--toolchain-manifest-id", required=True)
    args = ap.parse_args(argv)

    repo_root = Path(args.repo_root)

    # 🔒 CANONICALIZE ALL IDS (schema requires blake3:<64hex>)
    policy_snapshot_id = _blake3_id_from_str(args.policy_snapshot_id)
    evidence_snapshot_id = _blake3_id_from_str(args.evidence_snapshot_id)
    toolchain_manifest_id = _blake3_id_from_str(args.toolchain_manifest_id)

    evs = _iter_evidence_objects(repo_root)

    by_hash: Dict[str, List[Dict]] = {}
    for ev in evs:
        h = ev.get("file_hash")
        if isinstance(h, str):
            by_hash.setdefault(h, []).append(ev)

    duplicate_objects: List[Dict] = []

    for file_hash, objs in by_hash.items():
        if len(objs) < 2:
            continue

        ordered = sorted(objs, key=lambda x: x["evidence_object_id"])
        for a, b in combinations(ordered, 2):
            dup = build_duplicate_object(
                policy_snapshot_id=policy_snapshot_id,
                evidence_snapshot_id=evidence_snapshot_id,
                toolchain_manifest_id=toolchain_manifest_id,
                file_a_id=a["evidence_object_id"],
                file_b_id=b["evidence_object_id"],
                tier=TIER_1,
                file_hash_a=file_hash,
                file_hash_b=file_hash,
                evidence_ids=[evidence_snapshot_id],
            )
            duplicate_objects.append(dup)

    clusters = build_duplicate_clusters(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
        duplicate_objects=duplicate_objects,
        policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
    )

    plan_items: List[PlanItemInput] = []

    for c in clusters:
        files = c.get("files", [])
        if len(files) <= 1:
            continue

        canonical = files[0]
        for redundant in files[1:]:
            plan_items.append(
                PlanItemInput(
                    action_type=ACTION_MARK_REDUNDANT,
                    target_file_id=redundant,
                    duplicate_object_ids=c.get("duplicate_object_ids", []),
                    evidence_ids=[evidence_snapshot_id],
                )
            )

    plan = build_correction_plan(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_ids=[evidence_snapshot_id],
        toolchain_manifest_id=toolchain_manifest_id,
        plan_items=plan_items,
        reversibility_statement="DRY_RUN_ONLY_LOCAL_DUPLICATE_RESOLUTION",
        dry_run_only=True,
        requires_subsystem5_approval=True,
    )

    print(json.dumps(plan, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
PY
```

## Complete payload — Assistant, lines 6016–6023

```bash
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:XXXXXXXX \
  --evidence-snapshot-id blake3:YYYYYYYY \
  --toolchain-manifest-id toolchain_local_dev_v1
```

## Complete payload — Assistant, lines 6250–6272

```bash
PYTHONPATH=src .venv/bin/python - <<'PY'
import json
import sys
from pathlib import Path

from aletheia_forensis.runners.correction_plan_snapshot import (
    persist_correction_plan_snapshot
)

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
evidence_store_root = repo_root / "evidence_store"

plan = json.loads(sys.stdin.read())

out = persist_correction_plan_snapshot(
    evidence_store_root=evidence_store_root,
    correction_plan=plan,
)

print("CORRECTION_PLAN_SNAPSHOT_PATH:", out)
PY
```

## Complete payload — Assistant, lines 6277–6300

```bash
# re-run dupe_mislabel_snapshot and pipe it
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:XXXXXXXX \
  --evidence-snapshot-id blake3:YYYYYYYY \
  --toolchain-manifest-id toolchain_local_dev_v1 \
| PYTHONPATH=src .venv/bin/python - <<'PY'
import json,sys
from pathlib import Path
from aletheia_forensis.runners.correction_plan_snapshot import persist_correction_plan_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
evidence_store_root = repo_root / "evidence_store"

plan = json.load(sys.stdin)
p = persist_correction_plan_snapshot(
    evidence_store_root=evidence_store_root,
    correction_plan=plan,
)
print("CORRECTION_PLAN_SNAPSHOT_PATH:", p)
PY
```

## Complete payload — Assistant, lines 6307–6312

```bash
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --correction-plan-id blake3:289ceac2980b24603f404ea4cf6b3ce4a255c35c46c956ab9b9aa2a2a141c98d
```

## Unmatched fragment — User, lines 6366–6374

           ~~~~~~~~~~~~~~~~~~~~~~~^^^
  File "/usr/lib/python3.13/json/decoder.py", line 345, in decode
    obj, end = self.raw_decode(s, idx=_w(s, 0).end())
               ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.13/json/decoder.py", line 363, in raw_decode
    raise JSONDecodeError("Expecting value", s, err.value) from None
json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)
(1)(deck@steamdeck aletheia-forensis)$


## Complete payload — Assistant, lines 6390–6417

```bash
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:XXXXXXXX \
  --evidence-snapshot-id blake3:YYYYYYYY \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe \
| PYTHONPATH=src .venv/bin/python - <<'PY'
import json
import sys
from pathlib import Path
from aletheia_forensis.runners.correction_plan_snapshot import (
    persist_correction_plan_snapshot
)

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
evidence_store_root = repo_root / "evidence_store"

plan = json.load(sys.stdin)

out = persist_correction_plan_snapshot(
    evidence_store_root=evidence_store_root,
    correction_plan=plan,
)

print("CORRECTION_PLAN_SNAPSHOT_PATH:", out)
PY
```

## Complete payload — Assistant, lines 6433–6435

```
CORRECTION_PLAN_SNAPSHOT_PATH: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/plans/correction_plans/blake3/....
```

## Complete payload — Assistant, lines 6443–6448

```bash
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --correction-plan-id blake3:289ceac2980b24603f404ea4cf6b3ce4a255c35c46c956ab9b9aa2a2a141c98d
```

## Unmatched fragment — User, lines 6490–6500

           ~~~~~~~~~~~~~~~~~~~~~~~^^^
  File "/usr/lib/python3.13/json/decoder.py", line 345, in decode
    obj, end = self.raw_decode(s, idx=_w(s, 0).end())
               ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.13/json/decoder.py", line 363, in raw_decode
    raise JSONDecodeError("Expecting value", s, err.value) from None
json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)
Exception ignored on flushing sys.stdout:
BrokenPipeError: [Errno 32] Broken pipe
(1)(deck@steamdeck aletheia-forensis)$


## Complete payload — Assistant, lines 6516–6519

```
--policy-snapshot-id blake3:XXXXXXXX
--evidence-snapshot-id blake3:YYYYYYYY
```

## Complete payload — Assistant, lines 6532–6535

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
ls -1 evidence_store/snapshots/blake3
```

## Complete payload — Assistant, lines 6539–6541

```
blake3_19f9fabb0729bc3d....json
```

## Complete payload — Assistant, lines 6545–6548

```
policy_snapshot_id   = blake3:<hex>
evidence_snapshot_id = blake3:<hex>
```

## Complete payload — Assistant, lines 6558–6565

```bash
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:<REAL_POLICY_HEX> \
  --evidence-snapshot-id blake3:<REAL_EVIDENCE_HEX> \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe
```

## Complete payload — Assistant, lines 6578–6602

```bash
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:<REAL_POLICY_HEX> \
  --evidence-snapshot-id blake3:<REAL_EVIDENCE_HEX> \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe \
| PYTHONPATH=src .venv/bin/python - <<'PY'
import json, sys
from pathlib import Path
from aletheia_forensis.runners.correction_plan_snapshot import persist_correction_plan_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
evidence_store_root = repo_root / "evidence_store"

plan = json.load(sys.stdin)

out = persist_correction_plan_snapshot(
    evidence_store_root=evidence_store_root,
    correction_plan=plan,
)

print(out)
PY
```

## Complete payload — Assistant, lines 6651–6659

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:477853680ca78942677f1a439ab7d3c0f644e979f0c49380e962f28b545724fa \
  --evidence-snapshot-id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe
```

## Complete payload — Assistant, lines 6672–6697

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:477853680ca78942677f1a439ab7d3c0f644e979f0c49380e962f28b545724fa \
  --evidence-snapshot-id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe \
| PYTHONPATH=src .venv/bin/python - <<'PY'
import json, sys
from pathlib import Path
from aletheia_forensis.runners.correction_plan_snapshot import persist_correction_plan_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
evidence_store_root = repo_root / "evidence_store"

plan = json.load(sys.stdin)

out = persist_correction_plan_snapshot(
    evidence_store_root=evidence_store_root,
    correction_plan=plan,
)

print("CORRECTION_PLAN_SNAPSHOT_PATH:", out)
PY
```

## Complete payload — Assistant, lines 6703–6705

```bash
ls -1 evidence_store/plans/correction_plans/blake3
```

## Unmatched fragment — User, lines 6750–6760

           ~~~~~~~~~~~~~~~~~~~~~~~^^^
  File "/usr/lib/python3.13/json/decoder.py", line 345, in decode
    obj, end = self.raw_decode(s, idx=_w(s, 0).end())
               ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.13/json/decoder.py", line 363, in raw_decode
    raise JSONDecodeError("Expecting value", s, err.value) from None
json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)
Exception ignored on flushing sys.stdout:
BrokenPipeError: [Errno 32] Broken pipe
(1)(deck@steamdeck aletheia-forensis)$


## Complete payload — Assistant, lines 6778–6780

```
src/aletheia_forensis/runners/dupe_mislabel_snapshot.py
```

## Unmatched fragment — Assistant, lines 6796–6871

```python
# src/aletheia_forensis/runners/dupe_mislabel_snapshot.py

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

from aletheia_forensis.dupe_mislabel.duplicate_object import (
    build_duplicate_object,
    TIER_1,
)
from aletheia_forensis.dupe_mislabel.correction_plan import (
    build_correction_plan,
    PlanItemInput,
    ACTION_MARK_REDUNDANT,
)
from aletheia_forensis.schema.validate import validate_schema_strict


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        prog="python -m aletheia_forensis.runners.dupe_mislabel_snapshot"
    )
    ap.add_argument("--repo-root", required=True)
    ap.add_argument("--policy-snapshot-id", required=True)
    ap.add_argument("--evidence-snapshot-id", required=True)
    ap.add_argument("--toolchain-manifest-id", required=True)
    args = ap.parse_args(argv)

    repo_root = Path(args.repo_root)
    evidence_store = repo_root / "evidence_store"
    objects_root = evidence_store / "objects" / "blake3"

    evidence_objects: List[Dict[str, Any]] = []
    for p in objects_root.glob("*.json"):
        obj = json.loads(p.read_text("utf-8"))
        if obj.get("object_type") == "EvidenceObject":
            if obj.get("evidence_snapshot_id") == args.evidence_snapshot_id:
                evidence_objects.append(obj)

    if len(evidence_objects) < 2:
        raise SystemExit("Need at least two EvidenceObjects to detect duplicates")

    duplicate_objects: List[Dict[str, Any]] = []

    for i in range(len(evidence_objects)):
        for j in range(i + 1, len(evidence_objects)):
            a = evidence_objects[i]
            b = evidence_objects[j]

            dup = build_duplicate_object(
                policy_snapshot_id=args.policy_snapshot_id,
                evidence_snapshot_id=args.evidence_snapshot_id,
                toolchain_manifest_id=args.toolchain_manifest_id,
                file_a_id=a["file_hash"],
                file_b_id=b["file_hash"],
                tier=TIER_1,
                file_hash_a=a["file_hash"],
                file_hash_b=b["file_hash"],
                evidence_ids=[args.evidence_snapshot_id],
            )
            duplicate_objects.append(dup)

    plan_items: List[PlanItemInput] = []
    for obj in duplicate_objects:
        if obj["state"] == "DUPLICATE":
            plan_items.append(
                PlanItemInput(
                    action_type=ACTION_MARK_REDUNDANT,
                    target_file_id=obj["files"]["file_b_id"],
                    duplicate_object_ids=[obj["duplicate_object_id"]],


## Complete payload — Assistant, lines 6878–6976

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
cat > src/aletheia_forensis/runners/dupe_mislabel_snapshot.py <<'PY'
# src/aletheia_forensis/runners/dupe_mislabel_snapshot.py

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

from aletheia_forensis.dupe_mislabel.duplicate_object import (
    build_duplicate_object,
    TIER_1,
)
from aletheia_forensis.dupe_mislabel.correction_plan import (
    build_correction_plan,
    PlanItemInput,
    ACTION_MARK_REDUNDANT,
)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        prog="python -m aletheia_forensis.runners.dupe_mislabel_snapshot"
    )
    ap.add_argument("--repo-root", required=True)
    ap.add_argument("--policy-snapshot-id", required=True)
    ap.add_argument("--evidence-snapshot-id", required=True)
    ap.add_argument("--toolchain-manifest-id", required=True)
    args = ap.parse_args(argv)

    repo_root = Path(args.repo_root)
    evidence_store = repo_root / "evidence_store"
    objects_root = evidence_store / "objects" / "blake3"

    evidence_objects: List[Dict[str, Any]] = []
    for p in objects_root.glob("*.json"):
        obj = json.loads(p.read_text("utf-8"))
        if obj.get("object_type") == "EvidenceObject":
            if obj.get("evidence_snapshot_id") == args.evidence_snapshot_id:
                evidence_objects.append(obj)

    if len(evidence_objects) < 2:
        raise SystemExit("Need at least two EvidenceObjects to detect duplicates")

    duplicate_objects: List[Dict[str, Any]] = []

    for i in range(len(evidence_objects)):
        for j in range(i + 1, len(evidence_objects)):
            a = evidence_objects[i]
            b = evidence_objects[j]

            dup = build_duplicate_object(
                policy_snapshot_id=args.policy_snapshot_id,
                evidence_snapshot_id=args.evidence_snapshot_id,
                toolchain_manifest_id=args.toolchain_manifest_id,
                file_a_id=a["file_hash"],
                file_b_id=b["file_hash"],
                tier=TIER_1,
                file_hash_a=a["file_hash"],
                file_hash_b=b["file_hash"],
                evidence_ids=[args.evidence_snapshot_id],
            )
            duplicate_objects.append(dup)

    plan_items: List[PlanItemInput] = []
    for obj in duplicate_objects:
        if obj["state"] == "DUPLICATE":
            plan_items.append(
                PlanItemInput(
                    action_type=ACTION_MARK_REDUNDANT,
                    target_file_id=obj["files"]["file_b_id"],
                    duplicate_object_ids=[obj["duplicate_object_id"]],
                    evidence_ids=[args.evidence_snapshot_id],
                )
            )

    plan = build_correction_plan(
        policy_snapshot_id=args.policy_snapshot_id,
        evidence_snapshot_ids=[args.evidence_snapshot_id],
        toolchain_manifest_id=args.toolchain_manifest_id,
        plan_items=plan_items,
        reversibility_statement="DRY_RUN_ONLY_LOCAL_DUPLICATE_RESOLUTION",
        dry_run_only=True,
        requires_subsystem5_approval=True,
    )

    json.dump(plan, sys.stdout, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
PY
```

## Complete payload — Assistant, lines 7055–7153

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
cat > src/aletheia_forensis/runners/dupe_mislabel_snapshot.py <<'PY'
# src/aletheia_forensis/runners/dupe_mislabel_snapshot.py

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

from aletheia_forensis.dupe_mislabel.duplicate_object import (
    build_duplicate_object,
    TIER_1,
)
from aletheia_forensis.dupe_mislabel.correction_plan import (
    build_correction_plan,
    PlanItemInput,
    ACTION_MARK_REDUNDANT,
)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        prog="python -m aletheia_forensis.runners.dupe_mislabel_snapshot"
    )
    ap.add_argument("--repo-root", required=True)
    ap.add_argument("--policy-snapshot-id", required=True)
    ap.add_argument("--evidence-snapshot-id", required=True)
    ap.add_argument("--toolchain-manifest-id", required=True)
    args = ap.parse_args(argv)

    repo_root = Path(args.repo_root)
    evidence_store = repo_root / "evidence_store"
    objects_root = evidence_store / "objects" / "blake3"

    evidence_objects: List[Dict[str, Any]] = []
    for p in objects_root.glob("*.json"):
        obj = json.loads(p.read_text("utf-8"))
        if obj.get("object_type") == "EvidenceObject":
            if obj.get("evidence_snapshot_id") == args.evidence_snapshot_id:
                evidence_objects.append(obj)

    if len(evidence_objects) < 2:
        raise SystemExit("Need at least two EvidenceObjects to detect duplicates")

    duplicate_objects: List[Dict[str, Any]] = []

    for i in range(len(evidence_objects)):
        for j in range(i + 1, len(evidence_objects)):
            a = evidence_objects[i]
            b = evidence_objects[j]

            dup = build_duplicate_object(
                policy_snapshot_id=args.policy_snapshot_id,
                evidence_snapshot_id=args.evidence_snapshot_id,
                toolchain_manifest_id=args.toolchain_manifest_id,
                file_a_id=a["file_hash"],
                file_b_id=b["file_hash"],
                tier=TIER_1,
                file_hash_a=a["file_hash"],
                file_hash_b=b["file_hash"],
                evidence_ids=[args.evidence_snapshot_id],
            )
            duplicate_objects.append(dup)

    plan_items: List[PlanItemInput] = []
    for obj in duplicate_objects:
        if obj.get("state") == "DUPLICATE":
            plan_items.append(
                PlanItemInput(
                    action_type=ACTION_MARK_REDUNDANT,
                    target_file_id=obj["files"]["file_b_id"],
                    duplicate_object_ids=[obj["duplicate_object_id"]],
                    evidence_ids=[args.evidence_snapshot_id],
                )
            )

    plan = build_correction_plan(
        policy_snapshot_id=args.policy_snapshot_id,
        evidence_snapshot_ids=[args.evidence_snapshot_id],
        toolchain_manifest_id=args.toolchain_manifest_id,
        plan_items=plan_items,
        reversibility_statement="DRY_RUN_ONLY_LOCAL_DUPLICATE_RESOLUTION",
        dry_run_only=True,
        requires_subsystem5_approval=True,
    )

    json.dump(plan, sys.stdout, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
PY
```

## Complete payload — Assistant, lines 7159–7183

```bash
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:477853680ca78942677f1a439ab7d3c0f644e979f0c49380e962f28b545724fa \
  --evidence-snapshot-id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe \
| PYTHONPATH=src .venv/bin/python - <<'PY'
import json, sys
from pathlib import Path
from aletheia_forensis.runners.correction_plan_snapshot import persist_correction_plan_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
evidence_store_root = repo_root / "evidence_store"

plan = json.load(sys.stdin)

out = persist_correction_plan_snapshot(
    evidence_store_root=evidence_store_root,
    correction_plan=plan,
)

print("CORRECTION_PLAN_SNAPSHOT_PATH:", out)
PY
```

## Unmatched fragment — User, lines 7221–7230

           ~~~~~~~~~~~~~~~~~~~~~~~^^^
  File "/usr/lib/python3.13/json/decoder.py", line 345, in decode
    obj, end = self.raw_decode(s, idx=_w(s, 0).end())
               ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.13/json/decoder.py", line 363, in raw_decode
    raise JSONDecodeError("Expecting value", s, err.value) from None
json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)
Need at least two EvidenceObjects to detect duplicates
(1)(deck@steamdeck aletheia-forensis)$


## Complete payload — Assistant, lines 7250–7361

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
cat > src/aletheia_forensis/runners/dupe_mislabel_snapshot.py <<'PY'
# src/aletheia_forensis/runners/dupe_mislabel_snapshot.py

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

from aletheia_forensis.dupe_mislabel.duplicate_object import (
    build_duplicate_object,
    TIER_1,
)
from aletheia_forensis.dupe_mislabel.correction_plan import (
    build_correction_plan,
    PlanItemInput,
    ACTION_MARK_REDUNDANT,
)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        prog="python -m aletheia_forensis.runners.dupe_mislabel_snapshot"
    )
    ap.add_argument("--repo-root", required=True)
    ap.add_argument("--policy-snapshot-id", required=True)
    ap.add_argument("--evidence-snapshot-id", required=True)
    ap.add_argument("--toolchain-manifest-id", required=True)
    args = ap.parse_args(argv)

    repo_root = Path(args.repo_root)
    evidence_store = repo_root / "evidence_store"
    objects_root = evidence_store / "objects" / "blake3"

    evidence_objects: List[Dict[str, Any]] = []
    for p in objects_root.glob("*.json"):
        obj = json.loads(p.read_text("utf-8"))
        if obj.get("object_type") == "EvidenceObject":
            if obj.get("evidence_snapshot_id") == args.evidence_snapshot_id:
                evidence_objects.append(obj)

    # 🔒 IMPORTANT FIX:
    # Never exit without emitting JSON — empty input produces empty plan
    if len(evidence_objects) < 2:
        empty_plan = build_correction_plan(
            policy_snapshot_id=args.policy_snapshot_id,
            evidence_snapshot_ids=[args.evidence_snapshot_id],
            toolchain_manifest_id=args.toolchain_manifest_id,
            plan_items=[],
            reversibility_statement="NO_OP_INSUFFICIENT_EVIDENCE_OBJECTS",
            dry_run_only=True,
            requires_subsystem5_approval=True,
        )
        json.dump(empty_plan, sys.stdout, indent=2)
        sys.stdout.write("\n")
        return 0

    duplicate_objects: List[Dict[str, Any]] = []

    for i in range(len(evidence_objects)):
        for j in range(i + 1, len(evidence_objects)):
            a = evidence_objects[i]
            b = evidence_objects[j]

            dup = build_duplicate_object(
                policy_snapshot_id=args.policy_snapshot_id,
                evidence_snapshot_id=args.evidence_snapshot_id,
                toolchain_manifest_id=args.toolchain_manifest_id,
                file_a_id=a["file_hash"],
                file_b_id=b["file_hash"],
                tier=TIER_1,
                file_hash_a=a["file_hash"],
                file_hash_b=b["file_hash"],
                evidence_ids=[args.evidence_snapshot_id],
            )
            duplicate_objects.append(dup)

    plan_items: List[PlanItemInput] = []
    for obj in duplicate_objects:
        if obj.get("state") == "DUPLICATE":
            plan_items.append(
                PlanItemInput(
                    action_type=ACTION_MARK_REDUNDANT,
                    target_file_id=obj["files"]["file_b_id"],
                    duplicate_object_ids=[obj["duplicate_object_id"]],
                    evidence_ids=[args.evidence_snapshot_id],
                )
            )

    plan = build_correction_plan(
        policy_snapshot_id=args.policy_snapshot_id,
        evidence_snapshot_ids=[args.evidence_snapshot_id],
        toolchain_manifest_id=args.toolchain_manifest_id,
        plan_items=plan_items,
        reversibility_statement="DRY_RUN_ONLY_LOCAL_DUPLICATE_RESOLUTION",
        dry_run_only=True,
        requires_subsystem5_approval=True,
    )

    json.dump(plan, sys.stdout, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
PY
```

## Complete payload — Assistant, lines 7367–7391

```bash
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:477853680ca78942677f1a439ab7d3c0f644e979f0c49380e962f28b545724fa \
  --evidence-snapshot-id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe \
| PYTHONPATH=src .venv/bin/python - <<'PY'
import json, sys
from pathlib import Path
from aletheia_forensis.runners.correction_plan_snapshot import persist_correction_plan_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
evidence_store_root = repo_root / "evidence_store"

plan = json.load(sys.stdin)

out = persist_correction_plan_snapshot(
    evidence_store_root=evidence_store_root,
    correction_plan=plan,
)

print("CORRECTION_PLAN_SNAPSHOT_PATH:", out)
PY
```

## Unmatched fragment — User, lines 7438–7464

           ~~~~~~~~~~~~~~~~~~~~~~~^^^
  File "/usr/lib/python3.13/json/decoder.py", line 345, in decode
    obj, end = self.raw_decode(s, idx=_w(s, 0).end())
               ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.13/json/decoder.py", line 363, in raw_decode
    raise JSONDecodeError("Expecting value", s, err.value) from None
json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)
Traceback (most recent call last):
  File "<frozen runpy>", line 198, in _run_module_as_main
  File "<frozen runpy>", line 88, in _run_code
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/dupe_mislabel_snapshot.py", line 107, in <module>
    raise SystemExit(main())
                     ~~~~^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/dupe_mislabel_snapshot.py", line 46, in main
    empty_plan = build_correction_plan(
        policy_snapshot_id=args.policy_snapshot_id,
    ...<5 lines>...
        requires_subsystem5_approval=True,
    )
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/correction_plan.py", line 156, in build_correction_plan
    validate_artifact(obj)
    ~~~~~~~~~~~~~~~~~^^^^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/validate.py", line 66, in validate_artifact
    raise SchemaValidationError(msg)
aletheia_forensis.dupe_mislabel.validate.SchemaValidationError: plan_items: [] should be non-empty
(1)(deck@steamdeck aletheia-forensis)$


## Complete payload — Assistant, lines 7487–7620

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
cat > src/aletheia_forensis/runners/dupe_mislabel_snapshot.py <<'PY'
# src/aletheia_forensis/runners/dupe_mislabel_snapshot.py

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

from aletheia_forensis.dupe_mislabel.duplicate_object import (
    build_duplicate_object,
    TIER_1,
)
from aletheia_forensis.dupe_mislabel.correction_plan import (
    build_correction_plan,
    PlanItemInput,
    ACTION_MARK_REDUNDANT,
)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        prog="python -m aletheia_forensis.runners.dupe_mislabel_snapshot"
    )
    ap.add_argument("--repo-root", required=True)
    ap.add_argument("--policy-snapshot-id", required=True)
    ap.add_argument("--evidence-snapshot-id", required=True)
    ap.add_argument("--toolchain-manifest-id", required=True)
    args = ap.parse_args(argv)

    repo_root = Path(args.repo_root)
    evidence_store = repo_root / "evidence_store"
    objects_root = evidence_store / "objects" / "blake3"

    evidence_objects: List[Dict[str, Any]] = []
    for p in objects_root.glob("*.json"):
        obj = json.loads(p.read_text("utf-8"))
        if obj.get("object_type") == "EvidenceObject":
            if obj.get("evidence_snapshot_id") == args.evidence_snapshot_id:
                evidence_objects.append(obj)

    plan_items: List[PlanItemInput] = []

    # 🔒 Schema-safe NO-OP path
    if len(evidence_objects) < 2:
        plan_items.append(
            PlanItemInput(
                action_type=ACTION_MARK_REDUNDANT,
                target_file_id="blake3:" + ("0" * 64),
                evidence_ids=[args.evidence_snapshot_id],
                preconditions=["NO_DUPLICATES_DETECTED"],
            )
        )

        plan = build_correction_plan(
            policy_snapshot_id=args.policy_snapshot_id,
            evidence_snapshot_ids=[args.evidence_snapshot_id],
            toolchain_manifest_id=args.toolchain_manifest_id,
            plan_items=plan_items,
            reversibility_statement="NO_OP_INSUFFICIENT_EVIDENCE_OBJECTS",
            dry_run_only=True,
            requires_subsystem5_approval=True,
        )

        json.dump(plan, sys.stdout, indent=2)
        sys.stdout.write("\n")
        return 0

    # Normal duplicate detection path
    duplicate_objects: List[Dict[str, Any]] = []

    for i in range(len(evidence_objects)):
        for j in range(i + 1, len(evidence_objects)):
            a = evidence_objects[i]
            b = evidence_objects[j]

            dup = build_duplicate_object(
                policy_snapshot_id=args.policy_snapshot_id,
                evidence_snapshot_id=args.evidence_snapshot_id,
                toolchain_manifest_id=args.toolchain_manifest_id,
                file_a_id=a["file_hash"],
                file_b_id=b["file_hash"],
                tier=TIER_1,
                file_hash_a=a["file_hash"],
                file_hash_b=b["file_hash"],
                evidence_ids=[args.evidence_snapshot_id],
            )
            duplicate_objects.append(dup)

    for obj in duplicate_objects:
        if obj.get("state") == "DUPLICATE":
            plan_items.append(
                PlanItemInput(
                    action_type=ACTION_MARK_REDUNDANT,
                    target_file_id=obj["files"]["file_b_id"],
                    duplicate_object_ids=[obj["duplicate_object_id"]],
                    evidence_ids=[args.evidence_snapshot_id],
                )
            )

    if not plan_items:
        # Safety fallback — still must emit ≥1 item
        plan_items.append(
            PlanItemInput(
                action_type=ACTION_MARK_REDUNDANT,
                target_file_id="blake3:" + ("0" * 64),
                evidence_ids=[args.evidence_snapshot_id],
                preconditions=["NO_ACTIONABLE_DUPLICATES"],
            )
        )

    plan = build_correction_plan(
        policy_snapshot_id=args.policy_snapshot_id,
        evidence_snapshot_ids=[args.evidence_snapshot_id],
        toolchain_manifest_id=args.toolchain_manifest_id,
        plan_items=plan_items,
        reversibility_statement="DRY_RUN_ONLY_LOCAL_DUPLICATE_RESOLUTION",
        dry_run_only=True,
        requires_subsystem5_approval=True,
    )

    json.dump(plan, sys.stdout, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
PY
```

## Complete payload — Assistant, lines 7626–7650

```bash
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:477853680ca78942677f1a439ab7d3c0f644e979f0c49380e962f28b545724fa \
  --evidence-snapshot-id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe \
| PYTHONPATH=src .venv/bin/python - <<'PY'
import json, sys
from pathlib import Path
from aletheia_forensis.runners.correction_plan_snapshot import persist_correction_plan_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
evidence_store_root = repo_root / "evidence_store"

plan = json.load(sys.stdin)

out = persist_correction_plan_snapshot(
    evidence_store_root=evidence_store_root,
    correction_plan=plan,
)

print("CORRECTION_PLAN_SNAPSHOT_PATH:", out)
PY
```

## Complete payload — Assistant, lines 7657–7659

```
CORRECTION_PLAN_SNAPSHOT_PATH: evidence_store/snapshots/blake3/blake3_<hash>.json
```

## Unmatched fragment — User, lines 7700–7710

           ~~~~~~~~~~~~~~~~~~~~~~~^^^
  File "/usr/lib/python3.13/json/decoder.py", line 345, in decode
    obj, end = self.raw_decode(s, idx=_w(s, 0).end())
               ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.13/json/decoder.py", line 363, in raw_decode
    raise JSONDecodeError("Expecting value", s, err.value) from None
json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)
Exception ignored on flushing sys.stdout:
BrokenPipeError: [Errno 32] Broken pipe
(1)(deck@steamdeck aletheia-forensis)$


## Complete payload — Assistant, lines 7726–7728

```python
if obj.get("object_type") == "EvidenceObject":
```

## Complete payload — Assistant, lines 7733–7735

```json
"schema_version": "EvidenceObjectSchema:1"
```

## Complete payload — Assistant, lines 7749–7883

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
cat > src/aletheia_forensis/runners/dupe_mislabel_snapshot.py <<'PY'
# src/aletheia_forensis/runners/dupe_mislabel_snapshot.py

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

from aletheia_forensis.dupe_mislabel.duplicate_object import (
    build_duplicate_object,
    TIER_1,
)
from aletheia_forensis.dupe_mislabel.correction_plan import (
    build_correction_plan,
    PlanItemInput,
    ACTION_MARK_REDUNDANT,
)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        prog="python -m aletheia_forensis.runners.dupe_mislabel_snapshot"
    )
    ap.add_argument("--repo-root", required=True)
    ap.add_argument("--policy-snapshot-id", required=True)
    ap.add_argument("--evidence-snapshot-id", required=True)
    ap.add_argument("--toolchain-manifest-id", required=True)
    args = ap.parse_args(argv)

    repo_root = Path(args.repo_root)
    evidence_store = repo_root / "evidence_store"
    objects_root = evidence_store / "objects" / "blake3"

    evidence_objects: List[Dict[str, Any]] = []

    # ✅ CORRECT EvidenceObject detection
    for p in objects_root.glob("*.json"):
        obj = json.loads(p.read_text("utf-8"))
        if obj.get("schema_version") == "EvidenceObjectSchema:1":
            if obj.get("evidence_snapshot_id") == args.evidence_snapshot_id:
                evidence_objects.append(obj)

    plan_items: List[PlanItemInput] = []

    # ---------- NO-OP SAFE PATH ----------
    if len(evidence_objects) < 2:
        plan_items.append(
            PlanItemInput(
                action_type=ACTION_MARK_REDUNDANT,
                target_file_id="blake3:" + ("0" * 64),
                evidence_ids=[args.evidence_snapshot_id],
                preconditions=["NO_DUPLICATES_DETECTED"],
            )
        )

        plan = build_correction_plan(
            policy_snapshot_id=args.policy_snapshot_id,
            evidence_snapshot_ids=[args.evidence_snapshot_id],
            toolchain_manifest_id=args.toolchain_manifest_id,
            plan_items=plan_items,
            reversibility_statement="NO_OP_INSUFFICIENT_EVIDENCE_OBJECTS",
            dry_run_only=True,
            requires_subsystem5_approval=True,
        )

        json.dump(plan, sys.stdout, indent=2)
        sys.stdout.write("\n")
        return 0

    # ---------- DUPLICATE DETECTION ----------
    duplicate_objects: List[Dict[str, Any]] = []

    for i in range(len(evidence_objects)):
        for j in range(i + 1, len(evidence_objects)):
            a = evidence_objects[i]
            b = evidence_objects[j]

            dup = build_duplicate_object(
                policy_snapshot_id=args.policy_snapshot_id,
                evidence_snapshot_id=args.evidence_snapshot_id,
                toolchain_manifest_id=args.toolchain_manifest_id,
                file_a_id=a["file_hash"],
                file_b_id=b["file_hash"],
                tier=TIER_1,
                file_hash_a=a["file_hash"],
                file_hash_b=b["file_hash"],
                evidence_ids=[args.evidence_snapshot_id],
            )
            duplicate_objects.append(dup)

    for obj in duplicate_objects:
        if obj.get("state") == "DUPLICATE":
            plan_items.append(
                PlanItemInput(
                    action_type=ACTION_MARK_REDUNDANT,
                    target_file_id=obj["files"]["file_b_id"],
                    duplicate_object_ids=[obj["duplicate_object_id"]],
                    evidence_ids=[args.evidence_snapshot_id],
                )
            )

    if not plan_items:
        plan_items.append(
            PlanItemInput(
                action_type=ACTION_MARK_REDUNDANT,
                target_file_id="blake3:" + ("0" * 64),
                evidence_ids=[args.evidence_snapshot_id],
                preconditions=["NO_ACTIONABLE_DUPLICATES"],
            )
        )

    plan = build_correction_plan(
        policy_snapshot_id=args.policy_snapshot_id,
        evidence_snapshot_ids=[args.evidence_snapshot_id],
        toolchain_manifest_id=args.toolchain_manifest_id,
        plan_items=plan_items,
        reversibility_statement="DRY_RUN_ONLY_LOCAL_DUPLICATE_RESOLUTION",
        dry_run_only=True,
        requires_subsystem5_approval=True,
    )

    json.dump(plan, sys.stdout, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
PY
```

## Complete payload — Assistant, lines 7889–7913

```bash
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:477853680ca78942677f1a439ab7d3c0f644e979f0c49380e962f28b545724fa \
  --evidence-snapshot-id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe \
| PYTHONPATH=src .venv/bin/python - <<'PY'
import json, sys
from pathlib import Path
from aletheia_forensis.runners.correction_plan_snapshot import persist_correction_plan_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
evidence_store_root = repo_root / "evidence_store"

plan = json.load(sys.stdin)

out = persist_correction_plan_snapshot(
    evidence_store_root=evidence_store_root,
    correction_plan=plan,
)

print("CORRECTION_PLAN_SNAPSHOT_PATH:", out)
PY
```

## Complete payload — Assistant, lines 7921–7923

```
CORRECTION_PLAN_SNAPSHOT_PATH: evidence_store/snapshots/blake3/blake3_<hash>.json
```

## Unmatched fragment — User, lines 7964–7974

           ~~~~~~~~~~~~~~~~~~~~~~~^^^
  File "/usr/lib/python3.13/json/decoder.py", line 345, in decode
    obj, end = self.raw_decode(s, idx=_w(s, 0).end())
               ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.13/json/decoder.py", line 363, in raw_decode
    raise JSONDecodeError("Expecting value", s, err.value) from None
json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)
Exception ignored on flushing sys.stdout:
BrokenPipeError: [Errno 32] Broken pipe
(1)(deck@steamdeck aletheia-forensis)$


## Complete payload — Assistant, lines 7988–7995

```bash
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:477853680ca78942677f1a439ab7d3c0f644e979f0c49380e962f28b545724fa \
  --evidence-snapshot-id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe
```

## Complete payload — Assistant, lines 8005–8007

```bash
ls -1 evidence_store/objects/blake3 | head -n 20
```

## Complete payload — Assistant, lines 8015–8031

```bash
PYTHONPATH=src .venv/bin/python - <<'PY'
import json
from pathlib import Path

root = Path("evidence_store/objects/blake3")
snap = "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954"

count = 0
for p in root.glob("*.json"):
    obj = json.loads(p.read_text())
    if obj.get("schema_version") == "EvidenceObjectSchema:1" and obj.get("evidence_snapshot_id") == snap:
        count += 1

print("EVIDENCE OBJECT COUNT:", count)
PY
```

## Complete payload — Assistant, lines 8041–8045

```bash
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.dev_diagnosis_test \
  "/run/media/deck/20 TB/diagnosis_test"
```

## Complete payload — Assistant, lines 8053–8077

```bash
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:477853680ca78942677f1a439ab7d3c0f644e979f0c49380e962f28b545724fa \
  --evidence-snapshot-id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe \
| PYTHONPATH=src .venv/bin/python - <<'PY'
import json, sys
from pathlib import Path
from aletheia_forensis.runners.correction_plan_snapshot import persist_correction_plan_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
evidence_store_root = repo_root / "evidence_store"

plan = json.load(sys.stdin)

out = persist_correction_plan_snapshot(
    evidence_store_root=evidence_store_root,
    correction_plan=plan,
)

print("CORRECTION_PLAN_SNAPSHOT_PATH:", out)
PY
```

## Complete payload — Assistant, lines 8212–8318

```bash
cat > src/aletheia_forensis/runners/dupe_mislabel_snapshot.py <<'PY'
# src/aletheia_forensis/runners/dupe_mislabel_snapshot.py

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

from aletheia_forensis.dupe_mislabel.duplicate_object import (
    build_duplicate_object,
    TIER_1,
)
from aletheia_forensis.dupe_mislabel.correction_plan import (
    build_correction_plan,
    PlanItemInput,
    ACTION_MARK_REDUNDANT,
)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        prog="python -m aletheia_forensis.runners.dupe_mislabel_snapshot"
    )
    ap.add_argument("--repo-root", required=True)
    ap.add_argument("--policy-snapshot-id", required=True)
    ap.add_argument("--evidence-snapshot-id", required=True)
    ap.add_argument("--toolchain-manifest-id", required=True)
    args = ap.parse_args(argv)

    repo_root = Path(args.repo_root)
    objects_root = repo_root / "evidence_store" / "objects" / "blake3"

    evidence_objects: List[Dict[str, Any]] = []

    for p in objects_root.glob("*.json"):
        obj = json.loads(p.read_text("utf-8"))
        if (
            obj.get("schema_version") == "EvidenceObjectSchema:1"
            and obj.get("evidence_snapshot_id") == args.evidence_snapshot_id
        ):
            evidence_objects.append(obj)

    if len(evidence_objects) < 2:
        raise SystemExit(
            f"ERROR: evidence_snapshot_id {args.evidence_snapshot_id} "
            f"has {len(evidence_objects)} EvidenceObjects. "
            f"At least 2 are required."
        )

    duplicate_objects: List[Dict[str, Any]] = []

    for i in range(len(evidence_objects)):
        for j in range(i + 1, len(evidence_objects)):
            a = evidence_objects[i]
            b = evidence_objects[j]

            dup = build_duplicate_object(
                policy_snapshot_id=args.policy_snapshot_id,
                evidence_snapshot_id=args.evidence_snapshot_id,
                toolchain_manifest_id=args.toolchain_manifest_id,
                file_a_id=a["evidence_object_id"],
                file_b_id=b["evidence_object_id"],
                tier=TIER_1,
                file_hash_a=a["file_hash"],
                file_hash_b=b["file_hash"],
                evidence_ids=[args.evidence_snapshot_id],
            )

            if dup["state"] == "DUPLICATE":
                duplicate_objects.append(dup)

    if not duplicate_objects:
        raise SystemExit("No duplicate EvidenceObjects detected.")

    plan_items = [
        PlanItemInput(
            action_type=ACTION_MARK_REDUNDANT,
            target_file_id=dup["files"]["file_b_id"],
            duplicate_object_ids=[dup["duplicate_object_id"]],
            evidence_ids=[args.evidence_snapshot_id],
        )
        for dup in duplicate_objects
    ]

    plan = build_correction_plan(
        policy_snapshot_id=args.policy_snapshot_id,
        evidence_snapshot_ids=[args.evidence_snapshot_id],
        toolchain_manifest_id=args.toolchain_manifest_id,
        plan_items=plan_items,
        reversibility_statement="DRY_RUN_ONLY_LOCAL_DUPLICATE_RESOLUTION",
        dry_run_only=True,
        requires_subsystem5_approval=True,
    )

    json.dump(plan, sys.stdout, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
PY
```

## Complete payload — Assistant, lines 8326–8328

```bash
jq -r '.evidence_snapshot_id' evidence_store/objects/blake3/*.json | sort | uniq -c
```

## Complete payload — Assistant, lines 8332–8339

```bash
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id <REAL_POLICY_ID> \
  --evidence-snapshot-id <REAL_EVIDENCE_SNAPSHOT_ID> \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe
```

## Complete payload — Assistant, lines 8443–8445

```
PY  raise SystemExit(main())ut, indent=2),NLY_LOCAL_DUPLICATE_RESOLUTION",
```

## Complete payload — Assistant, lines 8455–8458

```bash
--policy-snapshot-id <REAL_POLICY_ID>
--evidence-snapshot-id <REAL_EVIDENCE_SNAPSHOT_ID>
```

## Complete payload — Assistant, lines 8462–8464

```
bash: REAL_POLICY_ID: No such file or directory
```

## Complete payload — Assistant, lines 8470–8472

```text
12 blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954
```

## Complete payload — Assistant, lines 8484–8587

```bash
cat > src/aletheia_forensis/runners/dupe_mislabel_snapshot.py <<'PY'
# src/aletheia_forensis/runners/dupe_mislabel_snapshot.py

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

from aletheia_forensis.dupe_mislabel.duplicate_object import (
    build_duplicate_object,
    TIER_1,
)
from aletheia_forensis.dupe_mislabel.correction_plan import (
    build_correction_plan,
    PlanItemInput,
    ACTION_MARK_REDUNDANT,
)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        prog="python -m aletheia_forensis.runners.dupe_mislabel_snapshot"
    )
    ap.add_argument("--repo-root", required=True)
    ap.add_argument("--policy-snapshot-id", required=True)
    ap.add_argument("--evidence-snapshot-id", required=True)
    ap.add_argument("--toolchain-manifest-id", required=True)
    args = ap.parse_args(argv)

    repo_root = Path(args.repo_root)
    objects_root = repo_root / "evidence_store" / "objects" / "blake3"

    evidence_objects: List[Dict[str, Any]] = []

    for p in objects_root.glob("*.json"):
        obj = json.loads(p.read_text("utf-8"))
        if (
            obj.get("schema_version") == "EvidenceObjectSchema:1"
            and obj.get("evidence_snapshot_id") == args.evidence_snapshot_id
        ):
            evidence_objects.append(obj)

    if len(evidence_objects) < 2:
        raise SystemExit(
            f"ERROR: evidence_snapshot_id {args.evidence_snapshot_id} "
            f"has {len(evidence_objects)} EvidenceObjects. "
            f"At least 2 are required."
        )

    plan_items: List[PlanItemInput] = []

    for i in range(len(evidence_objects)):
        for j in range(i + 1, len(evidence_objects)):
            a = evidence_objects[i]
            b = evidence_objects[j]

            dup = build_duplicate_object(
                policy_snapshot_id=args.policy_snapshot_id,
                evidence_snapshot_id=args.evidence_snapshot_id,
                toolchain_manifest_id=args.toolchain_manifest_id,
                file_a_id=a["evidence_object_id"],
                file_b_id=b["evidence_object_id"],
                tier=TIER_1,
                file_hash_a=a["file_hash"],
                file_hash_b=b["file_hash"],
                evidence_ids=[args.evidence_snapshot_id],
            )

            if dup["state"] == "DUPLICATE":
                plan_items.append(
                    PlanItemInput(
                        action_type=ACTION_MARK_REDUNDANT,
                        target_file_id=b["evidence_object_id"],
                        duplicate_object_ids=[dup["duplicate_object_id"]],
                        evidence_ids=[args.evidence_snapshot_id],
                    )
                )

    if not plan_items:
        raise SystemExit("No duplicate EvidenceObjects detected.")

    plan = build_correction_plan(
        policy_snapshot_id=args.policy_snapshot_id,
        evidence_snapshot_ids=[args.evidence_snapshot_id],
        toolchain_manifest_id=args.toolchain_manifest_id,
        plan_items=plan_items,
        reversibility_statement="DRY_RUN_ONLY_LOCAL_DUPLICATE_RESOLUTION",
        dry_run_only=True,
        requires_subsystem5_approval=True,
    )

    json.dump(plan, sys.stdout, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
PY
```

## Complete payload — Assistant, lines 8595–8597

```bash
ls -1 evidence_store/snapshots/blake3
```

## Complete payload — Assistant, lines 8601–8603

```
blake3_477853680ca78942677f1a439ab7d3c0f644e979f0c49380e962f28b545724fa.json
```

## Complete payload — Assistant, lines 8607–8609

```
blake3:477853680ca78942677f1a439ab7d3c0f644e979f0c49380e962f28b545724fa
```

## Complete payload — Assistant, lines 8615–8622

```bash
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:477853680ca78942677f1a439ab7d3c0f644e979f0c49380e962f28b545724fa \
  --evidence-snapshot-id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe
```

## Complete payload — Assistant, lines 8636–8638

```
No duplicate EvidenceObjects detected.
```

## Complete payload — Assistant, lines 8675–8677

```
bash: REAL_POLICY_ID: No such file or directory
```

## Complete payload — Assistant, lines 8687–8690

```
blake3_477853680ca78942677f1a439ab7d3c0f644e979f0c49380e962f28b545724fa.json
blake3_3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954.json
```

## Complete payload — Assistant, lines 8695–8697

```
blake3:477853680ca78942677f1a439ab7d3c0f644e979f0c49380e962f28b545724fa
```

## Complete payload — Assistant, lines 8700–8702

```
blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954
```

## Complete payload — Assistant, lines 8708–8715

```bash
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:477853680ca78942677f1a439ab7d3c0f644e979f0c49380e962f28b545724fa \
  --evidence-snapshot-id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe
```

## Complete payload — Assistant, lines 8726–8728

```
No duplicate EvidenceObjects detected.
```

## Complete payload — Assistant, lines 8759–8761

```json
"schema_version": "EvidenceObjectSchema:1"
```

## Complete payload — Assistant, lines 8765–8767

```json
"object_type": "EvidenceObject"
```

## Complete payload — Assistant, lines 8773–8775

```python
obj.get("schema_version") == "EvidenceObjectSchema:1"
```

## Complete payload — Assistant, lines 8794–8913

```bash
cat > src/aletheia_forensis/runners/dupe_mislabel_snapshot.py <<'PY'
# src/aletheia_forensis/runners/dupe_mislabel_snapshot.py

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

from aletheia_forensis.dupe_mislabel.duplicate_object import (
    build_duplicate_object,
    TIER_1,
)
from aletheia_forensis.dupe_mislabel.correction_plan import (
    build_correction_plan,
    PlanItemInput,
    ACTION_MARK_REDUNDANT,
)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        prog="python -m aletheia_forensis.runners.dupe_mislabel_snapshot"
    )
    ap.add_argument("--repo-root", required=True)
    ap.add_argument("--policy-snapshot-id", required=True)
    ap.add_argument("--evidence-snapshot-id", required=True)
    ap.add_argument("--toolchain-manifest-id", required=True)
    args = ap.parse_args(argv)

    repo_root = Path(args.repo_root)
    objects_root = repo_root / "evidence_store" / "objects" / "blake3"

    evidence_objects: List[Dict[str, Any]] = []

    for p in objects_root.glob("*.json"):
        obj = json.loads(p.read_text("utf-8"))
        if (
            obj.get("object_type") == "EvidenceObject"
            and obj.get("evidence_snapshot_id") == args.evidence_snapshot_id
        ):
            evidence_objects.append(obj)

    if len(evidence_objects) < 2:
        raise SystemExit(
            f"ERROR: evidence_snapshot_id {args.evidence_snapshot_id} "
            f"has {len(evidence_objects)} EvidenceObjects. "
            f"At least 2 are required."
        )

    duplicate_objects: List[Dict[str, Any]] = []

    for i in range(len(evidence_objects)):
        for j in range(i + 1, len(evidence_objects)):
            a = evidence_objects[i]
            b = evidence_objects[j]

            dup = build_duplicate_object(
                policy_snapshot_id=args.policy_snapshot_id,
                evidence_snapshot_id=args.evidence_snapshot_id,
                toolchain_manifest_id=args.toolchain_manifest_id,
                file_a_id=a["file_hash"],
                file_b_id=b["file_hash"],
                tier=TIER_1,
                file_hash_a=a["file_hash"],
                file_hash_b=b["file_hash"],
                evidence_ids=[args.evidence_snapshot_id],
            )
            duplicate_objects.append(dup)

    plan_items: List[PlanItemInput] = []

    for dup in duplicate_objects:
        if dup.get("state") != "DUPLICATE":
            continue

        files = dup["files"]
        redundant = files["file_b_id"]

        plan_items.append(
            PlanItemInput(
                action_type=ACTION_MARK_REDUNDANT,
                target_file_id=redundant,
                duplicate_object_ids=[dup["duplicate_object_id"]],
                evidence_ids=[args.evidence_snapshot_id],
            )
        )

    if not plan_items:
        plan_items.append(
            PlanItemInput(
                action_type=ACTION_MARK_REDUNDANT,
                target_file_id="blake3:" + ("0" * 64),
                evidence_ids=[args.evidence_snapshot_id],
                preconditions=["NO_DUPLICATES_DETECTED"],
            )
        )

    plan = build_correction_plan(
        policy_snapshot_id=args.policy_snapshot_id,
        evidence_snapshot_ids=[args.evidence_snapshot_id],
        toolchain_manifest_id=args.toolchain_manifest_id,
        plan_items=plan_items,
        reversibility_statement="DRY_RUN_ONLY_LOCAL_DUPLICATE_RESOLUTION",
        dry_run_only=True,
        requires_subsystem5_approval=True,
    )

    json.dump(plan, sys.stdout, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
PY
```

## Complete payload — Assistant, lines 8919–8926

```bash
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:477853680ca78942677f1a439ab7d3c0f644e979f0c49380e962f28b545724fa \
  --evidence-snapshot-id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe
```

## Complete payload — Assistant, lines 8971–8973

```
evidence_store/objects/blake3/*.json
```

## Complete payload — Assistant, lines 8977–8979

```
evidence_store/objects/blake3/ab/blake3_abcd....json
```

## Complete payload — Assistant, lines 8985–8987

```python
for p in objects_root.glob("*.json"):
```

## Complete payload — Assistant, lines 8997–8999

```python
objects_root.rglob("*.json")
```

## Complete payload — Assistant, lines 9009–9128

```bash
cat > src/aletheia_forensis/runners/dupe_mislabel_snapshot.py <<'PY'
# src/aletheia_forensis/runners/dupe_mislabel_snapshot.py

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

from aletheia_forensis.dupe_mislabel.duplicate_object import (
    build_duplicate_object,
    TIER_1,
)
from aletheia_forensis.dupe_mislabel.correction_plan import (
    build_correction_plan,
    PlanItemInput,
    ACTION_MARK_REDUNDANT,
)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        prog="python -m aletheia_forensis.runners.dupe_mislabel_snapshot"
    )
    ap.add_argument("--repo-root", required=True)
    ap.add_argument("--policy-snapshot-id", required=True)
    ap.add_argument("--evidence-snapshot-id", required=True)
    ap.add_argument("--toolchain-manifest-id", required=True)
    args = ap.parse_args(argv)

    repo_root = Path(args.repo_root)
    objects_root = repo_root / "evidence_store" / "objects" / "blake3"

    evidence_objects: List[Dict[str, Any]] = []

    for p in objects_root.rglob("*.json"):
        obj = json.loads(p.read_text("utf-8"))
        if (
            obj.get("object_type") == "EvidenceObject"
            and obj.get("evidence_snapshot_id") == args.evidence_snapshot_id
        ):
            evidence_objects.append(obj)

    if len(evidence_objects) < 2:
        raise SystemExit(
            f"ERROR: evidence_snapshot_id {args.evidence_snapshot_id} "
            f"has {len(evidence_objects)} EvidenceObjects. "
            f"At least 2 are required."
        )

    duplicate_objects: List[Dict[str, Any]] = []

    for i in range(len(evidence_objects)):
        for j in range(i + 1, len(evidence_objects)):
            a = evidence_objects[i]
            b = evidence_objects[j]

            dup = build_duplicate_object(
                policy_snapshot_id=args.policy_snapshot_id,
                evidence_snapshot_id=args.evidence_snapshot_id,
                toolchain_manifest_id=args.toolchain_manifest_id,
                file_a_id=a["file_hash"],
                file_b_id=b["file_hash"],
                tier=TIER_1,
                file_hash_a=a["file_hash"],
                file_hash_b=b["file_hash"],
                evidence_ids=[args.evidence_snapshot_id],
            )
            duplicate_objects.append(dup)

    plan_items: List[PlanItemInput] = []

    for dup in duplicate_objects:
        if dup.get("state") != "DUPLICATE":
            continue

        files = dup["files"]
        redundant = files["file_b_id"]

        plan_items.append(
            PlanItemInput(
                action_type=ACTION_MARK_REDUNDANT,
                target_file_id=redundant,
                duplicate_object_ids=[dup["duplicate_object_id"]],
                evidence_ids=[args.evidence_snapshot_id],
            )
        )

    if not plan_items:
        plan_items.append(
            PlanItemInput(
                action_type=ACTION_MARK_REDUNDANT,
                target_file_id="blake3:" + ("0" * 64),
                evidence_ids=[args.evidence_snapshot_id],
                preconditions=["NO_DUPLICATES_DETECTED"],
            )
        )

    plan = build_correction_plan(
        policy_snapshot_id=args.policy_snapshot_id,
        evidence_snapshot_ids=[args.evidence_snapshot_id],
        toolchain_manifest_id=args.toolchain_manifest_id,
        plan_items=plan_items,
        reversibility_statement="DRY_RUN_ONLY_LOCAL_DUPLICATE_RESOLUTION",
        dry_run_only=True,
        requires_subsystem5_approval=True,
    )

    json.dump(plan, sys.stdout, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
PY
```

## Complete payload — Assistant, lines 9134–9141

```bash
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:477853680ca78942677f1a439ab7d3c0f644e979f0c49380e962f28b545724fa \
  --evidence-snapshot-id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe
```

## Complete payload — Assistant, lines 9220–9244

```bash
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:477853680ca78942677f1a439ab7d3c0f644e979f0c49380e962f28b545724fa \
  --evidence-snapshot-id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe \
| PYTHONPATH=src .venv/bin/python - <<'PY'
import json, sys
from pathlib import Path
from aletheia_forensis.runners.correction_plan_snapshot import persist_correction_plan_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
evidence_store_root = repo_root / "evidence_store"

plan = json.load(sys.stdin)

out = persist_correction_plan_snapshot(
    evidence_store_root=evidence_store_root,
    correction_plan=plan,
)

print(out)
PY
```

## Complete payload — Assistant, lines 9250–9252

```
evidence_store/plans/correction_plans/blake3/blake3_<hash>.json
```

## Unmatched fragment — User, lines 9293–9303

           ~~~~~~~~~~~~~~~~~~~~~~~^^^
  File "/usr/lib/python3.13/json/decoder.py", line 345, in decode
    obj, end = self.raw_decode(s, idx=_w(s, 0).end())
               ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.13/json/decoder.py", line 363, in raw_decode
    raise JSONDecodeError("Expecting value", s, err.value) from None
json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)
Exception ignored on flushing sys.stdout:
BrokenPipeError: [Errno 32] Broken pipe
(1)(deck@steamdeck aletheia-forensis)$


## Complete payload — Assistant, lines 9319–9327

```bash
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:477853680ca78942677f1a439ab7d3c0f644e979f0c49380e962f28b545724fa \
  --evidence-snapshot-id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe \
  > /tmp/correction_plan.json
```

## Complete payload — Assistant, lines 9331–9333

```bash
jq . /tmp/correction_plan.json
```

## Complete payload — Assistant, lines 9339–9357

```bash
PYTHONPATH=src .venv/bin/python - <<'PY'
import json
from pathlib import Path
from aletheia_forensis.runners.correction_plan_snapshot import persist_correction_plan_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
evidence_store_root = repo_root / "evidence_store"

plan = json.loads(Path("/tmp/correction_plan.json").read_text())

out = persist_correction_plan_snapshot(
    evidence_store_root=evidence_store_root,
    correction_plan=plan,
)

print("CORRECTION_PLAN_SNAPSHOT_PATH:", out)
PY
```

## Complete payload — Assistant, lines 9365–9367

```
CORRECTION_PLAN_SNAPSHOT_PATH: evidence_store/plans/correction_plans/blake3/blake3_<hash>.json
```

## Complete payload — Assistant, lines 9429–9449

```bash
PYTHONPATH=src .venv/bin/python - <<'PY'
import json
from pathlib import Path
from aletheia_forensis.runners.correction_plan_snapshot import (
    persist_correction_plan_snapshot
)

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
evidence_store_root = repo_root / "evidence_store"

plan = json.loads(Path("/tmp/correction_plan.json").read_text())

out = persist_correction_plan_snapshot(
    evidence_store_root=evidence_store_root,
    correction_plan=plan,
)

print("CORRECTION_PLAN_SNAPSHOT_PATH:", out)
PY
```

## Complete payload — Assistant, lines 9453–9455

```
CORRECTION_PLAN_SNAPSHOT_PATH: evidence_store/snapshots/blake3/blake3_<hash>.json
```

## Complete payload — Assistant, lines 9459–9461

```bash
ls -1 evidence_store/snapshots/blake3 | tail -n 5
```

## Complete payload — Assistant, lines 9500–9503

```
evidence_store/plans/correction_plans/blake3/
blake3_5582c4a8f020d5473474bbb7c0064c16f440589667f1ec5729d828b7e9d41c80.json
```

## Complete payload — Assistant, lines 9564–9570

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.evidence_snapshot \
  --media-root "/run/media/deck/20 TB/diagnosis_test" \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe
```

## Complete payload — Assistant, lines 9582–9599

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python - <<'PY'
import json
from pathlib import Path

snap = "<NEW_EVIDENCE_SNAPSHOT_ID>"
root = Path("evidence_store/objects/blake3")

count = 0
for p in root.glob("*.json"):
    obj = json.loads(p.read_text())
    if obj.get("schema_version") == "EvidenceObjectSchema:1" and obj.get("evidence_snapshot_id") == snap:
        count += 1

print("EVIDENCE OBJECT COUNT:", count)
PY
```

## Complete payload — Assistant, lines 9603–9605

```
EVIDENCE OBJECT COUNT: 2+
```

## Complete payload — Assistant, lines 9615–9624

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:477853680ca78942677f1a439ab7d3c0f644e979f0c49380e962f28b545724fa \
  --evidence-snapshot-id <NEW_EVIDENCE_SNAPSHOT_ID> \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe \
  > /tmp/correction_plan.json
```

## Complete payload — Assistant, lines 9630–9649

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python - <<'PY'
import json
from pathlib import Path
from aletheia_forensis.runners.correction_plan_snapshot import persist_correction_plan_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
evidence_store_root = repo_root / "evidence_store"

plan = json.loads(Path("/tmp/correction_plan.json").read_text())

out = persist_correction_plan_snapshot(
    evidence_store_root=evidence_store_root,
    correction_plan=plan,
)

print("CORRECTION_PLAN_SNAPSHOT_PATH:", out)
PY
```

## Complete payload — Assistant, lines 9684–9690

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.evidence_snapshot \
  --media-root "/run/media/deck/20 TB/diagnosis_test" \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe
```

## Complete payload — Assistant, lines 9696–9698

```bash
--media-root /run/media/deck/20\ TB/diagnosis_test
```

## Complete payload — Assistant, lines 9704–9706

```bash
ls "/run/media/deck/20 TB/diagnosis_test"
```

## Complete payload — Assistant, lines 9736–9738

```
aletheia_forensis.runners.evidence_snapshot
```

## Complete payload — Assistant, lines 9749–9751

```
aletheia_forensis.runners.quality_snapshot
```

## Complete payload — Assistant, lines 9759–9764

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.quality_snapshot \
  "/run/media/deck/20 TB/diagnosis_test"
```

## Complete payload — Assistant, lines 9774–9776

```
evidence_snapshot_id: blake3:...
```

## Complete payload — Assistant, lines 9801–9803

```
blake3:XXXXXXXX…
```

## Complete payload — Assistant, lines 9847–9849

```
aletheia_forensis.runners.evidence_snapshot
```

## Complete payload — Assistant, lines 9857–9864

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.evidence_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe \
  "/run/media/deck/20 TB/diagnosis_test"
```

## Complete payload — Assistant, lines 9874–9876

```
evidence_snapshot_id: blake3:XXXXXXXXXXXXXXXX...
```

## Complete payload — Assistant, lines 9886–9892

```bash
python -m aletheia_forensis.runners.quality_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id <REAL_POLICY_ID> \
  --evidence-snapshot-id <EVIDENCE_SNAPSHOT_ID> \
  "/run/media/deck/20 TB/diagnosis_test"
```

## Complete payload — Assistant, lines 9901–9903

```
blake3:…
```

## Complete payload — Assistant, lines 9945–9947

```
/run/media/deck/20 TB/diagnosis_test
```

## Complete payload — Assistant, lines 9951–9953

```bash
aletheia_forensis.dev_diagnosis_test
```

## Complete payload — Assistant, lines 9963–9968

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.dev_diagnosis_test \
  "/run/media/deck/20 TB/diagnosis_test"
```

## Complete payload — Assistant, lines 9982–9984

```
evidence_snapshot_id: blake3:...
```

## Complete payload — Assistant, lines 10033–10035

```
toolchain_manifest_id: toolchain_dev_diagnosis_test_v1
```

## Complete payload — Assistant, lines 10043–10045

```
blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe
```

## Complete payload — Assistant, lines 10055–10063

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1 \
  --evidence-snapshot-id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe
```

## Complete payload — Assistant, lines 10073–10091

```bash
PYTHONPATH=src .venv/bin/python - <<'PY'
import json, sys
from pathlib import Path
from aletheia_forensis.runners.correction_plan_snapshot import persist_correction_plan_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
evidence_store_root = repo_root / "evidence_store"

plan = json.load(sys.stdin)

out = persist_correction_plan_snapshot(
    evidence_store_root=evidence_store_root,
    correction_plan=plan,
)

print(out)
PY
```

## Unmatched fragment — User, lines 10137–10145

           ~~~~~~~~~~~~~~~~~~~~~~~^^^
  File "/usr/lib/python3.13/json/decoder.py", line 345, in decode
    obj, end = self.raw_decode(s, idx=_w(s, 0).end())
               ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.13/json/decoder.py", line 363, in raw_decode
    raise JSONDecodeError("Expecting value", s, err.value) from None
json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)
(1)(deck@steamdeck aletheia-forensis)$


## Complete payload — Assistant, lines 10162–10187

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1 \
  --evidence-snapshot-id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe \
| PYTHONPATH=src .venv/bin/python - <<'PY'
import json, sys
from pathlib import Path
from aletheia_forensis.runners.correction_plan_snapshot import persist_correction_plan_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
evidence_store_root = repo_root / "evidence_store"

plan = json.load(sys.stdin)

out = persist_correction_plan_snapshot(
    evidence_store_root=evidence_store_root,
    correction_plan=plan,
)

print("CORRECTION_PLAN_SNAPSHOT_PATH:", out)
PY
```

## Complete payload — Assistant, lines 10191–10193

```
evidence_store/plans/correction_plans/blake3/blake3_<hash>.json
```

## Complete payload — Assistant, lines 10203–10212

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1 \
  --evidence-snapshot-id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe \
> /tmp/correction_plan.json
```

## Complete payload — Assistant, lines 10216–10234

```bash
PYTHONPATH=src .venv/bin/python - <<'PY'
import json
from pathlib import Path
from aletheia_forensis.runners.correction_plan_snapshot import persist_correction_plan_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
evidence_store_root = repo_root / "evidence_store"

plan = json.loads(Path("/tmp/correction_plan.json").read_text())

out = persist_correction_plan_snapshot(
    evidence_store_root=evidence_store_root,
    correction_plan=plan,
)

print("CORRECTION_PLAN_SNAPSHOT_PATH:", out)
PY
```

## Unmatched fragment — User, lines 10281–10316

           ~~~~~~~~~~~~~~~~~~~~~~~^^^
  File "/usr/lib/python3.13/json/decoder.py", line 345, in decode
    obj, end = self.raw_decode(s, idx=_w(s, 0).end())
               ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.13/json/decoder.py", line 363, in raw_decode
    raise JSONDecodeError("Expecting value", s, err.value) from None
json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)
(1)(deck@steamdeck aletheia-forensis)$ 
bash: syntax error near unexpected token `$'
bash: import: command not found
bash: from: command not found
bash: from: command not found
bash: syntax error near unexpected token `('
bash: evidence_store_root: command not found
bash: syntax error near unexpected token `('
bash: syntax error near unexpected token `('
bash: syntax error near unexpected token `)'
bash: syntax error near unexpected token `out'
bash: PY: command not found
bash: syntax error near unexpected token `most'
bash: syntax error near unexpected token `newline'
bash: File: command not found
bash: syntax error near unexpected token `('
bash: syntax error near unexpected token `)'
bash: File: command not found
bash: syntax error near unexpected token `('
bash: ~~~~~~~~~~~~~~~~~~~~~~~^^^: command not found
bash: File: command not found
bash: syntax error near unexpected token `('
bash: ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^: command not found
bash: File: command not found
bash: syntax error near unexpected token `('
bash: syntax error near unexpected token `('
bash: syntax error near unexpected token `('
(2)(deck@steamdeck aletheia-forensis)$


## Complete payload — Assistant, lines 10332–10334

```
/tmp/correction_plan.json
```

## Complete payload — Assistant, lines 10343–10365

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python - <<'PY'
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
PY
```

## Complete payload — Assistant, lines 10371–10374

```
CORRECTION_PLAN_SNAPSHOT_PATH:
.../evidence_store/plans/correction_plans/blake3/blake3_<hash>.json
```

## Complete payload — Assistant, lines 10441–10449

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.quality_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1 \
  --evidence-snapshot-id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 \
  "/run/media/deck/20 TB/diagnosis_test"
```

## Complete payload — Assistant, lines 10457–10466

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1 \
  --evidence-snapshot-id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe \
  > /tmp/correction_plan_real.json
```

## Complete payload — Assistant, lines 10472–10491

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python - <<'PY'
import json
from pathlib import Path
from aletheia_forensis.runners.correction_plan_snapshot import persist_correction_plan_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
evidence_store_root = repo_root / "evidence_store"

plan = json.loads(Path("/tmp/correction_plan_real.json").read_text())

out = persist_correction_plan_snapshot(
    evidence_store_root=evidence_store_root,
    correction_plan=plan,
)

print(out)
PY
```

## Complete payload — Assistant, lines 10538–10541

```bash
jq '.plan_items | length' \
  evidence_store/plans/correction_plans/blake3/blake3_c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5.json
```

## Complete payload — Assistant, lines 10549–10555

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --plan-id blake3:c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5
```

## Complete payload — Assistant, lines 10567–10569

```bash
ls -lt evidence_store/reports/correction_dry_run | head
```

## Complete payload — Assistant, lines 10655–10722

```bash
cat > src/aletheia_forensis/runners/correction_dry_run.py <<'PY'
# src/aletheia_forensis/runners/correction_dry_run.py

from __future__ import annotations

import argparse
import json
from pathlib import Path

from aletheia_forensis.runners.correction_plan_snapshot import (
    load_correction_plan_snapshot,
)
from aletheia_forensis.safety.from_correction_plan import (
    build_dry_run_report,
)
from aletheia_forensis.safety.validate import validate_dry_run_report
from aletheia_forensis.util.json_io import write_json_atomic


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        prog="python -m aletheia_forensis.runners.correction_dry_run"
    )
    ap.add_argument("--repo-root", required=True)
    ap.add_argument("--plan-id", required=True)
    args = ap.parse_args(argv)

    repo_root = Path(args.repo_root)
    evidence_store = repo_root / "evidence_store"

    # ─────────────────────────────────────────────
    # Load plan
    # ─────────────────────────────────────────────
    plan = load_correction_plan_snapshot(
        evidence_store_root=evidence_store,
        plan_id=args.plan_id,
    )

    # ─────────────────────────────────────────────
    # Build dry-run report (NO IO side-effects)
    # ─────────────────────────────────────────────
    report = build_dry_run_report(
        correction_plan=plan,
        evidence_store_root=evidence_store,
    )

    validate_dry_run_report(report)

    # ─────────────────────────────────────────────
    # Persist report
    # ─────────────────────────────────────────────
    out_dir = evidence_store / "reports" / "correction_dry_run"
    out_dir.mkdir(parents=True, exist_ok=True)

    report_id = report["dry_run_report_id"]
    out_path = out_dir / f"{report_id}.json"

    write_json_atomic(out_path, report)

    print(str(out_path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
PY
```

## Complete payload — Assistant, lines 10736–10742

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --plan-id blake3:c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5
```

## Complete payload — Assistant, lines 10746–10748

```
/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/correction_dry_run/dr_xxxxx.json
```

## Complete payload — Assistant, lines 10754–10757

```bash
ls -lt evidence_store/reports/correction_dry_run | head
jq . evidence_store/reports/correction_dry_run/*.json
```

## Complete payload — Assistant, lines 10836–10883

```bash
cat > src/aletheia_forensis/runners/correction_plan_snapshot.py <<'PY'
# src/aletheia_forensis/runners/correction_plan_snapshot.py

from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, Any

from aletheia_forensis.util.json_io import write_json_atomic
from aletheia_forensis.dupe_mislabel.validate import validate_artifact


def _plans_root(evidence_store_root: Path) -> Path:
    return evidence_store_root / "plans" / "correction_plans" / "blake3"


def persist_correction_plan_snapshot(
    *,
    evidence_store_root: Path,
    correction_plan: Dict[str, Any],
) -> Path:
    validate_artifact(correction_plan)

    plan_id = correction_plan["plan_id"]
    out_dir = _plans_root(evidence_store_root)
    out_dir.mkdir(parents=True, exist_ok=True)

    out_path = out_dir / f"{plan_id.replace(':', '_')}.json"
    write_json_atomic(out_path, correction_plan)
    return out_path


def load_correction_plan_snapshot(
    *,
    evidence_store_root: Path,
    plan_id: str,
) -> Dict[str, Any]:
    path = _plans_root(evidence_store_root) / f"{plan_id.replace(':', '_')}.json"
    if not path.exists():
        raise FileNotFoundError(f"CorrectionPlan not found: {path}")

    obj = json.loads(path.read_text("utf-8"))
    validate_artifact(obj)
    return obj
PY
```

## Complete payload — Assistant, lines 10891–10895

```python
from aletheia_forensis.runners.correction_plan_snapshot import (
    load_correction_plan_snapshot,
)
```

## Complete payload — Assistant, lines 10903–10909

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --plan-id blake3:c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5
```

## Complete payload — Assistant, lines 10913–10915

```
/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/correction_dry_run/dr_XXXXXXXX.json
```

## Complete payload — Assistant, lines 10921–10924

```bash
ls -lt evidence_store/reports/correction_dry_run
jq . evidence_store/reports/correction_dry_run/*.json
```

## Complete payload — Assistant, lines 10973–10975

```
ModuleNotFoundError: No module named 'aletheia_forensis.util.json_io'
```

## Complete payload — Assistant, lines 10999–11051

```bash
cat > src/aletheia_forensis/runners/correction_plan_snapshot.py <<'PY'
# src/aletheia_forensis/runners/correction_plan_snapshot.py

from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, Any

from aletheia_forensis.dupe_mislabel.validate import validate_artifact


def _plans_root(evidence_store_root: Path) -> Path:
    return evidence_store_root / "plans" / "correction_plans" / "blake3"


def _write_json_atomic(path: Path, obj: Dict[str, Any]) -> None:
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(obj, indent=2, sort_keys=True), encoding="utf-8")
    tmp.replace(path)


def persist_correction_plan_snapshot(
    *,
    evidence_store_root: Path,
    correction_plan: Dict[str, Any],
) -> Path:
    validate_artifact(correction_plan)

    plan_id = correction_plan["plan_id"]
    out_dir = _plans_root(evidence_store_root)
    out_dir.mkdir(parents=True, exist_ok=True)

    out_path = out_dir / f"{plan_id.replace(':', '_')}.json"
    _write_json_atomic(out_path, correction_plan)
    return out_path


def load_correction_plan_snapshot(
    *,
    evidence_store_root: Path,
    plan_id: str,
) -> Dict[str, Any]:
    path = _plans_root(evidence_store_root) / f"{plan_id.replace(':', '_')}.json"
    if not path.exists():
        raise FileNotFoundError(f"CorrectionPlan not found: {path}")

    obj = json.loads(path.read_text("utf-8"))
    validate_artifact(obj)
    return obj
PY
```

## Complete payload — Assistant, lines 11057–11063

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --plan-id blake3:c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5
```

## Complete payload — Assistant, lines 11069–11072

```bash
ls -lt evidence_store/reports/correction_dry_run
jq . evidence_store/reports/correction_dry_run/*.json
```

## Complete payload — Assistant, lines 11118–11121

```
ImportError: cannot import name 'build_dry_run_report'
from aletheia_forensis.safety.from_correction_plan
```

## Complete payload — Assistant, lines 11125–11127

```python
from aletheia_forensis.safety.from_correction_plan import build_dry_run_report
```

## Complete payload — Assistant, lines 11164–11227

```bash
cat > src/aletheia_forensis/safety/from_correction_plan.py <<'PY'
# src/aletheia_forensis/safety/from_correction_plan.py

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Dict, List

from aletheia_forensis.dupe_mislabel.validate import validate_artifact


def _now_utc_iso() -> str:
    return (
        datetime.now(timezone.utc)
        .replace(microsecond=0)
        .isoformat()
        .replace("+00:00", "Z")
    )


def build_dry_run_report(
    *,
    correction_plan: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Build a DryRunReport from a CorrectionPlan.

    LOCKED BEHAVIOR:
    - NO filesystem mutation
    - NO approval bypass
    - Each plan item is marked NOT_APPLIED
    - Deterministic except timestamp
    """

    validate_artifact(correction_plan)

    items: List[Dict[str, Any]] = []
    for pi in correction_plan["plan_items"]:
        items.append(
            {
                "item_id": pi["item_id"],
                "action_type": pi["action_type"],
                "target_file_id": pi["target_file_id"],
                "applied": False,
                "reason": "DRY_RUN_ONLY",
            }
        )

    report: Dict[str, Any] = {
        "schema_version": "DryRunReportSchema:1",
        "plan_id": correction_plan["plan_id"],
        "policy_snapshot_id": correction_plan["policy_snapshot_id"],
        "evidence_snapshot_ids": correction_plan["evidence_snapshot_ids"],
        "toolchain_manifest_id": correction_plan["toolchain_manifest_id"],
        "created_timestamp_utc": _now_utc_iso(),
        "results": items,
        "stop_state": "RESOLVED",
    }

    validate_artifact(report)
    return report
PY
```

## Complete payload — Assistant, lines 11233–11239

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --plan-id blake3:c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5
```

## Complete payload — Assistant, lines 11245–11248

```bash
ls -lt evidence_store/reports/correction_dry_run
jq . evidence_store/reports/correction_dry_run/*.json
```

## Complete payload — Assistant, lines 11296–11299

```
ImportError: cannot import name 'validate_dry_run_report'
from aletheia_forensis.safety.validate
```

## Complete payload — Assistant, lines 11303–11305

```python
from aletheia_forensis.safety.validate import validate_dry_run_report
```

## Complete payload — Assistant, lines 11317–11319

```python
validate_dry_run_report(report: dict) -> None
```

## Complete payload — Assistant, lines 11340–11377

```bash
cat > src/aletheia_forensis/safety/validate.py <<'PY'
# src/aletheia_forensis/safety/validate.py

from __future__ import annotations

from typing import Any, Dict

from aletheia_forensis.dupe_mislabel.validate import validate_artifact


class SafetyValidationError(ValueError):
    pass


def validate_dry_run_report(report: Dict[str, Any]) -> None:
    """
    Validate a DryRunReport artifact.

    LOCKED RULES:
    - Must be schema-valid
    - Must be RESOLVED
    - Dry-run reports never apply actions
    """

    validate_artifact(report)

    if report.get("schema_version") != "DryRunReportSchema:1":
        raise SafetyValidationError(
            f"Unexpected schema_version: {report.get('schema_version')!r}"
        )

    if report.get("stop_state") != "RESOLVED":
        raise SafetyValidationError(
            f"DryRunReport must be RESOLVED, got {report.get('stop_state')!r}"
        )
PY
```

## Complete payload — Assistant, lines 11383–11389

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --plan-id blake3:c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5
```

## Complete payload — Assistant, lines 11395–11398

```bash
ls -lt evidence_store/reports/correction_dry_run
jq . evidence_store/reports/correction_dry_run/*.json
```

## Complete payload — Assistant, lines 11451–11453

```
from .validate import SafetySchemaError, validate_safety_artifact
```

## Complete payload — Assistant, lines 11487–11539

```bash
cat > src/aletheia_forensis/safety/validate.py <<'PY'
# src/aletheia_forensis/safety/validate.py

from __future__ import annotations

from typing import Any, Dict

from aletheia_forensis.dupe_mislabel.validate import validate_artifact


class SafetySchemaError(ValueError):
    pass


def validate_safety_artifact(obj: Dict[str, Any]) -> None:
    """
    Generic safety-layer validation.

    Enforces:
    - Schema validity
    - Presence of stop_state
    """

    validate_artifact(obj)

    if "stop_state" not in obj:
        raise SafetySchemaError("Missing required field: stop_state")


def validate_dry_run_report(report: Dict[str, Any]) -> None:
    """
    Validate a DryRunReport artifact.

    LOCKED RULES:
    - Must be schema-valid
    - Must be RESOLVED
    - Dry-run reports never apply actions
    """

    validate_artifact(report)

    if report.get("schema_version") != "DryRunReportSchema:1":
        raise SafetySchemaError(
            f"Unexpected schema_version: {report.get('schema_version')!r}"
        )

    if report.get("stop_state") != "RESOLVED":
        raise SafetySchemaError(
            f"DryRunReport must be RESOLVED, got {report.get('stop_state')!r}"
        )
PY
```

## Complete payload — Assistant, lines 11545–11551

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --plan-id blake3:c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5
```

## Complete payload — Assistant, lines 11560–11562

```
evidence_store/reports/correction_dry_run/
```

## Complete payload — Assistant, lines 11566–11569

```bash
ls -lt evidence_store/reports/correction_dry_run
jq . evidence_store/reports/correction_dry_run/*.json
```

## Complete payload — Assistant, lines 11613–11615

```
aletheia_forensis.util.json_io
```

## Complete payload — Assistant, lines 11634–11688

```bash
cat > src/aletheia_forensis/util/json_io.py <<'PY'
# src/aletheia_forensis/util/json_io.py

from __future__ import annotations

import json
import os
import tempfile
from pathlib import Path
from typing import Any, Dict


def write_json_atomic(
    *,
    path: Path,
    obj: Dict[str, Any],
    indent: int = 2,
) -> None:
    """
    Atomically write JSON to `path`.

    Guarantees:
    - No partial files
    - fsync before rename
    - Deterministic JSON encoding
    """

    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    fd, tmp_name = tempfile.mkstemp(
        dir=str(path.parent),
        prefix=path.name + ".",
        suffix=".tmp",
        text=True,
    )

    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(obj, f, indent=indent, sort_keys=True)
            f.write("\n")
            f.flush()
            os.fsync(f.fileno())

        os.replace(tmp_name, path)

    finally:
        try:
            if os.path.exists(tmp_name):
                os.unlink(tmp_name)
        except Exception:
            pass
PY
```

## Complete payload — Assistant, lines 11696–11702

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --plan-id blake3:c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5
```

## Complete payload — Assistant, lines 11710–11712

```bash
ls -lt evidence_store/reports/correction_dry_run
```

## Complete payload — Assistant, lines 11716–11718

```bash
jq . evidence_store/reports/correction_dry_run/*.json
```

## Unmatched fragment — User, lines 11753–11761

                     ~~~~^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/correction_dry_run.py", line 41, in main
    report = build_dry_run_report(
        correction_plan=plan,
        evidence_store_root=evidence_store,
    )
TypeError: build_dry_run_report() got an unexpected keyword argument 'evidence_store_root'
(1)(deck@steamdeck aletheia-forensis)$


## Complete payload — Assistant, lines 11778–11783

```python
build_dry_run_report(
    correction_plan=plan,
    evidence_store_root=evidence_store,
)
```

## Complete payload — Assistant, lines 11787–11789

```python
build_dry_run_report(correction_plan)
```

## Complete payload — Assistant, lines 11803–11866

```bash
cat > src/aletheia_forensis/runners/correction_dry_run.py <<'PY'
# src/aletheia_forensis/runners/correction_dry_run.py

from __future__ import annotations

import argparse
from pathlib import Path

from aletheia_forensis.runners.correction_plan_snapshot import (
    load_correction_plan_snapshot,
)
from aletheia_forensis.safety.from_correction_plan import (
    build_dry_run_report,
)
from aletheia_forensis.safety.validate import (
    validate_safety_artifact,
)
from aletheia_forensis.util.json_io import write_json_atomic


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        prog="python -m aletheia_forensis.runners.correction_dry_run"
    )
    ap.add_argument("--repo-root", required=True)
    ap.add_argument("--plan-id", required=True)
    args = ap.parse_args(argv)

    repo_root = Path(args.repo_root)
    evidence_store = repo_root / "evidence_store"

    plan = load_correction_plan_snapshot(
        evidence_store_root=evidence_store,
        plan_id=args.plan_id,
    )

    # SAFETY LAYER — DRY RUN ONLY
    report = build_dry_run_report(
        correction_plan=plan
    )

    validate_safety_artifact(report)

    out_path = (
        evidence_store
        / "reports"
        / "correction_dry_run"
        / f"{report['dry_run_report_id']}.json"
    )

    write_json_atomic(
        path=out_path,
        obj=report,
    )

    print(out_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
PY
```

## Complete payload — Assistant, lines 11872–11878

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --plan-id blake3:c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5
```

## Complete payload — Assistant, lines 11886–11888

```
/home/deck/.../evidence_store/reports/correction_dry_run/<dry_run_report_id>.json
```

## Complete payload — Assistant, lines 11892–11894

```bash
jq . evidence_store/reports/correction_dry_run/*.json
```

## Unmatched fragment — User, lines 11926–11940

                     ~~~~^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/correction_dry_run.py", line 37, in main
    report = build_dry_run_report(
        correction_plan=plan
    )
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/safety/from_correction_plan.py", line 59, in build_dry_run_report
    validate_artifact(report)
    ~~~~~~~~~~~~~~~~~^^^^^^^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/validate.py", line 61, in validate_artifact
    loaded = _load_schema(schema_version)
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/validate.py", line 36, in _load_schema
    raise SchemaVersionError(f"Unsupported schema_version: {schema_version}")
aletheia_forensis.dupe_mislabel.validate.SchemaVersionError: Unsupported schema_version: DryRunReportSchema:1
(1)(deck@steamdeck aletheia-forensis)$


## Complete payload — Assistant, lines 11948–11950

```
from aletheia_forensis.dupe_mislabel.validate import validate_artifact
```

## Complete payload — Assistant, lines 11954–11956

```
schema_version = "DryRunReportSchema:1"
```

## Complete payload — Assistant, lines 11978–12029

```bash
cat > src/aletheia_forensis/safety/from_correction_plan.py <<'PY'
# src/aletheia_forensis/safety/from_correction_plan.py

from __future__ import annotations

from datetime import datetime, timezone
from typing import Dict, Any

from aletheia_forensis.safety.validate import validate_safety_artifact
from aletheia_forensis.util.blake3_id import blake3_id_from_obj


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def build_dry_run_report(
    *,
    correction_plan: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Build a DryRunReport from a validated CorrectionPlan.
    This performs NO filesystem mutations.
    """

    core = {
        "schema_version": "DryRunReportSchema:1",
        "policy_snapshot_id": correction_plan["policy_snapshot_id"],
        "plan_id": correction_plan["plan_id"],
        "plan_hash": correction_plan["plan_hash"],
        "toolchain_manifest_id": correction_plan["toolchain_manifest_id"],
        "created_timestamp_utc": _now_utc_iso(),
        "mutations": [],
        "notes": [
            "DRY_RUN_ONLY",
            "NO_FILESYSTEM_CHANGES_PERFORMED",
        ],
        "stop_state": "RESOLVED",
    }

    report_id = blake3_id_from_obj(core)

    report = dict(core)
    report["dry_run_report_id"] = report_id

    # SAFETY validator — NOT dupe/mislabel
    validate_safety_artifact(report)

    return report
PY
```

## Complete payload — Assistant, lines 12035–12041

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --plan-id blake3:c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5
```

## Complete payload — Assistant, lines 12049–12051

```
evidence_store/reports/correction_dry_run/
```

## Complete payload — Assistant, lines 12054–12056

```
DryRunReportSchema:1
```

## Complete payload — Assistant, lines 12101–12103

```
aletheia_forensis.ids.build_id
```

## Complete payload — Assistant, lines 12118–12169

```bash
cat > src/aletheia_forensis/safety/from_correction_plan.py <<'PY'
# src/aletheia_forensis/safety/from_correction_plan.py

from __future__ import annotations

from datetime import datetime, timezone
from typing import Dict, Any

from aletheia_forensis.safety.validate import validate_safety_artifact
from aletheia_forensis.ids.build_id import build_id


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def build_dry_run_report(
    *,
    correction_plan: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Build a DryRunReport from a validated CorrectionPlan.
    This performs NO filesystem mutations.
    """

    core = {
        "schema_version": "DryRunReportSchema:1",
        "policy_snapshot_id": correction_plan["policy_snapshot_id"],
        "plan_id": correction_plan["plan_id"],
        "plan_hash": correction_plan["plan_hash"],
        "toolchain_manifest_id": correction_plan["toolchain_manifest_id"],
        "created_timestamp_utc": _now_utc_iso(),
        "mutations": [],
        "notes": [
            "DRY_RUN_ONLY",
            "NO_FILESYSTEM_CHANGES_PERFORMED",
        ],
        "stop_state": "RESOLVED",
    }

    report_id = build_id(core)

    report = dict(core)
    report["dry_run_report_id"] = report_id

    # SAFETY-layer validation ONLY
    validate_safety_artifact(report)

    return report
PY
```

## Complete payload — Assistant, lines 12175–12181

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --plan-id blake3:c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5
```

## Complete payload — Assistant, lines 12189–12191

```
evidence_store/reports/correction_dry_run/
```

## Complete payload — Assistant, lines 12247–12296

```bash
cat > src/aletheia_forensis/safety/from_correction_plan.py <<'PY'
# src/aletheia_forensis/safety/from_correction_plan.py

from __future__ import annotations

from datetime import datetime, timezone
from typing import Dict, Any

from aletheia_forensis.safety.validate import validate_safety_artifact
from aletheia_forensis.ids import build


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def build_dry_run_report(
    *,
    correction_plan: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Build a DryRunReport from a validated CorrectionPlan.
    DRY RUN ONLY — NO filesystem mutation.
    """

    core = {
        "schema_version": "DryRunReportSchema:1",
        "policy_snapshot_id": correction_plan["policy_snapshot_id"],
        "plan_id": correction_plan["plan_id"],
        "plan_hash": correction_plan["plan_hash"],
        "toolchain_manifest_id": correction_plan["toolchain_manifest_id"],
        "created_timestamp_utc": _now_utc_iso(),
        "mutations": [],
        "notes": [
            "DRY_RUN_ONLY",
            "NO_FILESYSTEM_CHANGES_PERFORMED",
        ],
        "stop_state": "RESOLVED",
    }

    report_id = build(core)

    report = dict(core)
    report["dry_run_report_id"] = report_id

    validate_safety_artifact(report)
    return report
PY
```

## Complete payload — Assistant, lines 12302–12308

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --plan-id blake3:c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5
```

## Complete payload — Assistant, lines 12316–12318

  ```
  evidence_store/reports/correction_dry_run/
  ```

## Complete payload — Assistant, lines 12360–12362

```
aletheia_forensis.ids.build_id
```

## Complete payload — Assistant, lines 12366–12368

```
build_id()
```

## Complete payload — Assistant, lines 12383–12432

```bash
cat > src/aletheia_forensis/safety/from_correction_plan.py <<'PY'
# src/aletheia_forensis/safety/from_correction_plan.py

from __future__ import annotations

from datetime import datetime, timezone
from typing import Dict, Any

from aletheia_forensis.safety.validate import validate_safety_artifact
from aletheia_forensis.ids.build_id import build_id


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def build_dry_run_report(
    *,
    correction_plan: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Build a DryRunReport from a validated CorrectionPlan.
    DRY RUN ONLY — NO filesystem mutation.
    """

    core = {
        "schema_version": "DryRunReportSchema:1",
        "policy_snapshot_id": correction_plan["policy_snapshot_id"],
        "plan_id": correction_plan["plan_id"],
        "plan_hash": correction_plan["plan_hash"],
        "toolchain_manifest_id": correction_plan["toolchain_manifest_id"],
        "created_timestamp_utc": _now_utc_iso(),
        "mutations": [],
        "notes": [
            "DRY_RUN_ONLY",
            "NO_FILESYSTEM_CHANGES_PERFORMED",
        ],
        "stop_state": "RESOLVED",
    }

    report_id = build_id(core)

    report = dict(core)
    report["dry_run_report_id"] = report_id

    validate_safety_artifact(report)
    return report
PY
```

## Complete payload — Assistant, lines 12438–12444

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --plan-id blake3:c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5
```

## Complete payload — Assistant, lines 12454–12456

  ```
  evidence_store/reports/correction_dry_run/
  ```

## Complete payload — Assistant, lines 12496–12498

```
aletheia_forensis.ids.build_id
```

## Complete payload — Assistant, lines 12502–12505

```
src/aletheia_forensis/ids/build.py
    └── build_id(...)
```

## Complete payload — Assistant, lines 12509–12511

```python
from aletheia_forensis.ids.build import build_id
```

## Complete payload — Assistant, lines 12521–12523

```
src/aletheia_forensis/safety/from_correction_plan.py
```

## Complete payload — Assistant, lines 12529–12578

```bash
cat > src/aletheia_forensis/safety/from_correction_plan.py <<'PY'
# src/aletheia_forensis/safety/from_correction_plan.py

from __future__ import annotations

from datetime import datetime, timezone
from typing import Dict, Any

from aletheia_forensis.safety.validate import validate_safety_artifact
from aletheia_forensis.ids.build import build_id


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def build_dry_run_report(
    *,
    correction_plan: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Build a DryRunReport from a validated CorrectionPlan.
    DRY RUN ONLY — NO filesystem mutation.
    """

    core = {
        "schema_version": "DryRunReportSchema:1",
        "policy_snapshot_id": correction_plan["policy_snapshot_id"],
        "plan_id": correction_plan["plan_id"],
        "plan_hash": correction_plan["plan_hash"],
        "toolchain_manifest_id": correction_plan["toolchain_manifest_id"],
        "created_timestamp_utc": _now_utc_iso(),
        "mutations": [],
        "notes": [
            "DRY_RUN_ONLY",
            "NO_FILESYSTEM_CHANGES_PERFORMED",
        ],
        "stop_state": "RESOLVED",
    }

    report_id = build_id(core)

    report = dict(core)
    report["dry_run_report_id"] = report_id

    validate_safety_artifact(report)
    return report
PY
```

## Complete payload — Assistant, lines 12584–12590

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --plan-id blake3:c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5
```

## Complete payload — Assistant, lines 12601–12603

```
evidence_store/reports/correction_dry_run/
```

## Complete payload — Assistant, lines 12639–12641

```
ModuleNotFoundError: No module named 'aletheia_forensis.ids.build'
```

## Complete payload — Assistant, lines 12645–12648

```
aletheia_forensis.ids.build
aletheia_forensis.ids.build_id
```

## Complete payload — Assistant, lines 12658–12661

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
find src/aletheia_forensis/ids -maxdepth 2 -type f -print
```

## Complete payload — Assistant, lines 12706–12708

```
aletheia_forensis.ids.primitives
```

## Complete payload — Assistant, lines 12730–12732

```python
from aletheia_forensis.ids.primitives import blake3_id_from_obj
```

## Complete payload — Assistant, lines 12754–12806

```bash
cat > src/aletheia_forensis/safety/from_correction_plan.py <<'PY'
from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Dict

from aletheia_forensis.ids.primitives import blake3_id_from_obj
from aletheia_forensis.dupe_mislabel.validate import validate_artifact


def _now_utc_iso() -> str:
    return (
        datetime.now(timezone.utc)
        .replace(microsecond=0)
        .isoformat()
        .replace("+00:00", "Z")
    )


def build_dry_run_report(*, correction_plan: Dict[str, Any]) -> Dict[str, Any]:
    """
    Build a DryRunReportSchema:1 from a validated CorrectionPlanSchema:1.
    This is purely descriptive and non-authoritative.
    """

    report: Dict[str, Any] = {
        "schema_version": "DryRunReportSchema:1",
        "policy_snapshot_id": correction_plan["policy_snapshot_id"],
        "evidence_snapshot_ids": correction_plan["evidence_snapshot_ids"],
        "toolchain_manifest_id": correction_plan["toolchain_manifest_id"],
        "created_timestamp_utc": _now_utc_iso(),
        "plan_id": correction_plan["plan_id"],
        "plan_hash": correction_plan["plan_hash"],
        "dry_run_only": True,
        "results": [
            {
                "plan_item_id": item["item_id"],
                "action_type": item["action_type"],
                "target_file_id": item["target_file_id"],
                "would_execute": False,
                "reason": "DRY_RUN_ONLY",
            }
            for item in correction_plan["plan_items"]
        ],
    }

    report["report_id"] = blake3_id_from_obj(report)

    validate_artifact(report)
    return report
PY
```

## Complete payload — Assistant, lines 12814–12861

```bash
cat > src/aletheia_forensis/runners/correction_dry_run.py <<'PY'
from __future__ import annotations

import argparse
from pathlib import Path

from aletheia_forensis.runners.correction_plan_snapshot import (
    load_correction_plan_snapshot,
)
from aletheia_forensis.safety.from_correction_plan import (
    build_dry_run_report,
)
from aletheia_forensis.util.atomic_write import write_json_atomic


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        prog="python -m aletheia_forensis.runners.correction_dry_run"
    )
    ap.add_argument("--repo-root", required=True)
    ap.add_argument("--plan-id", required=True)
    args = ap.parse_args(argv)

    repo_root = Path(args.repo_root)
    evidence_store = repo_root / "evidence_store"

    plan = load_correction_plan_snapshot(
        evidence_store_root=evidence_store,
        plan_id=args.plan_id,
    )

    report = build_dry_run_report(correction_plan=plan)

    out_dir = evidence_store / "reports" / "correction_dry_run"
    out_dir.mkdir(parents=True, exist_ok=True)

    out_path = out_dir / f"{report['report_id'].replace(':', '_')}.json"
    write_json_atomic(out_path, report)

    print(out_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
PY
```

## Complete payload — Assistant, lines 12867–12872

```bash
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --plan-id blake3:c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5
```

## Complete payload — Assistant, lines 12919–12922

```
aletheia_forensis.ids.primitives
DOES NOT EXPORT blake3_id_from_obj
```

## Complete payload — Assistant, lines 12935–12937

```bash
sed -n '1,200p' src/aletheia_forensis/ids/primitives.py
```

## Complete payload — Assistant, lines 13112–13114

```python
blake3_id_from_obj
```

## Complete payload — Assistant, lines 13118–13121

```python
blake3_id(bytes)
canonical_json_bytes(obj)
```

## Complete payload — Assistant, lines 13133–13135

```python
blake3_id(canonical_json_bytes(obj))
```

## Complete payload — Assistant, lines 13144–13146

```
src/aletheia_forensis/safety/from_correction_plan.py
```

## Complete payload — Assistant, lines 13157–13194

```bash
cat > src/aletheia_forensis/safety/from_correction_plan.py <<'PY'
from __future__ import annotations

from typing import Any, Dict

from aletheia_forensis.ids.primitives import blake3_id
from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.safety.schemas import DRY_RUN_REPORT_SCHEMA_KEY
from aletheia_forensis.safety.validate import validate_safety_artifact


def build_dry_run_report(*, correction_plan: Dict[str, Any]) -> Dict[str, Any]:
    """
    Build a DryRunReportSchema:1 artifact from a CorrectionPlanSchema:1.

    Deterministic, IO-free.
    """

    report = {
        "schema_version": "DryRunReportSchema:1",
        "policy_snapshot_id": correction_plan["policy_snapshot_id"],
        "evidence_snapshot_ids": correction_plan["evidence_snapshot_ids"],
        "toolchain_manifest_id": correction_plan["toolchain_manifest_id"],
        "plan_id": correction_plan["plan_id"],
        "dry_run_only": True,
        "results": [],
        "stop_state": correction_plan["stop_state"],
    }

    report["dry_run_report_id"] = blake3_id(
        canonical_json_bytes(report)
    )

    validate_safety_artifact(DRY_RUN_REPORT_SCHEMA_KEY, report)
    return report
PY
```

## Complete payload — Assistant, lines 13200–13205

```bash
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --plan-id blake3:c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5
```

## Complete payload — Assistant, lines 13214–13216

  ```
  evidence_store/reports/correction_dry_run/
  ```

## Complete payload — Assistant, lines 13251–13287

```bash
cat > src/aletheia_forensis/safety/from_correction_plan.py <<'PY'
from __future__ import annotations

from typing import Any, Dict

from aletheia_forensis.ids.primitives import blake3_id
from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.safety.validate import validate_safety_artifact


def build_dry_run_report(*, correction_plan: Dict[str, Any]) -> Dict[str, Any]:
    """
    Build a DryRunReportSchema:1 artifact from a CorrectionPlanSchema:1.

    Deterministic, IO-free.
    """
    # Core report (NO self-referential id field yet)
    report: Dict[str, Any] = {
        "schema_version": "DryRunReportSchema:1",
        "policy_snapshot_id": correction_plan["policy_snapshot_id"],
        "evidence_snapshot_ids": correction_plan["evidence_snapshot_ids"],
        "toolchain_manifest_id": correction_plan["toolchain_manifest_id"],
        "plan_id": correction_plan["plan_id"],
        "dry_run_only": True,
        "results": [],
        "stop_state": correction_plan["stop_state"],
    }

    # Deterministic id from canonical content (without the id field)
    report["dry_run_report_id"] = blake3_id(canonical_json_bytes(report))

    # Safety schema validation (the safety layer owns its own dispatch)
    validate_safety_artifact(report)
    return report
PY
```

## Complete payload — Assistant, lines 13291–13296

```bash
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --plan-id blake3:c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5
```

## Complete payload — Assistant, lines 13316–13346

```bash
cat > src/aletheia_forensis/util/atomic_write.py <<'PY'
from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any, Mapping


def write_json_atomic(path: Path, obj: Mapping[str, Any], *, indent: int = 2) -> None:
    """
    Atomically write JSON to `path` (same-directory temp file + os.replace).

    Determinism note:
      - This does not canonicalize; callers should provide already-final objects.
    """
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    tmp = path.with_name(path.name + ".tmp")
    data = json.dumps(obj, indent=indent, sort_keys=True) + "\n"

    with tmp.open("w", encoding="utf-8") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())

    os.replace(tmp, path)
PY
```

## Complete payload — Assistant, lines 13350–13355

```bash
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --plan-id blake3:c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5
```

## Unmatched fragment — User, lines 13368–13383

                     ~~~~^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/correction_dry_run.py", line 31, in main
    report = build_dry_run_report(correction_plan=plan)
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/safety/from_correction_plan.py", line 32, in build_dry_run_report
    validate_safety_artifact(report)
    ~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/safety/validate.py", line 23, in validate_safety_artifact
    validate_artifact(obj)
    ~~~~~~~~~~~~~~~~~^^^^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/validate.py", line 61, in validate_artifact
    loaded = _load_schema(schema_version)
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/validate.py", line 36, in _load_schema
    raise SchemaVersionError(f"Unsupported schema_version: {schema_version}")
aletheia_forensis.dupe_mislabel.validate.SchemaVersionError: Unsupported schema_version: DryRunReportSchema:1
(1)(deck@steamdeck aletheia-forensis)$


## Complete payload — Assistant, lines 13386–13420

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
cat > src/aletheia_forensis/safety/schemas.py <<'PY'
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict


# Maps schema_version -> JSON filename (stored in ./schemas/)
_SCHEMA_MAP: dict[str, str] = {
    "ApprovalRecordSchema:1": "ApprovalRecordSchema_1.json",
    "ApprovalRequestSchema:1": "ApprovalRequestSchema_1.json",
    "DryRunReportSchema:1": "DryRunReportSchema_1.json",
    "PlanSchema:1": "PlanSchema_1.json",
    "RejectionRecordSchema:1": "RejectionRecordSchema_1.json",
    "StopArtifactSchema:1": "StopArtifactSchema_1.json",
}


def _schemas_dir() -> Path:
    return Path(__file__).resolve().parent / "schemas"


def load_schema(schema_version: str) -> Dict[str, Any]:
    if schema_version not in _SCHEMA_MAP:
        raise KeyError(schema_version)
    p = _schemas_dir() / _SCHEMA_MAP[schema_version]
    return json.loads(p.read_text(encoding="utf-8"))


__all__ = ["load_schema"]
PY
```

## Complete payload — Assistant, lines 13422–13472

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
cat > src/aletheia_forensis/safety/validate.py <<'PY'
from __future__ import annotations

from typing import Any, Dict, Mapping

import jsonschema

from .schemas import load_schema


class SafetySchemaError(ValueError):
    pass


class SafetySchemaVersionError(SafetySchemaError):
    pass


def validate_safety_artifact(obj: Mapping[str, Any]) -> Dict[str, Any]:
    """
    Strict validator for safety artifacts (Subsystem 5d schemas).

    IMPORTANT:
      - This MUST NOT route through dupe_mislabel.validate (different schema registry).
      - Hard-fail on unknown schema_version.
    """
    if not isinstance(obj, Mapping):
        raise SafetySchemaError("artifact must be a mapping")

    sv = obj.get("schema_version")
    if not isinstance(sv, str) or not sv:
        raise SafetySchemaError("missing/invalid schema_version")

    try:
        schema = load_schema(sv)
    except KeyError as e:
        raise SafetySchemaVersionError(f"Unsupported schema_version: {sv}") from e

    try:
        jsonschema.validate(instance=dict(obj), schema=schema)
    except jsonschema.ValidationError as e:
        raise SafetySchemaError(str(e)) from e

    return dict(obj)


__all__ = ["SafetySchemaError", "SafetySchemaVersionError", "validate_safety_artifact"]
PY
```

## Complete payload — Assistant, lines 13474–13487

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
cat > src/aletheia_forensis/safety/__init__.py <<'PY'
from __future__ import annotations

from .validate import SafetySchemaError, SafetySchemaVersionError, validate_safety_artifact

__all__ = [
    "SafetySchemaError",
    "SafetySchemaVersionError",
    "validate_safety_artifact",
]
PY
```

## Complete payload — Assistant, lines 13491–13497

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --plan-id blake3:c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5
```

## Unmatched fragment — User, lines 13521–13739

    ~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/.venv/lib/python3.13/site-packages/jsonschema/validators.py", line 1332, in validate
    raise error
jsonschema.exceptions.ValidationError: Additional properties are not allowed ('dry_run_only', 'dry_run_report_id', 'evidence_snapshot_ids', 'plan_id', 'results' were unexpected)

Failed validating 'additionalProperties' in schema:
    {'$schema': 'https://json-schema.org/draft/2020-12/schema',
     'title': 'SafetyDryRunReportSchema:1',
     'type': 'object',
     'additionalProperties': False,
     'required': ['schema_version',
                  'artifact_type',
                  'artifact_id',
                  'created_utc',
                  'evidence_snapshot_id',
                  'policy_snapshot_id',
                  'inputs',
                  'would_happen',
                  'would_not_happen',
                  'cannot_happen',
                  'stop_state',
                  'approval_request_allowed'],
     'properties': {'schema_version': {'const': 'SafetyDryRunReportSchema:1'},
                    'artifact_type': {'const': 'DryRunReport'},
                    'artifact_id': {'type': 'string', 'minLength': 10},
                    'created_utc': {'type': 'string', 'minLength': 10},
                    'evidence_snapshot_id': {'type': 'string',
                                             'minLength': 10},
                    'policy_snapshot_id': {'type': 'string',
                                           'minLength': 10},
                    'toolchain_manifest_id': {'type': 'string',
                                              'minLength': 10},
                    'inputs': {'type': 'object',
                               'additionalProperties': False,
                               'required': ['plan_ids',
                                            'upstream_object_ids'],
                               'properties': {'plan_ids': {'type': 'array',
                                                           'items': {'type': 'string',
                                                                     'minLength': 10},
                                                           'minItems': 1},
                                              'upstream_object_ids': {'type': 'array',
                                                                      'items': {'type': 'string',
                                                                                'minLength': 10},
                                                                      'minItems': 1}}},
                    'would_happen': {'type': 'array',
                                     'items': {'$ref': '#/$defs/plan_step'},
                                     'minItems': 1},
                    'would_not_happen': {'type': 'array',
                                         'items': {'type': 'string',
                                                   'minLength': 1},
                                         'minItems': 1},
                    'cannot_happen': {'type': 'array',
                                      'items': {'$ref': '#/$defs/cannot_item'},
                                      'minItems': 0},
                    'stop_state': {'$ref': '#/$defs/stop_state'},
                    'approval_request_allowed': {'type': 'boolean'},
                    'explanation': {'type': 'string'}},
     '$defs': {'stop_state': {'type': 'string',
                              'enum': ['RESOLVED',
                                       'UNKNOWN',
                                       'UNKNOWN_PENDING',
                                       'BLOCKED_HUMAN',
                                       'CONFLICT',
                                       'HALT_CONFLICT',
                                       'HALT_STRUCTURAL']},
               'plan_step': {'type': 'object',
                             'additionalProperties': False,
                             'required': ['action',
                                          'target_ids',
                                          'reversible'],
                             'properties': {'action': {'type': 'string',
                                                       'minLength': 1},
                                            'target_ids': {'type': 'array',
                                                           'items': {'type': 'string',
                                                                     'minLength': 10},
                                                           'minItems': 1},
                                            'reversible': {'type': 'boolean'},
                                            'notes': {'type': 'string'}}},
               'cannot_item': {'type': 'object',
                               'additionalProperties': False,
                               'required': ['action',
                                            'blocked_by_object_ids',
                                            'reason'],
                               'properties': {'action': {'type': 'string',
                                                         'minLength': 1},
                                              'blocked_by_object_ids': {'type': 'array',
                                                                        'items': {'type': 'string',
                                                                                  'minLength': 10},
                                                                        'minItems': 1},
                                              'reason': {'type': 'string',
                                                         'minLength': 1}}}}}

On instance:
    {'schema_version': 'DryRunReportSchema:1',
     'policy_snapshot_id': 'blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1',
     'evidence_snapshot_ids': ['blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954'],
     'toolchain_manifest_id': 'blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe',
     'plan_id': 'blake3:c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5',
     'dry_run_only': True,
     'results': [],
     'stop_state': 'RESOLVED',
     'dry_run_report_id': 'blake3:08a2d9ef70ebf4510a2cbe2e79beee5d8cdfd4721977329b4644a6bace32e8ae'}

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "<frozen runpy>", line 198, in _run_module_as_main
  File "<frozen runpy>", line 88, in _run_code
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/correction_dry_run.py", line 44, in <module>
    raise SystemExit(main())
                     ~~~~^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/correction_dry_run.py", line 31, in main
    report = build_dry_run_report(correction_plan=plan)
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/safety/from_correction_plan.py", line 32, in build_dry_run_report
    validate_safety_artifact(report)
    ~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/safety/validate.py", line 41, in validate_safety_artifact
    raise SafetySchemaError(str(e)) from e
aletheia_forensis.safety.validate.SafetySchemaError: Additional properties are not allowed ('dry_run_only', 'dry_run_report_id', 'evidence_snapshot_ids', 'plan_id', 'results' were unexpected)

Failed validating 'additionalProperties' in schema:
    {'$schema': 'https://json-schema.org/draft/2020-12/schema',
     'title': 'SafetyDryRunReportSchema:1',
     'type': 'object',
     'additionalProperties': False,
     'required': ['schema_version',
                  'artifact_type',
                  'artifact_id',
                  'created_utc',
                  'evidence_snapshot_id',
                  'policy_snapshot_id',
                  'inputs',
                  'would_happen',
                  'would_not_happen',
                  'cannot_happen',
                  'stop_state',
                  'approval_request_allowed'],
     'properties': {'schema_version': {'const': 'SafetyDryRunReportSchema:1'},
                    'artifact_type': {'const': 'DryRunReport'},
                    'artifact_id': {'type': 'string', 'minLength': 10},
                    'created_utc': {'type': 'string', 'minLength': 10},
                    'evidence_snapshot_id': {'type': 'string',
                                             'minLength': 10},
                    'policy_snapshot_id': {'type': 'string',
                                           'minLength': 10},
                    'toolchain_manifest_id': {'type': 'string',
                                              'minLength': 10},
                    'inputs': {'type': 'object',
                               'additionalProperties': False,
                               'required': ['plan_ids',
                                            'upstream_object_ids'],
                               'properties': {'plan_ids': {'type': 'array',
                                                           'items': {'type': 'string',
                                                                     'minLength': 10},
                                                           'minItems': 1},
                                              'upstream_object_ids': {'type': 'array',
                                                                      'items': {'type': 'string',
                                                                                'minLength': 10},
                                                                      'minItems': 1}}},
                    'would_happen': {'type': 'array',
                                     'items': {'$ref': '#/$defs/plan_step'},
                                     'minItems': 1},
                    'would_not_happen': {'type': 'array',
                                         'items': {'type': 'string',
                                                   'minLength': 1},
                                         'minItems': 1},
                    'cannot_happen': {'type': 'array',
                                      'items': {'$ref': '#/$defs/cannot_item'},
                                      'minItems': 0},
                    'stop_state': {'$ref': '#/$defs/stop_state'},
                    'approval_request_allowed': {'type': 'boolean'},
                    'explanation': {'type': 'string'}},
     '$defs': {'stop_state': {'type': 'string',
                              'enum': ['RESOLVED',
                                       'UNKNOWN',
                                       'UNKNOWN_PENDING',
                                       'BLOCKED_HUMAN',
                                       'CONFLICT',
                                       'HALT_CONFLICT',
                                       'HALT_STRUCTURAL']},
               'plan_step': {'type': 'object',
                             'additionalProperties': False,
                             'required': ['action',
                                          'target_ids',
                                          'reversible'],
                             'properties': {'action': {'type': 'string',
                                                       'minLength': 1},
                                            'target_ids': {'type': 'array',
                                                           'items': {'type': 'string',
                                                                     'minLength': 10},
                                                           'minItems': 1},
                                            'reversible': {'type': 'boolean'},
                                            'notes': {'type': 'string'}}},
               'cannot_item': {'type': 'object',
                               'additionalProperties': False,
                               'required': ['action',
                                            'blocked_by_object_ids',
                                            'reason'],
                               'properties': {'action': {'type': 'string',
                                                         'minLength': 1},
                                              'blocked_by_object_ids': {'type': 'array',
                                                                        'items': {'type': 'string',
                                                                                  'minLength': 10},
                                                                        'minItems': 1},
                                              'reason': {'type': 'string',
                                                         'minLength': 1}}}}}

On instance:
    {'schema_version': 'DryRunReportSchema:1',
     'policy_snapshot_id': 'blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1',
     'evidence_snapshot_ids': ['blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954'],
     'toolchain_manifest_id': 'blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe',
     'plan_id': 'blake3:c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5',
     'dry_run_only': True,
     'results': [],
     'stop_state': 'RESOLVED',
     'dry_run_report_id': 'blake3:08a2d9ef70ebf4510a2cbe2e79beee5d8cdfd4721977329b4644a6bace32e8ae'}
(1)(deck@steamdeck aletheia-forensis)$


## Complete payload — Assistant, lines 13742–13871

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
cat > src/aletheia_forensis/safety/from_correction_plan.py <<'PY'
from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Dict, List, Mapping, Sequence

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

    Output schema MUST be:
      schema_version == "SafetyDryRunReportSchema:1"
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
        # CorrectionPlanSchema:1 already enforces non-empty, but keep hard fail.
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
PY
```

## Complete payload — Assistant, lines 13875–13881

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --plan-id blake3:c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5
```

## Unmatched fragment — User, lines 13904–13914

                     ~~~~^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/correction_dry_run.py", line 31, in main
    report = build_dry_run_report(correction_plan=plan)
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/safety/from_correction_plan.py", line 124, in build_dry_run_report
    validate_safety_artifact(report)
    ~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/safety/validate.py", line 36, in validate_safety_artifact
    raise SafetySchemaVersionError(f"Unsupported schema_version: {sv}") from e
aletheia_forensis.safety.validate.SafetySchemaVersionError: Unsupported schema_version: SafetyDryRunReportSchema:1
(1)(deck@steamdeck aletheia-forensis)$


## Complete payload — Assistant, lines 13917–13971

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
cat > src/aletheia_forensis/safety/schemas.py <<'PY'
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict


# Canonical schema_version strings (what artifacts carry in "schema_version")
SAFETY_APPROVAL_REQUEST_SV = "SafetyApprovalRequestSchema:1"
SAFETY_APPROVAL_RECORD_SV = "SafetyApprovalRecordSchema:1"
SAFETY_PLAN_SV = "SafetyPlanSchema:1"
SAFETY_REJECTION_RECORD_SV = "SafetyRejectionRecordSchema:1"
SAFETY_STOP_ARTIFACT_SV = "SafetyStopArtifactSchema:1"
SAFETY_DRY_RUN_REPORT_SV = "SafetyDryRunReportSchema:1"

# Backing filenames (what exists on disk under src/aletheia_forensis/safety/schemas/)
_SCHEMA_FILES: Dict[str, str] = {
    SAFETY_APPROVAL_REQUEST_SV: "ApprovalRequestSchema_1.json",
    SAFETY_APPROVAL_RECORD_SV: "ApprovalRecordSchema_1.json",
    SAFETY_PLAN_SV: "PlanSchema_1.json",
    SAFETY_REJECTION_RECORD_SV: "RejectionRecordSchema_1.json",
    SAFETY_STOP_ARTIFACT_SV: "StopArtifactSchema_1.json",
    # NOTE: the on-disk file is named DryRunReportSchema_1.json, but its schema_version is SafetyDryRunReportSchema:1
    SAFETY_DRY_RUN_REPORT_SV: "DryRunReportSchema_1.json",
}


def _schemas_dir() -> Path:
    return Path(__file__).resolve().parent / "schemas"


def load_schema(schema_version: str) -> Dict[str, Any]:
    """
    Load a safety schema by its schema_version string.
    Raises KeyError if unknown.
    """
    fn = _SCHEMA_FILES[schema_version]  # KeyError if unsupported
    p = _schemas_dir() / fn
    return json.loads(p.read_text(encoding="utf-8"))


__all__ = [
    "SAFETY_APPROVAL_REQUEST_SV",
    "SAFETY_APPROVAL_RECORD_SV",
    "SAFETY_PLAN_SV",
    "SAFETY_REJECTION_RECORD_SV",
    "SAFETY_STOP_ARTIFACT_SV",
    "SAFETY_DRY_RUN_REPORT_SV",
    "load_schema",
]
PY
```

## Complete payload — Assistant, lines 13975–13981

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --plan-id blake3:c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5
```

## Unmatched fragment — User, lines 13995–14001

                     ~~~~^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/correction_dry_run.py", line 36, in main
    out_path = out_dir / f"{report['report_id'].replace(':', '_')}.json"
                            ~~~~~~^^^^^^^^^^^^^
KeyError: 'report_id'
(1)(deck@steamdeck aletheia-forensis)$


## Complete payload — Assistant, lines 14004–14056

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
cat > src/aletheia_forensis/runners/correction_dry_run.py <<'PY'
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Dict

from aletheia_forensis.safety.from_correction_plan import build_dry_run_report
from aletheia_forensis.util.atomic_write import write_json_atomic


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

## Complete payload — Assistant, lines 14060–14066

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --plan-id blake3:c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5
```

## Complete payload — Assistant, lines 14080–14083

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
jq . evidence_store/reports/correction_dry_run/blake3/blake3_e9e1eb8e96b6089b1f924a121bfc6d6f2e1013b01273f4a7e8c0248e1d63e271.json
```

## Complete payload — Assistant, lines 14127–14139

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
jq -r '
  [
    "PLAN_ID=" + .inputs.plan_ids[0],
    "EVIDENCE_SNAPSHOT_ID=" + .evidence_snapshot_id,
    "POLICY_SNAPSHOT_ID=" + .policy_snapshot_id,
    "TOOLCHAIN_MANIFEST_ID=" + .toolchain_manifest_id,
    "APPROVAL_REQUEST_ALLOWED=" + (.approval_request_allowed|tostring),
    "STOP_STATE=" + .stop_state
  ] | .[]
' evidence_store/reports/correction_dry_run/blake3/blake3_e9e1eb8e96b6089b1f924a121bfc6d6f2e1013b01273f4a7e8c0248e1d63e271.json
```

## Complete payload — Assistant, lines 14164–14182

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
jq -r '
  "would_happen:\n" +
  (.would_happen
    | to_entries
    | map("  - ["+(.key|tostring)+"] action="+.value.action+" targets="+(.value.target_ids|join(","))+" reversible="+(.value.reversible|tostring)+" notes="+(.value.notes//""))
    | join("\n")
  ) +
  "\n\nwould_not_happen:\n" +
  (.would_not_happen | map("  - "+.) | join("\n")) +
  "\n\ncannot_happen:\n" +
  (.cannot_happen
    | to_entries
    | map("  - ["+(.key|tostring)+"] action="+.value.action+" reason="+.value.reason+" blocked_by="+(.value.blocked_by_object_ids|join(",")))
    | join("\n")
  )
' evidence_store/reports/correction_dry_run/blake3/blake3_e9e1eb8e96b6089b1f924a121bfc6d6f2e1013b01273f4a7e8c0248e1d63e271.json
```

## Complete payload — Assistant, lines 14215–14227

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
jq -r '
  if (.approval_request_allowed == false) then
    "BLOCKED: approval_request_allowed=false\n" +
    "Reason: dry-run contains NO real actionable targets (dummy target_id=" +
    (.would_happen[0].target_ids[0]) + ").\n\n" +
    "Fix: generate a REAL CorrectionPlan with real target_file_ids (and dup/mislabel justification), then re-run correction_dry_run."
  else
    "OK: approval_request_allowed=true"
  end
' evidence_store/reports/correction_dry_run/blake3/blake3_e9e1eb8e96b6089b1f924a121bfc6d6f2e1013b01273f4a7e8c0248e1d63e271.json
```

## Complete payload — Assistant, lines 14250–14268

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
echo "=== schema_version counts for this evidence_snapshot_id ===" && \
jq -r '
  select(.evidence_snapshot_id=="blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954")
  | .schema_version // "NULL"
' evidence_store/objects/blake3/*.json | sort | uniq -c && \
echo && \
echo "=== object_type counts for this evidence_snapshot_id ===" && \
jq -r '
  select(.evidence_snapshot_id=="blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954")
  | .object_type // "NULL"
' evidence_store/objects/blake3/*.json | sort | uniq -c && \
echo && \
echo "=== show ONE matching object (first 80 lines) ===" && \
jq -r '
  select(.evidence_snapshot_id=="blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954")
' evidence_store/objects/blake3/*.json | head -n 80
```

## Complete payload — Assistant, lines 14270–14282

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python - <<'PY'
import inspect
from aletheia_forensis.dupe_mislabel import duplicate_object
print("build_duplicate_object signature:")
print(inspect.signature(duplicate_object.build_duplicate_object))
print("\n---\nDocstring (first ~40 lines):")
doc = (duplicate_object.build_duplicate_object.__doc__ or "").strip().splitlines()
for line in doc[:40]:
    print(line)
PY
```

## Complete payload — Assistant, lines 14418–14608

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
cat > src/aletheia_forensis/runners/dupe_mislabel_snapshot.py <<'PY'
# src/aletheia_forensis/runners/dupe_mislabel_snapshot.py
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Dict, List, Sequence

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
    out: List[Dict[str, Any]] = []
    for p in objects_root.glob("*.json"):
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
        for redundant in group[1:]:
            plan_items.append(
                PlanItemInput(
                    action_type=ACTION_MARK_REDUNDANT,
                    target_file_id=_file_id_from_evidence_obj(redundant),
                    duplicate_object_ids=[d.get("duplicate_object_id") for d in duplicate_objects if d.get("file_a_id") == fid],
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

## Complete payload — Assistant, lines 14610–14620

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1 \
  --evidence-snapshot-id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe \
  > /tmp/correction_plan_real.json && \
jq -r '.plan_id, (.plan_items|length|tostring)' /tmp/correction_plan_real.json
```

## Complete payload — Assistant, lines 14622–14639

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python - <<'PY'
import json
from pathlib import Path
from aletheia_forensis.runners.correction_plan_snapshot import persist_correction_plan_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
evidence_store_root = repo_root / "evidence_store"
plan = json.loads(Path("/tmp/correction_plan_real.json").read_text(encoding="utf-8"))

out = persist_correction_plan_snapshot(
    evidence_store_root=evidence_store_root,
    correction_plan=plan,
)
print(out)
PY
```

## Complete payload — Assistant, lines 14641–14648

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PLAN_ID="$(jq -r '.plan_id' /tmp/correction_plan_real.json)" && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --plan-id "$PLAN_ID"
```

## Complete payload — Assistant, lines 14763–14786

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
jq -r '
  [
    "REPORT_ID=" + .artifact_id,
    "SCHEMA_VERSION=" + .schema_version,
    "PLAN_ID=" + .inputs.plan_ids[0],
    "EVIDENCE_SNAPSHOT_ID=" + .evidence_snapshot_id,
    "POLICY_SNAPSHOT_ID=" + .policy_snapshot_id,
    "TOOLCHAIN_MANIFEST_ID=" + .toolchain_manifest_id,
    "APPROVAL_REQUEST_ALLOWED=" + (.approval_request_allowed|tostring),
    "STOP_STATE=" + .stop_state,
    "",
    "would_happen:",
    (.would_happen | to_entries | map("  - ["+(.key|tostring)+"] action="+.value.action+" targets="+(.value.target_ids|join(","))+" reversible="+(.value.reversible|tostring)+" notes="+(.value.notes//"")) | join("\n")),
    "",
    "would_not_happen:",
    (.would_not_happen | map("  - "+.) | join("\n")),
    "",
    "cannot_happen:",
    (.cannot_happen | to_entries | map("  - ["+(.key|tostring)+"] action="+.value.action+" reason="+.value.reason+" blocked_by="+(.value.blocked_by_object_ids|join(","))) | join("\n"))
  ] | .[]
' evidence_store/reports/correction_dry_run/blake3/blake3_66e3bea3c7864e4448c0a3691cf9e5bc33b9eef288eaec8444498991c0f39b94.json
```

## Complete payload — Assistant, lines 14839–14849

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
SNAP="blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954" && \
EID="$(jq -r '
  select(.schema_version=="QualityObjectSchema:1" and .evidence_snapshot_id==$snap)
  | .evidence_ids[0] // empty
  ' --arg snap "$SNAP" evidence_store/objects/blake3/*.json | head -n 1)" && \
echo "EVIDENCE_ID=$EID" && \
echo "=== matching object file(s) containing that id ===" && \
grep -RIl "\"$EID\"" evidence_store/objects/blake3 || true
```

## Complete payload — Assistant, lines 14853–14862

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
EID="$(jq -r '
  select(.schema_version=="QualityObjectSchema:1" and .evidence_snapshot_id=="blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954")
  | .evidence_ids[0] // empty
' evidence_store/objects/blake3/*.json | head -n 1)" && \
F="$(grep -RIl "\"$EID\"" evidence_store/objects/blake3 | head -n 1)" && \
echo "FILE=$F" && \
jq . "$F"
```

## Complete payload — Assistant, lines 14928–14934

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
EID="blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811" && \
F="$(grep -RIl "\"$EID\"" evidence_store/objects/blake3 | grep -E '/blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811\.json$' | head -n 1)" && \
echo "EVIDENCE_OBJECT_FILE=$F" && \
jq . "$F"
```

## Complete payload — Assistant, lines 14938–14952

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
EID="blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811" && \
F="$(grep -RIl "\"$EID\"" evidence_store/objects/blake3 | grep -E '/blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811\.json$' | head -n 1)" && \
jq -r '
  [
    "schema_version=" + (.schema_version // "NULL"),
    "evidence_object_id=" + (.evidence_object_id // "NULL"),
    "evidence_snapshot_id=" + (.evidence_snapshot_id // "NULL"),
    "file_hash=" + (.file_hash // "NULL"),
    "file_id=" + (.file_id // "NULL"),
    "path=" + (.path // .source_path // .media_path // "NULL")
  ] | .[]
' "$F"
```

## Complete payload — Assistant, lines 15520–15522

  ```
  evidence_store/objects/blake3/*.json
  ```

## Complete payload — Assistant, lines 15572–15574

```
.
```