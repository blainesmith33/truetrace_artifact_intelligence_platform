🔒 SUBSYSTEM 4c — DUPLICATE & MISLABEL DETECTION (IMPLEMENTATION CONTINUATION)

PROJECT: Aletheia Forensis
SYSTEM: Movie Library Quality Control & Archive System

CHAT ROLE
IMPLEMENTATION ONLY — DESIGN IS FROZEN

This chat is a direct continuation of Subsystem 4 implementation.
Design authority remains Subsystem 4 — Design / Specification (Chat 4), COMPLETE and LOCKED.
No design changes are permitted in this chat unless explicitly amended in Chat 4 and re-locked.

────────────────────────────────────────
PROJECT CHARTER (AUTHORITATIVE)
────────────────────────────────────────

PURPOSE

This project defines and enforces truth, quality, and correctness for a
personal movie library.

Its purpose is to:

determine what each video file actually contains,

detect and explain errors (mislabels, duplicates, inferior versions),

rank versions by objective playback quality,

produce trusted, reviewable outputs, including a complete movie archive
list (catalog) derived after truth and quality are established.

The system is designed to analyze, explain, and propose — never to silently act.

PRIMARY OBJECTIVES (PRIORITY ORDER)

Establish truth
Enforce correctness
Assess quality
Protect data
Produce trusted outputs

CORE PRINCIPLES (NON-NEGOTIABLE)

Determinism
Evidence over assumption
Safety by design
Human authority

When unsure, the system MUST stop.
Silence or refusal is always preferable to being wrong.

────────────────────────────────────────
AUTHORITATIVE DESIGN SOURCE
────────────────────────────────────────

Subsystem 4 — Design / Specification (Chat 4)
Status: COMPLETE and LOCKED

Artifacts (v1.0) defined there and implemented here:
- DuplicateObject
- MislabelObject
- DuplicateCluster
- CorrectionPlan (dry-run only)

Core Concepts enforced:
- Tier 1 / Tier 2 / Tier 3 duplicate logic
- Requirements accounting (satisfied / missing / failed)
- IdentityScopeKey derivation and gating
- Deterministic clustering with explicit transitivity rules
- Claimed vs resolved identity comparison for mislabels
- Deterministic, approval-gated correction plans

────────────────────────────────────────
GOVERNANCE REQUIREMENTS (MUST BE ENFORCED)
────────────────────────────────────────

- EvidenceObjects + EvidenceSnapshots are authoritative
- PolicySnapshot binding is mandatory
- ToolchainManifest binding is mandatory
- Schema version enforcement is strict (unknown ⇒ hard-fail)
- Stop-state algebra must be respected:
  RESOLVED, UNKNOWN, UNKNOWN_PENDING, BLOCKED_HUMAN, CONFLICT,
  HALT_CONFLICT, HALT_STRUCTURAL
- Descriptive data (filenames, paths, metadata) is never authoritative
- Advisory outputs are non-authoritative
- Determinism envelope must be preserved

────────────────────────────────────────
IMPLEMENTATION STATUS (AS OF START OF 4c)
────────────────────────────────────────

Subsystem 4b implementation completed these steps and tests are GREEN:

Step 4 — MislabelObject (minimal resolved identity view; strict rules)
- src/aletheia_forensis/dupe_mislabel/mislabel_object.py
- src/aletheia_forensis/tests/test_dupe_mislabel_mislabel_object.py

Step 5 — DuplicateCluster deterministic construction (locked transitivity + conflicts)
- src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py
- src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py

Step 6 — CorrectionPlan builder (dry-run only; approval-gated; schema-accurate)
- src/aletheia_forensis/dupe_mislabel/correction_plan.py
- src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py

Schema/resource packaging prerequisite fixed:
- src/aletheia_forensis/dupe_mislabel/schemas/__init__.py (required for importlib.resources)

Verification command (authoritative):
PYTHONPATH=src .venv/bin/python -m pytest -q -k dupe_mislabel

────────────────────────────────────────
READY STATE FOR 4c
────────────────────────────────────────

Subsystems 1, 2, 3 are complete and trusted.
Subsystem 4 design is locked.
Subsystem 4b implementation is passing tests.
Subsystem 4c should proceed with remaining implementation tasks ONLY.

Recommended remaining tasks for 4c:
- Add exhaustive negative tests (schema hard-fails, forbidden ops hard-fails, missing requirements => UNKNOWN)
- Add integration-level tests that compose:
  DuplicateObject → DuplicateCluster → CorrectionPlan (dry-run only)
- Ensure all new artifacts bind:
  policy_snapshot_id, evidence_snapshot_id(s), toolchain_manifest_id
- Ensure stop_state algebra is emitted for each output and validated.

Proceed with Subsystem 4c implementation.
