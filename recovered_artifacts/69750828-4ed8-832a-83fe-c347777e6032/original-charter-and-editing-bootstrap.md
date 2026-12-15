# Original project charter and editing engine bootstrap

Historical source recovery, 2026-12-15. Raw: `TrueTrace/11a. Content Filtering & Editing_69750828-4ed8-832a-83fe-c347777e6032.raw.json` (blob `931f25c545cf485997fd79c1d1846117a11bbf38`); Markdown blob `31e6f52b2b0706d198a33950dbc5e8fd892321da`. Historical evidence only, not new authorization or runtime certification.

## Source user message `6fd070c5-c997-404c-9753-8e775dd92208`

🎬 Project Charter
Movie Library Quality Control & Archive System

Purpose

This project defines and enforces truth, quality, and correctness for a personal movie library.

Its purpose is to:

determine what each video file actually contains,

detect and explain errors (mislabels, duplicates, inferior versions),

rank versions by objective playback quality, and

produce trusted, reviewable outputs, including a complete movie archive list.

The system is designed to analyze, explain, and propose — never to silently act.

Primary Objectives (priority order)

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

A complete movie archive list (catalog) derived after truth and quality are established.

Non-Goals

This project is not:

a downloader,

a scraper-first metadata system,

a Jellyfin replacement,

an auto-fixing black box,

or a system that guesses when evidence is insufficient.

Accuracy and trust take precedence over automation.

Core Principles (non-negotiable)
Determinism

Same inputs + same cached evidence → same outputs.

No hidden randomness or opaque decision paths.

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

Truth & Evidence Hierarchy

Evidence is ranked by authority:

Local, verifiable evidence (highest authority)

Media fingerprints and hashes

Runtime

Stream structure

Codec, resolution, layout

Observable playback properties

Derived local inference

Conclusions drawn from consistent local signals

Online evidence (advisory only)

Used to support identity or increase confidence

Never allowed to override verified local facts

Descriptive metadata

Cast, synopsis, ratings, posters, genres

Never used to decide identity, duplication, or quality

If authoritative evidence conflicts, action halts.

Movie Identity Rules

A movie identity is defined by:

Title

Release year

Cut / edition

Rules:

Different cuts or editions are distinct identities.

Encode differences, containers, bitrate, resolution, or release group names do not create new identities.

Duplicate content under different names is always an error.

Quality Philosophy (authoritative)
Quality definition

Quality is the faithfulness, integrity, and technical excellence of the audiovisual presentation.

Quality is strictly objective.

Priority order (locked)

Visual quality (dominant)

Resolution, encode quality, color depth, HDR

Absence of visual defects

Audio quality

Codec fidelity

Channel layout

Bitrate and integrity

These two factors outweigh everything else.

Ambiguity & Evidence Completeness

There is no final authoritative tie-breaker.

Ambiguity is a negative quality signal, not a neutral state.

Rules:

If visual and audio quality differ → the better playback wins.

If visual and audio quality are effectively equal:

The file with missing, incomplete, or ambiguous evidence loses.

Indistinguishability counts against a file.

Age does not excuse missing evidence.

A file that cannot be clearly understood or justified is inherently lower quality than one that can.

Monotonic Quality Invariant (safety rule)

Adding evidence may increase confidence, but must never downgrade a file’s assessed visual or audio quality.

Metadata enrichment can:

clarify decisions,

break ties,

reduce ambiguity,

but cannot override observable playback quality.

Internet Usage

Internet access is explicitly allowed but strictly bounded.

Allowed uses:

Identity confirmation via fingerprints

Disambiguation of similar titles or years

Descriptive catalog enrichment after identity is resolved

Forbidden uses:

Overriding verified local truth

Forcing decisions under uncertainty

Triggering destructive actions

All online data must be cached and auditable.

Outputs
A. Quality Control Outputs

File inventory

Mislabel report

Duplicate report

Quality comparisons

Proposed correction plan (dry-run)

B. Archive / Catalog Outputs

Movie archive list including:

title, year, cut

runtime

content ratings

user/critic ratings (if desired)

cast and crew

synopsis

genres

external IDs

Separate list of unresolved or ambiguous items

