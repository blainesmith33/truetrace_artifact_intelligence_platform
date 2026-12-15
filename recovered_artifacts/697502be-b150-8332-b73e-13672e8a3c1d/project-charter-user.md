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

SUBSYSTEM: Quality Assessment Engine (PQ / EC)

SCOPE

This subsystem determines how good a file is, strictly in terms of
objective audiovisual playback quality and evidentiary completeness.

It is responsible for:

assessing Playback Quality (PQ)

assessing Evidence Completeness (EC)

comparing multiple files of the same identity

producing explainable quality rankings

This subsystem:

DOES NOT determine identity

DOES NOT decide duplicates

DOES NOT perform destructive actions

DOES NOT use metadata to override observable quality

It only answers:
“Given the same movie identity, which version is better, and why?”

CORE CONCEPTS

Playback Quality (PQ)

Measures objective audiovisual fidelity

Based solely on local, observable evidence

Visual quality dominates audio quality

PQ may be:

High / Medium / Low (or equivalent ordinal scale)

or UNKNOWN when evidence is insufficient

PQ is monotonic:

new evidence may refine or confirm

new evidence must never downgrade PQ

Evidence Completeness (EC)

Measures how complete and trustworthy the evidence is

Penalizes:

missing probes

unreadable streams

conflicting signals

unresolved ambiguity

Any lack of evidence lowers EC

EC may change as evidence is added or conflicts discovered

COMPARISON RULES (DETERMINISTIC)

When comparing two files of the same identity:

If PQ is decisively different:

Higher PQ wins

If PQ is equal or not decisively comparable:

Higher EC wins

If PQ and EC are both tied:

Result = INDISTINGUISHABLE

Human review required or deterministic non-quality policy applied

QUALITY SIGNALS (NON-EXHAUSTIVE)

Visual (dominant):

Resolution

Encode quality

Bit depth

HDR presence and correctness

Absence of visual defects or corruption

Audio (secondary):

Codec fidelity

Channel layout

Bitrate and integrity

Absence of dropouts or corruption

NON-GOALS

Guessing quality under uncertainty

Using metadata as a quality proxy

Forcing total ordering when evidence does not support it

Declaring winners without explanation

OUTPUTS

Quality Assessment Objects:

PQ value

EC value

evidence references

explanation of ranking decisions

Explicit “unknown” or “indistinguishable” flags

DEFINITION OF DONE

This subsystem is complete when:

PQ and EC are formally defined

All quality signals are enumerated

Comparison rules are deterministic and explainable

Ambiguity and unknown states are explicitly supported

No ranking occurs without evidence citation

END OF BOOTSTRAP