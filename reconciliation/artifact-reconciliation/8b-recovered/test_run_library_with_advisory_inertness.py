"""
Subsystem 8 — Formal Inertness Proof at the Runtime Wrapper Boundary

This test proves that:
- advisory_enabled toggling does NOT alter authoritative termination results
- advisory output is strictly out-of-band
"""

from __future__ import annotations

from aletheia_forensis.advisory.post_run import run_library_with_advisory
from aletheia_forensis.termination.claims import Claim
from aletheia_forensis.termination.outcomes import ClaimOutcome
from aletheia_forensis.termination.scope import EvaluationScope
from aletheia_forensis.termination.determinism import DeterminismEnvelope


def _determinism():
    return DeterminismEnvelope(
        file_hash="fh",
        file_bytes_hash=None,
        extractor_binary_hash="bh",
        extractor_config_hash="ch",
        schema_version="1",
        policy_snapshot_id="p1",
        evidence_snapshot_id="e1",
        model_hash=None,
        advisory_retrieval_set_id=None,
    )


def _claim(*, cid: str, outcome: ClaimOutcome) -> Claim:
    return Claim(
        claim_id=cid,
        scope=EvaluationScope.EXHAUSTIVE,
        outcome=outcome,
        evidence_snapshot_id="e1",
        policy_snapshot_id="p1",
        determinism_envelope=_determinism(),
        dependencies=(),
    )


def _advisory_determinism_dict():
    """
    AdvisoryPacket determinism envelope is a JSON-ish dict (not the termination DeterminismEnvelope).
    This must match Subsystem 8 schema expectations.
    """
    return {
        "file_hash": "fh",
        "extractor_binary_hash": "bh",
        "extractor_config_hash": "ch",
        "schema_versions": {
            "advisory_packet": 1,
            "retrieval_set": 1,
        },
        "policy_snapshot_id": "p1",
        "evidence_snapshot_id": "e1",
        "model_hash": "MODEL_NONE",
        "advisory_retrieval_set_id": "NONE",
    }


def test_run_library_with_advisory_is_formally_inert():
    evaluated_claims = [
        _claim(cid="c1", outcome=ClaimOutcome.TRUE),
    ]

    # Advisory OFF
    out_off = run_library_with_advisory(
        evaluated_claims=evaluated_claims,
        all_claim_ids=["c1"],
        evidence_snapshot_id="e1",
        policy_snapshot_id="p1",
        stop_state="UNKNOWN",
        determinism_envelope=_advisory_determinism_dict(),
        advisory_enabled=False,
    )

    # Advisory ON
    out_on = run_library_with_advisory(
        evaluated_claims=evaluated_claims,
        all_claim_ids=["c1"],
        evidence_snapshot_id="e1",
        policy_snapshot_id="p1",
        stop_state="UNKNOWN",
        determinism_envelope=_advisory_determinism_dict(),
        advisory_enabled=True,
    )

    # Authoritative termination must be identical
    assert out_off.termination == out_on.termination

    # Advisory is out-of-band
    assert out_off.advisory_packet is None
    assert out_on.advisory_packet is not None
