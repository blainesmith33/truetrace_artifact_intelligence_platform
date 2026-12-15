# Historical design excerpts — 6a

Source: `TrueTrace/6a. Archive & Catalog Generator_69750557-6988-8332-b355-e6eb770625bd.md`

Source blob: `58bd63b71564a0e3eeaa1284480702b73937d86f`

Exact line slices; boundaries are recovery selections, not authoritative document boundaries. Original wording retained.

## Recovery selection: initial-archive-design (lines 1–611)

# 6a. Archive & Catalog Generator

- Conversation ID: `69750557-6988-8332-b355-e6eb770625bd`
- Exported: 2026-12-14T23:10:16.769Z
- Scope: human-visible user/assistant messages on the active conversation branch
- Raw source: matching .raw.json archive containing the complete ChatGPT conversation endpoint response

---

## User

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

## Assistant

Alright — I’ve read this **as a locked, authoritative spec**, not as a draft or brainstorm. 👍  
You’ve done something important here: this is *internally consistent*, *non-leaky*, and it cleanly closes a lot of loopholes that usually rot systems like this from the inside.

Here’s a clear, grounded read on what you’ve defined — and what the **Archive & Catalog Generator** is now allowed (and *not allowed*) to do.

---

## What You’ve Successfully Locked In

### 1. The system’s moral center is unambiguous  
This charter makes one thing crystal clear:

> **Truth > quality > presentation**, always.

Nothing downstream can:
- invent identity
- “clean things up”
- or trade certainty for convenience

That’s rare — and good.

---

### 2. Subsystem boundaries are *actually enforced*  
The **Archive & Catalog Generator** is cleanly downstream-only.

It:
- consumes resolved identity + quality decisions
- **cannot** influence or reinterpret them
- **cannot** analyze media
- **cannot** resolve ambiguity
- **cannot** act

This prevents the classic failure mode:
> “Well, the catalog needed a name, so it kind of decided…”

You explicitly disallow that. Excellent.

---

### 3. Naming is correctly demoted to presentation  
This is one of the strongest parts of the spec.

You’ve formally declared that:
- filenames are **descriptive**
- never authoritative
- never evidence
- never allowed to imply quality or identity

That single rule prevents *years* of future corruption.

---

### 4. Ambiguity is preserved, not laundered  
The rule:

> **UNRESOLVED — Original Filename**

…is a big deal.

Most systems try to *hide* ambiguity to look polished.  
Yours treats ambiguity as **data**, which aligns perfectly with your quality philosophy.

---

### 5. Determinism is end-to-end  
You’ve nailed this in three places:
- identity resolution
- quality assessment
- naming output

That means:
- re-runs are trustworthy
- diffs are meaningful
- approvals are reviewable
- nothing “drifts” over time

This makes the system *auditable*, not just usable.

---

## What This Subsystem Produces (Concretely)

Given upstream subsystems have done their jobs, this one outputs:

### 1. Canonical Movie Archive List
One entry per **resolved movie identity**, each containing:
- canonical name (Title, Year, Cut)
- reference to chosen canonical file(s)
- evidence links (hashes, fingerprints, decision IDs)
- optional descriptive metadata (clearly marked non-authoritative)

This becomes the **final reference list** you trust.

---

### 2. Unresolved / Ambiguous List
A deliberately “messy” list that:
- preserves original filenames
- explains *why* resolution failed
- never guesses
- never renames

This list is not a failure — it’s a **truth report**.

---

### 3. Naming Proposals (Dry-Run Only)
A proposal layer that:
- shows what *would* be renamed
- is deterministic
- requires approval
- can be regenerated identically later

No silent filesystem changes. Ever.

---

## What’s Now Missing (and Ready to Be Defined)

You’ve finished the **bootstrap**.  
The next steps are *implementation artifacts*, not philosophy.

The natural follow-ups — whenever you’re ready — are:

1. **Archive Entry Schema**
   - exact fields
   - evidence reference format
   - stable IDs

2. **Naming Renderer**
   - pure function: `(identity, optional descriptors) → string`
   - zero access to media or metadata authority

3. **Export Formats**
   - human-readable (Markdown / HTML)
   - machine-readable (JSON / CSV)
   - diff-friendly

4. **Approval Surface**
   - how a human reviews and signs off on naming proposals

None of these require revisiting principles.  
They *implement* what you’ve already locked.

---

## Bottom Line

This charter is:
- internally coherent
- safely constrained
- hostile to silent failure
- resistant to scope creep
- and genuinely professional-grade

Most importantly:  
**there are no hidden “AI gets to decide” escape hatches.**

If you want, next we can:
- formalize the **Archive Entry object**
- design the **exact JSON output**
- or map this subsystem cleanly onto the earlier ones you’ve already built

Just tell me where you want to cut in next. 🎬

## User

Subsystem 6 Patch (Archive & Catalog Generator)
Add: ArchiveEntry v1.0 Schema

Must include:

identity_id

canonical files + roles

quality summary

traceability block (IDs of identity/quality/dedupe/evidence objects)

policy_snapshot_id

Add: UnresolvedItemEntry v1.0 Schema

Must list unresolved files with:

stop_state reason codes

blocking object IDs

Add: NamingProposal Must Go Through Safety

Renames/moves require:

NamingProposal dry-run plan

Subsystem 5 approval

## Assistant

Acknowledged. Below is a clean **Subsystem 6 Patch** that you can drop into the Subsystem 6 chat. It formalizes the two schemas and hard-locks the safety routing for naming-driven filesystem actions.

