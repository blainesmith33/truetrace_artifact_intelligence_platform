# Subsystem 6b — Archive & Catalog Generator
## Artifact-Level Reconciliation Record

Review date: 2026-12-14  
Source conversation: TrueTrace/6b. Archive & Catalog Generator_697f158e-8764-8328-816a-92e56734f455.md  
Conversation ID: 697f158e-8764-8328-816a-92e56734f455  
Source Markdown blob: 101dde529f40f8aa9ded64548b274cc0fd3379f8  
Matching raw JSON blob: 6e557b8dc2741371e8454d4edfdc01dc59eed6f1

## 1. Source and review scope

- Matching Markdown and raw JSON exports are present under TrueTrace/.
- The Markdown export identifies itself as the active-branch human-visible transcript. The raw JSON header, conversation ID, and current-node metadata were checked.
- The 12,909-line Markdown transcript was reviewed sequentially through the final handoff and freeze declaration.
- The raw JSON mapping was not exhaustively reconciled node-by-node against Markdown; alternate branches and hidden/non-visible payload coverage remain outstanding.
- The current working source tree is the user's explicitly supplied tree -a -L 5 src/aletheia_forensis snapshot from the end of this conversation, not the earlier tree that the assistant claimed to retrieve from memory.

## 2. Work performed in the historical conversation

The chat began as implementation of Subsystem 6 — Archive & Catalog Generator. The user then explicitly incorporated the locked Naming & Presentation Policy from 6a into this same implementation chat and directed the assistant to continue the full process one file at a time.

The implementation sequence covered:
- Naming renderer and AST
- Naming templates and profiles
- Naming input/output schema definitions
- Naming renderer tests
- Archive package exports and documentation
- Deterministic IDs
- ArchiveEntry and UnresolvedItemEntry
- Catalog builder and NamingProposal
- Presentation rows
- ArchiveList, UnresolvedList and CatalogOutput
- JSON schema files for archive/list/output records
- Final assembly function
- Catalog build and assembly tests

The user stopped premature completion declarations, required tests, supplied the actual source tree and file contents after repeated import guesses, and continued until the archive-local test suite passed.

## 3. Recovered implementation payloads

Nineteen explicitly numbered full-file payloads were extracted verbatim into:
reconciliation/artifact-reconciliation/6b-recovered/initial/

The index is:
reconciliation/artifact-reconciliation/6b-recovered/INDEX.md

The 19 first-issued payloads are:
1. archive/naming.py
2. archive/naming_templates.py
3. archive/naming_schemas.py
4. archive/tests/test_naming_renderer.py
5. archive/__init__.py
6. archive/README.md
7. archive/ids.py
8. archive/object.py
9. archive/schemas/ArchiveEntrySchema_1.json
10. archive/schemas/UnresolvedItemEntrySchema_1.json
11. archive/build.py
12. archive/tests/test_catalog_build.py
13. archive/presentation.py
14. archive/output.py
15. archive/schemas/ArchiveListSchema_1.json
16. archive/schemas/UnresolvedListSchema_1.json
17. archive/schemas/CatalogOutputSchema_1.json
18. archive/assemble.py
19. archive/tests/test_catalog_assemble.py

Later full-file revisions are preserved separately under 6b-recovered/revisions/; see REVISIONS.md. These are historical versions, not replacements for the user's working tree. The first-issued payloads and later corrections are retained rather than overwritten.

## 4. User-supplied final tree and test evidence

At the end of the conversation, the user supplied the final tree -a -L 5 src/aletheia_forensis output:
- 46 directories
- 279 files
- archive/ contains assemble.py, build.py, ids.py, __init__.py, naming.py, naming_schemas.py, naming_templates.py, object.py, output.py, presentation.py, README.md, five archive/list/output JSON schemas, and three archive test files.
- The full tree also includes core, dupe_mislabel, evidence, identity, ids/primitives.py, policy, provenance, quality, runners, safety, schema, storage, tests and toolchain directories.

The final archive-local test output was:
PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/archive/tests -q
................... [100%]

This is direct user-supplied evidence that 19 tests passed in the working tree at that point.

Not demonstrated in this conversation:
- A full repository-wide pytest -q run after Subsystem 6b changes.
- A clean independent reproduction of the working tree from the 19 extracted payloads.
- Runtime integration through run_library.
- End-to-end execution of a NamingProposal through Subsystem 5 approval and a filesystem actor.

