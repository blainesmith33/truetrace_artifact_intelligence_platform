# 2a — Historical governance, user evidence and alternate branches

Source: TrueTrace/2a. Identity Resolution & Cut Logic_697501c1-c6a8-832d-aede-e200e8431a13.raw.json. Original text bodies retained, no canonical promotion.

## Active user message d8937bff-b1e2-4969-8c3e-8bd6c2db72ba

````text
Aletheia Forensis
Reel Forensics System

PROJECT CHARTER (AUTHORITATIVE – DO NOT MODIFY)

🎬 Purpose
Aletheia Forensis defines and enforces truth, quality, and correctness for a personal movie library.

Its purpose is to:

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

Local, verifiable evidence

Derived local inference

Online evidence (advisory only)

Descriptive metadata (never authoritative)

Conflicting authoritative evidence halts action.

Identity Rules (locked)

A movie identity is defined by:

Title

Release year

Cut / edition

Rules:

Different cuts or editions are always distinct identities

Encode, container, bitrate, resolution, or release group do NOT define identity

Duplicate content under different names is always an error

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

SUBSYSTEM: Identity Resolution & Cut Logic

SCOPE

This subsystem determines what movie each file actually is.

It is responsible for:

resolving title, release year, and cut/edition

detecting mislabels

grouping files by identity

identifying ambiguity and conflicts

This subsystem:

DOES NOT assess quality

DOES NOT decide duplicates

DOES NOT perform destructive actions

DOES NOT override local evidence with metadata

It only answers:
“What identity does this file represent, and how confident are we?”

RESPONSIBILITIES

Interpret authoritative local evidence to infer identity

Use runtime, structure, and fingerprints to distinguish cuts

Detect conflicting identity signals

Explicitly represent uncertainty and ambiguity

Associate advisory online evidence without allowing override

Assign identity confidence levels

Halt when authoritative evidence conflicts

IDENTITY RESOLUTION RULES

Local evidence always dominates metadata

Online sources may:

confirm identity

disambiguate similar titles/years

Online sources may NEVER:

override local evidence

force a decision under uncertainty

If identity cannot be established with sufficient confidence:

Identity = UNKNOWN

File is flagged for review

No downstream action may proceed

OUTPUTS

Identity Objects:

title

year

cut / edition

confidence

evidence references

Mislabel reports (descriptive, non-destructive)

Explicit ambiguity listings

NON-GOALS

Ranking quality

Choosing canonical versions

Deciding duplicates

Renaming files automatically

DEFINITION OF DONE

This subsystem is complete when:

Identity inference rules are fully specified

Cut/edition differentiation is deterministic

Ambiguity states are explicitly modeled

Conflicting evidence halts resolution

Downstream subsystems can rely on identity objects as authoritative inputs

END OF BOOTSTRAP
````

## Active user message c8f0c8b8-8e88-42ee-b934-414aa2a95882

````text
Subsystem 2 Patch (Identity Resolution & Cut Logic)
Add: IdentityObject v1.0 Schema

Add a “LOCKED IdentityObject v1.0” section (structure + required fields).

Add: CutDescriptor v1.0

Add the “CutDescriptor Registry” rules:

cut is a formal object, not a string

restoration/mastering ≠ new identity unless structure changes

fan edits always separate identity

Add: Stop-State Compliance

Explicitly list that Identity states must map to stop-state algebra:

RESOLVED / UNKNOWN / UNKNOWN_PENDING / BLOCKED_HUMAN / CONFLICT

No other states allowed.

Add: Rejected Hypotheses Logging

Must include explicit rejected hypotheses list with reasons + evidence IDs.
````

## Active user message 59ec5bfc-2dfd-415e-be4b-4438e01a326c

````text
🔒 Subsystem 2 — LOCKED ADDENDUM: Inputs, Candidate Model, and Advisory Boundaries (v1.0)

Pure-function boundary:
Subsystem 2 SHALL operate only on EvidenceObjects v1.0 + PolicySnapshot v1.0, plus optional AdvisoryPackets (non-authoritative) and non-authoritative claimed identity observations (filename/folder). Subsystem 2 SHALL NOT probe files directly, access raw media, or consult online sources directly.

IdentityCandidate model (internal, deterministic):
Identity hypotheses SHALL be represented internally as canonical IdentityCandidates:
{title_normalized, release_year_or_unknown, cut_descriptor_id_or_unknown, supporting_evidence_ids[]}.
IdentityCandidates MUST be content-addressed by hash and MUST be reproducible given identical inputs.

Title/Year acquisition constraints:
Title and release year are not assumed to be derivable from local evidence alone. Subsystem 2 SHALL support:
(a) local prior-decision memory (derived local inference),
(b) advisory-assisted hypothesis generation (non-binding), and
(c) explicit human declaration (BLOCKED_HUMAN) when evidence cannot decide.
In all cases, local evidence remains the deciding constraint; advisory cannot force resolution.

Advisory usage rule:
AdvisoryPackets may propose candidate identities/cuts, but Subsystem 2 MUST NOT:

treat advisory claims as authoritative,

raise resolution to RESOLVED solely on advisory input, or

break ties between locally consistent hypotheses.

Claimed identity parsing (non-authoritative):
Filename/folder “claimed identity” SHALL be parsed deterministically into {title_guess, year_guess, cut_guess} and stored only as an observation used for mislabel comparison. It MUST NEVER be used as evidence for resolution.
````

## Active user message 9625909f-9cbf-4478-9d38-5701b9a93334

````text
Cross-Subsystem Impact Patch 2 — Subsystem 2 (Identity Resolution & Cut Logic)
Add: Identity Scope Contract for Quality (LOCKED)

Subsystem 2 MUST provide Subsystem 3 with a stable identity_id such that:

All files compared under an identity_id are intended to represent the same movie identity (title/year/cut).

identity_id is immutable once assigned for a given identity conclusion (new evidence may create a new identity node, but must not silently reuse IDs).

Add: Quality Isolation (LOCKED)

Subsystem 2 MUST NOT:

pass descriptive metadata as quality hints

pass filename heuristics or release-group tokens as quality proxies

label “preferred edition” or “best encode” for Subsystem 3

Subsystem 2 may pass only:

identity_id

identity confidence / ambiguity markers (as evidence objects), but not as quality inputs

Add: Ambiguity Propagation (LOCKED)

If identity is ambiguous:

Subsystem 2 MUST mark the identity_id state as ambiguous (or emit an EvidenceObject stating ambiguity)

Subsystem 3 comparisons MUST be blocked unless policy explicitly permits quality evaluation under ambiguous identity (default should be block).
````

## Active user message 8dca949e-fa4b-4560-b193-b854d657b2ce

````text
Cross-Subsystem Hardening — Subsystem 2

Identity Resolution & Cut Logic (LOCKED)

STEP 1 — Authority & Scope Lock (Subsystem 2)
1.1 Authority Declaration (LOCKED)

Subsystem 2 is authoritative only for:

determining movie identity:

title

release year

cut / edition

asserting identity equivalence or non-equivalence

declaring identity ambiguity

producing a stable identity_id

Subsystem 2 is explicitly non-authoritative for:

playback quality

version ranking

duplication actions

metadata enrichment decisions

destructive or corrective actions

Subsystem 2 answers only:

“What movie identity does this file represent, if determinable?”

STEP 2 — Identity Object Contract (LOCKED)
2.1 IdentityObject v1.0 (Required Output)

Subsystem 2 MUST emit an IdentityObject for every file evaluated.

Required fields:

identity_id
Stable, deterministic identifier.

identity_components

title

release_year

cut_or_edition (explicit; may be UNKNOWN)

identity_confidence
Enumerated:

CONFIRMED

AMBIGUOUS

UNKNOWN

identity_basis
Structured list of:

evidence IDs

fingerprints used

runtime comparisons

stream structure matches

evidence_ids[]
All EvidenceObjects used.

evidence_gap_ids[]
Any missing or failed probes.

policy_snapshot_id
Identity rules must be policy-driven just like quality.

extractor_versions
Same provenance requirements as Subsystem 3.

explanation
Evidence-cited, no free inference.

STEP 3 — Deterministic Identity ID Rules (LOCKED)
3.1 Identity ID Derivation (LOCKED)

identity_id MUST be deterministically derived from:

normalized title

release year

cut / edition label (or UNKNOWN)

identity policy snapshot ID

ordered set of authoritative identity fingerprints:

perceptual hashes

runtime alignment

stream topology signatures

Forbidden inputs:

filenames

folder names

release group names

online popularity or “most common” heuristics

3.2 Identity Stability Rule (LOCKED)

Once an identity_id is assigned:

it MUST NOT be silently reused for a different identity

new evidence that contradicts identity MUST:

produce a new IdentityObject

mark the prior identity as disputed

propagate ambiguity downstream

No identity rewrites. Only identity supersession with evidence.

STEP 4 — Ambiguity as a First-Class State (LOCKED)
4.1 Ambiguity Declaration Rules (LOCKED)

Subsystem 2 MUST explicitly declare AMBIGUOUS if:

