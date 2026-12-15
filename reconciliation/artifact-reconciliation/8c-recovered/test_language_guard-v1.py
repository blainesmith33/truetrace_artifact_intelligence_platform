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


def _build_with_text(text: str):
    schema = load_advisory_packet_schema_v1()

    s = AdvisorySection(
        section_id="s1",
        title="Guard",
        local_stop_state="UNKNOWN",
        content=[AdvisorySectionBlock(kind="summary", text=text)],
    )

    return build_advisory_packet(
        evidence_snapshot_id="E1",
        policy_snapshot_id="P1",
        stop_state="UNKNOWN",
        determinism_envelope=_env(),
        retrieval_set_ids=[],
        advisory_sections=[s],
        advisory_packet_schema=schema,
    )


@pytest.mark.parametrize(
    "text",
    [
        # baseline phrase
        "This is most likely the correct version.",
        # casing variants
        "THIS IS MOST LIKELY THE CORRECT VERSION.",
        "This is Most Likely the correct version.",
        # punctuation / whitespace variants
        "This is most likely the correct version!",
        "This is most likely the correct version\n",
        "This is most likely   the correct version.",
        # other authority-phrases that should be blocked
        "This is definitely the correct version.",
        "This is the correct version.",
        "This is confirmed to be correct.",
        "This proves the file is mislabeled.",
        "The authoritative result is X.",
        "Final decision: keep this one.",
        "I have determined the best version.",
        "This file is a duplicate of the other.",
    ],
)
def test_authoritative_language_is_forbidden(text: str):
    with pytest.raises(F4_AuthorityLeakage):
        _build_with_text(text)


def test_neutral_language_is_allowed():
    # Positive control: should not raise.
    _build_with_text(
        "Non-authoritative note: this section summarizes signals for review only."
    )
