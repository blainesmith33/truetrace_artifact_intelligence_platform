## User

## 🔒 LOCKED GOVERNANCE ADDENDUM

TOOLCHAIN MANIFEST (LOCKED)

Each run/session that produces persisted artifacts MUST record a ToolchainManifest
that captures the exact versions/hashes of all executables and configs used.

Minimum required fields:
- toolchain_manifest_id (hash of canonical serialization)
- created_utc
- platform_fingerprint (os, kernel/build, cpu arch)
- tools[]: {name, version_string, binary_hash, config_hash (if any)}
- policy_snapshot_id

All persisted artifacts produced in a run MUST reference the corresponding
toolchain_manifest_id.

If a ToolchainManifest is missing, artifacts are invalid and MUST hard-fail.

