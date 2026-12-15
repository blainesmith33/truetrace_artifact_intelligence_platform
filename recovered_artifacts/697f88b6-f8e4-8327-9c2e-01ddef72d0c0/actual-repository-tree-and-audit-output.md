# Original user tree and source search evidence

Historical source recovery, 2026-12-15. Raw: `TrueTrace/Aletheia Forensis c_ The Reel Forensics Engine – Project Index_697f88b6-f8e4-8327-9c2e-01ddef72d0c0.raw.json` (blob `23aec198f9baad64f420a74f9e41944837fd790c`); Markdown blob `b2a5cd11bda076cb360a119327405e96ebf33fad`. Historical evidence only, not new authorization or runtime certification.

## Source user message `b8509ed9-d8a8-4f86-80a9-58b4bc30af3d`

(deck@steamdeck aletheia-forensis)$ tree -a -L 5 src/aletheia_forensis
src/aletheia_forensis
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
│   ├── __pycache__
│   │   ├── __init__.cpython-313.pyc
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

51 directories, 328 files

---

## Source user message `a967a4ad-1ddf-43d8-a39a-187765d984b6`

a. (deck@steamdeck aletheia-forensis)$ rg -n --hidden --no-ignore-vcs -S "\brename\b|\brenaming\b|\brename_plan\b|\bproposed_name\b" src/aletheia_forensis
src/aletheia_forensis/archive/tests/test_catalog_build.py
58:    assert np.proposed_name == "Alien (1979)"

src/aletheia_forensis/dupe_mislabel/schemas/correction_plan.schema.json
70:          "proposed_name": { "type": "string" },
113:            "then": { "required": ["proposed_name"] }

src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py
78:            proposed_name="Movie (2001) [Theatrical].mkv",

src/aletheia_forensis/dupe_mislabel/correction_plan.py
43:    proposed_name: Optional[str] = None
91:            if (pi.proposed_path is None) and (pi.proposed_name is None):
93:                    f"{pi.action_type} requires proposed_path and/or proposed_name"
121:        if pi.proposed_name is not None:
122:            item_core["proposed_name"] = pi.proposed_name

src/aletheia_forensis/archive/README.md
29:- Execute rename or move actions
111:- Any rename or move action must be routed through:

src/aletheia_forensis/archive/build.py
51:    proposed_name: str
64:            "proposed_name": self.proposed_name,
133:                        "proposed_name": rendered_name,
143:                            proposed_name=rendered_name,

src/aletheia_forensis/toolchain/persist.py
64:    # Atomic-ish: write temp then rename.

src/aletheia_forensis/safety/tests/test_build_min.py
22:            {"action": "rename", "target_ids": [_fake_id("f")], "reversible": True}
41:            {"action": "rename", "target_ids": [_fake_id("f")], "reversible": True}

src/aletheia_forensis/safety/tests/test_validate.py
23:            {"action": "rename", "target_ids": [_fake_id("f")], "reversible": True}

src/aletheia_forensis/safety/tests/test_scope_lock_determinism.py
16:        would_happen=[{"action": "rename", "target_ids": [_fake_id("f")], "reversible": True}],
56:        would_happen=[{"action": "rename", "target_ids": [_fake_id("f")], "reversible": True}],
67:        would_happen=[{"action": "rename", "target_ids": [_fake_id("f")], "reversible": True}],
(deck@steamdeck aletheia-forensis)$ 

