# Historical design excerpts — 1b

Source: `TrueTrace/1b. Evidence & Fingerprinting Engine_69793642-8adc-8326-82e6-56d4e22431c8.md`

Source blob: `6749c828200291e6ab2ff1cbb60d017bdf472a48`

Exact line slices; boundaries are recovery selections, not authoritative document boundaries. Original wording retained.


## Recovery selection: opening-governance (lines 12–190)

# 1b. Evidence & Fingerprinting Engine

## 🔒 AUTHORITATIVE CONTEXT (CARRY-FORWARD)

This chat is a clean continuation of Subsystem 1: Evidence & Fingerprinting Engine.

All governance addenda below are LOCKED and must be treated as authoritative.
Nothing in this chat may weaken, reinterpret, or bypass them.

---

## 🔒 PROJECT CHARTER (AUTHORITATIVE – DO NOT MODIFY)

Aletheia Forensis defines and enforces truth, quality, and correctness for a
personal movie library.

The system analyzes, explains, and proposes — it never silently acts.

Primary objectives (priority order):
- Establish truth
- Enforce correctness
- Assess quality
- Protect data
- Produce trusted outputs

Core principles:
- Determinism
- Evidence over assumption
- Safety by design
- Human authority
- Silence/refusal is preferable to being wrong

---

## 🔒 LOCKED GOVERNANCE ADDENDA (GLOBAL)

### Evidence Snapshot Binding
Every persisted artifact (IdentityObject, QualityObject, DuplicateObject,
Plans, Approvals, ArchiveEntries, AdvisoryPackets when authoritative)
MUST bind to an immutable `evidence_snapshot_id` and `policy_snapshot_id`.

Artifacts MUST NOT:
- depend on current-state evidence
- reinterpret evidence at read time
- mix evidence from multiple snapshots

Missing or invalid snapshot binding → HARD FAIL.

---

### Schema Compatibility & Version Enforcement
- Required fields are STRICT → missing = hard fail
- Unknown OPTIONAL fields are ignored
- Unsupported schema_version → hard fail
- No best-effort parsing or implicit defaults

---

### Stop-State Algebra
Allowed stop-states (exclusive):
- RESOLVED
- UNKNOWN
- UNKNOWN_PENDING
- BLOCKED_HUMAN
- CONFLICT
- HALT_CONFLICT
- HALT_STRUCTURAL

Every decision/output MUST declare exactly one.
No aliases or informal variants allowed.

---

### Determinism Envelope & Reproducibility
Artifacts are deterministic ONLY if all are identical:
- file bytes / file_hash
- extractor binary_hash + config_hash
- schema versions
- policy_snapshot_id
- evidence_snapshot_id
- model_hash (if used)
- advisory_retrieval_set_id (if used)

Any change → NEW evaluation → NEW artifact IDs.

---

### Advisory Non-Authority
Advisory data (RAG, heuristics, ML, external sources) is ALWAYS non-authoritative.
Removing advisory functionality MUST NOT change system behavior.

---

### Authoritative vs Descriptive Data
Authoritative:
- EvidenceObjects, EvidenceSnapshots
- Derived objects bound to evidence
- PolicySnapshots

Descriptive (non-authoritative):
- Filenames, paths
- Embedded media metadata
- Human-readable labels
- Advisory text

Descriptive data MUST NOT influence decisions or stop-states.

---

### No Raw Logs as Authority
Raw logs, console output, filenames, or transient extractor output
are derivation material ONLY and MUST NOT be cited as authority.

---

## 🔒 SUBSYSTEM 1 SCOPE (RECONFIRMED)

Subsystem 1:
- Extracts local, verifiable evidence
- Produces EvidenceObjects and EvidenceSnapshots
- Records extractor provenance and determinism envelope
- Emits explicit EvidenceGap objects on failure

Subsystem 1 DOES NOT:
- determine identity
- rank quality
- decide duplicates
- propose actions
- use online metadata

---

## IMPLEMENTATION STATUS (TRUTHFUL)

### Completed
- Governance fully locked
- Disk layout finalized
- Python project structure created under:
  `src/aletheia_forensis/`
- Virtual environment (.venv) created and active
- blake3 installed successfully in venv
- Canonical JSON helper implemented
- Atomic write + lock primitives implemented
- Schema hard-fail validation helper implemented

### NOT YET IMPLEMENTED (INTENTIONALLY)
- `file_id` hashing module
- `policy_snapshot_id` persistence to disk
- `ExtractorProvenance` model
- `DeterminismEnvelope` model
- EvidenceObject writer (immutable, locked, atomic)
- EvidenceSnapshot writer
- Smoke test execution (blocked earlier by missing modules)

No EvidenceObjects or EvidenceSnapshots have been written yet.

---

## CURRENT GOAL FOR THIS CHAT

Resume Subsystem 1 implementation cleanly, starting with:

1. Deterministic ID primitives:
   - file_id
   - policy_snapshot_id
   - extractor binary_hash / config_hash

2. EvidenceObject construction (header-only, no probes yet)

3. EvidenceSnapshot construction and persistence

All implementation MUST:
- respect locked governance
- hard-fail on schema or snapshot violations
- use atomic writes + locks
- never rely on descriptive data

No code beyond Subsystem 1 is permitted in this chat.


## Recovery selection: locked-primitives (lines 505–551)

## Locked primitives (authoritative)

### A) `file_hash` / `file_id`
- Authoritative bytes hash:
  - `file_hash_bytes = blake3(file_bytes).digest()` (32 bytes)
- Stored identifier string (and **this is what you persist everywhere**):
  - `file_id = "blake3:" + hex(blake3(file_bytes))`
- **Rule:** `file_id == file_hash` (same exact string form), and “file_hash” is just the concept; the persisted field can be named `file_id` for ergonomics.

**Implication:** you only need one public function:
- `compute_file_id(path) -> str  # returns "blake3:<hex>"`

---

### B) `policy_snapshot_id`
Domain-separated, canonical-policy-hash with prefix + trailing newline:

- `policy_snapshot_id = "blake3:" + hex( blake3( b"PolicySnapshot:v1\n" + canonical_json(policy_obj) + b"\n" ) )`

Persistence location (immutable):
- `config/policies/snapshots/blake3/<policy_snapshot_id>.json`

**Invariants:**
- The exact bytes hashed MUST be reproducible (same prefix, same newline behavior, same canonical JSON bytes).
- If file exists and bytes differ → **HARD FAIL**.

---

### C) `extractor.binary_hash`
Authoritative meaning: **hash of executed bytes**, not descriptive versions.

**External tool extractor** (ffprobe/ffmpeg/etc.):
- `binary_hash = "blake3:" + hex( blake3(executable_file_bytes) )`

**Python “extractor” fallback (Phase 2 stepping stone):**
- Build a deterministic manifest:
  - `manifest = {"files":[{"path": "<repo-relative-path>", "hash": "blake3:<hex>"}, ...]}`
  - files list sorted lexicographically by `path` (bytewise / codepoint stable)
  - each file hash computed from file bytes
- Then:
  - `binary_hash = "blake3:" + hex( blake3( b"ExtractorManifest:v1\n" + canonical_json(manifest) + b"\n" ) )`

