from dataclasses import dataclass
from typing import List

from aletheia_forensis.operator.validate import validate_operator_scope


@dataclass(frozen=True)
class OperatorScope:
    schema_id: str
    schema_version: int
    identity_scope_ids: List[str]
    allowed_issue_types: List[str]

    def validate(self) -> None:
        validate_operator_scope(self)