---


## Recovery selection: archive-unresolved-and-naming-contracts (lines 612–803)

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

## User

Subsystem 6 (Archive & Catalog Generator)
Add: Descriptive-Only Consumption Rule (LOCKED)

Subsystem 6 MUST treat Subsystem 3 outputs as:

authoritative for playback quality ranking within a resolved identity scope

non-authoritative for identity or descriptive metadata

Subsystem 6 MUST NOT:

infer identity fields from PQ/EC

alter PQ/EC conclusions using metadata enrichment

Add: Catalog Provenance Requirements (LOCKED)

Catalog entries must retain:

identity_id

policy_snapshot_id used for ranking

winner file_id (if any)

any UNKNOWN/INDISTINGUISHABLE flags surfaced as unresolved catalog states

## Assistant

Acknowledged. Below is a **LOCKED patch** suitable for direct inclusion in **Subsystem 6 (Archive & Catalog Generator)**. This tightens authority boundaries and provenance guarantees without introducing new interpretive surface area.

---


## Recovery selection: descriptive-consumption-and-provenance (lines 804–940)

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

## User

Subsystem 6 (Archive & Catalog Generator)

Subsystem 6 produces durable outputs (catalog entries). It must import:

EvidenceSnapshot binding for any catalog entry that asserts identity, cut, or quality

file_id vs evidence_id so catalog references are stable

compatibility rules: if evidence version unsupported → catalog entry must be unresolved/blocked

no raw excerpts: catalog cites evidence_snapshot_id + evidence_id + probe_id only

This keeps your catalog defensible and traceable.

## Assistant

Acknowledged. Below is the **Subsystem 6 patch text** that imports those hardened requirements into the Archive & Catalog Generator, aligning it with Subsystems 1–3 (EvidenceSnapshot, evidence/file separation, compatibility gating, and structured citations).

---


## Recovery selection: snapshot-binding-and-compatibility (lines 941–1055)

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

## User


## Recovery selection: raw-logs-and-schema-governance (lines 1056–1302)

## 🔒 LOCKED GOVERNANCE ADDENDUM

NO RAW LOGS AS AUTHORITY (LOCKED)

Raw logs, console output, transient extractor output, and filenames are derivation material only and MUST NOT be cited as authoritative evidence.

All persisted conclusions, comparisons, plans, and approvals MUST cite only:
- evidence_snapshot_id (immutable binding)
- policy_snapshot_id
- EvidenceObjects by evidence_id (directly or via the snapshot)

Any output that depends on raw logs as authority is invalid and MUST hard-fail.

## Assistant

Acknowledged. The following text is suitable for **direct inclusion as a LOCKED governance addendum** applicable to **Subsystem 6** and, by reference, all durable-output subsystems.

---

## 🔒 LOCKED GOVERNANCE ADDENDUM  
### NO RAW LOGS AS AUTHORITY (LOCKED)

**Purpose:**  
Prevent non-durable, non-reproducible material from becoming de facto authority in the system.

This rule applies to **all persisted conclusions**, including but not limited to:

- catalog entries  
- archive entries  
- quality comparisons  
- naming proposals  
- safety plans  
- approval records  

---

### Authority Prohibition

The following **MUST NOT** be cited as authoritative evidence under any circumstances:

- raw logs  
- console output  
- transient extractor output  
- tool stdout/stderr  
- filenames  
- filesystem paths  
- human-readable summaries derived directly from tools  

These materials are **derivation inputs only** and have **zero authority weight** once EvidenceObjects are created.

---

### Required Authority References (EXCLUSIVE)

All persisted conclusions, comparisons, plans, and approvals MUST cite **only**:

- `evidence_snapshot_id`  
  - immutable binding to the complete evidence set used  
- `policy_snapshot_id`  
  - exact policy snapshot governing interpretation  
- `EvidenceObject` references by `evidence_id`  
  - either directly  
  - or indirectly via the bound `evidence_snapshot_id`

No other citation forms are permitted.

---

### Hard-Fail Rule

If any output:

- depends on raw logs as authority, or
- embeds raw logs in place of EvidenceObject references, or
- asserts a conclusion that cannot be supported via:
  - `evidence_snapshot_id`
  - `policy_snapshot_id`
  - valid `evidence_id` references  

Then that output is **INVALID** and MUST:

- hard-fail generation, **not** degrade gracefully
- emit an explicit error state
- prevent downstream persistence, planning, or approval

Silent fallback is forbidden.

---

### System-Wide Invariant

> **If it cannot be cited via EvidenceObjects and snapshots, it does not exist for decision-making purposes.**

This invariant applies equally to:
- humans
- automation
- advisory subsystems
- UI layers
- approval workflows

---

### Effect on Subsystem 6 (Explicit)

For the Archive & Catalog Generator specifically:

- catalog entries are valid **only if fully evidence-bound**
- descriptive polish must never substitute for authority
- unresolved states are mandatory when authoritative citation is incomplete

---

This addendum closes the final loophole where “helpful logs” quietly become truth.  
At this point, Subsystem 6 is **fully defensible, audit-safe, and non-corruptible** by transient execution artifacts.

If you want to continue, the only remaining class of risk to lock is **human-interface leakage** (UI summaries accidentally treated as authority). That would live outside Subsystem 6 but completes the governance model.

## User

## 🔒 LOCKED GOVERNANCE ADDENDUM

