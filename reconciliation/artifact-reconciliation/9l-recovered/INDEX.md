# 9l — Operator CLI and evidence consistency reconciliation

Source: `TrueTrace/9l. AI Operator _ Library Doctor_698bf80f-12bc-832b-aebe-de7943ac7246.md`. 110 matched fences; 39 individual historical payloads. All matched fences archived. Editorial block directories; heredoc wrappers removed.

## Findings
- Package entrypoint, CLI revisions, CLI tests, runtime shim, plan/report commands, quality and duplicate runners recovered.
- Composite pipeline invokes duplicate runner, captures stdout JSON, persists plan, invokes dry-run and emits paths. It does not ingest media, run quality, evaluate claims, terminate through Subsystem 6 or apply changes. Delegated apply command is not proof of authorization. runpy delegation modifies sys.argv without restoration.
- Final duplicate runner distinguishes insufficient evidence from no confirmed clusters, enumerates all pairs (quadratic), conditionally compares stream hashes and builds clusters. Policy compatibility remains hardcoded; retention selects lexically first file ID, not quality. Content hash identity cannot distinguish physical occurrences; no actual mislabel generation.
- Historical active snapshot blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec reports four unique file hashes, six Tier-1 NOT_DUPLICATE/RESOLVED comparisons, zero clusters, empty plan and NO_OP. Direct hashing of two files reports BYTE_IDENTICAL True. This establishes an observed discrepancy, not its cause; snapshot membership, timing, deduplication and extractor behavior require investigation.
- Historical manifest blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6 reported persisted. Derivation experiments preserved, actual manifest bytes not independently verified. Legacy synthetic manifest and schema-format mismatch recorded.
- Four recorded 17-dot pytest outputs reach 100%; no independent replay. Historical placeholder commands and failures archived, not current instructions.
- Earlier safety eligibility, stale report identity and physical target integrity gaps not shown repaired. No authenticated approval, live apply or local model inference demonstrated.
- Handoff claims pipeline behaves correctly under governance; this is not established by empty-plan output alone. Original ingestion anomaly remains unresolved at checkpoint.

## Provenance
| File | Source opening fence or excerpt line |
|---|---:|
| block-000/__main__.py | 551 |
| block-001/cli.py | 567 |
| block-002/test_cli_entrypoint.py | 665 |
| block-007/run_library.py | 894 |
| block-010/run_library.py | 1125 |
| block-016/correction_plan_snapshot.py | 1473 |
| block-021/operator_reports.py | 1773 |
| block-025/doctor_report_cli.py | 2166 |
| block-027/cli.py | 2371 |
| block-031/dupe_mislabel_snapshot.py | 2757 |
| block-033/correction_dry_run.py | 3085 |
| block-034/cli.py | 3212 |
| block-041/dev-script.py | 3561 |
| block-042/dev-script.py | 3633 |
| block-047/dev-script.py | 4255 |
| block-053/quality_snapshot.py | 5223 |
| block-055/dupe_mislabel_snapshot.py | 5472 |
| block-058/dev-script.py | 5795 |
| block-059/dev-script.py | 5892 |
| block-068/dev-script.py | 6787 |
| block-069/dev-script.py | 6842 |
| block-072/dev-script.py | 7059 |
| block-073/dev-script.py | 7131 |
| block-074/dev-script.py | 7219 |
| block-075/dev-script.py | 7305 |
| block-076/dev-script.py | 7407 |
| block-078/dev-script.py | 7543 |
| block-088/dev-script.py | 7712 |
| block-091/dev-script.py | 7873 |
| block-092/dev-script.py | 7954 |
| block-093/dev-script.py | 8111 |
| block-094/dev-script.py | 8245 |
| block-097/dev-script.py | 8693 |
| block-098/dev-script.py | 8908 |
| block-099/dev-script.py | 8949 |
| block-100/dev-script.py | 9076 |
| block-102/dev-script.py | 9119 |
| block-105/dev-script.py | 9206 |
| HANDOFF-9m.md | 9765 |
