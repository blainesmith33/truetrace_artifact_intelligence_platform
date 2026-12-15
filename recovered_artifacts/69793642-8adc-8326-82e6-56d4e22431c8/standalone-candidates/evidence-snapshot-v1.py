# Historical source artifact — src/aletheia_forensis/evidence/snapshot.py

Conversation: 1b (69793642-8adc-8326-82e6-56d4e22431c8)
Raw JSON message ID: d9f7bf9e-5f37-4a59-9f5b-1bb74ae19ace
Raw fenced payload ordinal: 203
Language: python
Disposition: Complete file explicitly labeled.

The code below is preserved as recovered historical content. It is not declared the current canonical version and has not been executed in this repository.

from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable, List, Tuple

from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.storage.atomic import atomic_write_bytes
from aletheia_forensis.storage.locks import file_lock


SUPPORTED_EVIDENCE_SNAPSHOT_SCHEMA_VERSIONS = {"EvidenceSnapshotSchema:1"}
SUPPORTED_EVIDENCE_SNAPSHOT_MANIFEST_SCHEMA_VERSIONS = {"EvidenceSnapshotManifest:1"}
ALLOWED_STOP_STATES_SUBSYSTEM1 = {"RESOLVED", "HALT_STRUCTURAL"}  # Subsystem 1 lock


class EvidenceSnapshotError(RuntimeError):
    pass


@dataclass(frozen=True)
class EvidenceSnapshotRecord:
    schema_version: str
    evidence_snapshot_id: str
    policy_snapshot_id: str
    created_utc: str
    extractors: List[dict]
    files: List[dict]
    stop_state: str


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


def evidence_snapshot_path(root_evidence_dir: Path, evidence_snapshot_id: str) -> Path:
    # LOCKED location:
    # evidence_store/snapshots/blake3/blake3_<hex>.json
    return (
        root_evidence_dir
        / "snapshots"
        / "blake3"
        / f"{_id_to_filename(evidence_snapshot_id)}.json"
    )


def _validate_id(s: Any, field: str) -> str:
    if not (isinstance(s, str) and s.startswith("blake3:")):
        raise EvidenceSnapshotError(f"{field} must be 'blake3:<hex>'")
    return s


def _canonicalize_extractors(extractors: Iterable[dict]) -> List[dict]:
    out: List[dict] = []
    for e in extractors:
        if not isinstance(e, dict):
            raise EvidenceSnapshotError("Each extractor must be a JSON object (dict)")
        # Required fields strict
        for k in (
            "schema_version",
            "extractor_name",
            "extractor_binary_hash",
            "extractor_binary_hash_method",
            "extractor_config_hash",
        ):
            if k not in e:
                raise EvidenceSnapshotError(f"Extractor missing required field: {k}")
        if e["schema_version"] != "ExtractorProvenanceSchema:1":
            raise EvidenceSnapshotError("Unsupported extractor provenance schema_version")
        if not isinstance(e["extractor_name"], str):
            raise EvidenceSnapshotError("extractor_name must be a string")
        _validate_id(e["extractor_binary_hash"], "extractor_binary_hash")
        _validate_id(e["extractor_config_hash"], "extractor_config_hash")
        if e["extractor_binary_hash_method"] not in ("executable_bytes", "manifest_v1", "wheel_bytes"):
            raise EvidenceSnapshotError("extractor_binary_hash_method invalid")

        out.append(
            {
                "schema_version": e["schema_version"],
                "extractor_name": e["extractor_name"],
                "extractor_binary_hash": e["extractor_binary_hash"],
                "extractor_binary_hash_method": e["extractor_binary_hash_method"],
                "extractor_config_hash": e["extractor_config_hash"],
            }
        )

    out.sort(key=lambda x: x["extractor_name"])
    return out


def _canonicalize_files(files: Iterable[Tuple[str, int]]) -> List[dict]:
    out: List[dict] = []
    for file_id, byte_size in files:
        _validate_id(file_id, "file_id")
        if not (isinstance(byte_size, int) and byte_size >= 0):
            raise EvidenceSnapshotError("byte_size must be a non-negative int")
        out.append({"file_id": file_id, "byte_size": byte_size})

    out.sort(key=lambda x: x["file_id"])
    return out


def build_evidence_snapshot_manifest(
    *,
    policy_snapshot_id: str,
    extractors: Iterable[dict],
    files: Iterable[Tuple[str, int]],
) -> dict:
    """
    Build the ONLY object that participates in evidence_snapshot_id derivation.

    LOCKED manifest schema (hashed):
      {
        "schema_version": "EvidenceSnapshotManifest:1",
        "policy_snapshot_id": "blake3:<hex>",
        "extractors": [ExtractorProvenanceSchema:1...],  (sorted by extractor_name)
        "files": [{"file_id":"blake3:<hex>","byte_size":int}...] (sorted by file_id)
      }
    """
    _validate_id(policy_snapshot_id, "policy_snapshot_id")

    return {
        "schema_version": "EvidenceSnapshotManifest:1",
        "policy_snapshot_id": policy_snapshot_id,
        "extractors": _canonicalize_extractors(extractors),
        "files": _canonicalize_files(files),
    }