**Labeling requirement:** when you store provenance, explicitly record `binary_hash_method`:
- `"executable_bytes"` or `"manifest_v1"` (this is descriptive but critical for audit)

---


## Recovery selection: policy-snapshot-contract (lines 1436–1607)

# 🔒 PolicySnapshot — Exact JSON Schema (LOCKED)

## Schema identifier
```
PolicySnapshotSchema:1
```

Any other value → **HARD FAIL**

---

## Canonical on-disk JSON shape

This is the **exact persisted structure** written to disk.

```json
{
  "schema_version": "PolicySnapshotSchema:1",
  "policy_snapshot_id": "blake3:<hex>",
  "created_utc": "YYYY-MM-DDTHH:MM:SSZ",
  "policy": { }
}
```

---

## Field-by-field contract (STRICT)

### `schema_version`
- **Type:** string
- **Required:** yes
- **Allowed values:** exactly
  ```
  "PolicySnapshotSchema:1"
  ```
- **Purpose:** schema compatibility enforcement
- **Failure mode:** unsupported value → HARD FAIL

---

### `policy_snapshot_id`
- **Type:** string
- **Required:** yes
- **Format:**
  ```
  blake3:<64 lowercase hex chars>
  ```
- **Derivation (LOCKED):**
  ```
  blake3(
    "PolicySnapshot:v1\n"
    + canonical_json(policy)
    + "\n"
  )
  ```
- **Validation rule:**
  - MUST recompute and match `policy`
  - mismatch → HARD FAIL

---

### `created_utc`
- **Type:** string
- **Required:** yes
- **Format:** RFC 3339 UTC, no subseconds
  ```
  YYYY-MM-DDTHH:MM:SSZ
  ```
- **Semantics:**
  - Set **once** on first write
  - Never changes
- **Authority class:** authoritative metadata
- **Failure mode:** missing or invalid format → HARD FAIL

---

### `policy`
- **Type:** JSON object
- **Required:** yes
- **Authority:** **FULLY AUTHORITATIVE**
- **Rules:**
  - Must be valid canonical JSON
  - Must contain **only JSON-native types**
    - object, array, string, number, boolean, null
  - Dict keys must be strings
  - No NaN / Infinity
- **Used for:**
  - policy_snapshot_id derivation
  - downstream policy binding
- **Failure mode:** canonicalization failure → HARD FAIL

---

## Canonicalization rules (LOCKED)

The entire record **MUST** be serialized using:

```python
json.dumps(
    obj,
    sort_keys=True,
    separators=(",", ":"),
    ensure_ascii=False,
    allow_nan=False
)
```

Then:
- UTF-8 encoded
- **single trailing newline (`\n`)**
- no BOM
- no extra whitespace

---

## Immutability rules (CRITICAL)

Once written:

- The file **MUST NEVER CHANGE**
- On re-creation:
  - if bytes are identical → OK (idempotent)
  - if bytes differ → **HARD FAIL**

No “merge”, no “update”, no “best effort”.

---

## Persistence location (LOCKED)

```
config/
└── policies/
    └── snapshots/
        └── blake3/
            └── blake3_<hex>.json
```

(`:` replaced with `_` in filename only — value inside JSON keeps `blake3:`)

---

## Explicitly forbidden (HARD FAIL)

- Missing any required field
- Additional top-level fields
- Different field names
- Different casing
- Reordered meaning (ordering in JSON text doesn’t matter, meaning does)
- Computing ID from anything other than `policy`
- Using filenames, paths, or environment state
- Updating `created_utc`

---

## Why this matters (one sentence)

**This schema is the root anchor for determinism, auditability, and trust; if it drifts, everything downstream becomes unverifiable.**

---

### ✅ Status after this step
- PolicySnapshot schema: **LOCKED**
- ID derivation: **LOCKED**
- Persistence semantics: **LOCKED**

You are now formally unblocked to proceed to:

➡ **ExtractorProvenance + DeterminismEnvelope schema**

Say the word and we continue.


## Recovery selection: provenance-and-envelope (lines 1623–1790)

# 🔒 ExtractorProvenance — Exact Schema (LOCKED PROPOSAL)

## Schema identifier
```
ExtractorProvenanceSchema:1
```

## Canonical JSON shape (required fields only)
```json
{
  "schema_version": "ExtractorProvenanceSchema:1",
  "extractor_name": "string",
  "extractor_binary_hash": "blake3:<hex>",
  "extractor_binary_hash_method": "executable_bytes|manifest_v1|wheel_bytes",
  "extractor_config_hash": "blake3:<hex>"
}
```

### Required field contract (STRICT)
- `schema_version`: must equal exactly `"ExtractorProvenanceSchema:1"`
- `extractor_name`: stable identifier (examples: `"ffprobe"`, `"ffmpeg"`, `"aletheia_forensis_py"`)
- `extractor_binary_hash`: authoritative; derived from executed bytes (per your locked rule)
- `extractor_binary_hash_method`: **required** so audit doesn’t confuse manifest vs executable vs wheel
- `extractor_config_hash`: authoritative; must be deterministic from the config object (definition below)

### Optional fields (allowed, ignored by readers unless explicitly supported)
These are *descriptive only* and MUST NOT affect decisions:
```json
{
  "extractor_version_string": "string",
  "resolved_executable_path": "string",
  "platform": { "os": "string", "arch": "string" }
}
```
This aligns with your “unknown optional fields ignored” rule — we do **not** forbid extra fields globally.

---

## 🔒 Unlocked definition we must lock now: `extractor_config_hash`

If we don’t lock this, determinism will drift.

### Locked definition (recommended)
```
extractor_config_hash
  = blake3("ExtractorConfig:v1\n" + canonical_json(config_obj) + "\n")
  = "blake3:<hex>"
```

So: **domain-separated + newline-terminated**, same pattern as PolicySnapshot and ExtractorManifest.

**Question (need your call):** Do you accept this exact prefix string?
- Recommended prefix: `ExtractorConfig:v1`
- If you prefer tying to schema version: `ExtractorConfigSchema:1` is also fine, but pick one and lock it.

---

# 🔒 DeterminismEnvelope — Exact Schema (LOCKED PROPOSAL)

## Schema identifier
```
DeterminismEnvelopeSchema:1
```

## Canonical JSON shape
```json
{
  "schema_version": "DeterminismEnvelopeSchema:1",
  "policy_snapshot_id": "blake3:<hex>",
  "evidence_snapshot_id": "blake3:<hex>",
  "file_id": "blake3:<hex>",
  "extractor_provenance": {
    "schema_version": "ExtractorProvenanceSchema:1",
    "extractor_name": "string",
    "extractor_binary_hash": "blake3:<hex>",
    "extractor_binary_hash_method": "executable_bytes|manifest_v1|wheel_bytes",
    "extractor_config_hash": "blake3:<hex>"
  },
  "model_hash": null,
  "advisory_retrieval_set_id": null
}
```

### Rules (STRICT)
- All required fields must be present → missing = HARD FAIL
- Unsupported schema_version → HARD FAIL
- `file_id` is your locked `"blake3:<hex>"` of file bytes
- `policy_snapshot_id` and `evidence_snapshot_id` must be present (binding rule)
- `model_hash` and `advisory_retrieval_set_id` must be explicitly present, even if `null` (prevents “omitted vs null” drift)

