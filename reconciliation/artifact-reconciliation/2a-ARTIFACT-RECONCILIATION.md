# Subsystem 2a — Artifact-Level Reconciliation Record

Source conversation: `2a. Identity Resolution & Cut Logic` (`697501c1-c6a8-832d-aede-e200e8431a13`).

## Raw extraction
- Visible fenced payloads: 69.
- Path-referenced candidates include identity/cut schemas, tests, VS Code settings, ID helper stubs and partial code changes.
- Limited credential-pattern scan: zero matches in extracted fenced payload bodies.

## Standalone artifacts reconstructed
- `identity-object-schema-v1.json`
- `cut-descriptor-schema-v1.json`
- `test-identity-object-schema-v1.py`
- `test-cut-descriptor-schema-v1.py`
- `identity-resolution-locked-spec-v1.0.md` — verbatim extract of the locked spec and subsequent user-authorized IdentityScope input patch.

All files are stored under `recovered_artifacts/697501c1-c6a8-832d-aede-e200e8431a13/standalone-candidates/` with raw message IDs and source provenance in their headers.

## Core locked rules recorded
- Identity is title + release year + cut/edition.
- Subsystem 2 is a pure deterministic function; no direct probing, media I/O, extractor execution, online lookup or hidden state.
- Exported confidence is categorical: CONFIRMED, AMBIGUOUS, UNKNOWN.
- Internal stop states are distinct from exported confidence.
- Identity grouping ID is separate from identity decision closure ID.
- CutDescriptor is identity-defining; encode/container/remaster characteristics must not be mistaken for cut identity.
- Quality ranking and corrective action authority are outside Subsystem 2.
- Non-CONFIRMED identity propagates downstream gating.
- Later user patch requires stable `identity_object_id` and `cut_descriptor_id` when RESOLVED so downstream systems can derive IdentityScopeKey.

## Conflicts and version questions
1. **IdentityObject v1.0 has competing definitions:** the conversation explicitly identifies this conflict near its end. The standalone locked spec is one historical candidate, not proof that all prior schemas were reconciled.
2. **Confidence model:** earlier numerical/categorical discussion and an internal weighted confidence score coexist with the final exported categorical contract. Reconcile internal score, category mapping and schema fields before implementation recovery.
3. **Identity ID semantics:** grouping identity and decision closure are distinct; ensure schema and builder implementations reflect this separation.
4. **CutDescriptor anchor:** later discussion says CutDescriptor, not a free-form cut string, is the identity-defining anchor.
5. **Scope input patch:** user explicitly requires stable `identity_object_id` and `cut_descriptor_id` when RESOLVED. Ensure later 2b and Subsystem 4 identity-scope contracts carry these fields.

## Current canonical comparison
No application source or test suite exists in the current canonical repository. These artifacts are preserved historical candidates only.

## Remaining
- Reconcile 2a schemas and tests with 2b schema-path corrections and identity builder implementation.
- Compare 2a's final locked spec with 2b and the cross-subsystem IdentityScope patch.
- Resolve identity confidence and ID derivation versions.
- Recover original source tree to determine which payloads landed and passed.


## 2a artifact-only continuation — 2026-12-15

137 raw nodes, 127 active ancestry nodes; 97/106 visible text bodies matched Markdown by trimmed containment. Nine unmatched assistant bodies preserved in `recovered_artifacts/697501c1-c6a8-832d-aede-e200e8431a13/schema-and-markdown-discrepancy-register.md` (1e675dd); newline normalization did not resolve discrepancies. All 69 extracted fenced bodies matched raw source. Four existing code/schema candidates contain declared bodies; locked spec body matches Markdown verbatim after outer trim. 31 user messages and eight alternate-branch text messages archived (57a9606); two other off-branch nodes non-text. Two PNG attachment leads recorded; filename/asset ID search in tracked tree returned no matches, bytes unavailable in reviewed sources. Four unwrapped JSON artifacts preserved (VS Code settings and schema payloads 38,39,43). Remaining: investigate nine Markdown differences, compare competing identity schema/spec versions without resolving design, and classify remaining non-fenced assistant artifacts. No runtime work. Resume 2a.


## 2a historical artifact recovery checkpoint — 2026-12-15

Bounded continuation complete. Eighteen full historical specification-bearing assistant messages preserved in `recovered_artifacts/697501c1-c6a8-832d-aede-e200e8431a13/historical-specification-versions.md` (dd84ab0). Nine unmatched Markdown bodies investigated; whitespace normalization does not resolve differences, full raw bodies already archived. Competing IdentityObject schemas 38 and 43 compared without design resolution; discrepancy record a51ed64. Two PNG attachment leads remain unresolved because original bytes were not found in tracked sources. No original source repository recovery required; no implementation, repair or runtime tests. Next conversation: 2b, artifact recovery only. Exhaustive extraction and cross-conversation equivalence not certified.
