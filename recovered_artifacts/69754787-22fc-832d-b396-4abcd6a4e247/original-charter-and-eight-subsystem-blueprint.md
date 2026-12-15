# Original user charter, eight-subsystem blueprint and user-proposed hardening

Historical source recovery, 2026-12-15. Raw: `TrueTrace/Aletheia Forensis a_ The Reel Forensics Engine – Project Index_69754787-22fc-832d-b396-4abcd6a4e247.raw.json` (blob `42416e647197c5f17635509ce4c0b38bc9ec2f6d`); Markdown blob `4b82099c28c9902c134f422a519765d3476cb09f`. Historical evidence only, not new authorization or runtime certification.

## Source user message `e6210b54-af52-44f7-8eb5-4e841540a48e`

PROJECT CHARTER (AUTHORITATIVE – DO NOT MODIFY) 🎬 Purpose Aletheia Forensis defines and enforces truth, quality, and correctness for a personal movie library. Its purpose is to: determine what each video file actually contains detect and explain errors (mislabels, duplicates, inferior versions) rank versions by objective playback quality produce trusted, reviewable outputs, including a complete movie archive list The system analyzes, explains, and proposes — it never silently acts. Primary Objectives (priority order) Establish truth What movie does each file represent? Is it mislabeled? Is it duplicate content? Enforce correctness Duplicate content under different names is always an error Mislabeling must be identified and explained Assess quality Quality is objective, explainable, and evidence-based Visual quality dominates, audio second Protect data Read-only by default No destructive actions without explicit human approval All actions reversible Produce trusted outputs QC reports Proposed correction plans (dry-run) Canonical movie archive list Core Principles (non-negotiable) Determinism Evidence over assumption Safety by design Human authority Silence/refusal is preferable to being wrong Evidence Hierarchy (highest to lowest authority) Local, verifiable evidence (fingerprints, hashes, runtime, streams, observable playback) Derived local inference Online evidence (advisory only) Descriptive metadata (never authoritative) Conflicting authoritative evidence halts action. Identity Rules A movie identity is defined by: Title Release year Cut / edition Different cuts are always separate identities. Quality Rules (locked) Quality is objective playback quality Visual > Audio > Evidence Completeness Any lack of evidence lowers score Ambiguity is a negative signal Playback Quality (PQ) is monotonic Evidence Completeness (EC) may change as evidence is added Final Constraint When unsure, the system must stop. END PROJECT CHARTER

