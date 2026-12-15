# src/aletheia_forensis/tests/test_schema_validate_tripwire.py

from __future__ import annotations

import pytest

from aletheia_forensis.schema.validate import SchemaError, validate_schema_strict


def test_schema_validate_module_imports_and_executes() -> None:
    """
    Tripwire test.

    Purpose:
    - Fail hard if schema.validate.py is truncated, corrupted, or half-written.
    - Fail hard if validate_schema_strict is missing or non-functional.

    This test intentionally passes invalid input and asserts the
    *expected* SchemaError is raised.
    """
    with pytest.raises(SchemaError):
        validate_schema_strict("evidence_object", {})