### Optional fields (allowed, ignored unless supported)
- `notes`, `debug`, `host_info`, etc. allowed as optional extras; must never influence decisions.

---

# 🔒 EvidenceSnapshot ID derivation — we should lock the formula now

You’re about to implement EvidenceSnapshot construction. If `evidence_snapshot_id` isn’t locked, you’ll re-fight this later.

### Locked definition (recommended)
Let `snapshot_manifest` be:

```json
{
  "schema_version": "EvidenceSnapshotManifest:1",
  "policy_snapshot_id": "blake3:<hex>",
  "extractor_provenance": { ...same as above... },
  "files": [
    { "file_id": "blake3:<hex>", "byte_size": 123 }
  ]
}
```

Rules:
- `files` sorted lexicographically by `file_id`
- `byte_size` included (helps catch truncation/IO bugs even if hash matches isn’t expected, but it’s an extra invariant)

Then:
```
evidence_snapshot_id
  = blake3("EvidenceSnapshot:v1\n" + canonical_json(snapshot_manifest) + "\n")
  = "blake3:<hex>"
```

**Suggestion:** lock the prefix string exactly as `EvidenceSnapshot:v1` now.

---

# Questions / Suggestions to resolve right now (tight, actionable)

1) **Lock `ExtractorConfig:v1` prefix** (or your preferred string).  
   If you say “yes”, we treat it as authoritative and implement immediately.

2) **Do you want `extractor_name` to be canonicalized?**  
   Recommendation: treat it as a fixed identifier string from a small allowed set per extractor, not free-form. (Free-form increases drift risk.)

3) **Do you want EvidenceSnapshot to include multiple extractors?**  
   Right now we’re assuming one extractor provenance per snapshot. If later you run multiple tools (e.g., `ffprobe` + `mediainfo`), you’ll want:
   - either a list of provenances (sorted), or
   - one snapshot per extractor pipeline stage
   Recommendation (drift-proof): `extractors: [ExtractorProvenance...]` sorted by `extractor_name`.

If you answer nothing, my default drift-proof choice is:
- **Lock config hash prefix**: `ExtractorConfig:v1`
- **Extractor name**: fixed IDs you define in code (not user strings)
- **EvidenceSnapshot supports multiple extractors**: `extractors: []` list (sorted), even if it’s length 1 now

Say “lock defaults” and I’ll write the exact canonical schemas for:
- `EvidenceSnapshotSchema:1`
- `EvidenceObjectSchema:1` (header-only)
- `EvidenceGapSchema:1`
with stop-state usage nailed down for Subsystem 1.

## User

1. I don't know what this is
2. treat it as a fixed identifier string
3. (drift-proof)

## Assistant

Got it. We’ll lock (2) and (3) now, and for (1) I’ll **not** ask you to decide—I'll lock a safe default and explain exactly what it is so it can’t drift.

---

## 1) What “ExtractorConfig:v1” is, and why it exists

It’s **domain separation** for hashes.

## Recovery selection: further-contract-hardening (lines 1791–2433)


Without it, you risk cross-type collisions where two different things happen to hash to the same value because they were hashed as “just canonical JSON bytes.” Domain separation makes the hash input unambiguous:

- Policy snapshot hash input starts with `PolicySnapshot:v1\n`
- Extractor manifest hash input starts with `ExtractorManifest:v1\n`
- Extractor config hash input should start with **its own** tag so it can never be confused with policy or manifest bytes.

### 🔒 Locked definition (we will use)
```
extractor_config_hash
  = blake3("ExtractorConfig:v1\n" + canonical_json(config_obj) + "\n")
  = "blake3:<hex>"
```

That’s all it is: a label string prepended to the bytes before hashing.

✅ This is drift-proof and consistent with your other locked IDs.

---

## 2) extractor_name is a fixed identifier string

Locked.

### 🔒 Rule
`extractor_name` is **not free-form**. It must be chosen from a fixed allowlist you define in code.

Examples (you can adjust names later, but then it’s a schema/policy change):
- `"ffprobe"`
- `"ffmpeg"`
- `"mediainfo"`
- `"aletheia_forensis_manifest"` (for the Phase-2 manifest fallback)

If an unknown extractor_name appears → **HARD FAIL** (Subsystem 1 should not accept mystery extractors).

---

## 3) EvidenceSnapshot supports multiple extractors (drift-proof)

Locked.

### 🔒 Rule
EvidenceSnapshot carries:

- `extractors: [ExtractorProvenance...]`
- Sorted lexicographically by `extractor_name`
- Each ExtractorProvenance contains authoritative binary/config hashes

This prevents later drift when you add a second tool.

---

# 🔒 ExtractorProvenanceSchema:1 (LOCKED)

```json
{
  "schema_version": "ExtractorProvenanceSchema:1",
  "extractor_name": "string",
  "extractor_binary_hash": "blake3:<hex>",
  "extractor_binary_hash_method": "executable_bytes|manifest_v1|wheel_bytes",
  "extractor_config_hash": "blake3:<hex>"
}
```

**Strict rules**
- schema_version must match exactly
- extractor_name must be from allowlist (hard fail otherwise)
- binary hash must be from executed bytes (or explicitly the manifest fallback)
- config hash uses the locked `ExtractorConfig:v1` domain separator

---

# 🔒 DeterminismEnvelopeSchema:1 (LOCKED)

```json
{
  "schema_version": "DeterminismEnvelopeSchema:1",
  "policy_snapshot_id": "blake3:<hex>",
  "evidence_snapshot_id": "blake3:<hex>",
  "file_id": "blake3:<hex>",
  "extractors": [
    {
      "schema_version": "ExtractorProvenanceSchema:1",
      "extractor_name": "string",
      "extractor_binary_hash": "blake3:<hex>",
      "extractor_binary_hash_method": "executable_bytes|manifest_v1|wheel_bytes",
      "extractor_config_hash": "blake3:<hex>"
    }
  ],
  "model_hash": null,
  "advisory_retrieval_set_id": null
}
```

**Strict rules**
- `extractors` must be present (even if length 1)
- list sorted by `extractor_name`
- `model_hash` and `advisory_retrieval_set_id` must be explicitly present (`null` allowed)

---

# 🔒 EvidenceSnapshot ID formula (LOCKED)

We need a deterministic definition now.

### Snapshot manifest (input to hash)
```json
{
  "schema_version": "EvidenceSnapshotManifest:1",
  "policy_snapshot_id": "blake3:<hex>",
  "extractors": [ ...ExtractorProvenance objects... ],
  "files": [
    { "file_id": "blake3:<hex>", "byte_size": 123 }
  ]
}
```

Rules:
- `files` sorted by `file_id`
- `extractors` sorted by `extractor_name`

### ID derivation
```
evidence_snapshot_id
  = blake3("EvidenceSnapshot:v1\n" + canonical_json(snapshot_manifest) + "\n")
  = "blake3:<hex>"
```

---

## One suggestion to lock right now (prevents a subtle drift)

### 🔒 Canonical filenames for stored objects
Because IDs include `blake3:` which contains `:`, and Windows dislikes colons in filenames:

- **Inside JSON**: IDs stay `blake3:<hex>` (authoritative)
- **On disk filename**: replace `:` with `_` *only for the filename*

Example:
- id: `blake3:abcd...`
- filename: `blake3_abcd....json`

This is descriptive and safe.

---

## Next drill-down step

If you say “continue”, next we lock **EvidenceSnapshotSchema:1**, **EvidenceObjectSchema:1 (header-only)**, and **EvidenceGapSchema:1**, including **exact stop-state usage** for Subsystem 1 (so we never invent new states or “almost resolved” artifacts).

## User

.

## Assistant

Perfect. Continuing means we now **lock the remaining Subsystem 1 artifacts** so that nothing downstream can reinterpret, infer, or “fill gaps.”

This is the **final conceptual hardening** for Subsystem 1.

---

# 🔒 EvidenceSnapshotSchema:1 (AUTHORITATIVE — LOCKED)

This is the **persisted snapshot artifact**, not the manifest used to derive the ID.

## Schema identifier
```
EvidenceSnapshotSchema:1
```

## Canonical persisted JSON shape
```json
{
  "schema_version": "EvidenceSnapshotSchema:1",
  "evidence_snapshot_id": "blake3:<hex>",
  "policy_snapshot_id": "blake3:<hex>",
  "created_utc": "YYYY-MM-DDTHH:MM:SSZ",
  "extractors": [
    {
      "schema_version": "ExtractorProvenanceSchema:1",
      "extractor_name": "string",
      "extractor_binary_hash": "blake3:<hex>",
      "extractor_binary_hash_method": "executable_bytes|manifest_v1|wheel_bytes",
      "extractor_config_hash": "blake3:<hex>"
    }
  ],
  "files": [
    {
      "file_id": "blake3:<hex>",
      "byte_size": 123
    }
  ],
  "stop_state": "RESOLVED"
}
```

---

## Strict rules

### Required fields
- All fields shown above are **required**
- Missing → **HARD FAIL**

### Sorting rules (determinism)
- `extractors` sorted lexicographically by `extractor_name`
- `files` sorted lexicographically by `file_id`

### Stop-state rules (Subsystem 1 only)
Allowed:
- `RESOLVED`
- `HALT_STRUCTURAL`

Meaning:
- `RESOLVED`  
  Snapshot is complete, immutable, and valid.
- `HALT_STRUCTURAL`  
  Any schema violation, IO failure, hash mismatch, or persistence failure.

**Subsystem 1 MUST NOT emit:**
- `UNKNOWN`
- `UNKNOWN_PENDING`
- `CONFLICT`
- `BLOCKED_HUMAN`

Those belong to higher subsystems only.

---

## ID binding rule (reaffirmed)
- `evidence_snapshot_id` MUST equal the derived ID from:
  ```
  "EvidenceSnapshot:v1\n" + canonical_json(snapshot_manifest) + "\n"
  ```
- Mismatch → **HARD FAIL**

---

# 🔒 EvidenceObjectSchema:1 (HEADER-ONLY, NO PROBES)

EvidenceObjects are **per-file**, immutable, and snapshot-bound.

## Schema identifier
```
EvidenceObjectSchema:1
```

## Canonical JSON shape
```json
{
  "schema_version": "EvidenceObjectSchema:1",
  "evidence_object_id": "blake3:<hex>",
  "evidence_snapshot_id": "blake3:<hex>",
  "policy_snapshot_id": "blake3:<hex>",
  "file_id": "blake3:<hex>",
  "byte_size": 123,
  "extractors": [
    {
      "schema_version": "ExtractorProvenanceSchema:1",
      "extractor_name": "string",
      "extractor_binary_hash": "blake3:<hex>",
      "extractor_binary_hash_method": "executable_bytes|manifest_v1|wheel_bytes",
      "extractor_config_hash": "blake3:<hex>"
    }
  ],
  "created_utc": "YYYY-MM-DDTHH:MM:SSZ",
  "payload": {},
  "stop_state": "RESOLVED"
}
```

---

## EvidenceObject rules

### `payload`
- Must exist
- For now: **empty object `{}`**
- Later probes add fields under new schema versions only

### Stop-state (Subsystem 1)
Allowed:
- `RESOLVED`
- `HALT_STRUCTURAL`

No partials, no UNKNOWNs.

---

## EvidenceObject ID derivation (LOCKED)

Input manifest:
```json
{
  "schema_version": "EvidenceObjectManifest:1",
  "evidence_snapshot_id": "blake3:<hex>",
  "policy_snapshot_id": "blake3:<hex>",
  "file_id": "blake3:<hex>",
  "byte_size": 123,
  "extractors": [ ... ]
}
```

Then:
```
evidence_object_id
  = blake3("EvidenceObject:v1\n" + canonical_json(manifest) + "\n")
```

This guarantees:
- change in snapshot
- change in extractor
- change in file bytes  
→ **new object, always**

---

# 🔒 EvidenceGapSchema:1 (FAILURE IS DATA)

Subsystem 1 must **never silently skip**.

## Schema identifier
```
EvidenceGapSchema:1
```

## Canonical JSON shape
```json
{
  "schema_version": "EvidenceGapSchema:1",
  "policy_snapshot_id": "blake3:<hex>",
  "file_id": "blake3:<hex>",
  "extractor_name": "string",
  "reason_code": "IO_ERROR|HASH_FAILED|SCHEMA_VIOLATION|UNSUPPORTED_FORMAT",
  "details": "string",
  "created_utc": "YYYY-MM-DDTHH:MM:SSZ",
  "stop_state": "HALT_STRUCTURAL"
}
```

---

## EvidenceGap rules
- Always emitted on failure
- Always `HALT_STRUCTURAL`
- Never merged
- Never converted into EvidenceObjects
- Downstream subsystems may only **observe**, never override

---

# 🔒 Storage layout (final lock)

```
evidence_store/
├── objects/
│   └── blake3/
│       └── blake3_<hex>.json
├── snapshots/
│   └── blake3/
│       └── blake3_<hex>.json
├── gaps/
│   └── blake3/
│       └── gap_<uuid>.json
```

IDs inside JSON remain `blake3:<hex>`  
Filesystem replaces `:` → `_`

---

# Final checks — do we have any open holes?

I see **none**, but here are the **last explicit confirmations** (no action required unless you disagree):

1. **Subsystem 1 emits only RESOLVED or HALT_STRUCTURAL**  
   ✔ aligns with your stop-state algebra

2. **No placeholder EvidenceObjects**  
   ✔ failures go to EvidenceGap only

3. **Extractor list future-proofed**  
   ✔ multiple extractors supported, sorted

4. **No descriptive data influences anything**  
   ✔ filenames, paths, metadata never enter hashes

---

## ✅ Subsystem 1 status after this message

- Governance: **fully locked**
- Schemas: **fully locked**
- ID derivations: **fully locked**
- Stop-states: **fully locked**
- Drift vectors: **eliminated**

There is now **nothing left to decide conceptually** in Subsystem 1.

Next step — only when you’re ready — is **pure implementation**:
- write the models
- wire the writers
- run the smoke test

Say the word when you want to move to code.

## User

keep going

## Assistant