b. (deck@steamdeck aletheia-forensis)$ rg -n --hidden --no-ignore-vcs -S "\bnaming\b|\btemplate\b|\brender(er|ing)?\b|\bslug\b|\bcanonical[_ ]name\b" src/aletheia_forensis
src/aletheia_forensis/archive/naming_templates.py
4:Naming Templates & Profiles — IMPLEMENTATION (LOCKED)
7:- Canonical template AST constructors
8:- Locked default naming templates
14:- Renderer behavior is implemented exclusively in naming.py.
20:from .naming import (
31:# Template Identity Objects
37:    Immutable naming template definition.
40:    - root: AST describing render order and optionality
49:    Immutable naming profile definition.
52:    - which template they use
53:    - ordering / inclusion of fields via that template
61:    template: NamingTemplate
69:# Template: title (year) [cut]
73:# - Parentheses and brackets are template-owned literals
96:# Template: title (year) - resolution videoCodec audioCodec audioChannels
134:# Template: title (year) [cut] - resolution videoCodec audioCodec audioChannels
179:# Template: title (year) [cut] - pq
217:    template=TEMPLATE_TITLE_YEAR_CUT,
222:    template=TEMPLATE_TITLE_YEAR_CUT_EVIDENCE,
227:    template=TEMPLATE_TITLE_YEAR_CUT_PQ,

src/aletheia_forensis/archive/naming_schemas.py
2:Naming & Presentation — JSON Schemas (v1) — IMPLEMENTATION (LOCKED)
5:- Render request input
6:- Render success output
7:- Render failure output
48:# Render Input Schema
91:# Render Diagnostics Schema
123:# Render Success Schema
160:# Render Error Schema

src/aletheia_forensis/archive/presentation.py
14:- No naming logic beyond passthrough of rendered_name

src/aletheia_forensis/archive/naming.py
51:# Render Results
64:        super().__init__("Naming render failure")
73:    def render(
87:    def render(self, *args, **kwargs) -> str:
95:    def render(self, fields, codec_map, diagnostics, sanitize) -> str:
122:    def render(self, fields, codec_map, diagnostics, sanitize) -> str:
124:            child.render(fields, codec_map, diagnostics, sanitize)
133:    def render(self, fields, codec_map, diagnostics, sanitize) -> str:
135:            return Join(self.children).render(fields, codec_map, diagnostics, sanitize)
176:# Renderer
183:    template: Node,
190:        rendered = template.render(fields, codec_map, diagnostics, _sanitize)

src/aletheia_forensis/archive/README.md
1:# Subsystem 6b — Archive: Naming & Presentation (Implementation)
4:**Subsystem 6b — Naming & Presentation Policy**, as defined and locked in
16:- A **pure naming renderer** (`render_name`)
35:Every render is explicitly bound to:
46:The renderer is **pure and side-effect free**.
50:## Renderer Contract
62:  - bound template/profile IDs
101:- **Profiles** select which template is used
109:- Naming outputs are **descriptive only**

src/aletheia_forensis/archive/__init__.py
7:Naming & Presentation (v1) is design-locked and deterministic.
10:from .naming import (
28:    # Naming renderer

src/aletheia_forensis/archive/tests/test_catalog_assemble.py
11:from aletheia_forensis.archive.naming import FieldEnum

src/aletheia_forensis/archive/tests/test_catalog_build.py
14:from aletheia_forensis.archive.naming import FieldEnum
67:                # YEAR missing → naming fails

src/aletheia_forensis/archive/build.py
16:- Naming is descriptive only
17:- Naming proposals are dry-run only
29:from aletheia_forensis.archive.naming import (
118:                template=naming_template.root,

src/aletheia_forensis/archive/tests/test_naming_renderer.py
5:from aletheia_forensis.archive.naming import (
45:# Identity-only rendering
52:        template=TEMPLATE_TITLE_YEAR_CUT.root,
68:        template=TEMPLATE_TITLE_YEAR_CUT.root,
80:        template=TEMPLATE_TITLE_YEAR_CUT.root,
104:        template=TEMPLATE_TITLE_YEAR_EVIDENCE.root,
125:        template=TEMPLATE_TITLE_YEAR_CUT_EVIDENCE.root,
151:        template=TEMPLATE_TITLE_YEAR_EVIDENCE.root,
160:# PQ rendering
172:        template=TEMPLATE_TITLE_YEAR_CUT_PQ.root,
188:        template=TEMPLATE_TITLE_YEAR_CUT_PQ.root,
208:        template=TEMPLATE_TITLE_YEAR_CUT.root,
225:        template=TEMPLATE_TITLE_YEAR_CUT.root,
241:        template=TEMPLATE_TITLE_YEAR_CUT.root,
257:        template=TEMPLATE_TITLE_YEAR_CUT.root,
(deck@steamdeck aletheia-forensis)$ 

2. (deck@steamdeck aletheia-forensis)$ rg -n --hidden --no-ignore-vcs -S "from aletheia_forensis\.archive|import aletheia_forensis\.archive" src/aletheia_forensis/{evidence,identity,quality,dupe_mislabel,safety,termination}
(1)(deck@steamdeck aletheia-forensis)$ 

3. (1)(deck@steamdeck aletheia-forensis)$ rg -n --hidden --no-ignore-vcs -S "target_(path|name)|destination|new_(name|path)|final_(name|path)|filename|filepath" src/aletheia_forensis/safety
src/aletheia_forensis/safety/validate.py
19:    filename: str
51:    p = _SCHEMA_DIR / ref.filename
(deck@steamdeck aletheia-forensis)$ 

4. (deck@steamdeck aletheia-forensis)$ rg -n --hidden --no-ignore-vcs -S "template|render|slug|canonical[_ ]name|filename|rename" src/aletheia_forensis/dupe_mislabel
src/aletheia_forensis/dupe_mislabel/correction_plan.py
11:ACTION_PROPOSE_RENAME = "PROPOSE_RENAME"
17:    ACTION_PROPOSE_RENAME,
90:        if pi.action_type in (ACTION_PROPOSE_RENAME, ACTION_PROPOSE_MOVE):
163:    "ACTION_PROPOSE_RENAME",

src/aletheia_forensis/dupe_mislabel/schemas/correction_plan.schema.json
64:            "enum": ["PROPOSE_RENAME", "PROPOSE_MOVE", "MARK_REDUNDANT", "GROUP_UNDER_CANONICAL"]
110:              "properties": { "action_type": { "const": "PROPOSE_RENAME" } },

src/aletheia_forensis/dupe_mislabel/schemas/mislabel_object.schema.json
53:          "enum": ["FILENAME", "PARENT_FOLDER", "LIBRARY_PATH_RULE", "SIDECAR_NFO", "UNKNOWN"]

src/aletheia_forensis/dupe_mislabel/validate.py
81:    allowed = {"PROPOSE_RENAME", "PROPOSE_MOVE", "MARK_REDUNDANT", "GROUP_UNDER_CANONICAL"}
(deck@steamdeck aletheia-forensis)$ 

5. (deck@steamdeck aletheia-forensis)$ rg -n --hidden --no-ignore-vcs -S "template|render|naming|filename|rename|destination|target_path" src/aletheia_forensis/termination
(1)(deck@steamdeck aletheia-forensis)$ 

6. (1)(deck@steamdeck aletheia-forensis)$ rg -n -S "template|render|slug|canonical[_ ]name|format\(|f\".*\{.*\}.*\"" src/aletheia_forensis/run_library.py
60:            f"Termination orchestration failed: {e}"
(deck@steamdeck aletheia-forensis)$ 

7. (deck@steamdeck aletheia-forensis)$ rg -n -S "def (render|build|assemble).*(name|naming|archive)|class .*Archive|ArchiveList|Catalog" src/aletheia_forensis/archive
src/aletheia_forensis/archive/naming.py
179:def render_name(

src/aletheia_forensis/archive/schemas/CatalogOutputSchema_1.json
2:  "$id": "CatalogOutputSchema:1",
14:      "const": "CatalogOutputSchema:1"
25:      "$ref": "ArchiveListSchema:1"

src/aletheia_forensis/archive/output.py
24:ARCHIVE_LIST_SCHEMA_VERSION = "ArchiveListSchema:1"
26:CATALOG_OUTPUT_SCHEMA_VERSION = "CatalogOutputSchema:1"
30:class ArchiveList:
84:class CatalogOutput:
94:    archive: ArchiveList

src/aletheia_forensis/archive/schemas/ArchiveListSchema_1.json
2:  "$id": "ArchiveListSchema:1",
13:      "const": "ArchiveListSchema:1"

src/aletheia_forensis/archive/README.md
124:  - Catalog presentation layers

src/aletheia_forensis/archive/__init__.py
5:interfaces for Subsystem 6b (Archive & Catalog Generator).

src/aletheia_forensis/archive/build.py
4:Archive Subsystem — Catalog Builder (IMPLEMENTATION ONLY)
75:# Catalog Build Result
79:class CatalogBuildResult:
98:) -> CatalogBuildResult:
177:    return CatalogBuildResult(

src/aletheia_forensis/archive/object.py
30:class ArchiveEntry:

src/aletheia_forensis/archive/assemble.py
6:Assembles the final, canonical CatalogOutput artifact from
17:from aletheia_forensis.archive.build import CatalogBuildResult
23:    ArchiveList,
25:    CatalogOutput,
34:    build_result: CatalogBuildResult,
37:) -> CatalogOutput:
55:    archive_list = ArchiveList(
69:    return CatalogOutput(

src/aletheia_forensis/archive/presentation.py
28:class ArchiveRow:
98:def build_archive_rows(
(deck@steamdeck aletheia-forensis)$ 

oustside archive 
(deck@steamdeck aletheia-forensis)$ rg -n --hidden --no-ignore-vcs -S "template|render|slug|canonical[_ ]name|rename_plan|naming_templates" src/aletheia_forensis \
  | rg -v "src/aletheia_forensis/archive/"
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `57f0aaba-573b-45d3-85bb-f2376b0d2469`

why are there any abc references at all, that is stupid to pin code to subchats...

---

## Source user message `dc1a0066-48e3-4dd0-b711-ca155e2404fc`

yes, I want to make sure all sub chat references are GONE

---

## Source user message `63d0cd66-d657-4ac1-a8b5-8b14fae40f0c`

(1)(deck@steamdeck aletheia-forensis)$ rg -n --hidden --no-ignore-vcs -S "\bsubsystem\s*\d+[a-z]\b|\b\d+[a-z]\b" src/aletheia_forensis
src/aletheia_forensis/archive/ids.py
6:Deterministic ID generation for Subsystem 6b artifacts.

src/aletheia_forensis/termination/outcomes.py
6:exactly as specified in Subsystem 6c.

src/aletheia_forensis/termination/schemas/ClaimSchema_1.json
5:  "description": "Atomic forensic claim as defined by Subsystem 6c. Exactly one outcome. No silent omission.",

src/aletheia_forensis/termination/stop_states.py
6:exactly as specified in Subsystem 6c.

src/aletheia_forensis/termination/dependencies.py
5:This module encodes dependency rules exactly as specified in Subsystem 6c.

src/aletheia_forensis/termination/scope.py
6:exactly as specified in Subsystem 6c.
32:        Per Subsystem 6c:

src/aletheia_forensis/termination/propagate.py
6:in Subsystem 6c.

src/aletheia_forensis/dupe_mislabel/schemas/duplicate_object.schema.json
27:    "duplicate_object_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
28:    "policy_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
29:    "evidence_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
30:    "toolchain_manifest_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
39:        "file_a_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
40:        "file_b_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
68:      "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
76:        "identity_scope_key": { "type": ["string", "null"], "pattern": "^blake3:[0-9a-f]{64}$" },

src/aletheia_forensis/tests/test_dupe_mislabel_requirements_stop_states.py
19:    Schemas require ^blake3:[0-9a-f]{64}$.

src/aletheia_forensis/dupe_mislabel/schemas/correction_plan.schema.json
24:    "plan_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
25:    "plan_hash": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
27:    "policy_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
31:      "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
35:    "toolchain_manifest_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
60:          "item_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
67:          "target_file_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
79:                "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
83:                "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
87:                "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }

src/aletheia_forensis/tests/test_toolchain_manifest_id.py
7:    # Must be lowercase hex for schema: [0-9a-f]
41:    core_with_ts["created_utc"] = "2026-01-31T00:00:00Z"

src/aletheia_forensis/termination/claims.py
5:This module defines the atomic Claim object required by Subsystem 6c.

src/aletheia_forensis/tests/test_identity_object_invariants.py
63:        "created_at": "2026-01-31T00:00:00Z",

src/aletheia_forensis/dupe_mislabel/schemas/duplicate_cluster.schema.json
29:    "duplicate_cluster_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
30:    "policy_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
31:    "evidence_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
32:    "toolchain_manifest_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
36:    "identity_scope_key": { "type": ["string", "null"], "pattern": "^blake3:[0-9a-f]{64}$" },
49:      "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
64:      "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }

src/aletheia_forensis/termination/determinism.py
7:Subsystem 6c.
47:        Per Subsystem 6c:

src/aletheia_forensis/termination/orchestrator.py
51:    Orchestrate forensic termination exactly as mandated by Subsystem 6c.

src/aletheia_forensis/tests/test_identity_object_schema.py
64:        "created_at": "2026-01-31T00:00:00Z"
101:        "created_at": "2026-01-31T00:00:00Z"
138:        "created_at": "2026-01-31T00:00:00Z"
175:        "created_at": "2026-01-31T00:00:00Z",

src/aletheia_forensis/termination/tests/test_claim_outcomes_closed.py
13:    The ClaimOutcome enum MUST match the frozen Subsystem 6c specification

src/aletheia_forensis/termination/admissibility.py
6:exactly as specified in Subsystem 6c.
50:        Per Subsystem 6c:

src/aletheia_forensis/dupe_mislabel/schemas/mislabel_object.schema.json
27:    "mislabel_object_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
28:    "policy_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
29:    "evidence_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
30:    "toolchain_manifest_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
34:    "file_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
58:          "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
68:        "identity_object_id": { "type": ["string", "null"], "pattern": "^blake3:[0-9a-f]{64}$" },
81:        "identity_scope_key": { "type": ["string", "null"], "pattern": "^blake3:[0-9a-f]{64}$" }
100:      "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }

src/aletheia_forensis/termination/absence.py
6:exactly as specified in Subsystem 6c.

src/aletheia_forensis/tests/test_dupe_mislabel_determinism_shuffle.py
22:    # Must satisfy ^blake3:[0-9a-f]{64}$

src/aletheia_forensis/tests/test_identity_ids.py
15:_BLAKE3_RE = re.compile(r"^blake3:[0-9a-f]{64}$")
94:        "created_at": "2026-01-31T00:00:00Z",
135:        "created_at": "2026-01-31T00:00:00Z",
140:        "created_at": "2026-01-31T00:00:00Z",
206:        "created_at": "2026-01-31T00:00:00Z",

src/aletheia_forensis/archive/README.md
1:# Subsystem 6b — Archive: Naming & Presentation (Implementation)
4:**Subsystem 6b — Naming & Presentation Policy**, as defined and locked in
5:**Subsystem 6a**.
127:Subsystem 6a is explicitly amended.

src/aletheia_forensis/tests/test_identity_object_build.py
60:        "created_at": "2026-01-31T00:00:00Z",

src/aletheia_forensis/termination/terminal.py
6:in Subsystem 6c.

src/aletheia_forensis/tests/test_dupe_mislabel_validate_strict.py
10:    Deterministically map any character to a valid hex nibble (0-9a-f)
13:    hexch = format(ord(ch) % 16, "x")  # guarantees 0-9a-f
41:        "evaluation_timestamp_utc": "2026-01-31T00:00:00Z",

src/aletheia_forensis/archive/output.py
6:Defines the final, consumable outputs of Subsystem 6b.
86:    Final output artifact of Subsystem 6b.

src/aletheia_forensis/archive/__init__.py
5:interfaces for Subsystem 6b (Archive & Catalog Generator).

src/aletheia_forensis/tests/test_toolchain_manifest_persist.py
16:    # Must be lowercase hex for schema: [0-9a-f]
26:        created_utc="2026-01-31T00:00:00Z",
42:        created_utc="2026-01-31T00:00:00Z",
47:    m2["created_utc"] = "2026-01-31T00:00:01Z"

src/aletheia_forensis/tests/test_cut_descriptor_schema.py
44:        "created_at": "2026-01-31T00:00:00Z"
70:        "created_at": "2026-01-31T00:00:00Z"
96:        "created_at": "2026-01-31T00:00:00Z"
122:        "created_at": "2026-01-31T00:00:00Z",

src/aletheia_forensis/archive/assemble.py
7:lower-level Subsystem 6b components.

src/aletheia_forensis/schema/schemas/cut_descriptor.schema.json
33:      "pattern": "^blake3:[0-9a-f]{64}$"
38:      "pattern": "^blake3:[0-9a-f]{64}$"
86:          "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
118:          "evidence_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

src/aletheia_forensis/schema/schemas/identity_object.schema.json
45:      "pattern": "^blake3:[0-9a-f]{64}$",
50:      "pattern": "^blake3:[0-9a-f]{64}$",
55:      "pattern": "^blake3:[0-9a-f]{64}$",
109:      "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
114:      "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
124:          "evidence_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
146:            "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
165:        "file_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
173:              "binary_hash": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
174:              "config_hash": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
184:        "policy_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
185:        "evidence_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
189:            { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
196:            { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

src/aletheia_forensis/tests/test_dupe_mislabel_schema_required_fields.py
28:        "evaluation_timestamp_utc": "2026-01-01T00:00:00Z",

src/aletheia_forensis/tests/test_dupe_mislabel_integration_pipeline.py
19:    Schemas require ^blake3:[0-9a-f]{64}$.

src/aletheia_forensis/quality/quality_object_schema_v1.json
26:      "pattern": "^blake3:[0-9a-f]{64}$"
33:        "pattern": "^blake3:[0-9a-f]{64}$"
38:      "pattern": "^blake3:[0-9a-f]{64}$"
42:      "pattern": "^blake3:[0-9a-f]{64}$"

src/aletheia_forensis/tests/test_quality_object_schema_v1.py
54:    - must match ^blake3:[0-9a-f]{64}$

src/aletheia_forensis/tests/test_toolchain_manifest_schema_v1.py
13:    # Must be lowercase hex for schema: [0-9a-f]
23:        created_utc="2026-01-31T00:00:00Z",
32:        "created_utc": "2026-01-31T00:00:00Z",

src/aletheia_forensis/toolchain/schemas/toolchain_manifest.schema.json
19:      "pattern": "^blake3:[0-9a-f]{64}$"
45:          "binary_hash": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
46:          "config_hash": { "type": ["string", "null"], "pattern": "^blake3:[0-9a-f]{64}$" }
53:      "pattern": "^blake3:[0-9a-f]{64}$"

src/aletheia_forensis/toolchain/validate.py
13:_ID_RE = re.compile(r"^blake3:[0-9a-f]{64}$")

src/aletheia_forensis/safety/evaluator_types.py
13:    Authoritative inputs for Safety Evaluator (Subsystem 5d).

src/aletheia_forensis/safety/rejection.py
27:    LOCKED (5e):

src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py
15:    # Deterministically map ANY string to a valid hex nibble (0-9a-f).

src/aletheia_forensis/safety/tests/test_rejection_record.py
15:        "created_utc": "2026-01-31T00:00:00Z",
30:        "created_utc": "2026-01-31T00:00:00Z",

src/aletheia_forensis/safety/evaluator.py
123:    Safety Evaluator (Subsystem 5d)

src/aletheia_forensis/safety/tests/test_approval_validation.py
15:        "created_utc": "2026-01-31T00:00:00Z",
34:        "created_utc": "2026-01-31T00:00:00Z",
54:        "created_utc": "2026-01-31T00:00:00Z",

src/aletheia_forensis/safety/tests/test_validate.py
15:        "created_utc": "2026-01-31T00:00:00Z",
38:        "created_utc": "2026-01-31T00:00:00Z",
57:        "created_utc": "2026-01-31T00:00:00Z",
74:        "created_utc": "2026-01-31T00:00:00Z",
99:        "created_utc": "2026-01-31T00:00:00Z",
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `892bb4cd-44a1-46e5-ab7b-c48129898be2`

(deck@steamdeck aletheia-forensis)$ rg -n --hidden --no-ignore-vcs -S "\bchat\s*[a-z]\b|\b[a-z]:\s" src/aletheia_forensis
src/aletheia_forensis/ids/primitives.py
117:    entries.sort(key=lambda e: e.path)
149:    out.sort(key=lambda p: p.resolve().relative_to(root).as_posix())

src/aletheia_forensis/tests/test_identity_object_schema.py
67:    errors = sorted(v.iter_errors(obj), key=lambda e: e.path)
180:    errors = sorted(v.iter_errors(obj), key=lambda e: e.path)

src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py
14:def _fake_id(s: str) -> str:

src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py
8:def _fake_id(s: str) -> str:

src/aletheia_forensis/tests/test_dev_smoke_subsystem1.py
10:    env = dict(**{k: v for k, v in dict(**__import__("os").environ).items()})

src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py
47:def _sorted_pair(a: str, b: str) -> Tuple[str, str]:
56:    def add(self, x: str) -> None:
61:    def find(self, x: str) -> str:
68:    def union(self, a: str, b: str) -> None:
153:    def tier_is_2plus(t: str) -> bool:
156:    def tier_is_3(t: str) -> bool:
186:    base_support_ids: dict[str, List[str]] = {r: [] for r in base_groups.keys()}
187:    base_support_tiers: dict[str, Set[str]] = {r: set() for r in base_groups.keys()}
345:                core = {k: v for k, v in c.items() if k not in ("duplicate_cluster_id", "evaluation_timestamp_utc")}
395:    def _apply_conflict_rules(c: Dict[str, Any]) -> Dict[str, Any]:
406:        core = {k: v for k, v in c.items() if k not in ("duplicate_cluster_id", "evaluation_timestamp_utc")}
425:    clusters.sort(key=lambda x: x["duplicate_cluster_id"])

src/aletheia_forensis/archive/naming_schemas.py
76:                k: {} for k in FIELD_ENUM

src/aletheia_forensis/tests/test_dupe_mislabel_determinism_shuffle.py
32:    a: str,
33:    b: str,
66:    canon.sort(key=lambda x: x["duplicate_cluster_id"])

src/aletheia_forensis/tests/test_cut_descriptor_schema.py
47:    errors = sorted(v.iter_errors(obj), key=lambda e: e.path)
126:    errors = sorted(v.iter_errors(obj), key=lambda e: e.path)

src/aletheia_forensis/tests/test_dupe_mislabel_tier3_hardening.py
25:def _edge(dup_id: str, tier: str, a: str, b: str, *, scope_key=None, scope_status=None):

src/aletheia_forensis/dupe_mislabel/validate.py
63:    errors = sorted(loaded.validator.iter_errors(obj), key=lambda e: e.path)

src/aletheia_forensis/tests/test_dupe_mislabel_invariants_fuzzerlite.py
32:def _edge(dup_id: str, tier: str, state: str, a: str, b: str, *, scope_key=None, scope_status=None):
46:    core = {k: v for k, v in cluster_obj.items() if k not in ("duplicate_cluster_id", "evaluation_timestamp_utc")}

src/aletheia_forensis/toolchain/build.py
11:def _tool_sort_key(t: Dict[str, Any]) -> Tuple[str, str, str, str]:

src/aletheia_forensis/dupe_mislabel/correction_plan.py
129:    built_items.sort(key=lambda x: x["item_id"])

src/aletheia_forensis/dupe_mislabel/duplicate_object.py
84:def _sorted_pair(a: str, b: str) -> Tuple[str, str]:

src/aletheia_forensis/evidence/object.py
35:        d: Dict[str, Any] = {
59:        d: Dict[str, Any] = {

src/aletheia_forensis/termination/validate.py
71:    errors = sorted(validator.iter_errors(instance), key=lambda e: e.path)

src/aletheia_forensis/evidence/snapshot.py
32:def _validate_id(s: Any, field: str) -> str:
78:    out.sort(key=lambda x: x["extractor_name"])
90:    out.sort(key=lambda x: x["file_id"])

src/aletheia_forensis/quality/persist.py
117:    except Exception as e:  # pragma: no cover

src/aletheia_forensis/quality/ec.py
16:def _clamp01(x: float) -> float:

src/aletheia_forensis/identity/ids.py
64:def _require_mapping(x: Any, *, what: str) -> Mapping[str, Any]:
70:def _require_schema_version(m: Mapping[str, Any], *, supported: set[str], what: str) -> str:

src/aletheia_forensis/identity/object.py
22:def _require_mapping(x: Any, *, what: str) -> Mapping[str, Any]:

src/aletheia_forensis/safety/validate.py
73:    except Exception as e:  # noqa: BLE001

src/aletheia_forensis/quality/pq.py
27:def _has_minimum_visual_evidence(v: Dict[str, Any]) -> bool:
48:def _derive_visual_pq(v: Dict[str, Any]) -> PQLevel:
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `2fed4ccb-1bba-4ee5-90bf-f1d507609198`

(deck@steamdeck aletheia-forensis)$ rg -n --hidden --no-ignore-vcs -S "\bchat\s*[a-z]\b|\b[a-z]:\s" src/aletheia_forensis
src/aletheia_forensis/ids/primitives.py
117:    entries.sort(key=lambda e: e.path)
149:    out.sort(key=lambda p: p.resolve().relative_to(root).as_posix())

src/aletheia_forensis/tests/test_identity_object_schema.py
67:    errors = sorted(v.iter_errors(obj), key=lambda e: e.path)
180:    errors = sorted(v.iter_errors(obj), key=lambda e: e.path)

src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py
14:def _fake_id(s: str) -> str:

src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py
8:def _fake_id(s: str) -> str:

src/aletheia_forensis/tests/test_dev_smoke_subsystem1.py
10:    env = dict(**{k: v for k, v in dict(**__import__("os").environ).items()})

src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py
47:def _sorted_pair(a: str, b: str) -> Tuple[str, str]:
56:    def add(self, x: str) -> None:
61:    def find(self, x: str) -> str:
68:    def union(self, a: str, b: str) -> None:
153:    def tier_is_2plus(t: str) -> bool:
156:    def tier_is_3(t: str) -> bool:
186:    base_support_ids: dict[str, List[str]] = {r: [] for r in base_groups.keys()}
187:    base_support_tiers: dict[str, Set[str]] = {r: set() for r in base_groups.keys()}
345:                core = {k: v for k, v in c.items() if k not in ("duplicate_cluster_id", "evaluation_timestamp_utc")}
395:    def _apply_conflict_rules(c: Dict[str, Any]) -> Dict[str, Any]:
406:        core = {k: v for k, v in c.items() if k not in ("duplicate_cluster_id", "evaluation_timestamp_utc")}
425:    clusters.sort(key=lambda x: x["duplicate_cluster_id"])

src/aletheia_forensis/archive/naming_schemas.py
76:                k: {} for k in FIELD_ENUM

src/aletheia_forensis/tests/test_dupe_mislabel_determinism_shuffle.py
32:    a: str,
33:    b: str,
66:    canon.sort(key=lambda x: x["duplicate_cluster_id"])

src/aletheia_forensis/tests/test_cut_descriptor_schema.py
47:    errors = sorted(v.iter_errors(obj), key=lambda e: e.path)
126:    errors = sorted(v.iter_errors(obj), key=lambda e: e.path)

src/aletheia_forensis/tests/test_dupe_mislabel_tier3_hardening.py
25:def _edge(dup_id: str, tier: str, a: str, b: str, *, scope_key=None, scope_status=None):

src/aletheia_forensis/dupe_mislabel/validate.py
63:    errors = sorted(loaded.validator.iter_errors(obj), key=lambda e: e.path)

src/aletheia_forensis/tests/test_dupe_mislabel_invariants_fuzzerlite.py
32:def _edge(dup_id: str, tier: str, state: str, a: str, b: str, *, scope_key=None, scope_status=None):
46:    core = {k: v for k, v in cluster_obj.items() if k not in ("duplicate_cluster_id", "evaluation_timestamp_utc")}

src/aletheia_forensis/toolchain/build.py
11:def _tool_sort_key(t: Dict[str, Any]) -> Tuple[str, str, str, str]:

src/aletheia_forensis/dupe_mislabel/correction_plan.py
129:    built_items.sort(key=lambda x: x["item_id"])

src/aletheia_forensis/dupe_mislabel/duplicate_object.py
84:def _sorted_pair(a: str, b: str) -> Tuple[str, str]:

src/aletheia_forensis/evidence/object.py
35:        d: Dict[str, Any] = {
59:        d: Dict[str, Any] = {

src/aletheia_forensis/termination/validate.py
71:    errors = sorted(validator.iter_errors(instance), key=lambda e: e.path)

src/aletheia_forensis/evidence/snapshot.py
32:def _validate_id(s: Any, field: str) -> str:
78:    out.sort(key=lambda x: x["extractor_name"])
90:    out.sort(key=lambda x: x["file_id"])

src/aletheia_forensis/quality/persist.py
117:    except Exception as e:  # pragma: no cover

src/aletheia_forensis/quality/ec.py
16:def _clamp01(x: float) -> float:

src/aletheia_forensis/identity/ids.py
64:def _require_mapping(x: Any, *, what: str) -> Mapping[str, Any]:
70:def _require_schema_version(m: Mapping[str, Any], *, supported: set[str], what: str) -> str:

src/aletheia_forensis/identity/object.py
22:def _require_mapping(x: Any, *, what: str) -> Mapping[str, Any]:

src/aletheia_forensis/safety/validate.py
73:    except Exception as e:  # noqa: BLE001

src/aletheia_forensis/quality/pq.py
27:def _has_minimum_visual_evidence(v: Dict[str, Any]) -> bool:
48:def _derive_visual_pq(v: Dict[str, Any]) -> PQLevel:
(deck@steamdeck aletheia-forensis)$ rg -n --hidden --no-ignore-vcs -S "\(\s*[a-z]\s*\)" src/aletheia_forensis
src/aletheia_forensis/termination/tests/test_determinism_envelope_binding.py
33:    assert not a.requires_new_artifact(b)
55:        assert base.requires_new_artifact(v)

src/aletheia_forensis/toolchain/build.py
32:    tools_sorted = sorted((dict(t) for t in tools), key=_tool_sort_key)

src/aletheia_forensis/identity/ids.py
66:        raise InvalidObjectError(f"{what} must be a Mapping[str, Any], got {type(x).__name__}")
91:    material = _canonical_json_bytes(m)
103:    material = _canonical_json_bytes(m)

src/aletheia_forensis/util/canonical_json.py
32:                    f"Non-string dict key not allowed in canonical JSON: {type(k).__name__}"
34:            _validate_canonical_types(v)
39:            _validate_canonical_types(v)
73:        raise CanonicalJSONError(str(e)) from e

src/aletheia_forensis/toolchain/validate.py
61:        raise ToolchainManifestValidationError(str(e)) from e

src/aletheia_forensis/identity/object.py
24:        raise InvalidObjectError(f"{what} must be a Mapping[str, Any], got {type(x).__name__}")
64:    material = copy.deepcopy(m)
75:    return copy.deepcopy(m)

src/aletheia_forensis/runners/quality_snapshot.py
35:        out.append(p)

src/aletheia_forensis/schema/validate.py
75:        raise SchemaError(str(e)) from e

src/aletheia_forensis/tests/test_dupe_mislabel_requirements_stop_states.py
23:    idx = sum(ord(c) for c in seed) % 16

src/aletheia_forensis/tests/test_dupe_mislabel_invariants_fuzzerlite.py
27:    idx = sum(ord(c) for c in seed) % 16

src/aletheia_forensis/tests/test_dupe_mislabel_ids.py
8:    ida = blake3_id_from_obj(a)
9:    idb = blake3_id_from_obj(b)

src/aletheia_forensis/tests/test_dupe_mislabel_determinism_shuffle.py
23:    idx = sum(ord(c) for c in seed) % 16
61:        cc = dict(c)

src/aletheia_forensis/quality/persist.py
118:        raise QualityPersistenceSchemaError(str(e)) from e

src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py
62:        self.add(x)
65:            self.parent[x] = self.find(p)
69:        ra = self.find(a)
70:        rb = self.find(b)
82:            r = self.find(x)
83:            out.setdefault(r, []).append(x)
138:        all_files.add(a)
139:        all_files.add(b)
143:            dup_edges.append(d)
151:        dsu.add(f)
193:        ra = file_to_root.get(a)
194:        rb = file_to_root.get(b)
300:            ra = file_to_root.get(a)
301:            rb = file_to_root.get(b)
350:                validate_artifact(c)
422:    clusters = [_apply_conflict_rules(c) for c in clusters]

src/aletheia_forensis/tests/test_dupe_mislabel_canonical.py
8:    ba = canonical_json_bytes(a)
9:    bb = canonical_json_bytes(b)
18:    assert canonical_json_bytes(a) != canonical_json_bytes(b)

src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py
17:    total = sum(ord(c) for c in s) % 16

src/aletheia_forensis/tests/test_identity_ids.py
33:    assert _BLAKE3_RE.match(a)
101:    assert _BLAKE3_RE.match(a)

src/aletheia_forensis/safety/evaluator.py
142:            detail=str(e),
170:        if not isinstance(x, str) or len(x) < 10:
176:        normalized_upstream_ids.append(x)

src/aletheia_forensis/tests/test_toolchain_manifest_schema_v1.py
25:    validate_toolchain_manifest_strict(m)
38:        validate_toolchain_manifest_strict(m)

src/aletheia_forensis/quality/pq.py
56:    if not _has_minimum_visual_evidence(v):

src/aletheia_forensis/tests/test_dupe_mislabel_integration_pipeline.py
22:    idx = sum(ord(c) for c in seed) % 16

src/aletheia_forensis/tests/test_dupe_mislabel_tier3_hardening.py
20:    idx = sum(ord(c) for c in seed) % 16

src/aletheia_forensis/dupe_mislabel/validate.py
65:        msg = "; ".join([f"{'/'.join([str(p) for p in e.path]) or '<root>'}: {e.message}" for e in errors])

src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan_invariants.py
14:    idx = sum(ord(c) for c in seed) % 16

src/aletheia_forensis/ids/primitives.py
147:            out.append(p)

src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py
9:    total = sum(ord(c) for c in s) % 16
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `824ad0ba-c6ac-4b2d-b3c7-754b41403031`

(deck@steamdeck aletheia-forensis)$ rg -n --hidden --no-ignore-vcs -S "\b[0-9]+[a-z]\s*—|\b[0-9]+[a-z]\s*-|\b[0-9]+[a-z]\s*:" src/aletheia_forensis
src/aletheia_forensis/termination/determinism.py
47:        Per Subsystem 6c:

src/aletheia_forensis/dupe_mislabel/schemas/duplicate_object.schema.json
27:    "duplicate_object_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
28:    "policy_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
29:    "evidence_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
30:    "toolchain_manifest_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
39:        "file_a_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
40:        "file_b_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
68:      "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
76:        "identity_scope_key": { "type": ["string", "null"], "pattern": "^blake3:[0-9a-f]{64}$" },

src/aletheia_forensis/termination/admissibility.py
50:        Per Subsystem 6c:

src/aletheia_forensis/termination/scope.py
32:        Per Subsystem 6c:

src/aletheia_forensis/dupe_mislabel/schemas/correction_plan.schema.json
24:    "plan_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
25:    "plan_hash": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
27:    "policy_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
31:      "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
35:    "toolchain_manifest_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
60:          "item_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
67:          "target_file_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
79:                "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
83:                "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
87:                "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }

src/aletheia_forensis/dupe_mislabel/schemas/duplicate_cluster.schema.json
29:    "duplicate_cluster_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
30:    "policy_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
31:    "evidence_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
32:    "toolchain_manifest_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
36:    "identity_scope_key": { "type": ["string", "null"], "pattern": "^blake3:[0-9a-f]{64}$" },
49:      "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
64:      "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }

src/aletheia_forensis/dupe_mislabel/schemas/mislabel_object.schema.json
27:    "mislabel_object_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
28:    "policy_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
29:    "evidence_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
30:    "toolchain_manifest_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
34:    "file_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
58:          "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
68:        "identity_object_id": { "type": ["string", "null"], "pattern": "^blake3:[0-9a-f]{64}$" },
81:        "identity_scope_key": { "type": ["string", "null"], "pattern": "^blake3:[0-9a-f]{64}$" }
100:      "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }

src/aletheia_forensis/tests/test_dupe_mislabel_requirements_stop_states.py
19:    Schemas require ^blake3:[0-9a-f]{64}$.

src/aletheia_forensis/toolchain/schemas/toolchain_manifest.schema.json
19:      "pattern": "^blake3:[0-9a-f]{64}$"
45:          "binary_hash": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
46:          "config_hash": { "type": ["string", "null"], "pattern": "^blake3:[0-9a-f]{64}$" }
53:      "pattern": "^blake3:[0-9a-f]{64}$"

src/aletheia_forensis/tests/test_toolchain_manifest_id.py
7:    # Must be lowercase hex for schema: [0-9a-f]

src/aletheia_forensis/quality/quality_object_schema_v1.json
26:      "pattern": "^blake3:[0-9a-f]{64}$"
33:        "pattern": "^blake3:[0-9a-f]{64}$"
38:      "pattern": "^blake3:[0-9a-f]{64}$"
42:      "pattern": "^blake3:[0-9a-f]{64}$"

src/aletheia_forensis/schema/schemas/cut_descriptor.schema.json
33:      "pattern": "^blake3:[0-9a-f]{64}$"
38:      "pattern": "^blake3:[0-9a-f]{64}$"
86:          "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
118:          "evidence_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

src/aletheia_forensis/tests/test_dupe_mislabel_determinism_shuffle.py
22:    # Must satisfy ^blake3:[0-9a-f]{64}$

src/aletheia_forensis/toolchain/validate.py
13:_ID_RE = re.compile(r"^blake3:[0-9a-f]{64}$")

src/aletheia_forensis/schema/schemas/identity_object.schema.json
45:      "pattern": "^blake3:[0-9a-f]{64}$",
50:      "pattern": "^blake3:[0-9a-f]{64}$",
55:      "pattern": "^blake3:[0-9a-f]{64}$",
109:      "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
114:      "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
124:          "evidence_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
146:            "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
165:        "file_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
173:              "binary_hash": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
174:              "config_hash": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
184:        "policy_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
185:        "evidence_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
189:            { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
196:            { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

src/aletheia_forensis/tests/test_identity_ids.py
15:_BLAKE3_RE = re.compile(r"^blake3:[0-9a-f]{64}$")

src/aletheia_forensis/tests/test_toolchain_manifest_schema_v1.py
13:    # Must be lowercase hex for schema: [0-9a-f]

src/aletheia_forensis/tests/test_quality_object_schema_v1.py
54:    - must match ^blake3:[0-9a-f]{64}$

src/aletheia_forensis/tests/test_toolchain_manifest_persist.py
16:    # Must be lowercase hex for schema: [0-9a-f]

src/aletheia_forensis/tests/test_dupe_mislabel_integration_pipeline.py
19:    Schemas require ^blake3:[0-9a-f]{64}$.

src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py
15:    # Deterministically map ANY string to a valid hex nibble (0-9a-f).

src/aletheia_forensis/tests/test_dupe_mislabel_validate_strict.py
10:    Deterministically map any character to a valid hex nibble (0-9a-f)
13:    hexch = format(ord(ch) % 16, "x")  # guarantees 0-9a-f

src/aletheia_forensis/archive/README.md
1:# Subsystem 6b — Archive: Naming & Presentation (Implementation)
4:**Subsystem 6b — Naming & Presentation Policy**, as defined and locked in
(deck@steamdeck aletheia-forensis)$ 

here are all the greps

---

## Source user message `0ba7b245-9f48-4907-82b3-dd084371e664`

I ran all the sed commands. no errors