ok, I am going to be pasting from each chat, it's purpose. we have 8 different chats to paste into here. I don't need you to respond to what I'm pasting till I tell you I'm done.
SUBSYSTEM 1: Evidence & Fingerprinting Engine SCOPE This subsystem defines all local, authoritative evidence used by Aletheia Forensis. It is responsible for: extracting raw, verifiable signals from video files defining fingerprinting methods establishing evidence authority levels producing stable evidence objects used by all other subsystems This subsystem: DOES NOT determine identity DOES NOT rank quality DOES NOT propose actions DOES NOT use online metadata It only answers: “What do we know about this file, directly and provably?” RESPONSIBILITIES File-level hashes Stream-level hashes Runtime and frame counts Codec, resolution, HDR, bit depth Audio layout, codec, channels Structural signatures (chapters, scene changes) Perceptual fingerprints (where applicable) Evidence failure detection (corruption, unreadable streams) OUTPUTS Normalized Evidence Objects Evidence confidence flags Explicit evidence gaps or failures NON-GOALS Guessing identity Comparing files Deciding duplicates Choosing “best” versions DEFINITION OF DONE This subsystem is complete when: All evidence types are enumerated Each evidence signal has: extraction method stability guarantees failure modes Evidence objects are deterministic and cacheable Downstream subsystems can rely on evidence without reinterpretation END OF BOOTSTRAP
SUBSYSTEM 2: Identity Resolution & Cut Logic SCOPE This subsystem determines what movie each file actually is. It is responsible for: resolving title, release year, and cut/edition detecting mislabels grouping files by identity identifying ambiguity and conflicts This subsystem: DOES NOT assess quality DOES NOT decide duplicates DOES NOT perform destructive actions DOES NOT override local evidence with metadata It only answers: “What identity does this file represent, and how confident are we?” RESPONSIBILITIES Interpret authoritative local evidence to infer identity Use runtime, structure, and fingerprints to distinguish cuts Detect conflicting identity signals Explicitly represent uncertainty and ambiguity Associate advisory online evidence without allowing override Assign identity confidence levels Halt when authoritative evidence conflicts IDENTITY RESOLUTION RULES Local evidence always dominates metadata Online sources may: confirm identity disambiguate similar titles/years Online sources may NEVER: override local evidence force a decision under uncertainty If identity cannot be established with sufficient confidence: Identity = UNKNOWN File is flagged for review No downstream action may proceed OUTPUTS Identity Objects: title year cut / edition confidence evidence references Mislabel reports (descriptive, non-destructive) Explicit ambiguity listings NON-GOALS Ranking quality Choosing canonical versions Deciding duplicates Renaming files automatically DEFINITION OF DONE This subsystem is complete when: Identity inference rules are fully specified Cut/edition differentiation is deterministic Ambiguity states are explicitly modeled Conflicting evidence halts resolution Downstream subsystems can rely on identity objects as authoritative inputs END OF BOOTSTRAP
SUBSYSTEM 3: Quality Assessment Engine (PQ / EC) SCOPE This subsystem determines how good a file is, strictly in terms of objective audiovisual playback quality and evidentiary completeness. It is responsible for: assessing Playback Quality (PQ) assessing Evidence Completeness (EC) comparing multiple files of the same identity producing explainable quality rankings This subsystem: DOES NOT determine identity DOES NOT decide duplicates DOES NOT perform destructive actions DOES NOT use metadata to override observable quality It only answers: “Given the same movie identity, which version is better, and why?” CORE CONCEPTS Playback Quality (PQ) Measures objective audiovisual fidelity Based solely on local, observable evidence Visual quality dominates audio quality PQ may be: High / Medium / Low (or equivalent ordinal scale) or UNKNOWN when evidence is insufficient PQ is monotonic: new evidence may refine or confirm new evidence must never downgrade PQ Evidence Completeness (EC) Measures how complete and trustworthy the evidence is Penalizes: missing probes unreadable streams conflicting signals unresolved ambiguity Any lack of evidence lowers EC EC may change as evidence is added or conflicts discovered COMPARISON RULES (DETERMINISTIC) When comparing two files of the same identity: If PQ is decisively different: Higher PQ wins If PQ is equal or not decisively comparable: Higher EC wins If PQ and EC are both tied: Result = INDISTINGUISHABLE Human review required or deterministic non-quality policy applied QUALITY SIGNALS (NON-EXHAUSTIVE) Visual (dominant): Resolution Encode quality Bit depth HDR presence and correctness Absence of visual defects or corruption Audio (secondary): Codec fidelity Channel layout Bitrate and integrity Absence of dropouts or corruption NON-GOALS Guessing quality under uncertainty Using metadata as a quality proxy Forcing total ordering when evidence does not support it Declaring winners without explanation OUTPUTS Quality Assessment Objects: PQ value EC value evidence references explanation of ranking decisions Explicit “unknown” or “indistinguishable” flags DEFINITION OF DONE This subsystem is complete when: PQ and EC are formally defined All quality signals are enumerated Comparison rules are deterministic and explainable Ambiguity and unknown states are explicitly supported No ranking occurs without evidence citation END OF BOOTSTRAP
SUBSYSTEM 4: Duplicate & Mislabel Detection SCOPE This subsystem detects correctness errors: duplicate content under different names mislabeled files redundant copies of the same movie identity It is responsible for: identifying same-content files classifying duplicate confidence levels detecting mislabels based on resolved identity proposing non-destructive correction plans (dry-run) This subsystem: DOES NOT determine identity (it consumes identity outputs) DOES NOT assess playback quality (it consumes quality outputs if needed) DOES NOT execute file operations It only answers: “Which files are duplicates or mislabeled, and what is the evidence?” DUPLICATE CLASSIFICATION TIERS (LOCAL EVIDENCE ONLY) Tier 1 — Byte-Identical Duplicate Full-file cryptographic hash matches Tier 2 — Stream-Identical Duplicate Video stream hash matches AND audio stream hash matches Container differences allowed Tier 3 — Content-Equivalent Duplicate (same cut) Requires ALL of: Same resolved identity (title/year/cut) Runtime within tolerance Strong agreement from multiple independent local signals (e.g., structural signature + perceptual fingerprint) Rules: Tier 1 and Tier 2 are highest confidence Tier 3 is allowed only when evidence is strong and consistent If evidence is missing, ambiguous, or conflicting → classification becomes UNKNOWN (no dedupe claim) MISLABEL DETECTION A file is mislabeled when: the filename/folder identity conflicts with resolved identity, OR the same content exists under a different movie name, OR local evidence contradicts the claimed title/year/cut Mislabels are always errors and must be explained with evidence citations. PROPOSED CORRECTION PLANS (DRY-RUN ONLY) May propose: rename plans to match naming convention consolidation plans (group duplicates under one canonical identity name) “keep best, mark others redundant” plans (only when quality subsystem provides ranking) All proposals: are non-destructive, dry-run only cite evidence require explicit human approval are reversible OUTPUTS Duplicate report: tier involved files evidence references confidence / “unknown” state Mislabel report: current name vs resolved identity evidence references confidence / “unknown” state Correction plan (dry-run): proposed renames and/or moves and/or redundancy markings explicit “requires approval” gates NON-GOALS forcing dedupe under uncertainty collapsing different cuts into one identity executing any change DEFINITION OF DONE This subsystem is complete when: duplicate tiers have explicit evidence requirements mislabel conditions are unambiguous “unknown” and conflict states are first-class outputs correction plans are deterministic, explainable, and dry-run only END OF BOOTSTRAP
SUBSYSTEM 5: Safety, Dry-Run & Human Approval System SCOPE This subsystem enforces absolute safety, reversibility, and human authority across all of Aletheia Forensis. It governs how conclusions are allowed to become actions. It does not analyze media. It does not decide correctness or quality. It only answers: “What actions are proposed, under what evidence, and has a human explicitly approved them?” RESPONSIBILITIES Enforce read-only default behavior Require dry-run plans before any action Gate all filesystem operations behind explicit approval Prevent cascading or compound destructive actions Ensure reversibility or abortability Provide human-readable action explanations Maintain deterministic audit records ACTION LIFECYCLE (MANDATORY) Analysis Subsystems analyze; no state changes allowed. Proposal Structured plan describing: what would change why (evidence citations) scope reversibility Dry-Run Exact effects simulated; no mutation. Human Approval Explicit, specific, intentional consent required. Execution (optional, future) Still constrained by safety rules. Failure at any step → action halts. APPROVAL RULES (NON-NEGOTIABLE) No approval → no action Approval is plan-specific Approval never carries forward Evidence changes invalidate approval Conflicting evidence blocks execution REVERSIBILITY RULES All actions must be reversible or safely abortable Irreversible actions require: explicit labeling heightened confirmation archival or rollback alternatives when possible AUDITABILITY & DETERMINISM Same inputs + same evidence → same plan All approvals recorded with: plan hash evidence snapshot timestamp Silent changes are forbidden FAIL-SAFE BEHAVIOR The system halts if: evidence is missing or conflicting a plan cannot be fully explained reversibility is not guaranteed approval is ambiguous or absent NON-GOALS Autonomous execution Implicit consent Background changes Batch approval without review OUTPUTS Proposed Action Plans (dry-run) Human Approval Requests Audit Records DEFINITION OF DONE This subsystem is complete when: No action can bypass dry-run + approval Destructive operations are impossible without consent Reversibility is enforced by design Audit records are deterministic and reviewable END OF BOOTSTRAP
SUBSYSTEM 6: Archive & Catalog Generator SCOPE This subsystem produces the final, human-consumable outputs of Aletheia Forensis. It is responsible for: generating the canonical movie archive list assembling descriptive catalog data after truth and quality are resolved defining and applying the naming convention separating resolved items from unresolved or ambiguous ones This subsystem: DOES NOT analyze media DOES NOT determine identity DOES NOT assess quality DOES NOT approve or execute actions It only answers: “Given everything we know, what is the authoritative archive, and how should it be presented?” RESPONSIBILITIES Generate one archive entry per resolved movie identity Reference the selected canonical file(s) Attach descriptive (non-authoritative) metadata Preserve traceability to evidence and decisions Produce outputs suitable for review and export Define deterministic naming conventions NAMING CONVENTION SPECIFICATION PURPOSE The naming convention defines how resolved movies should be named for consistency and clarity. Naming is: descriptive deterministic downstream of truth and quality never authoritative Naming must never be used as evidence. CANONICAL FILENAME FORMAT (AUTHORITATIVE) Title (Year) [Cut] Examples: Blade Runner (1982) [Theatrical] Blade Runner (1982) [Final Cut] Aliens (1986) [Special Edition] OPTIONAL DESCRIPTORS (NON-AUTHORITATIVE) May be appended only if desired and never used for decisions: resolution HDR flag audio layout source notes Example: Blade Runner (1982) [Final Cut] — 2160p HDR10 Atmos FORBIDDEN NAMING ELEMENTS The following must never be used to imply identity or quality: release group names codec strings bitrate claims subjective labels (“best”, “ultimate”) metadata-only claims AMBIGUOUS / UNRESOLVED ITEMS Files with unresolved identity must not be renamed They remain listed under: UNRESOLVED — Original Filename Ambiguity is preserved, not hidden DETERMINISM RULES Same identity → same canonical name Naming output must be reproducible Naming changes require new dry-run plans and approval OUTPUTS Canonical Movie Archive List Unresolved / Ambiguous Items List Naming Proposals (dry-run only) Evidence references per archive entry NON-GOALS Guessing names Auto-renaming files Using naming as evidence Hiding ambiguity for cleanliness DEFINITION OF DONE This subsystem is complete when: A full archive can be generated from upstream subsystems Naming conventions are deterministic and explicit Unresolved items remain clearly separated No catalog or naming output contradicts evidence Outputs are trusted as final references, not guesses END OF BOOTSTRAP
SUBSYSTEM 7: Content Filtering & Editing Engine PURPOSE Enable “family-safe” viewing profiles by: producing permanent edited versions (new output files), and/or applying non-destructive playback edits (“edit on the fly”) This subsystem is downstream of truth and quality. It must never alter identity resolution or quality assessment. CORE MODES Mode A — Non-destructive Playback Filtering Skip time ranges Mute time ranges (Optional) Blur/mask time ranges Implemented via a player integration (EDL / scripting / filter pipeline) Mode B — Permanent Edited Outputs Generate a new edited file (never overwrite original) Produce a full dry-run plan first Require explicit human approval Preserve reversibility (original remains intact) EDIT SOURCES (HOW TIMESTAMPS ARE PRODUCED) Manual tagging (highest accuracy) Semi-automatic tagging using subtitles + audio cues Future ML tagging (vision/audio/ASR), always reviewable and evidence-cited SAFETY RULES No edits without a plan and dry-run No destructive overwrite of originals Any uncertain/ambiguous edit recommendation must be flagged for human review The system must be able to explain: what changed, why, and where (timestamps) OUTPUTS Edit Timeline (authoritative for playback): list of events: {start, end, action: skip/mute/blur, reason, confidence} Playback profile presets (e.g., “Mom Mode”, “PG-13-ish”, “No Gore”) Dry-run “edited output plan” (ffmpeg-style cut list, but not executed) Optional “edited file” generation after approval DEFINITION OF DONE This future subsystem is complete when: It can represent edits as deterministic timelines It supports at least skip + mute reliably It can generate a dry-run permanent edit plan It cannot execute anything without explicit approval It integrates cleanly without polluting truth/quality subsystems END OF BOOTSTRAP
SUBSYSTEM 8: Advisory Intelligence Layer (RAG / LoRA) PURPOSE Add an optional “intelligence layer” that can: retrieve supporting information (RAG) learn patterns for better proposals (LoRA / fine-tuning) This subsystem is STRICTLY advisory. It must never: override local evidence decide identity, duplication, or quality execute actions produce authoritative truth It only produces: candidate hypotheses supporting references draft writeups suggested next evidence to collect AUTHORITY & SAFETY RULES (NON-NEGOTIABLE) Outputs from this subsystem are ALWAYS non-authoritative. Any claim must be labeled as advisory and must cite its sources. If the advisory layer conflicts with local evidence → local evidence wins; advisory is recorded as “conflicting”. No automation chain may depend solely on advisory outputs. Any downstream change still requires dry-run + explicit human approval (Safety subsystem). CORE CAPABILITIES A) RAG: Retrieval-Augmented Generation (Knowledge Assist) RAG may be used for: descriptive catalog enrichment AFTER identity is resolved (cast, crew, synopsis, genres, ratings, external IDs) disambiguation support (advisory only) (similar titles, same-year collisions, known cuts/editions list) “library memory” retrieval from local project artifacts (past QC reports, prior decisions, known tricky titles, your own notes) RAG must not be used for: deciding identity dedupe decisions quality ranking forcing conclusions under uncertainty RAG CACHING & AUDITABILITY All retrieved sources must be cached and recorded. Each retrieved item must include: source identifier retrieval time excerpt hash relevance rationale Outputs must be reproducible from the cached retrieval set. B) LoRA / Fine-Tuning (Optional, Later) LoRA may be considered only to improve proposal quality for: content filtering / family-safe detection suggestions (timestamps) subtitle/OCR/ASR robustness for profanity detection writing consistent structured reports and summaries LoRA must not be used to: decide identity or duplicates rank objective PQ/EC quality “guess” facts without evidence TRAINING DATA POLICY Only train on data you explicitly allow: your own library’s notes / decisions curated labeled clips/timestamps for filtering Training artifacts must be versioned and auditable. Models must be pinned by hash and used deterministically. OUTPUT TYPES Advisory Candidate Identity Matches (non-binding) Advisory Cut/Edition Possibilities (non-binding) Catalog Enrichment Draft Pack (non-authoritative) “Next Evidence to Collect” suggestions Draft human-readable explanations based on authoritative upstream results For filtering: proposed Edit Timeline candidates with confidence labels NON-GOALS autonomous decision making silent actions replacing deterministic evidence extraction replacing objective quality assessment replacing human judgment DEFINITION OF DONE This future subsystem is complete when: RAG retrieval is cacheable, reproducible, and source-cited Advisory outputs cannot override authoritative local evidence LoRA (if used) is versioned, pinned, and strictly proposal-only All outputs integrate without breaking determinism or approval gates END OF BOOTSTRAP
Advisory Intelligence Layer (RAG / LoRA) — Project-Level Purpose

