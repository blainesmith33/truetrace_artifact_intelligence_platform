🎬 Project Charter
Movie Library Quality Control & Archive System

Purpose

This project defines and enforces truth, quality, and correctness for a personal movie library.

Its purpose is to:

determine what each video file actually contains,

detect and explain errors (mislabels, duplicates, inferior versions),

rank versions by objective playback quality, and

produce trusted, reviewable outputs, including a complete movie archive list (catalog) derived after truth and quality are established.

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

SUBSYSTEM: Duplicate & Mislabel Detection

SCOPE

This subsystem detects correctness errors:

duplicate content under different names

mislabeled files

redundant copies of the same movie identity

It is responsible for:

identifying same-content files

classifying duplicate confidence levels

detecting mislabels based on resolved identity

proposing non-destructive correction plans (dry-run)

This subsystem:

DOES NOT determine identity (it consumes identity outputs)

DOES NOT assess playback quality (it consumes quality outputs if needed)

DOES NOT execute file operations

It only answers:
“Which files are duplicates or mislabeled, and what is the evidence?”

DUPLICATE CLASSIFICATION TIERS (LOCAL EVIDENCE ONLY)

Tier 1 — Byte-Identical Duplicate

Full-file cryptographic hash matches

Tier 2 — Stream-Identical Duplicate

Video stream hash matches AND audio stream hash matches

Container differences allowed

Tier 3 — Content-Equivalent Duplicate (same cut)
Requires ALL of:

Same resolved identity (title/year/cut)

Runtime within tolerance

Strong agreement from multiple independent local signals
(e.g., structural signature + perceptual fingerprint)

Rules:

Tier 1 and Tier 2 are highest confidence

Tier 3 is allowed only when evidence is strong and consistent

If evidence is missing, ambiguous, or conflicting → classification becomes UNKNOWN (no dedupe claim)

MISLABEL DETECTION

A file is mislabeled when:

the filename/folder identity conflicts with resolved identity, OR

the same content exists under a different movie name, OR

local evidence contradicts the claimed title/year/cut

Mislabels are always errors and must be explained with evidence citations.

PROPOSED CORRECTION PLANS (DRY-RUN ONLY)

May propose:

rename plans to match naming convention

consolidation plans (group duplicates under one canonical identity name)

“keep best, mark others redundant” plans (only when quality subsystem provides ranking)

All proposals:

are non-destructive, dry-run only

cite evidence

require explicit human approval

are reversible

OUTPUTS

Duplicate report:

tier

involved files

evidence references

confidence / “unknown” state

Mislabel report:

current name vs resolved identity

evidence references

confidence / “unknown” state

Correction plan (dry-run):

proposed renames and/or moves and/or redundancy markings

explicit “requires approval” gates

NON-GOALS

forcing dedupe under uncertainty

collapsing different cuts into one identity

executing any change

DEFINITION OF DONE

This subsystem is complete when:

duplicate tiers have explicit evidence requirements

mislabel conditions are unambiguous

“unknown” and conflict states are first-class outputs

correction plans are deterministic, explainable, and dry-run only

END OF BOOTSTRAP