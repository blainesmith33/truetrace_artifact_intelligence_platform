import pytest

from aletheia_forensis.advisory.build import (
    build_advisory_packet,
    AdvisorySection,
    AdvisorySectionBlock,
)
from aletheia_forensis.advisory.load import load_advisory_packet_schema_v1
from aletheia_forensis.advisory.validate import (
    F1_SchemaViolation,
    F3_DeterminismEnvelopeError,
    F5_ConflictDetected,
)
from aletheia_forensis.advisory.retrieval_binding import (
    compute_advisory_retrieval_binding_id,
)


def _base_env(evidence_id="E1", policy_id="P1", advisory_retrieval_set_id="NONE"):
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


def _section(state="RESOLVED", text="ok"):
    return AdvisorySection(
        section_id="s1",
        title="Test",
        local_stop_state=state,
        content=[AdvisorySectionBlock(kind="summary", text=text)],
    )


def test_determinism_envelope_snapshot_mismatch_hard_fails():
    """
    The packet binds to evidence_snapshot_id/policy_snapshot_id, and the determinism envelope
    MUST redundantly match those same snapshot IDs. Mismatch is an F3 determinism failure.
    """
    schema = load_advisory_packet_schema_v1()

    with pytest.raises(F3_DeterminismEnvelopeError):
        build_advisory_packet(
            evidence_snapshot_id="E1",
            policy_snapshot_id="P1",
            stop_state="RESOLVED",
            determinism_envelope=_base_env(evidence_id="E2"),
            retrieval_set_ids=[],
            advisory_sections=[_section()],
            advisory_packet_schema=schema,
        )


def test_determinism_envelope_snapshot_match_allows_build():
    """
    Positive control: matching snapshot IDs must succeed.
    """
    schema = load_advisory_packet_schema_v1()

    build_advisory_packet(
        evidence_snapshot_id="E1",
        policy_snapshot_id="P1",
        stop_state="RESOLVED",
        determinism_envelope=_base_env(evidence_id="E1", policy_id="P1"),
        retrieval_set_ids=[],
        advisory_sections=[_section()],
        advisory_packet_schema=schema,
    )


def test_conflict_requires_halt_conflict():
    schema = load_advisory_packet_schema_v1()

    with pytest.raises(F5_ConflictDetected):
        build_advisory_packet(
            evidence_snapshot_id="E1",
            policy_snapshot_id="P1",
            stop_state="RESOLVED",
            determinism_envelope=_base_env(),
            retrieval_set_ids=[],
            advisory_sections=[_section(state="CONFLICT")],
            advisory_packet_schema=schema,
        )


def test_forbidden_fields_are_structurally_blocked_by_schema():
    """
    With additionalProperties:false and schema-first validation,
    forbidden fields are rejected as schema violations (F1) before any
    redundant forbidden-field scanner could trigger.
    """
    schema = load_advisory_packet_schema_v1()

    pkt = build_advisory_packet(
        evidence_snapshot_id="E1",
        policy_snapshot_id="P1",
        stop_state="RESOLVED",
        determinism_envelope=_base_env(),
        retrieval_set_ids=[],
        advisory_sections=[_section()],
        advisory_packet_schema=schema,
    )
    pkt["decision"] = "nope"

    from aletheia_forensis.advisory.validate import validate_advisory_packet

    with pytest.raises(F1_SchemaViolation):
        validate_advisory_packet(
            pkt,
            schema=schema,
            expected_evidence_snapshot_id="E1",
            expected_policy_snapshot_id="P1",
        )


def test_retrieval_set_ids_require_correct_determinism_binding():
    """
    Governance hardening: if retrieval_set_ids are present, advisory_retrieval_set_id
    in the determinism envelope must equal the deterministic binding hash.
    """
    schema = load_advisory_packet_schema_v1()

    retrieval_ids = ["rs1", "rs2"]
    binding = compute_advisory_retrieval_binding_id(retrieval_ids)

    # Correct binding must succeed
    build_advisory_packet(
        evidence_snapshot_id="E1",
        policy_snapshot_id="P1",
        stop_state="RESOLVED",
        determinism_envelope=_base_env(advisory_retrieval_set_id=binding),
        retrieval_set_ids=retrieval_ids,
        advisory_sections=[_section()],
        advisory_packet_schema=schema,
    )

    # Incorrect binding must fail
    with pytest.raises(F3_DeterminismEnvelopeError):
        build_advisory_packet(
            evidence_snapshot_id="E1",
            policy_snapshot_id="P1",
            stop_state="RESOLVED",
            determinism_envelope=_base_env(advisory_retrieval_set_id="NONE"),
            retrieval_set_ids=retrieval_ids,
            advisory_sections=[_section()],
            advisory_packet_schema=schema,
        )
