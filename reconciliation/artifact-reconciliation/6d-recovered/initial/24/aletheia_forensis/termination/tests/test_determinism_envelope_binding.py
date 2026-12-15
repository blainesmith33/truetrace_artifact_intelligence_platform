"""
Subsystem 6 — Termination Layer
Executable Governance: Determinism Envelope Binding
"""

from aletheia_forensis.termination.determinism import DeterminismEnvelope


def _envelope(**overrides):
    base = dict(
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
    base.update(overrides)
    return DeterminismEnvelope(**base)


def test_identical_envelopes_do_not_require_new_artifact():
    """
    Identical determinism envelopes MUST compare equal.
    """
    a = _envelope()
    b = _envelope()

    assert a == b
    assert not a.requires_new_artifact(b)


def test_any_change_requires_new_artifact():
    """
    ANY change to ANY envelope field MUST require a new artifact.
    """
    base = _envelope()

    variants = [
        _envelope(file_hash="fh2"),
        _envelope(file_bytes_hash="fbh"),
        _envelope(extractor_binary_hash="bh2"),
        _envelope(extractor_config_hash="ch2"),
        _envelope(schema_version="2"),
        _envelope(policy_snapshot_id="p2"),
        _envelope(evidence_snapshot_id="e2"),
        _envelope(model_hash="mh"),
        _envelope(advisory_retrieval_set_id="ars"),
    ]

    for v in variants:
        assert base.requires_new_artifact(v)