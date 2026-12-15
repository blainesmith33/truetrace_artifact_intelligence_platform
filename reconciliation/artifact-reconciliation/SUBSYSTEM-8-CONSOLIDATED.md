# Subsystem 8 — Consolidated reconciliation

## Subsystem 8 consolidated recovery — 2026-12-15

All four active-branch conversations have targeted artifact recovery: 8a: 9, 8b: 50, 8c: 39, 8d: 7; 105 files including indexes and duplicate report text, not unique executable artifacts. 8a is design-only; 8b supplies schemas, builders, validators, explanation adapters, optional post-termination wrapper and CLI; 8c adds retrieval excerpt hash verification, explicit ID mapping, byte/file checks, schema pins and loader isolation; 8d adds static advisory-side import allowlist and relative escape checks. Historical advisory tests progress from 14 to 54 passing; full-suite completion is reported, not independently reproduced. The 57-directory/382-file historical tree count is repeated after additions and is not a verified fresh inventory.

The advisory implementation is historically non-authoritative and disabled by default, but static import tests and limited wrapper fixtures do not prove universal inertness. Remaining gaps include standalone packet ID/language checks, caller-supplied snapshot binding, exception isolation, JSON duplicate keys/nonstandard constants, file read races and size limits, runtime schema pin checks, root-level/dynamic/transitive import bypasses, and missing live model/retrieval/cache/LoRA integration. 8d handoff explicitly defers the AI Doctor, local AI correction-plan producer and unified operational loop to Subsystem 9. Historical locks are preserved, not newly ratified.

Targeted artifact-level coverage is 25/48 conversations (52.08%); next 9a. Raw JSON equivalence, canonical source reconstruction and runtime verification remain pending.

## Source reports

- [8a](8a-ARTIFACT-RECONCILIATION.md)
- [8b](8b-ARTIFACT-RECONCILIATION.md)
- [8c](8c-ARTIFACT-RECONCILIATION.md)
- [8d](8d-ARTIFACT-RECONCILIATION.md)

## Inventory at consolidation baseline

Baseline commit: `40c618a90ea3f52c6c5d448ce1f2adf2b331ffde`.

