# 8b — Advisory Intelligence Layer artifact reconciliation

Source: `TrueTrace/8b_ Advisory Intelligence Layer (local AI intelligence layer)_697fb974-c0c0-832a-930b-937aac19faf9.md`. Targeted active-branch Markdown recovery; 103 matched fenced blocks. 47 individually preserved historical payloads. Editorial version suffixes distinguish replacements; build-partial-v2 is explicitly incomplete. No canonical runtime installed.

## Findings

- Two schemas, packet/retrieval builders and validators, deterministic IDs, explanation and presentation helpers, optional runner, CLI, post-run wrapper and tests are preserved.
- Final terminal output shows 14 advisory test dots and full-suite completion; historical tree 57 directories / 382 files. No independent replay or exact full-suite count.
- Non-consumption test is literally assert True; it does not inspect imports or prove isolation.
- Wrapper inertness test compares termination equality for one claim fixture, not byte-identical output across the complete media pipeline. Caller supplies snapshot and stop-state bindings independently of termination; no cross-check against claims is shown. Advisory exceptions can prevent wrapper return.
- Retrieval validator checks source membership and nonempty excerpt hash/text, not recomputed excerpt hash or retrieval-set ID. Retrieval binding hashes selected IDs, not independently verified content.
- Final packet validator does not recompute packet ID or run language guard; builder does both ID self-check and language guard, but alternate validation paths may bypass them. Failure classes F1–F10 declared, not all enforced.
- No live model inference, actual retrieval engine/cache persistence, LoRA, or full operational media pipeline integration demonstrated. Frozen wrappers are not proof of deep immutability.
- Multiple handoffs preserved; they refer to historical tree and context but do not carry all source contents. Historical lock not newly ratified.
- Schema package __init__.py creation was instructed by touch; no historical file body supplied. Preserve command evidence rather than fabricate contents.

## Provenance

| File | Opening fence line |
|---|---:|
| AdvisoryPacketSchema_1.json | 396 |
| RetrievalSetSchema_1.json | 590 |
| validate-v1.py | 740 |
| ids-v1.py | 1032 |
| build-v1.py | 1201 |
| load.py | 1368 |
| object.py | 1441 |
| test_advisory_validation-v1.py | 1535 |
| retrieval_ids-v1.py | 1692 |
| retrieval_validate.py | 1738 |
| retrieval_object.py | 1790 |
| test_retrieval_set.py | 1835 |
| config.py | 1937 |
| runner-v1.py | 1973 |
| test_inertness-v1.py | 2030 |
| explain.py | 2117 |
| runner-v2.py | 2253 |
| language_guard.py | 2377 |
| hypotheses.py | 2442 |
| build-partial-v2.py | 2506 |
| test_language_guard.py | 2552 |
| presentation.py | 2667 |
| test_non_consumption.py | 2725 |
| LOCK-DECLARATION.md | 2752 |
| build-v3.py | 2830 |
| test_advisory_validation-v2.py | 2959 |
| ids-v2.py | 3162 |
| retrieval_ids-v2.py | 3258 |
| test_advisory_validation-v3.py | 3438 |
| test_inertness-v2.py | 3557 |
| post_run-signature.txt | 4262 |
| post_run-v1.py | 4344 |
| test_run_library_with_advisory_inertness.py | 4686 |
| post_run-v2.py | 4833 |
| cli-v1.py | 5041 |
| test_cli-v1.py | 5172 |
| cli-v2.py | 5314 |
| test_cli-v2.py | 5520 |
| retrieval_binding.py | 5748 |
| validate-v2.py | 6045 |
| test_retrieval_binding_enforcement.py | 6313 |
| test_cli-v3.py | 6481 |
| handoff-v1.md | 7268 |
| handoff-v2.md | 7351 |
| handoff-v3.md | 7721 |
| handoff-v4.md | 8180 |
| handoff-v5.md | 9137 |
