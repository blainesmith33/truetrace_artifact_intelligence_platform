from aletheia_forensis.schema import validate_schema


_OPERATOR_SCOPE_SCHEMA_URI = (
    "https://aletheia-forensis/schemas/operator/OperatorScopeSchema_1.json"
)


def validate_operator_scope(scope) -> None:
    """
    Governance-critical validation.

    Hard-fails if:
    - schema mismatch
    - empty scope
    - implicit expansion attempts
    """

    validate_schema(
        obj=scope.__dict__,
        schema_uri=_OPERATOR_SCOPE_SCHEMA_URI,
    )

    if not scope.identity_scope_ids:
        raise ValueError("OperatorScope.identity_scope_ids must not be empty")

    if not scope.allowed_issue_types:
        raise ValueError("OperatorScope.allowed_issue_types must not be empty")

    for value in scope.identity_scope_ids:
        if "/" in value or "\\" in value:
            raise ValueError(
                "Filesystem paths are forbidden in OperatorScope.identity_scope_ids"
            )

    for value in scope.allowed_issue_types:
        if value.strip() != value:
            raise ValueError(
                "OperatorScope.allowed_issue_types must be canonical strings"
            )
