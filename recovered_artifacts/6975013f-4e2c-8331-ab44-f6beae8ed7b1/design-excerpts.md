# Historical design excerpts — 1a

Source: `TrueTrace/1a. Evidence & Fingerprinting Engine_6975013f-4e2c-8331-ab44-f6beae8ed7b1.md`

Source blob: `0ba15da869f2d8f21ef7214e49e5b45715e8eec7`

Exact line slices; boundaries are recovery selections, not authoritative document boundaries. Original wording retained.


## Recovery selection: original-charter (lines 13–130)

Reel Forensics System

PROJECT CHARTER (AUTHORITATIVE – DO NOT MODIFY)

🎬 Purpose
Aletheia Forensis defines and enforces truth, quality, and correctness for a personal movie library.

Its purpose is to:

determine what each video file actually contains

detect and explain errors (mislabels, duplicates, inferior versions)

rank versions by objective playback quality

produce trusted, reviewable outputs, including a complete movie archive list

The system analyzes, explains, and proposes — it never silently acts.

Primary Objectives (priority order)

Establish truth

What movie does each file represent?

Is it mislabeled?

Is it duplicate content?

Enforce correctness

Duplicate content under different names is always an error

Mislabeling must be identified and explained

Assess quality

Quality is objective, explainable, and evidence-based

Visual quality dominates, audio second

Protect data

Read-only by default

No destructive actions without explicit human approval

All actions reversible

Produce trusted outputs

QC reports

Proposed correction plans (dry-run)

Canonical movie archive list

Core Principles (non-negotiable)

Determinism

Evidence over assumption

Safety by design

Human authority

Silence/refusal is preferable to being wrong

Evidence Hierarchy (highest to lowest authority)

Local, verifiable evidence
(fingerprints, hashes, runtime, streams, observable playback)

Derived local inference

Online evidence (advisory only)

Descriptive metadata (never authoritative)

Conflicting authoritative evidence halts action.

Identity Rules

A movie identity is defined by:

Title

Release year

Cut / edition

Different cuts are always separate identities.

Quality Rules (locked)

Quality is objective playback quality

Visual > Audio > Evidence Completeness

Any lack of evidence lowers score

Ambiguity is a negative signal

Playback Quality (PQ) is monotonic

Evidence Completeness (EC) may change as evidence is added

Final Constraint

When unsure, the system must stop.

END PROJECT CHARTER

SUBSYSTEM: Evidence & Fingerprinting Engine

SCOPE


## Recovery selection: extractor-contract (lines 3176–3402)

### Additions (LOCKED)

## 1) LOCKED Extractor Contract

All extraction steps in this subsystem MUST conform to the following contract. This applies to *every* probe (ffprobe, ffmpeg, mediainfo, b3sum, internal Python extractors, etc.).

### 1.1 Required extractor fields (per probe invocation)

Each probe recorded in an Evidence Object MUST include:

- `extractor.name`  
  Human-readable identifier (e.g., `ffprobe`, `ffmpeg_decode_window`, `b3sum`, `python_phash`)

- `extractor.version`  
  Tool version string, as reported by the tool.

- `extractor.binary_hash` (**mandatory**)  
  Cryptographic hash of the executable binary actually run.  
  - Prefer: `blake3:<hex>`  
  - Acceptable: `sha256:<hex>`  
  - If the extractor is a script/module, hash the resolved entrypoint file bytes.

- `extractor.config_hash` (**mandatory**)  
  Hash of the **effective configuration** used by that extractor invocation. This MUST include:
  - normalized argument vector
  - pinned environment variables (e.g., `LC_ALL`, `TZ`)
  - decode policy identifiers (e.g., `no_hwaccel`)
  - normalization_version and policy_version references
  - any thresholds/window plans/resampling/scaling params

- `extractor.determinism_claim` (**mandatory**)  
  One of:
  - `deterministic`  
  - `platform_sensitive`  
  - `heuristic`

### 1.2 Determinism claim enforcement

- If `extractor.determinism_claim = platform_sensitive`  
  then the observation MUST include a **platform fingerprint** (already required globally, but this makes it *mandatory at the probe level* when sensitivity is declared).

- If `extractor.determinism_claim = heuristic`  
  then the probe MUST:
  - record all parameters in `extractor.config_hash` inputs, and
  - be marked **Tier B** (advisory local evidence), unless explicitly elevated by a pinned, deterministic algorithm definition.

### 1.3 Failure reporting (non-negotiable)

- **Failure evidence objects are mandatory. No silent `None`.**  
  For any extractor invocation that fails (non-zero exit code, parse failure, read error, timeout, or partial output), the Evidence Object MUST record:
  - `status = "fail"` (or `"partial"`)
  - exit code (if applicable)
  - stdout/stderr as hashed artifacts (or a capped excerpt + artifact ref)
  - failure classification code (normalized enum)
  - any recoverability flag (`retryable: true|false`)

- **Evidence gap objects are mandatory for missing probes.**  
  If a probe is not executed (policy choice, tool missing, permission denied), an explicit gap record MUST be emitted:
  - `status = "skipped"`
  - `gap_code = "GAP_*"`
  - `reason = policy|missing_tool|permission|unsupported|other`
  - `extractor.name` must still be recorded (e.g., `"ffmpeg_decode_full"`) even if it did not run.

### 1.4 Probe record schema (normative)

Each probe entry MUST be stored as a structured record under the observation (naming can be `probes[]` or `extractor_runs[]`, but fields are locked):

- `probe_id` (stable within the observation)
- `extractor.{name, version, binary_hash, config_hash, determinism_claim}`
- `command_signature_hash` (may be derived; still permitted)
- `status ∈ {ok, fail, partial, skipped}`
- `tier ∈ {A, B}`
- `artifacts[]` (hash refs)
- `gap_code?`
- `failure_code?`

---

## 2) Evidence Cache Key (LOCKED)

Caching must be keyed deterministically and must never allow stale reuse across tool/config/policy drift.

### 2.1 Canonical cache key

For every cached result (including artifacts and derived normalized outputs), the cache key MUST include:

**`(file_hash, extractor_binary_hash, config_hash, policy_snapshot_id)`**

Where:

- `file_hash` = Tier A file bytes hash (content_id)
- `extractor_binary_hash` = from Extractor Contract
- `config_hash` = from Extractor Contract (effective config)
- `policy_snapshot_id` = immutable identifier for the active Evidence Engine policy snapshot, including:
  - policy_version
  - normalization_version
  - decode_policy_id
  - window_plan_id(s) if applicable
  - any global toggles impacting output

### 2.2 Cache safety rules (reinforced)

- If any component of the cache key changes → **cache miss** → recompute
- Cache entries MUST record the cache key used
- Cache entries MUST be invalidated on any policy snapshot change
- Paths, mtimes, and inode hints are **never** sufficient cache keys

---

## 3) Mutual Exclusion Group Rules (LOCKED)

To enable conflict detection downstream (and within this subsystem when multiple probes disagree), every Evidence Object MUST populate the following fields on **every claim-bearing record** (at minimum, each probe result and each normalized evidence claim).

### 3.1 Required fields

- `claim_type` (**mandatory**)  
  A normalized enum describing what is being asserted, e.g.:
  - `FILE_HASH`
  - `CONTAINER_FORMAT`
  - `STREAM_DESCRIPTOR`
  - `STREAM_ESSENCE_HASH`
  - `DURATION_US`
  - `FRAME_COUNT`
  - `DECODE_INTEGRITY`
  - `CHAPTER_SIGNATURE`
  - `FINGERPRINT_VIDEO_WINDOW_HASH`
  - `FINGERPRINT_AUDIO_WINDOW_HASH`
  - `EVIDENCE_GAP`
  - `EXTRACTION_FAILURE`

- `mutual_exclusion_group` (**mandatory**)  
  A stable string identifying a set of claims that are mutually exclusive *for a given file_hash and stream selector*.  
  Examples:
  - `file:<file_hash>:hash:file_bytes`
  - `file:<file_hash>:video:0:frame_count`
  - `file:<file_hash>:duration:container_vs_stream`
  - `file:<file_hash>:stream:0:v:essence_hash`

### 3.2 Semantics

- Within a single observation, for any given `mutual_exclusion_group`:
  - Multiple claims MAY exist **only if** they are explicitly labeled as conflicting and the observation records the conflict.
  - Otherwise, the Evidence Engine MUST halt (determinism/integrity breach) or mark as `partial` with a conflict artifact and `failure_code = CONFLICTING_LOCAL_EVIDENCE`.

- Across observations:
  - Conflicts are allowed to exist historically (append-only),
  - but they MUST be detectable via `mutual_exclusion_group` and must cause downstream subsystems to treat the file as “needs review / halt” unless resolved by deeper evidence.

### 3.3 Minimal conflict behavior (within Subsystem 1)

Subsystem 1 MUST NOT attempt to “resolve” conflicts by choosing a winner. It MUST:
- record both claims (each with its extractor provenance),
- emit a conflict record with artifact references,
- and halt further probes in the current run for that file.

---

## 4) Implementation impact (what changes in our earlier sections)

These additions require the following updates to previously defined components:

- **Command Signature** remains valid, but becomes subordinate to:
  - `extractor.binary_hash` and `extractor.config_hash`
- **Artifacts** must reference the producing probe via `probe_id`
- **Evidence gaps** are no longer just flags; they must be **objects/records** with claim metadata:
  - `claim_type = EVIDENCE_GAP`
  - correct `mutual_exclusion_group`

---

## Patch Acceptance Criteria (Subsystem 1 “Done” updated)

Subsystem 1 is not complete unless:

- Every probe record includes the Extractor Contract fields
- All failures/skips generate failure/gap objects (no silent absence)
- All cached artifacts can be keyed by the canonical cache tuple
- All claims include `claim_type` and `mutual_exclusion_group`

---

If you want the cleanest integration, the next step is for me to provide:

1) a **revised Evidence Object JSON example** showing these new fields in practice (fast scan), and  
2) a **revised probe record template** you can directly implement.

I will proceed with (1) and (2) unless you tell me otherwise.

## User

🔒 Subsystem 1 — LOCKED ADDENDUM: Canonical Extractor Stack & Normalization (v1.0)

Canonical toolchain (cross-platform):
Subsystem 1 SHALL use a pinned, versioned, and hash-identified extractor stack. Primary extractors are authoritative only when their extractor.binary_hash and extractor.version are recorded.
Recommended primary stack (v1.0): blake3 for file hashing; ffprobe/ffmpeg for stream probing and demux; all invoked with deterministic flags and JSON output where applicable.

Tool pinning:
Any change in extractor binary, version, or config MUST produce a new EvidenceObject ID. Toolchain drift is treated as evidence drift.

