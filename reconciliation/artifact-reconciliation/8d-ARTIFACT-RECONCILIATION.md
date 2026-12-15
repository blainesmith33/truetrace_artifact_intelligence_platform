# 8d — Advisory import-boundary enforcement and final hardening

Source: `TrueTrace/8d_ Advisory Intelligence Layer (local AI intelligence layer)_697fe2bd-c4dc-8333-a1c2-c8620e61c77a.md`. Seven matched fenced payloads; four individually preserved, three test command blocks archived separately. Historical versions, not canonical installation.

## Findings
- Initial AST scanner default-denies internal top-level dependencies; revision 2 allows run_library because post_run imports it; revision 3 adds relative escape detection. Allowed advisory, core, util, schema, policy, termination, run_library. Explicit forbidden identity, quality, dupe_mislabel, evidence, archive, safety, runners, storage, provenance.
- Historical output shows initial failure then 54 passing advisory test dots and full-suite completion. No independent replay or exact full-suite count.
- Final scanner ignores ImportFrom with module exactly aletheia_forensis, so from aletheia_forensis import identity bypasses default-deny. Dynamic imports and transitive dependencies are not inspected. Tests excluded from scan; missing/empty advisory root can pass vacuously. No negative fixture tests of scanner behavior in recovered file. Relative escape check is static only.
- Allowing run_library and termination permits indirect authoritative dependency; static guard does not prove runtime inertness, side-effect freedom or complete non-consumption.
- Handoff claims core and advisory complete, locked, provably inert; these are historical assertions, not independent conformance. Earlier 8b/8c gaps remain.
- Handoff explicitly states no AI doctor, no local AI correction-plan producer and no unified scan/diagnose/propose/approve/execute loop yet. These are Subsystem 9 objectives, not implemented capabilities.
- User explicitly freezes chat at end and rejects assistant renaming of user-owned chat titles. No chat title changes made in recovery.

## Provenance
| File | Opening fence line |
|---|---:|
| test_advisory_import_boundary-v1.py | 169 |
| test_advisory_import_boundary-v2.py | 443 |
| test_advisory_import_boundary-v3.py | 793 |
| HANDOFF-9a.md | 2011 |
