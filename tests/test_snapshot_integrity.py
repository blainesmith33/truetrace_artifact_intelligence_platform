import json
import pytest
from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot, evidence_snapshot_path, EvidenceSnapshotError
from aletheia_forensis.evidence.object import EvidenceObject, persist_evidence_object_immutable
from aletheia_forensis.provenance.extractor_config import ExtractorConfig, ExtractorConfigError
from aletheia_forensis.provenance.extractor_provenance import ExtractorProvenance
from aletheia_forensis.ids.primitives import compute_file_id, compute_executable_binary_hash, compute_policy_snapshot_id

def test_integrated_evidence(tmp_path):
    source = tmp_path / "input"
    source.write_bytes(b"evidence")
    binary = tmp_path / "extractor"
    binary.write_bytes(b"test binary")
    fid, size = compute_file_id(source)
    policy = compute_policy_snapshot_id({})
    config = ExtractorConfig("ExtractorConfigSchema:1", {})
    prov = ExtractorProvenance.from_parts(extractor_name="ffprobe", extractor_binary_hash=compute_executable_binary_hash(binary), extractor_binary_hash_method="executable_bytes", extractor_config=config)
    args = dict(root_evidence_dir=tmp_path, schema_version="EvidenceSnapshotSchema:1", policy_snapshot_id=policy, extractors=[prov.to_json_obj()], files=[(fid, size)])
    snapshot = persist_evidence_snapshot(**args)
    obj = EvidenceObject.build(evidence_snapshot_id=snapshot.evidence_snapshot_id, policy_snapshot_id=policy, file_hash=fid, extractor_binary_hash=prov.extractor_binary_hash, extractor_config_hash=prov.extractor_config_hash, file_size=size)
    assert persist_evidence_object_immutable(evidence_store_root=tmp_path, obj=obj).exists()
    path = evidence_snapshot_path(tmp_path, snapshot.evidence_snapshot_id)
    record = json.loads(path.read_bytes())
    record["files"][0]["byte_size"] += 1
    path.write_text(json.dumps(record))
    with pytest.raises(EvidenceSnapshotError):
        persist_evidence_snapshot(**args)

def test_invalid_config():
    with pytest.raises(ExtractorConfigError):
        ExtractorConfig("ExtractorConfigSchema:1", {"nested": [1.5]}).config_hash()

def test_invalid_snapshot_path(tmp_path):
    with pytest.raises(EvidenceSnapshotError):
        evidence_snapshot_path(tmp_path, "../../escape")