## 5. Integration failures and corrections recorded

The conversation contains concrete failures, not merely design discussion:

1. STOP_STATES was imported from core.constants, but the user-supplied file contained filesystem paths only. The import/manual check was removed.
2. blake3_hex was imported from aletheia_forensis.ids, but the user's tree had ids/primitives.py and core/hashing.py, not the assumed module/export. A local BLAKE3 + canonical JSON implementation was supplied.
3. schema.registry.validate_schema was imported from a nonexistent module. The actual schema/validate.py exposed validate_schema_strict(schema_key, obj), and its registry covered only evidence_object/evidence_gap. The assistant then removed global schema-validator calls from archive objects and outputs.
4. A snapshot-binding test failed because assembly did not compare each entry's snapshot/policy IDs with the requested output binding. A correction added per-entry checks.
5. The dot-only naming test failed; renderer sanitization was adjusted.
6. Rewrites of naming.py caused missing symbols, circular imports, incompatible dict/dataclass result APIs, and invalid attempts to raise a dataclass as an exception.
7. The final recorded renderer correction made RenderFailure inherit from Exception, after which the user reported 19/19 archive tests passing.

The assistant repeatedly claimed fixes would be final or that tests would pass before validating the real tree and public APIs. Those claims are not evidence; the user's actual tree and final test output are the stronger records.

## 6. Material implementation gaps against the locked 6a contract

The final local test pass is valid evidence for the tests that ran. It does not establish complete compliance with every 6a schema and governance requirement. Comparing the 6a design record with the implementation payloads and the final code versions surfaced these gaps:

### 6.1 ArchiveEntry is materially narrower than its 6a contract
The 6a contract called for identity_id, canonical files and roles, a quality summary, and a traceability block containing identity/quality/dedupe/evidence references. The 6b implementation object/schema instead contain identity_object_id, optional quality_object_id, rendered naming fields and metadata. Canonical file references/roles, winner file ID, quality summary and full traceability fields are not present in the implementation schema.

### 6.2 UnresolvedItemEntry omits required file and blocker details
The 6a contract called for file_id, original filename, current path, stop-state reason codes and categorized blocking object IDs. The 6b implementation stores only snapshot/policy IDs, stop_state, reason_codes and a flat related_object_ids tuple. The required per-file and categorized blocker structure is not implemented.

### 6.3 NamingProposal does not implement the complete safety-routed operation contract
The 6a contract called for file_id, path_current, path_proposed, operation_type, justification references and Subsystem 5 approval. The 6b object instead carries source_path, proposed_name, naming template/profile IDs and snapshot/policy IDs. No NamingProposal JSON schema is among the recovered archive schema files; no Safety evaluator invocation or approval-record binding is implemented in the recovered builder. It creates a proposal-shaped record but does not itself establish the required Subsystem 5 route.

### 6.4 Runtime schema validation was removed
Archive JSON schema files were created, but the final object/output revisions removed schema-validator calls after the global validator was found not to support archive schema keys. The final tree has no archive-local validator module. The local tests passing therefore do not demonstrate that ArchiveEntry, UnresolvedItemEntry, ArchiveList, UnresolvedList or CatalogOutput are actually schema-validated at runtime. This is a significant gap against the locked strict schema/version enforcement rule.

### 6.5 Stop-state enforcement is incomplete
The initial builder imported a nonexistent STOP_STATES symbol. That import and manual check were removed. The final unresolved object does not invoke the schema validator, and the builder does not validate the stop-state against an authoritative set. The UnresolvedItemEntry JSON schema includes the seven global states, but the final code path does not enforce that schema. The ArchiveEntry schema also lacks an explicit stop_state: RESOLVED field despite the global requirement that decision-bearing catalog outputs explicitly carry a shared stop-state.

### 6.6 Evidence authority and provenance are incomplete
The implementation stores evidence_snapshot_id and policy_snapshot_id as strings, but does not resolve or validate the snapshot object, prove referenced evidence membership, or include the 6a structured evidence/probe citation block. ArchiveEntry lacks the required evidence and decision traceability references. The code does not demonstrate the no-raw-logs authority rule beyond not adding raw log excerpts.

