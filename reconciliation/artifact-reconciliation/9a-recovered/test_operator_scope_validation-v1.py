import pytest

from aletheia_forensis.operator.object import OperatorScope


def test_valid_operator_scope_passes():
    scope = OperatorScope(
        schema_id="https://aletheia-forensis/schemas/operator/OperatorScopeSchema_1.json",
        schema_version=1,
        identity_scope_ids=["identity_1", "identity_2"],
        allowed_issue_types=["DUPLICATE", "MISLABEL"],
    )

    scope.validate()


def test_empty_identity_scope_fails():
    scope = OperatorScope(
        schema_id="https://aletheia-forensis/schemas/operator/OperatorScopeSchema_1.json",
        schema_version=1,
        identity_scope_ids=[],
        allowed_issue_types=["DUPLICATE"],
    )

    with pytest.raises(ValueError):
        scope.validate()


def test_empty_issue_types_fails():
    scope = OperatorScope(
        schema_id="https://aletheia-forensis/schemas/operator/OperatorScopeSchema_1.json",
        schema_version=1,
        identity_scope_ids=["identity_1"],
        allowed_issue_types=[],
    )

    with pytest.raises(ValueError):
        scope.validate()


def test_filesystem_path_rejected():
    scope = OperatorScope(
        schema_id="https://aletheia-forensis/schemas/operator/OperatorScopeSchema_1.json",
        schema_version=1,
        identity_scope_ids=["/mnt/media/movie.mkv"],
        allowed_issue_types=["DUPLICATE"],
    )

    with pytest.raises(ValueError):
        scope.validate()
