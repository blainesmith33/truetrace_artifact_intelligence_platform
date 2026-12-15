# Snapshot and extractor provenance reconstruction

Candidate sources: Subsystem 1b standalone candidates evidence-snapshot-v1.py (payload 203), extractor-config-v1.py (74), extractor-provenance-v1.py (186), and their historical tests (204, 76, 188). Prior 1c identifier correction and reconstructed POSIX storage adapters apply. Historical originals unchanged.

Changes beyond restoration: enforce full lowercase BLAKE3 syntax, reject duplicate file IDs and extractor names (ambiguous ordering), reject boolean sizes, validate extractor provenance at snapshot boundary, require RESOLVED on re-read, reject unknown config/provenance fields and enforce the historical config docstring's no-floats/JSON-native rule. Historical tests using nonhex 'p' fixtures corrected to 'f'. These are candidate hardening decisions, not independently ratified historical behavior. Timestamp remains outside the snapshot hash; this is not authenticated tamper detection of timestamp metadata. Integration test links actual file and binary hashes to snapshot and EvidenceObject; persistence does not yet enforce referential membership independently. No real extractor invocation or policy evaluation implemented. Tests not independently executed.

Next: reconcile PolicySnapshot and ToolchainManifest persistence and complete Subsystem 1 verification.