multiple plausible titles match

multiple release years fit evidence

cut / edition cannot be conclusively determined

fingerprints conflict

runtime alignment is inconclusive

Hard rule:

Ambiguity is not failure. Silence is failure.

4.2 Ambiguity Propagation (LOCKED)

If identity_confidence != CONFIRMED:

Subsystem 3 MUST NOT compare quality unless policy explicitly permits

Subsystem 4 MUST NOT resolve duplicates

Subsystem 6 MUST list item as unresolved

Subsystem 5 MUST block destructive plans

Ambiguity halts automation by design.

STEP 5 — Identity vs Quality Isolation (LOCKED)

Subsystem 2 MUST NOT:

rank versions

label “best” or “preferred”

infer quality from edition labels

pass “remux / BluRay / UHD” as quality hints

Subsystem 2 MAY pass:

identity_id

identity_confidence

identity-level EvidenceObjects only

Any attempt to bias quality from identity is a hard error.

STEP 6 — Failure Modes & Evidence (LOCKED)

Subsystem 2 MUST emit Failure Evidence Objects for:

IDENTITY_FINGERPRINT_CONFLICT

RUNTIME_ALIGNMENT_INCONCLUSIVE

CUT_DETERMINATION_FAILED

SUBSYS2_NONDETERMINISTIC_INPUT

IDENTITY_POLICY_INCONSISTENT

Each failure object MUST include:

policy_snapshot_id

evidence IDs involved

extractor hashes

deterministic input closure hash

No identity failure may be logged without an evidence object.

STEP 7 — Cross-Subsystem Contracts (LOCKED)
7.1 Contract with Subsystem 1 (Evidence)

Identity probes MUST emit EvidenceGapObjects on failure

Identity fingerprints MUST declare mutual exclusion groups

Platform sensitivity MUST be declared

7.2 Contract with Subsystem 3 (Quality)

Subsystem 3 may only operate on identity_confidence == CONFIRMED unless overridden by policy

identity_id is immutable input

Identity ambiguity MUST block quality ranking by default

7.3 Contract with Subsystem 4 (Duplicate Detection)

Duplicate detection MUST NOT override identity ambiguity

Duplicate resolution may only occur within a single identity_id

Identity evidence always outranks duplication heuristics

7.4 Contract with Subsystem 6 (Catalog)

Catalog entries MUST reflect identity confidence

Ambiguous identities MUST be surfaced, not hidden

STEP 8 — Determinism & Replay (LOCKED)

Subsystem 2 MUST obey the same determinism guarantees as Subsystem 3:

same inputs → same identity

identity decisions replayable

no hidden state

no time-based influence
````

## Active user message bb180ee6-7535-40d1-b522-6b0f09200c96

````text
Patch Target: Subsystem 2 — Identity Resolution & Cut Logic
Add: Identity Scope Inputs (LOCKED)

Subsystem 2 MUST guarantee the availability of identity scope inputs needed by downstream subsystems (including Subsystem 4).

When Identity stop-state = RESOLVED, Subsystem 2 outputs MUST include:

identity_object_id (stable)

cut_descriptor_id (canonical identity-defining cut descriptor, stable)

Hard rule:

cut_descriptor_id MUST represent identity-defining cut/edition boundaries, not encode/container/remaster attributes.

Add: Downstream IdentityScopeKey Derivation Permission (LOCKED)

Downstream subsystems MAY derive:

identity_scope_key = HASH(identity_object_id || cut_descriptor_id)

Subsystem 2 does not need to compute it, but MUST guarantee the two inputs exist and are stable when RESOLVED.
````

## Active user message e046b06b-8d08-4607-9342-a6657635b914

````text
Required updates due to Subsystem 1 hardening
1) Subsystem 2 MUST bind conclusions to EvidenceSnapshots (new hard requirement)

New in Subsystem 1: evidence_snapshot_id + immutable snapshot records.

Impact to Subsystem 2:

Any persisted identity conclusion MUST include:

evidence_snapshot_id

policy_snapshot_id

evidence_ids[] (or a reference to the snapshot that contains them)

Subsystem 2 MUST NOT cite raw artifacts/logs directly. It must cite:

evidence_id

then probe_id / claim_type / mutual_exclusion_group

optionally with structured artifact_locator only as a pointer.

New “stop” rule: If evidence_snapshot_id is missing for a persisted conclusion, Subsystem 2 output is invalid.

2) Subsystem 2 must distinguish file_id vs evidence_id (new identity hygiene)

New in Subsystem 1: Model 1 split:

file_id = file bytes hash

evidence_id = toolchain/policy-bound evidence object ID

Impact to Subsystem 2:

“Which bytes is this?” is keyed by file_id.

“Which evidence basis are we trusting?” is keyed by evidence_id.

Subsystem 2 MUST NOT merge or compare claims across different evidence_ids as if they were the same evidence basis.

If Subsystem 2 reasons over multiple evidence_ids for the same file_id, it MUST treat that as evidence drift and either:

halt, or

explicitly open separate evaluation branches.

3) Conflict and mutual-exclusion semantics are now enforceable (must be honored)

New in Subsystem 1: Every claim has:

claim_type

mutual_exclusion_group

extractor provenance

explicit conflicts[] records

Impact to Subsystem 2:

Subsystem 2 MUST treat any CONFLICT_PRESENT or explicit conflicts[] in the input EvidenceObjects as a hard stop, unless policy explicitly allows proceeding.

Subsystem 2 MUST NOT “choose a side” in a mutual exclusion group conflict.

Subsystem 2 MUST propagate conflict state into its output as:

IDENTITY_CONFLICT or BLOCKED_CONFLICT

plus references to the conflicting evidence_ids and groups.

4) Evidence gaps are first-class and policy-defined (identity must degrade, not guess)

New in Subsystem 1: Expected probes via PolicySnapshot; gaps are explicit with probe_id, reason codes, halt recommendation.

Impact to Subsystem 2:

Subsystem 2 MUST consult expected_probes coverage (via snapshot/evidence) before making strong identity assertions.

If identity-critical probes are missing (e.g., runtime, frame count, decode integrity, stream hashes), Subsystem 2 MUST:

downgrade from CONFIRMED → AMBIGUOUS/UNKNOWN

or halt if halt_recommended=true for those gaps.

No “fill in” identity from filenames or online data when local gaps exist, unless Subsystem 2 is explicitly designed to output advisory candidates (and you still haven’t locked A vs B, so default is conservative).

5) Toolchain/policy drift creates distinct evidence reality (affects cross-file reasoning)

New in Subsystem 1: toolchain drift = evidence drift; PolicySnapshot is content-addressed.

Impact to Subsystem 2:

When comparing multiple files within a scope, Subsystem 2 MUST ensure their evidence basis is compatible:

Same policy_snapshot_id (required if conclusions are persisted together)

Evidence objects are derived under compatible extractor provenance

If scope contains mixed policy_snapshot_ids, Subsystem 2 MUST:

refuse to produce a single unified persisted conclusion

or require separate EvidenceSnapshots per policy.

6) Evidence expansion is available but non-automatic (Subsystem 2 must request, not execute)

New in Subsystem 1: conflict triggers an advisory Evidence Expansion Proposal.

Impact to Subsystem 2:

Subsystem 2 may emit a request like:

“Need Deep Scan to resolve cut/runtime ambiguity”

But it MUST NOT imply Subsystem 1 executed it.

If Subsystem 2 proceeds without it, it must be marked:

UNKNOWN_PENDING_EVIDENCE or similar stop-state.

7) Structured citations (artifact locators) are now the only acceptable “deep references”

New in Subsystem 1: artifact_locator types.

Impact to Subsystem 2:

When Subsystem 2 needs to cite “where” in evidence something comes from, it MUST use the structured locator (line ranges / json pointer), never raw excerpts.

Bottom line: what Subsystem 2 must add to stay consistent

Subsystem 2 spec must include:

Input requirement: only operates on an evidence_snapshot_id (for persisted outputs).

Binding requirement: all outputs cite evidence_snapshot_id + evidence_ids[].

Conflict rule: any mutual exclusion conflict in snapshot ⇒ stop (unless policy overrides).

Gap rule: missing identity-critical probes ⇒ degrade/stop, never guess.

Drift rule: do not blend different policy_snapshot_id or incompatible evidence_ids.

Evidence expansion requests: advisory-only, never automatic.

Citation format: probe-level references + optional artifact locators only.

8) Compatibility and schema handling rule

Subsystem 1 now has a locked versioning/compatibility policy (v1.5).

Subsystem 2 MUST:

accept unknown optional fields

hard-fail on missing required fields for a declared version

hard-fail on unsupported schema versions

never “best effort” parse incompatible evidence

This prevents identity logic from silently operating on malformed evidence.

9) Single-writer / immutability assumptions

Because EvidenceObjects and EvidenceSnapshots are now immutable and written atomically, Subsystem 2 should lock:

It operates on a stable snapshot (read-only)

It MUST NOT read partially written evidence

It MUST NOT attempt to “repair” evidence

