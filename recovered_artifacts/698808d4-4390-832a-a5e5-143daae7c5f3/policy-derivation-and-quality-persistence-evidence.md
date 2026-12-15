# Policy derivation, errors and actual QualityObject data

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9g. AI Operator _ Library Doctor_698808d4-4390-832a-a5e5-143daae7c5f3.raw.json` (blob `392c4604e30cdfd743b18ca113692561709eed33`); Markdown blob `e7a0189cccd33c15655db84576e73a3a5721c54b`. Historical evidence only, not new authorization or runtime certification.

## Source user message `c8c4c6db-afb5-4e46-bf32-f7ad24ae66c7`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List

from aletheia_forensis.runners.quality_snapshot import run_quality_snapshot

REPO = Path(".").resolve()
EVIDENCE_STORE = (REPO / "evidence_store").resolve()

POLICY_PATH = REPO / "config/policies/snapshots/blake3/blake3_9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1.json"
EVIDENCE_OBJECT_IDS = [
    "blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811",
    "blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9",
    "blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a",
]

def load_json_by_id(root: Path, artifact_id: str) -> Dict[str, Any]:
    matches = list(root.rglob(f"{artifact_id}.json"))
    if not matches:
        raise SystemExit(f"ERROR: could not find JSON for {artifact_id} under {root}")
    matches.sort(key=lambda p: (len(str(p)), str(p)))
    return json.loads(matches[0].read_text(encoding="utf-8"))

policy_obj = json.loads(POLICY_PATH.read_text(encoding="utf-8"))
evidence_objects: List[Dict[str, Any]] = [load_json_by_id(EVIDENCE_STORE, oid) for oid in EVIDENCE_OBJECT_IDS]

out_paths = run_quality_snapshot(
    root_evidence_dir=EVIDENCE_STORE,
    policy_snapshot=policy_obj,
    evidence_objects=evidence_objects,
)

print("POLICY_SNAPSHOT_PATH:", str(POLICY_PATH))
print("QUALITY_SNAPSHOT_OUTPUTS:")
for p in out_paths:
    print(" -", str(p))
PY
Traceback (most recent call last):
  File "<stdin>", line 29, in <module>
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/quality_snapshot.py", line 87, in run_quality_snapshot
    qo = build_quality_object(**kwargs)
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/quality/build.py", line 34, in build_quality_object
    ec_res = compute_ec(
        evidence_object=evidence_object,
        policy_snapshot=policy_snapshot,
    )
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/quality/ec.py", line 62, in compute_ec
    penalties = _get_ec_penalties(policy_snapshot)
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/quality/ec.py", line 31, in _get_ec_penalties
    raise PolicyPenaltyConfigError("PolicySnapshot missing required key 'ec_penalties'.")
aletheia_forensis.quality.errors.PolicyPenaltyConfigError: PolicySnapshot missing required key 'ec_penalties'.
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `5090451d-2c28-49e0-a174-2c23a1e3c5d7`

(1)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List

from aletheia_forensis.runners.quality_snapshot import run_quality_snapshot

REPO = Path(".").resolve()
EVIDENCE_STORE = (REPO / "evidence_store").resolve()

POLICY_PATH = Path("NEW_POLICY_PATH_HERE").resolve()

EVIDENCE_OBJECT_IDS = [
    "blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811",
    "blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9",
    "blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a",
]

def load_json_by_id(root: Path, artifact_id: str) -> Dict[str, Any]:
    matches = list(root.rglob(f"{artifact_id}.json"))
    if not matches:
        raise SystemExit(f"ERROR: could not find JSON for {artifact_id} under {root}")
    matches.sort(key=lambda p: (len(str(p)), str(p)))
    return json.loads(matches[0].read_text(encoding="utf-8"))

if not POLICY_PATH.exists():
    raise SystemExit(f"ERROR: missing policy snapshot file: {POLICY_PATH}")

policy_obj = json.loads(POLICY_PATH.read_text(encoding="utf-8"))
evidence_objects: List[Dict[str, Any]] = [load_json_by_id(EVIDENCE_STORE, oid) for oid in EVIDENCE_OBJECT_IDS]

out_paths = run_quality_snapshot(
    root_evidence_dir=EVIDENCE_STORE,
    policy_snapshot=policy_obj,
    evidence_objects=evidence_objects,
)

print("POLICY_SNAPSHOT_PATH:", str(POLICY_PATH))
print("QUALITY_SNAPSHOT_OUTPUTS:")
for p in out_paths:
    print(" -", str(p))
PY
ERROR: missing policy snapshot file: /home/deck/ai-computer-diagnostician/aletheia-forensis/NEW_POLICY_PATH_HERE
(1)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
rg -n "def (build|persist)_policy_snapshot" -S src/aletheia_forensis/policy src/aletheia_forensis
src/aletheia_forensis/policy/snapshot_store.py
50:def persist_policy_snapshot(

src/aletheia_forensis/policy/snapshot_store.py
50:def persist_policy_snapshot(
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `bb43bbc3-471f-47ce-9318-b22d18554695`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict

from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot

REPO = Path(".").resolve()
OLD_POLICY_PATH = REPO / "config/policies/snapshots/blake3/blake3_9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1.json"

if not OLD_POLICY_PATH.exists():
    raise SystemExit(f"ERROR: missing old policy snapshot: {OLD_POLICY_PATH}")

old_obj: Dict[str, Any] = json.loads(OLD_POLICY_PATH.read_text(encoding="utf-8"))

policy = old_obj.get("policy")
if not isinstance(policy, dict):
    raise SystemExit("ERROR: old policy snapshot missing dict field 'policy'")

# Add required ec_penalties (empty mapping is fine)
policy = dict(policy)
policy.setdefault("ec_penalties", {})

# Keep the notes, but make it clear this is a derived snapshot
notes = policy.get("notes", "")
policy["notes"] = f"{notes} | derived: add ec_penalties".strip()

# Persist via authoritative store (will assign new policy_snapshot_id + write file)
out_path = persist_policy_snapshot(repo_root=REPO, policy=policy)

print("NEW_POLICY_SNAPSHOT_PATH:", str(out_path))
new_obj = json.loads(Path(out_path).read_text(encoding="utf-8"))
print("NEW_POLICY_SNAPSHOT_ID:", new_obj.get("policy_snapshot_id"))
print("NEW_POLICY_PAYLOAD_HAS_EC_PENALTIES:", "ec_penalties" in (new_obj.get("policy") or {}))
PY
Traceback (most recent call last):
  File "<stdin>", line 30, in <module>
TypeError: persist_policy_snapshot() got an unexpected keyword argument 'repo_root'
(1)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List

from aletheia_forensis.runners.quality_snapshot import run_quality_snapshot

REPO = Path(".").resolve()
EVIDENCE_STORE = (REPO / "evidence_store").resolve()

POLICY_PATH = Path("PASTE_NEW_POLICY_SNAPSHOT_PATH_HERE").resolve()

EVIDENCE_OBJECT_IDS = [
    "blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811",
    "blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9",
    "blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a",
]

def load_json_by_id(root: Path, artifact_id: str) -> Dict[str, Any]:
    matches = list(root.rglob(f"{artifact_id}.json"))
    if not matches:
        raise SystemExit(f"ERROR: could not find JSON for {artifact_id} under {root}")
    matches.sort(key=lambda p: (len(str(p)), str(p)))
    return json.loads(matches[0].read_text(encoding="utf-8"))

if not POLICY_PATH.exists():
    raise SystemExit(f"ERROR: missing policy snapshot file: {POLICY_PATH}")

policy_obj = json.loads(POLICY_PATH.read_text(encoding="utf-8"))
evidence_objects: List[Dict[str, Any]] = [load_json_by_id(EVIDENCE_STORE, oid) for oid in EVIDENCE_OBJECT_IDS]

out_paths = run_quality_snapshot(
    root_evidence_dir=EVIDENCE_STORE,
    policy_snapshot=policy_obj,
    evidence_objects=evidence_objects,
)

print("POLICY_SNAPSHOT_PATH:", str(POLICY_PATH))
print("QUALITY_SNAPSHOT_OUTPUTS:")
for p in out_paths:
    print(" -", str(p))
PY
ERROR: missing policy snapshot file: /home/deck/ai-computer-diagnostician/aletheia-forensis/PASTE_NEW_POLICY_SNAPSHOT_PATH_HERE
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `10f525be-d26e-45ad-8089-f7ad5529dda1`

(1)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import inspect
import json
from pathlib import Path
from typing import Any, Dict

from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot

REPO = Path(".").resolve()
OLD_POLICY_PATH = REPO / "config/policies/snapshots/blake3/blake3_9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1.json"

print("persist_policy_snapshot:", persist_policy_snapshot)
print("sig:", inspect.signature(persist_policy_snapshot))
print("file:", inspect.getsourcefile(persist_policy_snapshot))

if not OLD_POLICY_PATH.exists():
    raise SystemExit(f"ERROR: missing old policy snapshot: {OLD_POLICY_PATH}")

old_obj: Dict[str, Any] = json.loads(OLD_POLICY_PATH.read_text(encoding="utf-8"))
policy = old_obj.get("policy")
if not isinstance(policy, dict):
    raise SystemExit("ERROR: old policy snapshot missing dict field 'policy'")

policy = dict(policy)
policy.setdefault("ec_penalties", {})
notes = policy.get("notes", "")
policy["notes"] = f"{notes} | derived: add ec_penalties".strip()

sig = inspect.signature(persist_policy_snapshot)
params = set(sig.parameters.keys())

kwargs: Dict[str, Any] = {}

# Find the repo/config root parameter name used by THIS implementation.
root_param_candidates = [
    "repo_root", "repo", "root",
    "config_root", "config_dir", "config_path",
    "policy_root", "policy_store_root",
]
root_param = next((p for p in root_param_candidates if p in params), None)
if root_param is not None:
    kwargs[root_param] = REPO

# Policy payload parameter name
policy_param_candidates = ["policy", "policy_dict", "policy_obj", "policy_record"]
policy_param = next((p for p in policy_param_candidates if p in params), None)
if policy_param is None:
    raise SystemExit(f"ERROR: cannot find policy parameter in signature: {sorted(params)}")
kwargs[policy_param] = policy

out_path = persist_policy_snapshot(**kwargs)

print("NEW_POLICY_SNAPSHOT_PATH:", str(out_path))
new_obj = json.loads(Path(out_path).read_text(encoding="utf-8"))
print("NEW_POLICY_SNAPSHOT_ID:", new_obj.get("policy_snapshot_id"))
print("NEW_POLICY_PAYLOAD_HAS_EC_PENALTIES:", "ec_penalties" in (new_obj.get("policy") or {}))
PY
persist_policy_snapshot: <function persist_policy_snapshot at 0x7fb18be95940>
sig: (*, root_config_dir: 'Path', schema_version: 'str', policy_obj: 'Any') -> 'PolicySnapshotRecord'
file: /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/policy/snapshot_store.py
Traceback (most recent call last):
  File "<stdin>", line 52, in <module>
TypeError: persist_policy_snapshot() missing 2 required keyword-only arguments: 'root_config_dir' and 'schema_version'
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `ccae9417-f27f-4cad-97d2-44bf21f5dbf1`

(1)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict

from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot

REPO = Path(".").resolve()
CONFIG = REPO / "config"

OLD_POLICY_PATH = CONFIG / "policies/snapshots/blake3/blake3_9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1.json"
SCHEMA_VERSION = "PolicySnapshotSchema:1"

if not OLD_POLICY_PATH.exists():
    raise SystemExit(f"ERROR: missing old policy snapshot: {OLD_POLICY_PATH}")

old_rec: Dict[str, Any] = json.loads(OLD_POLICY_PATH.read_text(encoding="utf-8"))
policy = old_rec.get("policy")
if not isinstance(policy, dict):
    raise SystemExit("ERROR: old policy snapshot missing dict field 'policy'")

policy = dict(policy)
policy.setdefault("ec_penalties", {})

notes = policy.get("notes", "")
policy["notes"] = f"{notes} | derived: add ec_penalties".strip()

rec = persist_policy_snapshot(
    root_config_dir=CONFIG,
    schema_version=SCHEMA_VERSION,
    policy_obj=policy,
)

# rec may be a dataclass-like record; try common access patterns.
out_path = getattr(rec, "path", None) or getattr(rec, "policy_snapshot_path", None)
policy_snapshot_id = getattr(rec, "policy_snapshot_id", None)

print("NEW_POLICY_SNAPSHOT_ID:", policy_snapshot_id)
print("NEW_POLICY_SNAPSHOT_PATH:", out_path)

# If path wasn’t exposed, locate by id (best-effort).
if out_path is None and isinstance(policy_snapshot_id, str) and policy_snapshot_id:
    snaps = list((CONFIG / "policies/snapshots").rglob(f"{policy_snapshot_id.replace(':','_')}.json")) + \
            list((CONFIG / "policies/snapshots").rglob(f"{policy_snapshot_id}.json"))
    if snaps:
        print("FOUND_POLICY_SNAPSHOT_PATH:", str(sorted(snaps)[0]))
PY
NEW_POLICY_SNAPSHOT_ID: blake3:26b3e7bab060152aec0d0f1d33f61d4b14326d035cdb092d5d7b3773ba358e34
NEW_POLICY_SNAPSHOT_PATH: None
FOUND_POLICY_SNAPSHOT_PATH: /home/deck/ai-computer-diagnostician/aletheia-forensis/config/policies/snapshots/blake3/blake3_26b3e7bab060152aec0d0f1d33f61d4b14326d035cdb092d5d7b3773ba358e34.json
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `f1b9c7c8-5660-46e3-ac3f-f51417d54471`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List

from aletheia_forensis.runners.quality_snapshot import run_quality_snapshot

REPO = Path(".").resolve()
EVIDENCE_STORE = (REPO / "evidence_store").resolve()

POLICY_PATH = REPO / "config/policies/snapshots/blake3/blake3_26b3e7bab060152aec0d0f1d33f61d4b14326d035cdb092d5d7b3773ba358e34.json"

EVIDENCE_OBJECT_IDS = [
    "blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811",
    "blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9",
    "blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a",
]

def load_json_by_id(root: Path, artifact_id: str) -> Dict[str, Any]:
    matches = list(root.rglob(f"{artifact_id}.json"))
    if not matches:
        raise SystemExit(f"ERROR: could not find JSON for {artifact_id} under {root}")
    matches.sort(key=lambda p: (len(str(p)), str(p)))
    return json.loads(matches[0].read_text(encoding="utf-8"))

if not POLICY_PATH.exists():
    raise SystemExit(f"ERROR: missing policy snapshot file: {POLICY_PATH}")

policy_obj = json.loads(POLICY_PATH.read_text(encoding="utf-8"))
evidence_objects: List[Dict[str, Any]] = [load_json_by_id(EVIDENCE_STORE, oid) for oid in EVIDENCE_OBJECT_IDS]

out_paths = run_quality_snapshot(
    root_evidence_dir=EVIDENCE_STORE,
    policy_snapshot=policy_obj,
    evidence_objects=evidence_objects,
)

print("POLICY_SNAPSHOT_PATH:", str(POLICY_PATH))
print("QUALITY_SNAPSHOT_OUTPUTS:")
for p in out_paths:
    print(" -", str(p))
PY
Traceback (most recent call last):
  File "<stdin>", line 33, in <module>
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/quality_snapshot.py", line 87, in run_quality_snapshot
    qo = build_quality_object(**kwargs)
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/quality/build.py", line 34, in build_quality_object
    ec_res = compute_ec(
        evidence_object=evidence_object,
        policy_snapshot=policy_snapshot,
    )
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/quality/ec.py", line 62, in compute_ec
    penalties = _get_ec_penalties(policy_snapshot)
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/quality/ec.py", line 31, in _get_ec_penalties
    raise PolicyPenaltyConfigError("PolicySnapshot missing required key 'ec_penalties'.")
aletheia_forensis.quality.errors.PolicyPenaltyConfigError: PolicySnapshot missing required key 'ec_penalties'.
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `cbdc1810-9731-4ba5-8e49-91213334eb1d`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List

from aletheia_forensis.runners.quality_snapshot import run_quality_snapshot

REPO = Path(".").resolve()
EVIDENCE_STORE = (REPO / "evidence_store").resolve()

POLICY_PATH = REPO / "config/policies/snapshots/blake3/blake3_26b3e7bab060152aec0d0f1d33f61d4b14326d035cdb092d5d7b3773ba358e34.json"

EVIDENCE_OBJECT_IDS = [
    "blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811",
    "blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9",
    "blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a",
]

def load_json_by_id(root: Path, artifact_id: str) -> Dict[str, Any]:
    matches = list(root.rglob(f"{artifact_id}.json"))
    if not matches:
        raise SystemExit(f"ERROR: could not find JSON for {artifact_id} under {root}")
    matches.sort(key=lambda p: (len(str(p)), str(p)))
    return json.loads(matches[0].read_text(encoding="utf-8"))

if not POLICY_PATH.exists():
    raise SystemExit(f"ERROR: missing policy snapshot file: {POLICY_PATH}")

policy_obj = json.loads(POLICY_PATH.read_text(encoding="utf-8"))
evidence_objects: List[Dict[str, Any]] = [load_json_by_id(EVIDENCE_STORE, oid) for oid in EVIDENCE_OBJECT_IDS]

out_paths = run_quality_snapshot(
    root_evidence_dir=EVIDENCE_STORE,
    policy_snapshot=policy_obj,
    evidence_objects=evidence_objects,
)

print("POLICY_SNAPSHOT_PATH:", str(POLICY_PATH))
print("QUALITY_SNAPSHOT_OUTPUTS:")
for p in out_paths:
    print(" -", str(p))
PY
Traceback (most recent call last):
  File "<stdin>", line 33, in <module>
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/quality_snapshot.py", line 88, in run_quality_snapshot
    p = persist_quality_object(root_evidence_dir=root_evidence_dir, quality_object=qo)
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/quality/persist.py", line 125, in persist_quality_object
    recomputed_id = _recompute_quality_object_id(quality_object)
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/quality/persist.py", line 78, in _recompute_quality_object_id
    raise QualityPersistenceDeterminismError(
        "QualityObject does not support deterministic ID recomputation (compute_id missing)"
    )
aletheia_forensis.quality.persist.QualityPersistenceDeterminismError: QualityObject does not support deterministic ID recomputation (compute_id missing)
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `af4fa7c9-49ad-4390-b207-ba39324c0d50`

(1)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,220p' src/aletheia_forensis/quality/object.py && \
echo "-----" && \
sed -n '1,220p' src/aletheia_forensis/quality/persist.py
from __future__ import annotations

from typing import Any, Dict, Iterable, Optional
import json

from aletheia_forensis.core.ids import HASH_PREFIX_BLAKE3
from aletheia_forensis.core.hashing import blake3_hash
from aletheia_forensis.core.serialization import canonical_json_bytes

from .schema import QUALITY_SCHEMA_VERSION
from .enums import PQLevel, ComparisonOutcome, SafetyDisposition
from .errors import SchemaVersionError


class QualityObject:
    """
    Authoritative QualityObject for Subsystem 3 (PQ / EC).

    Immutable, deterministic, schema-bound.
    """

    def __init__(
        self,
        *,
        schema_version: str,
        evidence_ids: Iterable[str],
        evidence_snapshot_id: str,
        policy_snapshot_id: str,
        pq: PQLevel,
        ec: float,
        comparison_outcome: Optional[ComparisonOutcome],
        safety_disposition: SafetyDisposition,
        determinism_envelope: Dict[str, Any],
    ):
        if schema_version != QUALITY_SCHEMA_VERSION:
            raise SchemaVersionError(
                f"Unsupported QualityObject schema_version: {schema_version}"
            )

        self.schema_version = schema_version
        self.evidence_ids = tuple(sorted(evidence_ids))
        self.evidence_snapshot_id = evidence_snapshot_id
        self.policy_snapshot_id = policy_snapshot_id
        self.pq = pq
        self.ec = float(ec)
        self.comparison_outcome = comparison_outcome
        self.safety_disposition = safety_disposition
        self.determinism_envelope = determinism_envelope

        self.quality_object_id = self._compute_id()

    def _canonical_dict(self) -> Dict[str, Any]:
        # IMPORTANT: use list for evidence_ids to satisfy JSON Schema ("array")
        # and to ensure stable JSON serialization.
        return {
            "schema_version": self.schema_version,
            "evidence_ids": list(self.evidence_ids),
            "evidence_snapshot_id": self.evidence_snapshot_id,
            "policy_snapshot_id": self.policy_snapshot_id,
            "pq": self.pq.value,
            "ec": self.ec,
            "comparison_outcome": (
                self.comparison_outcome.value
                if self.comparison_outcome is not None
                else None
            ),
            "safety_disposition": self.safety_disposition.value,
            "determinism_envelope": self.determinism_envelope,
        }

    def _compute_id(self) -> str:
        canonical_bytes = canonical_json_bytes(self._canonical_dict())
        digest = blake3_hash(canonical_bytes)
        return f"{HASH_PREFIX_BLAKE3}{digest}"

    def to_dict(self) -> Dict[str, Any]:
        d = self._canonical_dict()
        d["quality_object_id"] = self.quality_object_id
        return d

    def to_json(self) -> str:
        return json.dumps(self.to_dict(), indent=2, sort_keys=True)
-----
from __future__ import annotations

from dataclasses import asdict, is_dataclass
from pathlib import Path
import json
import os
import tempfile
from typing import Any


class QualityPersistenceError(RuntimeError):
    """Base error for quality persistence failures."""


class QualityPersistenceSchemaError(QualityPersistenceError):
    """Raised when a QualityObject fails schema/structural validation."""


class QualityPersistenceDeterminismError(QualityPersistenceError):
    """Raised when deterministic ID recomputation does not match the object ID."""


class QualityPersistenceCollisionError(QualityPersistenceError):
    """Raised when write-once storage encounters a differing-bytes collision."""


def _canonical_json_bytes(obj: Any) -> bytes:
    """
    Canonical JSON bytes for persistence.

    Preference order:
      1) obj.to_canonical_json() -> str
      2) obj.model_dump() (pydantic v2) / obj.dict() (pydantic v1)
      3) dataclasses.asdict(obj)
      4) obj.__dict__

    Canonicalization uses:
      - sort_keys=True
      - separators=(",", ":")
      - ensure_ascii=False
    """
    if hasattr(obj, "to_canonical_json"):
        s = obj.to_canonical_json()
        if not isinstance(s, str):
            raise QualityPersistenceSchemaError("to_canonical_json() must return str")
        return s.encode("utf-8")

    if hasattr(obj, "model_dump"):
        data = obj.model_dump()
    elif hasattr(obj, "dict"):
        data = obj.dict()
    elif is_dataclass(obj):
        data = asdict(obj)
    else:
        data = getattr(obj, "__dict__", None)
        if data is None:
            raise QualityPersistenceSchemaError("Cannot serialize object to JSON")

    s = json.dumps(data, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return s.encode("utf-8")


def _recompute_quality_object_id(obj: Any) -> str:
    """
    Deterministic ID recomputation.

    Preference order:
      1) QualityObject.compute_id(obj) if present
      2) obj.compute_id() instance method if present

    Hard-fails if recomputation is not supported.
    """
    cls = obj.__class__
    if hasattr(cls, "compute_id") and callable(getattr(cls, "compute_id")):
        return cls.compute_id(obj)
    if hasattr(obj, "compute_id") and callable(getattr(obj, "compute_id")):
        return obj.compute_id()
    raise QualityPersistenceDeterminismError(
        "QualityObject does not support deterministic ID recomputation (compute_id missing)"
    )


def _optional_validate_quality_object(quality_object: Any) -> None:
    """
    Optional validation hook.

    If your repository exports validate_quality_object, we call it.
    If not, persistence still proceeds and enforces determinism + write-once semantics.
    """
    try:
        import aletheia_forensis.quality.validate as v  # type: ignore

        fn = getattr(v, "validate_quality_object", None)
        if callable(fn):
            fn(quality_object)
    except (ModuleNotFoundError, ImportError):
        # Module missing OR import-level issues: validation is optional here.
        return


def persist_quality_object(*, root_evidence_dir: Path, quality_object: Any) -> Path:
    """
    Write-once / idempotent persistence for QualityObject artifacts.

    Storage:
      <root_evidence_dir>/objects/blake3/<quality_object_id>.json

    Rules:
      - If target does not exist: write atomically.
      - If target exists and bytes identical: idempotent success.
      - If target exists and bytes differ: collision -> HARD FAIL (structural).
    """

    # Optional validator (structural-only). Determinism + collision rules still apply regardless.
    try:
        _optional_validate_quality_object(quality_object)
    except Exception as e:  # pragma: no cover
        raise QualityPersistenceSchemaError(str(e)) from e

    # Determinism: recompute ID must match declared ID
    if not hasattr(quality_object, "quality_object_id"):
        raise QualityPersistenceSchemaError("QualityObject missing quality_object_id")

    declared_id = getattr(quality_object, "quality_object_id")
    recomputed_id = _recompute_quality_object_id(quality_object)
    if recomputed_id != declared_id:
        raise QualityPersistenceDeterminismError(
            f"QualityObject ID mismatch: declared={declared_id} recomputed={recomputed_id}"
        )

    objects_dir = root_evidence_dir / "objects" / "blake3"
    objects_dir.mkdir(parents=True, exist_ok=True)

    target_path = objects_dir / f"{declared_id}.json"
    payload_bytes = _canonical_json_bytes(quality_object)

    # Idempotency / collision handling
    if target_path.exists():
        existing = target_path.read_bytes()
        if existing == payload_bytes:
            return target_path
        raise QualityPersistenceCollisionError(
            f"Write-once collision with differing bytes: {target_path}"
        )

    # Atomic write: temp -> fsync -> replace
    with tempfile.NamedTemporaryFile(dir=objects_dir, delete=False) as tf:
        tf.write(payload_bytes)
        tf.flush()
        os.fsync(tf.fileno())
        tmp_path = Path(tf.name)

    tmp_path.replace(target_path)
    return target_path
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `3377199a-b399-4243-9891-46c9205fafed`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m pytest -q
............................................................................................................ [ 88%]
..............                                                                                               [100%]
(deck@steamdeck aletheia-forensis)$ 
