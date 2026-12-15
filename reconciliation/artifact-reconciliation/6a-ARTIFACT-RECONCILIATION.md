# Subsystem 6a — Archive & Catalog Generator / Naming & Presentation Policy
## Artifact-Level Reconciliation Record

Review date: 2026-12-14  
Historical source: `TrueTrace/6a. Archive & Catalog Generator_69750557-6988-8332-b355-e6eb770625bd.md`  
Conversation ID: `69750557-6988-8332-b355-e6eb770625bd`  
Source Markdown blob: `58bd63b71564a0e3eeaa1284480702b73937d86f`  
Matching raw JSON: `TrueTrace/6a. Archive & Catalog Generator_69750557-6988-8332-b355-e6eb770625bd.raw.json`  
Raw JSON blob: `a16f6385a39f76999de9a30bd51c9fb25b44e487`

## 1. Source and review scope

- The matching Markdown and raw JSON exports are present in the TrueTrace historical archive.
- The Markdown export identifies itself as the human-visible active-branch transcript; the raw JSON is the complete conversation endpoint response.
- The active Markdown transcript was reviewed in successive ranges through the final handoff material.
- The raw JSON header and source identity were checked. A complete message-by-message comparison of every raw mapping node and alternate branch against Markdown has not yet been completed.
- This review is historical artifact reconciliation, not an application-source or runtime audit.

## 2. Historical design scope recovered

The conversation contains two connected but distinct design workstreams:

### A. Subsystem 6 — Archive & Catalog Generator

The original design defines a downstream, presentation-oriented subsystem that:
- emits one canonical archive entry per resolved movie identity;
- keeps unresolved/ambiguous files separate and preserves their original filenames;
- consumes identity and quality decisions without reinterpreting them;
- attaches descriptive metadata only as non-authoritative display material;
- preserves evidence and decision traceability;
- emits naming proposals as dry-run artifacts only; and
- routes rename/move actions through Subsystem 5 approval and the designated execution actor.

The source explicitly prohibits media analysis, identity resolution, quality assessment, approval, and execution within Subsystem 6.

### B. Subsystem 6a — Naming & Presentation Policy

A later portion of the same conversation introduces a narrower naming-policy hardening task. The user explicitly states that the naming information is the material to fine-tune in this chat before handing it to 6b. The resulting policy is frozen after the user responds with a period.

The naming renderer is defined as a deterministic, schema-validated, descriptive-only pure function. It consumes authoritative artifact fields and does not feed information back into identity, quality, dedupe, mislabel, stop-state, or approval decisions.

## 3. Recovered artifact inventory

All entries below are historical specification material embedded in the conversation, not proof that corresponding standalone files or runnable code existed.