Continuing. At this point the remaining drift risks aren’t “what objects exist,” but **edge semantics**: numeric types, timestamp format, lock scope, idempotency rules, and how failures are classified. If we lock these now, implementation becomes mechanical.

---

# 🔒 Canonical type policy (LOCK THIS NOW)

Your canonical JSON will accept numbers, but **Python floats are a determinism hazard** even when finite.

## Locked rule (recommended)
- **Authoritative artifacts MUST NOT contain floats** anywhere (including nested structures), unless a future schema explicitly permits them with a defined encoding.
- Allowed numeric types: **integers only**.

### Enforcement
- During validation, recursively reject any `float`.
- This applies to:
  - PolicySnapshot `policy`
  - Extractor config objects
  - Snapshot manifests
  - EvidenceObjects/EvidenceSnapshots

✅ Outcome: no float round-trip drift between tools/languages.

If you want exceptions later (e.g., bitrates), encode as:
- integer + unit, or
- scaled integer (e.g., “fps_times_1000”).

---

# 🔒 Timestamp format (LOCKED)

You already used: `YYYY-MM-DDTHH:MM:SSZ`

## Locked rule
- UTC only
- no sub-seconds
- trailing `Z` required
- regex:
  ```
  ^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$
  ```

### Additional lock
- `created_utc` is **write-once**, read-back forever.
- Never participates in any hash input (IDs remain independent of created time).

---

# 🔒 Filename mapping (LOCKED)

Inside JSON: `blake3:<hex>`  
On disk: replace colon with underscore.

## Locked rule
- filename stem for `blake3:<hex>` is:
  - `blake3_<hex>`

Example:
- id: `blake3:abcd...`
- path: `.../blake3/blake3_abcd....json`

**No other transformations**.

---

# 🔒 Atomic write + fsync + lock semantics (LOCKED)

This is where most “looks deterministic but isn’t” bugs happen.

## Locked write protocol (authoritative)
For any persisted artifact file `X.json`:

1. Acquire lock: `X.json.lock` (exclusive)
2. If `X.json` exists:
   - read bytes
   - if bytes identical to would-be bytes → return OK
   - else → **HARD FAIL (immutability violation)**
3. Else:
   - write to temp file in same directory (e.g., `.tmp.<pid>.<rand>`)
   - fsync temp file
   - atomic rename to `X.json`
   - fsync directory
4. Release lock

### Locked rule: lock granularity
- Locks are **per target artifact file**, not global.
- But directory creation must also be safe:
  - create directories before lock, or
  - lock a directory-level lock file once per dir on first creation (either is fine)

---

# 🔒 Read-time authority rule (LOCKED)

You already have: “No raw logs as authority.” Extend this to parsing.

## Locked rule
- The **authoritative record is the exact bytes on disk**.
- JSON parsing is allowed only to:
  - validate required fields
  - re-derive IDs for verification
  - return structured objects for convenience

But any discrepancy between parsed content and stored bytes is irrelevant; bytes win.

---

# 🔒 Schema enforcement detail (LOCKED)

You said:
- required strict
- unknown optional ignored
- unsupported schema version hard-fail

We need one more lock:

## Locked rule: “no unexpected top-level fields” is NOT required
Because you also said “unknown OPTIONAL fields are ignored,” which implies extra fields are allowed.

So:

- **Required fields**: must exist and type-check → else HARD FAIL
- **Unknown fields**: allowed, ignored (but preserved in persisted bytes)

✅ This enables future extension without breaking readers.

If you *do* want “no extra fields” for some artifacts, that must be a schema-specific rule (not global).

---

# 🔒 Extractor allowlist (LOCKED)

You answered: fixed identifier string.

## Locked rule
Subsystem 1 maintains an allowlist constant:
- `ALLOWED_EXTRACTOR_NAMES = {...}`

If a provenance object uses a name not in the allowlist → **HARD FAIL**

This prevents “ffprobe”, “FFProbe”, “ffprobe.exe” drift.

---

# 🔒 EvidenceGap determinism and naming (LOCKED)

EvidenceGap is not part of determinism envelope (it’s failure telemetry), so it does not need deterministic IDs, but it must still be immutable.

## Locked rules
- `stop_state` always `HALT_STRUCTURAL`
- file naming:
  - `gap_<uuidv4>.json` is acceptable because gaps are not deterministic outputs
- BUT: gaps must still be write-once immutable under lock+atomic semantics

### Suggested additional lock
Add a stable `gap_hash` for dedup/debug (optional):
- `gap_hash = blake3("EvidenceGap:v1\n" + canonical_json(gap_without_created_utc) + "\n")`
- purely for grouping; not used for decisions

This is optional; if you do it, keep it descriptive-only.

---

# 🔒 “One snapshot, one policy” enforcement (LOCKED)

You already have “no mixing snapshots.” Add an explicit Subsystem 1 check:

## Locked rule
When constructing an EvidenceSnapshot:
- all EvidenceObjects emitted under it MUST use the **same**:
  - `policy_snapshot_id`
  - `extractors[]` list
- otherwise: **HARD FAIL** (HALT_STRUCTURAL)

This prevents accidental cross-run mixing.

---

# 🔒 Minimal smoke-test contract (LOCKED)

Before any probes exist, you can still prove correctness.

## Smoke test must verify:
1) `policy_snapshot_id` stable across reruns
2) EvidenceSnapshot ID stable given same inputs
3) EvidenceObject ID stable given same inputs
4) Immutability:
   - second run does not rewrite bytes
5) Tamper detection:
   - if you modify a stored policy snapshot file, rerun must hard-fail

No external tools needed.

---

# Remaining question (the only real one left)

You locked the **binary hash** method(s), but we haven’t explicitly locked **extractor_config** yet beyond its hash prefix.

## My recommendation (drift-proof)
- For each extractor, define a minimal config object schema:
  - `{"schema_version":"ExtractorConfigSchema:1", "settings":{...}}`
- Then compute hash from that object.

This prevents “empty dict vs omitted config” drift.

If you don’t want a config schema yet, lock the rule:
- `config_obj` MUST exist and MUST be `{}` for now (not omitted).

Either way is fine, but it must be one or the other.

---

If you respond with either:
- **“config must exist, empty dict for now”** (fastest), or
- **“define ExtractorConfigSchema:1”** (most formal)

…I’ll lock the exact config schema and then we are truly at “nothing left but code.”

## User

.

## Assistant

Understood. We will **define and lock `ExtractorConfigSchema:1` formally**. This removes the last ambiguity in the determinism envelope for Subsystem 1.

Everything below is **authoritative, copy-paste canonical**, and final for Subsystem 1.

---


## Recovery selection: extractor-config-contract (lines 2434–2602)

# 🔒 ExtractorConfigSchema:1 (AUTHORITATIVE — LOCKED)

## Purpose (non-negotiable)
The Extractor Config exists to ensure that **any change in extractor behavior**, even with the same binary, **forces a new hash, a new envelope, and new downstream artifacts**.

No implicit defaults.  
No omitted config.  
No “empty means same as before” ambiguity.

---

## Schema identifier
```
ExtractorConfigSchema:1
```

Unsupported value → **HARD FAIL**

---

## Canonical JSON shape (persisted + hashed)

