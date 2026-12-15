from __future__ import annotations
from typing import Optional, Dict, Any, List

from aletheia_forensis.advisory.config import AdvisoryConfig
from aletheia_forensis.advisory.build import build_advisory_packet
from aletheia_forensis.advisory.load import load_advisory_packet_schema_v1
from aletheia_forensis.advisory.explain import (
    explain_identity,
    explain_quality,
    suggest_next_probes,
)


def maybe_run_advisory(
    *,
    config: AdvisoryConfig,
    authoritative_state: Dict[str, Any],
) -> Optional[Dict[str, Any]]:
    """
    Conditionally generate an AdvisoryPacket.

    authoritative_state MUST already be FINAL.
    """
    if not config.enabled:
        return None

    sections: List[Any] = []

    if "identity_object" in authoritative_state:
        sections.append(
            explain_identity(authoritative_state["identity_object"])
        )

    if "quality_object" in authoritative_state:
        sections.append(
            explain_quality(authoritative_state["quality_object"])
        )

    if not sections:
        sections.append(
            suggest_next_probes(
                "No authoritative results were available for explanation."
            )
        )

    schema = load_advisory_packet_schema_v1()

    return build_advisory_packet(
        evidence_snapshot_id=authoritative_state["evidence_snapshot_id"],
        policy_snapshot_id=authoritative_state["policy_snapshot_id"],
        stop_state=authoritative_state["stop_state"],
        determinism_envelope=authoritative_state["determinism_envelope"],
        retrieval_set_ids=[],
        advisory_sections=sections,
        advisory_packet_schema=schema,
    )
