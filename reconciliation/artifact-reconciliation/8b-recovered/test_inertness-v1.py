from aletheia_forensis.advisory.runner import maybe_run_advisory
from aletheia_forensis.advisory.config import AdvisoryConfig


def test_advisory_disabled_is_strict_noop():
    state = {"authoritative": "data"}

    result = maybe_run_advisory(
        config=AdvisoryConfig(enabled=False),
        authoritative_state=state,
    )

    assert result is None


def test_advisory_enabled_still_noop_for_now():
    state = {"authoritative": "data"}

    result = maybe_run_advisory(
        config=AdvisoryConfig(enabled=True),
        authoritative_state=state,
    )

    # Until advisory logic is explicitly added,
    # this must still be inert
    assert result is None
