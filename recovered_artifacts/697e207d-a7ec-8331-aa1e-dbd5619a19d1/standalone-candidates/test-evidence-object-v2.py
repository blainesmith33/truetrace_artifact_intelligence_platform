# Historical standalone artifact — src/aletheia_forensis/tests/test_evidence_object.py

Conversation: 1c (697e207d-a7ec-8331-aa1e-dbd5619a19d1)
Raw JSON message ID: aa9e0cc9-0d32-4beb-a45d-9f5731b3b96f
Payload ordinal: 45
Original path: src/aletheia_forensis/tests/test_evidence_object.py

Versioned historical candidate. Preserve separately; not current canonical implementation.

from pathlib import Path

from aletheia_forensis.evidence.object import EvidenceObject, persist_evidence_object_immutable


def test_evidence_object_id_deterministic():
    o1 = EvidenceObject.build(
        evidence_snapshot_id="a" * 64,
        policy_snapshot_id="b" * 64,
        file_hash="c" * 64,
        extractor_binary_hash="d" * 64,
        extractor_config_hash="e" * 64,
        file_size=123,
    )
    o2 = EvidenceObject.build(
        evidence_snapshot_id="a" * 64,
        policy_snapshot_id="b" * 64,
        file_hash="c" * 64,
        extractor_binary_hash="d" * 64,
        extractor_config_hash="e" * 64,
        file_size=123,
    )
    assert o1.evidence_object_id == o2.evidence_object_id
    assert o1.to_dict() == o2.to_dict()


def test_evidence_object_persist_idempotent(tmp_path: Path):
    # tmp_path is acting as evidence_store_root here
    obj = EvidenceObject.build(
        evidence_snapshot_id="a" * 64,
        policy_snapshot_id="b" * 64,
        file_hash="c" * 64,
        extractor_binary_hash="d" * 64,
        extractor_config_hash="e" * 64,
        file_size=123,
    )

    p1 = persist_evidence_object_immutable(evidence_store_root=tmp_path, obj=obj)
    p2 = persist_evidence_object_immutable(evidence_store_root=tmp_path, obj=obj)

    assert p1 == p2
    assert p1.exists()