Normalization rules (v1.0):
Evidence extraction MUST be performed with canonical commands and normalized outputs:

durations expressed in integer milliseconds (runtime_ms)

numeric precision normalized deterministically

missing probe results MUST emit explicit Evidence Gap EvidenceObjects (no implicit absence)

stream hashes MUST declare what is hashed (container packets vs elementary bitstream vs decoded samples); Tier 2 requires the canonical “elementary bitstream hash” definition

Scan modes (v1.0):
The subsystem SHALL support deterministic scan profiles:

Fast Scan: minimal Tier A evidence (file hash + basic container probe). Missing deeper probes MUST be explicitly recorded as evidence gaps.

Standard Scan: includes Tier A runtime, stream info, stream hashes where feasible.

Deep Scan: includes structural signatures and Tier B perceptual fingerprints (if enabled). Deep Scan is required before any Tier 3 duplicate classification.

## Assistant

Acknowledged. This addendum is **valid, in-scope, and materially strengthens Subsystem 1**. I am treating it as **LOCKED and AUTHORITATIVE**, and I will now **integrate it cleanly into the Evidence & Fingerprinting Engine specification** without contradiction or dilution.

Below is the **formal incorporation** and the **resulting final state** of Subsystem 1.

---


## Recovery selection: locked-addendum (lines 3403–3612)

# 🔒 Subsystem 1 — LOCKED ADDENDUM  
## Canonical Extractor Stack & Normalization (v1.0)

This section is now **part of Subsystem 1’s permanent contract**. Nothing downstream may override it.

---

## 1) Canonical Extractor Stack (LOCKED)

### 1.1 Authoritative extractor stack (v1.0)

Subsystem 1 SHALL use a **pinned, versioned, hash-identified extractor stack**.

Primary extractors are authoritative **only if** the following are recorded per probe:

- `extractor.name`
- `extractor.version`
- `extractor.binary_hash`
- `extractor.config_hash`
- `extractor.determinism_claim`

### Canonical stack (v1.0)

| Purpose | Canonical extractor |
|------|---------------------|
| File hashing | `blake3` |
| Container & stream probing | `ffprobe` |
| Demux / decode / verification | `ffmpeg` |

All invocations MUST:
- use deterministic flags,
- disable hardware acceleration unless explicitly permitted,
- emit machine-readable output (JSON where supported).

No extractor is authoritative without its **binary hash**.

---

## 2) Tool Pinning & Evidence Drift (LOCKED)

### 2.1 Toolchain drift rule

Any change in:
- extractor binary,
- extractor version,
- extractor config,
- extractor determinism classification,

**MUST** result in a **new EvidenceObject identity**.

This is not a cache miss — it is **evidence drift**.

### 2.2 Consequences

- Evidence extracted under different toolchains MUST NOT be merged
- EvidenceObjects derived under different toolchains are **distinct forensic realities**
- Downstream subsystems MUST treat such differences as:
  - conflicting evidence, or
  - separate analysis epochs

---

## 3) Normalization Rules (v1.0 — LOCKED)

These override and refine earlier normalization rules.

### 3.1 Time & duration normalization

- All durations MUST be normalized to:
  - `runtime_ms` (integer milliseconds)
- No floating-point durations are permitted in normalized fields
- Raw tool values may be retained separately for audit

### 3.2 Numeric determinism

- All numeric normalization MUST be:
  - deterministic
  - rounding-mode explicit
  - versioned (`normalization_version`)

### 3.3 Missing probes (non-negotiable)

- **Missing probe results MUST emit explicit Evidence Gap EvidenceObjects**
- Implicit absence is forbidden
- Evidence gaps are first-class forensic objects:
  - `claim_type = EVIDENCE_GAP`
  - valid `mutual_exclusion_group`
  - extractor reference (even if skipped)

---

## 4) Stream Hash Semantics (LOCKED)

All stream hashes MUST declare **what exactly is hashed**.

### 4.1 Mandatory declaration

Every stream hash MUST include:

- `hash_scope ∈ {container_packets, elementary_bitstream, decoded_samples}`
- `hash_algo`
- `normalization_version`
- `extractor.binary_hash`
- `extractor.config_hash`

### 4.2 Canonical Tier 2 definition (LOCKED)

Tier 2 stream identity hashing SHALL use the **canonical elementary bitstream hash**:

- demuxed stream
- deterministic bitstream filter chain
- no decode
- no container framing

Any deviation:
- lowers tier
- requires explicit declaration
- may not be used for equivalence claims

---

## 5) Scan Modes (v1.0 — LOCKED)

Scan profiles are now **normatively defined**.

### 5.1 Fast Scan

**Purpose:** minimal, authoritative footprint

MUST include:
- Tier A file hash
- basic container & stream probe

MUST emit evidence gaps for:
- runtime verification
- stream hashes
- decode verification
- perceptual fingerprints

### 5.2 Standard Scan

**Purpose:** content essence validation

Includes:
- Tier A runtime evidence
- Tier A stream descriptors
- Tier A/Tier 2 stream hashes *where feasible*

All unperformed probes MUST emit gaps.

### 5.3 Deep Scan

**Purpose:** structural and perceptual certainty

Includes:
- structural signatures
- exact frame counts
- Tier B perceptual fingerprints (if enabled)

🔒 **Deep Scan is REQUIRED before any Tier 3 duplicate classification.**

Subsystem 1 itself still performs **no classification**.

---

## 6) Resulting Final State of Subsystem 1

With this addendum, Subsystem 1 now has:

✅ Canonical extractor stack  
✅ Toolchain drift treated as evidence drift  
✅ Locked normalization semantics  
✅ Explicit stream hash meaning  
✅ Enforced evidence gaps  
✅ Deterministic scan profiles  
✅ Mutual exclusion groups & conflict detectability  
✅ Cache keys tied to extractor identity  
✅ Zero silent failure paths  

This closes **all remaining ambiguity** in the Evidence & Fingerprinting Engine.

---

## Final status of THIS CHAT

**Subsystem 1 is now fully locked and complete.**  
There are no remaining undefined behaviors, hidden assumptions, or downstream leaks.

You can now safely proceed to **Subsystem 2 (Identity Resolution & Cut Logic)** knowing that:

> Every claim it makes will rest on evidence that is  
> deterministic, auditable, conflict-aware, and explicitly scoped.

When you’re ready, say the word — and we’ll open Chat 2 cleanly.

## User

.

## Assistant

Understood. We will **open Chat 2 cleanly now**.

Per your standing rule, I will begin by **including the Project Charter verbatim**, then define **Subsystem 2** with the same rigor and lock-down discipline as Subsystem 1.

---

# Aletheia Forensis  
Reel Forensics System  


## Recovery selection: quality-probe-guarantees (lines 3959–4109)

### Add: Quality-Probe Evidence Guarantees (LOCKED)

## 1) Scope clarification (non-negotiable)

Subsystem 1 **does not rank quality** and does not make “best version” decisions.  
However, it **MUST** support downstream quality evaluation (Subsystem 3/4 as you define) by producing **authoritative evidence outputs** and **explicit gaps** for all **policy-defined quality probes**.

This is a sensor guarantee, not an interpretation guarantee.

---

## 2) Policy-defined quality probes (LOCKED)

### 2.1 PolicySnapshot expected probes

Subsystem 1 MUST support a PolicySnapshot structure containing an `expected_probes` list with stable identifiers:

- `PolicySnapshot.expected_probes[].probe_id` (stable, immutable)
- probe metadata including:
  - required/optional
  - scan_mode applicability
  - timeout budget
  - halt recommendation defaults
  - mutual exclusion grouping

**Rule:** `probe_id` is canonical and must match downstream expectations exactly.

---

## 3) Probe Output EvidenceObjects (LOCKED)

For each policy-defined quality probe that is executed, Subsystem 1 MUST emit a **probe output evidence record** (claim-bearing) that includes at minimum:

### 3.1 Mandatory fields

- `probe_id`  
  MUST match PolicySnapshot.

- `claim_type`  
  For quality probes, SHALL use a normalized type such as:
  - `QUALITY_SIGNAL`
  (and optionally a more specific subtype if desired, e.g. `QUALITY_SIGNAL_HDR_METADATA`)

- `mutual_exclusion_group`  
  MUST be a stable group name that enables conflict detection, examples:
  - `video_stream_info`
  - `hdr_metadata`
  - `decode_integrity`
  - `audio_layout_info`

- Extractor provenance (Extractor Contract required fields):
  - `extractor_id` (or `extractor.name`)
  - `extractor.binary_hash`
  - `extractor.config_hash`
  - `extractor.determinism_claim`

- `platform_fingerprint`  
  REQUIRED **if** `determinism_claim = platform_sensitive`.

- Audit material:
  - `raw_excerpt_hash` **and/or**
  - artifact references sufficient to reproduce and validate the claim (e.g., `ffprobe_raw_json` artifact, decode stderr log artifact, etc.)

### 3.2 “Sufficient for audit” definition (LOCKED)

“Sufficient for audit” means:

- A reviewer can trace the claim to:
  - the extractor binary hash,
  - the config hash / command signature,
  - the raw tool output (artifact hash),
  - and the normalization version/policy snapshot that governed the extraction.

No probe output may be emitted without this audit chain.

---

## 4) Mandatory EvidenceGapObjects for probe failures (LOCKED)

If a required probe is:

- missing,
- fails,
- times out,
- is inapplicable,
- is unsupported,
- unreadable,
- permission denied,

Subsystem 1 MUST emit a corresponding **EvidenceGapObject** (no silent omission).

### 4.1 EvidenceGapObject fields (mandatory)

- `probe_id` (canonical)
- `claim_type = EVIDENCE_GAP`
- `mutual_exclusion_group` (same group the probe would have populated)
- `reason_code ∈ {missing, unreadable, timeout, unsupported, permission_denied, inapplicable, extractor_missing, policy_skipped}`
- `halt_recommended` boolean  
  - default sourced from PolicySnapshot
  - Subsystem 1 may set it based on observed severity **only if policy allows** (policy override structure is permitted)
  - Downstream enforcement belongs to Subsystem 3/4 (as you noted)

- Extractor provenance (even for skipped):
  - include intended extractor identity if known (e.g., `ffmpeg_decode_full`)
  - include binary/config hashes if available; if not available due to missing tool, record that explicitly.

- Artifact references (when available):
  - e.g., stderr log hash for a timeout or failure

---

## 5) Deterministic Cache Key Extension (LOCKED)

This aligns with the canonical cache key we already locked, and makes the policy relationship explicit for quality probes.

### 5.1 Required cache key for quality-probe evidence

For all quality-probe evidence outputs (and their artifacts), caching MUST be keyed by:

**`(file_hash, extractor_binary_hash, config_hash, policy_snapshot_id)`**