Aletheia Forensis may optionally include an Advisory Intelligence Layer to assist human understanding, review, and decision-making.

The purpose of this layer is to:

retrieve and present relevant external or internal knowledge (RAG),

recall prior project decisions and artifacts,

suggest hypotheses, explanations, or next evidence to collect,

draft descriptive or explanatory text based on authoritative upstream results.

This layer is strictly advisory.

It must never:

establish truth,

override local evidence,

decide identity, duplication, or quality,

execute actions,

or act without explicit human approval.

All outputs from the Advisory Intelligence Layer are non-authoritative proposals that must be:

clearly labeled as advisory,

source-cited and auditable,

reviewable and rejectable,

inert unless explicitly approved through the Safety & Human Approval system.

The inclusion of RAG or LoRA does not change the project’s core principles:

determinism,

evidence over assumption,

safety by design,

and absolute human authority.

When in conflict with authoritative local evidence, advisory outputs must defer, record the conflict, and stop.
At this point you now have all the information regarding this project. I have deleted any previous chats in this project that could have had drift. we now have a complete project, unless of course you now with any new information see any questions or suggestions at a high level to lock down and drill down into?

---

## Source user message `ff587616-ec8b-4e94-aeae-088849a3abd3`

1. Formal Evidence Object Schema (Cross-Subsystem Contract)

