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

SUBSYSTEM: 9 — Operator / Library Doctor
CURRENT CHAT: 9d
ROLE: IMPLEMENTATION + HARDENING (NO CORE DESIGN CHANGES)

Subsystem 9:
- consumes the fully LOCKED forensic core
- produces non-authoritative diagnostics (DoctorReport artifacts)
- is IO-free at the doctor logic level
- is deterministic and snapshot-bound
- does NOT execute actions

────────────────────────────────────────
AUTHORITATIVE CURRENT STATE
────────────────────────────────────────

Core subsystems:
- Evidence, Identity, Quality, Dupe/Mislabel: COMPLETE & LOCKED
- Safety / Approval: COMPLETE & LOCKED
- Termination / Governance: COMPLETE & LOCKED
- Advisory: COMPLETE, inert, locked

Operator subsystem:
- operator/build.py, runner.py, validate.py: COMPLETE
- DoctorReportSchema_1.json: VALID and enforced
- Deterministic DoctorReport ID construction implemented
- Operator import-boundary enforced by tests
- DoctorReport persistence implemented under:
  evidence_store/operator_reports/

Dev harness:
- src/aletheia_forensis/dev_movies_test.py
- Walks real filesystem
- Hashes file bytes with streaming BLAKE3
- Persists PolicySnapshot
- Persists EvidenceSnapshot
- Persists immutable EvidenceObjects
- Runs IO-free doctor logic
- Persists DoctorReport
- Reloads DoctorReport and validates schema
- Verifies expected finding codes deterministically

This harness is a **mandatory regression gate**.

────────────────────────────────────────
CURRENT DATASET STATE (IMPORTANT)
────────────────────────────────────────

Current movies_test folder contains:
- 2 files = SAME MOVIE, DIFFERENT QUALITY
  * different file_hash
  * different sizes
  * different runtimes (seconds differ)
- 1 file = TV SHOW EPISODE that is MISNAMED as a movie
- NO byte-identical duplicates present

This dataset is intentional.

────────────────────────────────────────
CURRENT DOCTOR FINDINGS (IMPLEMENTED)
────────────────────────────────────────

Implemented findings:
- DUPLICATE_CONTENT
  * authoritative: identical file_hash
  * stop_state: BLOCKED_HUMAN

- POSSIBLE_SAME_RUNTIME
  * authoritative-derived: ffprobe runtime bucket
  * requires >1 distinct file_hash in same bucket
  * stop_state: UNKNOWN_PENDING
  * WARNING only, does NOT assert identity

- NO_ISSUES_DETECTED
  * baseline finding when no other findings exist
  * stop_state: RESOLVED

Harness derives EXPECTED finding codes from authoritative-derived facts
and asserts persisted DoctorReport matches exactly.

────────────────────────────────────────
WHAT IS NOT YET IMPLEMENTED (NEXT STEP)
────────────────────────────────────────

MISLABEL / EPISODIC CONTENT DETECTION:

Goal:
- Detect a TV episode that is misnamed / stored as a movie

Constraints:
- MUST NOT use filenames or paths as authority
- MUST be derived from bytes / ffprobe metadata only
- MUST emit a DoctorFinding (non-authoritative)
- MUST NOT assert identity
- MUST integrate into existing expected-code verification
- Likely stop_state: UNKNOWN or UNKNOWN_PENDING
- Severity: WARNING or ACTIONABLE (TBD)

No schema changes permitted unless strictly necessary.

────────────────────────────────────────
STRICT CONTINUATION RULES
────────────────────────────────────────

This is a CONTINUATION, not a new topic.

Rules:
- ONE hardening step at a time
- NO essays
- NO speculative redesign
- NO repeated questions
- Full-file replacements ONLY when requested
- Treat dev_movies_test.py as authoritative proof
- If unsure, STOP and ask
- Do NOT introduce descriptive data into authority paths

────────────────────────────────────────
END HAND-OFF
────────────────────────────────────────