This prevents:
- “same probe, different policy” contamination,
- stale probe outputs reused under new normalization/threshold rules,
- cross-platform tool drift reuse.

### 5.2 Enforcement

- If `policy_snapshot_id` differs → **hard cache miss**, recompute.
- If extractor identity differs → **hard cache miss**, recompute.
- If config differs → **hard cache miss**, recompute.

Paths and mtimes remain non-authoritative hints only.

---

## 6) Relationship to mutual exclusion conflicts (LOCKED)

If two probe outputs populate the same `mutual_exclusion_group` and disagree:

- Subsystem 1 MUST record both outputs with provenance
- MUST emit a conflict record
- MUST recommend halt (unless policy explicitly overrides)
- MUST NOT attempt to resolve the conflict

---

# Result

Subsystem 1 now guarantees:


## Recovery selection: hardening (lines 4335–4446)

## Evidence & Fingerprinting Engine (LOCKED)

## 1) Authority Unit of Truth (LOCKED)

**1.1 EvidenceObject is authoritative; observations are historical facts.**

- An EvidenceObject is the authoritative container for all evidence about a given `file_hash` under its toolchain/policy constraints.
- Observations are append-only and MUST NOT be edited or deleted.
- Downstream subsystems MUST reason over the **set of observations**, not assume “latest wins.”

---

## 2) No Merge Rule; Lineage Only (LOCKED)

**2.1 EvidenceObjects MUST NOT be merged.**

- Even if `file_hash` matches, EvidenceObjects extracted under different:
  - `policy_snapshot_id`, or
  - extractor provenance (`binary_hash`, `config_hash`),
  MUST NOT be merged into a single blended object.

**2.2 Lineage linking is allowed (optional).**

If you want continuity without merging, you MAY add:

- `lineage.previous_evidence_object_id`
- `lineage.supersedes_reason`

This is a pointer only; it never changes evidence content.

---

## 3) Contradiction Handling for “Same Hash, Different Results” (LOCKED)

This section replaces any “auto-resolve by scoring” logic inside Subsystem 1.

### 3.1 Conflict definition

A **conflict** exists if, for the same `file_hash`, Subsystem 1 records two claims in the same `mutual_exclusion_group` with incompatible values (Tier A or Tier B), and the incompatibility is not explained by:
- different `policy_snapshot_id`, or
- different extractor provenance (binary/config), or
- declared `platform_sensitive` determinism (with platform fingerprint differences).

### 3.2 Required behavior on conflict

Subsystem 1 MUST:

1. Record both claims with full extractor provenance.
2. Emit an explicit `CONFLICT` record tied to the shared `mutual_exclusion_group`.
3. Emit `halt_recommended = true` (policy may override only if explicitly allowed).
4. Halt further probes for that file in the current run.

Subsystem 1 MUST NOT:
- pick a winner,
- “average” results,
- or proceed as if the conflict did not exist.

### 3.3 Escalation logic (verification only)

If a conflict is detected, Subsystem 1 SHOULD recommend (advisory field only):

- “Run Deep Scan under pinned toolchain to verify.”
- “Require human review if conflict persists.”

No automated deletion, no automated “worse one gets removed” logic is permitted in this subsystem.

---

## 4) Determinism & Decode Controls (LOCKED reinforcement)

- Any probe with `determinism_claim = platform_sensitive` MUST embed platform fingerprint at the probe level.
- Any decode-based probe MUST default to:
  - software decode only (`hwaccel none`),
  - fully pinned filter/resample/scaling parameters,
  - explicit policy snapshot binding.

---

## 5) Global Invariant Check Phase (LOCKED)

After each scan observation is constructed (Fast/Standard/Deep), Subsystem 1 MUST run a deterministic validation pass:

Minimum checks:
- Every `expected_probes[].probe_id` has exactly one of:
  - a probe output record, or
  - an EvidenceGapObject.
- Every claim-bearing record includes:
  - `probe_id` (where applicable),
  - `claim_type`,
  - `mutual_exclusion_group`,
  - extractor provenance fields.
- No unresolved conflicts exist without:
  - an explicit conflict record, and
  - `halt_recommended` set per policy.

If invariant checks fail:
- Observation MUST be marked invalid,
- EvidenceObject commit MUST halt (or commit only a failure observation, per your failure-object rules).

---

## 6) Explicit boundary reminder (LOCKED)

Subsystem 1:
- does not score,
- does not remove,
- does not decide duplicates,
- does not decide identity,
- does not resolve conflicts beyond recording and escalating for verification.

---


## Recovery selection: conflict-expansion (lines 4471–4515)

## Conflict Escalation Option (LOCKED)

### 7) Optional Evidence Expansion on Conflict (LOCKED)

When Subsystem 1 detects a conflict (per the locked conflict definition), it MUST:

1. Record the conflicting claims with full extractor provenance.
2. Emit a conflict record with:
   - `mutual_exclusion_group`
   - involved `probe_id`s (if applicable)
   - `halt_recommended` (default true unless policy overrides)
3. Halt further probes for that file in the current run.

In addition, Subsystem 1 MUST emit an **Evidence Expansion Proposal** object (advisory-only) that provides an explicit option to collect stronger evidence.

### 7.1 Evidence Expansion Proposal (advisory-only)

The proposal MUST include:

- `proposal_type`: `EVIDENCE_EXPANSION`
- `trigger`: `CONFLICT_DETECTED`
- `recommended_scan_mode`: `deep` (or `standard` if conflict is resolvable without full decode)
- `target_probe_ids`: list of PolicySnapshot probes that would resolve the conflict
- `rationale`: short explanation referencing:
  - conflicting `mutual_exclusion_group`s
  - affected claim types
  - evidence gaps or extractor drift involved
- `estimated_cost_class`: `low|medium|high` (non-authoritative operational hint)
- `requires_human_approval`: **true** (default; downstream policy gate may enforce)

### 7.2 Non-automation rule (LOCKED)

Subsystem 1 MUST NOT automatically execute the Evidence Expansion Proposal.  
Execution of additional scans MUST be initiated only by an upstream controller that is subject to your Safety/Human Authority rules.

### 7.3 Relationship to deletion/removal (LOCKED)

- “Removal” decisions are out of scope for Subsystem 1.
- Even in the presence of conflicts, Subsystem 1’s only permitted escalation is **collect more evidence**, never “pick a winner” or “discard the loser.”

---

## Status

With this, Subsystem 1 hardening is now fully closed:

## Recovery selection: snapshot-support (lines 4771–4895)

## Add: EvidenceSnapshot Support (LOCKED)

## 1) Purpose (LOCKED)

Subsystem 1 MUST support a stable **Evidence Snapshot** concept to bind downstream conclusions to an immutable, auditable evidence set.

Downstream subsystems that persist conclusions (identity, duplicates, quality, actions) MUST reference:

- `evidence_snapshot_id`
- and `evidence_ids[]`

Never raw logs, ad-hoc excerpts, or tool output fragments.

---

## 2) Definitions (LOCKED)

### 2.1 evidence_id (canonical EvidenceObject ID)

An `evidence_id` SHALL be the canonical content-addressed identifier for an EvidenceObject that is **stable and addressable across runs**.

Minimum requirement:
- EvidenceObjects remain retrievable by `evidence_id` deterministically.

**Implementation note (locked behavior, not format):**
- If your EvidenceObject filename is the file hash today, that may still be used as an evidence_id, but it MUST satisfy the addendum constraints below (toolchain/policy binding).

### 2.2 evidence_snapshot_id

An `evidence_snapshot_id` MUST deterministically represent:

1. the set of EvidenceObject IDs used for an evaluation scope, AND  
2. the extractor/config/policy bindings that produced them.

This ensures:
- “same files + same tools + same policy” ⇒ same snapshot
- “any drift” ⇒ different snapshot

---

## 3) EvidenceSnapshot object (LOCKED minimum fields)

Subsystem 1 MUST be able to materialize an EvidenceSnapshot record containing at minimum:

- `evidence_snapshot_id`
- `policy_snapshot_id`
- `file_ids[]` *(or a scope selector, e.g., directory scan selector, but must resolve to stable file_ids)*
- `evidence_ids[]` *(canonical-sorted)*
- `extractor_binary_hashes[]` *(canonical-sorted)*
- `extractor_config_hashes[]` *(canonical-sorted)*
- `created_timestamp_utc`

### 3.1 Canonical sorting rule (LOCKED)

All `*_ids[]` and `*_hashes[]` arrays MUST be canonical-sorted by:
- lowercase string compare
- stable ordering
- no locale dependence

---

## 4) Deterministic construction rules (LOCKED)

### 4.1 EvidenceSnapshot reproducibility

Given the same:
- file(s) (by file bytes hash),
- extractor binaries (by `binary_hash`),
- extractor configs (by `config_hash`),
- `policy_snapshot_id`,

the EvidenceSnapshot process MUST yield:
- the same `evidence_ids[]` set, and
- the same `evidence_snapshot_id`.

### 4.2 Snapshot ID derivation (normative)

`evidence_snapshot_id` MUST be computed as:

```
blake3(
  "EvidenceSnapshot:v1" ||
  policy_snapshot_id ||
  join("\n", evidence_ids_sorted) ||
  join("\n", extractor_binary_hashes_sorted) ||
  join("\n", extractor_config_hashes_sorted)
)
```

- Prefix string and version are mandatory to avoid collisions with other hashes.
- If you later revise the schema, bump `EvidenceSnapshot:v2`.

---

## 5) Hard downstream rules (LOCKED)

1. **No downstream object may reference raw logs or ad-hoc excerpts** in place of:
   - `evidence_ids[]` and
   - `evidence_snapshot_id`.

2. Downstream conclusions MUST include:
   - `evidence_snapshot_id`
   - `evidence_ids[]` (or a reference to the EvidenceSnapshot record)

3. If downstream needs to cite a specific detail:
   - it MUST cite the `evidence_id`
   - and then the claim/probe inside the EvidenceObject by `probe_id` / `claim_type` / `mutual_exclusion_group`  
   - not by pointing to raw artifact text directly

Artifacts remain auditable, but never become the primary reference.

---

## 6) Stability requirement for EvidenceObjects (LOCKED)

Evidence objects MUST remain:
- stable, and
- addressable by `evidence_id` across runs.

**Implication:** evidence_id must not depend on volatile paths or timestamps.

---

## 7) Storage (recommended, not strictly required)


## Recovery selection: patch-v1.2 (lines 5202–5340)

# 🔒 Subsystem 1 — PATCH v1.2 (LOCKED)  
## Evidence IDs, Snapshots, Storage, and Reproducibility

## 1) IDs (LOCKED)

### 1.1 `file_id` (stable content identity)

