## Original message 6bb22015-e23b-4858-b673-84121f45b3d0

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

SUBSYSTEM: Archive & Catalog Generator
SCOPE

This subsystem produces the final, human-consumable outputs of Aletheia Forensis.

It is responsible for:

generating the canonical movie archive list

assembling descriptive catalog data after truth and quality are resolved

defining and applying the naming convention

separating resolved items from unresolved or ambiguous ones

This subsystem:

DOES NOT analyze media

DOES NOT determine identity

DOES NOT assess quality

DOES NOT approve or execute actions

It only answers:
“Given everything we know, what is the authoritative archive, and how should it be presented?”

RESPONSIBILITIES

Generate one archive entry per resolved movie identity

Reference the selected canonical file(s)

Attach descriptive (non-authoritative) metadata

Preserve traceability to evidence and decisions

Produce outputs suitable for review and export

Define deterministic naming conventions

NAMING CONVENTION SPECIFICATION
PURPOSE

The naming convention defines how resolved movies should be named for consistency and clarity.

Naming is:

descriptive

deterministic

downstream of truth and quality

never authoritative

Naming must never be used as evidence.

CANONICAL FILENAME FORMAT (AUTHORITATIVE)
Title (Year) [Cut]


Examples:

Blade Runner (1982) [Theatrical]

Blade Runner (1982) [Final Cut]

Aliens (1986) [Special Edition]

OPTIONAL DESCRIPTORS (NON-AUTHORITATIVE)

May be appended only if desired and never used for decisions:

resolution

HDR flag

audio layout

source notes

Example:

Blade Runner (1982) [Final Cut] — 2160p HDR10 Atmos

FORBIDDEN NAMING ELEMENTS

The following must never be used to imply identity or quality:

release group names

codec strings

bitrate claims

subjective labels (“best”, “ultimate”)

metadata-only claims

AMBIGUOUS / UNRESOLVED ITEMS

Files with unresolved identity must not be renamed

They remain listed under:

UNRESOLVED — Original Filename


Ambiguity is preserved, not hidden

DETERMINISM RULES

Same identity → same canonical name

Naming output must be reproducible

Naming changes require new dry-run plans and approval

OUTPUTS

Canonical Movie Archive List

Unresolved / Ambiguous Items List

Naming Proposals (dry-run only)

Evidence references per archive entry

NON-GOALS

Guessing names

Auto-renaming files

Using naming as evidence

Hiding ambiguity for cleanliness

DEFINITION OF DONE

This subsystem is complete when:

A full archive can be generated from upstream subsystems

Naming conventions are deterministic and explicit

Unresolved items remain clearly separated

No catalog or naming output contradicts evidence

Outputs are trusted as final references, not guesses

END OF BOOTSTRAP

---

## Original message 2a9c273a-063c-44c8-9803-74e4e958966b

Acknowledged. Below is a clean **Subsystem 6 Patch** that you can drop into the Subsystem 6 chat. It formalizes the two schemas and hard-locks the safety routing for naming-driven filesystem actions.

---

## Subsystem 6 Patch (Archive & Catalog Generator)

### Add: LOCKED ArchiveEntry v1.0 Schema

**Purpose:** One canonical archive entry per **resolved** movie identity, suitable for export, review, and deterministic regeneration.

**Status:** AUTHORITATIVE FOR OUTPUT SHAPE (not for truth).  
**Rule:** ArchiveEntry may only be produced when `identity_stop_state == RESOLVED`.

#### ArchiveEntry v1.0 (required fields)

- `schema_version`: `"ArchiveEntry.v1.0"`  
- `policy_snapshot_id`: string (required; immutable reference)

- `identity_id`: string (required; resolved identity object ID)
- `canonical_name`: string (required; `Title (Year) [Cut]` exactly, per Naming spec)
- `identity_display`: object (required)
  - `title`: string
  - `year`: integer
  - `cut`: string

- `canonical_files`: array (required; length ≥ 1)
  - each item:
    - `file_id`: string (required; stable file object ID)
    - `role`: enum (required)
      - `PRIMARY_VIDEO`
      - `PRIMARY_AUDIO`
      - `SUBTITLE_SET`
      - `ALT_AUDIO_TRACKS`
      - `COMMENTARY_TRACKS`
      - `EXTRAS`
      - `PACKAGE` (disc/folder bundle abstraction)
    - `path_current`: string (required; current observed path at time of report)
    - `fingerprint_refs`: object (required)
      - `file_hash_evidence_id`: string
      - `container_fingerprint_evidence_id`: string (if applicable)
      - `stream_map_evidence_id`: string (if applicable)