Right now you conceptually defined “Evidence Objects,” but you haven’t yet frozen:

Field-level schema

Confidence representation

Provenance linking

Hash stability guarantees

Versioning

You should eventually lock something like:

EvidenceObject {
  evidence_id (stable hash)
  type (hash, runtime, fingerprint, stream, structure, perceptual, etc.)
  extractor_version
  source_file_hash
  raw_signal_hash
  parsed_fields
  confidence
  failure_modes
  timestamp
}


Because:

Identity, Quality, Dedupe, Safety, Archive, and Advisory all depend on this contract.

If this is not rigid, determinism will leak.

This is the single most important “spine” of the entire system.

2. Conflict Semantics: What Exactly Is “Conflicting Authoritative Evidence”?

You state:

Conflicting authoritative evidence halts action.

But you should define precisely:

What constitutes a conflict vs. low confidence vs. incomplete evidence?

Is runtime mismatch a conflict or ambiguity?

Is perceptual fingerprint disagreement a conflict or weak signal?

How many independent signals must disagree to trigger “halt”?

This affects:

Identity UNKNOWN vs RESOLVED

Tier-3 duplicate eligibility

PQ monotonicity

Safety halt logic

You’ll want a deterministic rule like:

A conflict exists when two or more Tier-A evidence classes assert mutually exclusive facts with confidence ≥ X.

