# Subsystem 4c — Artifact-Level Reconciliation Record

Source: `4c. Duplicate & Mislabel Detection` (`697ea1da-4474-832c-a044-cb245432709f`).

## Raw extraction
- Visible fenced payloads: 62.
- Nine standalone historical test artifacts reconstructed with source message provenance.
- Limited credential-pattern scan: zero matches in extracted fenced payload bodies.

## Recovered hardening tests
- Required schema fields.
- CorrectionPlan item ID derivation and stable ordering.
- Determinism under shuffled input order.
- Tier 3 duplicate/mislabel hardening.
- Negative hard-failure behavior.
- Fuzzer-lite invariant checks.
- Requirements/stop-state behavior.
- End-to-end duplicate/mislabel integration pipeline.

## Historical defects and fixes
1. A test filename was accidentally created with a double `.py.py` extension and then renamed.
2. Tier 3 tests initially used a descriptive scope string; the correction requires a BLAKE3 identity_scope_key.
3. Some tests imported class-style APIs that the implementation did not export; later corrections align them to builder functions.
4. Test helper IDs initially generated non-hex characters, while schema correctly required `blake3:[0-9a-f]{64}`; test fixtures were corrected.
5. Determinism shuffle and fuzzer-lite tests were added to detect ordering and graph-invariant regressions.
6. Schema-required-field tests were added to ensure schemas cannot be weakened silently.

## Current canonical comparison
No application source or test suite exists in the current TrueTrace repository. These tests have not been executed here.

## Remaining
- Reconcile 4c test expectations with final 4b builder/schema versions and Subsystem 5 correction approval contracts.
- Determine which test versions passed in the original environment and under which exact source commit.
- Recover original source and rerun the suite.


## 4c understanding-first recovery — 2026-12-15

Recovered six significant historical artifacts under `recovered_artifacts/697ea1da-4474-832c-a044-cb245432709f/`: incoming locked handoff, formal sealing notice, user-supplied implementation/test source, historical test results, source tree and final scope lock. Subsystem 4 converts evidence, resolved identity and constrained quality inputs into duplicate/mislabel findings and non-destructive correction proposals; execution authority remains with Subsystem 5. Original terminal evidence records 42 passed, 66 deselected in 0.50s. Historical completion and sealing are not current runtime certification. Understanding-first recovery complete; exhaustive comparison deferred to Codex per user direction. Next: 5a — Safety, Dry-Run & Human Approval.
