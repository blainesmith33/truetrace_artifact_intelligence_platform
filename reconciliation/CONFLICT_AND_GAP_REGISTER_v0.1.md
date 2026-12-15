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
| GAP-001 | Canonical source | No consolidated runnable application source or tests | Reconstruct from exports; original repository does not exist per user | Open; reconstruction can proceed |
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


| CON-030 | Subsystem 6d Claim schema/validator | ClaimSchema_1 requires schema_version, but the corrected validate.py allowlist omits it; Claim dataclass also has no schema_version or schema serialization | Reconcile schema and structural contracts; add tests for schema_version and actual schema validation without changing frozen semantics | Unresolved |
| CON-031 | Subsystem 6d schema enforcement | validate_against_schema is not called by validate_claim_structural_invariants; no runtime schema registry/loader or nested validation is demonstrated | Wire all versioned schemas into the single validation gate and test $ref resolution, unknown fields and version rejection | Unresolved |
| CON-032 | Subsystem 6d determinism artifact bindings | ClaimAbsence, EvidenceAdmissibility, StopState, DependencyResolution and TerminalOutput schemas omit complete determinism/snapshot bindings required for every artifact | Define complete artifact contracts under the frozen specification and validate all bindings | Unresolved |
| CON-033 | Subsystem 6d claim contract completeness | Claim/ClaimSchema omit claim_type and evidence_ids described in hardening Step 8 | Reconcile the full 6c hardening text with the condensed 6c spec and implement the approved claim structure | Unresolved |
| CON-034 | Subsystem 6d dependency/absence accounting | Orchestrator calls resolve_dependencies with an empty dependency tuple for every missing claim; the function returns TRUE, so missing claims receive no absence record | Implement explicit expected-claim accounting and dependency evaluation; add missing-claim tests | Unresolved |
| CON-035 | Subsystem 6d post-halt enforcement | Corrected orchestrator removed the unconditional halt guard but no upstream runner/evaluation loop calls it; already-evaluated downstream claims can pass through after a HALT | Enforce halt checks at the actual evaluation boundary and test sequence/order behavior | Unresolved |
| CON-036 | Subsystem 6d scope-sensitive halt propagation | propagate_stop_state marks every pending claim HALT_PROPAGATED without scope data, despite 6c Step 18 allowing explicitly disjoint scopes to continue | Implement scope-aware propagation and tests for disjoint vs dependent scopes | Unresolved |
| CON-037 | Subsystem 6d terminal completeness | assemble_terminal_output ignores all_claim_ids and has no absence-record input; it cannot establish expected/present/absent claim accounting | Make terminal assembly enforce the full Step 20/29 output contract and test missing claims | Unresolved |
| CON-038 | Subsystem 6d runtime choke point | run_library accepts already evaluated claims but does not invoke existing subsystem runners; no runner APIs or CI/static guard prevent bypass | Integrate real runners and test every supported entry point; do not claim non-bypassability from the wrapper alone | Unresolved |
| CON-039 | Subsystem 6d runtime tests | Four runtime tests do not test actual runner bypass, post-halt claims, missing claims, independent scopes, schema validation, or runner integration | Expand integration tests to cover actual runtime paths and all required contracts | Unresolved |
| CON-040 | Subsystem 6d immutable output | TerminationResult is frozen but contains mutable dictionaries; output lacks full run/determinism/claim accounting fields | Enforce deep immutability and full output contract | Unresolved |
| CON-041 | Subsystem 6d final tree | The 51-directory/322-file tree predates orchestrator.py and test_runtime_enforcement.py; no post-runtime tree was provided | Obtain a final user-supplied tree after all runtime additions before updating the authoritative tree record | Unresolved |


