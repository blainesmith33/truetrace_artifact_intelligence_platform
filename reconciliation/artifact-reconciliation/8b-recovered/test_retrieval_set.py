import pytest

from aletheia_forensis.advisory.retrieval_ids import compute_retrieval_set_id
from aletheia_forensis.advisory.retrieval_validate import validate_retrieval_set
from aletheia_forensis.advisory.load import load_retrieval_set_schema_v1


def _base_retrieval():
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
                "excerpt_hash": "hash123",
                "excerpt_text": "example text",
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

    with pytest.raises(Exception):
        validate_retrieval_set(rs, schema=schema)