If snapshot integrity check fails (missing evidence_id/artifacts), Subsystem 2 MUST halt

This makes Subsystem 2 safe under concurrent scans.

10) EvidenceStore integrity check dependency (read-only gate)

Subsystem 1 now defines an EvidenceStore self-check routine.

Subsystem 2 SHOULD require:

“snapshot integrity OK” before persisting any identity conclusion

if integrity unknown → outputs may be produced as non-persisted advisory only, or the system halts (your choice later)

This is a practical safety gate that prevents garbage-in persistence.

11) Artifact retention implication for identity proofs

Because artifacts that back conflicts/failures are “retain indefinitely,” Subsystem 2 can safely cite structured locators.

So Subsystem 2 should lock that:

citations using artifact_locator are valid and stable over time

it must not embed excerpts, only locators

(You already captured citation format generally; this makes the retention assumption explicit.)
````

## Active user message 792ba8dc-9b33-42ea-b66d-a334def62b2f

````text
Cross-Chat Logic Transfer Map
A) Must be pasted into Subsystem 2 (Identity Resolution & Cut Logic)

You already moved the main drift list; add these if you haven’t:

EvidenceSnapshot binding (evidence_snapshot_id required for persisted conclusions)

file_id vs evidence_id split (no mixing evidence drift)

conflict + mutual_exclusion_group stop rules

evidence gaps as first-class / halt_recommended

schema compatibility hard-fail (v1.5)

snapshot integrity gate (do not persist if store integrity is unknown/failed)

structured citations only (probe_id + optional artifact_locator)

(You are essentially done here.)

I don't know if this is already in here but here you go
````

## Active user message 871af742-f06a-492a-b875-d48132ae9966

````text
## 🔒 LOCKED GOVERNANCE ADDENDUM

NO RAW LOGS AS AUTHORITY (LOCKED)

Raw logs, console output, transient extractor output, and filenames are derivation material only and MUST NOT be cited as authoritative evidence.

All persisted conclusions, comparisons, plans, and approvals MUST cite only:
- evidence_snapshot_id (immutable binding)
- policy_snapshot_id
- EvidenceObjects by evidence_id (directly or via the snapshot)

Any output that depends on raw logs as authority is invalid and MUST hard-fail.
````

## Active user message 886c9fff-ff7c-456e-bd74-4666df2006e8

````text
## 🔒 LOCKED GOVERNANCE ADDENDUM

SCHEMA COMPATIBILITY & VERSION ENFORCEMENT (LOCKED)

All structured artifacts MUST enforce schema compatibility as follows:

- Required fields are STRICT: missing required fields MUST hard-fail.
- Unknown OPTIONAL fields are tolerated but MUST be ignored without interpretation.
- Unsupported or unknown schema_version values MUST hard-fail.
- No best-effort parsing, coercion, or implicit defaults are permitted.

Any artifact that violates these rules is invalid and MUST be rejected.
````

## Active user message 94b4542e-5d53-4bd8-ad69-2b645f9ec497

````text
## 🔒 LOCKED GOVERNANCE ADDENDUM

STOP-STATE ALGEBRA (LOCKED)

All subsystems MUST use the shared, authoritative stop-state algebra:

- RESOLVED
- UNKNOWN
- UNKNOWN_PENDING
- BLOCKED_HUMAN
- CONFLICT
- HALT_CONFLICT
- HALT_STRUCTURAL

No subsystem may introduce new resolution states, aliases, or informal variants
(e.g., “partial”, “likely”, “soft conflict”, “tentative”, “best guess”).

Any decision, comparison, plan, or output MUST explicitly reference one of the
above states. If no state applies, the artifact MUST hard-fail.

State meanings and transitions are governed exclusively by the global conflict
semantics and policy snapshot.
````

## Active user message 68596c8f-35de-4ff9-8599-edafa17fed3c

````text
## 🔒 LOCKED GOVERNANCE ADDENDUM

EVIDENCE SNAPSHOT BINDING (LOCKED)

Any persisted artifact that represents a conclusion, comparison, plan,
approval, or catalog output MUST bind to an immutable evidence_snapshot_id.

This includes (non-exhaustive):
- IdentityObjects
- QualityObjects
- DuplicateObjects
- Correction / Naming / Edit Plans
- ApprovalRecords
- ArchiveEntries
- AdvisoryPackets (when referencing authoritative results)

Artifacts MUST reference evidence only by:
- evidence_snapshot_id
- evidence_id (directly or via the snapshot)

Artifacts MUST NOT:
- depend on “current state” evidence
- reinterpret or re-evaluate evidence at read time
- mix evidence from multiple snapshots

If evidence_snapshot_id is missing, mismatched, or unresolved, the artifact
is INVALID and MUST hard-fail.
````

## Active user message d219e65b-a2af-4644-bd77-c4b856ed9e23

````text
## 🔒 LOCKED GOVERNANCE ADDENDUM

ADVISORY NON-AUTHORITY (LOCKED)

Advisory outputs (including RAG, external sources, heuristics, and
machine-learned suggestions) are ALWAYS non-authoritative.

Advisory outputs MUST NOT:
- establish truth
- resolve identity
- determine duplication
- rank quality
- override conflicts
- advance a stop-state
- justify an action without independent authoritative evidence

If advisory output conflicts with authoritative local evidence, the advisory
output MUST explicitly defer and mark the conflict.

Removing all advisory functionality MUST NOT change system behavior.
````

## Active user message acd8163e-62c3-4fb3-8850-34a2844a8660

````text
## 🔒 LOCKED GOVERNANCE ADDENDUM

DETERMINISM ENVELOPE & REPRODUCIBILITY (LOCKED)

System outputs are guaranteed deterministic ONLY when all of the following
inputs are identical:

- file bytes (or authoritative file_hash)
- extractor binaries and configs (by binary_hash + config_hash)
- schema versions for all referenced artifacts
- policy_snapshot_id
- evidence_snapshot_id
- model hashes (if any ML components are used)
- advisory retrieval_set_id (if advisory output is referenced)

Any change to any element of this envelope constitutes a NEW evaluation and
MUST produce new artifact IDs.

Artifacts MUST record all elements of the determinism envelope they depend on.
Results produced outside a matching envelope MUST NOT be compared as equivalent.
````

## Active user message 64ea689f-1e3b-420e-9882-f9493f2d352e

````text
## 🔒 LOCKED GOVERNANCE ADDENDUM

AUTHORITATIVE VS DESCRIPTIVE DATA (LOCKED)

The system distinguishes data by authority class:

AUTHORITATIVE:
- EvidenceObjects and EvidenceSnapshots
- Derived objects bound to evidence (IdentityObject, QualityObject,
  DuplicateObject, ArchiveEntry, Plans, Approvals)
- PolicySnapshot

DESCRIPTIVE (NON-AUTHORITATIVE):
- Filenames, folder names, paths
- Embedded media metadata (tags, titles, comments)
- Human-readable labels and summaries
- Advisory text or explanations

DESCRIPTIVE data MUST NOT:
- influence decisions or comparisons
- resolve ambiguity
- override conflicts
- advance a stop-state
- justify an action

If descriptive data conflicts with authoritative data, authoritative data
ALWAYS prevails. Descriptive data may be recorded only for explanation or
display.
````

## Active user message 106b28ad-835f-4a04-b531-7d9a10149068

````text
with all the new information, chat 1 is complete. please go over this chat and make sure there are no more questions or suggestions. STOP, no, this is chat 2 I want you to go through chat 2 and look for any suggestions or questions you may have.... we don't want any cross chat contamination.
````

## Active user message 6003591e-a501-4855-a6ff-7a5411cadf8e

````text
Transfer Evidence Snapshot Binding to Identity Resolution & Cut Logic

Objective:
Ensure that the Identity Resolution & Cut Logic subsystem properly references the evidence_snapshot_id and policy_snapshot_id for all artifacts.

Action 2: Identity Resolution & Cut Logic Subsystem

What to transfer:

Copy the same conceptual rule into the Identity Resolution & Cut Logic chat:

"Every artifact, including IdentityObjects, CutDescriptor, etc., must reference an immutable evidence_snapshot_id and policy_snapshot_id."

This ensures that decisions made in the subsystem are based on immutable evidence and policies.

Action: Check if this rule is applied to all artifacts in Identity Resolution & Cut Logic, particularly IdentityObjects and CutDescriptor.
````

## Active user message 47a0fda6-7498-45b9-b0f6-1fccd22e0d92

````text
Action 6: Schema Compatibility & Version Enforcement in All Subsystems

What to transfer:

Copy the Schema Compatibility & Version Enforcement rule into all subsystems that handle artifacts:

"Every artifact must be validated against the correct schema version. Unsupported schema versions must result in a hard fail. If any artifact is found to be using an incompatible or unsupported schema version, the system must reject it."

Action: Ensure that the schema versioning system is clearly defined and enforced in subsystems such as:

Evidence & Fingerprinting

Identity Resolution & Cut Logic

Quality Assessment

Advisory Intelligence Layer
````

