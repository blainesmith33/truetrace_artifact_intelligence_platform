# TrueTrace Conflict & Gap Register — v0.1

Prepared 2026-12-14. Working reconciliation record; not final adjudication.

| ID | Topic | Historical evolution/conflict | Required resolution | Status |
|---|---|---|---|---|
| CON-001 | Project identity | DMIPI, accepted DAMVP, AAIP proposal, TrueTrace/TTAIP | Preserve chronology and explicit user acceptance/rejection | Current identity TrueTrace; history preserved |
| CON-002 | Subsystem 9 execution | Index d says termination-only/no executor at that checkpoint; later 9-series describes executor, quarantine and apply reports | Version runner/executor payloads; identify latest code/test evidence | Unresolved chronological chain |
| CON-003 | Subsystem 5 approval | PlanSchema and approval/evaluator revisions | Compare schemas, validators, evaluator, tests and execution-time validity | Unresolved |
| CON-004 | Subsystem 3 EC | EC penalties, PolicySnapshot, evidence gaps and QualityObject changes | Reconcile formulas, config, schema and runtime | Unresolved |
| CON-005 | Subsystem 6 archive/termination | Archive output expands into claim/dependency/admissibility/stop-state contracts; 6a's earlier entry schemas predate later global stop-state and evidence-snapshot addenda | Map final specification to implementation versions; reconcile state and evidence fields before implementation | Unresolved |
| CON-006 | Subsystem 7a naming | Naming subordinate to evidence/identity; schema/runtime integration evolves; 6a adds a separate 12-part naming lock and reuses 6b as implementation destination | Verify renderer, authority, compatibility, concrete profiles, archive integration and correct implementation destination | Unresolved |
| CON-007 | Subsystem 8 advisory | Extensive contracts/tests versus unverified live model integration | Separate packet/retrieval machinery from local model runtime | Unresolved |
| CON-008 | Subsystem 10 UX | Read-only design and FastAPI handoff; technology not selected | Locate implementation or classify design-only | No implementation in canonical repo |
| CON-009 | Subsystem 11 editing | Design frozen; implementation/distribution authority unverified | Preserve lock and distinguish from implementation | Design-only in reviewed evidence |
| GAP-001 | Canonical source | No application source or tests in current repo | Locate original working repo/backup | Blocking |
| GAP-002 | Raw JSON | 48 matching raw exports not exhaustively parsed | Parse and compare all message/payload records | Outstanding |
| GAP-003 | Artifact ledger | Conversation recovery dirs do not constitute complete standalone inventory | Extract/hash every artifact occurrence | In progress |
| GAP-004 | Evidence stores | Historical reports and EvidenceObjects referenced but absent from canonical tree | Recover from working tree/backups and verify IDs/hashes | Blocking |
| GAP-005 | Test baseline | Historical outputs but no current suite/runtime | Recover tests/environment and reproduce | Blocking |

## Resolution rules
- Chronology is not contradiction by itself; preserve each state and determine supersession.
- Explicit user locks outrank assistant recommendations; later explicit user changes supersede earlier locks.
- A source payload plus test output is stronger than a narrative completion claim, but still requires provenance and environment context.
- Current implementation status requires current source and reproducible verification.
- Never infer missing code from a path mentioned in a conversation.
- Never overwrite historical versions; record supersession explicitly.


| CON-010 | Subsystem 6a schema/governance evolution | ArchiveEntry/UnresolvedItemEntry prose schemas predate later mandatory stop-state and EvidenceSnapshot/evidence_id/probe_id rules; the transcript does not show one consolidated final schema | Reconcile all fields against the final shared governance contracts before implementation; preserve historical schema versions | Unresolved |
| CON-011 | Subsystem 6a / 6b workstream identity | 6a first freezes Archive & Catalog Generator and directs archive implementation to 6b; later the same conversation hardens Naming & Presentation Policy and also calls its implementation destination 6b; archive archive contains 6b titled Archive & Catalog Generator and 7a titled Naming Conventions & Presentation | Compare 6b, 6c, 6d and 7a source histories; establish intended naming implementation destination from explicit chronology and user decisions | Unresolved |
| CON-012 | Naming policy integration | Naming policy requires naming_profile_id and naming_template_id in Subsystem 4 plans and Subsystem 5 approval scope-lock; no verification of those exact fields in 4/5 source contracts is recorded here | Cross-check the 4-series and 5-series recovered contracts; record whether already incorporated or requiring an explicit amendment | Unresolved |