| Repository path | Git blob SHA |
|---|---|
| `reconciliation/artifact-reconciliation/8a-ARTIFACT-RECONCILIATION.md` | `2938d6f8e5a18abf0f6515e9164d67a015e04cf1` |
| `reconciliation/artifact-reconciliation/8a-recovered/01-ADVISORY-LEAKAGE-MATRIX.md` | `0c1e1f85fabad8052b94de65aa59639626920b3c` |
| `reconciliation/artifact-reconciliation/8a-recovered/02-ADVISORYPACKET-STRUCTURAL-INVARIANTS.md` | `4dd179cb4e70d2605d097ac7da110dc2f2bfef04` |
| `reconciliation/artifact-reconciliation/8a-recovered/03-VALIDATOR-FAILURE-TAXONOMY.md` | `52a5f06e3025de0787e0279214b02c21f93d8700` |
| `reconciliation/artifact-reconciliation/8a-recovered/04-INERTNESS-PROOF-HOOKS.md` | `a126c3015b92882fafbb8b4cb8a3f44dad264bbb` |
| `reconciliation/artifact-reconciliation/8a-recovered/05-CROSS-SUBSYSTEM-INTERFACE-CONTRACTS.md` | `407135e01c35c1d10d844c3d53dafd87f9c828f2` |
| `reconciliation/artifact-reconciliation/8a-recovered/06-EXTERNAL-AUDIT-MAPPING.md` | `4a1819569dd120b19be834bb5abec1b85fd94667` |
| `reconciliation/artifact-reconciliation/8a-recovered/07-8B-HANDOFF-AS-ISSUED.md` | `a0dc7f1c505d04391e72234b119be4b4861ce34e` |
| `reconciliation/artifact-reconciliation/8a-recovered/INDEX.md` | `10164214e1d8c70d84abbd07646174d43c6e6e90` |
| `reconciliation/artifact-reconciliation/8b-ARTIFACT-RECONCILIATION.md` | `15b7db203c5444ecaa1e94475d8c581c493b5e7c` |
| `reconciliation/artifact-reconciliation/8b-recovered/AdvisoryPacketSchema_1.json` | `375cbc98273ccb8c516555f8f647429e60ef2ae6` |
| `reconciliation/artifact-reconciliation/8b-recovered/INDEX.md` | `15b7db203c5444ecaa1e94475d8c581c493b5e7c` |
| `reconciliation/artifact-reconciliation/8b-recovered/LOCK-DECLARATION.md` | `b9c98fdb2d5d5a7cd233f340cfd3079cf4058bda` |
| `reconciliation/artifact-reconciliation/8b-recovered/OTHER-FENCED-PAYLOADS.md` | `38eebf0b013547a1e837e4cf7a4ad967327a1060` |
| `reconciliation/artifact-reconciliation/8b-recovered/RetrievalSetSchema_1.json` | `9123ce6a9c1cea88d61c41802cffbee2c94324b9` |
| `reconciliation/artifact-reconciliation/8b-recovered/build-partial-v2.py` | `f87643e4f2e8cb584d093ca3e6c4bf00e8f38e83` |
| `reconciliation/artifact-reconciliation/8b-recovered/build-v1.py` | `82147b5ac83a026afd0f859c056786de0244952b` |
| `reconciliation/artifact-reconciliation/8b-recovered/build-v3.py` | `b5db6a15d652c168e51271e975526dacb2c6aedb` |
| `reconciliation/artifact-reconciliation/8b-recovered/cli-v1.py` | `20c2a3ccd5d58265635d50195ddb77c5cbb81bb0` |
| `reconciliation/artifact-reconciliation/8b-recovered/cli-v2.py` | `2ebb93769757c135c5ac7d10490121f4fbe7a6f0` |
| `reconciliation/artifact-reconciliation/8b-recovered/config.py` | `1022f16cc43ff72c626ec6266b21e993b3635dc1` |
| `reconciliation/artifact-reconciliation/8b-recovered/explain.py` | `d5400b4b2d086bf21a482957039f4ab9df121b47` |
| `reconciliation/artifact-reconciliation/8b-recovered/handoff-v1.md` | `e0387109805a5602945559368a603288b5412ae3` |
| `reconciliation/artifact-reconciliation/8b-recovered/handoff-v2.md` | `bbb9c61a6fdc49ce3ceb5dd1dd58fe2e4f861e20` |
| `reconciliation/artifact-reconciliation/8b-recovered/handoff-v3.md` | `8d8e7dca8b0ece47800887a6a4a3d146d9f55245` |
| `reconciliation/artifact-reconciliation/8b-recovered/handoff-v4.md` | `639afaedd19613f77b5790cb70d5577067637539` |
| `reconciliation/artifact-reconciliation/8b-recovered/handoff-v5.md` | `60368f721fa3476516c7dcaa924a53d91cdb0350` |
| `reconciliation/artifact-reconciliation/8b-recovered/hypotheses.py` | `7389e22ec1c3b8e4af99f7f02b38bb12f74ace3e` |
| `reconciliation/artifact-reconciliation/8b-recovered/ids-v1.py` | `6b9155826c7267c8de4c3c70299387a8f689775f` |
| `reconciliation/artifact-reconciliation/8b-recovered/ids-v2.py` | `0b0d628793829df061c58dc6af758c9e93fb29f3` |
| `reconciliation/artifact-reconciliation/8b-recovered/language_guard.py` | `8e33c14c2c8cdbbf153da00fc4482228c1d33803` |
| `reconciliation/artifact-reconciliation/8b-recovered/load.py` | `1b7c28ef48dc5c8acf66713519a76c3dc4f2bd0a` |
| `reconciliation/artifact-reconciliation/8b-recovered/object.py` | `4d524d1af4e74e22e7519ee48b75b52775bff598` |
| `reconciliation/artifact-reconciliation/8b-recovered/post_run-signature.txt` | `f60c4da92c75bef03d2dba7ab0211e2919a8adc2` |
| `reconciliation/artifact-reconciliation/8b-recovered/post_run-v1.py` | `0f0010e2eff8115144825dbff6080ef5bf3ab64e` |
| `reconciliation/artifact-reconciliation/8b-recovered/post_run-v2.py` | `af669c7aa77908c2bda320e79db7d713ecd96bd9` |
| `reconciliation/artifact-reconciliation/8b-recovered/presentation.py` | `6b6d6db3f1798dc33f960232e415e5f7a1a653b8` |
| `reconciliation/artifact-reconciliation/8b-recovered/retrieval_binding.py` | `940f2268811253be0f5f409da1340fa8d5e259ab` |
| `reconciliation/artifact-reconciliation/8b-recovered/retrieval_ids-v1.py` | `6f8714b05fbbc9d496a7b127e856a2d50ea8b7d5` |
| `reconciliation/artifact-reconciliation/8b-recovered/retrieval_ids-v2.py` | `6a7ebf4e57cac4ad1a0a1749fd99eed4431d7ea4` |
| `reconciliation/artifact-reconciliation/8b-recovered/retrieval_object.py` | `31290b3422c21ab2c487cba12bf004c0baac912f` |
| `reconciliation/artifact-reconciliation/8b-recovered/retrieval_validate.py` | `229fc532d5837c8a0cefa15a5a4126aceb5f9f62` |
| `reconciliation/artifact-reconciliation/8b-recovered/runner-v1.py` | `019cb939ed8b6caa586a79249613501239afeab7` |
| `reconciliation/artifact-reconciliation/8b-recovered/runner-v2.py` | `a349ba36e98c4ce6122c0d95a982522761cd6ae5` |
| `reconciliation/artifact-reconciliation/8b-recovered/test_advisory_validation-v1.py` | `b6bcc244f7acd9cc0923df2a1e691ce07adc4dc9` |
| `reconciliation/artifact-reconciliation/8b-recovered/test_advisory_validation-v2.py` | `84f9190f9cba3ad422267306bd59b4243e88a71d` |
| `reconciliation/artifact-reconciliation/8b-recovered/test_advisory_validation-v3.py` | `46e1a3528ee6714873b4b79e67a2eacc34e83247` |
| `reconciliation/artifact-reconciliation/8b-recovered/test_cli-v1.py` | `924a41abd494add1a0ae68c5aaa4b8dd3cf39b11` |
| `reconciliation/artifact-reconciliation/8b-recovered/test_cli-v2.py` | `795d0b54ad34aac6ef4145e228674e93193e997a` |
| `reconciliation/artifact-reconciliation/8b-recovered/test_cli-v3.py` | `e3236894996cf542d621153ef6b092dabae53db1` |
| `reconciliation/artifact-reconciliation/8b-recovered/test_inertness-v1.py` | `37be40708f4d4d8d59311583c59149ea88ea7b7a` |
| `reconciliation/artifact-reconciliation/8b-recovered/test_inertness-v2.py` | `dd5483b5a149a79eafeba71931f7ad3f9fd1a03a` |
| `reconciliation/artifact-reconciliation/8b-recovered/test_language_guard.py` | `62e20982310db6849ef884ae66a91e9756cf953b` |
| `reconciliation/artifact-reconciliation/8b-recovered/test_non_consumption.py` | `7e2dc8a705f1131ad271ff41044ad63e0fb0bfe5` |
| `reconciliation/artifact-reconciliation/8b-recovered/test_retrieval_binding_enforcement.py` | `1c1c48285a294ed7ef95c269b29221ef8643d595` |
| `reconciliation/artifact-reconciliation/8b-recovered/test_retrieval_set.py` | `7961d7ffeb41387aa26c06b4376c3b508a91161b` |
| `reconciliation/artifact-reconciliation/8b-recovered/test_run_library_with_advisory_inertness.py` | `edecd8a0d78792289784fedbe9f1ab385168d913` |
| `reconciliation/artifact-reconciliation/8b-recovered/validate-v1.py` | `d11ed45f519fe30010580bbf80c13e7dbb2cc958` |
| `reconciliation/artifact-reconciliation/8b-recovered/validate-v2.py` | `18636e2a9cac185244b98d7e425dd0ec998e0841` |
| `reconciliation/artifact-reconciliation/8c-ARTIFACT-RECONCILIATION.md` | `d113a9ac6cdb4159bae48ed71e7dc5c57ba5ac93` |
| `reconciliation/artifact-reconciliation/8c-recovered/HANDOFF-8d.md` | `742958659be6206d5776949caf0aae2b4afac3e8` |
| `reconciliation/artifact-reconciliation/8c-recovered/INDEX.md` | `d113a9ac6cdb4159bae48ed71e7dc5c57ba5ac93` |
| `reconciliation/artifact-reconciliation/8c-recovered/OTHER-FENCED-PAYLOADS.md` | `1eb8a92c25cea7817fd5721f6d67f35798d16131` |
| `reconciliation/artifact-reconciliation/8c-recovered/cli-v1.py` | `e8a871ab070496789effd29fae9379002d38b3ec` |
| `reconciliation/artifact-reconciliation/8c-recovered/cli-v2.py` | `f29ca07f90ee1962239e13e37fab401ecb89dd93` |
| `reconciliation/artifact-reconciliation/8c-recovered/historical-tree-claim.txt` | `06bc3a2dbf9bd0928048f50c10f248302d1c40a4` |
| `reconciliation/artifact-reconciliation/8c-recovered/load-v1.py` | `b45ac56d22009f8499cd14a3cd47dbcc2f864457` |
| `reconciliation/artifact-reconciliation/8c-recovered/load-v2.py` | `0acc1acdc72026a2529ca9b1f41eb630a68c099b` |
| `reconciliation/artifact-reconciliation/8c-recovered/load-v3.py` | `ac997f61977f50c176109c0acb6369dcc7a1cace` |
| `reconciliation/artifact-reconciliation/8c-recovered/retrieval_ids-v1.py` | `681e86d0804a083f0a9962038e401a8c5de11b78` |
| `reconciliation/artifact-reconciliation/8c-recovered/retrieval_ids-v2.py` | `681e86d0804a083f0a9962038e401a8c5de11b78` |
| `reconciliation/artifact-reconciliation/8c-recovered/retrieval_validate-v1.py` | `1db7620a2656067e640b1fcd36108ef0f840481d` |
| `reconciliation/artifact-reconciliation/8c-recovered/retrieval_validate-v2.py` | `f3b1ff22364287b44b2cd84a30d05265771b2efc` |
| `reconciliation/artifact-reconciliation/8c-recovered/retrieval_validate-v3.py` | `98875a6db9327fef9d5ab1411e3fcaa66399e50c` |
| `reconciliation/artifact-reconciliation/8c-recovered/test_advisory_validation.py` | `5cd1df09acec58b12722903935646e91284716c0` |
| `reconciliation/artifact-reconciliation/8c-recovered/test_cli-v1.py` | `866a74eff0a71d3cfb09026fa52b847514d9caca` |
| `reconciliation/artifact-reconciliation/8c-recovered/test_cli-v2.py` | `8e40aa4653b18656b1de5c8678463afa44f7730f` |
| `reconciliation/artifact-reconciliation/8c-recovered/test_cli-v3.py` | `b41dfddf74a368bff902640c8c650aca6b9a5432` |
| `reconciliation/artifact-reconciliation/8c-recovered/test_cli_contract.py` | `acc810ecec488f5ec8facad0cae34906f6373346` |
| `reconciliation/artifact-reconciliation/8c-recovered/test_import_boundary.py` | `7e05a14913361e0f4bf3a4d13ab02f2fb87bd558` |
| `reconciliation/artifact-reconciliation/8c-recovered/test_inertness-v1.py` | `a476e4b96c9797e010072e4f90fd50bcdf90bb79` |
| `reconciliation/artifact-reconciliation/8c-recovered/test_inertness-v2.py` | `edf5070689a4a61b13e25bdb1a96cee6dbfb6ae1` |
| `reconciliation/artifact-reconciliation/8c-recovered/test_language_guard-v1.py` | `ba6019dbe82087f1c143a96a05e44ced2170079e` |
| `reconciliation/artifact-reconciliation/8c-recovered/test_language_guard-v2.py` | `58c2ef3917376ee13aa53e3d6e381aa17f896404` |
| `reconciliation/artifact-reconciliation/8c-recovered/test_non_consumption-v1.py` | `0bb19dcd8eacfb4d1e2fd4260598af2e4820f7fc` |
| `reconciliation/artifact-reconciliation/8c-recovered/test_non_consumption-v2.py` | `f79aad7e2c0c40e80aa5b7e3763d7e7596050baa` |
| `reconciliation/artifact-reconciliation/8c-recovered/test_non_consumption-v3.py` | `068bc8418fe16bc8f4b2ce6e420ae7dd3daf7e17` |
| `reconciliation/artifact-reconciliation/8c-recovered/test_retrieval_binding_enforcement.py` | `47af713899a7cd854acc646d426eee0246d0dbea` |
| `reconciliation/artifact-reconciliation/8c-recovered/test_retrieval_set-v1.py` | `c98ebc815a6d3cfb6fe8970255ca01419ff999c2` |
| `reconciliation/artifact-reconciliation/8c-recovered/test_retrieval_set-v2.py` | `386731faf862c2d604a5bc3e2e505b6be98f6d9e` |
| `reconciliation/artifact-reconciliation/8c-recovered/test_run_library_with_advisory_inertness-v1.py` | `14c69b2b26d4c7fc24241441b5afac96633a0f02` |
| `reconciliation/artifact-reconciliation/8c-recovered/test_run_library_with_advisory_inertness-v2.py` | `30464dcdbdd2ed3b8a42dbc097b5d0e25a79c040` |
| `reconciliation/artifact-reconciliation/8c-recovered/test_schema_immutability-v1.py` | `2cc1f91d3c100aafda2bdc40856289db931de5b1` |
| `reconciliation/artifact-reconciliation/8c-recovered/test_schema_immutability-v2.py` | `89232f644ea83240f23940ca8324da6efa5819dd` |
| `reconciliation/artifact-reconciliation/8c-recovered/test_schema_immutability-v3.py` | `a059771a0327e6e1425fd104f5d96388d8d85ce9` |
| `reconciliation/artifact-reconciliation/8c-recovered/test_schema_load-v1.py` | `ec2962f2aeb8b0768523b7d28dd611e85b1d7006` |
| `reconciliation/artifact-reconciliation/8c-recovered/test_schema_load-v2.py` | `f3b26b0d8da4caf159fb71aba63291c55b69efa6` |
| `reconciliation/artifact-reconciliation/8c-recovered/test_schema_loader_isolation.py` | `d89a2b19e9ea8fb9547666282e6f41fb388ce53c` |
| `reconciliation/artifact-reconciliation/8d-ARTIFACT-RECONCILIATION.md` | `b9639bf43a31c227f31c8edb02f46b4ecda38b0f` |
| `reconciliation/artifact-reconciliation/8d-recovered/HANDOFF-9a.md` | `dda902af8093b72950625cd3da4ac005229db461` |
| `reconciliation/artifact-reconciliation/8d-recovered/INDEX.md` | `b9639bf43a31c227f31c8edb02f46b4ecda38b0f` |
| `reconciliation/artifact-reconciliation/8d-recovered/TEST-COMMANDS.md` | `b5c4ec215a2b979c170b13c3901ca57730fe1cb6` |
| `reconciliation/artifact-reconciliation/8d-recovered/test_advisory_import_boundary-v1.py` | `df30e77bf06d50c592413f8b1738f14bdea7cc28` |
| `reconciliation/artifact-reconciliation/8d-recovered/test_advisory_import_boundary-v2.py` | `805616baaa7d9a9386be1d6e16d75521855b964d` |
| `reconciliation/artifact-reconciliation/8d-recovered/test_advisory_import_boundary-v3.py` | `dd66d6a43486186baa6f47f0381bc4cc319172f3` |
