# 8b — Advisory Intelligence Layer: understanding-first reconciliation

2026-12-15. Supplement to [earlier artifact-level reconciliation](../../reconciliation/artifact-reconciliation/8b-ARTIFACT-RECONCILIATION.md). No new implementation or governance amendment.

## Source and recovery
- Conversation 697fb974-c0c0-832a-930b-937aac19faf9; raw JSON blob `ac8a2fdb9e46980c14dce800626c72b885986101`, Markdown blob `54874c38991823461b2092f239c65d36b3bfd717`.
- 142 raw mapping nodes, all active ancestry. 117 nonempty direct user/assistant text bodies; 116/117 matched Markdown by trimmed containment. Missing assistant message `08ea2266-e42e-4a90-9a70-ecdb45e0a0eb`, the original full 8c handoff, is absent even after whitespace normalization and is now archived verbatim. No multimodal parts or attachment metadata identified in the raw mapping.
- Prior 47 individually recovered files, plus index and other fenced payloads, remain unchanged. Fifteen selected final code/schema/test bodies matched Markdown by trimmed containment; the original user-pasted validator (message `226c484b-3f16-49db-8497-55e0c8d9d009`) matches validate-v1.py after trim, corroborating the pre-binding version. No exhaustive forensic comparison undertaken.
- Six archives accompany this report: incoming contract/directives; original test evidence; upstream runtime source/inspection/decision evidence; exact final source tree; lock and handoff versions; and project-relevant continuity excerpts (36 full direct messages plus four excerpts). Personal discussion is retained only in original exports, not duplicated as a project artifact. Bounded credential-pattern screen found no recognizable credential strings.

## Historical implementation and intended boundary
8b begins from the 8a handoff (abbreviated charter and rules, not full standalone design). The user asks for a functional AI Movie Library Doctor, not merely a conceptual artifact. Twelve steps produce schemas, typed packet/retrieval wrappers, validators, BLAKE3 IDs, builder, schema loader, explanation adapters, enable switch, narrative guard, presentation and tests. Import failures prompted direct BLAKE3 use instead of nonexistent core.hashing.blake3_hex; two test expectations were aligned to the existing F3 envelope mismatch and complete state fixture. Subsequent hardening implements a post-termination wrapper, CLI validate/render, explicit retrieval-ID file mappings, retrieval-set content ID recomputation in CLI and ordered retrieval selection hash bound to the envelope.

Actual boundary: user-supplied run_library.py takes already-evaluated Claim objects, then orchestrates termination; user rg output found only tests and definition. TerminalOutput contains terminal_state only; TerminationResult contains claims, absences and terminal_output. The user accepted Option 1 (explicit caller-supplied snapshot IDs, stop state and determinism envelope) rather than modifying locked termination structures. Wrapper calls run_library unchanged before maybe_run_advisory, default disabled, returns side-channel packet and termination. This is an explanation/validation scaffold, not a full-library scan, autonomous diagnosis, model inference, live retrieval, LoRA training, or action execution system.

Historical terminal evidence progresses 9 → 10 → 11 → 12 → 14 advisory test dots, with full default-suite output reaching 100% (114 progress dots; no explicit count summary). Crucially message `959d40b8-164c-458c-9583-adcd6ddf6785` records a failing 14-test advisory invocation immediately followed by the same green default-suite progress. This directly cautions against treating default pytest alone as complete coverage. Final user tree (57 directories/382 files) includes compiled caches and confirms advisory files and eight test modules, not their current contents or successful independent rerun.

## Cross-contract discrepancies retained

All earlier artifact-level findings remain intact. Additional concrete cross-chat conflicts are:

1. **Failure taxonomy drift under locked 8a contract.** Compare 8a's [failure taxonomy](../../reconciliation/artifact-reconciliation/8a-recovered/03-VALIDATOR-FAILURE-TAXONOMY.md), [inertness](../../reconciliation/artifact-reconciliation/8a-recovered/04-INERTNESS-PROOF-HOOKS.md) and [interfaces](../../reconciliation/artifact-reconciliation/8a-recovered/05-CROSS-SUBSYSTEM-INTERFACE-CONTRACTS.md) against 8b validate-v2.py.