3. Cut / Edition Ontology Lockdown

You’ve defined “Cut / Edition” as part of identity, but not yet:

How cuts are named canonically

How structural differences are classified

How small deltas (logos, credits, censorship trims) are categorized

Whether “TV cut” vs “Theatrical” vs “Unrated” vs “Extended” is a closed vocabulary or open set

This matters because:

Identity resolution depends on it.

Duplicate Tier-3 depends on it.

Archive naming depends on it.

Filtering & Editing will reference it.

You may eventually want a formal “Cut Descriptor Model”:

Cut = {
  base_release,
  modification_type (extended / censored / restored / alternate edit / director cut),
  delta_runtime,
  delta_segments[],
  authority_level (studio / broadcast / fanedit),
}


Even if you never automate it fully, the ontology should be frozen.

4. Determinism Scope: What Inputs Are Considered “Same State”?

You state determinism as a core principle, but you should define:

Determinism means:

Same:

Files

Extractor versions

Evidence schema

Policies

Thresholds

Advisory cache

→ Must produce identical:

Evidence objects

Identity objects

PQ/EC

Dedupe tiers

Plans

Archive outputs

This implies you’ll eventually need:

Version pinning for extractors

Policy hashes

Threshold versioning

Model hashes (for perceptual fingerprints & advisory layer)

