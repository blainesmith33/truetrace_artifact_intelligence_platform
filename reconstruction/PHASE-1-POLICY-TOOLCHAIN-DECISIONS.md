# Policy and toolchain candidate

Sources: 1a historical export (typed PolicySnapshot hash and config/policies/snapshots/blake3 path), 1b export, Project Index B export and recovered blocks 26–32, 38–40. Toolchain builder, validator and schema restored; persistence rewritten to validate existing core and canonical bytes under cooperative lock, retaining first timestamp. Historical timestamp-collision test intentionally revised; original preserved. Policy store is a new minimal adapter, not a verified restoration of the historical record shape or policy schema. No policy semantics or approval authority inferred. Timestamp metadata is not authenticated. EvidenceSnapshot accepts policy ID but independent referential validation and integration testing remain pending. Tests not executed.

## Historical PolicySnapshot API reconciliation — recovered findings

Source: Subsystem 1b historical implementation, as reported in the TrueTrace Reconstruction conversation (6b2177b9-4360-83e8-930c-bda3fe05ea28), following commit `fa453fd78ba354b7a972b41d0ae4d2b554a33af6`.

The prior reconstruction session identified five requirements absent from or not verified in the minimal policy adapter:

1. Restore the original `root_config_dir`, `schema_version`, and `policy_obj` API.
2. Persist a complete record containing the policy, identifier, schema version, and creation timestamp.
3. Use filesystem-safe `blake3_` filenames.
4. Preserve read-first, write-once persistence behavior.
5. Recompute identity and validate canonical bytes before reusing an existing snapshot.

These are historical findings reported by the previous reconstruction session, not new design decisions. The previous session reported a failed source extraction boundary check and did not commit the replacement. The complete historical source and exact record/schema details still require direct reconciliation against the preserved 1b export before implementation. This checkpoint records findings only; it does not claim implementation, schema compatibility, or passing tests.

Next: extract the complete historical implementation, reconcile it with the current adapter and dependent components, recover corresponding tests, execute consolidated Subsystem 1 verification, and update README.md and PROJECT_STATUS.md with verified results.
