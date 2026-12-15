# 9d — Episodic diagnosis reconciliation

Source: `TrueTrace/9d. AI Operator _ Library Doctor_69815a35-efa8-8330-bc74-71c2b9a84017.md`. 23 matched fences; six full harness replacements and one historical handoff excerpt preserved. Remaining fences archived. Editorial version suffixes.

## Findings
- dev_diagnosis_test replaces dev_movies_test by historical instruction; no canonical runtime installation in recovery.
- Episodic candidates use embedded season/episode tags, chapter structure, duration clusters of at least three evidence objects within 5% tolerance, and weak 18–90 minute duration window. Aggregate POSSIBLE_EPISODIC_CONTENT is diagnostic only, not proof of mislabel or identity.
- Historical full pytest progress reaches 100%; three-file live run first verifies POSSIBLE_SAME_RUNTIME, then verifies POSSIBLE_EPISODIC_CONTENT and POSSIBLE_SAME_RUNTIME. Final replacement follows that successful run; final rerun pending at handoff.
- Embedded metadata can be wrong or manipulated; chapter and duration heuristics can flag movies. Three similar durations do not establish episodic identity. No ground-truth precision/recall evaluation.
- Scope still lists DUPLICATE and QUALITY_DIVERGENCE despite episodic finding; scope enforcement unresolved. No actual comparison of content type to declared library placement, so mislabel detection not established.
- Expected-code verification still mirrors implementation and assumes one finding per category for duplicate/runtime groups. Incomplete probe coverage may still resolve baseline. Earlier report overwrite, synthetic provenance and file stability gaps remain.
- No local model inference, correction planning or execution demonstrated.
- Handoff excerpt starts at charter heading; preceding conversation remains in original export. Historical lock assertions not independently ratified.

## Provenance
| File | Opening fence line |
|---|---:|
| dev_diagnosis_test-v1.py | 1702 |
| dev_diagnosis_test-v2.py | 2894 |
| dev_diagnosis_test-v3.py | 3721 |
| dev_diagnosis_test-v4.py | 5182 |
| dev_diagnosis_test-v5.py | 5913 |
| dev_diagnosis_test-v6.py | 6724 |
| HANDOFF-9e.md | 7549 (unfenced charter excerpt) |