Otherwise, you’ll get “soft drift” across time.

5. Human Review UX Contract (Even if Only Conceptual Now)

Even before building UI, you should lock:

How ambiguity is presented

How conflicts are visualized

How approval is phrased

How audit trails are read

How “UNKNOWN” is navigated

Because your entire philosophy hinges on:

Silence/refusal is preferable to being wrong.

So the system must be comfortable stopping and asking for human judgment without pressure to resolve.

6. One Subtle but Important Boundary: “Identity vs Restoration”

What happens when:

Same cut

Same runtime

Same structure

But one has dirt removal, grain management, AI upscaling, or regrading?

Is that:

Same identity, different quality? (Probably)

Or different edition? (Sometimes studios label them differently)

Or “same identity, different restoration pass”?

You may want an explicit rule:

Restoration and mastering differences never create new identity; they are quality variants unless structural content changes.

Locking this avoids philosophical drift later.

7. When Does the System Stop Forever vs “Stop Until More Evidence Exists”?

You already say:

When unsure, the system must stop.

But stopping can mean:

Permanently undecidable (no amount of local evidence can resolve)

Temporarily undecidable (awaiting manual tagging, user input, better fingerprints)

It may be useful to classify:

HALT: structurally undecidable

PENDING: resolvable with additional evidence

