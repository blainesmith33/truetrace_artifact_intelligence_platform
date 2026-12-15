# Subsystem 5 — consolidated reconciliation

## Subsystem 5 consolidated recovery — 2026-12-14

All five active-branch Markdown conversations have undergone targeted artifact recovery. Current tree inventory: 107 recovery-directory files plus 3 standalone reports (110 files). Counts include indexes, excerpts and duplicate report text, not unique executable artifacts. Historical versions remain separate; no canonical runtime is established.

5a specifies plan hashing, evidence binding and execution-time re-verification; 5b supplies core schema/validator variants; 5c introduces safety builders and scope locks; 5d repairs timestamp-dependent IDs and exposes schema/evaluator mismatches; 5e aligns report shape, normalizes upstream IDs and freezes explicit NOOP_PLACEHOLDER semantics. The final evaluator validates an IDs-only plan, compares snapshot identifiers and emits UNKNOWN_PENDING with approval_request_allowed=false and no ApprovalRequest. It does not resolve upstream actions, simulate actual operations, authenticate approval or enforce execution-time validity.

Historical 5e terminal output indicates 25 safety tests and a completed full-suite run; the historical completion declaration records 41 directories / 246 files and Core v1.0 LOCKED (2026-02-01). No independent runtime replay, exact full-suite count or historical Git tag is established.

The user clarified that no original repository exists to recover. Reconstruction proceeds from preserved exports and recovered payloads; absence of an original repository is not a blocker to reconstruction. A coherent source tree, dependency integration, raw JSON equivalence and reproducible tests remain outstanding. Historical locks are preserved as historical governance, not newly ratified.



## Inventory

| Conversation | Recovery files | Separate reports |
|---|---:|---:|
| 5a | 1 | 0 |
| 5b | 21 | 0 |
| 5c | 38 | 1 |
| 5d | 33 | 1 |
| 5e | 14 | 1 |

## File ledger (Git blob identities)

