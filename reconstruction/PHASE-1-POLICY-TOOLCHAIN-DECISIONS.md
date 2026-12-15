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

### Direct comparison of preserved 1b source versions

Both complete historical candidates were retrieved directly from the repository:
- `recovered_artifacts/69793642-8adc-8326-82e6-56d4e22431c8/standalone-candidates/snapshot_store-v1.py`, payload 14, message 179e7d58-850c-4fce-919d-077c8352802c, blob d6def66819fd5e34579350a4bf61e0114de39326.
- Same directory, `snapshot_store-v2.py`, payload 82, message 5693ebe7-cd2f-479b-9f04-10e994aa0f2b, blob fc9bc01be8007ac2bd2b4bfffed32086ff418dcc.

Both preserve the same operational contract; v1 additionally documents the locked hash framing and persistence semantics. V2 is the later replacement within 1b, not yet selected across subsequent conversations.

- Supported schema version is exactly PolicySnapshotSchema:1.
- Frozen PolicySnapshotRecord fields: schema_version, policy_snapshot_id, created_utc, policy.
- Keyword-only persist_policy_snapshot API; public policy_snapshot_path helper.
- Identity derives only from policy contents; v1 documents BLAKE3 over PolicySnapshot:v1 followed by newline, canonical policy JSON and newline.
- UTC timestamp at second precision with Z suffix; preserve first timestamp on reuse.
- Root-relative policies/snapshots/blake3/blake3_<hex>.json path; JSON identifier retains colon.
- Create parent directories; acquire per-snapshot .json.lock using file_lock before checking existence.
- Read existing bytes, decode UTF-8 and parse JSON; hard fail on parse failure, missing required fields, schema mismatch, embedded ID mismatch, recomputed policy ID mismatch or noncanonical bytes.
- Reconstruct canonical bytes from exactly four record fields plus trailing newline, compare against existing bytes, return existing record without rewriting.
- On first creation, serialize canonical record plus newline and use atomic_write_bytes.
- Dependencies: ids.primitives.compute_policy_snapshot_id, util.canonical_json.canonical_json_bytes, storage.atomic.atomic_write_bytes, storage.locks.file_lock.

Limitations observed in historical code (not new historical requirements): frozen dataclass does not deeply freeze policy; created_utc is not authenticated by policy ID or explicitly validated on reuse; cooperative locking does not establish protection against external writers; public path helper does not explicitly validate identifier format. No runtime tests executed. Direct comparison here covers the two preserved standalone source candidates, not every raw 1b payload or later 1c/3-series variant. Those comparisons and dependency reconciliation remain pending.