def compute_evidence_snapshot_id(manifest_obj: dict) -> str:
    """
    LOCKED derivation:
      evidence_snapshot_id = blake3("EvidenceSnapshot:v1\\n" + canonical_json(manifest) + "\\n")
      as "blake3:<hex>"
    """
    if not isinstance(manifest_obj, dict):
        raise EvidenceSnapshotError("manifest_obj must be a dict")
    if manifest_obj.get("schema_version") not in SUPPORTED_EVIDENCE_SNAPSHOT_MANIFEST_SCHEMA_VERSIONS:
        raise EvidenceSnapshotError("Unsupported EvidenceSnapshotManifest schema_version")

    payload = b"EvidenceSnapshot:v1\n" + canonical_json_bytes(manifest_obj) + b"\n"

    # local import to avoid circular deps
    import blake3 as _blake3

    return "blake3:" + _blake3.blake3(payload).hexdigest()


def persist_evidence_snapshot(
    *,
    root_evidence_dir: Path,
    schema_version: str,
    policy_snapshot_id: str,
    extractors: Iterable[dict],
    files: Iterable[Tuple[str, int]],
) -> EvidenceSnapshotRecord:
    """
    Subsystem 1 snapshot persistence (immutable, idempotent).

    - created_utc is write-once and NOT part of ID derivation
    - evidence_snapshot_id derived ONLY from the manifest object
    - stop_state is RESOLVED for persisted snapshots in Subsystem 1
    """
    if schema_version not in SUPPORTED_EVIDENCE_SNAPSHOT_SCHEMA_VERSIONS:
        raise EvidenceSnapshotError(f"Unsupported EvidenceSnapshot schema_version: {schema_version}")

    manifest = build_evidence_snapshot_manifest(
        policy_snapshot_id=policy_snapshot_id,
        extractors=extractors,
        files=files,
    )
    evidence_snapshot_id = compute_evidence_snapshot_id(manifest)

    out_path = evidence_snapshot_path(root_evidence_dir, evidence_snapshot_id)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    lock_path = out_path.with_suffix(out_path.suffix + ".lock")
    with file_lock(lock_path):
        if out_path.exists():
            existing_bytes = out_path.read_bytes()
            try:
                existing_obj = json.loads(existing_bytes.decode("utf-8"))
            except Exception as e:
                raise EvidenceSnapshotError("Existing EvidenceSnapshot is not valid UTF-8 JSON") from e

            # Required fields strict
            for k in (
                "schema_version",
                "evidence_snapshot_id",
                "policy_snapshot_id",
                "created_utc",
                "extractors",
                "files",
                "stop_state",
            ):
                if k not in existing_obj:
                    raise EvidenceSnapshotError(f"Existing EvidenceSnapshot missing required field: {k}")

            if existing_obj["schema_version"] != schema_version:
                raise EvidenceSnapshotError("EvidenceSnapshot schema_version mismatch for existing id")

            if existing_obj["evidence_snapshot_id"] != evidence_snapshot_id:
                raise EvidenceSnapshotError("EvidenceSnapshot id mismatch inside existing file")

            if existing_obj["stop_state"] not in ALLOWED_STOP_STATES_SUBSYSTEM1:
                raise EvidenceSnapshotError("EvidenceSnapshot stop_state invalid for Subsystem 1")

            # Rebuild manifest from existing content and verify ID (tamper detection)
            rebuilt_manifest = build_evidence_snapshot_manifest(
                policy_snapshot_id=existing_obj["policy_snapshot_id"],
                extractors=existing_obj["extractors"],
                files=((f["file_id"], f["byte_size"]) for f in existing_obj["files"]),
            )
            derived = compute_evidence_snapshot_id(rebuilt_manifest)
            if derived != evidence_snapshot_id:
                raise EvidenceSnapshotError("Existing EvidenceSnapshot content does not match its ID")

            # Enforce canonical on-disk bytes (immutability + format lock)
            canonical_existing_bytes = (
                canonical_json_bytes(
                    {
                        "schema_version": existing_obj["schema_version"],
                        "evidence_snapshot_id": existing_obj["evidence_snapshot_id"],
                        "policy_snapshot_id": existing_obj["policy_snapshot_id"],
                        "created_utc": existing_obj["created_utc"],
                        "extractors": rebuilt_manifest["extractors"],
                        "files": rebuilt_manifest["files"],
                        "stop_state": existing_obj["stop_state"],
                    }
                )
                + b"\n"
            )

            if existing_bytes != canonical_existing_bytes:
                raise EvidenceSnapshotError(
                    "EvidenceSnapshot immutability/format violation: existing bytes are not canonical"
                )

            return EvidenceSnapshotRecord(
                schema_version=existing_obj["schema_version"],
                evidence_snapshot_id=existing_obj["evidence_snapshot_id"],
                policy_snapshot_id=existing_obj["policy_snapshot_id"],
                created_utc=existing_obj["created_utc"],
                extractors=rebuilt_manifest["extractors"],
                files=rebuilt_manifest["files"],
                stop_state=existing_obj["stop_state"],
            )

        # First write
        created_utc = _utc_now_iso_no_subseconds()
        record_obj = {
            "schema_version": schema_version,
            "evidence_snapshot_id": evidence_snapshot_id,
            "policy_snapshot_id": manifest["policy_snapshot_id"],
            "created_utc": created_utc,
            "extractors": manifest["extractors"],
            "files": manifest["files"],
            "stop_state": "RESOLVED",
        }
        record_bytes = canonical_json_bytes(record_obj) + b"\n"
        atomic_write_bytes(out_path, record_bytes)

        return EvidenceSnapshotRecord(
            schema_version=schema_version,
            evidence_snapshot_id=evidence_snapshot_id,
            policy_snapshot_id=manifest["policy_snapshot_id"],
            created_utc=created_utc,
            extractors=manifest["extractors"],
            files=manifest["files"],
            stop_state="RESOLVED",
        )