```json
{
  "schema_version": "ExtractorConfigSchema:1",
  "settings": {}
}
```

---

## Field-by-field contract (STRICT)

### `schema_version`
- **Type:** string
- **Required:** yes
- **Allowed values:** exactly
  ```
  "ExtractorConfigSchema:1"
  ```
- **Purpose:** schema compatibility + future evolution
- **Failure mode:** missing or unsupported → HARD FAIL

---

### `settings`
- **Type:** JSON object
- **Required:** yes (MUST exist even if empty)
- **Authority:** FULLY AUTHORITATIVE
- **Rules:**
  - Must be a JSON object
  - Keys must be strings
  - Values must be JSON-native types
  - **No floats** (per numeric lock)
  - Empty `{}` is valid and meaningful

> Empty `{}` means “this extractor is running with its default, locked behavior.”

---

## 🔒 Extractor Config Hash (LOCKED)

### Hash derivation (authoritative)
```
extractor_config_hash
  = blake3(
      "ExtractorConfig:v1\n"
      + canonical_json({
          "schema_version": "ExtractorConfigSchema:1",
          "settings": {...}
        })
      + "\n"
    )
  = "blake3:<hex>"
```

### Notes
- The **entire object** is hashed, not just `settings`
- Prefix string is **exactly**:
  ```
  ExtractorConfig:v1
  ```
- Trailing newline is required
- Any change in settings → new hash → new determinism envelope

---

## 🔒 Interaction with ExtractorProvenance (FINAL)

ExtractorProvenance now binds **three independent authorities**:

```json
{
  "schema_version": "ExtractorProvenanceSchema:1",
  "extractor_name": "ffprobe",
  "extractor_binary_hash": "blake3:<hex>",
  "extractor_binary_hash_method": "executable_bytes",
  "extractor_config_hash": "blake3:<hex>"
}
```

Meaning:
- Same binary + different config → **different provenance**
- Different binary + same config → **different provenance**
- Same binary + same config → provenance identical

No ambiguity remains.

---

## 🔒 Validation rules (Subsystem 1 MUST enforce)

- Config object MUST exist (never omitted)
- Schema version MUST match
- `settings` MUST exist (even if empty)
- Non-string keys → HARD FAIL
- Floats anywhere → HARD FAIL
- Unsupported schema_version → HARD FAIL

---

## 🔒 Why this matters (one sentence)

**Without a formal ExtractorConfig schema, two extractions that “look the same” can silently diverge; this schema makes divergence impossible without detection.**

---

## ✅ Subsystem 1 — FINAL STATUS

After this lock:

- PolicySnapshot ✔
- File identity ✔
- Extractor binary provenance ✔
- Extractor config provenance ✔
- Determinism envelope ✔
- EvidenceSnapshot ✔
- EvidenceObject ✔
- EvidenceGap ✔
- Stop-state algebra ✔
- Canonical serialization ✔
- Atomic persistence ✔

**There are no remaining conceptual decisions in Subsystem 1.**

The next step is purely mechanical implementation.

When you’re ready, say:
> **“Proceed to Subsystem 1 code implementation order.”**

And we will move cleanly into code with zero governance drift.

## User

.

## Assistant

Understood. Here is the **precise, no-drift, mechanical implementation order for Subsystem 1**.  
Nothing conceptual remains; this is the **only correct build sequence** given the locks you’ve established.

---

# ✅ Subsystem 1 — Code Implementation Order (AUTHORITATIVE)

This order is **mandatory**. Deviating will either block you later or force refactors that violate immutability.

---


## Recovery selection: implementation-roadmap (lines 2603–2805)

## Phase 0 — Preconditions (verify, do not change)

Before writing new code, confirm these already exist and work:

- `canonical_json()` and `canonical_json_bytes()` (strict, no floats, no NaN)
- Atomic write helper (temp file → fsync → rename → fsync dir)
- File-level lock helper (`*.lock`)
- Schema hard-fail validator helper
- Directory layout already finalized

If any of these are missing or leaky, stop and fix **before** Phase 1.

---

## Phase 1 — ID & Hash Primitives (FOUNDATION)

**Goal:** determinism primitives that never change again.

### Implement files
```
src/aletheia_forensis/ids/primitives.py
```

### Implement functions (exactly)
1. `blake3_id(data: bytes) -> str`
2. `compute_file_id(path: Path) -> (file_id: str, byte_size: int)`
3. `compute_policy_snapshot_id(policy_obj: dict) -> str`
4. `compute_executable_binary_hash(exe_path: Path) -> str`
5. `compute_extractor_manifest(...)`
6. `compute_extractor_manifest_binary_hash(manifest_obj: dict) -> str`
7. `compute_extractor_config_hash(config_obj: dict) -> str`

### Required tests
- Hash stability
- Domain separator correctness
- Newline correctness
- Canonical JSON enforcement

🚫 **Do not** reference disk persistence yet.

---

## Phase 2 — PolicySnapshot Persistence (ROOT AUTHORITY)

**Goal:** immutable policy anchor that everything else binds to.

### Implement file
```
src/aletheia_forensis/policy/snapshot_store.py
```

### Implement
- `persist_policy_snapshot()` (read-first, write-once)
- Schema enforcement: `PolicySnapshotSchema:1`
- Immutability enforcement
- Idempotent re-entry
- Hard-fail on mismatch

### Required tests
- Same policy → same ID → same bytes
- Tampered file → hard fail
- Unsupported schema → hard fail

🚫 Nothing else may reference policy until this is correct.

---

## Phase 3 — ExtractorConfig & ExtractorProvenance Models

**Goal:** provenance that fully closes the determinism envelope.

### Implement files
```
src/aletheia_forensis/provenance/extractor_config.py
src/aletheia_forensis/provenance/extractor_provenance.py
```

### Implement
- `ExtractorConfigSchema:1` validation
- `ExtractorProvenanceSchema:1` validation
- Allowlist enforcement for `extractor_name`
- Config hash binding (`ExtractorConfig:v1`)

### Required tests
- Same binary + same config → same provenance
- Same binary + different config → different provenance
- Unknown extractor → hard fail

🚫 No EvidenceObjects yet.

---

## Phase 4 — EvidenceSnapshot Construction (STRUCTURAL BACKBONE)

**Goal:** snapshot identity & grouping — still no probes.

### Implement file
```
src/aletheia_forensis/evidence/snapshot.py
```

### Implement
- Snapshot manifest builder
- `evidence_snapshot_id` derivation
- `EvidenceSnapshotSchema:1`
- Stop-state enforcement (RESOLVED / HALT_STRUCTURAL only)
- Persistence (atomic + immutable)

### Required tests
- Same inputs → same snapshot ID
- File order does not affect ID
- Extractor order does not affect ID
- Tamper detection

🚫 Do not emit EvidenceObjects yet.

---

## Phase 5 — EvidenceObject Header-Only Implementation

**Goal:** per-file immutable objects bound to snapshot.

### Implement file
```
src/aletheia_forensis/evidence/object.py
```

### Implement
- Manifest builder
- `evidence_object_id` derivation
- `EvidenceObjectSchema:1`
- Payload `{}` only
- Stop-state enforcement

### Persistence
```
evidence_store/objects/blake3/blake3_<hex>.json
```

