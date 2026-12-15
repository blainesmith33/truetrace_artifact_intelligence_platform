from __future__ import annotations

"""
Archive Subsystem — Catalog Builder (IMPLEMENTATION ONLY)

Deterministically constructs:
- ArchiveEntry objects (resolved)
- UnresolvedItemEntry objects (unresolved / halted)

LOCKED GOVERNANCE:
- No inference
- No I/O
- No mutation
- No side effects
- Stop-state algebra enforced
- Naming is descriptive only
- Naming proposals are dry-run only
"""

from dataclasses import dataclass
from typing import Any, Dict, Iterable, List, Mapping, Optional, Tuple

from aletheia_forensis.core.constants import STOP_STATES
from aletheia_forensis.archive.object import (
    ArchiveEntry,
    UnresolvedItemEntry,
    ARCHIVE_ENTRY_SCHEMA_VERSION,
    UNRESOLVED_ITEM_SCHEMA_VERSION,
)
from aletheia_forensis.archive.naming import (
    render_name,
    RenderSuccess,
)
from aletheia_forensis.archive.naming_templates import (
    NamingTemplate,
    NamingProfile,
)
from aletheia_forensis.archive.ids import naming_proposal_id


# ─────────────────────────────────────────────────────────────────────────────
# NamingProposal (dry-run only, descriptive)
# ─────────────────────────────────────────────────────────────────────────────

@dataclass(frozen=True)
class NamingProposal:
    """
    Descriptive-only rename proposal.

    NEVER authoritative.
    NEVER executed automatically.
    Routed through Subsystem 5 for approval.
    """
    schema_version: str
    evidence_snapshot_id: str
    policy_snapshot_id: str

    source_path: str
    proposed_name: str

    naming_template_id: str
    naming_profile_id: Optional[str]

    naming_proposal_id: str

    def to_dict(self) -> Dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "evidence_snapshot_id": self.evidence_snapshot_id,
            "policy_snapshot_id": self.policy_snapshot_id,
            "source_path": self.source_path,
            "proposed_name": self.proposed_name,
            "naming_template_id": self.naming_template_id,
            "naming_profile_id": self.naming_profile_id,
            "naming_proposal_id": self.naming_proposal_id,
        }


NAMING_PROPOSAL_SCHEMA_VERSION = "NamingProposalSchema:1"


# ─────────────────────────────────────────────────────────────────────────────
# Catalog Build Result
# ─────────────────────────────────────────────────────────────────────────────

@dataclass(frozen=True)
class CatalogBuildResult:
    archive_entries: Tuple[ArchiveEntry, ...]
    unresolved_entries: Tuple[UnresolvedItemEntry, ...]
    naming_proposals: Tuple[NamingProposal, ...]


# ─────────────────────────────────────────────────────────────────────────────
# Builder
# ─────────────────────────────────────────────────────────────────────────────

def build_catalog(
    *,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    resolved_items: Iterable[Dict[str, Any]],
    unresolved_items: Iterable[Dict[str, Any]],
    naming_template: Optional[NamingTemplate],
    naming_profile: Optional[NamingProfile],
    codec_map: Mapping[str, str],
) -> CatalogBuildResult:
    """
    Deterministically build the catalog.

    Inputs:
    - resolved_items: iterable of authoritative resolved records
      Required keys per item:
        - identity_object_id
        - quality_object_id (optional)
        - fields (for naming, authoritative)
        - source_path (optional; for naming proposals)

    - unresolved_items: iterable of unresolved/halted records
      Required keys per item:
        - stop_state
        - reason_codes
        - related_object_ids (optional)

    Naming:
    - If naming_template is provided, naming is attempted.
    - Naming failures do NOT block ArchiveEntry creation;
      they simply omit rendered_name and naming IDs.
    """
    archive_entries: List[ArchiveEntry] = []
    unresolved_entries: List[UnresolvedItemEntry] = []
    naming_proposals: List[NamingProposal] = []

    # ─────────────────────────────────────────────────────────────────────────
    # Resolved items → ArchiveEntry
    # ─────────────────────────────────────────────────────────────────────────

    for item in resolved_items:
        identity_object_id = item["identity_object_id"]
        quality_object_id = item.get("quality_object_id")
        fields = item.get("fields", {})
        source_path = item.get("source_path")

        rendered_name: Optional[str] = None
        naming_template_id: Optional[str] = None
        naming_profile_id: Optional[str] = None

        if naming_template is not None:
            result = render_name(
                naming_template_id=naming_template.template_id,
                naming_profile_id=naming_profile.profile_id if naming_profile else None,
                template=naming_template.root,
                fields=fields,
                codec_map=codec_map,
            )
            if isinstance(result, RenderSuccess):
                rendered_name = result.rendered_name
                naming_template_id = result.naming_template_id
                naming_profile_id = result.naming_profile_id

                # If a source path exists, generate a dry-run naming proposal
                if source_path:
                    payload = {
                        "schema_version": NAMING_PROPOSAL_SCHEMA_VERSION,
                        "evidence_snapshot_id": evidence_snapshot_id,
                        "policy_snapshot_id": policy_snapshot_id,
                        "source_path": source_path,
                        "proposed_name": rendered_name,
                        "naming_template_id": naming_template_id,
                        "naming_profile_id": naming_profile_id,
                    }
                    naming_proposals.append(
                        NamingProposal(
                            schema_version=NAMING_PROPOSAL_SCHEMA_VERSION,
                            evidence_snapshot_id=evidence_snapshot_id,
                            policy_snapshot_id=policy_snapshot_id,
                            source_path=source_path,
                            proposed_name=rendered_name,
                            naming_template_id=naming_template_id,
                            naming_profile_id=naming_profile_id,
                            naming_proposal_id=naming_proposal_id(payload),
                        )
                    )

        archive_entries.append(
            ArchiveEntry(
                schema_version=ARCHIVE_ENTRY_SCHEMA_VERSION,
                evidence_snapshot_id=evidence_snapshot_id,
                policy_snapshot_id=policy_snapshot_id,
                identity_object_id=identity_object_id,
                quality_object_id=quality_object_id,
                rendered_name=rendered_name,
                naming_template_id=naming_template_id,
                naming_profile_id=naming_profile_id,
                metadata={},
            )
        )

    # ─────────────────────────────────────────────────────────────────────────
    # Unresolved items → UnresolvedItemEntry
    # ─────────────────────────────────────────────────────────────────────────

    for item in unresolved_items:
        stop_state = item["stop_state"]
        if stop_state not in STOP_STATES:
            raise ValueError(f"Invalid stop_state: {stop_state}")

        unresolved_entries.append(
            UnresolvedItemEntry(
                schema_version=UNRESOLVED_ITEM_SCHEMA_VERSION,
                evidence_snapshot_id=evidence_snapshot_id,
                policy_snapshot_id=policy_snapshot_id,
                stop_state=stop_state,
                reason_codes=tuple(item["reason_codes"]),
                related_object_ids=tuple(item.get("related_object_ids", ())),
            )
        )

    return CatalogBuildResult(
        archive_entries=tuple(archive_entries),
        unresolved_entries=tuple(unresolved_entries),
        naming_proposals=tuple(naming_proposals),
    )