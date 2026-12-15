# Subsystem 7a — Naming Conventions & Presentation
## Artifact-Level Reconciliation Record

Review date: 2026-12-14  
Conversation ID: 697fa96f-8bb8-8332-9991-dc4ed26ee0ba  
Source Markdown: TrueTrace/7a. Naming Conventions & Presentation_697fa96f-8bb8-8332-9991-dc4ed26ee0ba.md  
Source Markdown blob: 6af7e15106b6f8542ee7029fa22a90564b17574d  
Matching raw JSON: TrueTrace/7a. Naming Conventions & Presentation_697fa96f-8bb8-8332-9991-dc4ed26ee0ba.raw.json  
Raw JSON blob: b1e41c94f53da90789d4baf7ab6c7d876bf97b0b

## 1. Source review

- The active-branch Markdown export contains 5,709 lines and was read sequentially through the final freeze declaration and user-supplied tree.
- The matching raw JSON exists; conversation ID, current_node and source header were checked.
- Full raw mapping/alternate-branch reconciliation was not performed.
- The user supplied a 51-directory, 328-file tree at the start and again after the implementation changes. The final tree command contains a malformed duplicated path string, but the output clearly presents the source tree and reports 51 directories / 328 files.
- The user reported a full repository pytest run reaching 100% after the 7a changes. The output is historical evidence, not an independently reproduced test run in this review.

## 2. Scope and authority

The user explicitly defined 7a as implementation/hardening only, with no design changes. Scope:
- deterministic naming rendering for archive outputs;
- schema strictness for naming-related objects;
- preservation of authoritative/descriptive separation;
- determinism, stability, schema hard-fails and invalid-input tests;
- archive README updates if needed.

Explicitly out of scope:
- wiring archive/catalog generation into run_library or runners;
- filesystem mutation executor;
- changes to global governance or stop-state algebra.

The initial Option B sanity findings stated:
- run_library had no CLI help surface;
- no filesystem mutation executor was found beyond lock cleanup;
- no archive/catalog wiring was found in run_library or runners;
- SafetyPlanSchema:1 was IDs-only and the safety evaluator did not derive executable actions.

These are important project boundaries. 7a did not implement runtime archive execution or filesystem mutation, consistent with the user's stated scope.

## 3. Initial source and public surface

The conversation recorded the initial public surface:
- build_catalog() and assemble_catalog_output() as primary build/assembly entrypoints;
- render_name(), get_template(), get_profile(), build_archive_rows() and build_unresolved_rows() as secondary operations;
- ArchiveEntry, UnresolvedItemEntry, ArchiveList, UnresolvedList, CatalogOutput, NamingProposal and CatalogBuildResult as data contracts;
- archive_entry_id(), unresolved_item_entry_id() and naming_proposal_id() as content-addressed ID functions.

The initial dependency map was naming/templates → build → presentation/output → assemble, with canonical JSON + BLAKE3 IDs.

The initial user-pasted source versions are preserved in the 7a Markdown export; corresponding prior versions are also present in the 6b historical payload archive. Twelve assistant-issued full-file replacements were extracted verbatim under reconciliation/artifact-reconciliation/7a-recovered/replacements/. See 7a-recovered/INDEX.md.

## 4. Recovered full-file replacements

Twelve replacements were issued and preserved:
1. archive/object.py
2. archive/build.py
3. archive/presentation.py
4. archive/output.py
5. archive/assemble.py
6. archive/schemas/ArchiveEntrySchema_1.json
7. archive/schemas/UnresolvedItemEntrySchema_1.json
8. archive/schemas/ArchiveListSchema_1.json
9. archive/schemas/UnresolvedListSchema_1.json
10. archive/schemas/CatalogOutputSchema_1.json
11. archive/tests/test_catalog_build.py
12. archive/tests/test_catalog_assemble.py

No replacement was issued for naming.py, naming_templates.py, ids.py, naming_schemas.py, or test_naming_renderer.py. Those modules remained as they were at the start of 7a.

## 5. Changes actually made in the historical conversation

### 5.1 Toolchain manifest propagation
toolchain_manifest_id was added to:
- ArchiveEntry and UnresolvedItemEntry;
- ArchiveRow and UnresolvedRow;
- ArchiveList, UnresolvedList and CatalogOutput;
- NamingProposal;
- build_catalog() and assemble_catalog_output() parameters;
- all five archive/list/output JSON schemas;
- updated build and assembly tests.

Constructors and assembly cross-check non-empty or matching toolchain IDs throughout the persisted output graph.

### 5.2 Determinism and ID payload
- UnresolvedItemEntry sorts reason_codes and related_object_ids into canonical tuples before ID generation.
- ArchiveEntry ID payload excludes descriptive metadata while retaining it in to_dict().
- Existing canonical JSON + BLAKE3 ID generation remains.

