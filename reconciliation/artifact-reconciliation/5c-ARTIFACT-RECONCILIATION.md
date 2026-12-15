# 5c artifact reconciliation

Source: `TrueTrace/5c. Safety, Dry-Run & Human Approval System_697ef601-3e14-8330-baf9-4243d6940454.md`.

Recovered 37 historical payload files, including two proposed diffs, full-file replacements, heredoc bodies and final handoff. Recovery version suffixes are editorial labels, not original schema versions. The initial shell wrappers are removed from extracted source bodies; original fences remain in the export. The final user tree records 41 directories and 234 files; the assistant reports all green, not independently reproduced.

## Material findings

- 5c replaces 5b Plan/Approval/Rejection contracts with Safety-prefixed schemas; no explicit migration or conformance proof. Plan hash recomputation required by 5b handoff is not demonstrated by the recovered final builders.
- Artifact IDs hash created_utc and therefore repeated builds can yield different IDs for otherwise identical inputs.
- DryRunReport builder accepts caller-supplied outcomes and eligibility; it is not an evaluator or filesystem simulation engine.
- ApprovalRequest builder computes scope digests but does not validate report eligibility, report integrity or matching snapshot IDs before construction.
- Scope digest sorts plan IDs but preserves report array ordering; missing report arrays default to empty. No general order-invariance proof.
- ApprovalRecord builder accepts caller-supplied decision, identity and stop state; no authentication or execution-time authorization proof.
- Historical shell heredoc contamination and empty/misplaced schemas caused test failures; later replacements were supplied.
- Final 5d handoff explicitly assigns evaluator/orchestration to 5d and excludes execution.

## Provenance index

| Recovery file | Opening fence line |
|---|---:|
| initial-schemas.diff | 1426 |
| initial-tests.diff | 1783 |
| validate-v1.py | 2251 |
| rejection-v1.py | 2325 |
| DryRunReportSchema_1-v1.json | 2377 |
| ApprovalRequestSchema_1-v1.json | 2496 |
| ApprovalRecordSchema_1-v1.json | 2552 |
| StopArtifactSchema_1-v1.json | 2608 |
| RejectionRecordSchema_1-v1.json | 2665 |
| PlanSchema_1-v1.json | 2712 |
| test_validate-v1.py | 2749 |
| test_validate-v2.py | 2925 |
| validate-v2.py | 3200 |
| DryRunReportSchema-v2.json | 3590 |
| ApprovalRequestSchema-v2.json | 3707 |
| StopArtifactSchema-v2.json | 3761 |
| ApprovalRecordSchema-v2.json | 3819 |
| PlanSchema-v2.json | 3909 |
| RejectionRecordSchema-v2.json | 3943 |
| test_safety_schema_validation.py | 3994 |
| test_plan_validation.py | 4064 |
| test_rejection_record.py | 4103 |
| PlanSchema-v3.json | 4468 |
| RejectionRecordSchema-v3.json | 4504 |
| validate-v3.py | 4559 |
| ids-v1.py | 4714 |
| build-v1.py | 4741 |
| test_build_min-v1.py | 4894 |
| rejection-v2.py | 5025 |
| ids-v2.py | 5165 |
| scope_lock-v1.py | 5256 |
| build-v2.py | 5306 |
| test_scope_lock_determinism.py | 5472 |
| __init__.py | 5610 |
| scope_lock-v2.py | 5738 |
| test_build_min-v2.py | 5841 |
| HANDOFF-5d.md | 6348 |


## 5c understanding-first recovery — 2026-12-15

Three significant archives preserved under `recovered_artifacts/697ef601-3e14-8330-baf9-4243d6940454/`: nine safety boundary/artifact specification steps, original charter and final handoff variants, and original final source tree (41 directories, 234 files). Scope-lock digests bind proposed actions and non-actions; safety artifacts separate plans, reports, approval requests/records, stops and rejections. Existing 37 recovered implementation payloads remain intact. Historical green-test claims not independently supported by user terminal pass output located in this review; earlier findings on incomplete plan hash recomputation, report builders versus simulation, timestamp-sensitive IDs and execution authority retained. No redesign or runtime work. Next: 5d — Safety Evaluator & Orchestration Layer.
