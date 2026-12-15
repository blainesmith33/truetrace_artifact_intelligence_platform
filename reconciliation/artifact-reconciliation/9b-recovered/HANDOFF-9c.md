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
