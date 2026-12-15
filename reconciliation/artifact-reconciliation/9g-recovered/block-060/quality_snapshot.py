from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, Iterable, List


def _require_str(obj: Any, key: str) -> str:
    v = None
    if isinstance(obj, dict):
        v = obj.get(key)
    if not isinstance(v, str) or not v:
        raise ValueError(f"Missing/invalid required field {key!r} on EvidenceObject")
    return v


def run_quality_snapshot(
    *,
    root_evidence_dir: Path,
    policy_snapshot: Any,
    evidence_objects: Iterable[Any],
) -> List[Path]:
    """
    Snapshot-level Quality runner (non-authoritative orchestration).

    Inputs:
      - policy_snapshot: authoritative policy object
      - evidence_objects: authoritative EvidenceObjects iterable

    Behavior:
      - builds a QualityObject per EvidenceObject (using existing build function)
      - persists each QualityObject using write-once idempotent persistence
      - returns the list of artifact paths

    This runner makes NO decisions beyond calling locked subsystem logic.
    """
    from aletheia_forensis.quality.build import build_quality_object  # type: ignore
    from aletheia_forensis.quality.persist import persist_quality_object  # type: ignore
    from aletheia_forensis.quality.schema import QUALITY_SCHEMA_VERSION  # type: ignore

    # Policy snapshot id is authoritative and should exist on the policy artifact.
    policy_snapshot_id = None
    if isinstance(policy_snapshot, dict):
        psid = policy_snapshot.get("policy_snapshot_id")
        if isinstance(psid, str) and psid:
            policy_snapshot_id = psid
    if policy_snapshot_id is None:
        raise ValueError("policy_snapshot missing/invalid 'policy_snapshot_id'")

    out: List[Path] = []

    for ev in evidence_objects:
        if not isinstance(ev, dict):
            raise ValueError("evidence_objects must be dict-like EvidenceObject records")

        evidence_object_id = _require_str(ev, "evidence_object_id")
        evidence_snapshot_id = _require_str(ev, "evidence_snapshot_id")

        # Determinism envelope (minimal, governance-aligned):
        # derived solely from authoritative EvidenceObject + bound policy/evidence snapshot ids.
        determinism_envelope: Dict[str, Any] = {
            "file_hash": ev.get("file_hash"),
            "extractor_binary_hash": ev.get("extractor_binary_hash"),
            "extractor_config_hash": ev.get("extractor_config_hash"),
            "schema_version": QUALITY_SCHEMA_VERSION,
            "policy_snapshot_id": policy_snapshot_id,
            "evidence_snapshot_id": evidence_snapshot_id,
            "model_hash": None,
            "advisory_retrieval_set_id": None,
        }

        qo = build_quality_object(
            evidence_object=ev,
            evidence_object_id=evidence_object_id,
            evidence_snapshot_id=evidence_snapshot_id,
            policy_snapshot_id=policy_snapshot_id,
            policy_snapshot=policy_snapshot,
            determinism_envelope=determinism_envelope,
        )
        p = persist_quality_object(root_evidence_dir=root_evidence_dir, quality_object=qo)
        out.append(p)

    return out
