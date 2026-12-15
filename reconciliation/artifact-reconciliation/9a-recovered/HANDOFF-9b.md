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

Its purpose is to:
- determine what each video file actually contains
- detect and explain errors (mislabels, duplicates, inferior versions)
- rank versions by objective playback quality
- produce trusted, reviewable outputs, including a canonical movie archive

The system analyzes, explains, proposes, and EXECUTES — it never silently acts.

Accuracy, determinism, trust, and human accountability
take precedence over blind automation.

────────────────────────────────────────
PRIMARY OBJECTIVES (PRIORITY ORDER)
────────────────────────────────────────

1. Establish Truth
   - What movie does each file represent?
   - Is it mislabeled?
   - Is it duplicate content?

2. Enforce Correctness
   - No two files containing the same movie content may exist under different names
   - Mislabeling is always an error to be identified and corrected

3. Assess Quality
   - When multiple versions of the same movie exist, determine which is best by objective playback quality

4. Improve Infrastructure (AI-Driven, Governed)
   - Diagnose problems automatically
   - Propose concrete corrective actions
   - Execute approved changes safely and transparently
   - Preserve full provenance and auditability

────────────────────────────────────────
CORE GOVERNANCE (ALWAYS IN FORCE)
────────────────────────────────────────

- Authoritative vs Descriptive Data
  Descriptive data (filenames, paths, folder names, metadata)
  MUST NOT influence decisions.
  Authoritative evidence (bytes, hashes, snapshots) always prevails.

- Determinism Envelope
  Outputs are deterministic ONLY when all inputs are identical:
    file_hash (or authoritative file_bytes)
    extractor_binary_hash
    extractor_config_hash
    schema_version
    policy_snapshot_id
    evidence_snapshot_id
    model_hash (if used)
    advisory_retrieval_set_id (if referenced)
  Any change requires a new evaluation and new artifact IDs.

- Snapshot Binding
  Every artifact MUST reference immutable:
    evidence_snapshot_id
    policy_snapshot_id

- Schema Compatibility
  Every artifact MUST validate against its declared schema version.
  Unsupported or mismatched schemas MUST HARD FAIL.

- Stop-State Algebra (Authoritative Set)
  RESOLVED
  UNKNOWN
  UNKNOWN_PENDING
  BLOCKED_HUMAN
  CONFLICT
  HALT_CONFLICT
  HALT_STRUCTURAL

  No subsystem may invent new states or aliases.
  If no state applies, the system MUST HARD FAIL.

- Advisory Non-Authority
  Advisory output is NON-AUTHORITATIVE.
  Advisory data may explain or propose,
  but MUST NEVER influence authoritative decisions.

────────────────────────────────────────
MISSION STATEMENT (AUTHORITATIVE)
────────────────────────────────────────

To create AI-powered systems that operate, adapt, and improve
complex real-world infrastructure under strict human approval
and oversight.

────────────────────────────────────────
SUBSYSTEM CONTEXT
────────────────────────────────────────

SUBSYSTEM: 9b — AI Operator / Library Doctor (Implementation & Hardening)
CHAT ROLE: IMPLEMENTATION ONLY (NO CORE DESIGN CHANGES)

Subsystem 9 turns the completed forensic core into an ACTIVE OPERATOR.

The operator:
- reads authoritative artifacts
- diagnoses problems
- emits structured DoctorReports
- proposes CorrectionPlans
- routes plans through safety / approval
- executes approved actions
- always terminates through Subsystem 6

────────────────────────────────────────
AUTHORITATIVE CURRENT STATE (HAND-OFF)
────────────────────────────────────────

Core system status:
- Evidence, Identity, Quality, Dupe/Mislabel subsystems: COMPLETE & LOCKED
- Safety / Dry-run / Approval system: COMPLETE & LOCKED
- Termination & Governance layer (Subsystem 6): COMPLETE & LOCKED
- Advisory Intelligence Layer (Subsystem 8): COMPLETE, INERT, LOCKED
- All pytest tests across repository: PASSING (100%)

Operator groundwork completed:
- operator/ package exists with schemas, validation, determinism, and import-boundary tests
- OperatorScope schema + validation hardened
- No operator code may import filesystem / OS primitives directly (enforced by tests)

Live harness established:
- A real filesystem harness exists at:
  /run/media/deck/20 TB/movies_test

- dev_movies_test runner exists (under src/aletheia_forensis/)
  and is used to:
  - walk a real directory
  - hash file contents with BLAKE3 (authoritative)
  - persist PolicySnapshot
  - persist EvidenceSnapshot
  - persist immutable EvidenceObjects
  - print per-file path, size, and file_hash
  - warn on duplicate content (same file_hash at multiple paths)

Verified live result:
- Two differently named files were proven byte-identical
- Same BLAKE3 hash → same EvidenceObject ID
- Confirms governance rule: descriptive names do not affect truth

movies_test is now the canonical live regression harness for Subsystem 9.

────────────────────────────────────────
WHAT IS EXPLICITLY NOT DONE YET
────────────────────────────────────────

- No DoctorReport producer exists yet
- No baseline “Doctor” logic exists to read artifacts and emit findings
- No CorrectionPlan generation wired into operator
- No operator-to-safety execution loop exists
- No operator-driven Claim emission exists

These are the responsibilities of Subsystem 9b onward.

────────────────────────────────────────
STARTING POINT FOR SUBSYSTEM 9b
────────────────────────────────────────

FIRST OBJECTIVE:
Implement a baseline, deterministic Library Doctor that:

1) Reads authoritative artifacts (EvidenceObjects, snapshots)
2) Detects actionable conditions (starting with duplicates)
3) Emits a DoctorReport artifact:
   - schema-validated
   - snapshot-bound
   - deterministic
   - non-authoritative
4) Uses descriptive data ONLY for explanation, never for decisions
5) Produces NO side effects
6) Can be run repeatedly against movies_test as a live harness

Constraints:
- FULL-FILE REPLACEMENTS ONLY
- NO PATCH BLOCKS
- ONE HARDENING STEP AT A TIME
- STOP IMMEDIATELY on any governance violation
- movies_test is the required proving ground for every operator step

────────────────────────────────────────
END HAND-OFF
────────────────────────────────────────
