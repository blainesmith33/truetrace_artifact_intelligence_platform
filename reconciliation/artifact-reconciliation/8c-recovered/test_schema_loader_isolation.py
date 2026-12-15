"""
Subsystem 8 — Advisory Intelligence Layer
Schema loader isolation.

This proves that:
- load_*_schema_v1() NEVER returns a shared mutable dict instance
- caller-side mutation cannot affect later schema loads
"""

from __future__ import annotations

from aletheia_forensis.advisory.load import (
    load_advisory_packet_schema_v1,
    load_retrieval_set_schema_v1,
)


def test_advisory_packet_schema_loader_isolation():
    s1 = load_advisory_packet_schema_v1()

    # Mutate returned schema deeply
    s1["__MUTATION_TEST__"] = True
    if isinstance(s1.get("properties"), dict):
        s1["properties"]["__MUTATION_TEST__"] = {"type": "string"}

    s2 = load_advisory_packet_schema_v1()

    assert "__MUTATION_TEST__" not in s2
    if isinstance(s2.get("properties"), dict):
        assert "__MUTATION_TEST__" not in s2["properties"]


def test_retrieval_set_schema_loader_isolation():
    s1 = load_retrieval_set_schema_v1()

    # Mutate returned schema deeply
    s1["__MUTATION_TEST__"] = True
    if isinstance(s1.get("properties"), dict):
        s1["properties"]["__MUTATION_TEST__"] = {"type": "string"}

    s2 = load_retrieval_set_schema_v1()

    assert "__MUTATION_TEST__" not in s2
    if isinstance(s2.get("properties"), dict):
        assert "__MUTATION_TEST__" not in s2["properties"]