- `quality_summary`: object (required; downstream of Subsystem 3 outputs)
  - `pq_value`: number (required)
  - `ec_score`: number (required)
  - `winner_basis`: array of enums (required)
    - `VISUAL`
    - `AUDIO`
    - `EVIDENCE_COMPLETENESS`
  - `comparison_outcome`: enum (required)
    - `WINNER`
    - `LOSER`
    - `INDISTINGUISHABLE`
    - `UNKNOWN`
  - `notes`: string (optional; must not introduce new claims)

- `descriptive_metadata`: object (optional; explicitly NON-AUTHORITATIVE)
  - may include: cast, synopsis, genres, poster refs, external IDs
  - **Rule:** Must include `source_refs` for each external field; must never be used to decide identity/quality.

- `traceability`: object (required; forensic-grade linkage)
  - `identity_object_id`: string (required)
  - `quality_object_id`: string (required)
  - `dedupe_object_ids`: array of strings (required; may be empty)
  - `mislabeled_object_ids`: array of strings (required; may be empty)
  - `evidence_object_ids`: array of strings (required; all evidence referenced by this entry)
  - `rejected_hypothesis_ids`: array of strings (required; may be empty)
  - `run_id`: string (required)
  - `generated_utc`: string (required; ISO-8601 UTC)

**Hard Rules**
- ArchiveEntry must not be created for unresolved identity states.
- ArchiveEntry must not “patch” or “normalize” upstream results.
- If any required traceability ID is missing, output must hard-fail (not degrade gracefully).

---

### Add: LOCKED UnresolvedItemEntry v1.0 Schema

**Purpose:** List items that cannot be placed into the canonical archive due to unresolved identity and/or blocking conditions. This is not cleanup; it is preserved ambiguity.

**Status:** AUTHORITATIVE FOR OUTPUT SHAPE.

#### UnresolvedItemEntry v1.0 (required fields)

- `schema_version`: `"UnresolvedItemEntry.v1.0"`
- `policy_snapshot_id`: string (required)

- `file_id`: string (required)
- `original_filename`: string (required)
- `path_current`: string (required)

- `stop_state`: enum (required; must match global stop-state algebra)
  - `UNKNOWN`
  - `UNKNOWN_PENDING`
  - `BLOCKED_HUMAN`
  - `CONFLICT`

- `stop_state_reason_codes`: array of enums (required; length ≥ 1)
  - examples (authoritative list should live in PolicySnapshot):
    - `INSUFFICIENT_FINGERPRINT_EVIDENCE`
    - `CONFLICTING_FINGERPRINTS`
    - `MULTIPLE_PLAUSIBLE_IDENTITIES`
    - `MISSING_STREAM_MAP`
    - `PLATFORM_SENSITIVE_PROBE_MISSING`
    - `HUMAN_REVIEW_REQUIRED`
    - `POLICY_BLOCKED`

- `blocking_object_ids`: object (required)
  - `identity_object_ids`: array of strings (required; may be empty)
  - `quality_object_ids`: array of strings (required; may be empty)
  - `dedupe_object_ids`: array of strings (required; may be empty)
  - `evidence_object_ids`: array of strings (required; may be empty)
  - `policy_violation_object_ids`: array of strings (required; may be empty)

- `recommended_next_evidence`: array (optional; advisory only)
  - each item:
    - `probe_id`: string
    - `rationale`: string
    - `expected_evidence_type`: string

**Hard Rules**
- Must never rename unresolved items.
- Must preserve original filename and current path verbatim.
- Must be generated deterministically from upstream stop-state outputs.

---

### Add: NamingProposal Must Go Through Safety (Subsystem 5)

**Rule (NON-NEGOTIABLE):** Any rename/move operation is an **action** and therefore may only occur via Subsystem 5.

#### Required Workflow
1. Subsystem 6 produces a `NamingProposal` object (dry-run only).
2. The `NamingProposal` is emitted as a plan artifact.
3. Subsystem 5 evaluates the plan under Safety + Approval rules.
4. Only after approval may any filesystem change be executed (by the execution actor defined by Subsystem 5).

#### NamingProposal (minimum requirements)
- Must include:
  - `policy_snapshot_id`
  - `run_id`
  - `proposal_id`
  - list of file operations (rename/move), each with:
    - `file_id`
    - `path_current`
    - `path_proposed`
    - `operation_type` ∈ {`RENAME`, `MOVE`, `RENAME_AND_MOVE`}
    - `justification_refs` (traceability IDs; no free-text justification without IDs)
