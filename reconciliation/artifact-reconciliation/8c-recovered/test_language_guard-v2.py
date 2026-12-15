import pytest

from aletheia_forensis.advisory.build import (
    build_advisory_packet,
    AdvisorySection,
    AdvisorySectionBlock,
)
from aletheia_forensis.advisory.load import load_advisory_packet_schema_v1
from aletheia_forensis.advisory.validate import F4_AuthorityLeakage


def _env():
    return {
        "file_hash": "fh",
        "extractor_binary_hash": "bh",
        "extractor_config_hash": "ch",
        "schema_versions": {
            "advisory_packet": 1,
            "retrieval_set": 1,
        },
        "policy_snapshot_id": "P1",
        "evidence_snapshot_id": "E1",
        "model_hash": "MODEL_NONE",
        "advisory_retrieval_set_id": "NONE",
    }


def test_most_likely_language_is_forbidden():
    schema = load_advisory_packet_schema_v1()

    bad = AdvisorySection(
        section_id="s1",
        title="Bad",
        local_stop_state="UNKNOWN",
        content=[
            AdvisorySectionBlock(
                kind="summary",
                text="This is most likely the correct version.",
            )
        ],
    )

    with pytest.raises(F4_AuthorityLeakage):
        build_advisory_packet(
            evidence_snapshot_id="E1",
            policy_snapshot_id="P1",
            stop_state="UNKNOWN",
            determinism_envelope=_env(),
            retrieval_set_ids=[],
            advisory_sections=[bad],
            advisory_packet_schema=schema,
        )


def test_neutral_language_is_allowed():
    schema = load_advisory_packet_schema_v1()

    ok = AdvisorySection(
        section_id="s1",
        title="OK",
        local_stop_state="UNKNOWN",
        content=[
            AdvisorySectionBlock(
                kind="summary",
                text="Non-authoritative note for human review only.",
            )
        ],
    )

    build_advisory_packet(
        evidence_snapshot_id="E1",
        policy_snapshot_id="P1",
        stop_state="UNKNOWN",
        determinism_envelope=_env(),
        retrieval_set_ids=[],
        advisory_sections=[ok],
        advisory_packet_schema=schema,
    )
