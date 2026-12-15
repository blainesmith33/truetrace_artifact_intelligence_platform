# Subsystem 4b — Artifact-Level Reconciliation Record

Source: `4b. Duplicate & Mislabel Detection` (`697e876d-4aa0-8331-bfcc-5b5d3257f764`).

## Raw extraction
- Visible fenced payloads: 88.
- Standalone historical artifacts reconstructed: 20, under the source conversation's `standalone-candidates/` directory.
- Limited credential-pattern scan: zero matches in extracted fenced payload bodies.

## Recovered artifact families
- DuplicateCluster implementation and tests.
- IdentityScope and MislabelObject, including multiple MislabelObject and IdentityScope revisions.
- CorrectionPlan, including multiple full replacements.
- Canonical serialization and BLAKE3 ID helpers.
- Strict validator.
- JSON Schemas for DuplicateObject, MislabelObject, DuplicateCluster and CorrectionPlan.
- DuplicateObject implementation and tests.
- CorrectionPlan tests.

## Significant contract and integration issues
1. IdentityScope is shared with Subsystem 2 and must use the stable identity/cut scope inputs; descriptive labels are not authoritative scope keys.
2. Mislabel classification is constrained: non-resolved identity or insufficient parse confidence yields UNKNOWN; MISLABEL requires affirmative contradiction; NOT_MISLABEL requires exact match.
3. CorrectionPlan is proposal-only/dry-run and remains approval-gated, reversible and non-destructive.
4. CorrectionPlan schema and builder shape changed; one historical version emitted an extra `collision_check.type` field that the schema rejected. Later replacement aligns emitted fields with the schema.
5. DuplicateCluster and CorrectionPlan APIs drift between class-style and builder-function forms. Later test and import corrections favor `build_duplicate_clusters` and `build_correction_plan`.
6. Schema loading requires `dupe_mislabel.schemas` to be an importable package for `importlib.resources`.
7. DuplicateCluster, MislabelObject and CorrectionPlan each have separate schema contracts and deterministic IDs. Do not collapse them into one generic record.
8. Multiple full replacements are preserved; chronological order and test compatibility must be reconciled before selecting a final implementation.

## Current canonical comparison
No application source or tests exist in the current TrueTrace repository. These files are historical candidates only.

## Remaining
- Compare 4b schema and implementation payloads against 4c hardening and subsequent Subsystem 5 authorization contracts.
- Recover missing full test files and resolve API/version lineage.
- Reconcile physical occurrence identity with content identity and identity scope.
- Reproduce tests in original source environment.


## 4b governance-first recovery checkpoint — 2026-12-15

54/54 visible messages matched Markdown; 88/88 fenced bodies matched raw by containment. Twenty existing candidates located, individual equivalence not certified (batch tool limit). Fifteen additional archival files: twelve user messages in evidence archive, three governing handoffs/specifications, ten source/test files and payload provenance index. Historical discrepancies retained. No implementation, canonical selection or runtime testing. Bounded governance-first continuation complete; next 4c.