| ID | Artifact / specification | Historical classification | Recovery finding |
|---|---|---|---|
| 6A-H01 | Movie Library Quality Control & Archive System Project Charter | H/P | Complete charter text is embedded in the opening message. |
| 6A-H02 | Subsystem 6 Archive & Catalog Generator bootstrap specification | H/P | Scope, responsibilities, naming convention, outputs, non-goals and definition of done are embedded. |
| 6A-H03 | ArchiveEntry v1.0 field contract | H/P | Detailed prose field contract recovered; no standalone JSON Schema located in this conversation. |
| 6A-H04 | UnresolvedItemEntry v1.0 field contract | H/P | Detailed prose field contract recovered; no standalone JSON Schema located in this conversation. |
| 6A-H05 | NamingProposal dry-run and Subsystem 5 routing contract | H/P | Required IDs, operations, reproducibility and approval sequence are specified in prose. |
| 6A-H06 | Descriptive-only consumption and catalog provenance rules | H/P | Explicit authority separation and provenance fields recovered. |
| 6A-H07 | EvidenceSnapshot binding and stable identifier rules | H/P | Snapshot binding, file_id/evidence_id separation and structured citation requirements recovered. |
| 6A-H08 | Unsupported evidence-version compatibility gate | H/P | Incompatible/missing/unknown referenced objects must block or leave catalog entries unresolved. |
| 6A-H09 | No raw excerpts / no raw logs as authority | H/P | Durable conclusions must cite snapshots, policy snapshots and EvidenceObjects, not transient logs or excerpts. |
| 6A-H10 | Schema compatibility and version enforcement addendum | H/P | Strict required fields, ignored unknown optional fields, hard rejection of unsupported schema versions, and no coercion/defaults. |
| 6A-H11 | Shared stop-state algebra addendum | H/P | Seven-state global vocabulary and explicit state attribution are stated. |
| 6A-H12 | Advisory non-authority addendum | H/P | Advisory outputs cannot establish truth, resolve identity, rank quality, advance state or justify action. |
| 6A-H13 | Determinism envelope and reproducibility addendum | H/P | Inputs and identifiers required for equivalence and new artifact IDs are specified. |
| 6A-H14 | Authoritative vs descriptive data addendum | H/P | Authority classes and prohibition on descriptive data influencing decisions are stated. |
| 6A-H15 | NamingTemplateSchema:1 and NamingProfileSchema:1 requirements | H/P | JSON Schema artifacts are requested, but complete schema documents are not present in the reviewed transcript. |
| 6A-H16 | Naming template grammar | H/P | Literal, field, optional and join components are described; no executable renderer or formal grammar artifact is present. |
| 6A-H17 | Naming renderer and filesystem sanitizer contract | H/P | Pure rendering behavior, normalization, forbidden-character replacement, whitespace, dot, non-empty and length rules are specified. |
| 6A-H18 | Naming diagnostics contract | H/P | Structured error categories are specified; no standalone diagnostics schema is present. |
| 6A-H19 | Default naming profiles (minimal, quality_focused, archival) | H/P/G | Profile names and guarantees are present; concrete profile definitions/templates are not present. |
| 6A-H20 | Naming implementation carry-over block for 6b | H/P | A complete text handoff is embedded at the end of the transcript. |

Legend: H = historical design material; P = preserved in the exported conversation; R = reconstructed standalone artifact; C = current canonical implementation; V = independently verified current behavior; G = gap/conflict. This conversation supports H/P classifications only unless otherwise stated.

## 4. Locked naming policy recovered

The final hardening decision set was accepted by the user with `.` and the assistant recorded 6a as locked/frozen. The following rules are explicit:

1. Missing non-optional fields hard-fail. If any referenced field in an optional block is missing/empty, omit the entire optional block. No placeholders in v1.
2. Empty means null/undefined, empty string, zero-length after trimming, or an explicit UNKNOWN / INDISTINGUISHABLE sentinel.
3. Identity formatting: preserve authoritative title casing; normalize Unicode; year as four-digit decimal; preserve cut/edition string subject to sanitization.
4. Quality formatting: pq_level as integer or fixed enum label; ec_score excluded from default filename profiles.
5. Evidence formatting: resolution as width x height; codec names use canonical short names; audio channels use forms such as 5.1/7.1; runtime is integer minutes.
6. Separators are template-owned; omission removes the complete optional block and its separators. No implicit separators.
7. Join evaluates left-to-right; hard failure propagates; optional join omission is handled at the containing optional block; empty items are not silently collapsed.
8. Sanitization: Unicode NFC; replace `/ \\ : * ? " < > |` and ASCII controls (0x00–0x1F, 0x7F) with underscore; collapse consecutive whitespace; trim ends and trailing dots; reject `.`, `..`, or empty output.
9. Maximum filename length is 240 UTF-8 bytes; excess hard-fails without truncation.
10. No case transformations in v1.
11. Renderer is pure and collision-unaware; no counters, hashes or suffixes are appended.
12. Diagnostics are structured, non-free-text and include missing_field, invalid_value, sanitization_applied and length_violation categories.
13. Each render binds naming_template_id and naming_profile_id (if used); these are part of the determinism envelope and approval invalidation scope.
14. Default profiles use only the locked vocabulary, cannot collapse to empty output, and differ only by included fields/order.

## 5. Material gaps: discussed or required, but not recovered as complete standalone artifacts

- No standalone JSON Schema files for ArchiveEntry v1.0, UnresolvedItemEntry v1.0, NamingProposal, NamingTemplateSchema:1, or NamingProfileSchema:1 were located in this conversation.
- No complete concrete template/profile definitions for minimal, quality_focused, or archival were recovered.
- No renderer implementation, sanitizer implementation, or executable tests are present in this conversation.
- The codec canonical-short-name mapping is referenced but not enumerated.
- The stop-state reason-code list is described as policy-governed/examples only; the authoritative complete registry is not included here.
- The 6a-to-6b handoff is prose, not an executable package or verified implementation.

