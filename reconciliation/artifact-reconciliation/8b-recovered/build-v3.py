"""
Subsystem 8 — Advisory Intelligence Layer
Authoritative builder for AdvisoryPacket v1.

This is the ONLY supported construction path.
It enforces:
- schema_version and advisory banner constants
- determinism envelope integrity
- stop-state constraints
- deterministic advisory_packet_id computation
- full validation (schema → binding → envelope → invariants → leakage → conflicts)
- language safety (anti-authority tone guard)
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Dict, Any, List, Optional

from aletheia_forensis.advisory.ids import compute_advisory_packet_id
from aletheia_forensis.advisory.language_guard import enforce_language_safety
from aletheia_forensis.advisory.validate import (
    validate_advisory_packet,
    F10_InternalInvariantBroken,
)

NON_AUTH_BANNER = "NON-AUTHORITATIVE – FOR HUMAN REVIEW ONLY"


@dataclass(frozen=True)
class AdvisorySectionBlock:
    kind: str
    text: str
    citations: Optional[List[str]] = None

    def to_dict(self) -> Dict[str, Any]:
        d: Dict[str, Any] = {"kind": self.kind, "text": self.text}
        if self.citations is not None:
            d["citations"] = list(self.citations)
        return d


@dataclass(frozen=True)
class AdvisorySection:
    section_id: str
    title: str
    local_stop_state: str
    content: List[AdvisorySectionBlock]

    def to_dict(self) -> Dict[str, Any]:
        return {
            "section_id": self.section_id,
            "title": self.title,
            "local_stop_state": self.local_stop_state,
            "content": [b.to_dict() for b in self.content],
        }


def build_advisory_packet(
    *,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    stop_state: str,
    determinism_envelope: Dict[str, Any],
    retrieval_set_ids: List[str],
    advisory_sections: List[AdvisorySection],
    advisory_packet_schema: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Build a validated AdvisoryPacket dict.

    IMPORTANT:
    - created_timestamp is included for audit display, but excluded from ID hashing.
    - advisory_packet_id is computed deterministically and must match.
    """

    if not advisory_sections:
        raise F10_InternalInvariantBroken("advisory_sections must be non-empty")

    # Content-level authority leakage guard
    enforce_language_safety(
        block.text
        for section in advisory_sections
        for block in section.content
    )

    packet: Dict[str, Any] = {
        "advisory_packet_id": "PENDING",
        "schema_version": 1,
        "created_timestamp": datetime.now(timezone.utc).isoformat(),
        "advisory_banner": NON_AUTH_BANNER,
        "stop_state": stop_state,
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "determinism_envelope": determinism_envelope,
        "retrieval_set_ids": list(retrieval_set_ids),
        "advisory_sections": [s.to_dict() for s in advisory_sections],
    }

    # Compute and inject deterministic ID
    packet_id = compute_advisory_packet_id(packet)
    packet["advisory_packet_id"] = packet_id

    # Validate with bound snapshot expectations
    validate_advisory_packet(
        packet,
        schema=advisory_packet_schema,
        expected_evidence_snapshot_id=evidence_snapshot_id,
        expected_policy_snapshot_id=policy_snapshot_id,
    )

    # Self-check: recompute ID after validation to ensure stability
    packet_id_2 = compute_advisory_packet_id(packet)
    if packet_id_2 != packet_id:
        raise F10_InternalInvariantBroken(
            "AdvisoryPacket ID instability detected after validation"
        )

    return packet
