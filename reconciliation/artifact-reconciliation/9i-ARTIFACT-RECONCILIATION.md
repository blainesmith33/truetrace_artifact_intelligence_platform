# 9i — Persistence invariants and correction pipeline reconciliation

Source: `TrueTrace/9i. AI Operator _ Library Doctor_698bbd17-9fe0-8328-9a1c-8c1ccb6c8924.md`. 270 matched fences; 66 individually extracted historical payloads. All matched fences archived in three parts. Editorial block directories; heredoc wrappers removed.

## Findings
- Filename invariant test asserts underscore filename, absence of colon and unchanged canonical JSON ID using a stub object. Historical full pytest progress reaches 100%; no independent replay. Stub does not prove real object integrity or concurrent persistence.
- Duplicate snapshot runner revisions, correction persistence/load, dry-run runner, safety bridge, validators, schema loader and atomic JSON utilities recovered.
- Historical repeated placeholder commands caused shell failures; retained as evidence, not runnable instructions. Import errors and truncated heredocs also preserved.
- Actual EvidenceObject schema_version reported as 1.0, object_type EvidenceObject, file_hash authoritative, file_id and path null. Objects sharded beneath objects/blake3/bl/. Earlier flat glob and incorrect schema filters missed evidence. Final block 260 reintroduces flat glob despite earlier recursive correction. Handoff identifies unresolved discovery defect.
- Final runner uses probable-object field heuristic, silently skips invalid JSON, does not verify artifact hashes or full schemas, and emits dummy zero target when fewer than two objects or no duplicate groups. Missing evidence is not proof of no duplicates.
- Identical file hashes used as both duplicate endpoints and redundant targets cannot distinguish physical copies. First-group choice depends on unsorted discovery order. Policy compatibility hardcoded true; no quality-based selection. No verified mislabel detection.
- Safety bridge block 248 marks actions reversible without checking, skips malformed items, substitutes plan ID for missing upstream IDs, sets RESOLVED and derives approval eligibility from flags rather than real simulation. Historical dummy plan blocked approval because dry_run_only true, not demonstrated target verification.
- Historical correction plans and dry-run reports persisted after manual intervention; no real actionable correction or approved execution established. Actual artifact bytes not reconstructed from partial outputs.
- Handoff explicitly leaves original charter, identity/cut dependency and path resolution unresolved. Historical lock assertions not independently ratified.

## Provenance
| File | Source opening fence or excerpt line |
|---|---:|
| block-003/test_quality_persist.py | 1283 |
| block-008/dev-script.py | 1693 |
| block-012/CHECKPOINT.txt | 1871 |
| block-042/dupe_mislabel_snapshot.py | 5362 |
| block-044/dupe_mislabel_snapshot.py | 5637 |
| block-046/dupe_mislabel_snapshot.py | 5868 |
| block-048/dev-script.py | 6250 |
| block-049/dev-script.py | 6277 |
| block-051/dev-script.py | 6390 |
| block-059/dev-script.py | 6578 |
| block-061/dev-script.py | 6672 |
| block-064/dupe_mislabel_snapshot.py | 6796 |
| block-065/dupe_mislabel_snapshot.py | 7055 |
| block-066/dev-script.py | 7159 |
| block-067/dupe_mislabel_snapshot.py | 7250 |
| block-068/dev-script.py | 7367 |
| block-069/dupe_mislabel_snapshot.py | 7487 |
| block-070/dev-script.py | 7626 |
| block-074/dupe_mislabel_snapshot.py | 7749 |
| block-075/dev-script.py | 7889 |
| block-079/dev-script.py | 8015 |
| block-081/dev-script.py | 8053 |
| block-082/dupe_mislabel_snapshot.py | 8212 |
| block-089/dupe_mislabel_snapshot.py | 8484 |
| block-104/dupe_mislabel_snapshot.py | 8794 |
| block-110/dupe_mislabel_snapshot.py | 9009 |
| block-112/dev-script.py | 9220 |
| block-116/dev-script.py | 9339 |
| block-118/dev-script.py | 9429 |
| block-123/dev-script.py | 9582 |
| block-126/dev-script.py | 9630 |
| block-147/dev-script.py | 10073 |
| block-148/dev-script.py | 10162 |
| block-151/dev-script.py | 10216 |
| block-153/dev-script.py | 10343 |
| block-157/dev-script.py | 10472 |
| block-161/correction_dry_run.py | 10655 |
| block-165/correction_plan_snapshot.py | 10836 |
| block-171/correction_plan_snapshot.py | 10999 |
| block-176/from_correction_plan.py | 11164 |
| block-182/validate.py | 11340 |
| block-186/validate.py | 11487 |
| block-191/json_io.py | 11634 |
| block-197/correction_dry_run.py | 11803 |
| block-203/from_correction_plan.py | 11978 |
| block-208/from_correction_plan.py | 12118 |
| block-211/from_correction_plan.py | 12247 |
| block-215/from_correction_plan.py | 12383 |
| block-221/from_correction_plan.py | 12529 |
| block-229/from_correction_plan.py | 12754 |
| block-230/correction_dry_run.py | 12814 |
| block-238/from_correction_plan.py | 13157 |
| block-240/from_correction_plan.py | 13251 |
| block-242/atomic_write.py | 13316 |
| block-244/schemas.py | 13386 |
| block-245/validate.py | 13422 |
| block-246/__init__.py | 13474 |
| block-248/from_correction_plan.py | 13742 |
| block-250/schemas.py | 13917 |
| block-252/correction_dry_run.py | 14004 |
| block-259/dev-script.py | 14270 |
| block-260/dupe_mislabel_snapshot.py | 14418 |
| block-262/dev-script.py | 14622 |
| block-42/dupe_mislabel_snapshot.py | 5362 |
| block-64/dupe_mislabel_snapshot.py | 6796 |
| HANDOFF-9j.md | 15418 |
