# 1c — Candidate and schema reconciliation

All twelve existing candidates contain their declared raw fenced body after outer whitespace trimming. Headers are archival metadata, not original source. In particular the historical JSON candidates with prose headers are not directly parseable JSON files.

| Candidate | Declared payload |
|---|---:|
| dev-smoke-v1.py | 1 |
| evidence-gap-schema-v1.json | 59 |
| evidence-gap-v1.py | 60 |
| evidence-object-legacy-layout-v1.py | 23 |
| evidence-object-schema-v1.json | 22 |
| evidence-object-schema-v2.json | 44 |
| evidence-object-v2.py | 43 |
| identity-readme-scope-stub.md | 42 |
| schema-validator-v1.py | 13 |
| test-evidence-object-corrected-ids.py | 31 |
| test-evidence-object-v1.py | 24 |
| test-evidence-object-v2.py | 45 |

## Schema classification

- Payload 9: JSON Schema document (syntax parsed, not meta-schema validated). EvidenceObject (header-only)
- Payload 22: JSON Schema document (syntax parsed, not meta-schema validated). EvidenceObject (header-only)
- Payload 44: JSON Schema document (syntax parsed, not meta-schema validated). EvidenceObject (header-only)
- Payload 57: property pattern fragment, not a standalone schema. 
- Payload 59: JSON Schema document (syntax parsed, not meta-schema validated). EvidenceGap

User schema message 9bbebfef-910b-404a-9a1a-c64c76ff7554 is separately preserved. Message a6c339f3-985e-4406-96cb-db6e08e959d3 is traceback evidence, not standalone validator source. Combined source message ad313ef9-dddf-46ae-8fb9-f8b72b2f349f contains PolicySnapshot and EvidenceSnapshot source, now separated under user-source; conversational separator excluded, original message retained. No canonical selection or tests.
