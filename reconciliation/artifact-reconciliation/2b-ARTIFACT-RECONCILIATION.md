# Subsystem 2b — Artifact-Level Reconciliation Record

Source conversation: `2b. Identity Resolution & Cut Logic` (`697e2fcc-9d90-8332-9c6c-a217cd677a5b`).

## Raw extraction
- Visible fenced payloads: 75.
- Path-referenced candidates include IdentityObject schema, identity IDs/builders, object validation, invariant tests, build tests and schema patches.
- Limited credential-pattern scan: zero matches in extracted fenced payload bodies.

## Standalone artifacts reconstructed
Stored under `recovered_artifacts/697e2fcc-9d90-8332-9c6c-a217cd677a5b/standalone-candidates/`:
- IdentityObject schema replacement v2.
- Identity ID derivation v1 and v2.
- IdentityObject builder v1.
- IdentityObject validator/object v1 and v2.
- Identity ID tests v1 and v2.
- IdentityObject invariant tests v1 and v2.
- IdentityObject build tests v1.

All files include source message ID, payload ordinal and original path.

## Key implementation findings
1. **Schema path correction:** The actual schema path identified by the test loader is `src/aletheia_forensis/schema/schemas/identity_object.schema.json`. Other paths in the discussion are mistaken alternatives or historical path drift.
2. **UNKNOWN sentinel bug:** A JSON Schema `oneOf` with a generic string branch and a separate `UNKNOWN` branch overlaps; `UNKNOWN` validates against both. The repair makes the normal-string branch explicitly exclude the sentinel.
3. **Schema syntax repair:** A missing comma after `evidence_ids.minItems` is recorded and corrected in the full replacement payload.
4. **ID derivation:** IdentityObject ID material is copied without its declared ID field before deterministic derivation; tests explicitly enforce that declared IDs match the derived value.
5. **Identity module split:** IDs, build and object validation are separate modules, with tests for determinism, schema version, mutation and caller-supplied IDs.

## Version and compatibility questions
- 2a contains a different historical IdentityObject contract and a CutDescriptor schema. 2b's full schema replacement is later and should be reconciled with the locked 2a spec and user IdentityScope patch.
- Multiple versions of `identity/ids.py`, `identity/object.py` and invariant tests are preserved. The latest candidate in 2b is not automatically the final implementation without checking 2c/later cross-subsystem changes.
- `identity_id`, `identity_object_id` and any identity-decision identifier must remain semantically distinct; do not collapse them based on similar names.
- The `UNKNOWN` sentinel and BLAKE3-prefixed ID format are now explicit schema concerns.

## Current canonical comparison
The current TrueTrace repository has no application source or test suite. All recovered files remain historical candidates and cannot be certified as the current implementation.

## Remaining
1. Reconcile 2a/2b identity contracts and schema versions.
2. Check 2c for further identity/cut hardening or supersession.
3. Reconstruct the final schema, builder, ID and validation test set as a coherent versioned package only after full source comparison.
4. Reproduce tests in the original environment once recovered.


## 2b artifact recovery checkpoint — 2026-12-15

Governance-first recovery: original user locked status declaration (4dcc9ed), ten active contract-bearing messages and four alternate text messages (097d837), user source/evidence and three unmatched Markdown bodies (28bb820). 75/75 existing fenced bodies matched raw messages by containment; 60/63 visible text bodies matched Markdown. Eleven existing standalone candidates located and payload containment register recorded. Four original user artifacts and unwrapped replacement schema preserved. Structural comparison of 2a payload 38 and 2b payload 43 identifies only the cut_descriptor_id oneOf sentinel exclusion change (2b257c1). Original user schema parses as JSON despite historical missing-comma claim. Locked status declaration appears in implementation chat while referring to future 2b; provenance inconsistency retained. No runtime work or canonical selection. Next conversation 2c if present, otherwise 3a; verify tree before proceeding. Exhaustive extraction and non-text tool payload reconciliation not certified.
