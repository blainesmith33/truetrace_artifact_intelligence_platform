# Historical standalone artifact — src/aletheia_forensis/quality/compare_build.py

Conversation: 3b (697e4cb2-3f2c-8330-9519-ee6a2261ea5a)
Raw JSON message ID: b84f3cda-0995-44cb-9d39-3de9b5c924af
Payload ordinal: 72
Original path: src/aletheia_forensis/quality/compare_build.py

Versioned historical candidate. Preserve separately; not current canonical implementation and not executed in this repository.

from __future__ import annotations

from dataclasses import replace

from .compare import ComparableQuality, compare_quality
from .enums import ComparisonOutcome, SafetyDisposition
from .object import QualityObject


def compare_quality_objects(*, left: QualityObject, right: QualityObject) -> QualityObject:
    """
    Pairwise comparison (locked):

    Returns a NEW QualityObject for 'left' with:
      - comparison_outcome set relative to 'right'
      - safety_disposition escalated if outcome UNKNOWN

    Does not mutate inputs.
    """
    outcome = compare_quality(
        left=ComparableQuality(pq=left.pq, ec=left.ec),
        right=ComparableQuality(pq=right.pq, ec=right.ec),
    )

    if outcome == ComparisonOutcome.UNKNOWN:
        safety = SafetyDisposition.REQUIRES_ESCALATION
    else:
        safety = left.safety_disposition

    # Rebuild a new QualityObject deterministically with updated outcome/safety.
    return QualityObject(
        schema_version=left.schema_version,
        evidence_ids=left.evidence_ids,
        evidence_snapshot_id=left.evidence_snapshot_id,
        policy_snapshot_id=left.policy_snapshot_id,
        pq=left.pq,
        ec=left.ec,
        comparison_outcome=outcome,
        safety_disposition=safety,
        determinism_envelope=left.determinism_envelope,
    )
