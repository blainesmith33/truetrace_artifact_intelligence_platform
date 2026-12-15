# 9b — Live Doctor diagnosis and report persistence

Source: `TrueTrace/9b. AI Operator _ Library Doctor_69812eb7-8824-8331-8fc7-bac55e04638a.md`. 30 regex-matched blocks, including a malformed fence pairing at block 25 containing dialogue and the size-based harness. Embedded Python recovered separately from that block; original matched block retained in archive. 15 individual historical payloads. Editorial version suffixes.

## Findings
- Six harness versions trace fixed dev manifest, DoctorReport construction, persistence, size-based candidates and ffprobe runtime candidates. Doctor callback is defined in development harness, not a production operator engine.
- User terminal evidence: 3 files / 1 finding, then 4 files / 1 finding. Targeted four-dot test output reaches 100%. Final runtime-based replacement expected >1 finding, but final live result absent; handoff describes run in progress.
- Exact duplicate findings BLOCKED_HUMAN; runtime candidates UNKNOWN_PENDING, not identity claims. Size-based heuristic missed different-sized encodes.
- Persistence v2 uses canonical JSON, fsync and os.replace, but overwrites existing IDs, uses predictable temp name, lacks directory fsync and path-safe ID validation. Historical immutable claim not established. Report ID excludes explanations/recommendations, so different content can overwrite same identity.
- Final harness sets ffprobe_available false on any failed probe, suppressing all runtime candidates; may emit RESOLVED NO_ISSUES_DETECTED despite incomplete probing. No timeout, finite-duration check or persisted probe evidence; synthetic toolchain ID does not bind actual ffprobe version. Rounded runtime is weak heuristic, not quality or identity proof.
- Duplicate occurrence count uses path list cardinality; content IDs deduplicate references and do not identify each occurrence independently. Doctor ignores passed scope mapping and uses captured scope; no enforcement of allowed issue types. Runtime grouping uses distinct EvidenceObject IDs rather than explicit distinct hashes.
- Historical schema accidentally overwritten by Python test; user reported restoration, validator replacement preserved. No independent source integrity or runtime replay.
- Operator README makes live harness mandatory regression gate; not evidence that every later change passed it.
- No AI inference, correction execution, or production operator integration demonstrated.

## Provenance
| File | Opening fence line |
|---|---:|
| dev_movies_test-v1.py | 2080 |
| dev_movies_test-v2.py | 2444 |
| test_dev_movies_test_doctor_report_persist.py | 2822 |
| test_doctor_report_schema.py | 3055 |
| operator_reports-v1.py | 3138 |
| test_operator_doctor_report_persist-v1.py | 3189 |
| validate.py | 3421 |
| operator_reports-v2.py | 3611 |
| dev_movies_test-v3.py | 3656 |
| test_operator_doctor_report_persist-v2.py | 3973 |
| dev_movies_test-v4.py | 4186 |
| OPERATOR-README.md | 4549 |
| dev_movies_test-v6.py | 5024 |
| HANDOFF-9c.md | 5468 |
| dev_movies_test-v5.py | Embedded Python in block 25 (opening matched fence line 4589) |
