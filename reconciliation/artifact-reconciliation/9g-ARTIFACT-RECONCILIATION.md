# 9g — Quality assessment integration reconciliation

Source: `TrueTrace/9g. AI Operator _ Library Doctor_698808d4-4390-832a-a5e5-143daae7c5f3.md`. 111 matched fences; 40 individual historical payloads. All matched fences archived. Block numbers and filenames are editorial recovery labels; temporary scripts are historical experiments, not current instructions.

## Findings
- Schema validator, duplicate object and cluster revisions, quality snapshot runner, signals, EC, enums, QualityObject and development integration scripts preserved. Historical misspelled indentity_scope.py rename recorded in archive.
- Historical tests failed on enum-vs-float EC, missing penalties_applied and string-vs-record penalties; later 14-dot passing output. Handoff claims full pytest passes, but independent complete suite coverage not established.
- Final EC requires penalty mapping, accepts top-level or nested policy shape; top-level takes precedence if both present. Empty mapping yields 1.0 even for missing primary streams. Negative weights can increase score above 1; no finite/range validation, only lower clamp. Header-only EvidenceObjects lack primary stream fields by design, so missing evidence cannot establish actual missing streams or media quality.
- Quality runner introspects builder signature and adapts arguments; does not independently verify snapshot IDs or evidence content. Derived determinism envelope uses supplied evidence fields; provenance integrity not established by shape alone.
- QualityObject canonical evidence_ids list and recomputation hook repaired; class remains mutable and retains caller-owned determinism mapping. Persistence recomputation is not proof of deep immutability.
- Historical derived policy snapshot ID blake3:26b3e7bab060152aec0d0f1d33f61d4b14326d035cdb092d5d7b3773ba358e34 with policy.ec_penalties={} reported persisted. Original policy ID blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1. Preserve derivation script, not fabricate actual snapshot bytes. Final quality rerun pending 9h.
- Live diagnosis verified POSSIBLE_EPISODIC_CONTENT and POSSIBLE_SAME_RUNTIME, evidence snapshot blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954. No independent replay.
- No verified end-to-end quality ranking, approved live correction or model inference. Historical locked/immutable claims and no-other-blocker assertion require reconciliation with recovered code.

## Provenance
| File | Source opening fence or excerpt line |
|---|---:|
| block-028/dev_movies_glue_v2.py | 3497 |
| block-031/dev_movies_glue_v3.py | 3887 |
| block-037/validate.py | 4463 |
| block-040/duplicate_object.py | 4726 |
| block-046/duplicate_cluster.py | 6262 |
| block-060/quality_snapshot.py | 7600 |
| block-062/duplicate_cluster.py | 8484 |
| block-063/quality_snapshot.py | 8967 |
| block-071/signals.py | 10156 |
| block-073/ec.py | 10422 |
| block-077/enums.py | 10793 |
| block-080/enums.py | 11152 |
| block-081/ec.py | 11183 |
| block-084/ec.py | 11458 |
| block-086/ec.py | 11699 |
| block-104/ec.py | 13518 |
| block-108/object.py | 14019 |
| duplicate_cluster-standalone.py | 5426 |
| dev-script-block-24.py | 2727 |
| dev-script-block-26.py | 3108 |
| dev-script-block-55.py | 7120 |
| dev-script-block-57.py | 7275 |
| dev-script-block-65.py | 9125 |
| dev-script-block-66.py | 9249 |
| dev-script-block-68.py | 9507 |
| dev-script-block-69.py | 9689 |
| dev-script-block-72.py | 10309 |
| dev-script-block-74.py | 10542 |
| dev-script-block-79.py | 10836 |
| dev-script-block-95.py | 12586 |
| dev-script-block-96.py | 12712 |
| dev-script-block-97.py | 12815 |
| dev-script-block-99.py | 12935 |
| dev-script-block-100.py | 12978 |
| dev-script-block-101.py | 13129 |
| dev-script-block-102.py | 13279 |
| dev-script-block-103.py | 13395 |
| dev-script-block-106.py | 13644 |
| dev-script-block-110.py | 14157 |
| HANDOFF-9h.md | 14636 |