These are classified as not demonstrated in this source, not as proof that no copy exists elsewhere.

## 6. Contract inconsistencies requiring reconciliation before implementation

These findings are recorded, not silently corrected:

1. **Stop-state coverage:** the initial UnresolvedItemEntry enum lists UNKNOWN, UNKNOWN_PENDING, BLOCKED_HUMAN and CONFLICT. The later shared algebra defines seven exclusive states, adding RESOLVED, HALT_CONFLICT and HALT_STRUCTURAL. The later rule also requires explicit state attribution on every catalog artifact. The earlier schema text does not show a fully reconciled seven-state contract.
2. **Evidence reference evolution:** the initial ArchiveEntry draft uses fingerprint_refs and traceability.evidence_object_ids. Later addenda require evidence_snapshot_id, policy_snapshot_id, evidence_id and probe_id structured citations, prohibit raw excerpts/logs as authority, and prohibit mixed snapshots. The ArchiveEntry field contract is not shown rewritten as one final consolidated schema.
3. **Quality authority vs catalog eligibility:** Subsystem 3 outputs are authoritative for ranking only within a resolved identity scope; UNKNOWN and INDISTINGUISHABLE outcomes must be surfaced as unresolved and excluded from canonical archive/naming. The final schema must encode this without allowing quality to resolve identity.
4. **Two workstreams / handoff naming:** the conversation first freezes Subsystem 6 Archive & Catalog Generator and directs work to “Subsystem 6b” for archive implementation. Later it uses “Subsystem 6a — Naming & Presentation Policy” and also directs naming implementation to “Subsystem 6b”. The archived conversation inventory separately contains 6b/6c/6d titled Archive & Catalog Generator and 7a titled Naming Conventions & Presentation. The intended naming implementation destination must not be inferred from the reused “6b” label.
5. **Cross-subsystem integration:** the naming hardening block says Subsystem 4 plans must include naming_profile_id/naming_template_id and Subsystem 5 approval scope-lock must include those identifiers. This is a cross-subsystem interface requirement and should be checked against the separately recovered 4-series and 5-series records; the earlier “no carry-over” conclusion predates or does not explicitly reconcile this later naming-specific interface requirement.

## 7. Implementation status

- No implementation code or tests are contained in the reviewed 6a transcript.
- The conversation itself repeatedly states that implementation is out of scope and that the design is frozen.
- The final naming-policy handoff is a specification payload, not evidence of implementation.
- No current canonical source tree or runnable tests exist in this TrueTrace archive repository, per the current README and PROJECT_STATUS baseline.
- Therefore the recovered design material is H/P. It is not C or V.

## 8. Disposition

- Preserve the original Markdown and raw JSON exports unchanged.
- Preserve this reconciliation record as a derived artifact; do not overwrite historical source material.
- Keep the Archive & Catalog Generator and Naming & Presentation Policy as distinct artifact families even though their design discussions occur in the same conversation export.
- Carry the five contract/interface findings above into the cross-conversation conflict register.
- Continue with the next historical conversation, 6b, as a separate source. Its content must establish its own implementation/design status; do not assume the naming handoff label makes it a naming-only chat.

## 9. Verification limits

The source Markdown and raw JSON files are present and their blob identities were recorded. This review inspected the complete active-branch Markdown transcript in sequential ranges, plus the raw JSON header. It did not yet perform full raw-JSON mapping/branch reconciliation, extract/hash every embedded fenced payload, or search external/local storage for alternate standalone copies of the schemas, profiles, code or tests. No runtime behavior was tested.


## 6a understanding-first recovery — 2026-12-15

Three archives under `recovered_artifacts/69750557-6988-8332-b355-e6eb770625bd/` preserve original charter/archive design, user governance addenda, and naming policy/locked handoff. Archive/catalog consumes authoritative identity and playback quality without promoting descriptive or advisory data into truth; naming-driven changes route through safety. Locked naming v1 specifies missing-field hard failure, optional block omission, canonical formatting, template-owned separators, NFC sanitization, 240 UTF-8 byte limit, no truncation or collision suffixes, structured diagnostics and template/profile identity binding. Naming is presentation, not identity resolution or execution. Design closure historical; implementation not certified. Next: 6b.
