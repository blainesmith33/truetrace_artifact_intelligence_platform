# src/aletheia_forensis/tests/test_schema_validate_tripwire.py

from __future__ import annotations

import pytest

from aletheia_forensis.schema.validate import SchemaError, validate_schema_strict


def test_schema_validate_module_imports_and_executes() -> None:
    """
    Tripwire: ensures schema.validate is syntactically intact and executable.

    We deliberately avoid depending on any particular JSON schema payload here.
    If the module is truncated/corrupted, import will fail or the call will not behave as expected.
    """
    with pytest.raises(SchemaError):
        validate_schema_strict("evidence_object", {})