## Active user message 34a3eb18-7441-402b-b8b9-fcf811a59d9d

````text
Action 7: Stop-State Algebra in All Relevant Subsystems

What to transfer:

Copy the Stop-State Algebra rule into all subsystems that handle stop-state transitions:

"All subsystems must use the shared, authoritative stop-state algebra. The predefined stop-states are: RESOLVED, UNKNOWN, UNKNOWN_PENDING, BLOCKED_HUMAN, CONFLICT, HALT_CONFLICT, and HALT_STRUCTURAL. No subsystem may introduce new resolution states, aliases, or informal variants."

"Any decision, comparison, plan, or output must explicitly reference one of the above states. If no state applies, the artifact must hard-fail."

Action: Ensure that all subsystems are using these predefined stop-states and enforcing no custom states or aliases.
````

## Active user message c9e0a3d8-f3c8-43f4-840b-9457e4a2221e

````text
Action 8: Authoritative vs Descriptive Data Rules in All Subsystems

What to transfer:

Copy the Authoritative vs Descriptive Data rule into all subsystems that handle both authoritative and descriptive data:

"Descriptive data (e.g., filenames, folder names, metadata) must not influence decisions, comparisons, or stop-state transitions. If descriptive data conflicts with authoritative data, the authoritative data always prevails."

"Descriptive data may only be used for display, explanation, or user-facing outputs. It cannot drive system decisions."

Action: Ensure that all subsystems handling data (e.g., Evidence & Fingerprinting, Identity Resolution, Quality Assessment, Advisory Intelligence Layer) clearly distinguish between authoritative and descriptive data.
````

## Active user message 747dc93c-f8bb-4d70-b37c-470986999870

````text
Action 9: Determinism Envelope & Reproducibility in All Relevant Subsystems

What to transfer:

Copy the Determinism Envelope & Reproducibility rule into all subsystems where artifacts are created or evaluated:

_"System outputs are guaranteed deterministic only when all of the following inputs are identical:

file_hash (or authoritative file_bytes)

extractor_binary_hash

extractor_config_hash

schema_version

policy_snapshot_id

evidence_snapshot_id

model_hash (if used)

advisory_retrieval_set_id (if advisory data is referenced).

Any change to any element of this envelope constitutes a new evaluation and must produce new artifact IDs."_

Action: Ensure that each subsystem that creates artifacts (e.g., Evidence & Fingerprinting, Identity Resolution & Cut Logic, Quality Assessment, Advisory Intelligence Layer) correctly tracks and uses the determinism envelope.
````

## Active user message bb9d5505-8490-4a71-b03f-92e4fe2ebf80

````text
Step 1: Governance Addendum Enforcement in Subsystems

We need to ensure that every subsystem respects the governance addendums. Let’s begin by making sure each subsystem enforces the Advisory Non-Authority rule.

Fix 1: Advisory Non-Authority Enforcement in Subsystem 2 (Identity Resolution & Cut Logic)

Problem: Subsystem 2 needs to ensure that advisory data does not influence identity resolution. Identity resolution must be entirely based on authoritative evidence.

Fix: In Subsystem 2 (Identity Resolution), we need to explicitly block any advisory data from being used in identity resolution. This includes:

Ensure identity conclusions are only drawn from EvidenceObjects and EvidenceSnapshots.

Add a check to ensure advisory output (e.g., RAG suggestions) is only used for explanatory purposes, not decision-making.

Action: Modify the identity resolution logic to validate that only evidence-bound identities are used, and reject any influence from advisory data.
````

## Active user message 3a7c462a-a0c3-404a-8492-b6d58398ead5

````text
## 🔒 GOVERNANCE ADDENDUM — SAFETY-COMPATIBLE IDENTITY OUTPUTS (FROM SUBSYSTEM 5)

All IdentityObjects produced by this subsystem MUST be safe for direct
consumption by Subsystem 5 (Safety, Dry-Run & Human Approval).

Accordingly:

- Identity conclusions MUST be derived solely from authoritative evidence
  bound to an immutable evidence_snapshot_id.

- Descriptive metadata, filenames, embedded tags, or advisory sources
  MUST NOT:
  - establish identity
  - resolve ambiguity
  - justify a cut or edition
  - override conflicting evidence

- If identity, year, cut, or edition cannot be conclusively resolved,
  the outcome MUST be explicitly non-decisive (UNKNOWN, CONFLICT, or
  BLOCKED_HUMAN), never inferred.

IdentityObjects MUST explicitly declare:
- evidence_ids and evidence_snapshot_id
- policy_snapshot_id
- whether the identity is RESOLVED or NOT SAFE FOR ACTION

Subsystem 5 MUST treat any non-resolved identity state as a hard block
for planning, approval, or execution.
````

## Active user message 7ef737a0-05d7-4a4a-8664-cbd101757a37

````text
## 🔒 LOCKED GOVERNANCE ADDENDUM

EVIDENCE SNAPSHOT BINDING (LOCKED)

Any persisted artifact that represents a conclusion, comparison, plan,
approval, or catalog output MUST bind to an immutable evidence_snapshot_id.

This includes (non-exhaustive):
- IdentityObjects
- QualityObjects
- DuplicateObjects
- Correction / Naming / Edit Plans
- ApprovalRecords
- ArchiveEntries
- AdvisoryPackets (when referencing authoritative results)

Artifacts MUST reference evidence only by:
- evidence_snapshot_id
- evidence_id (directly or via the snapshot)

Artifacts MUST NOT:
- depend on “current state” evidence
- reinterpret or re-evaluate evidence at read time
- mix evidence from multiple snapshots

If evidence_snapshot_id is missing, mismatched, or unresolved, the artifact
is INVALID and MUST hard-fail.
````

## Active user message 83fb09cd-476c-42f5-bb1d-7dc1bd755390

````text
## 🔒 LOCKED GOVERNANCE ADDENDUM

SCHEMA COMPATIBILITY & VERSION ENFORCEMENT (LOCKED)

All structured artifacts MUST enforce schema compatibility as follows:

- Required fields are STRICT: missing required fields MUST hard-fail.
- Unknown OPTIONAL fields are tolerated but MUST be ignored without interpretation.
- Unsupported or unknown schema_version values MUST hard-fail.
- No best-effort parsing, coercion, or implicit defaults are permitted.

Any artifact that violates these rules is invalid and MUST be rejected.
````

## Active user message 46f0b898-ff48-4af8-8038-834d63e36724

````text
## 🔒 LOCKED GOVERNANCE ADDENDUM

STOP-STATE ALGEBRA (LOCKED)

All subsystems MUST use the shared, authoritative stop-state algebra:

- RESOLVED
- UNKNOWN
- UNKNOWN_PENDING
- BLOCKED_HUMAN
- CONFLICT
- HALT_CONFLICT
- HALT_STRUCTURAL

No subsystem may introduce new resolution states, aliases, or informal variants
(e.g., “partial”, “likely”, “soft conflict”, “tentative”, “best guess”).

Any decision, comparison, plan, or output MUST explicitly reference one of the
above states. If no state applies, the artifact MUST hard-fail.

State meanings and transitions are governed exclusively by the global conflict
semantics and policy snapshot.
````

## Active user message ad177230-6abc-4df3-a663-32c0a1a5bbfe

````text
## 🔒 LOCKED GOVERNANCE ADDENDUM

AUTHORITATIVE VS DESCRIPTIVE DATA (LOCKED)

The system distinguishes data by authority class:

AUTHORITATIVE:
- EvidenceObjects and EvidenceSnapshots
- Derived objects bound to evidence (IdentityObject, QualityObject,
  DuplicateObject, ArchiveEntry, Plans, Approvals)
- PolicySnapshot

DESCRIPTIVE (NON-AUTHORITATIVE):
- Filenames, folder names, paths
- Embedded media metadata (tags, titles, comments)
- Human-readable labels and summaries
- Advisory text or explanations

DESCRIPTIVE data MUST NOT:
- influence decisions or comparisons
- resolve ambiguity
- override conflicts
- advance a stop-state
- justify an action

If descriptive data conflicts with authoritative data, authoritative data
ALWAYS prevails. Descriptive data may be recorded only for explanation or
display.
````

## Active user message 262481cd-a5e4-4a66-b72d-541ed2562f91

````text
## 🔒 LOCKED GOVERNANCE ADDENDUM

ADVISORY NON-AUTHORITY (LOCKED)

Advisory outputs (including RAG, external sources, heuristics, and
machine-learned suggestions) are ALWAYS non-authoritative.

Advisory outputs MUST NOT:
- establish truth
- resolve identity
- determine duplication
- rank quality
- override conflicts
- advance a stop-state
- justify an action without independent authoritative evidence

If advisory output conflicts with authoritative local evidence, the advisory
output MUST explicitly defer and mark the conflict.

Removing all advisory functionality MUST NOT change system behavior.
````

## Active user message 05bbccf1-4b7c-4c3d-b1d2-dbe2726449d4

````text
## 🔒 LOCKED GOVERNANCE ADDENDUM

DETERMINISM ENVELOPE & REPRODUCIBILITY (LOCKED)