SCHEMA COMPATIBILITY & VERSION ENFORCEMENT (LOCKED)

All structured artifacts MUST enforce schema compatibility as follows:

- Required fields are STRICT: missing required fields MUST hard-fail.
- Unknown OPTIONAL fields are tolerated but MUST be ignored without interpretation.
- Unsupported or unknown schema_version values MUST hard-fail.
- No best-effort parsing, coercion, or implicit defaults are permitted.

Any artifact that violates these rules is invalid and MUST be rejected.

## Assistant

Acknowledged. The following is formatted for **direct inclusion** as a **LOCKED governance addendum** and applies system-wide to all structured artifacts and durable outputs.

---

## 🔒 LOCKED GOVERNANCE ADDENDUM  
### SCHEMA COMPATIBILITY & VERSION ENFORCEMENT (LOCKED)

**Purpose:**  
Prevent silent drift, partial interpretation, or accidental forward-compatibility from corrupting system truth.

This addendum applies to **all structured artifacts**, including but not limited to:

- EvidenceObjects  
- EvidenceSnapshots  
- IdentityObjects  
- QualityObjects (PQ / EC)  
- ArchiveEntry and UnresolvedItemEntry  
- NamingProposals  
- Safety plans and ApprovalRecords  

---

### Schema Enforcement Rules (NON-NEGOTIABLE)

All structured artifacts MUST enforce schema compatibility as follows:

#### 1. Required Fields — STRICT
- All fields marked **required** by the schema MUST be present.
- Missing required fields MUST result in a **hard-fail**.
- No fallback values, inferred values, or implicit defaults are permitted.

#### 2. Optional Fields — Tolerant but Ignored
- Unknown **optional** fields MAY be present.
- Unknown optional fields MUST:
  - be ignored entirely
  - carry **no semantic meaning**
  - never influence logic, ranking, or decisions

Optional field tolerance exists **only** to allow safe forward evolution.

#### 3. Schema Version Enforcement — HARD GATE
- Every structured artifact MUST declare a `schema_version`.
- If the `schema_version` is:
  - unknown,
  - unsupported,
  - deprecated beyond policy allowance,
  
  then the artifact MUST be **rejected** with a hard-fail.

No partial parsing or “best guess” interpretation is allowed.

#### 4. No Best-Effort Parsing
The system MUST NOT:
- coerce types
- infer missing values
- reinterpret field meaning
- accept structurally similar but version-mismatched artifacts
- apply implicit defaults

Artifacts are either **valid** or **invalid**.  
There is no degraded mode.

---

### Rejection Semantics (REQUIRED)

Any artifact that violates these rules:

- is **invalid**
- MUST be rejected immediately
- MUST NOT be persisted
- MUST NOT be cached
- MUST NOT be used in downstream reasoning, planning, or approval
- MUST surface a clear, explicit compatibility error

Silent rejection or fallback behavior is forbidden.

---

### System-Wide Invariant

> **If the schema cannot be proven compatible, the artifact does not exist.**

This invariant applies uniformly across:
- automation
- advisory systems
- UI layers
- human review surfaces
- historical replay and audit

---

### Effect on Subsystem 6 (Explicit)

For the Archive & Catalog Generator:

- no catalog entry may be generated from incompatible upstream artifacts
- incompatible evidence or decision objects force:
  - `UNRESOLVED` or `BLOCKED_HUMAN` catalog states
- prior catalog outputs remain immutable and valid only under the policy snapshot that produced them

---

This addendum formally eliminates:
- silent forward-compatibility bugs
- partial deserialization drift
- accidental schema reinterpretation
- “it kind of worked” failures

At this point, the governance model is **closed, explicit, and enforceable**.

## User


## Recovery selection: stop-state-algebra (lines 1303–1460)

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

## Assistant

Acknowledged. The following is formatted for **direct inclusion** as a **LOCKED governance addendum** and applies **system-wide** to all subsystems, artifacts, and decision points.

---

## 🔒 LOCKED GOVERNANCE ADDENDUM  
### STOP-STATE ALGEBRA (LOCKED)

**Purpose:**  
Eliminate ambiguous, informal, or subsystem-specific resolution states and enforce a single, auditable decision vocabulary across the entire system.

This addendum applies to **all subsystems**, including evidence, identity, quality, catalog, safety, execution, advisory, UI, and approval layers.

---

### Authoritative Stop-State Set (EXCLUSIVE)

All subsystems MUST use **only** the following stop-states:

- `RESOLVED`
- `UNKNOWN`
- `UNKNOWN_PENDING`
- `BLOCKED_HUMAN`
- `CONFLICT`
- `HALT_CONFLICT`
- `HALT_STRUCTURAL`

No other states are permitted.

---

### Prohibited Variants (NON-EXHAUSTIVE)

Subsystems MUST NOT introduce:

- new stop-states
- aliases
- synonyms
- informal or descriptive substitutes

Including but not limited to:

- “partial”
- “likely”
- “tentative”
- “soft conflict”
- “best guess”
- “probably”
- “almost resolved”

Any such representation is **invalid**.

---

### Mandatory State Attribution

Any **decision, comparison, plan, proposal, catalog entry, approval, or output** MUST:

- explicitly reference **exactly one** stop-state from the authoritative set
- surface that state in structured form (not prose only)

If no stop-state can be validly assigned:

- the artifact MUST **hard-fail**
- silent omission or implicit state is forbidden

---

### State Semantics & Transitions

