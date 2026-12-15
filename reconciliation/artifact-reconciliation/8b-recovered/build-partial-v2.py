# (file header unchanged)

from aletheia_forensis.advisory.language_guard import enforce_language_safety

# ... (rest unchanged until build_advisory_packet)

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

    if not advisory_sections:
        raise F10_InternalInvariantBroken("advisory_sections must be non-empty")

    # Language safety enforcement (content-level)
    enforce_language_safety(
        block.text
        for section in advisory_sections
        for block in section.content
    )

    # (rest of function unchanged)
