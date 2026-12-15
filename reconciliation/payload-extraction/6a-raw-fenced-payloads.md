# Raw JSON Fenced Payload Recovery — 6a

Source: `TrueTrace/6a. Archive & Catalog Generator_69750557-6988-8332-b355-e6eb770625bd.raw.json`; conversation ID: `69750557-6988-8332-b355-e6eb770625bd`.

Visible user/assistant/tool message text only. Internal thoughts/reasoning message types excluded. Original raw export unchanged. Credential-like pattern matches are redacted in this derivative; a match is a review lead, not proof of an actual secret.

- Fenced payloads: 2
- Redactions: 0
- Payloads remain historical candidates, not verified current implementation.

## Payload 1

- Message: `01685ec6-4ec0-4826-b5c5-bb2fbcacc9f4` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
PROJECT: Aletheia Forensis
SUBSYSTEM: Subsystem 6b — Archive & Catalog Generator
CHAT ROLE: IMPLEMENTATION

────────────────────────────────────────────────────────
AUTHORITATIVE PROJECT CHARTER (VERBATIM)
────────────────────────────────────────────────────────

🎬 Project Charter
Movie Library Quality Control & Archive System

1. Purpose

This project defines and enforces truth, quality, and correctness for a personal movie library.

Its purpose is to:

determine what each video file actually contains,

detect and explain errors (mislabels, duplicates, inferior versions),

rank versions by objective playback quality, and

produce trusted, reviewable outputs, including a complete movie archive list.

The system is designed to analyze, explain, and propose — never to silently act.

2. Primary Objectives (priority order)

Establish truth

What movie does each file represent?

Is it mislabeled?

Is it duplicate content?

Enforce correctness

No two files containing the same movie content should exist under different names.

Mislabeling is always an error to be identified and corrected.

Assess quality

When multiple versions of the same movie exist, determine which one is objectively better.

Inferiority must be explainable, not subjective.

Protect data

Read-only by default.

No destructive actions without explicit human approval.

All actions must be reversible.

Produce trusted outputs

Quality-control reports and proposed correction plans.

A complete movie archive list derived after truth and quality are established.

3. Non-Goals

This project is not:

a downloader,

a scraper-first metadata system,

a Jellyfin replacement,

an auto-fixing black box,

or a system that guesses when evidence is insufficient.

Accuracy and trust take precedence over automation.

4. Core Principles (non-negotiable)

Determinism
Same inputs + same cached evidence → same outputs.

Evidence over assumption
Every claim must cite evidence.
If evidence conflicts or is insufficient, the system must say “unknown.”

Safety by design
Plans before actions.
No silent execution.
No cascading destructive operations.

Human authority
The system proposes.
A human approves.
Nothing irreversible happens automatically.

5. Truth & Evidence Hierarchy

Evidence is ranked by authority:

Local, verifiable evidence (highest authority)

Media fingerprints and hashes

Runtime

Stream structure

Codec, resolution, layout

Observable playback properties

Derived local inference

Online evidence (advisory only)

Used to support identity or increase confidence

Never allowed to override verified local facts

Descriptive metadata

Cast, synopsis, ratings, posters, genres

Never used to decide identity, duplication, or quality

If authoritative evidence conflicts, action halts.

6. Movie Identity Rules

A movie identity is defined by:

Title

Release year

Cut / edition

Rules:

Different cuts or editions are distinct identities.

Encode differences, containers, bitrate, resolution, or release group names do not create new identities.

Duplicate content under different names is always an error.

7. Quality Philosophy (authoritative)

Quality is the faithfulness, integrity, and technical excellence of the audiovisual presentation.

Quality is strictly objective.

Priority order (locked):

Visual quality (dominant)

Audio quality

Evidence completeness

8. Ambiguity & Evidence Completeness

Ambiguity is a negative quality signal.

Any lack of evidence lowers score.

Rules:

If visual and audio quality differ → better playback wins.

If effectively equal → file with missing or ambiguous evidence loses.

Indistinguishability counts against a file.

Age does not excuse missing evidence.

9. Monotonic Quality Invariant

Adding evidence may increase confidence,
but must never downgrade assessed visual or audio quality.

Metadata may clarify or break ties,
but cannot override observable playback quality.

10. Internet Usage

Allowed:

Identity confirmation via fingerprints

Disambiguation of similar titles or years

Descriptive catalog enrichment after identity resolution

Forbidden:

Overriding verified local truth

Forcing decisions under uncertainty

Triggering destructive actions

All online data must be cached and auditable.

11. Outputs

Quality Control Outputs

File inventory

Mislabel report

Duplicate report

Quality comparisons

Proposed correction plan (dry-run)

Archive / Catalog Outputs

Canonical movie archive list

Separate unresolved / ambiguous list

Catalog data is descriptive, not authoritative.

12. Definition of Success

The project is successful when:

It explains a chaotic library better than a human can.

Its conclusions are trusted enough to approve.

It produces a complete, accurate archive.

Nothing irreversible happens without consent.

13. Final Constraint

When unsure, the system must stop.
Silence or refusal is always preferable to being wrong.

────────────────────────────────────────────────────────
SUBSYSTEM 6 — ARCHIVE & CATALOG GENERATOR (DESIGN LOCKED)
────────────────────────────────────────────────────────

STATUS:
- DESIGN COMPLETE
- CONCEPTUAL SCOPE LOCKED
- GOVERNANCE APPLIED

SOURCE OF TRUTH:
- Subsystem 6a (Design / Specification) — FROZEN

