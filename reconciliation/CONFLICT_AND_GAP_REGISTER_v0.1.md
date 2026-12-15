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


| CON-013 | Subsystem 6b runtime schema enforcement | Archive JSON schemas were added, but the final object/output revisions removed validator calls because the global validator does not register archive schema keys; no archive-local validator exists in the final user-supplied tree | Reconcile the frozen schema contract with a valid runtime validation mechanism; any behavior change requires an explicit 6a governance amendment | Unresolved |
| CON-014 | Subsystem 6b object contract completeness | ArchiveEntry implementation omits canonical file references/roles, quality summary and full traceability; UnresolvedItemEntry omits file_id/current path/original name/categorized blockers | Compare 6a contracts and determine whether a formally approved schema amendment or missing implementation slice is required | Unresolved |
| CON-015 | Subsystem 6b NamingProposal safety contract | Proposal object uses source_path/proposed_name and does not include file_id, current/proposed path, operation type, justification refs or Safety approval binding; no proposal schema or Safety evaluator integration is demonstrated | Reconcile with Subsystem 5 plan/approval contracts before any execution integration; do not treat proposal creation as authorization | Unresolved |
| CON-016 | Subsystem 6b canonical output invariants | Builder appends one ArchiveEntry per input resolved item; presentation sorts but does not reject duplicate identities or prove one selected canonical file/version per identity; unresolved schema permits RESOLVED | Define/verify canonical uniqueness and unresolved-state constraints under 6a governance; preserve test gaps | Unresolved |
| CON-017 | Subsystem 6b naming conformance | Final renderer does not demonstrate NFC normalization, complete ASCII-control replacement, UNKNOWN/INDISTINGUISHABLE emptiness, strict field-specific formatting or final-output sanitization | Compare final implementation against every locked 6a naming rule; any semantic changes require explicit amendment | Unresolved |
| CON-018 | Subsystem 6b test coverage | 19 archive-local tests passed, but no full repository regression, run_library integration, schema-negative suite, safety approval integration or complete determinism-envelope tests are shown | Keep 19/19 local pass as bounded evidence; require further validation before broader completion claims | Unresolved |
| CON-019 | Subsystem 6b handoff/freeze status | Historical 6b handoff declares 6b frozen and 6c consumer-only, while artifact reconciliation identifies material gaps against 6a contracts | Review 6c source before accepting the consumer-only scope as final; no silent changes to frozen 6a contracts | Unresolved |


| CON-020 | Subsystem 6c specification / Project Charter handoff | Final copy/paste 6c spec omits the verbatim Core v1.0 Project Charter; earlier handoff used an abbreviated charter | Require the separate verbatim Charter as a mandatory 6d input; do not use the condensed spec alone as the complete handoff | Unresolved |
| CON-021 | Subsystem 6c advisory handling | Step 5 says contradictory advisory output must be labeled incorrect or omitted; Step 10 forbids advisory support/new facts in explanations; Hostile Vector 4 permits advisory content in explanations | Establish one explicit allowed behavior and terminology before implementation; avoid claiming advisory data is false without authoritative proof | Unresolved |
| CON-022 | Subsystem 6c metadata tie ceiling | Charter permits metadata to clarify ties; Step 3 forbids metadata from breaking a quality tie and restricts its role to edition identity after equality | Define “tie”, “equality”, and “edition identity”; determine whether this is a clarification or a restrictive governance amendment | Unresolved |
| CON-023 | Subsystem 6c claim/run vocabulary | Claim outcomes TRUE/FALSE/UNKNOWN/HALT_* differ from run terminal conditions COMPLETE_*/HALTED_*/OUT_OF_SCOPE and existing subsystem stop-states | Produce an explicit mapping and schemas before implementation | Unresolved |
| CON-024 | Subsystem 6c canonical terminology | Step 24 requires a closed vocabulary but no versioned term registry exists in the reviewed source | Recover or create the canonical vocabulary registry under explicit governance | Unresolved |
| CON-025 | Subsystem 6c tests as governance | Step 25 elevates tests to law, but no complete rule-to-test matrix or coverage inventory exists; prior 6b local pass covered only 19 archive tests | Map every rule to schema, validator, test and CI gate; do not infer full correctness from partial passing tests | Unresolved |
| CON-026 | Subsystem 6c amendments | Step 7 says ambiguity should be resolved by narrowing behavior; Step 26 permits RESTRICTIVE and EXPANSIVE amendments | State the boundary between interpretation of undefined behavior and explicit amendment | Unresolved |
| CON-027 | Subsystem 6c stop-state/accounting boundary | Step 18 prohibits post-halt reasoning; Step 20 requires non-production records; paradox audit permits accounting after halt but no formal record boundary/schema is supplied | Encode accounting-only terminal records separately from inference/claim evaluation | Unresolved |
| CON-028 | Subsystem 6c implementation readiness | 30 hardening steps and adversarial vectors remain conceptual; no claim/admissibility/scope/dependency/absence/report/archive/reversibility/determinism/amendment/terminal schemas or tests were created | Treat 6c as design discussion, not a complete executable specification; map and resolve every required contract before claiming 6d implementation readiness | Unresolved |
| CON-029 | Subsystem 6c adversarial audit claims | Finite illustrative vectors were used to claim no remaining ambiguity or contradictions; no formal proof, model check or executable hostile tests were run | Preserve the vectors as test candidates, not as proof of formal closure | Unresolved |
