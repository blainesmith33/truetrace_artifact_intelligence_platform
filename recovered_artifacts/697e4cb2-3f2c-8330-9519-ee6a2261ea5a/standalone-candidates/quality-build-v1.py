# Historical standalone artifact — src/aletheia_forensis/quality/build.py

Conversation: 3b (697e4cb2-3f2c-8330-9519-ee6a2261ea5a)
Raw JSON message ID: b6f651ba-e272-44d8-a46d-a7c7ea29e411
Payload ordinal: 67
Original path: src/aletheia_forensis/quality/build.py

Versioned historical candidate. Preserve separately; not current canonical implementation and not executed in this repository.

from __future__ import annotations

from typing import Any, Dict, Optional

from .enums import PQLevel, SafetyDisposition, ComparisonOutcome
from .object import QualityObject
from .pq import derive_pq
from .ec import compute_ec
from .schema import QUALITY_SCHEMA_VERSION


def build_quality_object(
    *,
    evidence_object: Any,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    policy_snapshot: Any,
    prior_pq: Optional[PQLevel] = None,
    comparison_outcome: Optional[ComparisonOutcome] = None,
    determinism_envelope: Dict[str, Any],
) -> QualityObject:
    """
    Minimal builder for a single file's quality assessment.

    - PQ derived only from EvidenceObject
    - EC computed only from PolicySnapshot penalties + evidence presence
    - safety_disposition:
        - REQUIRES_ESCALATION if PQ is UNKNOWN
        - otherwise SAFE_FOR_ACTION (for single-object assessments)
          (comparison stage may still escalate later)
    """
    pq_res = derive_pq(evidence_object=evidence_object, policy_snapshot=policy_snapshot, prior_pq=prior_pq)
    ec_res = compute_ec(evidence_object=evidence_object, policy_snapshot=policy_snapshot)

    if pq_res.pq == PQLevel.UNKNOWN:
        safety = SafetyDisposition.REQUIRES_ESCALATION
    else:
        safety = SafetyDisposition.SAFE_FOR_ACTION

    return QualityObject(
        schema_version=QUALITY_SCHEMA_VERSION,
        evidence_ids=(getattr(evidence_object, "evidence_object_id", None) or "UNKNOWN_EVIDENCE_ID",),
        evidence_snapshot_id=evidence_snapshot_id,
        policy_snapshot_id=policy_snapshot_id,
        pq=pq_res.pq,
        ec=ec_res.ec,
        comparison_outcome=comparison_outcome,
        safety_disposition=safety,
        determinism_envelope=determinism_envelope,
    )
