# Historical test artifact — src/aletheia_forensis/tests/test_dupe_mislabel_schema_required_fields.py

Conversation: 4c (697ea1da-4474-832c-a044-cb245432709f)
Raw JSON message ID: 2b8417f1-d9e4-4098-89fa-0a7f9d01000d
Payload ordinal: 5
Original path: src/aletheia_forensis/tests/test_dupe_mislabel_schema_required_fields.py

Historical test candidate; not executed in the current canonical repository.

import pytest

from aletheia_forensis.dupe_mislabel.validate import validate_artifact


def test_duplicate_cluster_missing_required_fields_hard_fails():
    # Minimal but missing required fields beyond schema_version
    with pytest.raises(Exception):
        validate_artifact({"schema_version": "DuplicateClusterSchema:1"})

    # Missing stop_state should fail
    obj = {
        "schema_version": "DuplicateClusterSchema:1",
        "policy_snapshot_id": "blake3:" + ("0" * 64),
        "evidence_snapshot_id": "blake3:" + ("1" * 64),
        "toolchain_manifest_id": "blake3:" + ("2" * 64),
        "identity_scope_key": None,
        "identity_scope_status": "SCOPE_VALID",
        "files": ["blake3:" + ("a" * 64), "blake3:" + ("b" * 64)],
        "cluster_state": "DUPLICATE_CLUSTER_CONFIRMED",
        "basis": "TIER_1_ALL",
        "supporting_duplicate_object_ids": [],
        "missing_requirements": [],
        "failed_requirements": [],
        "blockers": [],
        "confidence": "HIGH",
        "duplicate_cluster_id": "blake3:" + ("3" * 64),
        "evaluation_timestamp_utc": "2026-01-01T00:00:00Z",
    }
    with pytest.raises(Exception):
        validate_artifact(obj)


def test_correction_plan_missing_required_fields_hard_fails():
    with pytest.raises(Exception):
        validate_artifact({"schema_version": "CorrectionPlanSchema:1"})