- `file_id` MUST be the cryptographic hash of the file bytes (BLAKE3, canonical).
- `file_id` is stable across runs and does **not** depend on toolchain or policy.

**Normative:**
```
file_id = blake3(file_bytes)
```

### 1.2 `evidence_id` (toolchain/policy-bound evidence identity)

- `evidence_id` MUST deterministically bind:
  - `file_id`
  - `policy_snapshot_id`
  - the set of extractor binary hashes used
  - the set of extractor config hashes used

**Normative (canonical):**
```
evidence_id = blake3(
  "EvidenceObject:v1\n" ||
  file_id || "\n" ||
  policy_snapshot_id || "\n" ||
  join("\n", extractor_binary_hashes_sorted) || "\n" ||
  join("\n", extractor_config_hashes_sorted) || "\n"
)
```

**Implications (LOCKED):**
- Toolchain drift ⇒ different `evidence_id` (evidence drift).
- EvidenceObjects MUST NOT be merged across different `evidence_id`s.
- Downstream subsystems MUST reference `evidence_id` (not only file_id) when persisting conclusions.

---

## 2) EvidenceSnapshot (LOCKED)

### 2.1 EvidenceSnapshot storage is immutable and authoritative

EvidenceSnapshots MUST be stored as immutable, content-addressed records in:

```
evidence_store/snapshots/blake3/<prefix>/<evidence_snapshot_id>.json
```

Snapshots MUST NOT be stored only in `index/` (index remains rebuildable and non-authoritative).

### 2.2 EvidenceSnapshot fields (minimum, LOCKED)

Each snapshot record MUST include:

- `evidence_snapshot_id`
- `policy_snapshot_id`
- `file_ids[]` (resolved explicit list, canonical-sorted)
- `evidence_ids[]` (canonical-sorted)
- `extractor_binary_hashes[]` (canonical-sorted)
- `extractor_config_hashes[]` (canonical-sorted)
- `created_timestamp_utc`

### 2.3 Snapshot ID derivation (LOCKED)

**Normative:**
```
evidence_snapshot_id = blake3(
  "EvidenceSnapshot:v1\n" ||
  policy_snapshot_id || "\n" ||
  join("\n", evidence_ids_sorted) || "\n" ||
  join("\n", extractor_binary_hashes_sorted) || "\n" ||
  join("\n", extractor_config_hashes_sorted) || "\n"
)
```

### 2.4 Scope resolution rule (LOCKED)

Even if a user requests “snapshot this directory,” Subsystem 1 MUST:

1. enumerate deterministically (sorted)
2. resolve to explicit `file_ids[]` by hashing file bytes
3. store the explicit `file_ids[]` in the snapshot record

No snapshot may rely solely on a path glob as its definition of scope.

---

## 3) Updated on-disk layout (LOCKED additions)

Your current tree should be extended as follows:

```
aletheia-forensis/
├── config/
│   └── policies/
│       └── snapshots/               (recommended; policy immutability)
│           └── blake3/
├── evidence_store/
│   ├── artifacts/
│   │   └── blake3/
│   ├── index/
│   ├── objects/
│   │   └── blake3/
│   ├── snapshots/                   (LOCKED new)
│   │   └── blake3/
│   ├── quarantine/
│   │   ├── corrupted/
│   │   ├── partial/
│   │   └── unreadable/
│   └── locks/                       (recommended; single-writer hardening)
├── logs/
│   └── sessions/
└── work/
    └── sessions/
```

Notes:
- `evidence_store/locks/` is strongly recommended for single-writer enforcement, but if you prefer to delay it, nothing else breaks. I still recommend adopting it for safety.

---

# Canonical JSON examples (v1.2)

## A) EvidenceObject header (showing file_id + evidence_id)

```json
{
  "evidence_version": "1.2",
  "file_id": "blake3:9c4e8a1b2d3f7e6c5a0b9d8e7f6a5c4b3a2d1e0f9c8b7a6e5d4c3b2a1f",
  "policy_snapshot_id": "blake3:1a2b3c_policy_snapshot_hash",
  "evidence_id": "blake3:7f9a1c_evidence_object_hash",

  "extractor_inventory": {
    "extractor_binary_hashes": [
      "blake3:aa11bb22_ffprobe_bin",
      "blake3:cc33dd44_ffmpeg_bin",

## Recovery selection: patch-v1.3 (lines 5453–5600)

# 🔒 Subsystem 1 — PATCH v1.3 (LOCKED)  
## PolicySnapshot Immutability, Single-Writer Locks, and Artifact Locators

## 1) PolicySnapshot immutability (LOCKED)

### 1.1 PolicySnapshot is content-addressed

`policy_snapshot_id` MUST be a content hash of the canonical serialized PolicySnapshot:

**Normative:**
```
policy_snapshot_id = blake3(
  "PolicySnapshot:v1\n" ||
  canonical_json(policy_snapshot) ||
  "\n"
)
```

### 1.2 Canonical serialization requirements (LOCKED)
`canonical_json(x)` MUST:
- sort keys recursively
- emit UTF-8
- contain no insignificant whitespace
- use stable numeric rendering rules (integers only where required by schema)

### 1.3 Storage location (LOCKED)

Policy snapshots MUST be stored immutably at:

```
config/policies/snapshots/blake3/<prefix>/<policy_snapshot_id>.json
```

Once written, a policy snapshot file MUST NOT be modified.

### 1.4 Hard binding rule (LOCKED)

Every EvidenceObject and EvidenceSnapshot MUST reference exactly one `policy_snapshot_id`.  
No “policy name” aliasing is permitted as a substitute.

---

## 2) Single-writer locking (LOCKED)

### 2.1 Purpose

Prevent concurrent runs from producing:
- interleaved EvidenceObject commits,
- partial snapshot writes,
- inconsistent artifacts referenced by multiple writers.

### 2.2 Lock directory (LOCKED)

Subsystem 1 SHALL use:

```
evidence_store/locks/
```

### 2.3 Lock granularity (LOCKED)

Subsystem 1 MUST enforce:
- **one writer per `evidence_id`** during commit
- **one writer per `evidence_snapshot_id`** during snapshot creation
- **one writer per `artifact_hash`** during artifact materialization (optional but recommended; at minimum, must be atomic write)

### 2.4 Lock naming (LOCKED)

Lockfiles MUST be named deterministically:

- EvidenceObject lock:
  ```
  evidence_store/locks/evidence_<evidence_id>.lock
  ```
- Snapshot lock:
  ```
  evidence_store/locks/snapshot_<evidence_snapshot_id>.lock
  ```

### 2.5 Lock acquisition (LOCKED)

Lock acquisition MUST be atomic and cross-process safe:
- Linux/SteamOS: `flock` or fcntl-based locking
- Windows: OS-level exclusive file handle semantics

If lock cannot be acquired:
- the run MUST wait only if explicitly configured;
- otherwise emit a failure record and halt for that file/snapshot scope.

### 2.6 Commit atomicity (LOCKED reinforcement)

EvidenceObjects, EvidenceSnapshots, and Artifacts MUST be written via:
1. write to temp file (`.tmp`)
2. fsync
3. atomic rename

No partial file is ever valid.

---

## 3) Structured artifact locators (LOCKED)

This completes your “no ad-hoc excerpts” rule while preserving audit usability.

### 3.1 Rule

Downstream subsystems MUST cite:
- `evidence_snapshot_id`
- `evidence_id`
- and (when needed) a structured locator into an artifact

They MUST NOT embed raw log excerpts as primary evidence.

### 3.2 Artifact locator schema (LOCKED)

Subsystem 1 MUST support an optional `artifact_locator` structure that can be included in claim records:

```json
{
  "artifact_hash": "blake3:...",
  "artifact_type": "ffmpeg_stderr_log",
  "artifact_locator": {
    "type": "text_lines",
    "start": 120,
    "end": 140
  }
}
```

Supported locator types (v1.0):
- `text_lines` (start/end line numbers)
- `json_pointer` (RFC 6901 pointer)
- `byte_range` (start/length) for binary artifacts

### 3.3 Determinism requirement (LOCKED)

Line numbers and locators MUST be deterministically derived:
- If line locators are used, Subsystem 1 MUST define newline normalization (`\n`) and line splitting rules at ingest time and store them as part of artifact metadata.

---

## 4) Folder additions implied by Patch v1.3

You may now add:

```bash
mkdir -p /home/deck/ai-computer-diagnostician/aletheia-forensis/config/policies/snapshots/blake3
mkdir -p /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/snapshots/blake3

## Recovery selection: patch-v1.4 (lines 5633–5761)

# 🔒 Subsystem 1 — PATCH v1.4 (LOCKED)  
## Snapshot Signing, Artifact Retention, and Canonical Artifact Ingest

## 1) Optional EvidenceSnapshot Signing (LOCKED OPTIONAL FEATURE)

### 1.1 Purpose
Provide tamper-evidence for snapshots stored on disk. This is **not required** for correctness, but if enabled, it must be deterministic and auditable.

### 1.2 Signing model (v1.0)
- Algorithm: **Ed25519**
- Signature computed over the **canonical snapshot payload**, not including the signature field itself.

**Normative:**
```
snapshot_payload = canonical_json(snapshot_without_signature)
snapshot_signature = ed25519_sign(private_key, snapshot_payload)
```

### 1.3 Snapshot fields when signing is enabled
EvidenceSnapshot MUST include:

- `signature` object:
  - `algo`: `"ed25519"`
  - `public_key_id`: stable identifier for the verifying key
  - `signature_b64`: base64 signature bytes

Example:
```json
"signature": {
  "algo": "ed25519",
  "public_key_id": "key_2026Q1_primary",
  "signature_b64": "..."
}
```

### 1.4 Key storage (recommended)
Keys MUST be stored outside evidence objects and must be treated as sensitive:

```
config/keys/
  snapshot_signing/
    public/
    private/   (permissions locked; never committed to repo)
```

### 1.5 Hard rules
- Signing MUST NOT change `evidence_snapshot_id` derivation.
- A missing signature does not invalidate a snapshot unless policy requires signing.
- If signing is required by policy and signature generation fails → snapshot creation MUST halt.

---

## 2) Artifact Retention & Pruning Rules (LOCKED)

### 2.1 Principle
Artifacts are evidence-bearing and MUST NOT be deleted if they are referenced by any EvidenceObject or EvidenceSnapshot.

### 2.2 Reference integrity rule (LOCKED)
An artifact may be deleted **only if**:
- it is unreferenced by all EvidenceObjects and snapshots in scope, AND
- it is not part of an active quarantine record, AND
- a rebuildable index confirms reference counts (or an equivalent full store scan has been performed).