### 5.3 Object and output validation
- ArchiveEntry and UnresolvedItemEntry reject unsupported schema_version values.
- ArchiveEntry checks non-empty evidence, policy, toolchain and identity IDs.
- UnresolvedItemEntry checks the stop_state against the seven-state global set and requires non-empty reason_codes.
- ArchiveList and UnresolvedList check schema version, non-empty bindings, and each row's snapshot/policy/toolchain binding.
- CatalogOutput checks schema version and cross-checks the archive/unresolved list bindings.
- assemble_catalog_output checks every entry against the supplied evidence, policy and toolchain IDs.

### 5.4 Tests changed
- test_catalog_build.py now checks toolchain propagation, ID generation and canonical ordering of related_object_ids.
- test_catalog_assemble.py now checks toolchain propagation and snapshot/policy/toolchain mismatch hard-fails.
- The final user-reported full repository pytest output reached 100%.

## 6. Material gaps and conflicts still present

### 6.1 Naming renderer still does not implement the full 6a locked naming policy
7a did not replace naming.py. The user-pasted renderer still:
- does not perform explicit Unicode NFC normalization;
- does not comprehensively replace ASCII control characters;
- does not treat UNKNOWN / INDISTINGUISHABLE sentinels as empty values;
- does not enforce all field-specific formatting rules (four-digit year, audio channel format, positive resolution dimensions, runtime format);
- sanitizes field values but does not necessarily sanitize literal template content or the complete final output;
- does not demonstrate all diagnostics required by the 6a naming policy.

This is a direct cross-chat mismatch: 6a locked a 12-part naming policy; 7a's implementation-only scope should have enforced it, but the renderer remained unchanged.

### 6.2 Default profile vocabulary differs from 6a
The 6a hardening discussion named default profiles minimal, quality_focused and archival. The 7a template module defines identity_only_v1, identity_evidence_v1 and identity_pq_v1. The conversation does not reconcile these profile sets or establish an approved amendment/version change.

### 6.3 Schema files are updated, but runtime schema validation is not demonstrated
The initial rg import inventory showed no archive module importing naming_schemas.py. The replacements update JSON schema files and add object-level checks, but no replacement wires a JSON Schema validator into constructors, build, assembly or output. The final lock declaration says stop-state is enforced at schema + object layers, but the reviewed code demonstrates object-level validation and schema-file definitions, not execution of the schemas at runtime.

No schema-negative tests were added. Unknown-field rejection, unsupported schema version behavior at JSON input boundaries, and $ref resolution are not demonstrated.

### 6.4 Same schema version was changed incompatibly
The five schemas gained required toolchain_manifest_id fields while retaining their existing identifiers (for example ArchiveEntrySchema:1 and CatalogOutputSchema:1). This is a backward-incompatible required-field change under the same schema version. No migration, compatibility rule, or new schema version was recorded. If any prior v1 artifacts were persisted, they may no longer validate against the revised v1 schemas. Whether prior artifacts existed is unknown.

### 6.5 UnresolvedItemEntry permits RESOLVED
The seven-state global algebra includes RESOLVED, and both the schema and object-level allowlist permit it for UnresolvedItemEntry. A record in the unresolved list can therefore be marked RESOLVED. The 6b review had already identified this issue; 7a did not narrow the unresolved-specific state set or document why RESOLVED is valid there.

### 6.6 ArchiveEntry has no explicit stop_state
The global governance addenda in 6a require explicit stop-state attribution for catalog artifacts. ArchiveEntry continues to omit stop_state, relying on the implied meaning of being in the resolved archive list. No explicit mapping or formal exception is recorded.

### 6.7 NamingProposal still lacks a schema and complete approval contract
NamingProposal gains toolchain_manifest_id, but there is no NamingProposalSchema_1.json and no runtime schema validation. The proposal still carries source_path and proposed_name rather than the full file_id/path_current/path_proposed/operation_type/justification contract discussed in 6a. It is not included in CatalogOutput and no Subsystem 5 approval handoff is implemented here. Filesystem execution is expressly out of scope for 7a, so this remains a downstream integration requirement rather than a 7a executor defect.

### 6.8 Toolchain manifest is checked as an identifier, not resolved as an artifact
The new code enforces non-empty and matching toolchain_manifest_id strings, but does not load the referenced ToolchainManifest, validate its schema, verify that it exists, or prove that its policy/tool versions match the run. The manifest may be validated upstream, but no such boundary is shown in this conversation.