### 6.7 Naming policy is only partially represented in the final renderer
The final recorded renderer enforces codec-map lookup, optional-block omission for missing fields, structured error objects, dot/empty rejection, sanitization diagnostics and the 240-byte limit. However, the final code does not fully demonstrate all 6a rules:
- No explicit NFC normalization in the final _sanitize function.
- ASCII control characters are not comprehensively replaced as required.
- UNKNOWN and INDISTINGUISHABLE sentinel values are not treated as empty before optional-block evaluation.
- Canonical field-specific validation is weak: year is not enforced as exactly four digits; audio-channel format, positive resolution dimensions and runtime-minute format are not all strictly validated.
- Template/profile IDs are not comprehensively validated at the renderer boundary.
- Sanitization is applied to field values, not necessarily the entire final output including literal template content.

### 6.8 Canonical archive invariants are not enforced by the builder/assembler
The 6a design requires one archive entry per resolved identity and explicit canonical file selection. The builder appends an entry for every input item; presentation sorts rows but does not reject duplicate identity IDs or prove exactly one selected canonical file/version per identity. No canonical_files roles or winner_file_id are represented.

### 6.9 Unresolved-list state/schema issue
The UnresolvedList schema uses the full seven-state enum, including RESOLVED. The implementation can therefore represent a RESOLVED item in the unresolved list unless some other layer prevents it; no such layer is demonstrated in this chat.

### 6.10 CatalogOutput is not a complete determinism-envelope artifact
The wrapper binds evidence_snapshot_id and policy_snapshot_id and checks child-list bindings, but it does not record the full determinism envelope (schema versions of all referenced objects, extractor binary/config hashes, model hashes where used, advisory retrieval set when referenced). Archive/List/Output IDs and run IDs are not demonstrated as required durable identifiers.

These are implementation/design contract gaps to carry forward. Because 6a was declared frozen, they must not be silently patched in 6c. If implementation is continued, the 6a escalation rule requires an explicit design amendment before any change that alters the locked contract.

## 7. Status assessment

- Historical code/specification payloads: recovered and preserved.
- User-reported working-tree archive-local tests: 19 passed.
- Full repository regression suite: not shown as run.
- Runtime schema enforcement: not demonstrated; likely absent in the final recorded path.
- Complete 6a ArchiveEntry/UnresolvedItemEntry/NamingProposal contract compliance: not demonstrated and materially incomplete as described above.
- Safety approval integration: not demonstrated.
- run_library integration: not demonstrated.
- The historical 6b freeze declaration is preserved as a user/assistant decision in the source conversation. It is not equivalent to a complete independent conformance audit.

## 8. Handoff chronology and ambiguity

The final handoff from 6b calls 6c consumer-only and declares 6b frozen. That is the historical handoff instruction. The next 6c conversation must be reviewed independently before treating that role/scope as the final project truth. Do not infer additional implementation status from the handoff prose alone.

## 9. Disposition

- Preserve all 19 first-issued payloads and later revisions under 6b-recovered/.
- Keep the user's current working tree distinct from these historical copies.
- Retain the 19/19 archive-local test output as user-reported verification evidence.
- Add the implementation gaps above to the conflict/gap register.
- Review 6c next, checking whether it continues archive finalization, consumer integration, or corrects any of the gaps identified here.
- Do not declare the entire Subsystem 6 implementation fully verified on the basis of the archive-local test pass alone.

## 10. Verification limits

The active-branch Markdown was read sequentially. The raw JSON source identity/header was checked, but complete raw mapping/branch and attachment reconciliation remains outstanding. Recovered code payloads were not executed in this environment. No current user filesystem was accessed, and no full-repository tests were run here.


## 6b understanding-first recovery — 2026-12-15

Four archives preserved under `recovered_artifacts/697f158e-8764-8328-816a-92e56734f455/`: incoming charter/naming policy, final user terminal/tree evidence, Core charter/freeze/6c handoff, and original user source contracts. Catalog architecture includes naming renderer/templates/profiles, ArchiveEntry, UnresolvedItemEntry, NamingProposal, presentation models, ArchiveList, UnresolvedList and CatalogOutput. Historical user output shows 19 archive tests completed without failure and tree of 46 directories/279 files. Historical freeze dated 2026-02-01 is not independent conformance certification. All ten previously documented implementation gaps retained, including schema enforcement, provenance, canonical selection, naming policy and safety integration. Existing 19 first-issued source payloads and later revisions remain intact. No implementation changes; exhaustive engineering verification assigned to Codex. Next: 6c, verify actual historical scope against consumer-only handoff.
