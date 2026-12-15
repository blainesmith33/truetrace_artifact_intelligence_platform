from __future__ import annotations

import copy

from aletheia_forensis.advisory.runner import maybe_run_advisory
from aletheia_forensis.advisory.config import AdvisoryConfig


def _authoritative_state_minimal():
    return {
        "evidence_snapshot_id": "E1",
        "policy_snapshot_id": "P1",
        "stop_state": "UNKNOWN",
        "determinism_envelope": {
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
        },
    }


def test_advisory_disabled_is_strict_noop():
    state = _authoritative_state_minimal()

    result = maybe_run_advisory(
        config=AdvisoryConfig(enabled=False),
        authoritative_state=state,
    )

    assert result is None


def test_advisory_enabled_produces_packet_and_does_not_mutate_state():
    state = _authoritative_state_minimal()
    state_before = copy.deepcopy(state)

    result = maybe_run_advisory(
        config=AdvisoryConfig(enabled=True),
        authoritative_state=state,
    )

    assert result is not None
    # Defense-in-depth: MUST NOT mutate nested determinism_envelope
    assert state == state_before