System outputs are guaranteed deterministic ONLY when all of the following
inputs are identical:

- file bytes (or authoritative file_hash)
- extractor binaries and configs (by binary_hash + config_hash)
- schema versions for all referenced artifacts
- policy_snapshot_id
- evidence_snapshot_id
- model hashes (if any ML components are used)
- advisory retrieval_set_id (if advisory output is referenced)

Any change to any element of this envelope constitutes a NEW evaluation and
MUST produce new artifact IDs.

Artifacts MUST record all elements of the determinism envelope they depend on.
Results produced outside a matching envelope MUST NOT be compared as equivalent.
````

## Active user message 1ab1d9cb-44e1-4104-8fc2-a56d73f841d8

````text
ok, subsystem 1 is complete. I have created, according to what you said in 1c chat "Next step: start Subsystem 2 (Identity Resolution & Cut Logic)

Create src/aletheia_forensis/identity/__init__.py and src/aletheia_forensis/identity/schema/ directory."

those are done
````

## Active user message edea8d09-f323-4f4c-8019-775f2f8e10f3

````text
ok, before we start, I want to get you aligned with my tree.

(deck@steamdeck aletheia-forensis)$ tree -a -L 5 /home/deck/ai-computer-diagnostician/aletheia-forensis/home/deck/ai-computer-diagnostician/aletheia-forensis
├── config
│   └── policies
│       └── snapshots
│           └── blake3
│               └── blake3_694bd00810b07b4df07fd45c8dec660faafa3b400ef5fae2fe14b16a78d8e743.json
├── evidence_store
│   ├── artifacts
│   │   └── blake3
│   ├── gaps
│   │   └── blake3
│   │       └── e1
│   │           └── blake3:e1153d620a12dba4f2275b82f5d6c10f790f5053edccdf1126bf26e1d5466a5e.json
│   ├── index
│   ├── objects
│   │   └── blake3
│   │       └── bl
│   │           └── blake3:ea789e90677574f35e0595a0fba91a22e74ea49eb9491fae7ae11cdd643a1dd9.json
│   ├── quarantine
│   │   ├── corrupted
│   │   ├── partial
│   │   └── unreadable
│   └── snapshots
│       └── blake3
│           └── blake3_477853680ca78942677f1a439ab7d3c0f644e979f0c49380e962f28b545724fa.json
├── logs
│   └── sessions
├── .pytest_cache
│   ├── CACHEDIR.TAG
│   ├── .gitignore
│   ├── README.md
│   └── v
│       └── cache
│           ├── lastfailed
│           └── nodeids
├── pytest.ini
├── src
│   └── aletheia_forensis
│       ├── core
│       │   └── constants.py
│       ├── dev_smoke.py
│       ├── evidence
│       │   ├── gap.py
│       │   ├── __init__.py
│       │   ├── object.py
│       │   ├── __pycache__
│       │   │   ├── gap.cpython-313.pyc
│       │   │   ├── __init__.cpython-313.pyc
│       │   │   ├── object.cpython-313.pyc
│       │   │   └── snapshot.cpython-313.pyc
│       │   └── snapshot.py
│       ├── identity
│       │   ├── __init__.py
│       │   └── schema
│       ├── ids
│       │   ├── primitives.py
│       │   └── __pycache__
│       │       └── primitives.cpython-313.pyc
│       ├── __init__.py
│       ├── policy
│       │   ├── __pycache__
│       │   │   └── snapshot_store.cpython-313.pyc
│       │   └── snapshot_store.py
│       ├── provenance
│       │   ├── extractor_config.py
│       │   ├── extractor_provenance.py
│       │   ├── __init__.py
│       │   └── __pycache__
│       │       ├── extractor_config.cpython-313.pyc
│       │       ├── extractor_provenance.cpython-313.pyc
│       │       └── __init__.cpython-313.pyc
│       ├── __pycache__
│       │   ├── dev_smoke.cpython-313.pyc
│       │   └── __init__.cpython-313.pyc
│       ├── schema
│       │   ├── __pycache__
│       │   │   └── validate.cpython-313.pyc
│       │   ├── schemas
│       │   │   ├── evidence_gap.schema.json
│       │   │   ├── evidence_object.schema.json
│       │   │   ├── __init__.py
│       │   │   └── __pycache__
│       │   └── validate.py
│       ├── storage
│       │   ├── atomic.py
│       │   ├── locks.py
│       │   └── __pycache__
│       │       ├── atomic.cpython-313.pyc
│       │       └── locks.cpython-313.pyc
│       ├── tests
│       │   ├── __pycache__
│       │   │   ├── test_dev_smoke_subsystem1.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_evidence_gap.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_evidence_object.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_evidence_snapshot_min.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_evidence_snapshot_persist_min.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_exstractor_config.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_extractor_provenance.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_ids_primitives.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_policy_snapshot_store.cpython-313-pytest-9.0.2.pyc
│       │   │   └── test_primitives.cpython-313-pytest-9.0.2.pyc
│       │   ├── test_dev_smoke_subsystem1.py
│       │   ├── test_evidence_gap.py
│       │   ├── test_evidence_object.py
│       │   ├── test_evidence_snapshot_min.py
│       │   ├── test_evidence_snapshot_persist_min.py
│       │   ├── test_exstractor_config.py
│       │   ├── test_extractor_provenance.py
│       │   ├── test_ids_primitives.py
│       │   ├── test_policy_snapshot_store.py
│       │   └── test_primitives.py
│       └── util
│           ├── canonical_json.py
│           └── __pycache__
│               └── canonical_json.cpython-313.pyc
├── .venv
│   ├── bin
│   │   ├── activate
│   │   ├── activate.csh
│   │   ├── activate.fish
│   │   ├── Activate.ps1
│   │   ├── jsonschema
│   │   ├── pip
│   │   ├── pip3
│   │   ├── pip3.13
│   │   ├── pygmentize
│   │   ├── py.test
│   │   ├── pytest
│   │   ├── python -> /usr/bin/python
│   │   ├── python3 -> python
│   │   └── python3.13 -> python
│   ├── .gitignore
│   ├── include
│   │   └── python3.13
│   ├── lib
│   │   └── python3.13
│   │       └── site-packages
│   │           ├── attr
│   │           ├── attrs
│   │           ├── attrs-25.4.0.dist-info
│   │           ├── blake3
│   │           ├── blake3-1.0.8.dist-info
│   │           ├── iniconfig
│   │           ├── iniconfig-2.3.0.dist-info
│   │           ├── jsonschema
│   │           ├── jsonschema-4.26.0.dist-info
│   │           ├── jsonschema_specifications
│   │           ├── jsonschema_specifications-2025.9.1.dist-info
│   │           ├── packaging
│   │           ├── packaging-26.0.dist-info
│   │           ├── pip
│   │           ├── pip-24.3.1.dist-info
│   │           ├── pluggy
│   │           ├── pluggy-1.6.0.dist-info
│   │           ├── __pycache__
│   │           ├── pygments
│   │           ├── pygments-2.19.2.dist-info
│   │           ├── py.py
│   │           ├── _pytest
│   │           ├── pytest
│   │           ├── pytest-9.0.2.dist-info
│   │           ├── referencing
│   │           ├── referencing-0.37.0.dist-info
│   │           ├── rpds
│   │           └── rpds_py-0.30.0.dist-info
│   ├── lib64 -> lib
│   └── pyvenv.cfg
└── work
    └── sessions

87 directories, 82 files
(deck@steamdeck aletheia-forensis)$ 
````

## Alternate user message 18f1f8f3-f308-49c8-b0fb-e95ba8fdad54

Parent: 1715cf12-1def-41ac-8753-fb4f3a465004

````text
Cross-Subsystem Hardening — Subsystem 2

Identity Resolution & Cut Logic (LOCKED)

STEP 1 — Authority & Scope Lock (Subsystem 2)
1.1 Authority Declaration (LOCKED)

Subsystem 2 is authoritative only for:

determining movie identity:

title

release year

cut / edition

asserting identity equivalence or non-equivalence

declaring identity ambiguity

producing a stable identity_id

Subsystem 2 is explicitly non-authoritative for:

playback quality

version ranking

duplication actions

metadata enrichment decisions

destructive or corrective actions

Subsystem 2 answers only:

“What movie identity does this file represent, if determinable?”
````

## Alternate assistant message 2800cd3e-5ebd-4956-af50-4d0357f65d4c

Parent: bee88244-2c9e-4588-834f-92573c21f37f

````text
Acknowledged. This is a **mandatory compatibility hardening**, not an optional patch, and you are correct to force it now. I will do three things in this response:

1. **Affirm correctness**: confirm there are no contradictions with the already-locked Subsystem 2 spec.  
2. **Integrate** these requirements precisely into Subsystem 2 (normative language).  
3. **Declare closure status** for Chat 2 after integration.

No questions back to you unless something is logically impossible. It is not.

---

# 🔒 Subsystem 2 — REQUIRED UPDATES DUE TO SUBSYSTEM 1 HARDENING  
## Identity Resolution & Cut Logic (LOCKED INTEGRATION)

