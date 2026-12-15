"""
Subsystem 8 — Advisory Intelligence Layer
Structural validation for RetrievalSet artifacts.
"""

from __future__ import annotations
from typing import Dict, Any
from jsonschema import Draft202012Validator

from aletheia_forensis.advisory.validate import (
    AdvisoryValidationError,
    F1_SchemaViolation,
    F10_InternalInvariantBroken,
)


def validate_retrieval_set(
    retrieval_set: Dict[str, Any],
    *,
    schema: Dict[str, Any],
) -> None:
    # Schema validation
    try:
        Draft202012Validator(schema).validate(retrieval_set)
    except Exception as exc:
        raise F1_SchemaViolation(str(exc)) from exc

    # Internal invariants
    source_ids = {s["source_id"] for s in retrieval_set["sources"]}

    for item in retrieval_set["items"]:
        if item["source_id"] not in source_ids:
            raise F10_InternalInvariantBroken(
                f"Retrieval item references unknown source_id: {item['source_id']}"
            )

        # excerpt_hash must not be empty and must bind excerpt_text
        if not item["excerpt_hash"]:
            raise F10_InternalInvariantBroken("Missing excerpt_hash")

        if not item["excerpt_text"]:
            raise F10_InternalInvariantBroken("Missing excerpt_text")