| CON-042 | Subsystem 7a vs 6a naming policy | 7a leaves naming.py unchanged; NFC, complete control-character sanitization, UNKNOWN/INDISTINGUISHABLE emptiness and field-specific formatting from 6a are not demonstrated | Reconcile exact 6a hardening requirements with the frozen 7a renderer; any semantic change requires an explicit governance amendment/new version | Unresolved |
| CON-043 | Subsystem 7a profile vocabulary | 6a names default profiles minimal/quality_focused/archival; 7a implements identity_only/identity_evidence/identity_pq | Establish authoritative profile IDs and compatibility/version policy | Unresolved |
| CON-044 | Subsystem 7a runtime schema validation | naming_schemas.py is present but not imported by the archive modules shown in the rg inventory; no schema validator call or schema-negative tests were added | Verify or implement runtime schema validation in the next authorized phase; do not equate schema files with enforcement | Unresolved |
| CON-045 | Subsystem 7a schema version compatibility | Required toolchain_manifest_id was added to schemas retaining existing v1 IDs; no migration/version bump was recorded | Determine whether any old v1 artifacts exist; define compatible migration or new schema version | Unresolved |
| CON-046 | Subsystem 7a unresolved state semantics | UnresolvedItemEntry still accepts RESOLVED because the global seven-state set is used unchanged | Reconcile unresolved-list-specific state validity without silently changing the global state algebra | Unresolved |
| CON-047 | Subsystem 7a explicit archive stop-state | ArchiveEntry remains without an explicit stop_state despite 6a's catalog artifact attribution requirement | Confirm whether ArchiveList membership is an approved implicit RESOLVED state or add explicit field through governance | Unresolved |
| CON-048 | Subsystem 7a NamingProposal contract | Proposal has manifest binding but no schema, file_id/current/proposed path, operation type, justification refs or Subsystem 5 approval binding | Carry to approved Safety/runtime integration; proposal creation is not authorization | Unresolved |
| CON-049 | Subsystem 7a toolchain manifest reference | Constructors check non-empty/matching manifest ID strings but do not resolve or validate the referenced ToolchainManifest | Verify the manifest exists and its contents match the run at the persistence boundary | Unresolved |
| CON-050 | Subsystem 7a metadata immutability | Frozen dataclasses contain mutable metadata dictionaries; arbitrary metadata remains allowed | Enforce deep immutability and descriptive-only handling at consumer boundaries | Unresolved |
| CON-051 | Subsystem 7a build determinism | build_catalog() preserves input iteration order for build tuples and NamingProposals; only final presentation rows are sorted | Decide which intermediate artifacts are persisted/observable and enforce canonical ordering where required | Unresolved |
| CON-052 | Subsystem 7a template/profile consistency | build_catalog() renders the supplied template independently of the supplied profile and does not validate they correspond | Add a hard-fail for mismatched profile/template pairing under the existing profile contract | Unresolved |
| CON-053 | Subsystem 7a naming diagnostics | Failed render is reduced to rendered_name=None; structured RenderFailure diagnostics are discarded | Preserve structured failure reason in a schema-governed descriptive field if required by the locked diagnostics contract | Unresolved |
| CON-054 | Subsystem 7a codec map determinism | codec_map is a direct render input but no explicit version/hash binding is demonstrated | Bind codec-map identity to policy/toolchain/determinism envelope and test change sensitivity | Unresolved |


