# 9h — Quality pipeline validation and filesystem compatibility

Source: `TrueTrace/9h. AI Operator _ Library Doctor_698a9243-9d74-8330-a70b-6dc0acc0fe6a.md`. 81 matched fences; 38 individual historical payloads. All matched fences archived. Heredoc wrappers removed; block directories editorial. Scripts are historical evidence, not current instructions.

## Findings
- Five persistence replacements, two quality runner replacements, EC decimal scoring, QualityObject schema/object/builder changes and development scripts recovered.
- Historical runs report three persisted QualityObjects, including removable-media output. Printed records show missing_primary_video_stream weight 0.40 and missing_primary_audio_stream weight 0.20 for all three. These are missing-evidence penalties, not proof of missing media streams. Decimal half-up quantization to two places gives 0.40 for these weights.
- Filename encoding replaces colon with underscore only at filesystem boundary; JSON canonical ID remains unchanged. Earlier no-op CLI invocation returned zero without doing work; actual main entrypoint added. Historical truncated heredocs and test coverage gaps preserved.
- Final persistence checks existing bytes and recomputes ID, but validation hook is optional and catches import errors. It trusts object-provided serialization and recomputation; does not independently verify serialized content. Existence check followed by os.replace permits concurrent overwrite; directory fsync absent. Atomic rename is not proof of write-once or crash durability. ID filename transformation does not validate full BLAKE3 format.
- Final CLI checks embedded snapshot IDs against requested IDs and filters evidence by snapshot and file hash. It does not recompute snapshot IDs, validate full schemas, enforce complete file coverage or reject duplicate matches. Invalid JSON is silently skipped; partial results can succeed. Traversal order not explicitly sorted; no transactional batch rollback.
- EC decimal arithmetic corrects floating-point artifacts, but negative/nonfinite weights and upper bound remain unvalidated. Header-only evidence limitation remains. Schema changes require reconciliation with earlier locked-schema declarations.
- Historical targeted persistence and runner tests pass; handoff claims full suite passes. No independent replay. Filename/JSON identity invariant test explicitly deferred to 9i.
- No verified quality comparison accuracy, live governed correction or model inference. Actual persisted JSON bytes not reconstructed from incomplete output.

## Provenance
| File | Source opening fence or excerpt line |
|---|---:|
| block-03/dev-script.py | 1134 |
| block-04/dev-script.py | 1243 |
| block-05/dev-script.py | 1318 |
| block-06/dev-script.py | 1385 |
| block-08/dev-script.py | 1516 |
| block-11/dev-script.py | 1793 |
| block-14/persist.py | 2192 |
| block-16/persist.py | 2472 |
| block-18/dev-script.py | 2790 |
| block-19/dev-script.py | 2932 |
| block-20/dev-script.py | 3065 |
| block-23/dev-script.py | 3416 |
| block-25/dev-script.py | 3654 |
| block-26/dev-script.py | 3748 |
| block-28/dev-script.py | 4001 |
| block-29/dev-script.py | 4112 |
| block-30/dev-script.py | 4204 |
| block-31/dev-script.py | 4320 |
| block-32/ec.py | 4402 |
| block-34/dev-script.py | 4561 |
| block-37/quality_object_schema_v1.json | 4789 |
| block-38/object.py | 4877 |
| block-39/build.py | 5012 |
| block-41/dev-script.py | 5091 |
| block-42/dev-script.py | 5150 |
| block-44/dev-script.py | 5347 |
| block-45/dev-script.py | 5424 |
| block-46/persist.py | 5519 |
| block-47/dev-script.py | 5715 |
| block-50/persist.py | 5850 |
| block-53/dev-script.py | 6060 |
| block-66/dev-script.py | 6488 |
| block-67/dev-script.py | 6711 |
| block-68/quality_snapshot.py | 6858 |
| block-70/dev-script.py | 7186 |
| block-71/persist.py | 7267 |
| block-72/quality_snapshot.py | 7476 |
| HANDOFF-9i.md | 8230 |