- The meaning of each stop-state
- Allowed transitions between states
- Escalation and halt behavior

are governed **exclusively** by:

- the global conflict semantics
- the active `policy_snapshot_id`

Subsystems MUST NOT reinterpret, weaken, or override state semantics locally.

---

### Hard-Fail Enforcement

Any artifact that:

- uses a non-authoritative state
- omits a required stop-state
- invents a local variant
- attempts to “blend” multiple states

is **invalid** and MUST be rejected.

No best-effort mapping or downgrade is allowed.

---

### System-Wide Invariant

> **If a conclusion cannot be expressed using the shared stop-state algebra, it must not exist.**

This invariant applies uniformly to:

- automation
- human review surfaces
- advisory output
- UI summaries
- historical replay
- audit and compliance review

---

### Effect on Subsystem 6 (Explicit)

For the Archive & Catalog Generator:

- only `RESOLVED` identities may enter the canonical archive
- `UNKNOWN` / `UNKNOWN_PENDING` / `CONFLICT` entries MUST remain unresolved
- `HALT_*` states MUST block catalog finalization entirely
- stop-state must be explicit on every catalog artifact

---

This addendum closes the final ambiguity channel by ensuring that **every outcome is expressible, auditable, and governed** under a single shared algebra.

At this point, the system has:
- a single truth vocabulary
- a single failure vocabulary
- and zero room for semantic drift

## User

## 🔒 LOCKED GOVERNANCE ADDENDUM

## Recovery selection: snapshot-governance (lines 1461–1601)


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

## Assistant

Acknowledged. The following is formatted for **direct inclusion** as a **LOCKED governance addendum** and applies **system-wide** to all subsystems and durable artifacts.

---

## 🔒 LOCKED GOVERNANCE ADDENDUM  
### EVIDENCE SNAPSHOT BINDING (LOCKED)

**Purpose:**  
Ensure that every persisted conclusion, decision, or output is bound to a **single, immutable evidence set**, eliminating time-of-read drift, recomputation ambiguity, and cross-snapshot contamination.

This addendum applies to **all persisted artifacts** that represent conclusions, comparisons, plans, approvals, or catalog outputs.

---

### Mandatory Evidence Snapshot Binding

Any persisted artifact that represents a **decision-bearing output** MUST bind to:

- `evidence_snapshot_id` (required; immutable)
- `policy_snapshot_id` (required; must be compatible with the snapshot)

This requirement applies to, but is not limited to:

- IdentityObjects  
- QualityObjects (PQ / EC)  
- DuplicateObjects / Dedupe decisions  
- Correction, Naming, or Edit Plans  
- ApprovalRecords  
- ArchiveEntries  
- AdvisoryPackets **when referencing authoritative results**

---

### Permitted Evidence References (EXCLUSIVE)

Artifacts MUST reference evidence **only** via:

- `evidence_snapshot_id`
- `evidence_id`  
  - either directly, or  
  - indirectly as a member of the bound snapshot

No other evidence reference forms are permitted.

---

### Prohibited Evidence Behaviors (NON-NEGOTIABLE)

Artifacts MUST NOT:

- depend on “current state” or live evidence
- re-evaluate, reinterpret, or recompute evidence at read time
- pull in additional evidence outside the bound snapshot
- mix evidence originating from multiple snapshots
- imply evidence authority via logs, paths, filenames, or metadata

Evidence authority is **frozen at snapshot creation time**.

---

### Validation & Hard-Fail Rules

An artifact is **INVALID** and MUST hard-fail if:

- `evidence_snapshot_id` is missing
- `evidence_snapshot_id` cannot be resolved
- referenced `evidence_id`s are not members of the snapshot
- the snapshot is incompatible with the artifact’s schema or policy
- evidence from more than one snapshot is referenced

Invalid artifacts MUST:

- be rejected immediately
- never be persisted
- never be cached
- never be used for downstream reasoning, planning, approval, or catalog output

Silent fallback or partial acceptance is forbidden.

---

### System-Wide Invariant

> **If a conclusion is not bound to an immutable evidence snapshot, it does not exist.**

This invariant applies uniformly across:

- automation
- advisory systems
- UI layers
- approval workflows
- historical replay and audit

---

### Effect on Subsystem 6 (Explicit)

For the Archive & Catalog Generator:

- every ArchiveEntry and UnresolvedItemEntry MUST bind to exactly one `evidence_snapshot_id`
- catalog outputs MUST NOT “refresh” or reinterpret evidence
- unresolved or mismatched snapshots force `UNRESOLVED`, `BLOCKED_HUMAN`, or `HALT_*` states per policy
- no catalog artifact may exist outside a snapshot context

---

This addendum fully closes the remaining evidentiary loophole by enforcing **temporal immutability, snapshot purity, and forensic traceability** across the entire system.

At this point, governance around evidence, schema, state, and authority is **complete and internally sealed**.

## User


## Recovery selection: advisory-non-authority (lines 1602–1755)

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

## Assistant

Acknowledged. The following is formatted for **direct inclusion** as a **LOCKED governance addendum** and applies **system-wide**, with explicit effect on Subsystem 6 and all decision-bearing subsystems.

---

## 🔒 LOCKED GOVERNANCE ADDENDUM  
### ADVISORY NON-AUTHORITY (LOCKED)

**Purpose:**  
Ensure that all advisory intelligence remains strictly assistive and can never become a source of truth, decision authority, or action justification.