| Code | 8a governing name | 8b implemented name |
|---|---|---|
| F1 | SCHEMA_INVALID | SCHEMA_VIOLATION |
| F2 | SNAPSHOT_BINDING_INVALID | SNAPSHOT_BINDING_ERROR |
| F3 | DETERMINISM_ENVELOPE_INVALID | DETERMINISM_ENVELOPE_ERROR |
| F4 | STRUCTURAL_INVARIANT_VIOLATION | AUTHORITY_LEAKAGE |
| F5 | NON_AUTHORITY_LEAKAGE | CONFLICT_DETECTED |
| F6 | CONFLICT_WITH_AUTHORITY | INERTNESS_VIOLATION |
| F7 | STOP_STATE_INVALID | INTERFACE_VIOLATION |
| F8 | DESCRIPTIVE_AS_AUTHORITY | STOP_STATE_VIOLATION |
| F9 | INERTNESS_VIOLATION | FORBIDDEN_FIELD_PRESENT |
| F10 | INTERFACE_VIOLATION | INTERNAL_INVARIANT_BROKEN |

No explicit design amendment authorizing these remappings found. The final validator orders stop checks before forbidden fields/conflict, unlike the seven-stage mandatory order, and exceptions with code/message are not the required single canonical failure record with stop_state and audit payload.

2. **Packet identity omits a governing field.** ids-v2.py hashes schema version, snapshots, envelope, ordered retrieval IDs and canonical sections, but excludes top-level stop_state (also banner, a schema constant). Two otherwise equal valid packets with a different top-level stop state can have the same ID material. Timestamp exclusion is deliberate audit-only behavior, not a fix for this omission. Standalone validation does not recompute ID.
3. **Structural schema divergence.** 8a locked per-claim classification, claim IDs, reference kinds and confidence/uncertainty disclosure; implemented section content is kind/text/optional citations, without those fields. Schema version uses integer 1 rather than earlier textual v1.0 wording. The schemas reject unknown fields with additionalProperties:false while user governance permits unknown optional fields ignored. The determinism envelope lists only advisory_packet/retrieval_set version pins, not every referenced upstream schema.
4. **Retrieval contract changes.** RetrievalSet stores exact excerpt text, which improves auditability over hashes alone, but does not require original query fingerprint/source version/excerpt length. Validator checks source membership and nonempty hash/text, not recomputed excerpt hash. CLI recomputes set-content ID and explicit mapping, which does not establish excerpt hash correctness or origin authenticity; no live retrieval/cache producer is present.
5. **Authority-binding verification is incomplete.** Packet validator compares expected strings supplied by caller and redundant envelope fields, does not resolve snapshot objects or verify evidence membership. Builder validates against its own supplied IDs. Wrapper accepts caller stop_state independently of termination, does not cross-check claim snapshots, and exceptions may prevent wrapper return. No deep immutability guarantee.
6. **Language and conflict guards remain bounded.** Builder's substring blacklist only checks block text; standalone validator/CLI do not run it. Conflict check trusts local_stop_state rather than comparing against authoritative objects; severity aggregation and unknown-state dominance not established. Explanation adapter emits generic statements and IDs rather than actual evidence-bound PQ/EC rationale; input shapes assumed final.
7. **Inertness and CI claim exceed evidence.** test_non_consumption.py is assert True; wrapper test checks Python equality for one fixture, not full-pipeline serialized bytes. The actual user test failure with subsequent default green output documents test discovery scope risk. No CI job or complete operational loop established here.
8. **Continuity failure is distinct from code failure.** Full original raw-only handoff was issued before user provided the final tree; assistant acknowledged and froze, but user reported 8c could not retrieve it. Later binding declarations and four proposed handoff gates are archived separately. A declaration of access without the actual artifact is not an evidence-bound transfer. No platform-rationale claim is certified. The historical tree is preserved exactly as supplied.

## Disposition
8b understanding-first complete; prior and newly found discrepancies remain unresolved for Codex engineering reconciliation. No canonical selection, repair, actual tests, or new lock. Next: 8c — advisory hardening continuation. Thanks to the actual tree artifact, downstream reconciliation can use recorded state instead of inferring missing files.