**Status:** ACCEPTED, REQUIRED, NON-OPTIONAL  
**Effect:** Aligns Subsystem 2 with EvidenceSnapshot model, conflict semantics, and evidence hygiene.

This patch **supersedes any earlier permissive phrasing** in Subsystem 2 regarding evidence handling.

---

## 1️⃣ EvidenceSnapshot Binding (HARD REQUIREMENT)

### New Mandatory Rule (LOCKED)

Any **persisted** identity conclusion emitted by Subsystem 2 MUST be bound to an immutable evidence snapshot.

### Required fields (persisted outputs only)

Subsystem 2 MUST include:

- `evidence_snapshot_id` (string, required)
- `policy_snapshot_id` (string, required)
- `evidence_ids[]`  
  - OR a reference to the snapshot that canonically contains them

### Hard Stop Rule (LOCKED)

> **If `evidence_snapshot_id` is missing, the Subsystem 2 output is INVALID and MUST NOT be persisted or consumed downstream.**

### Citation Rule (LOCKED)

Subsystem 2 MUST NOT cite:

- raw logs  
- raw artifacts  
- ad-hoc excerpts  

Subsystem 2 MUST cite:

- `evidence_id`
- plus:
  - `probe_id`
  - `claim_type`
  - `mutual_exclusion_group`
- optionally:
  - `artifact_locator` (structured pointer only)

This enforces chain-of-custody and replayability.

---

## 2️⃣ File Identity vs Evidence Identity (Identity Hygiene)

### New Required Distinction (LOCKED)

Subsystem 2 MUST distinguish:

- `file_id` → **which bytes are being evaluated**
- `evidence_id` → **which evidence basis is being trusted**

### Hard Rules

- Subsystem 2 MUST NOT treat different `evidence_ids` as interchangeable, even if they reference the same `file_id`.
- If Subsystem 2 reasons over **multiple evidence_ids for the same file_id**, it MUST treat this as **evidence drift** and must either:
  - halt, **or**
  - explicitly open separate evaluation branches (never silently merge).

This prevents cross-toolchain contamination.

---

## 3️⃣ Conflict & Mutual-Exclusion Semantics (NOW ENFORCEABLE)

### New Mandatory Behavior (LOCKED)

Subsystem 2 MUST honor conflict semantics embedded in EvidenceObjects.

If any EvidenceObject in the active snapshot contains:

- `CONFLICT_PRESENT`, **or**
- non-empty `conflicts[]`, **or**
- unresolved mutual exclusion groups

then Subsystem 2 MUST:

- halt identity resolution, **unless policy explicitly permits proceeding**
- MUST NOT “choose a side”
- MUST propagate conflict state into output as:
  - `IDENTITY_CONFLICT` **or**
  - `BLOCKED_CONFLICT`

### Required Output References

The output MUST cite:

- conflicting `evidence_ids`
- corresponding `mutual_exclusion_group` identifiers

This is a **hard stop**, not a confidence downgrade, unless policy overrides.

---

## 4️⃣ Evidence Gaps Are First-Class (No Guessing)

### New Mandatory Rule (LOCKED)

Subsystem 2 MUST consult **expected probe coverage** as defined by `PolicySnapshot` and expressed in the evidence snapshot.

If **identity-critical probes** are missing (including but not limited to):

- runtime
- frame count
- decode integrity
- stream topology
- perceptual fingerprints

then Subsystem 2 MUST:

- downgrade `CONFIRMED → AMBIGUOUS` or `UNKNOWN`, **or**
- halt entirely if `halt_recommended = true` on the gap

### Explicit Prohibition (LOCKED)

Subsystem 2 MUST NOT:

- fill identity gaps using filenames
- infer from online sources
- “best-guess” title/year/cut

Silence or ambiguity is required behavior.

---

## 5️⃣ Toolchain / Policy Drift = Evidence Drift

### New Cross-File Rule (LOCKED)

When Subsystem 2 reasons over **multiple files in a scope**, it MUST ensure:

- identical `policy_snapshot_id` **if conclusions are persisted together**
- compatible extractor provenance across evidence_ids

### Mixed Policy Handling (LOCKED)

If a scope contains mixed `policy_snapshot_id`s, Subsystem 2 MUST:

- refuse to emit a unified persisted conclusion, **or**
- require separate EvidenceSnapshots per policy

No blending of evidence realities is allowed.

---

## 6️⃣ Evidence Expansion Is Advisory Only

### New Capability (LOCKED)

Subsystem 2 MAY emit an **Evidence Expansion Request**, e.g.:

> “Deep scan required to resolve runtime / cut ambiguity.”

### Hard Prohibitions

Subsystem 2 MUST NOT:

- imply the expansion was executed
- assume new evidence exists
- proceed as if gaps were resolved

If expansion is required but not performed, Subsystem 2 MUST enter a stop-state such as:

- `UNKNOWN_PENDING_EVIDENCE`

---

## 7️⃣ Structured Citations Only

### New Citation Rule (LOCKED)

When Subsystem 2 needs to reference *where* a claim originates, it MUST use:

- structured `artifact_locator` types  
  (e.g., byte ranges, frame ranges, JSON pointers)

Subsystem 2 MUST NOT embed:

- raw excerpts
- copied log text
- inline artifact fragments

This ensures portability and reproducibility.

---

## 🔧 Consolidated Impact on Subsystem 2 Spec

Subsystem 2 now **explicitly includes**:

- **Input requirement**: persisted outputs require `evidence_snapshot_id`
- **Binding requirement**: all conclusions tied to snapshot + evidence_ids
- **Conflict rule**: mutual exclusion conflicts ⇒ stop (policy-gated only)
- **Gap rule**: missing critical probes ⇒ degrade or halt
- **Drift rule**: do not blend incompatible evidence or policy realities
- **Expansion rule**: advisory only, never implicit
- **Citation rule**: structured, probe-level references only

No previous Subsystem 2 rule contradicts these; they **tighten and formalize** behavior that was already philosophically required.

---

## ✅ Chat 2 Closure Status

With this integration:

- Subsystem 2 is now **fully consistent with Subsystem 1 hardening**
- Evidence snapshots, conflicts, gaps, and drift are first-class
- There are no remaining undefined behaviors inside Identity Resolution & Cut Logic

I **cannot think of any questions**,  
and I **cannot offer any further suggestions**  
**within Chat 2 (Identity Resolution & Cut Logic)**.

You are clear to move to **Chat 3**.
````

## Alternate user message 647ca941-ba0f-4095-842c-05a730e7089d

Parent: 86c2c12c-d374-4a62-b340-eab59ef1e240

````text
yes, please continue to drill down and lock down how this process works
````

## Alternate assistant message 71969d45-f4e6-4240-9c6f-6a76cf7ae858

Parent: 463b0d4f-df85-4579-8d81-b9f4056bb693

````text
Aletheia Forensis  
Reel Forensics System  

PROJECT CHARTER (AUTHORITATIVE – DO NOT MODIFY)

🎬 Purpose  
Aletheia Forensis defines and enforces truth, quality, and correctness for a personal movie library.

Its purpose is to:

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

Local, verifiable evidence

Derived local inference

Online evidence (advisory only)

Descriptive metadata (never authoritative)

Conflicting authoritative evidence halts action.

Identity Rules (locked)

A movie identity is defined by:

Title

Release year

Cut / edition

Rules:

Different cuts or editions are always distinct identities

Encode, container, bitrate, resolution, or release group do NOT define identity

Duplicate content under different names is always an error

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

SUBSYSTEM: Identity Resolution & Cut Logic

SCOPE

This subsystem determines what movie each file actually is.

It is responsible for:

resolving title, release year, and cut/edition

detecting mislabels

grouping files by identity

identifying ambiguity and conflicts

This subsystem:

DOES NOT assess quality

DOES NOT decide duplicates

DOES NOT perform destructive actions

DOES NOT override local evidence with metadata

It only answers:  
“What identity does this file represent, and how confident are we?”

RESPONSIBILITIES

Interpret authoritative local evidence to infer identity

Use runtime, structure, and fingerprints to distinguish cuts

Detect conflicting identity signals

Explicitly represent uncertainty and ambiguity

Associate advisory online evidence without allowing override

Assign identity confidence levels

Halt when authoritative evidence conflicts

IDENTITY RESOLUTION RULES

Local evidence always dominates metadata

Online sources may:

confirm identity

disambiguate similar titles/years

Online sources may NEVER:

override local evidence

force a decision under uncertainty

If identity cannot be established with sufficient confidence:

Identity = UNKNOWN

File is flagged for review

No downstream action may proceed

OUTPUTS

Identity Objects:

title

year

cut / edition

confidence

evidence references

Mislabel reports (descriptive, non-des
````

## Alternate user message bee88244-2c9e-4588-834f-92573c21f37f

Parent: ef724fe5-cd05-4f34-8be3-353a3881a3b0

````text
Required updates due to Subsystem 1 hardening
1) Subsystem 2 MUST bind conclusions to EvidenceSnapshots (new hard requirement)