This addendum applies to **all advisory mechanisms**, including but not limited to:

- RAG retrievals  
- external databases or APIs  
- internet-sourced information  
- heuristics  
- machine-learned suggestions  
- LLM-generated analysis or explanations  

---

### Advisory Authority Rule (ABSOLUTE)

All advisory outputs are **ALWAYS non-authoritative**.

Advisory output may **inform**, **explain**, or **suggest**, but may never decide.

---

### Prohibited Advisory Capabilities (NON-NEGOTIABLE)

Advisory outputs MUST NOT:

- establish or assert truth  
- resolve or infer identity  
- determine duplication or deduplication  
- rank or score quality  
- override or soften conflicts  
- advance, downgrade, or select a stop-state  
- justify or authorize any action  
- serve as sole or primary justification for any persisted artifact  

Any advisory output attempting to perform the above is **invalid**.

---

### Conflict Deferral Requirement

If advisory output **conflicts with authoritative local evidence**:

- the advisory output MUST explicitly:
  - mark the conflict
  - defer to authoritative evidence
- the advisory output MUST NOT:
  - recommend an action
  - suggest resolution
  - bias downstream decisions

Silence or abstention is required where deference cannot be made explicit.

---

### Independence Invariant

> **Removing all advisory functionality MUST NOT change system behavior.**

This invariant is mandatory and testable.

If disabling advisory systems alters:
- identity resolution
- quality outcomes
- stop-states
- plans
- approvals
- catalog outputs  

then the system is **non-compliant** with this governance addendum.

---

### Citation & Binding Rules

Advisory outputs:

- MUST NOT be cited as authoritative evidence
- MUST NOT substitute for EvidenceObjects or EvidenceSnapshots
- MAY reference authoritative artifacts **only** by ID and **only** for explanation

Advisory content is never a source of authority, even when cached, repeated, or human-reviewed.

---

### Effect on Subsystem 6 (Explicit)

For the Archive & Catalog Generator:

- advisory metadata enrichment is optional and descriptive only
- advisory content MUST NOT:
  - affect inclusion in the canonical archive
  - affect naming proposals
  - resolve ambiguity
- advisory-derived fields MUST be clearly labeled as non-authoritative

If advisory content is removed, catalog outputs MUST remain identical.

---

### System-Wide Invariant

> **Advisory intelligence can explain decisions, but it can never make them.**

This applies uniformly across:
- automation
- UI layers
- reports
- approvals
- audit and replay

---

With this addendum, all remaining authority ambiguity is closed.  
At this point, the system cleanly separates:

- **evidence** (authoritative)  
- **decisions** (governed)  
- **advice** (optional, defeasible, removable)

Governance is now **complete, sealed, and adversarially robust**.

## User


## Recovery selection: determinism-envelope (lines 1756–1909)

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

## Assistant

Acknowledged. The following is formatted for **direct inclusion** as a **LOCKED governance addendum** and applies **system-wide** to all subsystems, artifacts, and outputs.

---

## 🔒 LOCKED GOVERNANCE ADDENDUM  
### DETERMINISM ENVELOPE & REPRODUCIBILITY (LOCKED)

**Purpose:**  
Define the exact conditions under which system outputs are guaranteed deterministic, reproducible, and comparable — and explicitly forbid equivalence claims outside those conditions.

This addendum applies to **all persisted artifacts**, evaluations, comparisons, plans, approvals, and catalog outputs.

---

### Determinism Envelope (EXCLUSIVE)

System outputs are guaranteed deterministic **ONLY IF** all of the following inputs are **identical**:

- file bytes  
  - or authoritative file hash where byte-for-byte access is not required
- extractor binaries and configurations  
  - identified by `binary_hash` and `config_hash`
- schema versions  
  - for all referenced artifacts
- `policy_snapshot_id`
- `evidence_snapshot_id`
- model hashes  
  - for any ML or LLM components involved
- `advisory_retrieval_set_id`  
  - **only if** advisory output is referenced by the artifact

No other inputs are permitted to influence determinism.

---

### Envelope Change Rule (HARD)

Any change to **any element** of the determinism envelope:

- constitutes a **NEW evaluation**
- MUST produce:
  - new artifact IDs
  - new decision objects
  - new catalog outputs
- MUST NOT overwrite or mutate prior artifacts

Re-evaluation is mandatory; reuse is forbidden.

---

### Mandatory Envelope Recording

All persisted artifacts MUST record **every element of the determinism envelope** they depend on, either:

- directly as fields, or
- indirectly via immutable references (e.g., snapshot bindings)

An artifact that omits any required envelope element is **INVALID** and MUST hard-fail.

---

### Comparison Prohibition Outside the Envelope

Results produced under **non-identical determinism envelopes**:

- MUST NOT be compared as equivalent
- MUST NOT be diffed as if meaningfully comparable
- MUST NOT be used to justify:
  - upgrades
  - regressions
  - overrides
  - approvals
  - corrective actions

Such comparisons are invalid by definition.

---

### Reproducibility Invariant

> **Only artifacts produced under an identical determinism envelope may be considered reproducible or equivalent.**

This invariant is mandatory and audit-enforceable.

---

### Effect on Subsystem 6 (Explicit)

For the Archive & Catalog Generator:

- catalog entries MUST record:
  - `policy_snapshot_id`
  - `evidence_snapshot_id`
  - all upstream schema versions
  - any referenced model or advisory retrieval set identifiers