| CON-055 | Subsystem 8a AdvisoryPacket v1.0 evolution | Initial packet contract requires subsystem_version/dependency_snapshot; later Step 2 and final handoff replace these with schema_version/stop_state/evidence/policy/determinism fields without explicit v1.0 supersession | Establish one authoritative v1.0 schema and record compatibility/migration | Unresolved |
| CON-056 | Subsystem 8a output taxonomy | AdvisoryPacket is declared the only output, while RetrievalSet, conflict notices and failure records are also required; internal/cache/audit vs user-facing output boundary is undefined | Define artifact classes and their separate schemas/persistence channels | Unresolved |
| CON-057 | Subsystem 8a approval field conflict | Initial Output Contract requires approval_state; Step 2 forbids approval fields and final handoff omits it | Resolve by explicit contract amendment and define approval as external review metadata or remove it | Unresolved |
| CON-058 | Subsystem 8a citation taxonomy | Raw-log patch says cite only evidence snapshot/policy/evidence IDs, but also permits quality/identity/duplicate object IDs in supporting_references | Separate evidence citations from authoritative-object references and define allowed reference kinds | Unresolved |
| CON-059 | Subsystem 8a packet/local stop-state severity | Packet stop_state must be at least the most severe local state, but the global seven-state algebra has no defined severity order | Define and version the state aggregation order | Unresolved |
| CON-060 | Subsystem 8a conflict/failure output | F6 requires conflict_notice only; general failure contract requires no partial output and one failure record; earlier patch puts conflict_notice in AdvisoryPacket | Define whether conflict notice is a minimal packet, a failure record or a separate audit artifact | Unresolved |
| CON-061 | Subsystem 8a probe suggestions | Probe suggestions are permitted, but structural invariants ban executable intent and no probe_suggestion section/schema is defined | Define a non-executable probe reference format and allowed probe classes | Unresolved |
| CON-062 | Subsystem 8a WINNER terminology | Advisory may explain a recorded WINNER but structural invariants forbid winner/best/final/correct language | Define exact quoting/attribution exceptions for upstream labels | Unresolved |
| CON-063 | Subsystem 8a natural-language validation | Free-form claim_text/uncertainty_notes remain while validators are expected to detect imperatives, implicit authority, causality and recommendations; no deterministic language-validation contract exists | Define enforceable semantic constraints, evaluation method and limitations | Unresolved |
| CON-064 | Subsystem 8a RetrievalSet reproducibility | RetrievalSet records excerpt hashes/lengths but no exact excerpt payload or immutable content-addressed storage pointer | Define cache payload retention and replay contract | Unresolved |
| CON-065 | Subsystem 8a external-source security | Threat model names external source poisoning but no source trust registry, prompt-injection isolation or content sanitization contract exists | Add threat-specific retrieval security rules and tests | Unresolved |
| CON-066 | Subsystem 8a failure record schema | F1–F10 require canonical failure records but no FailureRecord schema, ID, binding or persistence contract is defined | Define the audit failure artifact before implementation | Unresolved |
| CON-067 | Subsystem 8a inertness proof | A/B harness, drop switch and CI proof hooks are specified but no implementation or proof exists; “provably inert” is a design requirement, not a verified result | Implement and run the proof hooks in 8b; report tested coverage rather than absolute proof | Unresolved |
| CON-068 | Subsystem 8a interface side effects | Interfaces are called read-only/no-side-effect while RetrievalSet caching and append-only advisory memory require writes | Clarify that authoritative interfaces are read-only while advisory-local cache/memory writes are permitted | Unresolved |
| CON-069 | Subsystem 8a LoRA governance | Training data limited to approved sources but dataset manifests, approval bindings, retention/deletion, evaluation and rollback are undefined | Define LoRA data and model lifecycle before enabling training | Unresolved |
| CON-070 | Subsystem 8a threat-model closure | T1–T10 declared closed/exhaustive without an external completeness method | Treat T1–T10 as scoped known threats, not proof that all threats are covered | Unresolved |
| CON-071 | Subsystem 8a handoff completeness | 8b handoff labels a short summary as Project Charter “verbatim” and omits full Charter plus full hardening artifacts | Require verbatim Charter and full 8a design artifacts as 8b source inputs | Unresolved |

## Subsystem 5 consolidated findings

| ID | Topic | Finding | Required resolution | Status |
|---|---|---|---|---|
| CON-072 | Plan contract | 5b action/hash contract differs from 5c IDs-only schema | Version and migration mapping | Open |
| CON-073 | Artifact identity | 5c hashes timestamp; 5d hashes before timestamp | Reproduce corrected builder and verification semantics | Historical correction preserved |
| CON-074 | Scope lock | Plan IDs and non-actions sorted; action arrays retain order | Define order semantics and replay tests | Open |
| CON-075 | Dry-run semantics | Final evaluator emits NOOP_PLACEHOLDER, not actual simulation | Resolve upstream plans and evaluate actual actions | Open |
| CON-076 | Authorization | No approval request or authenticated approval in final evaluator | Verify later approval and execution integration | Open |
| CON-077 | Snapshot binding | Identifier equality does not verify snapshot content | Resolve and verify immutable snapshot content | Open |
| CON-078 | Core lock | Historical passing tests and lock do not establish full conformance | Reconstruct and reproduce test suite | Open |

## Subsystem 8 consolidated recovery — 2026-12-15

All four active-branch conversations have targeted artifact recovery: 8a: 9, 8b: 50, 8c: 39, 8d: 7; 105 files including indexes and duplicate report text, not unique executable artifacts. 8a is design-only; 8b supplies schemas, builders, validators, explanation adapters, optional post-termination wrapper and CLI; 8c adds retrieval excerpt hash verification, explicit ID mapping, byte/file checks, schema pins and loader isolation; 8d adds static advisory-side import allowlist and relative escape checks. Historical advisory tests progress from 14 to 54 passing; full-suite completion is reported, not independently reproduced. The 57-directory/382-file historical tree count is repeated after additions and is not a verified fresh inventory.

