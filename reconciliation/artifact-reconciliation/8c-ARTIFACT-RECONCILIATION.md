# 8c — Advisory post-lock hardening reconciliation

Source: `TrueTrace/8c_ Advisory Intelligence Layer (local AI intelligence layer)_697fc750-404c-8328-be30-a7a4c6e27f2d.md`. Targeted active-branch Markdown recovery, 58 regex-matched fences, 36 selected historical payloads. Remaining matched blocks preserved separately, including malformed fence containing dialogue. Version suffixes editorial; duplicate payloads retained.

## Historical changes and evidence
- RetrievalSet byte parser rejects BOM, invalid UTF-8, trailing non-whitespace, non-object root and oversized input. Validator enforces unique source IDs, source references, lowercase BLAKE3 excerpt hashes and optional expected retrieval identity.
- CLI checks explicit retrieval mapping, computed ID and embedded ID, regular-file type, symlink rejection and 5 MiB limits. No live retrieval.
- Schema loader enforces dialect, stable IDs, check_schema and cached deep-copy isolation. Pinned raw resource hashes: AdvisoryPacket 3f7bcda84400e429b6cd4afb77c9d430fbddfd0d94f8976aac0cf642dc305737; RetrievalSet bcfca96d97208ac70243ed1723c4579a9f3721c95129a8bb5e883412da48ff6a. Pins are historical, not independently reproduced here.
- Historical test output progresses through failures, 37, 38, 45, 46 and 50 passing dots, then schema pin and isolation tests, non-consumption failure and correction. Final targeted test passes and full-suite progress completes; exact final aggregate advisory count not established from final rerun. Handoff repeats 57 directories / 382 files from 8b despite new files; not verified fresh tree.
- Historical accidental overwrite and correction preserved; no independent proof of absence of latent corruption.

## Unresolved findings
- JSONDecoder default accepts duplicate keys and nonstandard NaN/Infinity, raw_decode rejects leading whitespace. Strict JSON claim is narrower than advertised.
- CLI lstat then open has race window, parent symlinks not excluded; unbounded read before post-read size check. Mapping parse and schema load outside try; render outside try; exception messages may contain newlines. Universal one-line error contract not established.
- Expected retrieval ID is optional in standalone validator; embedded ID checked by CLI separately. Packet ID and language validation gaps from 8b not repaired by these changes.
- Schema pins enforced by test, not runtime loader; cached schema does not detect later resource changes. No independent byte equivalence to historical resources.
- Final non-consumption regex scanner misses relative, dynamic and some compound imports. Separate AST guard improves static coverage but cannot establish complete runtime isolation. Advisory-side allowlist explicitly deferred to 8d.
- No live model, retrieval cache or end-to-end media run established. Handoff completeness and lock remain historical claims.

## Provenance
| File | Opening fence line |
|---|---:|
| retrieval_validate-v1.py | 458 |
| retrieval_ids-v1.py | 641 |
| retrieval_validate-v2.py | 733 |
| retrieval_ids-v2.py | 922 |
| cli-v1.py | 1363 |
| historical-tree-claim.txt | 1725 |
| test_cli-v1.py | 2256 |
| test_retrieval_set-v1.py | 2707 |
| test_retrieval_binding_enforcement.py | 2951 |
| test_advisory_validation.py | 3212 |
| test_non_consumption-v1.py | 3457 |
| test_inertness-v1.py | 3570 |
| test_language_guard-v1.py | 3697 |
| test_run_library_with_advisory_inertness-v1.py | 3898 |
| retrieval_validate-v3.py | 4753 |
| test_retrieval_set-v2.py | 4945 |
| test_language_guard-v2.py | 5100 |
| test_run_library_with_advisory_inertness-v2.py | 5187 |
| cli-v2.py | 5725 |
| test_cli-v2.py | 6032 |
| test_cli-v3.py | 6883 |
| load-v1.py | 7394 |
| test_schema_load-v1.py | 7492 |
| load-v2.py | 8541 |
| test_schema_load-v2.py | 8639 |
| test_import_boundary.py | 8713 |
| test_cli_contract.py | 8870 |
| test_schema_immutability-v1.py | 9092 |
| test_schema_immutability-v2.py | 9214 |
| test_schema_immutability-v3.py | 9328 |
| load-v3.py | 9537 |
| test_schema_loader_isolation.py | 9655 |
| test_inertness-v2.py | 9921 |
| test_non_consumption-v2.py | 9980 |
| test_non_consumption-v3.py | 10184 |
| HANDOFF-8d.md | 10367 |
