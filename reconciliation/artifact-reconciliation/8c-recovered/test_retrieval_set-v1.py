import pytest
from blake3 import blake3

from aletheia_forensis.advisory.retrieval_ids import compute_retrieval_set_id
from aletheia_forensis.advisory.retrieval_validate import (
    validate_retrieval_set,
)
from aletheia_forensis.advisory.load import load_retrieval_set_schema_v1
from aletheia_forensis.advisory.validate import (
    F1_SchemaViolation,
    F10_InternalInvariantBroken,
)


def _blake3_hex(data: bytes) -> str:
    return blake3(data).hexdigest()


def _base_retrieval(*, excerpt_text: str = "example text"):
    """
    Construct a RetrievalSet that matches hardened invariants:
    - excerpt_hash must be blake3(excerpt_text) hex
    - retrieval_set_id is set by caller (PENDING here)
    """
    excerpt_hash = _blake3_hex(excerpt_text.encode("utf-8"))

    return {
        "retrieval_set_id": "PENDING",
        "schema_version": 1,
        "retrieval_timestamp": "2026-01-01T00:00:00Z",
        "sources": [
            {
                "source_id": "s1",
                "kind": "local_corpus",
                "locator": "test",
            }
        ],
        "items": [
            {
                "item_id": "i1",
                "source_id": "s1",
                "excerpt_hash": excerpt_hash,
                "excerpt_text": excerpt_text,
                "relevance_rationale": "relevant",
            }
        ],
    }


def test_retrieval_set_id_is_deterministic():
    rs = _base_retrieval()
    rs_id = compute_retrieval_set_id(rs)
    rs["retrieval_set_id"] = rs_id

    rs2 = _base_retrieval()
    rs2["retrieval_set_id"] = compute_retrieval_set_id(rs2)

    assert rs["retrieval_set_id"] == rs2["retrieval_set_id"]


def test_invalid_source_reference_hard_fails():
    schema = load_retrieval_set_schema_v1()
    rs = _base_retrieval()
    rs["items"][0]["source_id"] = "unknown"

    with pytest.raises(F10_InternalInvariantBroken):
        validate_retrieval_set(rs, schema=schema)


def test_excerpt_hash_must_be_valid_blake3_hex():
    schema = load_retrieval_set_schema_v1()
    rs = _base_retrieval()

    rs["items"][0]["excerpt_hash"] = "hash123"  # not 64-hex
    with pytest.raises(F10_InternalInvariantBroken):
        validate_retrieval_set(rs, schema=schema)


def test_excerpt_hash_must_bind_excerpt_text():
    schema = load_retrieval_set_schema_v1()
    rs = _base_retrieval(excerpt_text="example text")

    # Keep hash for "example text", but change the text -> must fail
    rs["items"][0]["excerpt_text"] = "tampered text"
    with pytest.raises(F10_InternalInvariantBroken):
        validate_retrieval_set(rs, schema=schema)


def test_duplicate_source_ids_hard_fail():
    schema = load_retrieval_set_schema_v1()
    rs = _base_retrieval()

    rs["sources"].append(
        {
            "source_id": "s1",  # duplicate
            "kind": "local_corpus",
            "locator": "dup",
        }
    )

    with pytest.raises(F10_InternalInvariantBroken):
        validate_retrieval_set(rs, schema=schema)


def test_missing_excerpt_text_hard_fails():
    schema = load_retrieval_set_schema_v1()
    rs = _base_retrieval()

    rs["items"][0]["excerpt_text"] = ""
    with pytest.raises(F10_InternalInvariantBroken):
        validate_retrieval_set(rs, schema=schema)


def test_missing_excerpt_hash_hard_fails():
    schema = load_retrieval_set_schema_v1()
    rs = _base_retrieval()

    rs["items"][0]["excerpt_hash"] = ""
    with pytest.raises(F10_InternalInvariantBroken):
        validate_retrieval_set(rs, schema=schema)


def test_schema_violation_hard_fails():
    schema = load_retrieval_set_schema_v1()
    rs = _base_retrieval()

    # Break schema type: items must be a list
    rs["items"] = "not-a-list"
    with pytest.raises(F1_SchemaViolation):
        validate_retrieval_set(rs, schema=schema)


def test_expected_retrieval_set_id_binding_mismatch_hard_fails():
    schema = load_retrieval_set_schema_v1()
    rs = _base_retrieval()
    real_id = compute_retrieval_set_id(rs)
    rs["retrieval_set_id"] = real_id

    # Pass an expected id that is different, but still shaped like hex
    bad_last = "0" if real_id[-1] != "0" else "1"
    bad_id = real_id[:-1] + bad_last

    with pytest.raises(F10_InternalInvariantBroken):
        validate_retrieval_set(rs, schema=schema, expected_retrieval_set_id=bad_id)


def test_expected_retrieval_set_id_binding_success():
    schema = load_retrieval_set_schema_v1()
    rs = _base_retrieval()
    real_id = compute_retrieval_set_id(rs)
    rs["retrieval_set_id"] = real_id

    # Should not raise
    validate_retrieval_set(rs, schema=schema, expected_retrieval_set_id=real_id)
