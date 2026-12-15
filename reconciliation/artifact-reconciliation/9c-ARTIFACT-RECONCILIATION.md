# 9c — Diagnostic hardening reconciliation

Source: `TrueTrace/9c. AI Operator _ Library Doctor_698142ae-1348-8325-a8dc-ec2072d57b46.md`. 28 matched fences; 11 individually preserved historical payloads, remaining fences archived. Version suffixes and test filename editorial recovery labels.

## Findings
- Nine harness revisions preserve per-file probe handling, duration debug output, ten-second rounded buckets, distinct hash gating, removal of duplicate stdout warning, persisted report reload and schema validation, keyword-only call repairs, and dataset-dependent expected finding codes.
- Historical live output progresses from four files / one finding to four files / two findings, with persisted codes DUPLICATE_CONTENT and POSSIBLE_SAME_RUNTIME verified. Two targeted test dots reach 100%. After dataset change, two files / one finding and NO_ISSUES_DETECTED verification recorded. No independent replay.
- Final expected_codes includes each category only once, whereas doctor emits one finding per duplicate hash and runtime bucket; multiple groups of a category will fail assertion despite valid report. Expected logic mirrors implementation, not independent diagnostic oracle. Python assert can be disabled.
- Missing ffprobe or failed individual probes can still produce RESOLVED baseline; no explicit incomplete-coverage finding. No timeout, finite-number check, actual toolchain binding or persisted probe measurements. Rounded buckets have boundary false negatives and coincidence false positives.
- Reload checks schema and finding codes, not full content equality or independently recomputed report ID. Prior persistence overwrite risk remains.
- Scope callback still ignores passed mapping; paths determine duplicate occurrence counts, though path strings are explanation-only. File hashing and probing are separate, without stable-file check.
- Historical handoff records two different-quality encodes with different durations and a misnamed TV episode, but episodic detection is deferred to 9d. NO_ISSUES_DETECTED is not proof of absence of quality or identity issues.
- No model inference or correction execution established. Historical lock claims not independently ratified.

## Provenance
| File | Opening fence line |
|---|---:|
| dev_movies_test-v1.py | 1821 |
| dev_movies_test-v2.py | 2312 |
| dev_movies_test-v3.py | 2860 |
| test_doctor_report_findings_determinism.py | 3475 |
| dev_movies_test-v4.py | 3671 |
| dev_movies_test-v5.py | 4230 |
| dev_movies_test-v6.py | 4627 |
| dev_movies_test-v7.py | 5005 |
| dev_movies_test-v8.py | 5386 |
| dev_movies_test-v9.py | 5843 |
| HANDOFF-9d.md | 6311 |
