"""Candidate policy store; policy semantics are not evaluated here."""
from pathlib import Path
from dataclasses import dataclass
from aletheia_forensis.ids.primitives import compute_policy_snapshot_id
from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.storage.atomic import atomic_write_bytes
from aletheia_forensis.storage.locks import file_lock

@dataclass(frozen=True)
class PolicySnapshotRecord:
    policy_snapshot_id: str
    path: Path

def persist_policy_snapshot(*, root_policy_dir, policy_obj):
    if not isinstance(policy_obj, dict):
        raise ValueError("Policy must be a JSON object")
    payload = canonical_json_bytes(policy_obj)
    identity = compute_policy_snapshot_id(policy_obj)
    path = Path(root_policy_dir) / "snapshots" / "blake3" / (identity + ".json")
    path.parent.mkdir(parents=True, exist_ok=True)
    with file_lock(path.with_suffix(".json.lock")):
        if path.exists():
            if path.read_bytes() != payload:
                raise RuntimeError("Policy snapshot content mismatch")
        else:
            atomic_write_bytes(path, payload)
    return PolicySnapshotRecord(identity, path)