BLOCKED: resolvable only by human declaration

This matters for workflow and mental model.

---

## Source user message `dfb07312-d853-46db-b53f-dab56ff37f91`

I somehow deleted/lost my subsystem 8 chat. can you please give me a copy/paste starter block for the chat to create it?

---

## Source assistant message `030ea15b-982d-4449-86c5-5349b506c6fc`

Below is a **clean, authoritative copy/paste starter block** for **Subsystem 8**.  
It is aligned with the locked Project Charter, preserves determinism, and prevents advisory drift.

You can paste this verbatim as the opening message of the new chat.

---

# SUBSYSTEM 8: Advisory Intelligence Layer (RAG / LoRA)

## PURPOSE

The Advisory Intelligence Layer provides **non-authoritative intelligence assistance** to Aletheia Forensis.

Its purpose is to:

- retrieve relevant supporting information (RAG),
- recall prior project artifacts, reports, and decisions,
- suggest hypotheses, explanations, or next evidence to collect,
- draft human-readable summaries and explanations **based strictly on authoritative upstream outputs**.

This subsystem exists to **assist human understanding and review**, not to establish truth.

---

## AUTHORITY & SAFETY BOUNDARIES (NON-NEGOTIABLE)

This subsystem is **STRICTLY ADVISORY**.

It MUST NEVER:

- establish truth,
- override or reinterpret local authoritative evidence,
- decide identity, duplication, or quality,
- rank versions,
- force conclusions under uncertainty,
- execute actions,
- bypass Safety, Dry-Run, or Human Approval rules.

All outputs from this subsystem are:

- non-authoritative,
- explicitly labeled as advisory,
- source-cited and auditable,
- inert unless explicitly approved through Subsystem 5 (Safety & Human Approval).

When advisory output conflicts with authoritative local evidence:
- **local evidence always wins**,
- the conflict must be recorded,
- the advisory output must halt and defer.

---

## POSITION IN SYSTEM PIPELINE

This subsystem operates **after** or **alongside** authoritative subsystems, but never upstream of them.

It may consume outputs from:

- Subsystem 1: Evidence & Fingerprinting Engine
- Subsystem 2: Identity Resolution & Cut Logic
- Subsystem 3: Quality Assessment (PQ / EC)
- Subsystem 4: Duplicate & Mislabel Detection
- Subsystem 6: Archive & Catalog Generator

It may NOT modify or replace those outputs.

---

## CORE CAPABILITIES

### A) Retrieval-Augmented Generation (RAG)

RAG may be used for:

- **Descriptive catalog enrichment** (AFTER identity is resolved):
  - cast, crew, synopsis, genres, ratings, external IDs
- **Disambiguation support** (advisory only):
  - same-title collisions
  - same-year releases
  - known cuts / editions lists
- **Project memory retrieval**:
  - prior QC reports
  - past decisions
  - known problematic titles
  - user-authored notes

RAG MUST NOT be used for:

- deciding identity,
- deduplication decisions,
- quality ranking,
- forcing resolution under uncertainty.

All retrieved sources must be cached and recorded.

Each retrieval MUST include:
- source identifier,
- retrieval timestamp,
- excerpt hash,
- relevance rationale.

Outputs must be reproducible from the cached retrieval set.

---

### B) Advisory Hypothesis Generation

The subsystem may propose:

- candidate identity matches (non-binding),
- possible cuts / editions (non-binding),
- explanations for
