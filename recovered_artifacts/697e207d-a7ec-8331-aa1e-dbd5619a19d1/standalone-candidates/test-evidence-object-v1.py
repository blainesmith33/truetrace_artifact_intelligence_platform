# Historical standalone artifact — src/aletheia_forensis/tests/test_evidence_object.py

Conversation: 1c (697e207d-a7ec-8331-aa1e-dbd5619a19d1)
Raw JSON message ID: 836e7ab6-858d-46b1-b62f-2c4e05961298
Payload ordinal: 24
Original path: src/aletheia_forensis/tests/test_evidence_object.py
Disposition: Historical test suite payload.

Preserved as historical source. Not executed or declared current canonical implementation.

from pathlib import Path

from subsystem1.evidence_object import EvidenceObject, persist_evidence_object_immutable

def test_evidence_object_deterministic_id(tmp_path: Path, helpers):
    # helpers should expose canonical_json_bytes, blake3_hex, validate_schema_strict, etc.
    o1 = EvidenceObject.build(
        evidence_snapshot_id="a"*64,
        policy_snapshot_id="b"*64,
        file_hash="c"*64,
        extractor_binary_hash="d"*64,
        extractor_config_hash="e"*64,
        file_size=123,
        validate_schema_strict=helpers.validate_schema_strict,
        canonical_json_bytes=helpers.canonical_json_bytes,
        blake3_hex=helpers.blake3_hex,
    )
    o2 = EvidenceObject.build(
        evidence_snapshot_id="a"*64,
        policy_snapshot_id="b"*64,
        file_hash="c"*64,
        extractor_binary_hash="d"*64,
        extractor_config_hash="e"*64,
        file_size=123,
        validate_schema_strict=helpers.validate_schema_strict,
        canonical_json_bytes=helpers.canonical_json_bytes,
        blake3_hex=helpers.blake3_hex,
    )
    assert o1.evidence_object_id == o2.evidence_object_id
    assert o1.to_dict() == o2.to_dict()


def test_evidence_object_persist_idempotent(tmp_path: Path, helpers):
    root = tmp_path
    obj = EvidenceObject.build(
        evidence_snapshot_id="a"*64,
        policy_snapshot_id="b"*64,
        file_hash="c"*64,
        extractor_binary_hash="d"*64,
        extractor_config_hash="e"*64,
        file_size=123,
        validate_schema_strict=helpers.validate_schema_strict,
        canonical_json_bytes=helpers.canonical_json_bytes,
        blake3_hex=helpers.blake3_hex,
    )

    p1 = persist_evidence_object_immutable(
        root=root,
        obj=obj,
        canonical_json_bytes=helpers.canonical_json_bytes,
        atomic_write_bytes=helpers.atomic_write_bytes,
        file_lock=helpers.file_lock,
    )
    p2 = persist_evidence_object_immutable(
        root=root,
        obj=obj,
        canonical_json_bytes=helpers.canonical_json_bytes,
        atomic_write_bytes=helpers.atomic_write_bytes,
        file_lock=helpers.file_lock,
    )
    assert p1 == p2
    assert p1.read_bytes() == helpers.canonical_json_bytes(obj.to_dict())