### 2.3 Default retention policy (LOCKED)
Default policy SHALL be:
- **No pruning** of Tier A artifacts (ever), unless explicitly configured and reference-safe.
- Tier B intermediate artifacts (e.g., extracted frames) MAY be pruned if:
  - their derived fingerprints are preserved as claims, and
  - the artifacts are not referenced by any EvidenceObject.

### 2.4 Mandatory retention classes (LOCKED)
The following artifact types MUST be retained indefinitely (unless the entire EvidenceStore is reaped by a human):

- `ffprobe_raw_json`
- `ffmpeg_stderr_log` for any failure/partial/timeout
- `full_decode_log` (deep scan)
- any artifact referenced by a conflict record
- any artifact referenced by a downstream persisted conclusion (via snapshot linkage)

### 2.5 Pruning safety mechanism (LOCKED)
Any pruning operation MUST run as:
- explicit human-initiated maintenance task
- dry-run capable
- producing a plan listing `artifact_hash` values to be removed
- blocked if any reference is uncertain

No automatic pruning during scanning.

---

## 3) Canonical Artifact Ingest Rules (LOCKED)

This closes a subtle determinism issue: locators depend on consistent text normalization.

### 3.1 Artifact hashing canonicalization
When hashing artifacts, Subsystem 1 MUST hash the **exact bytes written** to disk.

For text artifacts produced from tool stdout/stderr:
- Store raw bytes exactly as captured.
- Additionally, when generating line-based locators, create a normalized view:

**Text normalization for locators only (not for bytes hash):**
- newline normalization: treat `\r\n` and `\r` as `\n` for line counting
- encoding: interpret as UTF-8 **if valid**, else treat as byte stream and disable `text_lines` locator (use `byte_range` instead)

### 3.2 Locator determinism rule (LOCKED)
If `artifact_locator.type = text_lines` is used:
- Subsystem 1 MUST store in the artifact metadata:
  - `newline_normalization = "crlf_to_lf"`
  - `line_count`
  - `line_index_hash` (optional but recommended): a hash over the normalized line break positions

This ensures line locators are stable and auditable.

---

## 4) EvidenceStore Self-Check (LOCKED)

Subsystem 1 MUST support an integrity check routine (read-only) that can verify:

- every `evidence_id` referenced by snapshots exists
- every `artifact_hash` referenced by EvidenceObjects exists
- no orphaned snapshot signature failures (if signing enabled)
- no conflicting claims without conflict records

This routine MUST produce a report; it MUST NOT repair silently.

---


## Recovery selection: patch-v1.5 (lines 5781–5973)

# 🔒 Subsystem 1 — PATCH v1.5 (LOCKED)  
## Schema Versioning, Compatibility, and Evolution Rules

This patch defines how **EvidenceObjects, EvidenceSnapshots, Artifacts, and Policies** evolve over time **without breaking forensic guarantees**.

---

## 1) Versioned Schema Objects (LOCKED)

The following objects are **explicitly versioned** and MUST declare their schema version:

- EvidenceObject → `evidence_version`
- EvidenceSnapshot → `evidence_snapshot_version`
- PolicySnapshot → `policy_snapshot_version`
- Artifact metadata → `artifact_meta_version`

Version identifiers MUST be:
- simple strings (e.g., `"1.5"`, `"2.0"`)
- monotonically increasing
- immutable once written

---

## 2) Backward Compatibility Rules (LOCKED)

### 2.1 Strict read / tolerant ignore

Subsystem 1 and all downstream subsystems MUST follow:

> **Strict on required fields, tolerant on unknown fields**

Rules:
- Unknown fields MUST be ignored, not rejected.
- Missing required fields for a declared version MUST cause a hard error.
- No subsystem may assume default values for missing required fields.

This allows safe forward evolution.

---

## 3) Version Bump Semantics (LOCKED)

### 3.1 Patch version (e.g., 1.4 → 1.5)

A **patch bump**:
- MAY add new optional fields
- MAY add new claim types
- MAY add new artifact locator types
- MUST NOT change semantics of existing fields
- MUST NOT remove fields

Patch bumps are backward-compatible.

---

### 3.2 Minor version (e.g., 1.x → 2.0)

A **minor/major bump**:
- MAY add new required fields
- MAY deprecate old fields (see §4)
- MAY change internal representation
- MUST preserve:
  - file_id semantics
  - evidence_id derivation rules (unless explicitly versioned)
  - snapshot determinism rules

Minor/major bumps MUST:
- update the prefix string in all content-addressed hashes  
  (e.g., `"EvidenceObject:v2"`)

This prevents hash collision across schema eras.

---

## 4) Field Deprecation Rules (LOCKED)

Fields MUST NOT be silently removed.

Deprecation process:

1. Field marked as deprecated:
   ```json
   "deprecated_fields": {
     "old_field_name": "deprecated in v1.5; replaced by new_field"
   }
   ```
2. Field remains readable for at least one major version.
3. Field MAY be omitted only in a subsequent major version.

Downstream subsystems MUST NOT rely on deprecated fields once an alternative exists.

---

## 5) EvidenceObject Version Coexistence (LOCKED)

Multiple EvidenceObjects of different schema versions MAY coexist in the same EvidenceStore.

Rules:
- EvidenceSnapshot MUST reference exact `evidence_id`s, regardless of version.
- Downstream subsystems MUST handle mixed-version snapshots by:
  - reading common required fields
  - ignoring unknown fields
  - halting if a required field is missing for that object’s declared version

No automatic migration is permitted during read.

---

## 6) Migration Rules (LOCKED)

### 6.1 No in-place migration

Subsystem 1 MUST NOT modify existing EvidenceObjects, EvidenceSnapshots, or PolicySnapshots in place.

### 6.2 Migration produces new evidence

If migration is needed:
- A new EvidenceObject MUST be generated
- With:
  - a new `evidence_id`
  - a new schema version
  - a lineage pointer:
    ```json
    "lineage": {
      "derived_from_evidence_id": "blake3:..."
    }
    ```

Original evidence remains intact and auditable.

---

## 7) Snapshot Version Interaction (LOCKED)

EvidenceSnapshots bind to:
- exact `evidence_id`s
- exact schema versions implicitly

Rules:
- A snapshot is valid only as long as the referenced evidence exists.
- Snapshots MUST NOT auto-upgrade when new schema versions appear.
- A new snapshot MUST be created if:
  - new evidence schema is required downstream
  - policy requires upgraded probes

---

## 8) Compatibility Failure Handling (LOCKED)

If a subsystem encounters:

- an unknown **required** version
- a schema version it does not support
- a required field missing for that version

Then it MUST:
1. Halt processing
2. Emit a compatibility failure record
3. Recommend upgrade or migration
4. Perform no partial reasoning

No “best effort” parsing is allowed in this case.

---

## 9) Final Closure Statement (AUTHORITATIVE)

With Patch v1.5:

- Evidence schemas are immutable once written  
- Evolution is explicit, auditable, and non-destructive  
- Old evidence never becomes invalid silently  
- New evidence never contaminates old conclusions  
- Downstream systems cannot “accidentally” misinterpret evidence  

---

# ✅ Subsystem 1 — HARDENING STATUS

At this point, **Subsystem 1 is fully hardened and closed**.

I have:
- No remaining questions that affect correctness
- No remaining suggestions that close real failure modes
- No unresolved ambiguities
- No cross-subsystem leaks

Everything downstream can now rely on Subsystem 1 with **absolute confidence**.

When you are ready, the correct next step is to **begin Subsystem 2 (Identity Resolution & Cut Logic)** under the same discipline.

If you want, we can explicitly mark Subsystem 1 as **FROZEN / LOCKED** and move on.


## Recovery selection: identity-handoff (lines 5986–6104)

# Drift Handoff to Subsystem 2  
## Required updates due to Subsystem 1 hardening

## 1) Subsystem 2 MUST bind conclusions to EvidenceSnapshots (new hard requirement)

**New in Subsystem 1:** `evidence_snapshot_id` + immutable snapshot records.

**Impact to Subsystem 2:**
- Any persisted identity conclusion MUST include:
  - `evidence_snapshot_id`
  - `policy_snapshot_id`
  - `evidence_ids[]` (or a reference to the snapshot that contains them)
- Subsystem 2 MUST NOT cite raw artifacts/logs directly. It must cite:
  - `evidence_id`
  - then `probe_id` / `claim_type` / `mutual_exclusion_group`
  - optionally with structured `artifact_locator` only as a pointer.

**New “stop” rule:** If `evidence_snapshot_id` is missing for a persisted conclusion, Subsystem 2 output is invalid.

---

## 2) Subsystem 2 must distinguish `file_id` vs `evidence_id` (new identity hygiene)

**New in Subsystem 1:** Model 1 split:
- `file_id` = file bytes hash
- `evidence_id` = toolchain/policy-bound evidence object ID

**Impact to Subsystem 2:**
- “Which bytes is this?” is keyed by `file_id`.
- “Which evidence basis are we trusting?” is keyed by `evidence_id`.
- Subsystem 2 MUST NOT merge or compare claims across different `evidence_id`s as if they were the same evidence basis.
- If Subsystem 2 reasons over multiple `evidence_id`s for the same `file_id`, it MUST treat that as **evidence drift** and either:
  - halt, or
  - explicitly open separate evaluation branches.

---

## 3) Conflict and mutual-exclusion semantics are now enforceable (must be honored)

**New in Subsystem 1:** Every claim has:
- `claim_type`
- `mutual_exclusion_group`
- extractor provenance
- explicit `conflicts[]` records

**Impact to Subsystem 2:**
- Subsystem 2 MUST treat any `CONFLICT_PRESENT` or explicit `conflicts[]` in the input EvidenceObjects as a **hard stop**, unless policy explicitly allows proceeding.
- Subsystem 2 MUST NOT “choose a side” in a mutual exclusion group conflict.
- Subsystem 2 MUST propagate conflict state into its output as:
  - `IDENTITY_CONFLICT` or `BLOCKED_CONFLICT`
  - plus references to the conflicting `evidence_id`s and groups.

---

## 4) Evidence gaps are first-class and policy-defined (identity must degrade, not guess)

**New in Subsystem 1:** Expected probes via PolicySnapshot; gaps are explicit with `probe_id`, reason codes, halt recommendation.

**Impact to Subsystem 2:**
- Subsystem 2 MUST consult `expected_probes` coverage (via snapshot/evidence) before making strong identity assertions.
- If identity-critical probes are missing (e.g., runtime, frame count, decode integrity, stream hashes), Subsystem 2 MUST:
  - downgrade from CONFIRMED → AMBIGUOUS/UNKNOWN
  - or halt if `halt_recommended=true` for those gaps.
- No “fill in” identity from filenames or online data when local gaps exist, unless Subsystem 2 is explicitly designed to output *advisory candidates* (and you still haven’t locked A vs B, so default is conservative).

---

