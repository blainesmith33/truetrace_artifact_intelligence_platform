# Canonical reconstruction — Phase 1: foundational serialization and identifiers

Date: 2026-12-15. Status: **candidate implementation committed; independent test execution pending**.

## Scope and provenance

This is the first *new* canonical candidate code slice after complete targeted recovery of 48 conversations. The historical files remain unchanged. The implementation is intentionally restricted to stable canonical JSON and BLAKE3 primitives; it does not claim to implement the whole Evidence Engine or any other subsystem.

Historical sources:
- `recovered_artifacts/69793642-8adc-8326-82e6-56d4e22431c8/standalone-candidates/canonical-json-v1.py`, original 1b payload 86, raw message `56fc60d5-2242-4c36-802d-dced022c5854`.
- `recovered_artifacts/69793642-8adc-8326-82e6-56d4e22431c8/standalone-candidates/ids-primitives-v1.py`, original 1b payload 35, raw message `302b34b4-18eb-4ea3-be0e-bc28a287509b`.
- `reconciliation/artifact-reconciliation/1a-ARTIFACT-RECONCILIATION.md`, `1b-ARTIFACT-RECONCILIATION.md`, and `1c-ARTIFACT-RECONCILIATION.md`.
- `reconciliation/artifact-reconciliation/5e-recovered/LOCKED-DECLARATION.md`, a **historical** governance lock, not independent proof of conformance.

## Decisions

**P1-001 — Canonical JSON:** Keep the 1b definition: sorted keys, compact separators, ensure_ascii=False, UTF-8 bytes, recursive rejection of nonfinite numbers and nonstring mapping keys. No RFC 8785 reinterpretation. State: candidate adopted for reconstruction, not runtime-verified.

**P1-002 — BLAKE3:** Keep `blake3:<64 lowercase hex>` as the public identifier, hash exact file bytes, and keep historical newline-delimited domain prefixes for PolicySnapshot:v1, ExtractorConfig:v1 and ExtractorManifest:v1. The intended implementation uses the real `blake3` package, never a SHA substitute. State: candidate adopted, tests pending.

**P1-003 — Package layout:** Preserve `aletheia_forensis.util.canonical_json` and `aletheia_forensis.ids.primitives` from 1b. The historical `util/` vs `utils/` disagreement remains unresolved for future integrations; no compatibility alias is assumed.

**P1-004 — Minimal hardening:** Reject nonpositive file-hash chunk sizes and duplicate relative manifest paths. These input-rejection additions prevent ambiguous/nonterminating behavior; they are proposed reconstruction safeguards and must be reviewed for governance compatibility before declaring Core v1.0 conformant.

## Conflicts deliberately not resolved

**P1-005 — EvidenceObject identity:** The 1c package implementation imports an absent `blake3_hex` and produces an unprefixed object identifier; 1b primitives expose `blake3_id` returning a prefixed identifier. Meanwhile the preserved 1c EvidenceObject schema accepts *only unprefixed* 64-character values, while the later EvidenceGap schema and 1b hash functions use `blake3:` prefixes. The corrected-IDs test in 1c still passes bare test input hashes. The records do not establish a complete validated final version. **Do not promote any EvidenceObject implementation/schema yet.** Determine a versioned decision from later governance and tests first.

**P1-006 — Snapshot/persistence:** The recovered EvidenceSnapshot v1 code contains a strict write-once timestamp policy. ToolchainManifest historical persistence has a distinct timestamp collision defect. Neither is merged into this phase. File locking, schema registration and storage paths remain unimplemented.

**P1-007 — Safety:** Subsystem 5e's final evaluator is IDs-only and emits a `NOOP_PLACEHOLDER` dry run with `UNKNOWN_PENDING`, never an executable step or approval. The claimed historical lock does not authorize mutation. Future adapters must remain fail closed.

## Verification and delivery

Unit tests were added at `tests/test_foundation_primitives.py`. Execute in an isolated Python environment with `python -m pip install -e '.[test]'` and `python -m pytest -q` against the branch before promoting a verified status. No installation, test pass, original artifact equivalence, production behavior or complete runtime is asserted at commit time.

Next slice: reconcile 1c EvidenceObject/EvidenceGap schema/id conventions, then rebuild immutable persistence and the EvidenceSnapshot implementation with explicit tests. Keep source-version lineage and all unresolved contract decisions documented.