The advisory implementation is historically non-authoritative and disabled by default, but static import tests and limited wrapper fixtures do not prove universal inertness. Remaining gaps include standalone packet ID/language checks, caller-supplied snapshot binding, exception isolation, JSON duplicate keys/nonstandard constants, file read races and size limits, runtime schema pin checks, root-level/dynamic/transitive import bypasses, and missing live model/retrieval/cache/LoRA integration. 8d handoff explicitly defers the AI Doctor, local AI correction-plan producer and unified operational loop to Subsystem 9. Historical locks are preserved, not newly ratified.

Targeted artifact-level coverage is 25/48 conversations (52.08%); next 9a. Raw JSON equivalence, canonical source reconstruction and runtime verification remain pending.

See [consolidated reconciliation](artifact-reconciliation/SUBSYSTEM-8-CONSOLIDATED.md).

| ID | Topic | Finding | Required resolution | Status |
|---|---|---|---|---|
| CON-079 | Packet validation | Standalone validator omits ID recomputation and language guard | Unify acceptance paths | Open |
| CON-080 | Retrieval integrity | 8c adds excerpt hash and optional ID checks; CLI enforces mapping | Verify all acceptance paths and source provenance | Historical correction preserved |
| CON-081 | CLI input safety | JSON duplicate keys/constants, stat/open race, unbounded read and error handling gaps | Harden parser, file descriptor checks and error contract | Open |
| CON-082 | Schema governance | Historical pins tested, not checked by runtime loader | Reproduce pins and enforce intended runtime policy | Open |
| CON-083 | Import isolation | Root-level from-import, dynamic/transitive imports and vacuous scans | Add negative fixtures and enforce dependency boundary | Open |
| CON-084 | Runtime inertness | Limited fixture and caller-supplied bindings; advisory exceptions can block return | Verify bindings and failure isolation across pipeline | Open |
| CON-085 | AI integration | No live model, retrieval cache or LoRA demonstrated | Reconcile later operational implementation | Open |
| CON-086 | Historical lock and inventory | Repeated tree count and passing tests do not prove full conformance | Reconstruct and replay | Open |


## Subsystem 9 consolidated recovery — 2026-12-15

All 16 conversations (9a–9p) have targeted artifact recovery. Verified Git tree inventory: 483 files, including 467 recovery-directory files and 16 standalone reports. Counts include revisions, fragments, command evidence and indexes, not unique executable modules.

Historical development progresses from diagnostic contracts and runtime/episodic candidates through quality scoring, persistence, correction planning, Safety bundles, CLI, occurrence indexing and quarantine. A test-media quarantine move was historically demonstrated (9n), but valid authorization and final routing conformance were not established. Full-library diagnosis (9o–9p) reported 7.8 TB, 5,870 files, 1,116 findings (523 exact duplicate groups, 592 runtime candidate groups, one aggregate episodic finding referencing 4,809 candidates), and estimated 2,255.82 GiB reclaimable. No full-library correction or actual reclaimed capacity was verified. Candidate findings are not confirmed mislabels or equivalent media. No live local AI inference or formal Subsystem 9 seal established.

Critical open gaps: evidence coverage and occurrence identity, quality ranking, canonical persistence, stale Safety report identity, approval eligibility and authenticated scope binding, execution-time source verification, collision-safe quarantine and rollback, truthful execution status, integrated claim termination, scalability and report interpretation. Historical standalone filename-based mutation proposals bypass governance and are not endorsed. Historical tests and measurements have not been independently replayed. Original persisted artifact bytes and raw JSON equivalence remain unverified. No original repository exists; reconstruction from exports remains possible.

Current targeted recovery checkpoint: 41/48 (85.42%), seven remaining: 10a, 11a, four index conversations and one analysis conversation. Next 10a. This supersedes older progress checkpoints, not historical records.

See [consolidated reconciliation](artifact-reconciliation/SUBSYSTEM-9-CONSOLIDATED.md).

