PROJECT: Aletheia Forensis
CHAT: Subsystem 6a — Naming & Presentation Policy (IMPLEMENTATION / HARDENING)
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
SUBSYSTEM 6a — NAMING & PRESENTATION POLICY
IMPLEMENTATION / HARDENING CHAT
────────────────────────────────────────

PURPOSE
- Define deterministic, user-configurable filename/folder naming that is:
  - strictly DESCRIPTIVE (never authoritative)
  - derived ONLY from authoritative artifacts
  - applied only at “proposal/plan render” and “execution” time
- Provide a schema-validated template grammar + renderer that produces:
  - stable outputs (deterministic)
  - safe omission behavior (optional blocks)
  - filesystem-safe strings (sanitization rules are deterministic)

NON-NEGOTIABLE GOVERNANCE (LOCKED)
- Naming is DESCRIPTIVE ONLY.
  - Naming MUST NOT influence identity resolution, quality ranking, dupe/mislabel decisions, stop-states, or safety approval.
- Advisory and online data MUST NOT be used for naming fields unless explicitly classified as non-authoritative display-only overlay (out of scope for 6a v1).
- Determinism envelope must include the naming policy/template identity:
  - Any change to naming template/profile MUST invalidate approvals and produce new plan IDs.
- Strict schema compatibility enforcement:
  - Unknown schema versions hard-fail.
- Stop-state algebra remains authoritative; 6a cannot introduce new states.

SCOPE (IN)
- Add NamingTemplateSchema:1 (JSON Schema)
- Add NamingProfileSchema:1 (named profiles that reference templates)
- Add renderer (pure function) that accepts:
  - NamingTemplate/Profile
  - authoritative input bundle (IdentityObject, EvidenceObject, QualityObject, etc.)
  - returns a deterministic name string + diagnostics
- Add a filesystem-safe sanitizer (deterministic, documented)
- Add tests:
  - determinism for equivalent inputs
  - optional block omission (no dangling separators/brackets)
  - schema hard-fail tests
  - invalid field hard-fail tests
  - sanitizer invariants

SCOPE (OUT)
- No changes to subsystems 1–5 sealed logic or schemas
- No “online” metadata (rating/genre) in filenames in v1
- No media editing (Subsystem 7)
- No catalog output formats (Subsystem 6 mainline; handled separately)
- No UI (later integration)

INTEGRATION TARGETS (READ-ONLY)
- Subsystem 4 CorrectionPlan rendering/execution:
  - Use NamingProfile to propose rename/move destinations
  - Ensure plan core includes naming_profile_id / naming_template_id (determinism + approval invalidation)
- Subsystem 5 Safety:
  - approval scope-lock must include naming profile/template identifier so a template change forces re-approval

────────────────────────────────────────
LOCKED FIELD VOCABULARY (INITIAL, SAFE SET)
(Fields are references to authoritative artifacts only.)
────────────────────────────────────────

Identity-derived (authoritative, Subsystem 2)
- title
- year
- cut
- edition
- identity_id (optional exposure)

Quality-derived (authoritative, Subsystem 3)
- pq_level
- ec_score

Evidence-derived (authoritative, Subsystem 1)
- resolution
- video_codec
- video_bit_depth
- hdr_format
- audio_codec
- audio_channels
- runtime_minutes

System-derived (safe, descriptive)
- container
- file_ext

EXPLICITLY EXCLUDED (v1)
- imdb_rating
- genre
- studio
- filename/foldername-derived components
- online metadata of any kind

────────────────────────────────────────
TEMPLATE GRAMMAR DIRECTION (GUIDANCE)
────────────────────────────────────────

We will implement a minimal, schema-validatable grammar (NOT a scripting language):

- components[] supports:
  - { "literal": "..." }
  - { "field": "<enum>" }
  - { "optional": [ components... ] }  # omit whole block if any referenced field is missing/empty
  - { "join": { "sep": " ", "items": [components...] } }  # optional, deterministic join

Rendering rules:
- If a field is missing/empty:
  - in non-optional context: hard-fail OR render placeholder (must choose one policy and lock it)
  - in optional context: omit the whole optional block
- Sanitization:
  - deterministic replacements for forbidden filesystem characters
  - collapse repeated whitespace
  - trim ends
  - ensure non-empty output

DEFAULT PROFILES (TO IMPLEMENT)
- minimal
- quality_focused
- archival

END SUBSYSTEM 6a START BLOCK