### 6.9 Metadata remains arbitrary and mutable
ArchiveEntry, ArchiveRow and CatalogOutput use mutable Dict[str, Any] metadata even though the dataclasses are frozen. The ID excludes ArchiveEntry metadata, which is good, but nested metadata can still mutate after construction and the schemas allow arbitrary additional properties. The descriptive-only rule is not enforced against every downstream consumer in this chat.

### 6.10 Builder outputs remain input-order dependent
build_catalog() still appends ArchiveEntry, UnresolvedItemEntry and NamingProposal records in input iteration order. Presentation sorts final archive/unresolved rows, so CatalogOutput row order is stable, but CatalogBuildResult and NamingProposal tuple ordering remain input-order dependent. No shuffle test was added.

### 6.11 Naming template/profile mismatch is not rejected
build_catalog() renders naming_template.root while independently recording naming_profile.profile_id. It does not require naming_profile.template.template_id to equal naming_template.template_id. A caller can therefore produce a rendered name using one template while the artifact claims a different profile. Existing tests only use a matching pair.

### 6.12 Naming render failure reason is discarded
build_catalog() treats a failed render as rendered_name=None and emits the ArchiveEntry, but does not preserve RenderFailure.errors/diagnostics in the entry or final output. The result cannot explain why the name was omitted, despite naming.py producing structured errors.

### 6.13 Naming profile/template and codec map are not fully determinism-bound
Template/profile IDs are stored, and toolchain_manifest_id is propagated. However, the codec_map is a direct build_catalog input with no explicit version/hash or schema binding. No test demonstrates that a change to codec_map is reflected in the determinism envelope or manifest. The actual template AST is not independently versioned beyond its identifier and the run's toolchain context.

### 6.14 Deep immutability is not enforced
Frozen dataclasses contain mutable dictionaries (metadata) and may expose mutable nested structures through to_dict(). The 7a lock declares deterministic persisted artifacts, but does not establish deep immutability for metadata or row payloads.

## 7. Verification evidence and limits

- User reported a full repository pytest run reaching 100% after the 7a replacements.
- The final user-provided tree reports 51 directories and 328 files.
- The tree shows the archive modules, five archive schemas and three archive tests; no new NamingProposal schema or archive-specific schema test file appears.
- The tree also shows termination/orchestrator.py and test_runtime_enforcement.py, so it is later than the 6d intermediate 51-directory/322-file tree.
- No CLI help, archive/catalog runtime wiring or filesystem executor was found in the initial Option B sanity pass. These were explicitly out of scope for 7a.
- The exact full-repository test count and detailed test report are not included; the visible output only shows progress to 100%.
- No independent test execution or source-tree access occurred during this review.

## 8. Historical freeze and disposition

The user explicitly replied “yes freeze” after the assistant issued the Project Index handoff. The historical 7a freeze is therefore preserved as user-approved.

The lock declaration and Project Index handoff are historical claims. They should not be interpreted as proof that every earlier 6a naming rule, runtime schema-validation requirement, or cross-subsystem interface is satisfied. The unresolved findings above are carried forward for the next appropriate subsystem or explicit governance amendment; they do not authorize silent edits to the frozen 7a chat.

## 9. Next-phase carry-forward

- Preserve the 7a freeze and its twelve replacements.
- Preserve the 51-directory/328-file tree as the post-7a user-supplied snapshot.
- Carry naming-policy conformance, profile vocabulary mismatch, schema-version compatibility, schema runtime validation, unresolved RESOLVED-state issue, archive stop-state attribution, NamingProposal safety contract, manifest resolution, deep immutability, build ordering and template/profile consistency into the next relevant review.
- Keep archive/catalog runtime wiring and filesystem mutation executor outside 7a; the Option B findings show they remain unimplemented and must be reviewed in the later runtime/wiring subsystem.



## 7a understanding-first recovery — 2026-12-15

Five additional archives preserved under `recovered_artifacts/697fa96f-8bb8-8332-9991-dc4ed26ee0ba/`: incoming governance contract, historical hardening findings, original user schema contracts, final tree/test evidence, formal lock/index handoff. Twelve previously recovered replacements retained. Historical hardening propagated toolchain_manifest_id, canonicalized unresolved ID inputs and added object-level binding checks; user terminal output reached 100%, final tree 51 directories/328 files. All fourteen prior discrepancy categories retained, including unchanged renderer versus 6a policy, profile vocabulary mismatch, incompatible required fields under unchanged schema versions, absent runtime schema validation, unresolved RESOLVED state, missing explicit archive stop state, incomplete naming proposal contract, identifier-only manifest checks, mutable metadata, input ordering, template/profile mismatch, discarded render diagnostics and incomplete determinism binding. Historical user-approved freeze is not full conformance certification. Runtime wiring and filesystem executor explicitly out of scope. No repairs or new governance. Subsystem 7 understanding-first complete. Next: 8a (verify source scope).
