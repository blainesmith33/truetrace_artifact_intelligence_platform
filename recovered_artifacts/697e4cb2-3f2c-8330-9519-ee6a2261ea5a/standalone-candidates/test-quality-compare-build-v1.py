# Historical standalone artifact — src/aletheia_forensis/tests/test_quality_compare_build_min.py

Conversation: 3b (697e4cb2-3f2c-8330-9519-ee6a2261ea5a)
Raw JSON message ID: b84f3cda-0995-44cb-9d39-3de9b5c924af
Payload ordinal: 73
Original path: src/aletheia_forensis/tests/test_quality_compare_build_min.py

Versioned historical candidate. Preserve separately; not current canonical implementation and not executed in this repository.

from __future__ import annotations

from aletheia_forensis.quality.compare_build import compare_quality_objects
from aletheia_forensis.quality.enums import PQLevel, SafetyDisposition, ComparisonOutcome
from aletheia_forensis.quality.object import QualityObject
from aletheia_forensis.quality.schema import QUALITY_SCHEMA_VERSION


def _qo(pq: PQLevel, ec: float) -> QualityObject:
    determinism = {
        "schema_version": QUALITY_SCHEMA_VERSION,
        "evidence_snapshot_id": "blake3:" + ("e" * 64),
        "policy_snapshot_id": "blake3:" + ("p" * 64),
        "extractor_binary_hash": "blake3:" + ("b" * 64),
        "extractor_config_hash": "blake3:" + ("c" * 64),
    }
    return QualityObject(
        schema_version=QUALITY_SCHEMA_VERSION,
        evidence_ids=("blake3:" + ("a" * 64),),
        evidence_snapshot_id=determinism["evidence_snapshot_id"],
        policy_snapshot_id=determinism["policy_snapshot_id"],
        pq=pq,
        ec=ec,
        comparison_outcome=None,
        safety_disposition=SafetyDisposition.SAFE_FOR_ACTION,
        determinism_envelope=determinism,
    )


def test_compare_build_sets_outcome_and_updates_id():
    left = _qo(PQLevel.HIGH, 0.5)
    right = _qo(PQLevel.MEDIUM, 1.0)

    out = compare_quality_objects(left=left, right=right)

    assert out.comparison_outcome == ComparisonOutcome.WINNER
    assert out.quality_object_id != left.quality_object_id


def test_compare_build_escalates_on_unknown():
    left = _qo(PQLevel.UNKNOWN, 1.0)
    right = _qo(PQLevel.HIGH, 1.0)

    out = compare_quality_objects(left=left, right=right)

    assert out.comparison_outcome == ComparisonOutcome.UNKNOWN
    assert out.safety_disposition == SafetyDisposition.REQUIRES_ESCALATION
