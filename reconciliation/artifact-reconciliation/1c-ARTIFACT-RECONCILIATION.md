# Subsystem 1c — Artifact-Level Reconciliation Record

Source conversation: `1c. Evidence & Fingerprinting Engine` (`697e207d-a7ec-8331-aa1e-dbd5619a19d1`).

## Raw extraction
- Visible fenced payloads: 62.
- Payloads with file/path references: 13 candidate blocks (including patches and snippets).
- Limited credential-pattern scan: zero matches in extracted fenced payload bodies.

## Standalone historical artifacts recovered
Files are under `recovered_artifacts/697e207d-a7ec-8331-aa1e-dbd5619a19d1/standalone-candidates/`.

| Artifact | Historical target | Interpretation |
|---|---|---|
| `dev-smoke-v1.py` | `src/aletheia_forensis/dev_smoke.py` | Integrated smoke runner |
| `evidence-object-schema-v1.json` | EvidenceObject schema | Earlier schema example |
| `evidence-object-legacy-layout-v1.py` | `subsystem1/evidence_object.py` | Earlier package/layout implementation |
| `evidence-object-v2.py` | `src/aletheia_forensis/evidence/object.py` | Later package-layout implementation |
| `evidence-object-schema-v2.json` | `src/aletheia_forensis/schema/schemas/evidence_object.schema.json` | Later schema version |
| `test-evidence-object-v1.py` | EvidenceObject tests | Initial test payload |
| `test-evidence-object-corrected-ids.py` | EvidenceObject tests | Corrected BLAKE3-prefixed ID expectations |
| `test-evidence-object-v2.py` | EvidenceObject tests | Later test payload |
| `schema-validator-v1.py` | `src/aletheia_forensis/schema/validate.py` | Validator/dispatcher replacement |
| `evidence-gap-schema-v1.json` | EvidenceGap schema | Complete schema payload |
| `evidence-gap-v1.py` | `src/aletheia_forensis/evidence/gap.py` | EvidenceGap implementation |
| `identity-readme-scope-stub.md` | `src/aletheia_forensis/identity/README.md` | Subsystem 2 handoff/scope stub |

Each file includes the raw message ID and payload ordinal in its header.

## Conflicts and version evolution
1. **Package layout:** an earlier `subsystem1/evidence_object.py` path is followed by the `src/aletheia_forensis/evidence/object.py` package layout. Preserve both.
2. **Hash helper naming:** code initially imports `blake3_hex`; subsequent correction maps the available helper `blake3_id` to that alias. This is a real integration dependency, not cosmetic.
3. **Identifier schema patterns:** an earlier EvidenceObject schema expects bare 64-character hex; later correction requires the `blake3:` prefix. The corrected schema/test variants must not be merged with the earlier version without a schema/version decision.
4. **Schema location:** both `schema/schemas/` and adjacent/alternate schema paths appear in the discussion. The validator's actual resource-loading path must be reconciled with the original tree.
5. **EvidenceObject implementation:** legacy layout and package-layout implementations are separate versions; only the latter matches the later package organization described in this conversation.
6. **Completion claim:** the conversation declares Subsystem 1 complete after a smoke test handoff. This is historical; current source and reproducible test execution are absent from the canonical repository.

## Current canonical comparison
No application source or tests exist in the current canonical repository tree. Therefore all recovered files remain historical candidates and cannot be declared present in the current implementation.

## Remaining
- Compare all versions against later Subsystem 1/3 conversations and raw JSON payloads.
- Recover the actual working tree and determine which schema, validator, module and test versions landed.
- Verify the smoke runner and tests in the original environment.
- Reconcile exact schema path and BLAKE3 identifier format before promoting a canonical version.


## 1c artifact-only continuation — 2026-12-15

81 raw nodes, 79 active ancestry nodes; 66/66 visible active text bodies matched Markdown by trimmed containment. All 62 existing fenced extraction bodies matched raw message by trimmed containment. Two alternate-branch text nodes (user db7631c3-4e09-4f4b-9b3e-c8202c9b93fa and assistant 9d36fa6a-edb3-42fd-b058-76c9cdf34b53) contain EvidenceObject source and were preserved. No active attachment metadata/non-string parts detected. Twelve existing standalone candidates located. Eight additional user source files preserved under `recovered_artifacts/697e207d-a7ec-8331-aa1e-dbd5619a19d1/user-source/`; eighteen user messages archived (4b17957); sixteen additional fenced variants, alternate branch and chronological register archived (2340975). Remaining: reconcile exact bodies of existing standalone candidates and classify additional user source inspection excerpts and schema variants. No original repository required, no runtime reconstruction or execution. Resume 1c.


## Historical artifact recovery checkpoint — 2026-12-15

Bounded 1c continuation completed: twelve existing candidate bodies matched their declared raw payloads; two inspected user source files (PolicySnapshot and EvidenceSnapshot) separated from message ad313ef9-dddf-46ae-8fb9-f8b72b2f349f, original combined message retained. Four historical JSON Schema bodies (payloads 9, 22, 44, 59) preserved without archival prose headers; payload 57 is a pattern fragment. Candidate and schema register: `recovered_artifacts/697e207d-a7ec-8331-aa1e-dbd5619a19d1/candidate-and-schema-reconciliation.md` (6c3a1b3). No canonical implementation selection, schema validation execution or runtime tests. Next conversation: 2a, artifact recovery only. Exhaustive extraction and cross-conversation version equivalence not certified.