- Must be reproducible:
  - same resolved identities + same policy snapshot → identical proposal.

**Hard Prohibitions**
- Subsystem 6 must never directly execute renames/moves.
- Subsystem 6 must never perform “auto-fixes” even if unambiguous.
- If approval is denied or incomplete, Subsystem 6 must only output the proposal and halt.

---

If you want the next tightening step inside Subsystem 6, the highest-leverage addition is to **lock the canonical file role selection rules** (how Subsystem 6 chooses which file(s) get `PRIMARY_VIDEO`, when multiple exist) so that the ArchiveEntry is fully deterministic and never “implied” by UI/ordering.

---

## Original message 9b653c1c-3520-41ec-8de7-fb9211c23b42

Acknowledged. Below is a **LOCKED patch** suitable for direct inclusion in **Subsystem 6 (Archive & Catalog Generator)**. This tightens authority boundaries and provenance guarantees without introducing new interpretive surface area.

---

## Subsystem 6 Patch (Archive & Catalog Generator)

### Add: Descriptive-Only Consumption Rule (LOCKED)

**Purpose:** Enforce strict authority boundaries when consuming outputs from Subsystem 3 (Quality Assessment PQ / EC).

#### Authority Interpretation Rules

Subsystem 6 MUST treat Subsystem 3 outputs as:

- **AUTHORITATIVE** for:
  - playback quality ranking **within an already RESOLVED identity scope**
  - winner/loser/indistinguishable outcomes between files of the same identity
  - PQ / EC values exactly as emitted

- **NON-AUTHORITATIVE** for:
  - identity inference or confirmation
  - title, year, cut, edition, or any descriptive fields
  - catalog metadata enrichment decisions

#### Hard Prohibitions

Subsystem 6 MUST NOT:

- infer or derive **identity fields** from PQ, EC, or comparison outcomes
- reinterpret, normalize, or “smooth” PQ / EC values
- alter, re-weight, or contextualize PQ / EC using:
  - metadata
  - online information
  - catalog enrichment results
- resolve ambiguity by preference for higher quality files
- collapse identity distinctions due to quality similarity

**Invariant:**  
Quality ranking is **downstream-only** and **identity-blind**.  
Identity resolution must already be complete and locked before PQ / EC is consumed.

---

### Add: Catalog Provenance Requirements (LOCKED)

**Purpose:** Ensure every catalog and archive output is fully traceable, reviewable, and reproducible under audit.

#### Mandatory Provenance Fields (All Catalog Entries)

Every catalog entry (resolved or unresolved) MUST retain:

- `identity_id`  
  - stable resolved identity reference  
  - required for resolved entries  
  - must be absent or explicitly null for unresolved catalog states

- `policy_snapshot_id`  
  - exact snapshot used for:
    - quality ranking
    - comparison logic
    - tie-breaking rules  
  - mismatched or missing snapshot IDs are a hard error

- `winner_file_id` (if any)  
  - required when Subsystem 3 emits `WINNER`
  - must reference a file present in `canonical_files`
  - must be omitted when outcome is not `WINNER`

- `quality_outcome_flags`  
  - surfaced verbatim from Subsystem 3:
    - `UNKNOWN`
    - `INDISTINGUISHABLE`
  - must not be hidden, downgraded, or reclassified

#### Unresolved Catalog State Handling

If Subsystem 3 reports:

- `UNKNOWN`
- `INDISTINGUISHABLE`

Subsystem 6 MUST:

- surface the entry as an **unresolved catalog state**
- prevent canonical archive finalization for that identity
- exclude the entry from:
  - final canonical archive lists
  - naming proposals
- preserve all traceability and stop-state explanations

#### Determinism & Audit Rules

- Same inputs + same `policy_snapshot_id` → identical catalog outputs
- Provenance fields are immutable once emitted
- Any catalog regeneration under a new policy snapshot must:
  - generate new catalog artifacts
  - never overwrite prior results

---

### Summary of Effect

This patch guarantees that Subsystem 6:

- **cannot back-propagate quality into identity**
- **cannot launder uncertainty through catalog polish**
- **cannot obscure policy or decision lineage**
- **cannot silently “decide” winners when upstream abstains**

Catalog output is now a **pure projection** of upstream truth and quality — nothing more, nothing less.

If you want to continue tightening Subsystem 6, the next logical locks would be:

- canonical file role determinism rules (tie handling)
- multi-file identity packaging semantics (disc/folder abstractions)
- explicit catalog versioning and diff contracts

Proceed when ready.

---