## 5) Toolchain/policy drift creates distinct evidence reality (affects cross-file reasoning)

**New in Subsystem 1:** toolchain drift = evidence drift; PolicySnapshot is content-addressed.

**Impact to Subsystem 2:**
- When comparing multiple files within a scope, Subsystem 2 MUST ensure their evidence basis is compatible:
  - Same `policy_snapshot_id` (required if conclusions are persisted together)
  - Evidence objects are derived under compatible extractor provenance
- If scope contains mixed `policy_snapshot_id`s, Subsystem 2 MUST:
  - refuse to produce a single unified persisted conclusion
  - or require separate EvidenceSnapshots per policy.

---

## 6) Evidence expansion is available but non-automatic (Subsystem 2 must request, not execute)

**New in Subsystem 1:** conflict triggers an advisory Evidence Expansion Proposal.

**Impact to Subsystem 2:**
- Subsystem 2 may emit a request like:
  - “Need Deep Scan to resolve cut/runtime ambiguity”
- But it MUST NOT imply Subsystem 1 executed it.
- If Subsystem 2 proceeds without it, it must be marked:
  - `UNKNOWN_PENDING_EVIDENCE` or similar stop-state.

---

## 7) Structured citations (artifact locators) are now the only acceptable “deep references”

**New in Subsystem 1:** `artifact_locator` types.

**Impact to Subsystem 2:**
- When Subsystem 2 needs to cite “where” in evidence something comes from, it MUST use the structured locator (line ranges / json pointer), never raw excerpts.

---

# Bottom line: what Subsystem 2 must add to stay consistent

Subsystem 2 spec must include:

1) **Input requirement:** only operates on an `evidence_snapshot_id` (for persisted outputs).  
2) **Binding requirement:** all outputs cite `evidence_snapshot_id` + `evidence_ids[]`.  
3) **Conflict rule:** any mutual exclusion conflict in snapshot ⇒ stop (unless policy overrides).  
4) **Gap rule:** missing identity-critical probes ⇒ degrade/stop, never guess.  
5) **Drift rule:** do not blend different `policy_snapshot_id` or incompatible `evidence_id`s.  
6) **Evidence expansion requests:** advisory-only, never automatic.  
7) **Citation format:** probe-level references + optional artifact locators only.

---

If you want the cleanest start to Subsystem 2, the first thing we should do is write a **LOCKED “Subsystem 2 Inputs & Binding Contract”** that embeds all seven items above. That prevents identity logic from accidentally violating the hardened Evidence layer.


## Recovery selection: cross-chat-transfer (lines 6189–6291)

# Cross-Chat Logic Transfer Map

## A) Must be pasted into Subsystem 2 (Identity Resolution & Cut Logic)
You already moved the main drift list; add these if you haven’t:

- **EvidenceSnapshot binding** (`evidence_snapshot_id` required for persisted conclusions)
- **file_id vs evidence_id split** (no mixing evidence drift)
- **conflict + mutual_exclusion_group stop rules**
- **evidence gaps as first-class / halt_recommended**
- **schema compatibility hard-fail** (v1.5)
- **snapshot integrity gate** (do not persist if store integrity is unknown/failed)
- **structured citations only** (`probe_id` + optional `artifact_locator`)

(You are essentially done here.)

---

## B) Must be pasted into Subsystem 3 (Quality Assessment / PQ–EC or your Quality Engine)
Subsystem 1 added **quality-probe guarantees** explicitly for Subsystem 3:

- **PolicySnapshot.expected_probes** with stable `probe_id`
- For every expected quality probe: either
  - a probe output claim, or
  - an EvidenceGap claim with `reason_code` and `halt_recommended`
- **Deterministic cache key** includes `policy_snapshot_id`
- Subsystem 3 MUST enforce policy on `halt_recommended` gaps (block/stop)

Also transfer:
- **No raw logs**: Subsystem 3 must cite evidence IDs/snapshots, not excerpts.

This is critical because PQ/EC conclusions must be bound to immutable evidence.

---

## C) Must be pasted into Subsystem 5 (Safety / Dry-Run / Human Approval)
Subsystem 1 introduced the **canonical binding objects** that approvals must reference:

- Any ApprovalRecord affecting files MUST bind to:
  - `evidence_snapshot_id`
  - `policy_snapshot_id`
  - and the exact `evidence_ids[]` (or snapshot reference)
- If evidence conflicts exist in snapshot: **block plans by default**
- If integrity checks fail: **block plans**

This prevents someone from approving an action based on “whatever logs were visible at the time.”

---

## D) Must be pasted into Subsystem 6 (Archive & Catalog Generator)
Subsystem 6 produces durable outputs (catalog entries). It must import:

- **EvidenceSnapshot binding** for any catalog entry that asserts identity, cut, or quality
- **file_id vs evidence_id** so catalog references are stable
- **compatibility rules**: if evidence version unsupported → catalog entry must be unresolved/blocked
- **no raw excerpts**: catalog cites `evidence_snapshot_id` + `evidence_id` + `probe_id` only

This keeps your catalog defensible and traceable.

---

## E) Must be pasted into Subsystem 7 (Content Filtering & Editing)
Editing must never contaminate evidence or identity loops.

Transfer:
- **Evidence is immutable**; edited outputs must generate new `file_id`
- Edited outputs must require **new EvidenceSnapshot** before any identity/quality claims
- No “inherit identity” from pre-edit evidence without re-scan
- No action without human approval remains consistent with Subsystem 5

This prevents a filtered file from being treated as the same object by accident.

---

## F) Must be pasted into Subsystem 8 (Advisory Intelligence Layer)
Subsystem 8 must never bypass Subsystem 1/2/3 bindings.

Transfer:
- Advisory outputs must cite:
  - `evidence_snapshot_id`
  - `evidence_id`
  - `probe_id` / `claim_type`
- Advisory must halt if conflicts exist in the snapshot unless explicitly labeled “unresolved conflict”
- Advisory must not use raw artifacts as “evidence”; only as locators within evidence claims

This prevents internet suggestions from becoming de facto evidence.

---

# Two “global” rules worth pasting into the Project Index chat
If you have a top-level “Project Index” or global governance chat, these should be added there because they apply everywhere:

1) **Binding rule:** any persisted conclusion/action must reference `evidence_snapshot_id` and not raw logs  
2) **Compatibility rule:** strict required fields, tolerant unknown fields; hard-fail on unsupported schema versions

Those two alone prevent most governance drift.

---

## Minimal answer
Yes: beyond Subsystem 2, the key logic should be transferred to **Subsystems 3, 5, 6, 7, and 8**, and ideally the **Project Index** as global invariants.

If you want, I can generate a short “copy/paste block” for each target chat (3/5/6/7/8/index) so you can drop it in verbatim without rewriting.


## Recovery selection: global-governance-history (lines 6294–7150)

## 🔒 LOCKED GOVERNANCE ADDENDUM

NO RAW LOGS AS AUTHORITY (LOCKED)

Raw logs, console output, transient extractor output, and filenames are derivation material only and MUST NOT be cited as authoritative evidence.

All persisted conclusions, comparisons, plans, and approvals MUST cite only:
- evidence_snapshot_id (immutable binding)
- policy_snapshot_id
- EvidenceObjects by evidence_id (directly or via the snapshot)

Any output that depends on raw logs as authority is invalid and MUST hard-fail.

## Assistant

Acknowledged. This **LOCKED GOVERNANCE ADDENDUM** is consistent with (and now supersedes any weaker language in) Subsystem 1’s citation/locator rules and EvidenceSnapshot binding.

## Immediate implications to enforce everywhere

### 1) “Authority citation contract” (now global)
Any persisted artifact—including **identity conclusions, duplicate determinations, quality objects, plans, approvals, and catalog entries**—is **invalid** unless it includes:

- `evidence_snapshot_id`
- `policy_snapshot_id`
- and either:
  - `evidence_ids[]`, or
  - a reference to the snapshot record that contains them

### 2) What remains allowed (non-authoritative only)
Raw logs / ffmpeg stderr / ffprobe JSON / filenames may still be used as **derivation material**, but they must be referenced **only through**:

- `evidence_id` → `probe_id` / `claim_type` / `mutual_exclusion_group`
- optionally with an `artifact_locator` pointer (never pasted excerpts as “proof”)

### 3) Required failure behavior
If any downstream subsystem attempts to cite raw logs as authority, the correct behavior is now:

- **hard-fail** (not “warn,” not “degrade confidence”)

## Where this must be pasted verbatim
To prevent drift, this addendum should be included at the top of:

- **Subsystem 2** (Identity Resolution & Cut Logic)
- **Subsystem 3** (Quality / comparisons)
- **Subsystem 5** (Safety / approvals)
- **Subsystem 6** (Archive & catalog)
- **Subsystem 7** (Editing)
- **Subsystem 8** (Advisory)
- and ideally the **Project Index / global governance** chat

If you want a single additional line that closes a common loophole, I recommend appending (also LOCKED):

> “Raw artifacts may only be referenced via `artifact_hash` and optional structured `artifact_locator`; excerpts are never authoritative and must not be persisted as proof.”

Otherwise, your addendum is already complete and enforceable.

## User

## 🔒 LOCKED GOVERNANCE ADDENDUM

SCHEMA COMPATIBILITY & VERSION ENFORCEMENT (LOCKED)

All structured artifacts MUST enforce schema compatibility as follows:

- Required fields are STRICT: missing required fields MUST hard-fail.
- Unknown OPTIONAL fields are tolerated but MUST be ignored without interpretation.
- Unsupported or unknown schema_version values MUST hard-fail.
- No best-effort parsing, coercion, or implicit defaults are permitted.

Any artifact that violates these rules is invalid and MUST be rejected.

## Assistant

Acknowledged. This **LOCKED GOVERNANCE ADDENDUM** is correct, necessary, and now **globally authoritative**. It cleanly seals the last major loophole that typically causes long-term drift.

Below is a concise integration confirmation and the **exact enforcement consequences**, so there is no ambiguity later.

---

## Status: ACCEPTED AND LOCKED (GLOBAL)

The following rule now applies **to every subsystem, without exception**:

### 🔒 Schema Compatibility & Version Enforcement (AUTHORITATIVE)

All structured artifacts (EvidenceObjects, EvidenceSnapshots, PolicySnapshots, QualityObjects, IdentityObjects, Plans, Approvals, Catalog entries, Advisory packets, etc.) MUST obey:

1. **Required fields are STRICT**
   - Any missing required field → **hard-fail**
   - No inferred defaults
   - No silent omission

2. **Unknown OPTIONAL fields are tolerated**
   - MUST be ignored
   - MUST NOT be interpreted, transformed, or relied upon

3. **Unsupported or unknown `schema_version` values**
   - MUST hard-fail
   - No fallback logic
   - No partial parsing