| Path | Git blob SHA |
|---|---|
| `reconciliation/artifact-reconciliation/5a-recovered/SAFETY-SPECIFICATION-EXCERPTS.md` | `e2d410d5181b20d924e3a2aff9e6f283fbcebcdf` |
| `reconciliation/artifact-reconciliation/5b-recovered/ApprovalRecordSchema_1-v1.json` | `2111a1e585aab8235e84fc2e0a2a67a67870a512` |
| `reconciliation/artifact-reconciliation/5b-recovered/ApprovalRecordSchema_1-v2.json` | `0a484169e05686a89957b46f143f3a9a4e43b222` |
| `reconciliation/artifact-reconciliation/5b-recovered/ApprovalRecordSchema_2-v1.json` | `d4a6a0d77cd03f76cbc3e471dd7f3100823bb0b3` |
| `reconciliation/artifact-reconciliation/5b-recovered/INDEX.md` | `fa30cc364ba85c832d4e7b93cbc72d747ce7037a` |
| `reconciliation/artifact-reconciliation/5b-recovered/PATCHES-AND-HANDOFF.md` | `1eff8534a9ad66785c8049872fbc96a7beb5bfcc` |
| `reconciliation/artifact-reconciliation/5b-recovered/PlanSchema_1-v1.json` | `a9ac133d5f7c0516cb16e4b2fabdee8f563f5de5` |
| `reconciliation/artifact-reconciliation/5b-recovered/PlanSchema_2-v1.json` | `1c3662d43d6a491c43bc04b4e7ade0de3f8733dc` |
| `reconciliation/artifact-reconciliation/5b-recovered/PlanSchema_2-v2.json` | `510a5e0543cf8bc5eb76f4ed7f6f30ad0e6b31b7` |
| `reconciliation/artifact-reconciliation/5b-recovered/RejectionRecordSchema_1-v1.json` | `3eca25c64200ab96ab6580877f8339bc554d7e85` |
| `reconciliation/artifact-reconciliation/5b-recovered/RejectionRecordSchema_1-v2.json` | `8ba03bdc02306ceb90611115417418741e865adb` |
| `reconciliation/artifact-reconciliation/5b-recovered/RejectionRecordSchema_2-v1.json` | `64592862c32d03c2e679866a5aea654ebe237590` |
| `reconciliation/artifact-reconciliation/5b-recovered/__init__-v1.py` | `c14b24dabf76d6b676259350374047075af72518` |
| `reconciliation/artifact-reconciliation/5b-recovered/__init__-v2.py` | `f6e99bc308604a482f4ed33b841f9a71095677bf` |
| `reconciliation/artifact-reconciliation/5b-recovered/rejection-v1.py` | `553dd5f7e082e925e7c0db13337618d7a14c9868` |
| `reconciliation/artifact-reconciliation/5b-recovered/test_safety_core_model-v1.py` | `ed02ebd5c2d1acb2e40b77d0192b69a12d37b6a1` |
| `reconciliation/artifact-reconciliation/5b-recovered/test_safety_plan_schema_v2-v1.py` | `4dea5eaf4c2c390899d9958fed8f03b3ded5f957` |
| `reconciliation/artifact-reconciliation/5b-recovered/test_safety_plan_schema_v2-v2.py` | `c8b0f114dcaa6e12252a2f0e7c5b8a32d4df9ed5` |
| `reconciliation/artifact-reconciliation/5b-recovered/test_safety_rejection_record_schema-v1.py` | `5ac8bd4737454cfc1d4f21b020f2d0d07fb870db` |
| `reconciliation/artifact-reconciliation/5b-recovered/validate-v1.py` | `9d3480fe91cb3d8f6e6af3929729bf397dc15946` |
| `reconciliation/artifact-reconciliation/5b-recovered/validate-v2.py` | `18c230ff0fef35060a92a5f164c897aa02e5ca6b` |
| `reconciliation/artifact-reconciliation/5b-recovered/validate-v3.py` | `1046428a8faf7b759b36b9d7f9e8972838767b04` |
| `reconciliation/artifact-reconciliation/5c-recovered/ApprovalRecordSchema-v2.json` | `308cfeb4027489f5e06954d0efede73fb4b40965` |
| `reconciliation/artifact-reconciliation/5c-recovered/ApprovalRecordSchema_1-v1.json` | `308cfeb4027489f5e06954d0efede73fb4b40965` |
| `reconciliation/artifact-reconciliation/5c-recovered/ApprovalRequestSchema-v2.json` | `64279f14a4761deef5af26f504ab1881b9e5cc85` |
| `reconciliation/artifact-reconciliation/5c-recovered/ApprovalRequestSchema_1-v1.json` | `64279f14a4761deef5af26f504ab1881b9e5cc85` |
| `reconciliation/artifact-reconciliation/5c-recovered/DryRunReportSchema-v2.json` | `916c571e53c95e2cd0dc08620e2ca074d16467b0` |
| `reconciliation/artifact-reconciliation/5c-recovered/DryRunReportSchema_1-v1.json` | `916c571e53c95e2cd0dc08620e2ca074d16467b0` |
| `reconciliation/artifact-reconciliation/5c-recovered/HANDOFF-5d.md` | `90e35fc10091d109d39da103352012abc7dec049` |
| `reconciliation/artifact-reconciliation/5c-recovered/INDEX.md` | `d0627c54ebcdb28bf62ce9340133f200d0471b4e` |
| `reconciliation/artifact-reconciliation/5c-recovered/PlanSchema-v2.json` | `b6824ee5250a55b7d98b973e51ba215771633932` |
| `reconciliation/artifact-reconciliation/5c-recovered/PlanSchema-v3.json` | `b6824ee5250a55b7d98b973e51ba215771633932` |
| `reconciliation/artifact-reconciliation/5c-recovered/PlanSchema_1-v1.json` | `aa69f7836c8df593c6381a83c80489e4b99705f1` |
| `reconciliation/artifact-reconciliation/5c-recovered/RejectionRecordSchema-v2.json` | `74d2f50cc72f11c41193b238e869b547a69d3b72` |
| `reconciliation/artifact-reconciliation/5c-recovered/RejectionRecordSchema-v3.json` | `74d2f50cc72f11c41193b238e869b547a69d3b72` |
| `reconciliation/artifact-reconciliation/5c-recovered/RejectionRecordSchema_1-v1.json` | `c9a9c41997237e3cf3cdede8c75a0894d7c20e1d` |
| `reconciliation/artifact-reconciliation/5c-recovered/StopArtifactSchema-v2.json` | `5552de9a0d5defda85fdfafd4d6fb096c609b8e5` |
| `reconciliation/artifact-reconciliation/5c-recovered/StopArtifactSchema_1-v1.json` | `5552de9a0d5defda85fdfafd4d6fb096c609b8e5` |
| `reconciliation/artifact-reconciliation/5c-recovered/__init__.py` | `82b588129e1a4dd7c3205b59cf223ba2d01df143` |
| `reconciliation/artifact-reconciliation/5c-recovered/build-v1.py` | `79aa18cd6cad525ee5d77b5105ad5f9826429e4c` |
| `reconciliation/artifact-reconciliation/5c-recovered/build-v2.py` | `6e11148cf2841700e6479d265b8da05ea0e5ea71` |
| `reconciliation/artifact-reconciliation/5c-recovered/ids-v1.py` | `c6d4a41a285dcdf992eb6e70563fefaa5a3f98b7` |
| `reconciliation/artifact-reconciliation/5c-recovered/ids-v2.py` | `623c06536a5d9aac82f663b005ce715fad2512ab` |
| `reconciliation/artifact-reconciliation/5c-recovered/initial-schemas.diff` | `bd499abd2deeec08a6f2091dd1c91074fe0300a1` |
| `reconciliation/artifact-reconciliation/5c-recovered/initial-tests.diff` | `102d9a6ae3d092787be9638f2f0301c9a5b7a93d` |
| `reconciliation/artifact-reconciliation/5c-recovered/rejection-v1.py` | `0c8eadf0c19c076cfa29115e42a702786c3cce7f` |
| `reconciliation/artifact-reconciliation/5c-recovered/rejection-v2.py` | `6c0f6bde3d474f2e69ac79f0267bb62c111088ee` |
| `reconciliation/artifact-reconciliation/5c-recovered/scope_lock-v1.py` | `9ccbab21e18100ec8af533099de1b91afd441d0e` |
| `reconciliation/artifact-reconciliation/5c-recovered/scope_lock-v2.py` | `88105578522a203623795599280de228285e7190` |
| `reconciliation/artifact-reconciliation/5c-recovered/test_build_min-v1.py` | `e8973a8d7f4fc40d2e0186b7031d42387ea9ba8e` |
| `reconciliation/artifact-reconciliation/5c-recovered/test_build_min-v2.py` | `3f42b28904b1048008c435d9a35f826331ae1a15` |
| `reconciliation/artifact-reconciliation/5c-recovered/test_plan_validation.py` | `e7a0d45a5ea09b0b4e33adc1099dfa432bac5a6e` |
| `reconciliation/artifact-reconciliation/5c-recovered/test_rejection_record.py` | `aa7a626ca6bebd21f7bd888aa1ca59d9438bebab` |
| `reconciliation/artifact-reconciliation/5c-recovered/test_safety_schema_validation.py` | `f2e3a73130e675d0f0c9a95bf05c2520eb1a68db` |
| `reconciliation/artifact-reconciliation/5c-recovered/test_scope_lock_determinism.py` | `d7d93b37e04f622815e643fef6bff99e14b7b27c` |
| `reconciliation/artifact-reconciliation/5c-recovered/test_validate-v1.py` | `e2c6852d06aa2e3a983d0caa2864b07aba0c0792` |
| `reconciliation/artifact-reconciliation/5c-recovered/test_validate-v2.py` | `130064d7b937cd9545e951549ed8266294991654` |
| `reconciliation/artifact-reconciliation/5c-recovered/validate-v1.py` | `b9781c62177d431caab00d1d32bdf4a17536fa30` |
| `reconciliation/artifact-reconciliation/5c-recovered/validate-v2.py` | `cc29429bad52a39a83b16ee1590cb6e9b59e00d8` |
| `reconciliation/artifact-reconciliation/5c-recovered/validate-v3.py` | `bb829c23abc867f43722d101c9e9de8586332cf1` |
| `reconciliation/artifact-reconciliation/5d-recovered/HANDOFF-5e.md` | `15df1eb8d72e520efe1d052f4e0d9a63b9cb33a4` |
| `reconciliation/artifact-reconciliation/5d-recovered/INDEX.md` | `8640372dec72dc620473d9b00a17529ad4df5705` |
| `reconciliation/artifact-reconciliation/5d-recovered/build-v1.py` | `a5444e2dda91fbf24560f7bbfc7a3a2b93579a12` |
| `reconciliation/artifact-reconciliation/5d-recovered/build-v2.py` | `eb7171e474e62fa06a9e8f7b4d4d49ce58175c43` |
| `reconciliation/artifact-reconciliation/5d-recovered/evaluator-v1.py` | `b294799860800021d82731b108d7e96e2fca76b4` |
| `reconciliation/artifact-reconciliation/5d-recovered/evaluator-v2.py` | `d335be1072ff918b80af5d05b52907676c34c633` |
| `reconciliation/artifact-reconciliation/5d-recovered/evaluator-v3.py` | `4d0da60cb6a40a89e8ce62ddfee4a1a302115b43` |
| `reconciliation/artifact-reconciliation/5d-recovered/evaluator-v4.py` | `07468c40b9280ef8cbc38dcce33385aa25baceea` |
| `reconciliation/artifact-reconciliation/5d-recovered/evaluator-v5.py` | `ad57a95e019c68ed234eba0ac3f750d8453848c3` |
| `reconciliation/artifact-reconciliation/5d-recovered/evaluator-v6.py` | `5f0d633eae96c4292314801cbd80290de1e47c08` |
| `reconciliation/artifact-reconciliation/5d-recovered/evaluator_types-v1.py` | `4317f471cf18f0ca742025d296d84815495f86d2` |
| `reconciliation/artifact-reconciliation/5d-recovered/evaluator_types-v2.py` | `0c291934b0599f3cbaa29ce6c1cf058fb670178a` |
| `reconciliation/artifact-reconciliation/5d-recovered/rejection-v1.py` | `51380d4cb94bc9c09be25ef66337285407c92d7f` |
| `reconciliation/artifact-reconciliation/5d-recovered/rejection-v2.py` | `e7635a5b52a792abfd842663dd330030fa268768` |
| `reconciliation/artifact-reconciliation/5d-recovered/rejection-v3.py` | `8bce8d5cc55851656e962c394804145d8ea1996f` |
| `reconciliation/artifact-reconciliation/5d-recovered/scope_lock-v1.py` | `50ea76250b61c82f0e748ee1326864a0cb647629` |
| `reconciliation/artifact-reconciliation/5d-recovered/syntax-error-snippet.txt` | `6ff21466253f40424528c2a02e6352931920eeb1` |
| `reconciliation/artifact-reconciliation/5d-recovered/test_evaluator_determinism-v1.py` | `b51d59c53f8832016e8e93ee1aec7d15a58adfdd` |
| `reconciliation/artifact-reconciliation/5d-recovered/test_evaluator_determinism-v2.py` | `8dbc6ef24cfcc5319d23527f4a428abd2bfd9ba7` |
| `reconciliation/artifact-reconciliation/5d-recovered/test_evaluator_determinism-v3.py` | `d67da5cbcf5dc5904041adee47d63f9beea7fa2c` |
| `reconciliation/artifact-reconciliation/5d-recovered/test_evaluator_happy_path-v1.py` | `456fc8730bb98d8261964d88e3f17a1452df3fc2` |
| `reconciliation/artifact-reconciliation/5d-recovered/test_evaluator_happy_path-v2.py` | `36d9776902f7da2463b195d3c1a48f72377dc620` |
| `reconciliation/artifact-reconciliation/5d-recovered/test_evaluator_happy_path-v3.py` | `6181506b5dcfff46e283389f4356b56b935c8e80` |
| `reconciliation/artifact-reconciliation/5d-recovered/test_evaluator_policy_rejection-v1.py` | `26b52a9345183573e721ae98b9046bae6243da1d` |
| `reconciliation/artifact-reconciliation/5d-recovered/test_evaluator_policy_rejection-v2.py` | `3e05dba4a871c917f8df8102e41d9d9b049660f0` |
| `reconciliation/artifact-reconciliation/5d-recovered/test_evaluator_policy_rejection-v3.py` | `3e05dba4a871c917f8df8102e41d9d9b049660f0` |
| `reconciliation/artifact-reconciliation/5d-recovered/test_evaluator_policy_rejection-v4.py` | `4e360f887394be24144dc3c6e5d97710de83b77f` |
| `reconciliation/artifact-reconciliation/5d-recovered/test_evaluator_policy_rejection-v5.py` | `9829f3ef209b3f575f3c3cc94834330507b9237f` |
| `reconciliation/artifact-reconciliation/5d-recovered/test_evaluator_structural_halts-v1.py` | `aa85f333392328ce12c0e6802a0b2d33a089c249` |
| `reconciliation/artifact-reconciliation/5d-recovered/test_evaluator_structural_halts-v2.py` | `a4695ac1820670c048c263c3250c0654e29dd108` |
| `reconciliation/artifact-reconciliation/5d-recovered/test_evaluator_structural_halts-v3.py` | `399dd0b0138247bd514515c25f4d1602b26dbd07` |
| `reconciliation/artifact-reconciliation/5d-recovered/test_evaluator_structural_halts-v4.py` | `5f33968d104e912c35a3ee1aece6fe3724c2f993` |
| `reconciliation/artifact-reconciliation/5d-recovered/validate-v1.py` | `9d091d19860342cf30487d4eec95d3fa4f4e6627` |
| `reconciliation/artifact-reconciliation/5e-recovered/CORE-LOCK.md` | `d3ad81145bf5d34cd0f1eb8dd0970de28b53c5dc` |
| `reconciliation/artifact-reconciliation/5e-recovered/INDEX.md` | `bf45eabe7ba9bc8c95bf195d13acc8d03d0ad7ce` |
| `reconciliation/artifact-reconciliation/5e-recovered/LOCKED-DECLARATION.md` | `5fd3631e156b4589cffb03340ce0d54a9b25cad4` |
| `reconciliation/artifact-reconciliation/5e-recovered/PROJECT-CHARTER.md` | `0af0bc7c99ef7da1fa485a4bb33081a0212cb274` |
| `reconciliation/artifact-reconciliation/5e-recovered/PROJECT-INDEX-COMPLETION.md` | `27ad758edc34013fe956fdc40cd9d24b5c29d476` |
| `reconciliation/artifact-reconciliation/5e-recovered/evaluator-v1.py` | `bf91775572b5ed865986c390f105becf459a43e7` |
| `reconciliation/artifact-reconciliation/5e-recovered/evaluator-v2.py` | `a8c877f8af699e88add99c9e7e2589d09228dc1e` |
| `reconciliation/artifact-reconciliation/5e-recovered/evaluator-v3.py` | `c20a10763ffd108bcaf5c2170ac9341bc56f56b1` |
| `reconciliation/artifact-reconciliation/5e-recovered/evaluator-v4.py` | `c45550b20709848493528095ca0abf6e319af6a8` |
| `reconciliation/artifact-reconciliation/5e-recovered/placeholder-example.txt` | `1ae87ae1eee6e09ac2da3725ce4c21b5dd65c469` |
| `reconciliation/artifact-reconciliation/5e-recovered/rejection-v1.py` | `27edae08cacfefd2839e62ceb4df2bd74e7c5074` |
| `reconciliation/artifact-reconciliation/5e-recovered/test_evaluator_determinism.py` | `62b5f40a7051ba31e766af50283105fd0ff309b9` |
| `reconciliation/artifact-reconciliation/5e-recovered/test_evaluator_happy_path-v1.py` | `faddca8cdfa5b90332429c7f5c620ba3473587d0` |
| `reconciliation/artifact-reconciliation/5e-recovered/test_evaluator_happy_path-v2.py` | `0416461cf434aa17aa3e0c1c69d6c746b6f4ff0e` |
| `reconciliation/artifact-reconciliation/5c-ARTIFACT-RECONCILIATION.md` | `d0627c54ebcdb28bf62ce9340133f200d0471b4e` |
| `reconciliation/artifact-reconciliation/5d-ARTIFACT-RECONCILIATION.md` | `8640372dec72dc620473d9b00a17529ad4df5705` |
| `reconciliation/artifact-reconciliation/5e-ARTIFACT-RECONCILIATION.md` | `bf45eabe7ba9bc8c95bf195d13acc8d03d0ad7ce` |

## Next work

Map exact raw JSON messages to recovered versions; recover missing non-fenced source and dependencies; reconcile 5b/5c schema contracts; assemble a separate candidate runtime; reproduce tests and verify later execution integration without altering historical artifacts.


## Understanding-first consolidation — 2026-12-15

All five conversations 5a–5e reviewed for governing intent and significant evidence. Twenty-one additional archives preserve original charter variants, adopted amendments, artifact contracts, handoffs, source trees, user schema and terminal evidence. Historical Core v1.0 lock (2026-02-01) closes the first five subsystem foundation, not the entire platform. The intended safety boundary separates analysis, proposal, dry-run, explicit human approval and optional authorized execution. Plan-specific approval and scope digests bind reviewed actions/non-actions; changed evidence invalidates approval. Recovered final evaluator validates IDs-only plans and snapshot consistency, emits UNKNOWN_PENDING with NOOP_PLACEHOLDER and no approval request. It does not demonstrate real simulation, upstream action resolution, policy enforcement or authenticated execution. Historical terminal output shows 25 safety test dots and full-suite completion without visible failures; no current replay. Codex owns exhaustive forensic source reconciliation and runtime verification; this consolidation is historical interpretation, not a new lock or authorization. Next: 6a — Archive & Catalog Generator.
