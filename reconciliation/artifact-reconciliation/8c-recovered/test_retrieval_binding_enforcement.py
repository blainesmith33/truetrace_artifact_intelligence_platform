import pytest

from aletheia_forensis.advisory.build import (
    build_advisory_packet,
    AdvisorySection,
    AdvisorySectionBlock,
)
from aletheia_forensis.advisory.load import load_advisory_packet_schema_v1
from aletheia_forensis.advisory.retrieval_binding import (
    compute_advisory_retrieval_binding_id,
)
from aletheia_forensis.advisory.validate import F3_DeterminismEnvelopeError


def _section():
    return AdvisorySection(
        section_id="s1",
        title="Test",
        local_stop_state="UNKNOWN",
        content=[AdvisorySectionBlock(kind="summary", text="ok")],
    )


def _env(evidence_id="e1", policy_id="p1", advisory_retrieval_set_id="NONE"):
    return {
        "file_hash": "fh",
        "extractor_binary_hash": "bh",
        "extractor_config_hash": "ch",
        "schema_versions": {
            "advisory_packet": 1,
            "retrieval_set": 1,
        },
        "policy_snapshot_id": policy_id,
        "evidence_snapshot_id": evidence_id,
        "model_hash": "MODEL_NONE",
        "advisory_retrieval_set_id": advisory_retrieval_set_id,
    }


def test_empty_retrieval_set_ids_requires_none_binding():
    schema = load_advisory_packet_schema_v1()

    with pytest.raises(F3_DeterminismEnvelopeError):
        build_advisory_packet(
            evidence_snapshot_id="e1",
            policy_snapshot_id="p1",
            stop_state="UNKNOWN",
            determinism_envelope=_env(advisory_retrieval_set_id="NOT_NONE"),
            retrieval_set_ids=[],
            advisory_sections=[_section()],
            advisory_packet_schema=schema,
        )


def test_empty_retrieval_set_ids_accepts_none_binding():
    schema = load_advisory_packet_schema_v1()

    # Should not raise
    build_advisory_packet(
        evidence_snapshot_id="e1",
        policy_snapshot_id="p1",
        stop_state="UNKNOWN",
        determinism_envelope=_env(advisory_retrieval_set_id="NONE"),
        retrieval_set_ids=[],
        advisory_sections=[_section()],
        advisory_packet_schema=schema,
    )


def test_non_empty_retrieval_set_ids_requires_correct_binding_hash():
    schema = load_advisory_packet_schema_v1()

    # Incorrect binding should fail
    with pytest.raises(F3_DeterminismEnvelopeError):
        build_advisory_packet(
            evidence_snapshot_id="e1",
            policy_snapshot_id="p1",
            stop_state="UNKNOWN",
            determinism_envelope=_env(advisory_retrieval_set_id="NONE"),
            retrieval_set_ids=["rs1", "rs2"],
            advisory_sections=[_section()],
            advisory_packet_schema=schema,
        )


def test_non_empty_retrieval_set_ids_accepts_correct_binding_hash():
    schema = load_advisory_packet_schema_v1()

    retrieval_ids = ["rs1", "rs2"]
    binding = compute_advisory_retrieval_binding_id(retrieval_ids)

    # Should not raise
    build_advisory_packet(
        evidence_snapshot_id="e1",
        policy_snapshot_id="p1",
        stop_state="UNKNOWN",
        determinism_envelope=_env(advisory_retrieval_set_id=binding),
        retrieval_set_ids=retrieval_ids,
        advisory_sections=[_section()],
        advisory_packet_schema=schema,
    )


def test_binding_is_order_sensitive_and_enforced():
    schema = load_advisory_packet_schema_v1()

    a = ["rs1", "rs2"]
    b = ["rs2", "rs1"]
    assert a != b

    binding_a = compute_advisory_retrieval_binding_id(a)
    binding_b = compute_advisory_retrieval_binding_id(b)
    assert binding_a != binding_b

    # Using binding_a with retrieval_ids b must fail
    with pytest.raises(F3_DeterminismEnvelopeError):
        build_advisory_packet(
            evidence_snapshot_id="e1",
            policy_snapshot_id="p1",
            stop_state="UNKNOWN",
            determinism_envelope=_env(advisory_retrieval_set_id=binding_a),
            retrieval_set_ids=b,
            advisory_sections=[_section()],
            advisory_packet_schema=schema,
        )


def test_binding_is_deterministic_for_same_inputs():
    retrieval_ids = ["rs1", "rs2", "rs3"]
    b1 = compute_advisory_retrieval_binding_id(list(retrieval_ids))
    b2 = compute_advisory_retrieval_binding_id(list(retrieval_ids))
    assert b1 == b2