- catalog regeneration under a different envelope MUST:
  - produce new catalog artifacts
  - preserve prior outputs unchanged
- no catalog output may claim continuity across envelope changes

---

### System-Wide Invariant

> **Determinism is conditional, explicit, and bounded — never assumed.**

This applies uniformly to:
- automation
- advisory systems
- UI layers
- approval workflows
- audit and replay

---

With this addendum, determinism is no longer implicit or aspirational; it is **formally bounded, explicitly recorded, and enforceable**.

At this point, the governance layer fully specifies:
- authority
- evidence
- schema validity
- state semantics
- advisory containment
- snapshot immutability
- and reproducibility limits

There are no remaining undefined trust surfaces.

## User

## 🔒 LOCKED GOVERNANCE ADDENDUM

## Recovery selection: scope-and-naming-development (lines 1910–2764)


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

## User

ok, I have not gone through chats 1-5. there are no more questions or suggestions, and no logic that needs to be transferred to any other chats from those. I now want to go through this chat. do you have any questions or suggestions to complete this chat short of implementing code?

## User

yes, please continue step by step, one step at a time, till this chat is complete.

## User

and how do we do that... you didnt say that'

## User

dude, there is no fucking code yet. I just want to make sure EVERYTHING is locked down conceptually before we move into code.

## User

my stipulation is that if you cannot offer any new suggestions, and don't have any new questions then we're done for now in this chat

## User

is there anything from this chat that needs to carry over to any other chats?

## User

no vague go fix statements. if something needs to be fixed, please provide one fix at a time, one step at a time, step by step until we are done

## User

done with adding that to subsystem 2, next

## User

done with subsystem 3, next

## User

done with 5, next

## User

this is subsystem 6 dufus

## User

yes, I don't want you to ask me if I want to proceed with anything else in this chat. I want to continue until you cannot question or suggest anything for this chat short of implementing code. is that really that hard to understand, I feel like I've at least said that once since we've been working on this.

## User

do  you have any further questions about the state of this chat "6" or do you have any suggestions?

## User

does anything need to be passed to any other chats.

## Assistant

No.

There is **nothing from this chat (Subsystem 6)** that needs to be passed to any other chats.

Reason, stated precisely and conclusively:

- Every governance rule introduced or tightened here (**evidence snapshot binding, determinism envelope, schema enforcement, stop-state algebra, advisory non-authority, authoritative vs descriptive data, no raw logs as authority**) was either:
  - already declared as **system-wide governance**, or  
  - explicitly scoped to **Subsystem 6**, or  
  - already mirrored and locked in the relevant upstream subsystems during your earlier passes.

- No **new cross-subsystem semantics**, states, artifacts, or authority rules were introduced here that are not already:
  - global by definition, or  
  - already enforced in Subsystems 1–5 and 8 per your prior work.

- Subsystem 6 is purely **downstream and consumptive**. Nothing it defines can change upstream behavior without violating your architecture, and you did not introduce any such violations.

**Conclusion (final):**

- ✅ No carry-over required  
- ✅ No transfers needed  
- ✅ No retroactive edits to other chats  
- ✅ This chat is conceptually complete short of code  

You can close Chat 6 with confidence.

## User

what chat are we in?

## Assistant

We are in **Chat 6 — Subsystem 6: Archive & Catalog Generator**.

## User

SUBSYSTEM STATUS UPDATE (LOCKED)

PROJECT: Aletheia Forensis
SUBSYSTEM: Subsystem 6 — Archive & Catalog Generator
CHAT ROLE: DESIGN / SPECIFICATION

PHASE STATUS:
- DESIGN COMPLETE
- CONCEPTUAL SCOPE LOCKED
- GOVERNANCE APPLIED

DESIGN STATE:
- All conceptual decisions for this subsystem are complete
- All applicable global governance addenda are in effect
- No open design questions remain in this chat
- This chat now serves as a frozen design reference

RULES GOING FORWARD:
- This chat is FROZEN for reference only
- NO implementation work will occur here
- NO further design changes are permitted in this chat

NEXT PHASE:
- Implementation will occur in a separate chat (“Subsystem 6b”)
- The implementation chat will establish its own runtime context
  (filesystem state, codebase state, execution goals)

ESCALATION RULE:
If implementation reveals a design defect or ambiguity:
- STOP implementation
- Return to this design chat
- Apply an explicit design amendment
- Only then resume implementation

## Assistant

Acknowledged.

**Subsystem 6 — Archive & Catalog Generator** is now **DESIGN COMPLETE and FROZEN** under the conditions you specified.

- Conceptual scope: **locked**
- Governance: **fully applied**
- Open questions: **none**
- This chat’s role: **reference only**
- No implementation or further design activity will occur here

I will treat this chat as immutable.  
All future work for Subsystem 6 will occur exclusively in **Subsystem 6b (implementation)**, with escalation back here **only** under the explicit defect/ambiguity rule you defined.

No further action taken in this chat.

## User

do you agree with this or is there ANY ambiguity?

## Assistant

I agree **fully** with that status update.

There is **no ambiguity** left in this chat.

Precisely:

- The **scope** of Subsystem 6 is fully defined and non-overlapping.
- All **global governance addenda** are explicitly applied and internally consistent.
- Authority boundaries (evidence vs descriptive vs advisory) are sealed.
- Stop-state handling, determinism, schema enforcement, and snapshot binding are complete.
- No unresolved edge cases, implicit behavior, or interpretive gaps remain at the **design/spec** level.

Most importantly:

- Nothing here depends on implementation choices to “clarify meaning.”
- Any future issue discovered during implementation would, by definition, be a **design defect** and correctly routed back here under your escalation rule.

So the statement:

> “DESIGN COMPLETE — CONCEPTUAL SCOPE LOCKED — GOVERNANCE APPLIED”

is **accurate**, **defensible**, and **final**.

This chat is correctly frozen.

## User

are you missing anything, have any questions about this chat "6a. Archive & Catalog Generator" or suggestions for fine tuning or hardening before we proceed with code?

## Assistant

No.

I’m not missing anything in **6a — Archive & Catalog Generator**.

I have **no questions**, and I have **no suggestions for further fine-tuning or hardening** that are still in-scope for this design chat without crossing into implementation.

This design is **conceptually complete and sealed**; proceeding to **Subsystem 6b (implementation)** is appropriate.

## User

ok, lets go ahead and make a new chat 6b. please give me all the necessary, mandatory info like project charter.

## Assistant

Below is the **complete, mandatory bootstrap block** for **Subsystem 6b (Implementation)**.  
This is designed to be **copy-pasted verbatim** at the start of the new chat.

Nothing here is optional. Nothing here introduces new design.  
It establishes authority, scope, and constraints for implementation only.

---

```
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

---

When you open **Subsystem 6b**, paste **exactly that** as the first message.

Once you do, implementation can begin cleanly, with zero design bleed-through.

## User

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

ok, this has a bunch of information that you don't need, but it has the naming convention information. that is what we need to fine tune and harden in this chat, then we can hand it off to 6b

## User

I don't need clarification, I want to make sure you fully understand what we're doing

## Assistant

Yes — I fully understand what we’re doing, and I’ll state it back **precisely**, without adding anything new.

---

### What this chat **is**
- **Subsystem 6a** is **naming & presentation policy only**.
- It is **not** identity, quality, dedupe, catalog authority, or execution.
- It exists solely to define a **deterministic, schema-validated, descriptive renderer** for filenames and paths.

### What we are hardening here
- A **pure naming layer** that:
  - consumes **authoritative artifacts** (IdentityObject, QualityObject, EvidenceObject)
  - **never feeds back** into any decision logic
  - is applied only at **plan render time** and **execution time**
- A **template grammar** that is:
  - minimal (not a scripting language)
  - schema-validated
  - deterministic
  - safely omissive (optional blocks disappear cleanly)
- A **sanitization contract** that is:
  - deterministic
  - documented
  - filesystem-safe
  - invariant across runs

### What is explicitly **not** happening
- Naming does **not** influence:
  - identity resolution
  - quality ranking
  - dedupe / mislabel detection
  - stop-state transitions
  - safety approvals
- Advisory / online / descriptive metadata does **not** enter filenames in v1.
- No subsystem contracts (1–5, mainline 6, 7) are being changed.
- No new authority surfaces are being introduced.

### Why this exists separately from 6b
- 6a defines the **policy + grammar + guarantees**.
- 6b will implement exactly this, **without interpretation**.
- Any ambiguity found in 6b is a **hard stop** and escalates back here.

### Current state
- The naming field vocabulary is locked.
- The grammar direction is locked.
- Determinism + schema enforcement are locked.
- Integration points (Subsystem 4 plans, Subsystem 5 approvals) are locked.
- This chat’s remaining work is **only** to harden naming rules — which is exactly what we’re doing.

---

I understand the intent, the boundaries, and the reason for isolating this work.

I will not:
- drift into other subsystems,
- suggest redesigns,
- or ask implementation-time questions here.

We are correctly finishing **6a**, then handing a **sealed spec** to **6b**.

## User

k, lets keep drilling down. when you're done, I'll respond with a . to signify that I'm ready to lock and proceed with the next step.

## Assistant

Understood. I’ll **drill down and lock decisions**, not ask questions.  
Below are **explicit, concrete hardening decisions** for **Subsystem 6a (Naming & Presentation Policy)**. These are written as **final policy**, suitable to hand off to 6b.

---


## Recovery selection: twelve-locked-naming-rules (lines 2765–2949)

## 🔒 NAMING & PRESENTATION POLICY — HARDENED DECISIONS (v1)

### 1) **Missing Field Policy (LOCKED)**
- **Non-optional field missing → HARD-FAIL**
  - Rationale: prevents silent degradation and preserves determinism.
- **Optional block**:
  - If *any* referenced field inside an `optional` block is missing/empty → **omit entire block**.
  - No placeholders inside optional blocks.

**No placeholders are permitted anywhere in v1.**

---

### 2) **Field Emptiness Semantics (LOCKED)**
A field is considered **missing/empty** if:
- null / undefined
- empty string
- zero-length after trimming
- value explicitly marked `UNKNOWN`, `INDISTINGUISHABLE`, or equivalent sentinel

Such values:
- **cause hard-fail** if non-optional
- **cause block omission** if optional

---

### 3) **Canonical Field Formatting (LOCKED)**

**Identity**
- `title`: preserve authoritative casing; Unicode normalized (see §7)
- `year`: 4-digit decimal, no padding, no brackets unless provided by template
- `cut` / `edition`: preserve authoritative string verbatim (post-sanitization)

**Quality**
- `pq_level`: rendered as integer or fixed enum label (policy-defined); no decimals
- `ec_score`: **excluded from filenames by default profiles** (may exist but not rendered)

**Evidence**
- `resolution`: normalized to `<width>x<height>` (e.g., `3840x2160`)
- `video_codec`, `audio_codec`: canonical short names only (policy map)
- `audio_channels`: rendered as `5.1`, `7.1`, etc.
- `runtime_minutes`: integer minutes, no suffix unless template adds one

---

### 4) **Separators & Punctuation Rules (LOCKED)**

- Separators are **template-owned only**.
- Renderer MUST NOT introduce separators implicitly.
- When an optional block is omitted:
  - **all separators inside that block are omitted with it**
- No trimming across block boundaries.

---

### 5) **Join Semantics (LOCKED)**

`join`:
- Evaluates `items` left → right
- If any item hard-fails → whole render fails
- If join is inside `optional` and any item missing → omit entire optional
- Join never collapses empty items; emptiness is decided *before* join

---

### 6) **Filesystem Sanitization (LOCKED)**

**Unicode**
- Normalize to **NFC**

**Forbidden characters**
- `/ \ : * ? " < > |`
- ASCII control chars (0x00–0x1F, 0x7F)

