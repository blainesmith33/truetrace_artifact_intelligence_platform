# Project Index B — Toolchain manifest and library runner integration recovery

Source: `TrueTrace/Aletheia Forensis b_ The Reel Forensics Engine – Project Index_697e5b61-fdf8-8325-b025-e8c78470ea2c.md`. 99 matched fences, 104 heading-delimited speaker segments preserved in batches. Editorial filenames and block directories. Historical commands and placeholders are not current instructions.

## Findings
- Toolchain manifest package, schema, ID primitives, platform fingerprint, builder, strict validator, persistence and test revisions recovered. Eight full run_library.py revisions, Movies/TV shell wrapper, naming proposals and recovery handoffs preserved.
- Historical full pytest progress twice reaches 100%; three manifest tests fail because fixtures use nonhex p identifiers; corrected tests show six passing dots twice. No independent replay or exact full-suite count.
- Manifest identity excludes created_utc but persistence compares entire canonical payload, so repeated builds with same core and different timestamp collide. Check-then-replace and predictable temporary path do not guarantee concurrent write-once semantics. Filename uses colon-bearing ID, later changed in subsystem history.
- Final runner catches manifest persistence error and reuses existing object if embedded ID matches, without independently validating/recomputing existing bytes. Default ffprobe version unknown and zero hash are synthetic provenance, not actual toolchain measurement.
- Final runner uses dynamic builder/runner resolution and supported-kwargs filtering; can silently omit required semantic bindings. Evidence snapshot uses empty extractors list; hashing and later evidence extraction separate, stable source verification not demonstrated. Run index direct write may overwrite same ID with changed timestamp; no strict schema validation or atomic persistence shown.
- Final runner enumerates files, hashes, persists snapshot and evidence, calls quality and duplicate clustering, writes run index. Does not establish full identity/mislabel resolution, archive integration, Safety approval, claim termination or mutation execution. No successful final end-to-end run established by replacement code alone.
- Historical runtime failures include incorrect root_policy_dir and missing schema_version, multiple replacements and in-place edits despite full-file replacement policy. Placeholder commands preserved only as evidence. Historical tree 36 directories/204 files, later handoff 41/246; not current inventory.
- Naming template sketches and handoffs separate descriptive presentation from authority. Final recovery handoff explicitly records user-reported disruption and conflation of naming with termination. Its claims that core is fully verified and only naming/execution remains are historical assertions, not established by recovery; earlier subsystem reports identify unresolved conformance gaps.
- No original repository exists per user clarification. Recovered code not installed or executed. Raw JSON equivalence, exact turn boundaries and original persisted artifact bytes remain unverified.

