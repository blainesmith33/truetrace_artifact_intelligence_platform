from __future__ import annotations

from jsonschema import Draft202012Validator

from aletheia_forensis.advisory.load import (
    load_advisory_packet_schema_v1,
    load_retrieval_set_schema_v1,
)


def test_advisory_packet_schema_loads_and_is_draft_2020_12():
    schema = load_advisory_packet_schema_v1()
    assert isinstance(schema, dict)
    assert schema.get("$schema") == "https://json-schema.org/draft/2020-12/schema"
    assert schema.get("$id") == "https://aletheia-forensis/schemas/advisory/AdvisoryPacketSchema_1.json"

    # Redundant assertion: load() already enforces this, but keep it explicit.
    Draft202012Validator.check_schema(schema)


def test_retrieval_set_schema_loads_and_is_draft_2020_12():
    schema = load_retrieval_set_schema_v1()
    assert isinstance(schema, dict)
    assert schema.get("$schema") == "https://json-schema.org/draft/2020-12/schema"
    assert schema.get("$id") == "https://aletheia-forensis/schemas/advisory/RetrievalSetSchema_1.json"

    Draft202012Validator.check_schema(schema)


def test_schemas_are_distinct_objects():
    a = load_advisory_packet_schema_v1()
    r = load_retrieval_set_schema_v1()
    assert a is not r
    assert a.get("$id") != r.get("$id")