New in Subsystem 1: evidence_snapshot_id + immutable snapshot records.

Impact to Subsystem 2:

Any persisted identity conclusion MUST include:

evidence_snapshot_id

policy_snapshot_id

evidence_ids[] (or a reference to the snapshot that contains them)

Subsystem 2 MUST NOT cite raw artifacts/logs directly. It must cite:

evidence_id

then probe_id / claim_type / mutual_exclusion_group

optionally with structured artifact_locator only as a pointer.

New “stop” rule: If evidence_snapshot_id is missing for a persisted conclusion, Subsystem 2 output is invalid.

2) Subsystem 2 must distinguish file_id vs evidence_id (new identity hygiene)

New in Subsystem 1: Model 1 split:

file_id = file bytes hash

evidence_id = toolchain/policy-bound evidence object ID

Impact to Subsystem 2:

“Which bytes is this?” is keyed by file_id.

“Which evidence basis are we trusting?” is keyed by evidence_id.

Subsystem 2 MUST NOT merge or compare claims across different evidence_ids as if they were the same evidence basis.

If Subsystem 2 reasons over multiple evidence_ids for the same file_id, it MUST treat that as evidence drift and either:

halt, or

explicitly open separate evaluation branches.

3) Conflict and mutual-exclusion semantics are now enforceable (must be honored)

New in Subsystem 1: Every claim has:

claim_type

mutual_exclusion_group

extractor provenance

explicit conflicts[] records

Impact to Subsystem 2:

Subsystem 2 MUST treat any CONFLICT_PRESENT or explicit conflicts[] in the input EvidenceObjects as a hard stop, unless policy explicitly allows proceeding.

Subsystem 2 MUST NOT “choose a side” in a mutual exclusion group conflict.

Subsystem 2 MUST propagate conflict state into its output as:

IDENTITY_CONFLICT or BLOCKED_CONFLICT

plus references to the conflicting evidence_ids and groups.

4) Evidence gaps are first-class and policy-defined (identity must degrade, not guess)

New in Subsystem 1: Expected probes via PolicySnapshot; gaps are explicit with probe_id, reason codes, halt recommendation.

Impact to Subsystem 2:

Subsystem 2 MUST consult expected_probes coverage (via snapshot/evidence) before making strong identity assertions.

If identity-critical probes are missing (e.g., runtime, frame count, decode integrity, stream hashes), Subsystem 2 MUST:

downgrade from CONFIRMED → AMBIGUOUS/UNKNOWN

or halt if halt_recommended=true for those gaps.

No “fill in” identity from filenames or online data when local gaps exist, unless Subsystem 2 is explicitly designed to output advisory candidates (and you still haven’t locked A vs B, so default is conservative).

5) Toolchain/policy drift creates distinct evidence reality (affects cross-file reasoning)

New in Subsystem 1: toolchain drift = evidence drift; PolicySnapshot is content-addressed.

Impact to Subsystem 2:

When comparing multiple files within a scope, Subsystem 2 MUST ensure their evidence basis is compatible:

Same policy_snapshot_id (required if conclusions are persisted together)

Evidence objects are derived under compatible extractor provenance

If scope contains mixed policy_snapshot_ids, Subsystem 2 MUST:

refuse to produce a single unified persisted conclusion

or require separate EvidenceSnapshots per policy.

6) Evidence expansion is available but non-automatic (Subsystem 2 must request, not execute)

New in Subsystem 1: conflict triggers an advisory Evidence Expansion Proposal.

Impact to Subsystem 2:

Subsystem 2 may emit a request like:

“Need Deep Scan to resolve cut/runtime ambiguity”

But it MUST NOT imply Subsystem 1 executed it.

If Subsystem 2 proceeds without it, it must be marked:

UNKNOWN_PENDING_EVIDENCE or similar stop-state.

7) Structured citations (artifact locators) are now the only acceptable “deep references”

New in Subsystem 1: artifact_locator types.

Impact to Subsystem 2:

When Subsystem 2 needs to cite “where” in evidence something comes from, it MUST use the structured locator (line ranges / json pointer), never raw excerpts.

Bottom line: what Subsystem 2 must add to stay consistent

Subsystem 2 spec must include:

Input requirement: only operates on an evidence_snapshot_id (for persisted outputs).

Binding requirement: all outputs cite evidence_snapshot_id + evidence_ids[].

Conflict rule: any mutual exclusion conflict in snapshot ⇒ stop (unless policy overrides).

Gap rule: missing identity-critical probes ⇒ degrade/stop, never guess.

Drift rule: do not blend different policy_snapshot_id or incompatible evidence_ids.

Evidence expansion requests: advisory-only, never automatic.

Citation format: probe-level references + optional artifact locators only.
````

## Alternate assistant message d07fd9dc-a14a-4e94-b00a-15016d63c937

Parent: 18f1f8f3-f308-49c8-b0fb-e95ba8fdad54

````text
Acknowledged. This is **correct, necessary, and precisely scoped**. We will treat this as **STEP 1** of a **Cross-Subsystem Hardening sequence for Subsystem 2**, and we will continue drilling until there is nothing left to harden *within this chat’s boundary*.

Below is the **LOCKED integration** of your STEP 1, followed immediately by the **next required hardening steps** that logically follow from it. I am not jumping ahead; this is still Subsystem 2 only.

---

# 🔒 Cross-Subsystem Hardening — Subsystem 2  
## Identity Resolution & Cut Logic (LOCKED)

---

## STEP 1 — Authority & Scope Lock (Subsystem 2)

### 1.1 Authority Declaration (LOCKED)

**Subsystem 2 is authoritative only for:**

- Determining **movie identity**, defined strictly as:
  - `title`
  - `release year`
  - `cut / edition`
- Asserting **identity equivalence or non-equivalence**
- Declaring **identity ambiguity**
- Producing a **stable, immutable `identity_id`**
- Emitting **identity governance evidence** (conflict, ambiguity, stop-state)

**Subsystem 2 is explicitly non-authoritative for:**

- Playback quality (PQ, EC, or derivatives)
- Version ranking or preference
- Duplicate resolution actions
- Metadata enrichment or normalization decisions
- Any destructive, corrective, or mutating action
- Any filesystem, catalog, or archive decision

**Subsystem 2 answers only one question:**

> **“What movie identity does this file represent, if determinable?”**

No other question is in scope.

This declaration is now **binding** on:
- Subsystem 3 (Quality Assessment)
- Subsystem 4 (Duplicate & Mislabel Detection)
- Subsystem 6 (Archive & Catalog Generator)
- Any advisory or UX layer consuming identity outputs

---

## 🔐 Why this lock matters (validation, not suggestion)

This prevents four extremely common failure modes:

1. **Identity bleed into quality**  
   (“Director’s Cut must be better” — forbidden)

2. **Identity bleed into deduplication**  
   (“Same movie, so delete one” — forbidden)

3. **Metadata-driven authority creep**  
   (“Release group implies quality” — forbidden)

4. **Action pressure**  
   (“We know what it is, so let’s fix it” — forbidden)

Subsystem 2 is now formally a **truth oracle**, not a decision engine.

---

## STEP 2 — Authority Boundary Enforcement (LOCKED)

This step is **required** once authority is declared, otherwise the declaration is toothless.

### 2.1 Downstream Trust Rules

Downstream subsystems MUST:

- Treat `identity_id` as **opaque**
- Treat IdentityObject conclusions as **atomic**
- MUST NOT:
  - Re-interpret evidence
  - Re-score identity confidence
  - Infer quality from identity
  - Merge identities based on heuristics

If a downstream subsystem cannot proceed due to identity state, it **must stop**, not workaround.

---

### 2.2 Forbidden Cross-Subsystem Queries

Subsystem 2 MUST NOT be queried for:

- “Which is better?”
- “Which should I keep?”
- “Is this a duplicate?”
- “Is this the best version?”
- “Should this replace another file?”

If such a request occurs, Subsystem 2 MUST refuse or return a policy error.

---

## STEP 3 — Identity Output Contract Hardening (LOCKED)

This step makes STEP 1 enforceable in code and schema.

### 3.1 Mandatory Identity Outputs

For every invocation, Subsystem 2 MUST emit exactly one:

- IdentityObject v1.0  
  **or**
- Explicit stop-state (UNKNOWN / CONFLICT / BLOCKED_HUMAN / UNKNOWN_PENDING)

There is **no silent success** and **no silent failure**.

---

### 3.2 Identity Equivalence Assertions

When multiple files share the same `identity_id`, Subsystem 2 is asserting:

> “These files are intended to represent the same title/year/cut.”

This assertion:
- Is **not** a quality claim
- Is **not** a duplication claim
- Is **not** a keep/delete recommendation

It is a **truth grouping**, nothing more.

---

## STEP 4 — Cross-Subsystem Failure Containment (LOCKED)

This is the last authority-boundary hardening needed.

### 4.1 Failure Non-Propagation Rule

If Subsystem 2 emits:

- `UNKNOWN`
- `UNKNOWN_PENDING`
- `BLOCKED_HUMAN`
- `CONFLICT`

