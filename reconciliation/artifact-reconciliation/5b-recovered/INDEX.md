# 5b recovery index

Source: `TrueTrace/5b. Safety, Dry-Run & Human Approval System_697eb8ab-b864-832a-bcf4-49054cb082be.md`. Historical assistant-issued payloads, not verified final on-disk files. Version suffixes are recovery labels. The second init payload is an export snippet, not necessarily a complete replacement.

| File | Opening fence line | Characters |
|---|---:|---:|
| __init__-v1.py | 215 | 225 |
| PlanSchema_1-v1.json | 238 | 1632 |
| ApprovalRecordSchema_1-v1.json | 322 | 1047 |
| RejectionRecordSchema_1-v1.json | 379 | 1975 |
| validate-v1.py | 473 | 8053 |
| test_safety_core_model-v1.py | 706 | 3587 |
| PlanSchema_2-v1.json | 941 | 6812 |
| ApprovalRecordSchema_2-v1.json | 1213 | 980 |
| RejectionRecordSchema_2-v1.json | 1255 | 2038 |
| validate-v2.py | 1341 | 9212 |
| test_safety_plan_schema_v2-v1.py | 1580 | 4368 |
| RejectionRecordSchema_1-v2.json | 2004 | 4069 |
| rejection-v1.py | 2192 | 3268 |
| __init__-v2.py | 2315 | 91 |
| test_safety_rejection_record_schema-v1.py | 2333 | 2653 |
| PlanSchema_2-v2.json | 2492 | 6349 |
| ApprovalRecordSchema_1-v2.json | 2699 | 2835 |
| validate-v3.py | 2816 | 11654 |
| test_safety_plan_schema_v2-v2.py | 3095 | 5838 |

Later patches and handoff preserved separately. Hash-enforced mode was initially proposed to fail closed until hashing existed, then changed to allow validation without recomputation in Task 1. This is a bootstrap-only gap, not execution authorization. The final handoff acknowledges canonical hashing, dry-run, execution gate and integration harness absent. Schema versions 1 and 2 coexist in historical proposals; do not silently merge. No runtime tests reproduced.


## 5b understanding-first recovery — 2026-12-15

Four governing/evidence archives preserved under `recovered_artifacts/697eb8ab-b864-832a-bcf4-49054cb082be/`: locked core object contracts, user-adopted action-ID and hash-mode amendments, historical source tree and implementation assessment, charter and final 5c handoff. Plan is the sole approvable object; ApprovalRecord is the sole recorded approval; RejectionRecord is mandatory on blocked plans/approvals. Historical tree shows safety schemas, validators, rejection builder and tests existed; contents and test success not independently established. Canonical hashing, dry-run and execution gating remained unfinished at handoff. Earlier 19 source payloads remain preserved without merging versions. No runtime work. Next: 5c.
