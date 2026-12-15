# Policy derivation and quality record evidence

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9h. AI Operator _ Library Doctor_698a9243-9d74-8330-a70b-6dc0acc0fe6a.raw.json` (blob `0a1d25cff99349838c6a2ca64756be142de92d31`); Markdown blob `6beb6a213814abc321e09c54d6c933ac4f61d369`. Historical evidence only, not new authorization or runtime certification.

## Source user message `65d66fab-2168-4c47-8601-b34b198d0e0a`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,260p' src/aletheia_forensis/quality/ec.py
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Mapping, Optional, Tuple

from .errors import PolicyPenaltyConfigError


@dataclass(frozen=True)
class ECResult:
    # EC is a normalized cost score in [0.0, 1.0], where 1.0 is best (no penalties).
    ec: float
    penalties_applied: Tuple[Dict[str, Any], ...]
    reasons: Tuple[str, ...]  # explanatory only


def _as_mapping(x: Any) -> Optional[Mapping[str, Any]]:
    return x if isinstance(x, Mapping) else None


def _get_ec_penalties(policy_snapshot: Any) -> Mapping[str, Any]:
    """
    Accept ec_penalties in these locations:

      - policy_snapshot.ec_penalties  (object-like)
      - policy_snapshot["ec_penalties"]  (dict-like legacy)
      - policy_snapshot["policy"]["ec_penalties"]  (PolicySnapshotRecord shape)

    Missing => hard-fail (EC is policy-defined).
    """
    penalties: Optional[Any] = None

    # dict-like record
    if isinstance(policy_snapshot, dict):
        if "ec_penalties" in policy_snapshot:
            penalties = policy_snapshot.get("ec_penalties")
        else:
            pol = policy_snapshot.get("policy")
            if isinstance(pol, dict) and "ec_penalties" in pol:
                penalties = pol.get("ec_penalties")
    else:
        # object-like
        penalties = getattr(policy_snapshot, "ec_penalties", None)

    if penalties is None:
        raise PolicyPenaltyConfigError("PolicySnapshot missing required key 'ec_penalties'.")

    m = _as_mapping(penalties)
    if m is None:
        raise PolicyPenaltyConfigError("PolicySnapshot ec_penalties must be a mapping.")
    return m


def compute_ec(*, evidence_object: Any, policy_snapshot: Any) -> ECResult:
    """
    Compute EC (Edit/Correction cost) from authoritative EvidenceObject facts,
    using only policy-provided penalty weights.

    EC starts at 1.0 and subtracts configured penalties when the corresponding
    missing/unknown evidence condition is true. Clamped to [0.0, 1.0].
    """
    penalties = _get_ec_penalties(policy_snapshot)

    def get_attr(obj: Any, name: str) -> Any:
        if isinstance(obj, dict):
            return obj.get(name)
        return getattr(obj, name, None)

    ec = 1.0
    applied: list[Dict[str, Any]] = []
    reasons: list[str] = []

    def apply(code: str, condition: bool) -> None:
        nonlocal ec
        if not condition:
            return
        if code not in penalties:
            return
        w = penalties.get(code)
        try:
            weight = float(w)
        except Exception as e:
            raise PolicyPenaltyConfigError(
                f"ec_penalties value for '{code}' must be float-like, got {w!r}"
            ) from e
        ec = max(0.0, ec - weight)
        applied.append({"code": code, "weight": weight})
        reasons.append(f"penalty_applied:{code}")

    video = get_attr(evidence_object, "primary_video_stream")
    audio = get_attr(evidence_object, "primary_audio_stream")

    apply("missing_primary_video_stream", video is None)

    if video is not None:
        apply("missing_video_decode_error_probe", get_attr(video, "decode_errors") is None)
        apply("missing_video_corruption_probe", get_attr(video, "corruption_detected") is None)

    apply("missing_primary_audio_stream", audio is None)

    if audio is not None:
        apply("missing_audio_decode_error_probe", get_attr(audio, "decode_errors") is None)
        apply("missing_audio_dropout_probe", get_attr(audio, "dropouts_detected") is None)

    return ECResult(ec=float(ec), penalties_applied=tuple(applied), reasons=tuple(reasons))
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `a775c9e7-4ab2-41c8-b4aa-dde36153fae7`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path

from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")

base_policy_id = "blake3:26b3e7bab060152aec0d0f1d33f61d4b14326d035cdb092d5d7b3773ba358e34"
base_path = repo_root / "config/policies/snapshots/blake3" / f"blake3_{base_policy_id.split(':',1)[1]}.json"
base = json.loads(base_path.read_text(encoding="utf-8"))

# Support both shapes (legacy vs record-with-policy)
if isinstance(base, dict) and "policy" in base and isinstance(base["policy"], dict):
    pol = base["policy"]
else:
    pol = base

# Minimal, deterministic EC penalty weights (tune later; goal is to verify mechanism)
pol["ec_penalties"] = {
    "missing_primary_video_stream": 0.40,
    "missing_primary_audio_stream": 0.20,
    "missing_video_decode_error_probe": 0.10,
    "missing_video_corruption_probe": 0.10,
    "missing_audio_decode_error_probe": 0.10,
    "missing_audio_dropout_probe": 0.10,
}

new_id = persist_policy_snapshot(repo_root=repo_root, policy_snapshot=base)
print("base_policy_path:", base_path)
print("new_policy_snapshot_id:", new_id)
PY
Traceback (most recent call last):
  File "<stdin>", line 30, in <module>
TypeError: persist_policy_snapshot() got an unexpected keyword argument 'repo_root'
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `5fae545f-9202-4f85-96b2-55165115be6f`

(1)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path

from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot

root_dir = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")

base_policy_id = "blake3:26b3e7bab060152aec0d0f1d33f61d4b14326d035cdb092d5d7b3773ba358e34"
base_path = root_dir / "config/policies/snapshots/blake3" / f"blake3_{base_policy_id.split(':',1)[1]}.json"
base = json.loads(base_path.read_text(encoding="utf-8"))

# Support both shapes (legacy vs record-with-policy)
if isinstance(base, dict) and "policy" in base and isinstance(base["policy"], dict):
    pol = base["policy"]
else:
    pol = base

pol["ec_penalties"] = {
    "missing_primary_video_stream": 0.40,
    "missing_primary_audio_stream": 0.20,
    "missing_video_decode_error_probe": 0.10,
    "missing_video_corruption_probe": 0.10,
    "missing_audio_decode_error_probe": 0.10,
    "missing_audio_dropout_probe": 0.10,
}

new_id = persist_policy_snapshot(root_dir=root_dir, policy_snapshot=base)

print("base_policy_path:", base_path)
print("new_policy_snapshot_id:", new_id)
PY
Traceback (most recent call last):
  File "<stdin>", line 29, in <module>
TypeError: persist_policy_snapshot() got an unexpected keyword argument 'root_dir'
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `af03a1be-51b8-47e0-b690-7f01ccb5f2f6`

(1)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,240p' src/aletheia_forensis/policy/snapshot_store.py
from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from aletheia_forensis.ids.primitives import compute_policy_snapshot_id
from aletheia_forensis.util.canonical_json import canonical_json_bytes

from aletheia_forensis.storage.atomic import atomic_write_bytes
from aletheia_forensis.storage.locks import file_lock


SUPPORTED_POLICY_SCHEMA_VERSIONS = {"PolicySnapshotSchema:1"}


@dataclass(frozen=True)
class PolicySnapshotRecord:
    schema_version: str
    policy_snapshot_id: str
    created_utc: str
    policy: Any


def _utc_now_iso_no_subseconds() -> str:
    return (
        datetime.now(timezone.utc)
        .replace(microsecond=0)
        .isoformat()
        .replace("+00:00", "Z")
    )


def _id_to_filename(snapshot_id: str) -> str:
    return snapshot_id.replace(":", "_")


def policy_snapshot_path(root_config_dir: Path, policy_snapshot_id: str) -> Path:
    return (
        root_config_dir
        / "policies"
        / "snapshots"
        / "blake3"
        / f"{_id_to_filename(policy_snapshot_id)}.json"
    )


def persist_policy_snapshot(
    *,
    root_config_dir: Path,
    schema_version: str,
    policy_obj: Any,
) -> PolicySnapshotRecord:
    if schema_version not in SUPPORTED_POLICY_SCHEMA_VERSIONS:
        raise ValueError(f"Unsupported policy schema_version: {schema_version}")

    policy_snapshot_id = compute_policy_snapshot_id(policy_obj)
    out_path = policy_snapshot_path(root_config_dir, policy_snapshot_id)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    lock_path = out_path.with_suffix(out_path.suffix + ".lock")
    with file_lock(lock_path):
        if out_path.exists():
            existing_bytes = out_path.read_bytes()

            try:
                existing_obj = json.loads(existing_bytes.decode("utf-8"))
            except Exception as e:
                raise RuntimeError("Existing PolicySnapshot is not valid UTF-8 JSON") from e

            for k in ("schema_version", "policy_snapshot_id", "created_utc", "policy"):
                if k not in existing_obj:
                    raise RuntimeError(f"Existing PolicySnapshot missing required field: {k}")

            if existing_obj["schema_version"] != schema_version:
                raise RuntimeError("PolicySnapshot schema_version mismatch for existing snapshot_id")

            if existing_obj["policy_snapshot_id"] != policy_snapshot_id:
                raise RuntimeError("PolicySnapshot id mismatch inside existing file")

            derived = compute_policy_snapshot_id(existing_obj["policy"])
            if derived != policy_snapshot_id:
                raise RuntimeError("PolicySnapshot content does not match its policy_snapshot_id")

            canonical_existing_bytes = (
                canonical_json_bytes(
                    {
                        "schema_version": existing_obj["schema_version"],
                        "policy_snapshot_id": existing_obj["policy_snapshot_id"],
                        "created_utc": existing_obj["created_utc"],
                        "policy": existing_obj["policy"],
                    }
                )
                + b"\n"
            )

            if existing_bytes != canonical_existing_bytes:
                raise RuntimeError(
                    "PolicySnapshot immutability/format violation: existing bytes are not canonical"
                )

            return PolicySnapshotRecord(
                schema_version=existing_obj["schema_version"],
                policy_snapshot_id=existing_obj["policy_snapshot_id"],
                created_utc=existing_obj["created_utc"],
                policy=existing_obj["policy"],
            )

        created_utc = _utc_now_iso_no_subseconds()
        record_obj = {
            "schema_version": schema_version,
            "policy_snapshot_id": policy_snapshot_id,
            "created_utc": created_utc,
            "policy": policy_obj,
        }
        record_bytes = canonical_json_bytes(record_obj) + b"\n"
        atomic_write_bytes(out_path, record_bytes)

        return PolicySnapshotRecord(
            schema_version=schema_version,
            policy_snapshot_id=policy_snapshot_id,
            created_utc=created_utc,
            policy=policy_obj,
        )
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `1fd20ab5-92c4-4809-98b7-3f154f688920`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path

from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")

base_policy_id = "blake3:26b3e7bab060152aec0d0f1d33f61d4b14326d035cdb092d5d7b3773ba358e34"
base_path = repo_root / "config/policies/snapshots/blake3" / f"blake3_{base_policy_id.split(':',1)[1]}.json"
record = json.loads(base_path.read_text(encoding="utf-8"))

schema_version = record["schema_version"]               # "PolicySnapshotSchema:1"
policy_obj = record["policy"]                           # inner policy dict

policy_obj["ec_penalties"] = {
    "missing_primary_video_stream": 0.40,
    "missing_primary_audio_stream": 0.20,
    "missing_video_decode_error_probe": 0.10,
    "missing_video_corruption_probe": 0.10,
    "missing_audio_decode_error_probe": 0.10,
    "missing_audio_dropout_probe": 0.10,
}

out = persist_policy_snapshot(
    root_config_dir=repo_root / "config",
    schema_version=schema_version,
    policy_obj=policy_obj,
)

print("new_policy_snapshot_id:", out.policy_snapshot_id)
PY
Traceback (most recent call last):
  File "<stdin>", line 26, in <module>
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/policy/snapshot_store.py", line 59, in persist_policy_snapshot
    policy_snapshot_id = compute_policy_snapshot_id(policy_obj)
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/ids/primitives.py", line 50, in compute_policy_snapshot_id
    payload = b"PolicySnapshot:v1\n" + canonical_json_bytes(policy_obj) + b"\n"
                                       ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/util/canonical_json.py", line 80, in canonical_json_bytes
    return canonical_json(data).encode("utf-8")
           ~~~~~~~~~~~~~~^^^^^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/util/canonical_json.py", line 63, in canonical_json
    _validate_canonical_types(data)
    ~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/util/canonical_json.py", line 34, in _validate_canonical_types
    _validate_canonical_types(v)
    ~~~~~~~~~~~~~~~~~~~~~~~~~^^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/util/canonical_json.py", line 34, in _validate_canonical_types
    _validate_canonical_types(v)
    ~~~~~~~~~~~~~~~~~~~~~~~~~^^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/util/canonical_json.py", line 23, in _validate_canonical_types
    raise CanonicalJSONError("Floats are not allowed in canonical JSON")
aletheia_forensis.util.canonical_json.CanonicalJSONError: Floats are not allowed in canonical JSON
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `2fd45e9f-fd56-4e2d-a22b-04276b621157`

(1)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path

from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")

base_policy_id = "blake3:26b3e7bab060152aec0d0f1d33f61d4b14326d035cdb092d5d7b3773ba358e34"
base_path = repo_root / "config/policies/snapshots/blake3" / f"blake3_{base_policy_id.split(':',1)[1]}.json"
record = json.loads(base_path.read_text(encoding="utf-8"))

schema_version = record["schema_version"]   # PolicySnapshotSchema:1
policy_obj = record["policy"]               # inner policy dict

# Canonical JSON forbids floats; encode weights as strings.
policy_obj["ec_penalties"] = {
    "missing_primary_video_stream": "0.40",
    "missing_primary_audio_stream": "0.20",
    "missing_video_decode_error_probe": "0.10",
    "missing_video_corruption_probe": "0.10",
    "missing_audio_decode_error_probe": "0.10",
    "missing_audio_dropout_probe": "0.10",
}

out = persist_policy_snapshot(
    root_config_dir=repo_root / "config",
    schema_version=schema_version,
    policy_obj=policy_obj,
)

print("new_policy_snapshot_id:", out.policy_snapshot_id)
PY
new_policy_snapshot_id: blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `0651888f-5d4a-4680-be6c-e000976ea2cd`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path

from aletheia_forensis.runners.quality_snapshot import run_quality_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
persist_root = repo_root / "evidence_store"

policy_snapshot_id = "blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9"
evidence_snapshot_id = "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954"

policy_path = repo_root / "config/policies/snapshots/blake3" / f"blake3_{policy_snapshot_id.split(':',1)[1]}.json"
snap_path = repo_root / "evidence_store/snapshots/blake3" / f"blake3_{evidence_snapshot_id.split(':',1)[1]}.json"

policy_record = json.loads(policy_path.read_text(encoding="utf-8"))
policy = policy_record  # runner expects dict with policy_snapshot_id at top-level

snap = json.loads(snap_path.read_text(encoding="utf-8"))
file_hashes = {f["file_id"] for f in snap["files"]}

objects_root = repo_root / "evidence_store/objects/blake3"
evidence_objects = []
for p in objects_root.rglob("*.json"):
    obj = json.loads(p.read_text(encoding="utf-8"))
    if not isinstance(obj, dict):
        continue
    if obj.get("object_type") != "EvidenceObject":
        continue
    if obj.get("evidence_snapshot_id") != evidence_snapshot_id:
        continue
    if obj.get("file_hash") not in file_hashes:
        continue
    evidence_objects.append(obj)

print(f"matched_evidence_objects={len(evidence_objects)}")

out_paths = run_quality_snapshot(
    root_evidence_dir=persist_root,
    policy_snapshot=policy,
    evidence_objects=evidence_objects,
)

print(f"persisted_quality_objects={len(out_paths)}")
for p in out_paths:
    print(p)
PY
matched_evidence_objects=3
persisted_quality_objects=3
/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3/blake3:0667b774a90b8f30b2cd6133e2609290563ba4f82f865a8ee6d826ea261b23fa.json
/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3/blake3:532fb8a6f289d18ebceea6b199dc0082bf91d6fad0603b07ba0f58ee22e0e83a.json
/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3/blake3:ccc99d78cf4553334bbef6f1a3337a1cff83938c0d0a5bee8436596a9b2873c8.json
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `04d27eae-8c9b-4990-9d31-148157814859`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path

p = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3/blake3:0667b774a90b8f30b2cd6133e2609290563ba4f82f865a8ee6d826ea261b23fa.json")
d = json.loads(p.read_text(encoding="utf-8"))

print("path:", p)
print("quality_object_id:", d.get("quality_object_id"))
print("policy_snapshot_id:", d.get("policy_snapshot_id"))
print("evidence_snapshot_id:", d.get("evidence_snapshot_id"))
print("evidence_ids:", d.get("evidence_ids"))
print("pq:", d.get("pq"))
print("ec:", d.get("ec"))

env = d.get("determinism_envelope") or {}
print("determinism_envelope.policy_snapshot_id:", env.get("policy_snapshot_id"))

# Optional diagnostics if present
print("penalties_applied:", d.get("penalties_applied"))
print("reasons:", d.get("reasons"))
print("signals:", d.get("signals"))
PY
path: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3/blake3:0667b774a90b8f30b2cd6133e2609290563ba4f82f865a8ee6d826ea261b23fa.json
quality_object_id: blake3:0667b774a90b8f30b2cd6133e2609290563ba4f82f865a8ee6d826ea261b23fa
policy_snapshot_id: blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9
evidence_snapshot_id: blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954
evidence_ids: ['blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811']
pq: UNKNOWN
ec: 0.39999999999999997
determinism_envelope.policy_snapshot_id: blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9
penalties_applied: None
reasons: None
signals: None
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `b7a6059a-6752-48ee-8c4d-d6dcf103cc02`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m pytest -q src/aletheia_forensis/tests/test_quality_ec_min.py
........                                                                                                     [100%]
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `dcac7cc7-48c3-4a06-a519-f9564c148ea4`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path

from aletheia_forensis.runners.quality_snapshot import run_quality_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
persist_root = repo_root / "evidence_store"

policy_snapshot_id = "blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9"
evidence_snapshot_id = "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954"

policy_path = repo_root / "config/policies/snapshots/blake3" / f"blake3_{policy_snapshot_id.split(':',1)[1]}.json"
snap_path = repo_root / "evidence_store/snapshots/blake3" / f"blake3_{evidence_snapshot_id.split(':',1)[1]}.json"

policy = json.loads(policy_path.read_text(encoding="utf-8"))
snap = json.loads(snap_path.read_text(encoding="utf-8"))
file_hashes = {f["file_id"] for f in snap["files"]}

objects_root = repo_root / "evidence_store/objects/blake3"
evidence_objects = []
for p in objects_root.rglob("*.json"):
    obj = json.loads(p.read_text(encoding="utf-8"))
    if not isinstance(obj, dict):
        continue
    if obj.get("object_type") != "EvidenceObject":
        continue
    if obj.get("evidence_snapshot_id") != evidence_snapshot_id:
        continue
    if obj.get("file_hash") not in file_hashes:
        continue
    evidence_objects.append(obj)

out_paths = run_quality_snapshot(
    root_evidence_dir=persist_root,
    policy_snapshot=policy,
    evidence_objects=evidence_objects,
)

print(f"persisted_quality_objects={len(out_paths)}")
for p in out_paths:
    d = json.loads(Path(p).read_text(encoding="utf-8"))
    print(d.get("quality_object_id"), d.get("evidence_ids"), d.get("ec"), d.get("pq"))
PY
persisted_quality_objects=3
blake3:6b725e1cd5746d755371e972f627abd99b01ba2e44a3a78f061882c5e7a77d41 ['blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811'] 0.4 UNKNOWN
blake3:22d4c9bdda37528be47067fbc202dc269c616ef6044ed0288fa289ea7f960762 ['blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a'] 0.4 UNKNOWN
blake3:19cd3f120d200f1c94e2c70213075efa60788f2be863669c068384b288028a37 ['blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9'] 0.4 UNKNOWN
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `2ae3e782-c7f5-4541-930e-37129825717d`

(2)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
ls -1 src/aletheia_forensis/quality/schemas && \
rg -n "QualityObjectSchema" -S src/aletheia_forensis/quality/schemas
ls: cannot access 'src/aletheia_forensis/quality/schemas': No such file or directory
(2)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `e1ae999a-e6df-4c61-bf00-ecad9d470d91`

(2)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
rg -n --hidden --glob='*.json' "QualityObjectSchema" src/aletheia_forensis && \
rg -n "QUALITY_SCHEMA_VERSION|QualityObjectSchema" src/aletheia_forensis/quality && \
rg -n "QualityObjectSchema_1\.json|QualityObjectSchema:1" -S src/aletheia_forensis
src/aletheia_forensis/quality/quality_object_schema_v1.json
3:  "$id": "QualityObjectSchema:1",
4:  "title": "QualityObjectSchema",
22:      "const": "QualityObjectSchema:1"
src/aletheia_forensis/quality/object.py
10:from .schema import QUALITY_SCHEMA_VERSION
35:        if schema_version != QUALITY_SCHEMA_VERSION:

src/aletheia_forensis/quality/build.py
9:from .schema import QUALITY_SCHEMA_VERSION
45:        schema_version=QUALITY_SCHEMA_VERSION,

src/aletheia_forensis/quality/quality_object_schema_v1.json
3:  "$id": "QualityObjectSchema:1",
4:  "title": "QualityObjectSchema",
22:      "const": "QualityObjectSchema:1"

src/aletheia_forensis/quality/schema.py
1:QUALITY_SCHEMA_VERSION = "QualityObjectSchema:1"

src/aletheia_forensis/quality/validate.py
12:    Strict JSON Schema validation for QualityObjectSchema:1.
src/aletheia_forensis/quality/schema.py
1:QUALITY_SCHEMA_VERSION = "QualityObjectSchema:1"

src/aletheia_forensis/quality/quality_object_schema_v1.json
3:  "$id": "QualityObjectSchema:1",
22:      "const": "QualityObjectSchema:1"

src/aletheia_forensis/tests/test_quality_build_min.py
48:        "schema_version": "QualityObjectSchema:1",

src/aletheia_forensis/quality/validate.py
12:    Strict JSON Schema validation for QualityObjectSchema:1.
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `32ae02eb-8b1d-4272-bc80-7a945cec1eb7`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m pytest -q \
  src/aletheia_forensis/tests/test_quality_build_min.py \
  src/aletheia_forensis/tests/test_quality_ec_min.py \
  src/aletheia_forensis/tests/test_quality_persist.py
.............                                                                                                [100%]
(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations
import json
from pathlib import Path

p = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3")
# pick newest quality object by mtime
latest = max(p.glob("blake3:*.json"), key=lambda x: x.stat().st_mtime)
d = json.loads(latest.read_text(encoding="utf-8"))

print("latest:", latest)
print("ec:", d.get("ec"))
print("ec_penalties_applied:", d.get("ec_penalties_applied"))
print("ec_reasons:", d.get("ec_reasons"))
PY
latest: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3/blake3:19cd3f120d200f1c94e2c70213075efa60788f2be863669c068384b288028a37.json
ec: 0.4
ec_penalties_applied: None
ec_reasons: None
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `022c235c-8d15-4798-a260-a74333fdbb70`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path
from datetime import datetime, timezone

from aletheia_forensis.runners.quality_snapshot import run_quality_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
persist_root = repo_root / "evidence_store"

policy_snapshot_id = "blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9"
evidence_snapshot_id = "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954"

policy_path = repo_root / "config/policies/snapshots/blake3" / f"blake3_{policy_snapshot_id.split(':',1)[1]}.json"
snap_path = repo_root / "evidence_store/snapshots/blake3" / f"blake3_{evidence_snapshot_id.split(':',1)[1]}.json"

policy = json.loads(policy_path.read_text(encoding="utf-8"))
snap = json.loads(snap_path.read_text(encoding="utf-8"))
file_hashes = {f["file_id"] for f in snap["files"]}

objects_root = repo_root / "evidence_store/objects/blake3"
evidence_objects = []
for p in objects_root.rglob("*.json"):
    obj = json.loads(p.read_text(encoding="utf-8"))
    if not isinstance(obj, dict):
        continue
    if obj.get("object_type") != "EvidenceObject":
        continue
    if obj.get("evidence_snapshot_id") != evidence_snapshot_id:
        continue
    if obj.get("file_hash") not in file_hashes:
        continue
    evidence_objects.append(obj)

t0 = datetime.now(timezone.utc).timestamp()

out_paths = run_quality_snapshot(
    root_evidence_dir=persist_root,
    policy_snapshot=policy,
    evidence_objects=evidence_objects,
)

print(f"persisted_quality_objects={len(out_paths)}")

# show ONLY files created/updated after this run started
for p in sorted(out_paths, key=lambda x: x.stat().st_mtime, reverse=True):
    if p.stat().st_mtime < t0:
        continue
    d = json.loads(p.read_text(encoding="utf-8"))
    print("----")
    print("path:", p)
    print("quality_object_id:", d.get("quality_object_id"))
    print("ec:", d.get("ec"))
    print("ec_penalties_applied:", d.get("ec_penalties_applied"))
    print("ec_reasons:", d.get("ec_reasons"))
PY
persisted_quality_objects=3
----
path: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3/blake3:0db5536029bdf7976f4a1a9ca998d5f9c06b80b36f6c221f4640e886ede39385.json
quality_object_id: blake3:0db5536029bdf7976f4a1a9ca998d5f9c06b80b36f6c221f4640e886ede39385
ec: 0.4
ec_penalties_applied: [{'code': 'missing_primary_video_stream', 'weight': '0.40'}, {'code': 'missing_primary_audio_stream', 'weight': '0.20'}]
ec_reasons: ['penalty_applied:missing_primary_video_stream', 'penalty_applied:missing_primary_audio_stream']
----
path: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3/blake3:4ff510827f2d2aef73b615798a44f2c24c871b9fe51e4130852047b52d244af7.json
quality_object_id: blake3:4ff510827f2d2aef73b615798a44f2c24c871b9fe51e4130852047b52d244af7
ec: 0.4
ec_penalties_applied: [{'code': 'missing_primary_video_stream', 'weight': '0.40'}, {'code': 'missing_primary_audio_stream', 'weight': '0.20'}]
ec_reasons: ['penalty_applied:missing_primary_video_stream', 'penalty_applied:missing_primary_audio_stream']
----
path: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3/blake3:bfb673fcf8f7ebc131413590773de70c0ca96803bfd54e276211e7b91208dd12.json
quality_object_id: blake3:bfb673fcf8f7ebc131413590773de70c0ca96803bfd54e276211e7b91208dd12
ec: 0.4
ec_penalties_applied: [{'code': 'missing_primary_video_stream', 'weight': '0.40'}, {'code': 'missing_primary_audio_stream', 'weight': '0.20'}]
ec_reasons: ['penalty_applied:missing_primary_video_stream', 'penalty_applied:missing_primary_audio_stream']
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `f6fc8ebe-8c50-43f5-b654-2d8016b96657`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m pytest -q
............................................................................................................ [ 88%]
..............                                                                                               [100%]
(deck@steamdeck aletheia-forensis)$ 
