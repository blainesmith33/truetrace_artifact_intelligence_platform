# Historical source artifact — src/aletheia_forensis/policy/snapshot_store.py

Conversation: 1b (69793642-8adc-8326-82e6-56d4e22431c8)
Raw JSON message ID: 179e7d58-850c-4fce-919d-077c8352802c
Raw fenced payload ordinal: 14
Language: python
Disposition: Earlier complete replacement, later superseded in this conversation.

The code below is preserved as recovered historical content. It is not declared the current canonical version and has not been executed in this repository.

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
    # Inside JSON: "blake3:<hex>"
    # On disk filename: ":" -> "_" for portability
    return snapshot_id.replace(":", "_")


def policy_snapshot_path(root_config_dir: Path, policy_snapshot_id: str) -> Path:
    # LOCKED location:
    # config/policies/snapshots/blake3/blake3_<hex>.json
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
    """
    LOCKED semantics (Option 1: read-first / write-once):
    - policy_snapshot_id derives ONLY from policy_obj:
        blake3("PolicySnapshot:v1\\n" + canonical_json(policy_obj) + "\\n")
    - persisted file is immutable
    - if file exists: validate + return existing created_utc (idempotent)
    - tamper / mismatch / non-canonical bytes -> HARD FAIL
    """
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

            # Required fields strict
            for k in ("schema_version", "policy_snapshot_id", "created_utc", "policy"):
                if k not in existing_obj:
                    raise RuntimeError(f"Existing PolicySnapshot missing required field: {k}")

            if existing_obj["schema_version"] != schema_version:
                raise RuntimeError("PolicySnapshot schema_version mismatch for existing snapshot_id")

            if existing_obj["policy_snapshot_id"] != policy_snapshot_id:
                raise RuntimeError("PolicySnapshot id mismatch inside existing file")

            # Verify content hashes to same id (tamper detection)
            derived = compute_policy_snapshot_id(existing_obj["policy"])
            if derived != policy_snapshot_id:
                raise RuntimeError("PolicySnapshot content does not match its policy_snapshot_id")

            # Enforce canonical on-disk bytes (immutability + format lock)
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