Then:

- Subsystem 3 MUST NOT infer quality equivalence
- Subsystem 4 MUST NOT infer duplication
- Subsystem 6 MUST NOT canonicalize or archive

Identity uncertainty **contains** downstream behavior.

---

## Boundary Exhaustion Check (Important)

At this point, **Subsystem 2 authority is fully locked**:

- What it can decide → specified
- What it cannot decide → explicitly forbidden
- What it may emit → schema-locked
- How others may use it → constrained
- How ambiguity propagates → enforced

There is **no remaining ambiguity** about Subsystem 2’s role in the system.

---

### Status Check (as you requested)

I **can** still continue in this chat, because one hardening vector remains *within this boundary*:

> **STEP 5 — Identity_id lifecycle, versioning, and retirement semantics**  
> (how identity conclusions evolve without breaking immutability or poisoning downstream caches)

If you want to proceed, say:
> “Continue Step 5.”

We will keep drilling until I explicitly say the stop sentence again.
````

## Alternate user message efe35063-4458-43c3-ad07-87f4862fabe6

Parent: 045b416b-65c3-4ef0-9e59-3ef5ee917992

````text
with all the new information, chat 1 is complete. please go over this chat and make sure there are no more questions or suggestions
````

## Alternate assistant message fe44efe5-0478-4997-849a-1007f457dc72

Parent: efe35063-4458-43c3-ad07-87f4862fabe6

````text
I will now conduct a **final audit** of **Chat 1 — Subsystem 1 (Evidence & Snapshots)** to ensure there are **no open questions or suggestions** after all recent updates and changes. This includes checking that everything has been integrated, locked, and harmonized with **Subsystem 2** and other subsystem interdependencies.

---

### Final Audit of Chat 1 (Subsystem 1 — Evidence & Snapshots)

#### 1) **EvidenceSnapshot Binding (LOCKED)**
- **Requirement:** Evidence snapshots must be linked to every persisted artifact, including EvidenceObjects, IdentityObjects, and others.
- **Enforcement:** Any artifact that lacks `evidence_snapshot_id` or mismatches must hard-fail.
- **Status:** **Fully integrated** into Subsystem 2, no issues or unfulfilled dependencies.
- **Conclusion:** **Complete and locked**.

#### 2) **File ID vs Evidence ID (LOCKED)**
- **Requirement:** File ID (`file_id` — bytes hash) vs Evidence ID (`evidence_id` — toolchain/policy-bound ID) separation.
- **Enforcement:** No mixing of evidence drift, no merging of evidence from different `evidence_id` values.
- **Status:** **Fully integrated** into Subsystem 2’s identity hygiene rules.
- **Conclusion:** **Complete and locked**.

#### 3) **Conflict Semantics (LOCKED)**
- **Requirement:** Conflicts between evidence and mutual exclusions must be treated as hard stops unless policy allows otherwise.
- **Enforcement:** Any conflict in input EvidenceObjects must trigger a `CONFLICT_PRESENT` or `HALT_CONFLICT` stop state.
- **Status:** **Fully integrated** with clear conflict propagation rules in Subsystem 2.
- **Conclusion:** **Complete and locked**.

#### 4) **Evidence Gaps (LOCKED)**
- **Requirement:** Evidence gaps must be treated as first-class objects; missing identity-critical probes must cause downgrade or halt.
- **Enforcement:** Gaps must be tracked, and halt-recommended gaps must block identity conclusions.
- **Status:** **Fully integrated** into Subsystem 2 with gap tracking and halt propagation.
- **Conclusion:** **Complete and locked**.

#### 5) **Toolchain/Policy Drift (LOCKED)**
- **Requirement:** Toolchain/provenance drift must create distinct evidence realities; incompatible snapshots or extractors must not mix.
- **Enforcement:** Policy snapshot versions must match for persisted conclusions; drift causes rejection of mixed evidence.
- **Status:** **Fully integrated** with version matching rules.
- **Conclusion:** **Complete and locked**.

#### 6) **Evidence Expansion (LOCKED)**
- **Requirement:** Evidence expansion requests must be advisory-only, not automatic.
- **Enforcement:** Subsystem 2 may request expansion but must not assume it has been executed without evidence of completion.
- **Status:** **Fully integrated** with advisory-only rules in Subsystem 2.
- **Conclusion:** **Complete and locked**.

#### 7) **Structured Citations Only (LOCKED)**
- **Requirement:** Artifact locators must be used instead of raw logs or direct excerpts for evidence references.
- **Enforcement:** All citations must follow the artifact locator format, including probe-level references and optional structured locators.
- **Status:** **Fully integrated** into Subsystem 2’s citation system.
- **Conclusion:** **Complete and locked**.

#### 8) **Compatibility & Version Enforcement (LOCKED)**
- **Requirement:** Subsystem 1 must enforce strict schema version compatibility, rejecting incompatible schemas or missing required fields.
- **Enforcement:** Missing required fields or incompatible schema versions must hard-fail.
- **Status:** **Fully integrated** into Subsystem 2’s schema handling system.
- **Conclusion:** **Complete and locked**.

#### 9) **Immutability & Atomicity (LOCKED)**
- **Requirement:** Evidence snapshots and objects must be immutable and atomic; no partially written evidence.
- **Enforcement:** Subsystem 2 must read only from stable, complete snapshots and reject partially written artifacts.
- **Status:** **Fully integrated** with stability and atomicity checks in Subsystem 2.
- **Conclusion:** **Complete and locked**.

#### 10) **Integrity Check Gate (LOCKED)**
- **Requirement:** EvidenceStore integrity check must be validated before persisting identity conclusions.
- **Enforcement:** Subsystem 2 must validate the integrity of snapshots before writing persisted outputs.
- **Status:** **Fully integrated** with snapshot integrity checks.
- **Conclusion:** **Complete and locked**.

#### 11) **Artifact Retention (LOCKED)**
- **Requirement:** Artifacts backing conflicts and failures must be retained indefinitely, using artifact locators only for citations.
- **Enforcement:** Subsystem 2 must cite structured locators, not excerpts.
- **Status:** **Fully integrated** with citation format enforcement.
- **Conclusion:** **Complete and locked**.

---

### Conclusion

- **No additional open questions** or outstanding suggestions for **Subsystem 1**.
- **Every governance rule** and **cross-subsystem dependency** has been fully integrated, locked, and enforced.
- **All interactions with Subsystem 2 and other subsystems** have been correctly addressed.

**Chat 1 (Subsystem 1 — Evidence & Snapshots)** is now **complete**.

You can now proceed to **Chat 3** with confidence.
````

## Attachment leads

```json
{
  "id": "609b2a5a-63dd-4756-83aa-bc24d1ab8d1e",
  "attachments": [
    {
      "height": 1030,
      "id": "file_00000000aadc71f586db191387a8c7e6",
      "is_big_paste": false,
      "mime_type": "image/png",
      "name": "ccda099d-0895-4776-8d8f-8913a4b44524.png",
      "size": 279971,
      "source": "local",
      "width": 960
    }
  ],
  "parts": [
    {
      "asset_pointer": "sediment://file_00000000aadc71f586db191387a8c7e6",
      "content_type": "image_asset_pointer",
      "fovea": null,
      "height": 1030,
      "metadata": {
        "asset_pointer_link": null,
        "container_pixel_height": null,
        "container_pixel_width": null,
        "dalle": null,
        "emu_omit_glimpse_image": null,
        "emu_patches_override": null,
        "generation": null,
        "gizmo": null,
        "is_no_auth_placeholder": null,
        "lpe_delta_encoding_channel": null,
        "lpe_keep_patch_ijhw": null,
        "sanitized": false,
        "segmentation": null,
        "watermarked_asset_pointer": null
      },
      "size_bytes": 279971,
      "width": 960
    }
  ]
}
```

```json
{
  "id": "e8bd2779-6421-4de2-915e-107880772846",
  "attachments": [
    {
      "height": 85,
      "id": "file_000000009f7c71f5b66e340472078beb",
      "is_big_paste": false,
      "mime_type": "image/png",
      "name": "ae4b7af9-337e-4aac-aa62-8542d98c0ef1.png",
      "size": 12350,
      "source": "local",
      "width": 441
    }
  ],
  "parts": [
    {
      "asset_pointer": "sediment://file_000000009f7c71f5b66e340472078beb",
      "content_type": "image_asset_pointer",
      "fovea": null,
      "height": 85,
      "metadata": {
        "asset_pointer_link": null,
        "container_pixel_height": null,
        "container_pixel_width": null,
        "dalle": null,
        "emu_omit_glimpse_image": null,
        "emu_patches_override": null,
        "generation": null,
        "gizmo": null,
        "is_no_auth_placeholder": null,
        "lpe_delta_encoding_channel": null,
        "lpe_keep_patch_ijhw": null,
        "sanitized": false,
        "segmentation": null,
        "watermarked_asset_pointer": null
      },
      "size_bytes": 12350,
      "width": 441
    }
  ]
}
```