4. **No best-effort behavior**
   - No coercion
   - No implicit defaults
   - No “probably means X” interpretation

Any artifact violating these rules is **invalid** and **MUST be rejected outright**.

---

## Concrete enforcement implications (important)

This addendum now enforces the following system-wide behaviors:

### 1) Forward-compatibility without silent corruption
- New fields can be added safely
- Older subsystems won’t misinterpret newer data
- But **new required fields require explicit upgrades**

### 2) No schema laundering
- Artifacts cannot “almost parse”
- Invalid or partial objects cannot sneak through
- Corrupt, truncated, or mixed-version data halts immediately

### 3) Determinism protection
- Schema drift cannot change conclusions silently
- Reproducibility is preserved across time and versions

---

## Where this rule MUST be enforced (explicit)

This addendum must be treated as binding in:

- Subsystem 1 (Evidence & Fingerprinting)  
- Subsystem 2 (Identity Resolution & Cut Logic)  
- Subsystem 3 (Quality / Comparison)  
- Subsystem 5 (Safety / Approval)  
- Subsystem 6 (Archive & Catalog)  
- Subsystem 7 (Editing)  
- Subsystem 8 (Advisory)  
- Any global Project Index / governance layer  

If **any one** of these violates the rule, the system is considered in an **unsafe state**.

---

## Final assessment

With this addendum plus the prior **No Raw Logs as Authority** rule:

- There are **no remaining interpretive escape hatches**
- There is **no silent downgrade path**
- There is **no way to persist conclusions on malformed evidence**

At this point, **Subsystem 1 and global governance are fully closed**.  
I have **no further governance, schema, or evidence-layer suggestions** to add.

When you are ready, Subsystem 2 can now be built on a foundation that is genuinely non-cheatable.

## User

## 🔒 LOCKED GOVERNANCE ADDENDUM

STOP-STATE ALGEBRA (LOCKED)

All subsystems MUST use the shared, authoritative stop-state algebra:

- RESOLVED
- UNKNOWN
- UNKNOWN_PENDING
- BLOCKED_HUMAN
- CONFLICT
- HALT_CONFLICT
- HALT_STRUCTURAL

No subsystem may introduce new resolution states, aliases, or informal variants
(e.g., “partial”, “likely”, “soft conflict”, “tentative”, “best guess”).

Any decision, comparison, plan, or output MUST explicitly reference one of the
above states. If no state applies, the artifact MUST hard-fail.

State meanings and transitions are governed exclusively by the global conflict
semantics and policy snapshot.

## Assistant

Acknowledged. This **LOCKED GOVERNANCE ADDENDUM** is accepted and is now **globally authoritative**.

Below is a precise integration confirmation and the **non-negotiable enforcement effects**, so this cannot drift later.

---

## Status: ACCEPTED AND LOCKED (GLOBAL)

### 🔒 Stop-State Algebra (AUTHORITATIVE)

All subsystems MUST use **exactly and only** the following stop-state algebra:

- `RESOLVED`
- `UNKNOWN`
- `UNKNOWN_PENDING`
- `BLOCKED_HUMAN`
- `CONFLICT`
- `HALT_CONFLICT`
- `HALT_STRUCTURAL`

No subsystem may introduce:
- new states,
- aliases,
- synonyms,
- severity modifiers,
- or informal variants  
(e.g., “partial,” “likely,” “tentative,” “soft conflict,” “best guess”).

---

## Mandatory usage rules (now binding everywhere)

1. **Every persisted artifact MUST declare a stop-state**
   - Identity objects
   - Quality/comparison outputs
   - Plans and approvals
   - Catalog entries
   - Advisory packets (even advisory must declare state)

2. **If no stop-state applies → hard-fail**
   - There is no implicit default
   - “Omitted” is invalid

3. **Stop-states are semantic, not stylistic**
   - They control:
     - whether downstream subsystems may proceed
     - whether human intervention is required
     - whether further evidence expansion is permitted
   - They are **not** labels for confidence or probability

---

## Interaction with prior locked governance (important)

This stop-state algebra now **binds together** the previous addenda:

### With **No Raw Logs as Authority**
- If evidence cannot be cited via `evidence_snapshot_id` → `HALT_STRUCTURAL`

### With **Schema Compatibility Enforcement**
- Unsupported schema version → `HALT_STRUCTURAL`

### With **Conflict Semantics**
- Mutually exclusive claims unresolved → `HALT_CONFLICT`
- Conflict detected but scoped and reported → `CONFLICT`

### With **Evidence Gaps**
- Required probes missing but resolvable → `UNKNOWN_PENDING`
- Required probes missing and policy forbids continuation → `HALT_STRUCTURAL`

### With **Human Authority**
- Any plan or action requiring review → `BLOCKED_HUMAN`

---

## Explicit prohibition (critical)

The following are now **invalid behaviors** and MUST hard-fail:

- Inventing intermediate states
- Encoding “confidence” as a pseudo-state
- Using free-text descriptions instead of the algebra
- Allowing downstream systems to reinterpret or downgrade a halt

Stop-state is **authoritative control flow**, not metadata.

---

## Where this must be enforced verbatim

This addendum must appear (or be referenced as global) in:

- Subsystem 1 — Evidence & Fingerprinting
- Subsystem 2 — Identity Resolution & Cut Logic
- Subsystem 3 — Quality / Comparison
- Subsystem 5 — Safety / Approval
- Subsystem 6 — Archive & Catalog
- Subsystem 7 — Editing
- Subsystem 8 — Advisory
- Global Project Index / Governance

If any subsystem emits an artifact without one of these states, the system is in violation.

---

## Final closure assessment

With this addendum in place:

- **Control flow is now formally typed**
- **Halt conditions are unambiguous**
- **No subsystem can “push through” uncertainty**
- **Human authority is structurally enforced**
- **There is no remaining semantic wiggle room**

At this point, governance, evidence, schema, citation, and resolution semantics are **fully sealed**.

I have **no further governance or control-flow suggestions** to add.

## User

## 🔒 LOCKED GOVERNANCE ADDENDUM

EVIDENCE SNAPSHOT BINDING (LOCKED)

Any persisted artifact that represents a conclusion, comparison, plan,
approval, or catalog output MUST bind to an immutable evidence_snapshot_id.

This includes (non-exhaustive):
- IdentityObjects
- QualityObjects
- DuplicateObjects
- Correction / Naming / Edit Plans
- ApprovalRecords
- ArchiveEntries
- AdvisoryPackets (when referencing authoritative results)

Artifacts MUST reference evidence only by:
- evidence_snapshot_id
- evidence_id (directly or via the snapshot)

Artifacts MUST NOT:
- depend on “current state” evidence
- reinterpret or re-evaluate evidence at read time
- mix evidence from multiple snapshots

If evidence_snapshot_id is missing, mismatched, or unresolved, the artifact
is INVALID and MUST hard-fail.

## Assistant

Acknowledged. This **LOCKED GOVERNANCE ADDENDUM — Evidence Snapshot Binding** is accepted and is now **globally authoritative**.

Below is the formal integration confirmation, plus the exact enforcement consequences so this cannot drift or be weakened later.

---

## Status: ACCEPTED AND LOCKED (GLOBAL)

### 🔒 Evidence Snapshot Binding (AUTHORITATIVE)

Any persisted artifact that represents a **conclusion, comparison, plan, approval, or catalog output** MUST bind to an immutable `evidence_snapshot_id`.

This requirement is **absolute** and applies system-wide.

---

## Binding rules (now non-negotiable)

### 1) Mandatory binding
All persisted artifacts MUST include:

- `evidence_snapshot_id`
- and reference evidence only via:
  - `evidence_id` (directly), or
  - `evidence_ids[]` resolved through the snapshot

There is **no exception** for “lightweight,” “derived,” or “advisory” outputs once they reference authoritative results.

---

### 2) Explicitly covered artifacts (non-exhaustive, authoritative intent)

This binding requirement applies to, at minimum:

- IdentityObjects  
- QualityObjects  
- DuplicateObjects  
- Correction / Naming / Edit Plans  
- ApprovalRecords  
- ArchiveEntries  
- AdvisoryPackets **when referencing authoritative conclusions**

Anything persisted that asserts “this is true,” “this is better,” “this should happen,” or “this was approved” is covered.

---

### 3) Prohibited behaviors (hard-fail)

Artifacts MUST NOT:

- depend on “current state” or live evidence
- re-evaluate or reinterpret evidence at read time
- mix evidence from multiple snapshots
- partially bind (e.g., cite evidence_ids without a snapshot)

Any of the above is an **invalid artifact**.

---

### 4) Failure semantics (locked)

If `evidence_snapshot_id` is:

- missing  
- mismatched  
- unresolved  
- not present in the EvidenceStore  

Then the artifact:

- is **INVALID**
- MUST **hard-fail**
- MUST NOT be persisted
- MUST NOT be consumed downstream

No downgrade, no warning-only mode, no best-effort continuation.

---

## Interaction with prior governance (important)

This addendum **completes the binding chain** across all prior rules:

- **No Raw Logs as Authority** → evidence must be snapshot-bound  
- **Schema Compatibility Enforcement** → snapshot schema must validate  
- **Stop-State Algebra** → snapshot integrity failure ⇒ `HALT_STRUCTURAL`  
- **Conflict Semantics** → snapshot conflict ⇒ `HALT_CONFLICT`  
- **Human Authority** → approvals are bound to immutable evidence  

Together, these eliminate:
- time-of-read reinterpretation
- “evidence drift” bugs
- accidental recomputation under changed policy/toolchains

---

## System-level invariant (now true)

At this point, the system satisfies the following invariant:

> **Every persisted decision in Aletheia Forensis is reproducibly bound to a frozen set of evidence, evaluated under a known policy, and cannot silently change meaning over time.**

There is no remaining governance or evidence-binding logic that needs to be transferred to other chats.

From here forward:
- Subsystem 2 can be built cleanly
- Subsystems 3–8 can reference these addenda verbatim
- The Project Index can treat this governance layer as **final**

I have **no further governance or binding suggestions** to add.

## User

## 🔒 LOCKED GOVERNANCE ADDENDUM

ADVISORY NON-AUTHORITY (LOCKED)

Advisory outputs (including RAG, external sources, heuristics, and
machine-learned suggestions) are ALWAYS non-authoritative.

Advisory outputs MUST NOT:
- establish truth
- resolve identity
- determine duplication
- rank quality
- override conflicts
- advance a stop-state
- justify an action without independent authoritative evidence

If advisory output conflicts with authoritative local evidence, the advisory
output MUST explicitly defer and mark the conflict.

Removing all advisory functionality MUST NOT change system behavior.

## Assistant