### Required tests
- Object ID changes if:
  - file bytes change
  - snapshot changes
  - extractor changes
- Re-run is idempotent
- Byte-for-byte immutability

---

## Phase 6 — EvidenceGap Emission (FAILURE IS DATA)

**Goal:** no silent failures.

### Implement file
```
src/aletheia_forensis/evidence/gap.py
```

### Implement
- `EvidenceGapSchema:1`
- Always `HALT_STRUCTURAL`
- UUID filename
- Immutable write

### Required tests
- Gap emitted on IO error
- Gap emitted on schema violation
- No EvidenceObject written on failure

---

## Phase 7 — End-to-End Smoke Test (NO PROBES)

**Goal:** prove determinism without media parsing.

### Smoke test must:
1. Create policy snapshot
2. Hash a test file
3. Create extractor config `{}` + provenance
4. Create EvidenceSnapshot
5. Create EvidenceObject
6. Re-run entire flow
7. Assert:
   - IDs unchanged
   - Bytes unchanged
   - No duplicate writes

🚫 No ffprobe, no mediainfo, no online calls.

---

## Phase 8 — Lock & Freeze Subsystem 1

After smoke test passes:

- Tag schema versions as frozen
- Do **not** modify ID derivation logic again
- Any future change → **new schema version only**

---

## Final Statement (important)


## Recovery selection: implementation-checkpoint (lines 6169–6370)

## 1. Canonical Serialization (FOUNDATIONAL – DONE)
**File**
```
src/aletheia_forensis/util/canonical_json.py
```

**Status**
- `canonical_json()` implemented and hardened
- `canonical_json_bytes()` implemented
- Enforced rules:
  - sorted keys
  - no floats (at all)
  - no NaN / Infinity
  - only JSON-native types
  - UTF-8 encoding
- This is now the **sole legal byte source for hashing**

🔒 **Frozen** — do not modify without a schema bump.

---

## 2. Deterministic ID & Hash Primitives (DONE)
**File**
```
src/aletheia_forensis/ids/primitives.py
```

**Implements**
- `file_id == file_hash == blake3(file_bytes)`
- `compute_policy_snapshot_id`
- `compute_extractor_config_hash`
- `compute_extractor_manifest_binary_hash`
- executable binary hashing
- manifest fallback hashing

All domain separators and newline rules are correct and tested.

🔒 **Frozen**

---

## 3. PolicySnapshot Persistence (DONE)
**File**
```
src/aletheia_forensis/policy/snapshot_store.py
```

**Implements**
- Immutable, write-once policy snapshots
- Deterministic `policy_snapshot_id`
- Read-first / idempotent behavior
- Canonical byte enforcement
- Tamper detection
- Locked on-disk location:
  ```
  config/policies/snapshots/blake3/blake3_<hex>.json
  ```

This is the **root authority** for all downstream artifacts.

🔒 **Frozen**

---

## 4. Extractor Configuration (DONE)
**File**
```
src/aletheia_forensis/provenance/extractor_config.py
```

**Implements**
- `ExtractorConfigSchema:1`
- Mandatory config object (never omitted)
- Deterministic config hash
- Empty `{}` explicitly allowed and meaningful

🔒 **Frozen**

---

## 5. Extractor Provenance (DONE)
**File**
```
src/aletheia_forensis/provenance/extractor_provenance.py
```

**Implements**
- `ExtractorProvenanceSchema:1`
- Fixed extractor name allowlist
- Binary hash + hash method
- Config hash binding
- Construction via `from_parts()` guarantees consistency

🔒 **Frozen**

---

## 6. Test Infrastructure (DONE)
- Pytest installed and working
- `src/`-layout issue understood
- Correct invocation:
  ```bash
  PYTHONPATH=src pytest
  ```
- Root cause of prior failures fixed:
  - accidental test/impl overwrite corrected
  - dev smoke test removed from pytest collection

---

# 🟡 WHAT IS PARTIALLY DONE (but unblocked)

## Evidence Store Directories
You already have:
```
evidence_store/
├── objects/blake3
├── artifacts/blake3
├── quarantine/{corrupted,partial,unreadable}
```

This is correct and ready.  
**No evidence has been written yet** (expected).

---

# ❌ WHAT IS NOT DONE YET (NEXT WORK)

These are the **only remaining tasks in Subsystem 1**.

## 7. EvidenceSnapshot (NOT STARTED)
**To create**
```
src/aletheia_forensis/evidence/snapshot.py
```

**Will implement**
- EvidenceSnapshotSchema:1
- Snapshot manifest builder
- Deterministic `evidence_snapshot_id`
- Binding:
  - policy_snapshot_id
  - extractor provenance list
  - file_id list
- Atomic persistence to:
  ```
  evidence_store/snapshots/blake3/
  ```

---

## 8. EvidenceObject (NOT STARTED)
**To create**
```
src/aletheia_forensis/evidence/object.py
```

**Will implement**
- EvidenceObjectSchema:1
- Header-only object (no probes yet)
- Bound to:
  - evidence_snapshot_id
  - policy_snapshot_id
  - file_id
- Deterministic object ID
- Persistence to:
  ```
  evidence_store/objects/blake3/
  ```

---

## 9. EvidenceGap (NOT STARTED)
**To create**
```
src/aletheia_forensis/evidence/gap.py
```

**Will implement**
- Failure artifacts only
- Always `HALT_STRUCTURAL`
- UUID filenames (non-deterministic allowed)
- Immutable persistence

---

## 10. Final Smoke Test (NOT DONE)
**Purpose**
- Prove determinism end-to-end **without media probes**

**Will test**
1. PolicySnapshot creation
2. File hashing
3. ExtractorConfig + Provenance
4. EvidenceSnapshot
5. EvidenceObject
6. Idempotent re-run (no byte drift)

---

# 🧭 WHERE YOU ARE RIGHT NOW


## Recovery selection: completion-and-remaining-work (lines 8150–8227)

---

# 1) What we completed in **1b** (done + verified)

## A) Provenance layer (Step 3)
- ✅ `src/aletheia_forensis/provenance/extractor_config.py`
  - `ExtractorConfigSchema:1`
  - deterministic `config_hash()` via `compute_extractor_config_hash`
- ✅ `src/aletheia_forensis/provenance/extractor_provenance.py`
  - `ExtractorProvenanceSchema:1`
  - fixed extractor allowlist
  - binds binary hash + method + config hash
- ✅ Tests exist and your pytest environment is functional (venv + `pytest.ini` + `PYTHONPATH=src` workflow validated)

## B) EvidenceSnapshot (Step 4) — **core + persistence**
- ✅ `src/aletheia_forensis/evidence/__init__.py`
- ✅ `src/aletheia_forensis/evidence/snapshot.py`
  - canonical manifest build:
    - sort extractors by `extractor_name`
    - sort files by `file_id`
    - no descriptive data
  - deterministic `compute_evidence_snapshot_id()` with domain separator:
    - `EvidenceSnapshot:v1\n` + canonical_json(manifest) + `\n`
  - ✅ persistence added:
    - write-once, idempotent
    - canonical bytes enforced on disk (immutability check)
    - stop_state forced to `"RESOLVED"` for persisted snapshots (Subsystem 1)
