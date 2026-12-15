# 9n — Reversible quarantine and physical file targeting

Source: `TrueTrace/9n. AI Operator _ Library Doctor_698d1189-7b10-8332-afe6-df5b5b266799.md`. 143 matched fences; 46 individual historical payloads. All matched fences archived in two parts. Editorial block directories; heredoc wrappers removed. Historical mutation scripts are evidence, not instructions to execute.

## Findings
- CorrectionPlan schema revisions, v1/v2 compatibility validators, builder, duplicate runner, location index runner, apply runner revisions, quarantine routing tests and progress-enabled diagnosis harness preserved.
- Historical schema version regression caused eight named test failures; later 17-dot and 23-dot passing outputs. No independent replay.
- Historical test-media move verified source absent and quarantine destination present; later diagnosis reports four files versus five. Subsequent reset/routing experiments produced nested quarantine paths and PARTIAL status due to missing source. Final routing replacement and tests supplied; successful final live rerun not established. No destructive deletion established by the move test.
- Final routing places quarantine under media_root.parent, not necessarily actual mount root. Containment checks improve routing but do not establish filesystem identity or eliminate symlink/TOCTOU races. Destination existence check followed by os.replace can overwrite a concurrently created file. No source rehash at execution, no transactional rollback, cross-device move can fail.
- Final executor validates dry-run and approval schema, decision and plan membership; request binding remains conditional. Does not enforce dry_run_only, approval_request_allowed, recompute plan hash, authenticate human identity or verify scope digests. Historical successful move is not proof of valid authorization. APPLIED can still mean all actions skipped.
- Schema v2 source_relative_path improves physical targeting but must be bound to verified location index and approved content; reconcile schema changes with historical locks.
- Quarantine routing test covers destination computation, not complete authorization or rollback. Historical manual restoration is not an implemented recovery transaction.
- Full library diagnosis initiated; progress-enabled harness replacement supplied at end. No completed full-library result in this conversation. Existing expected-code assertion compares one code per category against potentially multiple findings; large-library regression remains. Progress snippets and illustrative output are not measured throughput.
- Actual persisted artifact bytes not independently recovered. No local model inference demonstrated.

## Provenance
| File | Source opening fence line |
|---|---:|
| block-002/dev-script.py | 2107 |
| block-008/dupe_mislabel_snapshot.py | 3383 |
| block-011/dev_file_location_index.py | 3943 |
| block-013/dev-script.py | 4109 |
| block-015/dev-script.py | 4278 |
| block-016/dev-script.py | 4471 |
| block-017/dev-script.py | 4530 |
| block-018/dev-script.py | 4644 |
| block-019/dev-script.py | 4818 |
| block-020/correction_plan.schema.json | 4968 |
| block-021/correction_plan.py | 5214 |
| block-022/dupe_mislabel_snapshot.py | 5415 |
| block-023/correction_apply.py | 5786 |
| block-025/dev-script.py | 6176 |
| block-026/correction_plan_v2.schema.json | 6336 |
| block-027/validate.py | 6483 |
| block-029/validate.py | 6606 |
| block-030/correction_plan_v2.schema.json | 6671 |
| block-031/dev-script.py | 6810 |
| block-033/validate.py | 6888 |
| block-035/correction_apply.py | 7076 |
| block-037/validate.py | 7501 |
| block-038/correction_plan_v1.schema.json | 8034 |
| block-039/dev-script.py | 8274 |
| block-040/dev-script.py | 8448 |
| block-042/correction_apply.py | 8665 |
| block-043/dev-script.py | 9047 |
| block-044/dev-script.py | 9226 |
| block-045/dev-script.py | 9410 |
| block-046/dev-script.py | 9629 |
| block-047/dupe_mislabel_snapshot.py | 9855 |
| block-049/dev-script.py | 10263 |
| block-050/dev-script.py | 10478 |
| block-052/dev-script.py | 10707 |
| block-054/dev-script.py | 10906 |
| block-055/dev-script.py | 11096 |
| block-056/dev-script.py | 11240 |
| block-057/dev-script.py | 11405 |
| block-059/dev-script.py | 11670 |
| block-068/dev-script.py | 12835 |
| block-072/correction_apply.py | 13189 |
| block-074/correction_apply.py | 14157 |
| block-075/test_correction_apply_quarantine_routing.py | 14599 |
| block-135/dev-script.py | 15940 |
| block-139/dev_diagnosis_test.py | 16841 |
| block-066/correction_apply.py | 12416 |
