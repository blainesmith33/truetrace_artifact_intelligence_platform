# 9f — Governed correction pipeline reconciliation

Source: `TrueTrace/9f. AI Operator _ Library Doctor_6987edff-d5a8-8326-b150-0bf6d0cc1501.md`. 88 matched fences; 41 individually extracted historical artifacts. All matched fences archived. Heredoc bodies preserved under block-number directories retaining proposed source paths; no canonical installation.

## Findings
- FileLocationIndex schema and registry, evaluator, location index revisions, correction persistence, safety bridge, dry-run and apply runners, tests and development harness revisions recovered.
- Historical test output records schema mismatch ('files' unexpected), missing validation entrypoint, invalid approval records and subsequent 13-dot and 14-dot passing runs. Handoff acknowledges intermittent test success and missing latest tree. No independent replay or full-suite conformance.
- Final apply runner validates approval schema and decision and checks plan ID membership; approval-request binding is conditional on dry-run exposing an ID. Test fixture falls back to synthetic ID when absent. This does not establish authenticated approval, mandatory binding to exact dry-run, scope digests or recomputed plan hash. Prefix checks alone do not verify integrity.
- Location resolution and destination existence checks do not establish stable file identity at mutation time; separate checks and operations leave races. No verified transactional rollback or complete post-execution verification. Approved rename fixture is not proof of production-safe application.
- Safety bridge constructs approval eligibility directly; reconcile with earlier evaluator's UNKNOWN_PENDING and default-deny behavior. Historical claim of no design defects is not supported by these gaps.
- Dev index harness uses supplied snapshot IDs and synthetic toolchain provenance alternatives; scanning successfully does not establish authoritative snapshot continuity.
- CLI contract is proposal, not demonstrated unified CLI. No verified live media apply, quality integration or model inference in this chat.
- Historical truncated heredocs and shell contamination preserved in fence archive. Extraction only includes matched complete heredoc bodies; unmatched fragments remain in archive. Handoff excerpt preserves missing repository state gate, not a blocker to historical recovery.

## Provenance
| File | Source opening fence or excerpt line |
|---|---:|
| block-13/src/aletheia_forensis/schema/validate.py | 4631 |
| block-13/src/aletheia_forensis/schema/schemas/file_location_index.schema.json | 4631 |
| block-13/src/aletheia_forensis/evidence/location_index.py | 4631 |
| block-14/src/aletheia_forensis/safety/evaluator.py | 4981 |
| block-14/src/aletheia_forensis/schema/schemas/file_location_index.schema.json | 4981 |
| block-14/src/aletheia_forensis/evidence/location_index.py | 4981 |
| block-15/src/aletheia_forensis/schema/validate.py | 6021 |
| block-17/src/aletheia_forensis/schema/validate.py | 6239 |
| block-18/src/aletheia_forensis/schema/validate.py | 6444 |
| block-19/src/aletheia_forensis/schema/validate.py | 6658 |
| block-26/src/aletheia_forensis/tests/test_schema_validate_tripwire.py | 7011 |
| block-28/src/aletheia_forensis/evidence/file_location_index.py | 7083 |
| block-29/src/aletheia_forensis/tests/test_file_location_index.py | 7191 |
| block-32/src/aletheia_forensis/evidence/file_location_index.py | 7490 |
| block-33/src/aletheia_forensis/tests/test_file_location_index.py | 7655 |
| block-36/src/aletheia_forensis/dupe_mislabel/persist.py | 7731 |
| block-37/src/aletheia_forensis/runners/correction_plan_snapshot.py | 7815 |
| block-38/src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan_persist.py | 7845 |
| block-41/src/aletheia_forensis/safety/from_correction_plan.py | 7910 |
| block-42/src/aletheia_forensis/tests/test_safety_from_correction_plan.py | 8107 |
| block-44/src/aletheia_forensis/safety/from_correction_plan.py | 8195 |
| block-46/src/aletheia_forensis/safety/from_correction_plan.py | 8616 |
| block-48/src/aletheia_forensis/safety/from_correction_plan.py | 8956 |
| block-50/src/aletheia_forensis/safety/from_correction_plan.py | 9283 |
| block-52/src/aletheia_forensis/safety/from_correction_plan.py | 9597 |
| block-57/src/aletheia_forensis/runners/correction_dry_run.py | 9897 |
| block-58/src/aletheia_forensis/tests/test_correction_dry_run.py | 10160 |
| block-60/src/aletheia_forensis/runners/correction_apply.py | 10260 |
| block-61/src/aletheia_forensis/tests/test_correction_apply.py | 10581 |
| block-63/src/aletheia_forensis/runners/correction_apply.py | 11190 |
| block-64/src/aletheia_forensis/tests/test_correction_apply.py | 11519 |
| block-66/src/aletheia_forensis/dev_file_location_index.py | 11720 |
| block-67/src/aletheia_forensis/tests/test_dev_file_location_index.py | 11803 |
| block-70/src/aletheia_forensis/dev_file_location_index.py | 11893 |
| block-74/src/aletheia_forensis/dev_file_location_index.py | 12065 |
| block-76/src/aletheia_forensis/dev_file_location_index.py | 12403 |
| block-80/src/aletheia_forensis/dev_file_location_index.py | 12717 |
| block-81/src/aletheia_forensis/dev_file_location_index.py | 12990 |
| test_schema_validate_tripwire-standalone.py | 6966 |
| HANDOFF-9g-EXCERPT.md | 13904 |
| CLI-CONTRACT-PROPOSAL.md | 478 |
