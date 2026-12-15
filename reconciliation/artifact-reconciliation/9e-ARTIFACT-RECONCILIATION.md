# 9e — Determinism and operational scope reconciliation

Source: `TrueTrace/9e. AI Operator _ Library Doctor_69816bc2-fbd0-8333-8d4a-91dfb0a3b84c.md`. 33 matched fences; seven selected artifacts including two heredoc bodies, two terminal source excerpts, charter alternatives and scope handoff excerpt. All matched fences retained separately.

## Findings
- Half-up bucketing replaces ties-to-even rounding; boundary regression test covers positive values and zero. Negative branch rounds away from zero at ties; floating point precision and nonfinite inputs remain untested.
- Historical full suite reaches 100%, targeted output six dots, live report verifies POSSIBLE_EPISODIC_CONTENT and POSSIBLE_SAME_RUNTIME. No independent replay. Tree snapshots differ (63/426, 66/287, 130/453 directories/files); exclusions and host differences prevent direct comparison.
- Historical terminal source for fix_operator directly renames and moves media based on filename heuristics, with import-time execution and no Safety gate. User renamed it UNSAFE_DISABLED; rename alone does not prevent execution. Preserved as non-executable text, not installed or run. No evidence of actual media mutation from this script.
- run_library accepts evaluated claims and forces termination, not a scan/propose/apply API. No intermediate outputs exposed.
- Operational scope clarified: scan, persist evidence, integrate identity/quality/dupe, propose Safety Plans, dry-run, require explicit approval, apply and terminate. Archive listing, quality ranking and approval loop missing at this checkpoint. Proposed CLI commands are not implemented evidence.
- Original Subsystem 9 charter explicitly unknown if not located; alternative scope block is a historical proposal, not independently ratified. Contradicts earlier unqualified locked-design claims.
- Prior report immutability, probe completeness and scope enforcement gaps remain. No live model inference or governed correction execution established.

## Provenance
| File | Source line (fence or excerpt start) |
|---|---:|
| dev_diagnosis_test.py | 1599 |
| test_dev_diagnosis_bucket_rounding.py | 2603 |
| fix_operator.UNSAFE_DISABLED.py.txt | 6481 |
| run_library.py | 6541 |
| CHARTER-OPTION-A.txt | 6977 |
| CHARTER-OPTION-B.md | 7000 |
| HANDOFF-9f-SCOPE-EXCERPT.md | 6904 |