## Original message 7831bd78-983b-49c1-a087-d0df40ea4cc1

Acknowledged. Below is the **Subsystem 6 patch text** that imports those hardened requirements into the Archive & Catalog Generator, aligning it with Subsystems 1–3 (EvidenceSnapshot, evidence/file separation, compatibility gating, and structured citations).

---

## Subsystem 6 Patch (Archive & Catalog Generator)

### Add: EvidenceSnapshot Binding for Durable Catalog Outputs (LOCKED)

**Purpose:** Ensure every durable catalog assertion (identity, cut, quality) is bound to an immutable evidence set.

#### Binding Requirement

For any catalog entry that **asserts** any of the following:

- identity fields (title / year)
- cut / edition
- quality outcome (winner / loser / PQ / EC summary)

Subsystem 6 MUST include:

- `evidence_snapshot_id` (required)
- `policy_snapshot_id` (required; must match the EvidenceSnapshot)
- `evidence_ids[]` MAY be included redundantly, but if present:
  - must be canonical-sorted
  - must be a subset of the snapshot’s evidence set

**Hard Rule:**  
If `evidence_snapshot_id` is missing or cannot be resolved/validated, the entry MUST be emitted as **UNRESOLVED/BLOCKED** (no canonical archive placement, no naming proposal eligibility).

---

### Add: Stable Reference Rule — file_id vs evidence_id (LOCKED)

**Purpose:** Prevent unstable or ambiguous references in catalog outputs.

Subsystem 6 MUST:

- reference **files** only by `file_id`
- reference **evidence** only by `evidence_id`
- reference **snapshots** only by `evidence_snapshot_id`

Subsystem 6 MUST NOT:

- use filesystem paths as primary identifiers (paths are observational only)
- embed raw hashes in place of IDs unless those hashes are already represented as EvidenceObjects with `evidence_id`
- mix file identifiers and evidence identifiers in the same field

**Guidance:**  
Paths may appear only as `path_current` (display) and must never be used for matching, dedupe, or identity inference.

---

### Add: Compatibility Gate — Unsupported Evidence Version (LOCKED)

**Purpose:** Ensure schema evolution cannot silently corrupt catalog outputs.

Subsystem 6 MUST enforce:

- EvidenceObject schema compatibility checks (e.g., EvidenceObject version / extractor version / policy schema version)
- If any required referenced object is:
  - missing,
  - unreadable,
  - incompatible,
  - or unknown version,

Then Subsystem 6 MUST:

- mark the catalog entry as `UNRESOLVED` or `BLOCKED_HUMAN` (per policy)
- include `stop_state_reason_codes` indicating `UNSUPPORTED_EVIDENCE_VERSION` (or policy-defined equivalent)
- include `blocking_object_ids` listing:
  - the incompatible evidence object IDs
  - the incompatible upstream object IDs (identity/quality/dedupe) if applicable

**Hard Rule:**  
Subsystem 6 MUST NOT “best-effort” generate a resolved entry if compatibility is not provably satisfied.

---

### Add: No Raw Excerpts — Structured Citations Only (LOCKED)

**Purpose:** Make catalog outputs defensible, auditable, and free of unverifiable narrative leakage.

Subsystem 6 MUST cite decisions using **structured references only**:

- `evidence_snapshot_id`
- `evidence_id`
- `probe_id`
- (optional) `claim_type` or `object_id` references as defined by upstream schemas

Subsystem 6 MUST NOT:

- embed raw media excerpts
- embed log excerpts
- embed extracted textual fragments from tools
- paraphrase tool output in a way that creates uncited claims

**Catalog Citation Format (minimum):**
- Each asserted field group (identity / cut / winner selection / PQ / EC) MUST include a citation block referencing:
  - snapshot + evidence IDs + probe IDs that support that assertion

If an assertion cannot be supported with structured citations, it MUST NOT be asserted and the entry MUST degrade to unresolved.

---

### Operational Consequence (Required)

Because Subsystem 6 outputs are **durable**, the following are mandatory:

- All resolved catalog entries are **evidence-bound** (snapshot)
- All resolved catalog entries are **compatibility-verified**
- All resolved catalog entries are **structured-cited**
- Otherwise: **UNRESOLVED/BLOCKED**, never silently “mostly complete”

---

If you want the next lock, the best continuation is to define a **CatalogEntry stop-state algebra** explicitly (mirroring Subsystem 2/3): i.e., the only allowed catalog states and the precise rule for when `UNKNOWN`/`INDISTINGUISHABLE` forces the identity back into the unresolved catalog list.