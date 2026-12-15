from __future__ import annotations

"""
Archive Subsystem — Catalog Builder (IMPLEMENTATION ONLY)

Deterministically constructs:
- ArchiveEntry objects (resolved)
- UnresolvedItemEntry objects (unresolved / halted)
- NamingProposal objects (dry-run, descriptive)

LOCKED GOVERNANCE:
- No inference
- No I/O
- No mutation
- No side effects
- Stop-state algebra enforced
- Naming is descriptive only
- All persisted artifacts bind evidence_snapshot_id, policy_snapshot_id,
  and toolchain_manifest_id
"""

from dataclasses import dataclass
from typing import Any, Dict, Iterable, List, Mapping, Optional, Tuple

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

NAMING_PROPOSAL_SCHEMA_VERSION = "NamingProposalSchema:1"


@dataclass(frozen=True)
class NamingProposal:
    schema_version: str
    evidence_snapshot_id: str
    policy_snapshot_id: str
    toolchain_manifest_id: str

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
            "toolchain_manifest_id": self.toolchain_manifest_id,
            "source_path": self.source_path,
            "proposed_name": self.proposed_name,
            "naming_template_id": self.naming_template_id,
            "naming_profile_id": self.naming_profile_id,
            "naming_proposal_id": self.naming_proposal_id,
        }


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
    toolchain_manifest_id: str,
    resolved_items: Iterable[Dict[str, Any]],
    unresolved_items: Iterable[Dict[str, Any]],
    naming_template: Optional[NamingTemplate],
    naming_profile: Optional[NamingProfile],
    codec_map: Mapping[str, str],
) -> CatalogBuildResult:
    archive_entries: List[ArchiveEntry] = []
    unresolved_entries: List[UnresolvedItemEntry] = []
    naming_proposals: List[NamingProposal] = []

    # ── Resolved items → ArchiveEntry ────────────────────────────────────────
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

                if source_path:
                    payload = {
                        "schema_version": NAMING_PROPOSAL_SCHEMA_VERSION,
                        "evidence_snapshot_id": evidence_snapshot_id,
                        "policy_snapshot_id": policy_snapshot_id,
                        "toolchain_manifest_id": toolchain_manifest_id,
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
                            toolchain_manifest_id=toolchain_manifest_id,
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
                toolchain_manifest_id=toolchain_manifest_id,
                identity_object_id=identity_object_id,
                quality_object_id=quality_object_id,
                rendered_name=rendered_name,
                naming_template_id=naming_template_id,
                naming_profile_id=naming_profile_id,
                metadata={},
            )
        )

    # ── Unresolved items → UnresolvedItemEntry ───────────────────────────────
    for item in unresolved_items:
        unresolved_entries.append(
            UnresolvedItemEntry(
                schema_version=UNRESOLVED_ITEM_SCHEMA_VERSION,
                evidence_snapshot_id=evidence_snapshot_id,
                policy_snapshot_id=policy_snapshot_id,
                toolchain_manifest_id=toolchain_manifest_id,
                stop_state=item["stop_state"],
                reason_codes=tuple(item["reason_codes"]),
                related_object_ids=tuple(item.get("related_object_ids", ())),
            )
        )

    return CatalogBuildResult(
        archive_entries=tuple(archive_entries),
        unresolved_entries=tuple(unresolved_entries),
        naming_proposals=tuple(naming_proposals),
    )