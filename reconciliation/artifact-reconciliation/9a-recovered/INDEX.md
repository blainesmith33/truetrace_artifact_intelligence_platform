# 9a — AI Operator / Library Doctor reconciliation

Source: `TrueTrace/9a. AI Operator _ Library Doctor_697fec86-4854-8327-a849-cd8f77356e01.md`. 116 matched fenced blocks; 32 selected historical payloads; remaining blocks archived. Fragments and proposals are not complete implementations. Editorial version labels.

## Findings
- Scope schema revised to string version 1.0; shared strict schema loader expanded to operator resources. DoctorReport and OperatorRun schemas, objects, validators, BLAKE3 ID builders and tests preserved.
- Builder canonicalizes sorted inputs and findings for identity, excludes recommendation/explanation text, but returns shallow copy of original unsorted report. Identity is not full payload integrity. Validators do not independently recompute IDs, resolve references, check snapshot contents or ensure determinism arrays agree with primary fields. Authoritative=true is caller assertion.
- Final runner is a narrow callable seam, not the originally specified snapshot-bound runner. It accepts mappings, invokes arbitrary caller-supplied doctor and returns mapping with optional advisory context. No scope schema validation, output schema validation, purity enforcement, correction-plan generation or approval/execution integration. Import test cannot prove arbitrary callback purity.
- Development movie harness traverses extension-filtered files and persists policy/evidence snapshots and header-only EvidenceObjects. Revision adds streaming BLAKE3 and duplicate hash warnings. It does not identify movies, compare cuts, measure playback quality or execute corrections. Hash and stat separate; no stable-file verification; synthetic extractor hash and path-dependent policy notes. Writes evidence/config stores, not a read-only system overall.
- Final toolchain manifest ID is a dev-only proposal, with two alternative constants; no complete updated harness incorporating it is supplied. Synthetic ID is not actual toolchain provenance.
- Historical tree 60 directories/401 files, full-suite progress and later user confirmation of runner tests passing; no independent replay or exact suite count. Historical handoff precedes runner addition and must be read with later corrections.
- Historical shell commands include placeholders, troubleshooting and system install suggestions; archived as evidence, not current executable instructions.
- No original repository required for reconstruction; canonical integration and raw JSON equivalence remain pending.

## Provenance
| File | Opening fence line |
|---|---:|
| operator-tree-proposal.txt | 408 |
| doctor-schema-identity-fragment.json | 456 |
| doctor-snapshot-fragment.json | 472 |
| doctor-determinism-fragment.txt | 488 |
| doctor-input-fragment.json | 508 |
| doctor-findings-fragment.json | 533 |
| doctor-advisory-fragment.json | 556 |
| operator-run-schema-fragment.json | 870 |
| runner-signature-proposal.py | 1043 |
| scope-concept.py | 1073 |
| OperatorScopeSchema-v1.json | 1662 |
| object-v1.py | 1719 |
| validate-v1.py | 1751 |
| test_operator_scope_validation-v1.py | 1824 |
| schema-validate-v1.py | 3308 |
| OperatorScopeSchema-v2.json | 3399 |
| DoctorReportSchema_1.json | 3438 |
| OperatorRunSchema_1.json | 3562 |
| object-v2.py | 3652 |
| validate-v2.py | 3728 |
| ids.py | 3838 |
| build.py | 3867 |
| test_operator_scope_validation-v2.py | 4000 |
| test_doctor_report_determinism.py | 4055 |
| test_operator_run_binding.py | 4137 |
| test_operator_import_boundary.py | 4204 |
| dev_movies_test-v1.py | 5509 |
| dev_movies_test-v2.py | 6186 |
| HANDOFF-9b.md | 6473 |
| runner-v1.py | 6814 |
| dev-manifest-proposal-v1.py | 7003 |
| dev-manifest-proposal-v2.py | 7009 |
