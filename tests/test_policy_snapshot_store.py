import pytest
from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot

def test_policy_identity_and_immutability(tmp_path):
    a = persist_policy_snapshot(root_policy_dir=tmp_path, policy_obj={"b": 2, "a": 1})
    b = persist_policy_snapshot(root_policy_dir=tmp_path, policy_obj={"a": 1, "b": 2})
    assert a == b
    a.path.write_bytes(b"tampered")
    with pytest.raises(RuntimeError):
        persist_policy_snapshot(root_policy_dir=tmp_path, policy_obj={"a": 1, "b": 2})