## Provenance
| File | Source opening line |
|---|---:|
| block-00/historical-payload.txt | 1316 |
| block-01/historical-payload.txt | 1410 |
| block-02/historical-payload.txt | 1419 |
| block-03/historical-payload.txt | 1438 |
| block-04/historical-payload.txt | 1499 |
| block-05/historical-payload.txt | 1883 |
| block-06/historical-payload.txt | 1946 |
| block-07/historical-payload.txt | 2033 |
| block-08/historical-payload.txt | 2139 |
| block-09/historical-payload.txt | 2150 |
| block-10/historical-payload.txt | 2188 |
| block-11/historical-payload.txt | 2194 |
| block-12/historical-payload.txt | 2231 |
| block-13/historical-payload.txt | 2410 |
| block-14/historical-payload.txt | 2497 |
| block-15/historical-payload.txt | 2648 |
| block-16/historical-payload.txt | 2698 |
| block-17/historical-payload.txt | 2743 |
| block-18/historical-payload.txt | 2905 |
| block-19/historical-payload.txt | 2924 |
| block-20/historical-payload.txt | 3014 |
| block-21/primitives.py | 3194 |
| block-22/historical-payload.txt | 3349 |
| block-23/historical-payload.txt | 3380 |
| block-24/historical-payload.txt | 3392 |
| block-25/historical-payload.txt | 3419 |
| block-26/__init__.py | 3444 |
| block-27/schema.py | 3470 |
| block-28/platform.py | 3480 |
| block-29/build.py | 3504 |
| block-30/validate.py | 3587 |
| block-31/persist.py | 3677 |
| block-32/toolchain_manifest.schema.json | 3751 |
| block-33/historical-payload.txt | 3820 |
| block-34/test_toolchain_manifest_id.py | 3852 |
| block-35/test_toolchain_manifest_schema_v1.py | 3884 |
| block-36/test_toolchain_manifest_persist.py | 3921 |
| block-37/historical-payload.txt | 3973 |
| block-38/test_toolchain_manifest_schema_v1.py | 4506 |
| block-39/test_toolchain_manifest_persist.py | 4550 |
| block-40/test_toolchain_manifest_id.py | 4609 |
| block-41/historical-payload.txt | 4657 |
| block-42/run_library.py | 4698 |
| block-43/run_library.py | 5091 |
| block-44/historical-payload.txt | 5399 |
| block-45/run_library.py | 5456 |
| block-46/historical-payload.txt | 5746 |
| block-47/historical-payload.txt | 5752 |
| block-48/historical-payload.txt | 5838 |
| block-49/historical-payload.txt | 5849 |
| block-50/historical-payload.txt | 5856 |
| block-51/historical-payload.txt | 5887 |
| block-52/historical-payload.txt | 5893 |
| block-53/historical-payload.txt | 5911 |
| block-54/historical-payload.txt | 5966 |
| block-55/historical-payload.txt | 5976 |
| block-56/historical-payload.txt | 5994 |
| block-57/historical-payload.txt | 6038 |
| block-58/historical-payload.txt | 6068 |
| block-59/historical-payload.txt | 6080 |
| block-60/historical-payload.txt | 6129 |
| block-61/historical-payload.txt | 6138 |
| block-62/historical-payload.txt | 6151 |
| block-63/historical-payload.txt | 6157 |
| block-64/historical-payload.txt | 6163 |
| block-65/historical-payload.txt | 6184 |
| block-66/historical-payload.txt | 6190 |
| block-67/historical-payload.txt | 6201 |
| block-68/historical-payload.txt | 6207 |
| block-69/historical-payload.txt | 6213 |
| block-70/run_library.py | 6523 |
| block-71/historical-payload.txt | 6801 |
| block-72/historical-payload.txt | 6808 |
| block-73/historical-payload.txt | 6845 |
| block-74/historical-payload.txt | 6854 |
| block-75/historical-payload.txt | 6870 |
| block-76/historical-payload.txt | 6876 |
| block-77/historical-payload.txt | 6883 |
| block-78/run_library.py | 6913 |
| block-79/historical-payload.txt | 7267 |
| block-80/run_library.py | 7328 |
| block-81/historical-payload.txt | 7671 |
| block-82/run_library.py | 7698 |
| block-83/run_library.py | 8172 |
| block-84/historical-payload.txt | 8625 |
| block-85/historical-payload.txt | 9318 |
| block-86/historical-payload.txt | 9359 |
| block-87/historical-payload.txt | 9388 |
| block-88/NAMING-HANDOFF.md | 9637 |
| block-89/NAMING-TEMPLATES-HANDOFF.md | 9958 |
| block-90/historical-payload.txt | 10192 |
| block-91/historical-payload.txt | 10344 |
| block-92/historical-payload.txt | 10354 |
| block-93/historical-payload.txt | 10485 |
| block-94/historical-payload.txt | 10636 |
| block-95/historical-payload.txt | 10643 |
| block-96/INDEX-C-HANDOFF.md | 10659 |
| block-97/historical-payload.txt | 10930 |
| block-98/INDEX-C-RECOVERY-HANDOFF.md | 10970 |
| context/segments-001-020.md | 10 |
| context/segments-021-040.md | 2063 |
| context/segments-041-060.md | 5055 |
| context/segments-061-080.md | 6892 |
| context/segments-081-100.md | 9625 |
| context/segments-101-104.md | 10939 |
