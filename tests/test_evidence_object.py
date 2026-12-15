from pathlib import Path

from aletheia_forensis.evidence.object import EvidenceObject, persist_evidence_object_immutable


def test_evidence_object_id_deterministic():
    o1 = EvidenceObject.build(
        evidence_snapshot_id="blake3:" + "a" * 64,
        policy_snapshot_id="blake3:" + "b" * 64,
        file_hash="blake3:" + "c" * 64,
        extractor_binary_hash="blake3:" + "d" * 64,
        extractor_config_hash="blake3:" + "e" * 64,
        file_size=123,
    )
    o2 = EvidenceObject.build(
        evidence_snapshot_id="blake3:" + "a" * 64,
        policy_snapshot_id="blake3:" + "b" * 64,
        file_hash="blake3:" + "c" * 64,
        extractor_binary_hash="blake3:" + "d" * 64,
        extractor_config_hash="blake3:" + "e" * 64,
        file_size=123,
    )
    assert o1.evidence_object_id == o2.evidence_object_id
    assert o1.to_dict() == o2.to_dict()


def test_evidence_object_persist_idempotent(tmp_path: Path):
    # tmp_path is acting as evidence_store_root here
    obj = EvidenceObject.build(
        evidence_snapshot_id="blake3:" + "a" * 64,
        policy_snapshot_id="blake3:" + "b" * 64,
        file_hash="blake3:" + "c" * 64,
        extractor_binary_hash="blake3:" + "d" * 64,
        extractor_config_hash="blake3:" + "e" * 64,
        file_size=123,
    )

    p1 = persist_evidence_object_immutable(evidence_store_root=tmp_path, obj=obj)
    p2 = persist_evidence_object_immutable(evidence_store_root=tmp_path, obj=obj)

    assert p1 == p2
    assert p1.exists()
