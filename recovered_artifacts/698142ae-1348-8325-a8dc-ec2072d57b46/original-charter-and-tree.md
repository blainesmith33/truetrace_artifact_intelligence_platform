# Original charter and actual repository tree

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9c. AI Operator _ Library Doctor_698142ae-1348-8325-a8dc-ec2072d57b46.raw.json` (blob `ff3e9a55800759c7b45f09c4748e8dfe508acd82`); Markdown blob `2f8062b637f6067ea95547f26aed3900f1da4d86`. Historical evidence only, not new authorization or runtime certification.

## Source user message `014451db-a58d-458f-90fd-0b333dede009`

PROJECT CHARTER (AUTHORITATIVE)
────────────────────────────────────────

PROJECT NAME
Aletheia Forensis — The Reel Forensics Engine

VERSION
Core v1.0 (LOCKED)

STATUS
CORE FORENSIC SYSTEM COMPLETE, VERIFIED, AND FINAL

EFFECTIVE DATE
2026-02-01

────────────────────────────────────────
PURPOSE
────────────────────────────────────────

Aletheia Forensis is a forensic-quality system for determining truth,
correctness, and quality within a personal movie library.

It:
- derives truth from file bytes, not names
- detects duplicates, mislabels, and quality divergence
- produces deterministic, reviewable artifacts
- executes actions only under explicit governance

Accuracy, determinism, and human accountability
override convenience and automation.

────────────────────────────────────────
CORE GOVERNANCE (ALWAYS IN FORCE)
────────────────────────────────────────

- Authoritative vs Descriptive Data
  * Authoritative: file bytes, hashes, snapshots, artifact IDs
  * Descriptive: filenames, paths, folder names
  * Descriptive data MUST NOT influence decisions

- Determinism Envelope
  Outputs are deterministic only when:
    file_hash / file_bytes
    extractor_binary_hash
    extractor_config_hash
    schema_version
    policy_snapshot_id
    evidence_snapshot_id
    toolchain_manifest_id
    model_hash (if any)
    advisory_retrieval_set_id (if any)
  Any change = new artifact IDs

- Snapshot Binding
  Every artifact references immutable:
    evidence_snapshot_id
    policy_snapshot_id

- Stop-State Algebra (Authoritative Set)
  RESOLVED
  UNKNOWN
  UNKNOWN_PENDING
  BLOCKED_HUMAN
  CONFLICT
  HALT_CONFLICT
  HALT_STRUCTURAL

- Advisory Non-Authority
  Advisory data may explain only.
  It MUST NEVER influence authoritative decisions.

────────────────────────────────────────
SUBSYSTEM CONTEXT
────────────────────────────────────────

SUBSYSTEM: 9b — AI Operator / Library Doctor  
ROLE: IMPLEMENTATION + HARDENING (NO CORE DESIGN CHANGES)

Subsystem 9 consumes the *locked forensic core* and produces
non-authoritative diagnostics (DoctorReports).

Operator characteristics:
- IO-free core logic (enforced by import-boundary tests)
- Deterministic
- Snapshot-bound
- Produces DoctorReport artifacts
- Does NOT execute actions yet

────────────────────────────────────────
AUTHORITATIVE CURRENT STATE
────────────────────────────────────────

Core forensic subsystems:
- Evidence, Identity, Quality, Dupe/Mislabel: COMPLETE & LOCKED
- Safety / Approval: COMPLETE & LOCKED
- Termination / Governance: COMPLETE & LOCKED
- Advisory: COMPLETE, inert, locked

Operator groundwork:
- operator/ schemas, validation, IDs, determinism: COMPLETE
- DoctorReportSchema_1.json: VALID, JSON-only
- Deterministic DoctorReport ID construction implemented
- Operator import boundary enforced by tests
- DoctorReport persistence implemented outside operator/

Live harness:
- Canonical regression harness:
  /run/media/deck/20 TB/movies_test
- dev_movies_test.py:
  - walks real filesystem
  - hashes bytes with BLAKE3
  - persists PolicySnapshot
  - persists EvidenceSnapshot
  - persists immutable EvidenceObjects
  - builds DoctorReport via IO-free doctor
  - persists DoctorReport
- This harness is a **mandatory regression gate**

────────────────────────────────────────
WHAT HAS JUST BEEN ADDED (LAST STEPS)
────────────────────────────────────────

1) DoctorReport persistence
   - Canonical JSON
   - Immutable
   - Stored under evidence_store/operator_reports/

2) Live Doctor logic (IO-free):
   - DUPLICATE_CONTENT
     * authoritative: same file_hash
     * stop_state: BLOCKED_HUMAN
   - POSSIBLE_SAME_RUNTIME (NEW)
     * authoritative-derived via ffprobe runtime (from bytes)
     * different hashes, same runtime seconds
     * severity: WARNING
     * stop_state: UNKNOWN_PENDING
     * does NOT assert identity
   - Descriptive paths used ONLY in explanation text

3) Deterministic toolchain_manifest_id
   - Fixed dev-only value:
     toolchain_dev_movies_test_v1

4) Operator README
   - Live harness explicitly required
   - Unit tests alone are insufficient

────────────────────────────────────────
CURRENT ACTIVE WORK
────────────────────────────────────────

You are currently running:

PYTHONPATH=src .venv/bin/python -m aletheia_forensis.dev_movies_test "/run/media/deck/20 TB/movies_test"

This run should now:
- detect byte-identical duplicates
- detect same-runtime different-encode candidates
- emit a DoctorReport with >1 findings
- persist the DoctorReport
- print doctor_findings count

Expected outcome for current dataset:
- DUPLICATE_CONTENT for identical 10,000 BC files
- POSSIBLE_SAME_RUNTIME for the two Adjustment Bureau encodes

────────────────────────────────────────
STRICT CONTINUATION RULES FOR NEXT CHAT
────────────────────────────────────────

THIS IS A CONTINUATION, NOT A NEW TOPIC.

Rules:
- NO essays
- NO re-explaining the project
- NO speculative redesign
- ONE hardening step at a time
- Full-file replacements only when requested
- Treat live harness as authoritative proof
- If unsure, STOP and ask

This chat is deep in Subsystem 9b hardening.
Continue exactly where it left off.

────────────────────────────────────────
END HAND-OFF
────────────────────────────────────────

this is a continuation chat from 9b. you will only acknowledge this message. I will be pasting the tree as it sits now, and the results of the last test run on my hard drive. only acknowledge receipt of message until I say I'm done.

---

## Source user message `f420c5c9-b2fe-4063-8ee8-b51e3f26b552`

(deck@steamdeck aletheia-forensis)$ tree src/aletheia_forensis
src/aletheia_forensis
├── advisory
│   ├── build.py
│   ├── cli.py
│   ├── config.py
│   ├── explain.py
│   ├── hypotheses.py
│   ├── ids.py
│   ├── __init__.py
│   ├── language_guard.py
│   ├── load.py
│   ├── object.py
│   ├── post_run.py
│   ├── presentation.py
│   ├── __pycache__
│   │   ├── build.cpython-313.pyc
│   │   ├── cli.cpython-313.pyc
│   │   ├── config.cpython-313.pyc
│   │   ├── explain.cpython-313.pyc
│   │   ├── ids.cpython-313.pyc
│   │   ├── __init__.cpython-313.pyc
│   │   ├── language_guard.cpython-313.pyc
│   │   ├── load.cpython-313.pyc
│   │   ├── object.cpython-313.pyc
│   │   ├── post_run.cpython-313.pyc
│   │   ├── presentation.cpython-313.pyc
│   │   ├── retrieval_binding.cpython-313.pyc
│   │   ├── retrieval_ids.cpython-313.pyc
│   │   ├── retrieval_validate.cpython-313.pyc
│   │   ├── runner.cpython-313.pyc
│   │   └── validate.cpython-313.pyc
│   ├── retrieval_binding.py
│   ├── retrieval_ids.py
│   ├── retrieval_object.py
│   ├── retrieval_validate.py
│   ├── runner.py
│   ├── schemas
│   │   ├── AdvisoryPacketSchema_1.json
│   │   ├── __init__.py
│   │   ├── __pycache__
│   │   │   └── __init__.cpython-313.pyc
│   │   └── RetrievalSetSchema_1.json
│   ├── tests
│   │   ├── __pycache__
│   │   │   ├── test_advisory_import_boundary.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_advisory_validation.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_cli_contract.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_cli.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_import_boundary.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_inertness.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_language_guard.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_non_consumption.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_retrieval_binding_enforcement.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_retrieval_set.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_run_library_with_advisory_inertness.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_schema_immutability.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_schema_load.cpython-313-pytest-9.0.2.pyc
│   │   │   └── test_schema_loader_isolation.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_advisory_import_boundary.py
│   │   ├── test_advisory_validation.py
│   │   ├── test_cli_contract.py
│   │   ├── test_cli.py
│   │   ├── test_import_boundary.py
│   │   ├── test_inertness.py
│   │   ├── test_language_guard.py
│   │   ├── test_non_consumption.py
│   │   ├── test_retrieval_binding_enforcement.py
│   │   ├── test_retrieval_set.py
│   │   ├── test_run_library_with_advisory_inertness.py
│   │   ├── test_schema_immutability.py
│   │   ├── test_schema_loader_isolation.py
│   │   └── test_schema_load.py
│   └── validate.py
├── archive
│   ├── assemble.py
│   ├── build.py
│   ├── ids.py
│   ├── __init__.py
│   ├── naming.py
│   ├── naming_schemas.py
│   ├── naming_templates.py
│   ├── object.py
│   ├── output.py
│   ├── presentation.py
│   ├── __pycache__
│   │   ├── assemble.cpython-313.pyc
│   │   ├── build.cpython-313.pyc
│   │   ├── ids.cpython-313.pyc
│   │   ├── __init__.cpython-313.pyc
│   │   ├── naming.cpython-313.pyc
│   │   ├── naming_schemas.cpython-313.pyc
│   │   ├── naming_templates.cpython-313.pyc
│   │   ├── object.cpython-313.pyc
│   │   ├── output.cpython-313.pyc
│   │   └── presentation.cpython-313.pyc
│   ├── README.md
│   ├── schemas
│   │   ├── ArchiveEntrySchema_1.json
│   │   ├── ArchiveListSchema_1.json
│   │   ├── CatalogOutputSchema_1.json
│   │   ├── UnresolvedItemEntrySchema_1.json
│   │   └── UnresolvedListSchema_1.json
│   └── tests
│       ├── __pycache__
│       │   ├── test_catalog_assemble.cpython-313-pytest-9.0.2.pyc
│       │   ├── test_catalog_build.cpython-313-pytest-9.0.2.pyc
│       │   └── test_naming_renderer.cpython-313-pytest-9.0.2.pyc
│       ├── test_catalog_assemble.py
│       ├── test_catalog_build.py
│       └── test_naming_renderer.py
├── core
│   ├── constants.py
│   ├── hashing.py
│   ├── ids.py
│   ├── __pycache__
│   │   ├── constants.cpython-313.pyc
│   │   ├── hashing.cpython-313.pyc
│   │   ├── ids.cpython-313.pyc
│   │   └── serialization.cpython-313.pyc
│   └── serialization.py
├── dev_movies_test.py
├── dev_smoke.py
├── dev_smoke_quality.py
├── dupe_mislabel
│   ├── canonical.py
│   ├── correction_plan.py
│   ├── duplicate_cluster.py
│   ├── duplicate_object.py
│   ├── ids.py
│   ├── indentity_scope.py
│   ├── __init__.py
│   ├── mislabel_object.py
│   ├── __pycache__
│   │   ├── canonical.cpython-313.pyc
│   │   ├── correction_plan.cpython-313.pyc
│   │   ├── duplicate_cluster.cpython-313.pyc
│   │   ├── duplicate_object.cpython-313.pyc
│   │   ├── ids.cpython-313.pyc
│   │   ├── __init__.cpython-313.pyc
│   │   └── validate.cpython-313.pyc
│   ├── schemas
│   │   ├── correction_plan.schema.json
│   │   ├── duplicate_cluster.schema.json
│   │   ├── duplicate_object.schema.json
│   │   ├── __init__.py
│   │   ├── mislabel_object.schema.json
│   │   └── __pycache__
│   │       └── __init__.cpython-313.pyc
│   └── validate.py
├── evidence
│   ├── gap.py
│   ├── __init__.py
│   ├── object.py
│   ├── __pycache__
│   │   ├── gap.cpython-313.pyc
│   │   ├── __init__.cpython-313.pyc
│   │   ├── object.cpython-313.pyc
│   │   └── snapshot.cpython-313.pyc
│   └── snapshot.py
├── identity
│   ├── build.py
│   ├── ids.py
│   ├── __init__.py
│   ├── object.py
│   ├── __pycache__
│   │   ├── build.cpython-313.pyc
│   │   ├── ids.cpython-313.pyc
│   │   ├── __init__.cpython-313.pyc
│   │   └── object.cpython-313.pyc
│   └── schema
├── ids
│   ├── primitives.py
│   └── __pycache__
│       └── primitives.cpython-313.pyc
├── __init__.py
├── operator
│   ├── build.py
│   ├── ids.py
│   ├── __init__.py
│   ├── object.py
│   ├── __pycache__
│   │   ├── build.cpython-313.pyc
│   │   ├── ids.cpython-313.pyc
│   │   ├── __init__.cpython-313.pyc
│   │   ├── runner.cpython-313.pyc
│   │   └── validate.cpython-313.pyc
│   ├── README.md
│   ├── runner.py
│   ├── schemas
│   │   ├── DoctorReportSchema_1.json
│   │   ├── __init__.py
│   │   ├── OperatorRunSchema_1.json
│   │   ├── OperatorScopeSchema_1.json
│   │   └── __pycache__
│   │       └── __init__.cpython-313.pyc
│   ├── tests
│   │   ├── __init__.py
│   │   ├── __pycache__
│   │   │   ├── __init__.cpython-313.pyc
│   │   │   └── test_doctor_report_schema.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_doctor_report_determinism.py
│   │   ├── test_doctor_report_schema.py
│   │   ├── test_operator_doctor_report_persist.py
│   │   ├── test_operator_import_boundary.py
│   │   ├── test_operator_run_binding.py
│   │   └── test_operator_scope_validation.py
│   └── validate.py
├── policy
│   ├── __pycache__
│   │   └── snapshot_store.cpython-313.pyc
│   └── snapshot_store.py
├── provenance
│   ├── extractor_config.py
│   ├── extractor_provenance.py
│   ├── __init__.py
│   └── __pycache__
│       ├── extractor_config.cpython-313.pyc
│       ├── extractor_provenance.cpython-313.pyc
│       └── __init__.cpython-313.pyc
├── __pycache__
│   ├── dev_movies_test.cpython-313.pyc
│   ├── dev_smoke.cpython-313.pyc
│   ├── dev_smoke_quality.cpython-313.pyc
│   ├── __init__.cpython-313.pyc
│   └── run_library.cpython-313.pyc
├── quality
│   ├── build.py
│   ├── compare_build.py
│   ├── compare.py
│   ├── ec.py
│   ├── enums.py
│   ├── errors.py
│   ├── __init__.py
│   ├── object.py
│   ├── persist.py
│   ├── pq.py
│   ├── __pycache__
│   │   ├── build.cpython-313.pyc
│   │   ├── compare_build.cpython-313.pyc
│   │   ├── compare.cpython-313.pyc
│   │   ├── ec.cpython-313.pyc
│   │   ├── enums.cpython-313.pyc
│   │   ├── errors.cpython-313.pyc
│   │   ├── __init__.cpython-313.pyc
│   │   ├── object.cpython-313.pyc
│   │   ├── persist.cpython-313.pyc
│   │   ├── pq.cpython-313.pyc
│   │   ├── schema.cpython-313.pyc
│   │   ├── signals.cpython-313.pyc
│   │   └── validate.cpython-313.pyc
│   ├── quality_object_schema_v1.json
│   ├── schema.py
│   ├── signals.py
│   └── validate.py
├── run_library.py
├── runners
│   ├── __init__.py
│   ├── operator_reports.py
│   ├── __pycache__
│   │   ├── __init__.cpython-313.pyc
│   │   ├── operator_reports.cpython-313.pyc
│   │   └── quality_snapshot.cpython-313.pyc
│   └── quality_snapshot.py
├── safety
│   ├── build.py
│   ├── evaluator.py
│   ├── evaluator_types.py
│   ├── ids.py
│   ├── __init__.py
│   ├── __pycache__
│   │   ├── build.cpython-313.pyc
│   │   ├── evaluator.cpython-313.pyc
│   │   ├── evaluator_types.cpython-313.pyc
│   │   ├── ids.cpython-313.pyc
│   │   ├── __init__.cpython-313.pyc
│   │   ├── rejection.cpython-313.pyc
│   │   ├── scope_lock.cpython-313.pyc
│   │   └── validate.cpython-313.pyc
│   ├── rejection.py
│   ├── schemas
│   │   ├── ApprovalRecordSchema_1.json
│   │   ├── ApprovalRequestSchema_1.json
│   │   ├── DryRunReportSchema_1.json
│   │   ├── PlanSchema_1.json
│   │   ├── RejectionRecordSchema_1.json
│   │   └── StopArtifactSchema_1.json
│   ├── scope_lock.py
│   ├── tests
│   │   ├── __pycache__
│   │   │   ├── test_approval_validation.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_build_min.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_evaluator_determinism.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_evaluator_happy_path.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_evaluator_policy_rejection.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_evaluator_structural_halts.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_plan_validation.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_rejection_record.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_scope_lock_determinism.cpython-313-pytest-9.0.2.pyc
│   │   │   └── test_validate.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_approval_validation.py
│   │   ├── test_build_min.py
│   │   ├── test_evaluator_determinism.py
│   │   ├── test_evaluator_happy_path.py
│   │   ├── test_evaluator_policy_rejection.py
│   │   ├── test_evaluator_structural_halts.py
│   │   ├── test_plan_validation.py
│   │   ├── test_rejection_record.py
│   │   ├── test_scope_lock_determinism.py
│   │   └── test_validate.py
│   └── validate.py
├── schema
│   ├── __pycache__
│   │   └── validate.cpython-313.pyc
│   ├── schemas
│   │   ├── cut_descriptor.schema.json
│   │   ├── evidence_gap.schema.json
│   │   ├── evidence_object.schema.json
│   │   ├── identity_object.schema.json
│   │   ├── __init__.py
│   │   └── __pycache__
│   │       └── __init__.cpython-313.pyc
│   └── validate.py
├── storage
│   ├── atomic.py
│   ├── locks.py
│   └── __pycache__
│       ├── atomic.cpython-313.pyc
│       └── locks.cpython-313.pyc
├── termination
│   ├── absence.py
│   ├── admissibility.py
│   ├── claims.py
│   ├── dependencies.py
│   ├── determinism.py
│   ├── orchestrator.py
│   ├── outcomes.py
│   ├── propagate.py
│   ├── __pycache__
│   │   ├── absence.cpython-313.pyc
│   │   ├── admissibility.cpython-313.pyc
│   │   ├── claims.cpython-313.pyc
│   │   ├── dependencies.cpython-313.pyc
│   │   ├── determinism.cpython-313.pyc
│   │   ├── orchestrator.cpython-313.pyc
│   │   ├── outcomes.cpython-313.pyc
│   │   ├── propagate.cpython-313.pyc
│   │   ├── scope.cpython-313.pyc
│   │   ├── stop_states.cpython-313.pyc
│   │   ├── terminal.cpython-313.pyc
│   │   └── validate.cpython-313.pyc
│   ├── schemas
│   │   ├── ClaimAbsenceSchema_1.json
│   │   ├── ClaimDependencySchema_1.json
│   │   ├── ClaimSchema_1.json
│   │   ├── DeterminismEnvelopeSchema_1.json
│   │   ├── EvidenceAdmissibilitySchema_1.json
│   │   ├── StopStateSchema_1.json
│   │   └── TerminalOutputSchema_1.json
│   ├── scope.py
│   ├── stop_states.py
│   ├── terminal.py
│   ├── tests
│   │   ├── __pycache__
│   │   │   ├── test_absence_recording.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_claim_outcomes_closed.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_determinism_envelope_binding.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_evidence_admissibility.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_runtime_enforcement.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_scope_exhaustiveness.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_stop_state_propagation.cpython-313-pytest-9.0.2.pyc
│   │   │   ├── test_terminal_output_exclusivity.cpython-313-pytest-9.0.2.pyc
│   │   │   └── test_undefined_behavior_halts.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_absence_recording.py
│   │   ├── test_claim_outcomes_closed.py
│   │   ├── test_determinism_envelope_binding.py
│   │   ├── test_evidence_admissibility.py
│   │   ├── test_runtime_enforcement.py
│   │   ├── test_scope_exhaustiveness.py
│   │   ├── test_stop_state_propagation.py
│   │   ├── test_terminal_output_exclusivity.py
│   │   └── test_undefined_behavior_halts.py
│   └── validate.py
├── tests
│   ├── __pycache__
│   │   ├── test_cut_descriptor_schema.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_dev_smoke_subsystem1.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_dupe_mislabel_canonical.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_dupe_mislabel_correction_plan.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_dupe_mislabel_correction_plan_invariants.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_dupe_mislabel_determinism_shuffle.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_dupe_mislabel_duplicate_cluster.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_dupe_mislabel_duplicate_object.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_dupe_mislabel_ids.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_dupe_mislabel_integration_pipeline.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_dupe_mislabel_invariants_fuzzerlite.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_dupe_mislabel_negative_hardfails.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_dupe_mislabel_requirements_stop_states.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_dupe_mislabel_schema_required_fields.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_dupe_mislabel_tier3_hardening.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_dupe_mislabel_validate_strict.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_evidence_gap.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_evidence_object.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_evidence_snapshot_min.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_evidence_snapshot_persist_min.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_exstractor_config.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_extractor_provenance.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_identity_ids.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_identity_object_build.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_identity_object_invariants.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_identity_object_schema.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_ids_primitives.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_policy_snapshot_store.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_primitives.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_quality_build_min.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_quality_compare_build_min.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_quality_compare_min.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_quality_ec_min.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_quality_object_schema_v1.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_quality_persist.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_quality_pq_monotonicity.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_quality_pq_unknown_minimum_evidence.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_quality_snapshot_runner.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_toolchain_manifest_id.cpython-313-pytest-9.0.2.pyc
│   │   ├── test_toolchain_manifest_persist.cpython-313-pytest-9.0.2.pyc
│   │   └── test_toolchain_manifest_schema_v1.cpython-313-pytest-9.0.2.pyc
│   ├── test_cut_descriptor_schema.py
│   ├── test_dev_smoke_subsystem1.py
│   ├── test_dupe_mislabel_canonical.py
│   ├── test_dupe_mislabel_correction_plan_invariants.py
│   ├── test_dupe_mislabel_correction_plan.py
│   ├── test_dupe_mislabel_determinism_shuffle.py
│   ├── test_dupe_mislabel_duplicate_cluster.py
│   ├── test_dupe_mislabel_duplicate_object.py
│   ├── test_dupe_mislabel_ids.py
│   ├── test_dupe_mislabel_integration_pipeline.py
│   ├── test_dupe_mislabel_invariants_fuzzerlite.py
│   ├── test_dupe_mislabel_negative_hardfails.py
│   ├── test_dupe_mislabel_requirements_stop_states.py
│   ├── test_dupe_mislabel_schema_required_fields.py
│   ├── test_dupe_mislabel_tier3_hardening.py
│   ├── test_dupe_mislabel_validate_strict.py
│   ├── test_evidence_gap.py
│   ├── test_evidence_object.py
│   ├── test_evidence_snapshot_min.py
│   ├── test_evidence_snapshot_persist_min.py
│   ├── test_exstractor_config.py
│   ├── test_extractor_provenance.py
│   ├── test_identity_ids.py
│   ├── test_identity_object_build.py
│   ├── test_identity_object_invariants.py
│   ├── test_identity_object_schema.py
│   ├── test_ids_primitives.py
│   ├── test_policy_snapshot_store.py
│   ├── test_primitives.py
│   ├── test_quality_build_min.py
│   ├── test_quality_compare_build_min.py
│   ├── test_quality_compare_min.py
│   ├── test_quality_ec_min.py
│   ├── test_quality_object_schema_v1.py
│   ├── test_quality_persist.py
│   ├── test_quality_pq_monotonicity.py
│   ├── test_quality_pq_unknown_minimum_evidence.py
│   ├── test_quality_snapshot_runner.py
│   ├── test_toolchain_manifest_id.py
│   ├── test_toolchain_manifest_persist.py
│   └── test_toolchain_manifest_schema_v1.py
├── toolchain
│   ├── build.py
│   ├── __init__.py
│   ├── manifest.py
│   ├── persist.py
│   ├── platform.py
│   ├── __pycache__
│   │   ├── build.cpython-313.pyc
│   │   ├── __init__.cpython-313.pyc
│   │   ├── persist.cpython-313.pyc
│   │   ├── platform.cpython-313.pyc
│   │   ├── schema.cpython-313.pyc
│   │   └── validate.cpython-313.pyc
│   ├── schema.py
│   ├── schemas
│   │   └── toolchain_manifest.schema.json
│   └── validate.py
└── util
    ├── canonical_json.py
    └── __pycache__
        └── canonical_json.cpython-313.pyc

63 directories, 424 files
(deck@steamdeck aletheia-forensis)$ 
