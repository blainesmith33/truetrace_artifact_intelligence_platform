# Historical source — original-charter-and-safety-spec.md

## a4233f3a-d040-40f5-bb4c-79bc2dca2c6c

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

SUBSYSTEM: Safety, Dry-Run & Human Approval System
SCOPE

This subsystem enforces absolute safety, reversibility, and human authority across all of Aletheia Forensis.

It governs how conclusions are allowed to become actions.

It does not analyze media.
It does not decide correctness or quality.

It only answers:
“What actions are proposed, under what evidence, and has a human explicitly approved them?”

RESPONSIBILITIES

Enforce read-only default behavior

Require dry-run plans before any action

Gate all filesystem operations behind explicit approval

Prevent cascading or compound destructive actions

Ensure reversibility or abortability

Provide human-readable action explanations

Maintain deterministic audit records

ACTION LIFECYCLE (MANDATORY)

Analysis
Subsystems analyze; no state changes allowed.

Proposal
Structured plan describing:

what would change

why (evidence citations)

scope

reversibility

Dry-Run
Exact effects simulated; no mutation.

Human Approval
Explicit, specific, intentional consent required.

Execution (optional, future)
Still constrained by safety rules.

Failure at any step → action halts.

APPROVAL RULES (NON-NEGOTIABLE)

No approval → no action

Approval is plan-specific

Approval never carries forward

Evidence changes invalidate approval

Conflicting evidence blocks execution

REVERSIBILITY RULES

All actions must be reversible or safely abortable

Irreversible actions require:

explicit labeling

heightened confirmation

archival or rollback alternatives when possible

AUDITABILITY & DETERMINISM

Same inputs + same evidence → same plan

All approvals recorded with:

plan hash

evidence snapshot

timestamp

Silent changes are forbidden

FAIL-SAFE BEHAVIOR

The system halts if:

evidence is missing or conflicting

a plan cannot be fully explained

reversibility is not guaranteed

approval is ambiguous or absent

NON-GOALS

Autonomous execution

Implicit consent

Background changes

Batch approval without review

OUTPUTS

Proposed Action Plans (dry-run)

Human Approval Requests

Audit Records

DEFINITION OF DONE

This subsystem is complete when:

No action can bypass dry-run + approval

Destructive operations are impossible without consent

Reversibility is enforced by design

Audit records are deterministic and reviewable

END OF BOOTSTRAP