| ID | Topic | Finding | Required resolution | Status |
|---|---|---|---|---|
| CON-087 | Evidence coverage | Missing evidence and failed probes may resolve as no issues | Explicit incomplete coverage | Open |
| CON-088 | Occurrence identity | Content IDs conflate copies; index does not prove stable targets | Bind verified occurrences | Open |
| CON-089 | Quality | Header-only evidence, unbounded EC weights, lexical retention | Measured quality and validated penalties | Open |
| CON-090 | Persistence | Optional validation, mutable objects and write races | Canonical validation and no-clobber writes | Open |
| CON-091 | Safety identity | Report modified after hashing; request timestamps affect identity | Verify canonical identities | Open |
| CON-092 | Eligibility | Requests and apply despite false eligibility or dry_run_only | Fail closed | Open |
| CON-093 | Authorization | Supplied identity and incomplete scope/hash binding | Authenticate and verify approved content | Open |
| CON-094 | Mutation safety | No source rehash, race-free destination or rollback | Transactional quarantine | Open |
| CON-095 | Status | APPLIED with zero actions applied | Accurate outcome | Open |
| CON-096 | Integration | Composite CLI omits ingestion, quality and termination | Governed orchestration | Open |
| CON-097 | Scale | Quadratic comparisons and multiplicity assertion failure | Bounded grouping and independent tests | Open |
| CON-098 | Interpretation | Manual queries and unresolved candidate/path semantics | Typed reports and occurrence resolution | Open |
| CON-099 | Governance drift | Filename-based quarantine bypasses Safety | Preserve unsafe experiments without execution | Open |
| CON-100 | AI and sealing | No live inference or formal seal established | Verify implementation before ratification | Open |
| CON-101 | Provenance | Synthetic manifests, schema evolution, missing persisted bytes | Verify provenance and compatibility | Open |


## Final targeted historical recovery checkpoint — 2026-12-15

All 48 conversations (43 subsystem, four index, one analysis) have undergone targeted artifact recovery. This is 100% conversation coverage, not certification of every source line, historical attachment, executable artifact or runtime behavior. Git tree at 29bdcbd09be894d50c8151d3fc32b91b60e4f6fe contains 48 Markdown and 48 raw JSON exports, 1394 files under artifact-reconciliation (including reports, repeated historical versions and context archives), and 1810 total tracked blobs. Counts are files, not unique executable artifacts. Existing files from earlier recovery passes were retained.

TrueTrace is the current broad artifact-intelligence identity; historical DMIPI, DAMVP and Aletheia Forensis remain provenance. Digital media is the initial historical implementation; other artifact domains are planned. No original repository exists; recovered source is historical, not an installed canonical application.

Subsystem 10a alone lacks a finalized spec; Index D supplies later FastAPI MVP and 10b handoff declaring lock, but no implementation. Subsystem 11 has a historical conceptual freeze, pseudo-schemas and unresolved binding, approval and rendering contracts. Index A recovers foundational contracts/governance, B toolchain and runner versions, C operational audit and source excerpts, D Web UX and naming history, and Project Analysis the TrueTrace transition. Historical generated README bytes are not embedded in the final export.

Remaining phase: reconcile raw JSON/message equivalence and historical attachment bytes, select source versions with explicit conflict decisions, reconstruct canonical package and tests, verify governance and runtime independently. Do not execute historical mutation commands or claim full-library correction, production readiness or broader artifact-domain implementation. Historical 7.8 TB diagnosis and test-media quarantine remain reported evidence, not replayed results.

See [final recovery inventory](artifact-reconciliation/FINAL-TARGETED-RECOVERY.md) for exact pre-consolidation paths and blob IDs. This checkpoint supersedes earlier progress figures, not historical records.

| ID | Topic | Gap | Required resolution | Status |
|---|---|---|---|---|
| CON-102 | Web UX lock | 10a incomplete, Index D later lock claim | Reconcile spec and handoff | Open |
| CON-103 | Web UX security | Localhost/no-auth and arbitrary locators | Define containment, authorization and runner isolation | Open |
| CON-104 | Editing contracts | Pseudo-schemas omit later governance | Merge explicitly approved contracts | Open |
| CON-105 | Editing lifecycle | Approval ordering and output checksum undefined | Define reproducible render and authorization lifecycle | Open |
| CON-106 | Editing segregation | Reassessment and canonical exclusion tension | Define separate derivative evaluation | Open |
| CON-107 | Manifest identity | Timestamp collision and synthetic tool provenance | Verify manifest core and actual binaries | Open |
| CON-108 | Runner integration | Dynamic binding omission and mutable run index | Explicit interfaces and immutable persistence | Open |
| CON-109 | Historical attachments | Generated README bytes absent from export | Recover original attachment if available | Open |
| CON-110 | Scope evolution | Media implementation versus broader artifact ambitions | Keep implementation claims domain-specific | Open |