IMPLEMENTATION CONSTRAINTS (NON-NEGOTIABLE):

- This chat performs IMPLEMENTATION ONLY
- No design changes permitted
- No governance reinterpretation permitted
- No new states, artifacts, or authority classes permitted

GOVERNANCE IN FORCE (NON-EXHAUSTIVE):
- Stop-State Algebra (locked)
- Evidence Snapshot Binding (locked)
- Schema Compatibility & Version Enforcement (locked)
- Determinism Envelope & Reproducibility (locked)
- Advisory Non-Authority (locked)
- Authoritative vs Descriptive Data (locked)
- No Raw Logs as Authority (locked)

ESCALATION RULE (MANDATORY):
If implementation reveals:
- ambiguity
- contradiction
- missing rule
- unimplementable requirement

THEN:
- STOP implementation immediately
- Return to Subsystem 6a
- Apply an explicit design amendment
- Resume implementation only after amendment is locked

────────────────────────────────────────────────────────
IMPLEMENTATION GOALS FOR THIS CHAT
────────────────────────────────────────────────────────

- Implement ArchiveEntry v1.0
- Implement UnresolvedItemEntry v1.0
- Implement deterministic catalog generation
- Implement evidence-bound, schema-validated outputs
- Implement NamingProposal generation (dry-run only)
- Route all rename/move actions through Subsystem 5 Safety

No shortcuts.
No best-effort behavior.
No silent failure modes.

END OF BOOTSTRAP

```

## Payload 2

- Message: `05688294-e207-42e4-a64c-9cd7fafc00f1` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
PROJECT: Aletheia Forensis
CHAT: Subsystem 6b — Naming & Presentation Policy (IMPLEMENTATION)
ROLE: IMPLEMENTATION-ONLY

AUTHORITATIVE SOURCE:
- Subsystem 6a — Naming & Presentation Policy (DESIGN LOCKED / FROZEN)

IMPLEMENTATION CONSTRAINTS (NON-NEGOTIABLE):
- Implement exactly what Subsystem 6a specifies.
- No design changes. No governance reinterpretation. No new states.
- Any ambiguity/defect found during implementation:
  STOP → return to Subsystem 6a → explicit amendment → then resume.

────────────────────────────────────────────────────────
LOCKED NAMING & PRESENTATION POLICY (v1) — CARRY-OVER
────────────────────────────────────────────────────────

1) Missing Field Policy (LOCKED)
- Non-optional field missing → HARD-FAIL.
- Optional block:
  - If any referenced field inside the optional block is missing/empty → omit entire block.
- No placeholders are permitted anywhere in v1.

2) Field Emptiness Semantics (LOCKED)
A field is missing/empty if:
- null/undefined
- empty string
- zero-length after trimming
- value explicitly marked UNKNOWN / INDISTINGUISHABLE (or equivalent sentinel)
Missing/empty:
- hard-fails in non-optional context
- omits the whole optional block if inside optional

3) Canonical Field Formatting (LOCKED)
Identity
- title: preserve authoritative casing; Unicode normalized (see §6)
- year: 4-digit decimal, no padding
- cut/edition: preserve authoritative string verbatim (post-sanitization)
Quality
- pq_level: integer or fixed enum label (policy-defined); no decimals
- ec_score: excluded from filenames by default profiles (may exist but not rendered)
Evidence
- resolution: "<width>x<height>" (e.g., 3840x2160)
- video_codec / audio_codec: canonical short names only (policy map)
- audio_channels: "5.1", "7.1", etc.
- runtime_minutes: integer minutes

4) Separators & Punctuation Rules (LOCKED)
- Separators are template-owned only.
- Renderer MUST NOT introduce separators implicitly.
- If an optional block is omitted, everything inside it is omitted (no dangling separators).
- No trimming across block boundaries.

5) Join Semantics (LOCKED)
- join evaluates items left→right
- any item hard-fails → whole render fails
- if join is inside optional and any item missing → omit entire optional
- join never collapses empty items; emptiness is decided before join

6) Filesystem Sanitization (LOCKED)
Unicode:
- Normalize to NFC
Forbidden:
- / \ : * ? " < > | and ASCII control chars (0x00–0x1F, 0x7F)
Replacement:
- Replace forbidden chars with "_"
Whitespace:
- Collapse consecutive whitespace to single space; trim ends
Dots:
- Trim trailing dots
- Output "." or ".." → hard-fail
Non-empty:
- Final output must be ≥1 visible character or hard-fail

7) Length Policy (LOCKED)
- Max filename length: 240 bytes UTF-8
- If exceeded: hard-fail (no truncation in v1)

8) Casing Policy (LOCKED)
- No case transforms in v1.

9) Collision Policy (LOCKED)
- Renderer is pure and collision-unaware.
- No counters, hashes, or suffixes appended by renderer.

10) Diagnostics Output (LOCKED)
Renderer returns:
- rendered_name OR errors[] (structured, non-empty)
Diagnostics MUST include structured codes for:
- missing_field (field enum)
- invalid_value (field enum + reason)
- sanitization_applied (list of replacements)
- length_violation
No free-text diagnostics.

11) Template Identity & Determinism (LOCKED)
- Every render is bound to naming_template_id and naming_profile_id (if used).
- These identifiers are part of determinism envelope.
- Any change invalidates approvals and requires new plan IDs.

12) Default Profile Guarantees (LOCKED)
- Default profiles use only locked vocabulary.
- No profile may produce empty output via optional collapse.
- Profiles differ only in included fields/order, not semantics.

END OF CARRY-OVER

```