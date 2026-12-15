from dataclasses import replace
import pytest
from aletheia_forensis.evidence.object import EvidenceObject, persist_evidence_object_immutable
from aletheia_forensis.evidence.gap import EvidenceGap, persist_evidence_gap_immutable
from aletheia_forensis.schema.validate import SchemaError, validate_schema_strict

def ident(ch):
    return "blake3:" + ch * 64

def object_fixture():
    return EvidenceObject.build(evidence_snapshot_id=ident("a"), policy_snapshot_id=ident("b"), file_hash=ident("c"), extractor_binary_hash=ident("d"), extractor_config_hash=ident("e"))

def test_object_rejects_bare_hash():
    with pytest.raises(SchemaError):
        EvidenceObject.build(evidence_snapshot_id="a"*64, policy_snapshot_id=ident("b"), file_hash=ident("c"), extractor_binary_hash=ident("d"), extractor_config_hash=ident("e"))

def test_object_tamper(tmp_path):
    obj = object_fixture()
    path = persist_evidence_object_immutable(evidence_store_root=tmp_path, obj=obj)
    assert path.parent.name == obj.evidence_object_id[7:9]
    path.write_bytes(b"tampered")
    with pytest.raises(RuntimeError):
        persist_evidence_object_immutable(evidence_store_root=tmp_path, obj=obj)

def test_forged_object_rejected(tmp_path):
    with pytest.raises(ValueError):
        persist_evidence_object_immutable(evidence_store_root=tmp_path, obj=replace(object_fixture(), file_size=1))

def test_gap_determinism_and_immutability(tmp_path):
    args = dict(evidence_snapshot_id=ident("a"), policy_snapshot_id=ident("b"), reason="missing evidence")
    gap = EvidenceGap.build(**args)
    assert gap == EvidenceGap.build(**args)
    assert gap.stop_state == "HALT_STRUCTURAL"
    path = persist_evidence_gap_immutable(evidence_store_root=tmp_path, gap=gap)
    assert path == persist_evidence_gap_immutable(evidence_store_root=tmp_path, gap=gap)
    path.write_bytes(b"tampered")
    with pytest.raises(RuntimeError):
        persist_evidence_gap_immutable(evidence_store_root=tmp_path, gap=gap)

def test_schema_rejects_unknown_fields_and_versions():
    obj = object_fixture().to_dict()
    with pytest.raises(SchemaError):
        validate_schema_strict("evidence_object", dict(obj, extra=True))
    with pytest.raises(SchemaError):
        validate_schema_strict("evidence_object", dict(obj, schema_version="2.0"))