- ✅ Tests added and passing:
  - `test_evidence_snapshot_min.py` (protocol + order invariance)
  - `test_evidence_snapshot_persist_min.py` (idempotent persistence)

## C) Storage wrappers added to match engine expectations (unblocked future work)
- ✅ `src/aletheia_forensis/storage/atomic.py`
  - added `atomic_write_bytes(path, bytes)` wrapper (byte-exact)
- ✅ `src/aletheia_forensis/storage/locks.py`
  - added `file_lock(path)` wrapper around existing `FileLock`

## D) Hygiene / workflow stabilization
- ✅ `pytest.ini` exists
- ✅ `dev_smoke_test.py` renamed to `dev_smoke.py` to stop pytest collecting it
- ✅ You cleaned the stray typo test artifact and created required evidence_store snapshot folders

---

# 2) What still needs to be done in Subsystem 1 (remaining scope)

## Next build items
1) **EvidenceObject (header-only)**
   - new module: `src/aletheia_forensis/evidence/object.py`
   - must bind (required fields):
     - `schema_version`
     - `evidence_snapshot_id`
     - `policy_snapshot_id`
     - `file_id`
     - extractor provenance reference(s) *as needed by your chosen EvidenceObject structure*
   - deterministic ID + immutable persistence to:
     - `evidence_store/objects/blake3/`

2) **EvidenceGap artifact**
   - new module: `src/aletheia_forensis/evidence/gap.py`
   - write-once diagnostic artifact (Subsystem 1 failure output)
   - stop_state: **HALT_STRUCTURAL**
   - persisted to:
     - `evidence_store/gaps/blake3/` (you created the folder)

3) **Smoke test runner (Subsystem 1 only)**
   - update or create a minimal `dev_smoke.py` that:
     - persists a PolicySnapshot
     - computes file_id from real bytes (can use a tiny temp file)
     - builds ExtractorConfig + ExtractorProvenance
     - persists EvidenceSnapshot
     - persists EvidenceObject
     - reruns and proves idempotency (no drift)

That’s it. No identity, quality, duplicates, or advisory work in Subsystem 1.

---


## Recovery selection: continuation-handoff (lines 8228–8395)

# 3) Copy/paste block to start **1c. Evidence & Fingerprinting Engine**

Paste this as the first message in the new chat:

```text
# 1c. Evidence & Fingerprinting Engine

## 🔒 AUTHORITATIVE CONTEXT (CARRY-FORWARD)

This chat is a clean continuation of Subsystem 1: Evidence & Fingerprinting Engine.

All governance addenda below are LOCKED and must be treated as authoritative.
Nothing in this chat may weaken, reinterpret, or bypass them.

---

## 🔒 PROJECT CHARTER (AUTHORITATIVE – DO NOT MODIFY)

Aletheia Forensis defines and enforces truth, quality, and correctness for a
personal movie library.

The system analyzes, explains, and proposes — it never silently acts.

Primary objectives (priority order):
- Establish truth
- Enforce correctness
- Assess quality
- Protect data
- Produce trusted outputs

Core principles:
- Determinism
- Evidence over assumption
- Safety by design
- Human authority
- Silence/refusal is preferable to being wrong

---

## 🔒 LOCKED GOVERNANCE ADDENDA (GLOBAL)

### Evidence Snapshot Binding
Every persisted artifact (IdentityObject, QualityObject, DuplicateObject,
Plans, Approvals, ArchiveEntries, AdvisoryPackets when authoritative)
MUST bind to an immutable `evidence_snapshot_id` and `policy_snapshot_id`.

Artifacts MUST NOT:
- depend on current-state evidence
- reinterpret evidence at read time
- mix evidence from multiple snapshots

Missing or invalid snapshot binding → HARD FAIL.

---

### Schema Compatibility & Version Enforcement
- Required fields are STRICT → missing = hard fail
- Unknown OPTIONAL fields are ignored
- Unsupported schema_version → hard fail
- No best-effort parsing or implicit defaults

---

### Stop-State Algebra
Allowed stop-states (exclusive):
- RESOLVED
- UNKNOWN
- UNKNOWN_PENDING
- BLOCKED_HUMAN
- CONFLICT
- HALT_CONFLICT
- HALT_STRUCTURAL

Every decision/output MUST declare exactly one.
No aliases or informal variants allowed.

---

### Determinism Envelope & Reproducibility
Artifacts are deterministic ONLY if all are identical:
- file bytes / file_hash
- extractor binary_hash + config_hash
- schema versions
- policy_snapshot_id
- evidence_snapshot_id
- model_hash (if used)
- advisory_retrieval_set_id (if used)

Any change → NEW evaluation → NEW artifact IDs.

---

### Advisory Non-Authority
Advisory data (RAG, heuristics, ML, external sources) is ALWAYS non-authoritative.
Removing advisory functionality MUST NOT change system behavior.

---

### Authoritative vs Descriptive Data
Authoritative:
- EvidenceObjects, EvidenceSnapshots
- Derived objects bound to evidence
- PolicySnapshots

Descriptive (non-authoritative):
- Filenames, paths
- Embedded media metadata
- Human-readable labels
- Advisory text

Descriptive data MUST NOT influence decisions or stop-states.

---

### No Raw Logs as Authority
Raw logs, console output, filenames, or transient extractor output
are derivation material ONLY and MUST NOT be cited as authority.

---

## 🔒 SUBSYSTEM 1 SCOPE (RECONFIRMED)

Subsystem 1:
- Extracts local, verifiable evidence
- Produces EvidenceObjects and EvidenceSnapshots
- Records extractor provenance and determinism envelope
- Emits explicit EvidenceGap objects on failure

Subsystem 1 DOES NOT:
- determine identity
- rank quality
- decide duplicates
- propose actions
- use online metadata

---

## IMPLEMENTATION STATUS (TRUTHFUL)

### Completed in 1b
- canonical JSON + canonical_json_bytes hardened
- deterministic ID primitives (file_id==file_hash, policy_snapshot_id, extractor hashes)
- PolicySnapshot persistence (immutable, idempotent)
- ExtractorConfig + ExtractorProvenance (schemas + allowlist)
- EvidenceSnapshot manifest + deterministic ID + persistence (immutable, idempotent)
- storage wrappers added: atomic_write_bytes(), file_lock()
- pytest.ini present; tests passing for EvidenceSnapshot

### Not yet implemented (remaining Subsystem 1 work)
- EvidenceObject (header-only) creation + deterministic persistence
- EvidenceGap artifact creation + persistence (HALT_STRUCTURAL)
- Subsystem 1 smoke test runner (end-to-end, no probes)

---

## CURRENT GOAL FOR THIS CHAT (1c)

Proceed one step at a time:

1) Implement EvidenceObject (header-only, deterministic, immutable persistence)
2) Implement EvidenceGap (HALT_STRUCTURAL, immutable persistence)
3) Implement Subsystem 1 smoke test (PolicySnapshot -> EvidenceSnapshot -> EvidenceObject, rerun idempotency)
```

---

When you open 1c, tell me **“start EvidenceObject”** and I’ll give you exactly **one step**: create the `evidence/object.py` scaffold (nothing else).

