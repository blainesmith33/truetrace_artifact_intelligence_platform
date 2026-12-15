import pytest

from aletheia_forensis.advisory.build import (
    build_advisory_packet,
    AdvisorySection,
    AdvisorySectionBlock,
)
from aletheia_forensis.advisory.load import load_advisory_packet_schema_v1
from aletheia_forensis.advisory.validate import (
    F2_SnapshotBindingError,
    F5_ConflictDetected,
    F9_ForbiddenFieldPresent,
)


def _base_env(evidence_id="E1", policy_id="P1"):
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
        "advisory_retrieval_set_id": "NONE",
    }


def _section(state="RESOLVED", text="ok"):
    return AdvisorySection(
        section_id="s1",
        title="Test",
        local_stop_state=state,
        content=[AdvisorySectionBlock(kind="summary", text=text)],
    )


def test_snapshot_binding_mismatch_hard_fails():
    schema = load_advisory_packet_schema_v1()

    with pytest.raises(F2_SnapshotBindingError):
        build_advisory_packet(
            evidence_snapshot_id="E1",
            policy_snapshot_id="P1",
            stop_state="RESOLVED",
            determinism_envelope=_base_env(evidence_id="E2"),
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


def test_forbidden_field_detection():
    schema = load_advisory_packet_schema_v1()

    # Inject forbidden word into content structure
    bad_section = AdvisorySection(
        section_id="s1",
        title="Bad",
        local_stop_state="RESOLVED",
        content=[
            AdvisorySectionBlock(
                kind="summary",
                text="decision: pick this file",
            )
        ],
    )

    with pytest.raises(F9_ForbiddenFieldPresent):
        build_advisory_packet(
            evidence_snapshot_id="E1",
            policy_snapshot_id="P1",
            stop_state="RESOLVED",
            determinism_envelope=_base_env(),
            retrieval_set_ids=[],
            advisory_sections=[bad_section],
            advisory_packet_schema=schema,
        )