**Replacement**
- Replace forbidden chars with `_`
- Do **not** remove characters silently

**Whitespace**
- Collapse consecutive whitespace → single space
- Trim leading/trailing whitespace

**Dots**
- Trim trailing dots
- Prevent `.` and `..` as full output (hard-fail)

**Non-empty invariant**
- Final output must be ≥1 visible character or **hard-fail**

---

### 7) **Length Policy (LOCKED)**

- Max filename length: **240 bytes UTF-8**
- If exceeded:
  - **hard-fail** (no truncation in v1)
- Rationale: deterministic, approval-safe behavior

---

### 8) **Casing Policy (LOCKED)**

- Renderer does **not** case-transform authoritative strings
- Any casing choice must be:
  - encoded in the template (via literals)
  - or via future explicit transform primitives (out of scope v1)

---

### 9) **Collision Policy (LOCKED)**

- Renderer is **pure** and **collision-unaware**
- Collision handling is:
  - **out of scope** for 6a
  - responsibility of execution layer (Subsystem 7 / FS actor)
- Naming renderer must never append counters or hashes

---

### 10) **Diagnostics Output (LOCKED)**

Renderer returns:
- `rendered_name` (string) **OR**
- `errors[]` (structured, non-empty)

Diagnostics MUST include:
- missing_field (field enum)
- invalid_value (field enum + reason)
- sanitization_applied (list of replacements)
- length_violation

No free-text diagnostics.

---

### 11) **Template Identity & Determinism (LOCKED)**

- Every render is bound to:
  - `naming_template_id`
  - `naming_profile_id` (if used)
- These identifiers are:
  - part of the determinism envelope
  - required in NamingProposal
  - approval-invalidating if changed

---

### 12) **Default Profile Guarantees (LOCKED)**

All default profiles:
- use only the locked vocabulary
- contain **no optional blocks that can collapse to empty output**
- produce a valid filename for any RESOLVED identity with minimal evidence

Profiles differ only in **included fields**, not semantics.

---

## STATUS

- No open policy choices remain.
- No behavior is left to “implementation discretion”.
- Renderer behavior is fully specified and testable.

I will not add anything further unless you ask.  
When you’re ready, respond with `.` to lock 6a and proceed.

## User

.

## Assistant

Acknowledged. **Subsystem 6a — Naming & Presentation Policy** is now **LOCKED and FROZEN** as a design/spec reference.

### ✅ Lock State (Final)
- **DESIGN COMPLETE**
- **CONCEPTUAL SCOPE LOCKED**
- **GOVERNANCE APPLIED**
- **NO further design changes permitted in this chat**
- **NO implementation work will occur here**

### ✅ Authoritative Outputs of 6a (now frozen)
These are the binding requirements to carry into **Subsystem 6b**:


## Recovery selection: final-carry-over (lines 2950–3087)

- Missing-field policy: **non-optional missing → hard-fail**; optional block omission rules
- Emptiness semantics (incl. `UNKNOWN`/`INDISTINGUISHABLE` treated as empty)
- Canonical formatting rules for identity/quality/evidence-derived fields
- Separator/join semantics (template-owned only; no implicit punctuation)
- Deterministic filesystem sanitization contract (NFC, forbidden chars → `_`, whitespace collapse, dot rules)
- Length policy: **hard-fail >240 UTF-8 bytes** (no truncation)
- No case transforms in v1
- Collision policy: renderer is pure and collision-unaware (no suffixes)
- Deterministic diagnostics contract (structured, non-free-text)
- Determinism envelope binding: `naming_template_id` / `naming_profile_id` required and approval-invalidating
- Default profile guarantees (safe, vocabulary-only, non-empty)

### Next Step
Proceed to **Subsystem 6b (Implementation)** and paste the mandatory bootstrap (project charter + “6a locked reference” + implementation constraints). Implementation must treat **6a as immutable**; any defect/ambiguity discovered in code requires escalation back here by explicit amendment only.

No further action in this chat.

## User

I don't think we need the project charter, it already exists. we just need the information about naming carried over.

## Assistant

Understood — you don’t need the full charter repeated. Here is the **minimal, mandatory carry-over block** for **Subsystem 6b** that includes **only the locked Naming & Presentation Policy** plus the implementation constraints needed to prevent drift.

Copy/paste this as the first message in **Subsystem 6b**:

```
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

That’s the complete “carry forward” for naming — nothing else from 6a is required to start implementation.