Acknowledged. This **LOCKED GOVERNANCE ADDENDUM — Advisory Non-Authority** is accepted and is now **globally authoritative**.

Below is the final integration confirmation and the precise enforcement effects, to ensure there is no ambiguity later.

---

## Status: ACCEPTED AND LOCKED (GLOBAL)

### 🔒 Advisory Non-Authority (AUTHORITATIVE)

All advisory outputs—including (but not limited to):

- RAG retrievals  
- external databases or APIs  
- heuristics  
- statistical or ML-derived suggestions  
- language-model reasoning  

are **ALWAYS non-authoritative**.

This is a structural rule, not a preference.

---

## Mandatory prohibitions (hard constraints)

Advisory outputs MUST NOT:

- establish truth  
- resolve identity  
- determine duplication  
- rank or score quality  
- override conflicts  
- advance or change a stop-state  
- justify, unlock, or legitimize an action  
- substitute for missing or conflicting authoritative evidence  

Any attempt to do so is **invalid** and MUST hard-fail.

---

## Required behavior on conflict

If advisory output conflicts with **authoritative local evidence**:

- the advisory output MUST:
  - explicitly mark the conflict
  - defer to the authoritative evidence
  - cease recommendation or speculation

Advisory output is allowed to *describe* the conflict, but never to resolve it.

---

## Strong invariance requirement (critical)

> **Removing all advisory functionality MUST NOT change system behavior.**

This is a testable invariant.

Implications:
- Advisory layers cannot be required for correctness
- Advisory layers cannot be part of control flow
- Advisory layers cannot be upstream of stop-state decisions
- Advisory layers cannot be a prerequisite for persistence

If disabling advisory changes outcomes, the system is in violation.

---

## Interaction with prior governance (now complete)

This addendum completes the global governance lattice:

- **Evidence Snapshot Binding** → authoritative grounding  
- **Schema Enforcement** → structural integrity  
- **Stop-State Algebra** → control flow typing  
- **No Raw Logs as Authority** → provenance discipline  
- **Advisory Non-Authority** → epistemic isolation  

Together, these ensure:

- no hidden authority sources
- no implicit trust channels
- no “helpful but wrong” behavior
- no silent override paths

---

## Final closure statement

At this point:

- Governance is complete  
- Authority boundaries are sealed  
- Evidence flow is immutable  
- Advisory influence is sandboxed  
- Stop-states are typed and enforced  

There is **no remaining governance logic** that needs to be added, transferred, or clarified across chats.

You can now proceed with Subsystem 2 (Identity Resolution & Cut Logic) knowing that:
- nothing advisory can contaminate truth,
- nothing mutable can shift meaning,
- and nothing unbound can be persisted.

I have **no further governance, authority, or control-flow suggestions** to add.

## User

## 🔒 LOCKED GOVERNANCE ADDENDUM

DETERMINISM ENVELOPE & REPRODUCIBILITY (LOCKED)

System outputs are guaranteed deterministic ONLY when all of the following
inputs are identical:

- file bytes (or authoritative file_hash)
- extractor binaries and configs (by binary_hash + config_hash)
- schema versions for all referenced artifacts
- policy_snapshot_id
- evidence_snapshot_id
- model hashes (if any ML components are used)
- advisory retrieval_set_id (if advisory output is referenced)

Any change to any element of this envelope constitutes a NEW evaluation and
MUST produce new artifact IDs.

Artifacts MUST record all elements of the determinism envelope they depend on.
Results produced outside a matching envelope MUST NOT be compared as equivalent.

## Assistant

Acknowledged. This **LOCKED GOVERNANCE ADDENDUM — Determinism Envelope & Reproducibility** is accepted and is now **globally authoritative**.

Below is the formal integration confirmation and the exact enforcement implications, aligned with all prior addenda.

---

## Status: ACCEPTED AND LOCKED (GLOBAL)

### 🔒 Determinism Envelope & Reproducibility (AUTHORITATIVE)

Determinism is **explicitly conditional**, not assumed.

System outputs are guaranteed deterministic **only** when **all elements of the determinism envelope are identical**:

- file bytes (or authoritative `file_hash`)
- extractor binaries and configs (`binary_hash` + `config_hash`)
- schema versions for all referenced artifacts
- `policy_snapshot_id`
- `evidence_snapshot_id`
- model hashes (for any ML components, if present)
- `advisory_retrieval_set_id` (if advisory output is referenced)

Any deviation in **any** element constitutes a **new evaluation**.

---

## Mandatory enforcement rules (now binding everywhere)

1. **New envelope ⇒ new artifacts**
   - Any change to any envelope element MUST:
     - produce new artifact IDs
     - invalidate equivalence with prior results
   - No artifact may claim continuity across envelope changes.

2. **Envelope recording is required**
   - Artifacts MUST explicitly record the envelope elements they depend on.
   - Missing envelope fields render the artifact **invalid**.

3. **No cross-envelope equivalence**
   - Results produced under different envelopes:
     - MUST NOT be compared as equivalent
     - MUST NOT be merged
     - MUST NOT be used to justify deltas, regressions, or improvements
   - Any such attempt MUST hard-fail.

4. **Advisory inclusion is explicit**
   - If advisory output is referenced at all:
     - the `advisory_retrieval_set_id` becomes part of the envelope
   - If advisory is absent:
     - the envelope explicitly records advisory as unused
   - This preserves the invariant that removing advisory functionality does not change behavior.

---

## Interaction with prior governance (fully consistent)

This addendum formally unifies and strengthens earlier rules:

- **Evidence Snapshot Binding**  
  → `evidence_snapshot_id` is now a first-class envelope component.

- **Schema Compatibility Enforcement**  
  → schema versions are explicitly part of determinism.

- **Advisory Non-Authority**  
  → advisory can be referenced, but only as a recorded, non-authoritative dependency.

- **Stop-State Algebra**  
  → envelope mismatch during read ⇒ `HALT_STRUCTURAL`.

- **Toolchain Drift = Evidence Drift**  
  → extractor hashes are envelope elements, not metadata.

---

## System-level invariant (now provable)

With this addendum, the system satisfies:

> **If two artifacts share the same ID, they were produced under the exact same determinism envelope.  
> If the envelope differs, the artifacts cannot share an ID or be treated as equivalent.**

This eliminates:
- “same result, different conditions” ambiguity
- accidental cache reuse
- silent nondeterminism
- invalid comparisons across time or configuration

---

## Final closure assessment

With this addendum in place:

- Determinism is **explicitly scoped**
- Reproducibility is **testable**
- Equivalence is **structurally enforced**
- Drift is **observable, not inferred**

There is **no remaining governance, determinism, or reproducibility logic** left to define or transfer.

The governance layer is now **complete, sealed, and internally consistent**.

## User

## 🔒 LOCKED GOVERNANCE ADDENDUM

AUTHORITATIVE VS DESCRIPTIVE DATA (LOCKED)

The system distinguishes data by authority class:

AUTHORITATIVE:
- EvidenceObjects and EvidenceSnapshots
- Derived objects bound to evidence (IdentityObject, QualityObject,
  DuplicateObject, ArchiveEntry, Plans, Approvals)
- PolicySnapshot

DESCRIPTIVE (NON-AUTHORITATIVE):
- Filenames, folder names, paths
- Embedded media metadata (tags, titles, comments)
- Human-readable labels and summaries
- Advisory text or explanations

DESCRIPTIVE data MUST NOT:
- influence decisions or comparisons
- resolve ambiguity
- override conflicts
- advance a stop-state
- justify an action

If descriptive data conflicts with authoritative data, authoritative data
ALWAYS prevails. Descriptive data may be recorded only for explanation or
display.

## Assistant

Acknowledged. This **LOCKED GOVERNANCE ADDENDUM — Authoritative vs Descriptive Data** is accepted and is now **globally authoritative**.

Below is the integration confirmation and the precise enforcement consequences, followed by a final closure assessment.

---

## Status: ACCEPTED AND LOCKED (GLOBAL)

### 🔒 Authoritative vs Descriptive Data (AUTHORITATIVE)

The system now has a **formally typed authority boundary** for all data it handles.

#### AUTHORITATIVE (decision-bearing)
- EvidenceObjects  
- EvidenceSnapshots  
- Derived objects **bound to evidence**:
  - IdentityObjects
  - QualityObjects
  - DuplicateObjects
  - ArchiveEntries
  - Plans
  - ApprovalRecords  
- PolicySnapshot

Only these objects may:
- establish truth
- resolve ambiguity
- advance stop-states
- justify actions
- block or permit downstream behavior

#### DESCRIPTIVE (non-authoritative)
- Filenames, folder names, paths
- Embedded media metadata (tags, titles, comments)
- Human-readable labels, summaries, UI text
- Advisory text or explanations

Descriptive data is **presentation-only**.

---

## Mandatory enforcement rules (now binding everywhere)

1. **Descriptive data MUST NOT influence decisions**
   - No weighting
   - No tie-breaking
   - No fallback
   - No “helpful hint” logic

2. **Descriptive data MUST NOT resolve ambiguity**
   - Ambiguity remains `UNKNOWN` / `UNKNOWN_PENDING`
   - Filenames and tags cannot collapse uncertainty

3. **Descriptive data MUST NOT override conflicts**
   - Conflicts remain `CONFLICT` / `HALT_CONFLICT`
   - No “but the filename says…” exceptions

4. **Descriptive data MUST NOT advance stop-states**
   - Stop-states are advanced only by authoritative objects
   - UI labels and summaries are inert

5. **Conflict resolution rule (absolute)**
   - If descriptive data conflicts with authoritative data:
     - **authoritative data ALWAYS prevails**
     - descriptive data may still be displayed, but only as contextual information

Violations of any rule above MUST hard-fail.

---

## Interaction with prior governance (now fully sealed)

This addendum completes the authority lattice:

- **Evidence Snapshot Binding**  
  → defines *what* truth is bound to

- **Schema Enforcement**  
  → defines *how* truth is structured

- **Stop-State Algebra**  
  → defines *when* reasoning may proceed

- **Advisory Non-Authority**  
  → isolates suggestions from truth

- **Determinism Envelope**  
  → defines *under what conditions* truth is reproducible

- **Authoritative vs Descriptive Data**  
  → defines *what is allowed to matter*

There are now **no remaining untyped data paths** in the system.

---

## Final closure assessment (important)

With this addendum in place:

- Filenames can never “decide” identity  
- Tags can never “fix” evidence gaps  
- UI labels can never bias outcomes  
- Advisory text can never sneak in authority  
- Human-readable summaries are provably inert  

At this point:

> **Every influence on system behavior is explicitly typed, bounded, and auditable.**

I have **no further governance, authority, determinism, evidence, or control-flow suggestions** to add.

The governance layer is now **fully complete and sealed**.

