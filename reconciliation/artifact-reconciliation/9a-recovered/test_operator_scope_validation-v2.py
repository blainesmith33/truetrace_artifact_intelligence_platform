import pytest

from aletheia_forensis.operator.validate import validate_operator_scope_dict


def test_valid_operator_scope_passes():
    scope = {
        "schema_id": "https://aletheia-forensis/schemas/operator/OperatorScopeSchema_1.json",
        "schema_version": "1.0",
        "identity_scope_ids": ["identity_1", "identity_2"],
        "allowed_issue_types": ["DUPLICATE", "MISLABEL"],
    }
    validate_operator_scope_dict(scope)


def test_empty_identity_scope_fails():
    scope = {
        "schema_id": "https://aletheia-forensis/schemas/operator/OperatorScopeSchema_1.json",
        "schema_version": "1.0",
        "identity_scope_ids": [],
        "allowed_issue_types": ["DUPLICATE"],
    }
    with pytest.raises(Exception):
        validate_operator_scope_dict(scope)


def test_empty_issue_types_fails():
    scope = {
        "schema_id": "https://aletheia-forensis/schemas/operator/OperatorScopeSchema_1.json",
        "schema_version": "1.0",
        "identity_scope_ids": ["identity_1"],
        "allowed_issue_types": [],
    }
    with pytest.raises(Exception):
        validate_operator_scope_dict(scope)


def test_filesystem_path_rejected():
    scope = {
        "schema_id": "https://aletheia-forensis/schemas/operator/OperatorScopeSchema_1.json",
        "schema_version": "1.0",
        "identity_scope_ids": ["/mnt/media/movie.mkv"],
        "allowed_issue_types": ["DUPLICATE"],
    }
    with pytest.raises(ValueError):
        validate_operator_scope_dict(scope)
