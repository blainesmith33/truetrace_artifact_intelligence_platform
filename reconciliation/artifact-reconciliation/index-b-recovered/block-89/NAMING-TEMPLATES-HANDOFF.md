PROJECT: Aletheia Forensis
CHAT: Archive Naming & Presentation — Templates / Profiles (IMPLEMENTATION / HARDENING)
ROLE: IMPLEMENTATION-ONLY (NO CHANGES TO LOCKED SUBSYSTEM CONTRACTS)

📌 PROJECT CHARTER (AUTHORITATIVE – DO NOT MODIFY) 🎬
Purpose

Aletheia Forensis defines and enforces truth, quality, and correctness for a personal movie library. Its purpose is to:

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

Quality is objective playback quality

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

Local, verifiable evidence (fingerprints, hashes, runtime, streams, observable playback)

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


────────────────────────────────────────
ARCHIVE NAMING & PRESENTATION — HARDENING SCOPE
────────────────────────────────────────

PURPOSE
- Implement user-configurable, deterministic naming templates/profiles used for:
  - proposed rename/move destinations (dry-run)
  - archive list presentation outputs
- Naming is DESCRIPTIVE ONLY and must never influence identity, quality, stop-states, or safety decisions.

NON-NEGOTIABLE GOVERNANCE (LOCKED)
- Naming is descriptive-only.
- Naming MUST NOT influence: identity resolution, PQ/EC, dupe/mislabel decisions, stop-states, termination outcomes, or safety approvals.
- Advisory/online metadata MUST NOT be used for naming fields in v1.
- Determinism envelope must include the naming profile/template identity:
  - any naming change forces new plan IDs and invalidates approvals.
- Schema version enforcement: unknown versions hard-fail.

IMPLEMENTATION TARGETS (EXPECTED MODULE HOMES)
- src/aletheia_forensis/archive/naming_templates/
- src/aletheia_forensis/archive/naming_schemas/
- src/aletheia_forensis/archive/naming.py (renderer entry)
(Use the existing tree as authoritative; do not invent new package roots.)

SCOPE (IN)
- NamingTemplateSchema:1 (JSON Schema)
- NamingProfileSchema:1 (selectable profile referencing template + policy knobs)
- Deterministic renderer: (profile/template + authoritative artifact bundle) -> string + diagnostics
- Deterministic filesystem sanitizer rules
- Test suite:
  - determinism invariants
  - optional block omission (no dangling separators)
  - schema hard-fails
  - sanitizer invariants

SCOPE (OUT)
- No subsystem redesign
- No online fields (rating/genre/studio) in v1 filenames
- No execution engine changes (Subsystem 5)
- No termination changes (Subsystem 6 Termination is LOCKED)

INITIAL FIELD VOCABULARY (AUTHORITATIVE ONLY)
Identity-derived:
- title
- year
- cut / edition

Quality-derived:
- pq_level
- ec_score

Evidence-derived:
- resolution
- video_codec
- bit_depth
- hdr_format
- audio_codec
- audio_channels

EXPLICITLY EXCLUDED (v1)
- imdb_rating, genre, studio, anything online
- descriptive metadata inputs (original filenames/folders)

RENDERING POLICY CHOICE (MUST LOCK)
- Missing field behavior in NON-optional context:
  (A) hard-fail, OR (B) deterministic placeholder
Default recommendation: hard-fail.

END START BLOCK