Catalog data is descriptive, not authoritative.

Definition of Success

The project is successful when:

It explains a chaotic library better than a human can manually.

Its conclusions are trusted enough to approve.

It produces a complete, accurate personal movie archive list.

Nothing irreversible happens without explicit consent.

Final Constraint

When unsure, the system must stop.
Silence or refusal is always preferable to being wrong.

FUTURE SUBSYSTEM: Content Filtering & Editing Engine (Phase 2)

PURPOSE

Enable “family-safe” viewing profiles by:

producing permanent edited versions (new output files), and/or

applying non-destructive playback edits (“edit on the fly”)

This subsystem is downstream of truth and quality. It must never alter identity resolution or quality assessment.

CORE MODES

Mode A — Non-destructive Playback Filtering

Skip time ranges

Mute time ranges

(Optional) Blur/mask time ranges

Implemented via a player integration (EDL / scripting / filter pipeline)

Mode B — Permanent Edited Outputs

Generate a new edited file (never overwrite original)

Produce a full dry-run plan first

Require explicit human approval

Preserve reversibility (original remains intact)

EDIT SOURCES (HOW TIMESTAMPS ARE PRODUCED)

Manual tagging (highest accuracy)

Semi-automatic tagging using subtitles + audio cues

Future ML tagging (vision/audio/ASR), always reviewable and evidence-cited

SAFETY RULES

No edits without a plan and dry-run

No destructive overwrite of originals

Any uncertain/ambiguous edit recommendation must be flagged for human review

The system must be able to explain: what changed, why, and where (timestamps)

OUTPUTS

Edit Timeline (authoritative for playback):

list of events: {start, end, action: skip/mute/blur, reason, confidence}

Playback profile presets (e.g., “Mom Mode”, “PG-13-ish”, “No Gore”)

Dry-run “edited output plan” (ffmpeg-style cut list, but not executed)

Optional “edited file” generation after approval

DEFINITION OF DONE

This future subsystem is complete when:

It can represent edits as deterministic timelines

It supports at least skip + mute reliably

It can generate a dry-run permanent edit plan

It cannot execute anything without explicit approval

It integrates cleanly without polluting truth/quality subsystems

END OF BOOTSTRAP

---

## Source assistant message `3a715455-ace5-4798-ad04-edd0f30f4ac6`

Understood. This is now your **authoritative Project Charter** for:

**Aletheia Forensis – Movie Library Quality Control & Archive System**  
(including the Phase-2 Content Filtering & Editing Engine)

I am treating this exactly as you intend:

- Locked
- Canonical
- Precedence over all future subsystem specs
- Never paraphrased
- Never reinterpreted
- Always the first block in any subsystem chat you create

It cleanly formalizes everything you’ve been implicitly designing:

- Truth before convenience  
- Evidence hierarchy  
- Monotonic quality  
- Determinism  
- Human authority  
- Silence over speculation  
- Dry-run before action  
- Reversibility  
- Objective PQ over metadata  
- Ambiguity as a penalty, not a shrug  

And the Phase-2 editing subsystem is correctly scoped as **downstream, non-authoritative, and non-destructive by default** — which preserves the forensic integrity of the core system.

From here, the correct next move (when you’re ready) is exactly what you were doing earlier:

Create subsystem chats one at a time, each starting with this charter verbatim, then the subsystem’s scope and rules, for example:

1. Evidence & Fingerprinting Engine  
2. Identity Resolution & Cut Logic  
3. Quality Assessment Engine (PQ / EC)  
4. Comparison & Ranking  
5. Correction Planning & Dry-Run Engine  
6. Catalog & Archive Generator  
7. Internet Evidence Cache  
8. Audit & Explainability Layer  
9. (Later) Content Filtering & Editing Engine

Whenever you say something like:

> “Ready for subsystem X”

I will:

1. Paste this charter first (unchanged)  
2. Then append the fully structured subsystem spec  
3. In a form you can copy/paste into a new project chat  
4. So you can rename it and move it into your project folder

No more drift, no more loss of context, no more silent rule changes.

This is now a properly chartered forensic system, not a media toy.

When you’re ready, just say:

**“Ready for Subsystem 1”**  
(or whichever number you want to start with)
