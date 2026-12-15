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
  Descriptive data (filenames, paths, metadata) MUST NOT drive decisions.
  Authoritative evidence always prevails.

- Determinism Envelope
  Outputs are deterministic ONLY when all inputs are identical:
  file_hash (or authoritative file_bytes),
  extractor_binary_hash,
  extractor_config_hash,
  schema_version,
  policy_snapshot_id,
  evidence_snapshot_id,
  model_hash (if used),
  advisory_retrieval_set_id (if referenced).
  Any change requires a new evaluation and new artifact IDs.

- Snapshot Binding
  Every artifact MUST reference immutable evidence_snapshot_id
  and policy_snapshot_id.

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
  AI advisory output is NON-AUTHORITATIVE.
  Advisory data may explain, hypothesize, and propose —
  but MUST NEVER influence authoritative decisions directly.

────────────────────────────────────────
MISSION STATEMENT (AUTHORITATIVE)
────────────────────────────────────────

To create AI-powered systems that operate, adapt, and improve
complex real-world infrastructure under strict human approval
and oversight.

────────────────────────────────────────
SUBSYSTEM CONTEXT
────────────────────────────────────────

SUBSYSTEM: 9 — AI Operator / Library Doctor
CHAT ROLE: IMPLEMENTATION / OPERATIONALIZATION

PURPOSE OF SUBSYSTEM 9:
- Turn the completed forensic core into an ACTIVE OPERATOR
- Allow AI (local) to:
  - scan authoritative artifacts
  - diagnose problems
  - generate concrete correction plans
  - submit those plans for approval
  - execute approved changes safely

This subsystem is where AI transitions from
“explaining” → “operating”.

────────────────────────────────────────
CURRENT STATE (AS OF HAND-OFF)
────────────────────────────────────────

- Core forensic system: COMPLETE and LOCKED
- Identity, quality, dupe/mislabel subsystems: COMPLETE
- Safety / approval / dry-run system: COMPLETE
- Termination & governance layer: COMPLETE
- Advisory Intelligence Layer (Subsystem 8):
  - Implemented
  - Hardened
  - Import-boundary enforced
  - Provably inert
  - LOCKED

All pytest tests across the repository are PASSING (100%).

────────────────────────────────────────
WHAT IS EXPLICITLY NOT DONE YET
────────────────────────────────────────

- No AI “doctor” exists yet that:
  - emits correction plans
  - drives execution end-to-end
- No local AI producer is wired to generate:
  - Correction Plans
  - Advisory Packets tied to those plans
- No unified operational loop exists that:
  - scans → diagnoses → proposes → approves → executes

These are INTENTIONALLY deferred to Subsystem 9.

────────────────────────────────────────
STARTING POINT FOR SUBSYSTEM 9a
────────────────────────────────────────

FIRST OBJECTIVE:
Build an AI-driven (or heuristic baseline) Library Doctor that:

1) Reads authoritative artifacts
2) Detects actionable issues
3) Emits a structured Correction Plan
4) Runs the plan through:
   - validation
   - dry-run
   - approval
5) Executes approved filesystem changes
6) Emits full provenance and audit artifacts

NO DESIGN CHANGES to Core v1.0 are permitted.
Only operational and implementation work is allowed.

WORKING CONVENTIONS:
- FULL-FILE REPLACEMENTS ONLY
- NO PATCH BLOCKS
- ONE HARDENING STEP AT A TIME
- STOP IMMEDIATELY if governance rules are violated
