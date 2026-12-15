# Subsystem 3b — Artifact-Level Reconciliation Record

Source conversation: `3b. Quality Assessment Engine (PQ / EC)` (`697e4cb2-3f2c-8330-9519-ee6a2261ea5a`).

## Raw extraction
- Visible fenced payloads: 109.
- Path-referenced candidate blocks: multiple versions of EC, PQ, QualityObject, compare/build, schemas, tests and shared core helpers.
- Limited credential-pattern scan: zero matches in extracted fenced payload bodies.

## Standalone candidates reconstructed
19 versioned candidates are stored under `recovered_artifacts/697e4cb2-3f2c-8330-9519-ee6a2261ea5a/standalone-candidates/`:
- QualityObject schema v1 and schema validator.
- EC implementation versions v1–v5.
- QualityObject implementation versions v1–v3.
- Quality errors, PQ derivation, comparison and comparison builder.
- Quality builder versions v1/v2.
- Quality smoke runner.
- QualityObject schema, builder and comparison tests.

These are preserved as historical candidates with source message IDs and payload ordinals; none are current canonical source.

## Important locked behavior evidenced
- EC begins at 1.0 and is penalty-based.
- Penalty values are read from PolicySnapshot; no hardcoded penalty defaults are allowed.
- Missing required policy penalty configuration is treated as a structural hard-stop in later implementation discussion.
- PQ is visual-dominant, ordinal, and must be monotonic; a downgrade raises a hard-stop exception.
- Minimum evidence gating can produce PQ UNKNOWN.
- Comparison uses PQ first, then EC when PQ does not distinguish; insufficient evidence produces UNKNOWN.
- QualityObject construction binds EvidenceObject and determinism data; comparison artifacts bind the compared QualityObject IDs.

## Version and integration conflicts
1. `quality/ec.py` changes repeatedly as additional missing-probe penalties are added. Versions v1–v5 are separately preserved; they must be merged only by understanding each change and the final policy contract.
2. `quality/object.py` has multiple complete implementations. The canonical form and `evidence_ids` container type were corrected during the conversation.
3. Shared core primitives are missing at one checkpoint. The conversation introduces `core/ids.py`, `core/hashing.py` and `core/serialization.py` to resolve import and hash consistency problems.
4. The import paths and names for BLAKE3 hashing/serialization change during implementation. Avoid accepting helper names from an earlier candidate without checking the matching core version.
5. EC penalty codes and test cases accumulate over successive messages; a later full replacement may include earlier conditions, while append-only test snippets may be partial.
6. PolicySnapshot penalty configuration is the authority; the code must not invent defaults. This must be checked against Subsystem 1 policy schema and later 9g/QualityObject compatibility work.

## Current canonical comparison
No application source or tests are present in the current TrueTrace repository. Historical test claims cannot be reproduced here.

## Remaining
- Reconcile EC v1–v5 into a chronological change ledger with exact penalty-code additions and conditions.
- Compare QualityObject v1–v3 and schema/validator contracts.
- Extract remaining full test files and any missing shared-core modules.
- Reconcile 3a/3b/3c and 9g PolicySnapshot/EC compatibility.
- Recover original source tree and run the full tests before declaring Subsystem 3 complete.


## 3b governance-first recovery checkpoint — 2026-12-15

113 raw/active nodes, 84/85 visible text bodies matched Markdown, 109/109 fenced bodies matched raw by containment. Thirteen original governance and implementation evidence messages archived, including unmatched body (fba1d39). Locked status and authoritative tree preserved independently; twelve additional source files recovered, including missing builder v2, signals, core helpers and tests. Existing standalone directory contains 18 files rather than reported 19. Historical version register records EC and QualityObject chronology without merging. No original repository recovery, implementation or runtime testing. Bounded recovery continuation complete; exhaustive extraction and cross-conversation equivalence not certified. Next: 3c.
