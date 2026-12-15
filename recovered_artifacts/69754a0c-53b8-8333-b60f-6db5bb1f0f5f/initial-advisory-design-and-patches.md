# Initial advisory specification and first adopted patches

Historical source conversation: 69754a0c-53b8-8333-b60f-6db5bb1f0f5f

Raw JSON blob: `636de4bec69cc4fa8955d564c790a0771433060b`; Markdown blob: `2283c796914d2da0f3e5ba635db32c0b87086447`.

Recovery date: 2026-12-15. Source message bodies below come from the active ancestry, user/assistant messages addressed to all. Archive headings and separators are editorial; message bodies retain the original wording. Historical locks and claims are evidence, not newly ratified requirements or independent verification.

## Historical user message — `0815e9a1-c7ae-4c22-b53b-05b7941be762`

SUBSYSTEM 8: Advisory Intelligence Layer (RAG / LoRA)
PURPOSE

The Advisory Intelligence Layer provides non-authoritative intelligence assistance to Aletheia Forensis.

Its purpose is to:

retrieve relevant supporting information (RAG),

recall prior project artifacts, reports, and decisions,

suggest hypotheses, explanations, or next evidence to collect,

draft human-readable summaries and explanations based strictly on authoritative upstream outputs.

This subsystem exists to assist human understanding and review, not to establish truth.

AUTHORITY & SAFETY BOUNDARIES (NON-NEGOTIABLE)

This subsystem is STRICTLY ADVISORY.

It MUST NEVER:

establish truth,

override or reinterpret local authoritative evidence,

decide identity, duplication, or quality,

rank versions,

force conclusions under uncertainty,

execute actions,

bypass Safety, Dry-Run, or Human Approval rules.

All outputs from this subsystem are:

non-authoritative,

explicitly labeled as advisory,

source-cited and auditable,

inert unless explicitly approved through Subsystem 5 (Safety & Human Approval).

When advisory output conflicts with authoritative local evidence:

local evidence always wins,

the conflict must be recorded,

the advisory output must halt and defer.

POSITION IN SYSTEM PIPELINE

This subsystem operates after or alongside authoritative subsystems, but never upstream of them.

It may consume outputs from:

Subsystem 1: Evidence & Fingerprinting Engine

Subsystem 2: Identity Resolution & Cut Logic

Subsystem 3: Quality Assessment (PQ / EC)

Subsystem 4: Duplicate & Mislabel Detection

Subsystem 6: Archive & Catalog Generator

It may NOT modify or replace those outputs.

CORE CAPABILITIES
A) Retrieval-Augmented Generation (RAG)

RAG may be used for:

Descriptive catalog enrichment (AFTER identity is resolved):

cast, crew, synopsis, genres, ratings, external IDs

Disambiguation support (advisory only):

same-title collisions

same-year releases

known cuts / editions lists

Project memory retrieval:

prior QC reports

past decisions

known problematic titles

user-authored notes

RAG MUST NOT be used for:

deciding identity,

deduplication decisions,

quality ranking,

forcing resolution under uncertainty.

All retrieved sources must be cached and recorded.

Each retrieval MUST include:

source identifier,

retrieval timestamp,

excerpt hash,

relevance rationale.

Outputs must be reproducible from the cached retrieval set.

B) Advisory Hypothesis Generation

The subsystem may propose:

candidate identity matches (non-binding),

possible cuts / editions (non-binding),

explanations for

---

## Historical assistant message — `2d2dbc89-c20c-47ed-86fe-061b4138d73f`

Continue and complete Subsystem 8 specification, maintaining the same authority discipline and formality.

Below is a proposed continuation and completion, fully aligned with your safety and non-authoritative constraints.

---

### B) Advisory Hypothesis Generation (continued)

The subsystem may propose (strictly non-binding):

- Candidate identity matches  
- Possible cuts / editions  
- Explanations for observed anomalies  
- Competing interpretations when evidence is incomplete  
- Suggestions for additional evidence to collect  
- Cross-check targets in authoritative subsystems  

All hypotheses MUST:

- Be explicitly labeled as *hypothesis*, *not conclusion*  
- Cite the authoritative artifacts they are derived from  
- Include confidence levels and uncertainty ranges  
- Never collapse multiple hypotheses into a single asserted truth  
- Never suppress minority possibilities  
- Never recommend destructive or corrective action  

Format requirement:

Each hypothesis block must contain:

1. Hypothesis ID  
2. Statement  
3. Supporting authoritative evidence references  
4. Contradictory evidence (if any)  
5. Confidence estimate  
6. What evidence would confirm or falsify it  

---

### C) Memory & Project Continuity Layer

The subsystem maintains an indexed, queryable memory of:

- Prior scan sessions  
- Prior identity resolutions  
- Prior mislabel cases  
- Prior duplicate determinations  
- Prior quality rankings  
- Prior human approvals / rejections  
- User-authored annotations  

This memory is:

- Read-only to all authoritative subsystems  
- Append-only for auditability  
- Versioned  
- Time-stamped  
- Source-attributed  

Memory may be used to:

- Recall precedent cases  
- Highlight previously resolved ambiguities  
- Detect regression or inconsistency across runs  
- Provide historical context to human reviewers  

Memory MUST NOT be used to:

- Override current evidence  
- Bias identity resolution  
- Shortcut fingerprint or content analysis  

---

### D) Human-Facing Explanation & Reporting

This subsystem is responsible for producing:

- Natural language explanations  
- Review summaries  
- Decision rationales  
- Conflict narratives  
- Audit-ready reasoning chains  

All such outputs must:

- Reference authoritative subsystem outputs by ID  
- Never invent evidence  
- Never paraphrase in a way that alters meaning  
- Preserve uncertainty  
- Preserve minority hypotheses  
- Clearly distinguish fact vs inference vs speculation  

Mandatory labeling:

- [FACT] — directly from authoritative evidence  
- [INFERENCE] — logical derivation  
- [HYPOTHESIS] — unverified possibility  
- [EXTERNAL] — RAG-derived contextual info  
- [CONFLICT] — disagreement between sources  

---

### E) Conflict Detection & Deference Protocol

When advisory analysis conflicts with authoritative outputs:

1. Conflict must be explicitly detected.
2. Conflict must be logged with:
   - Subsystem IDs involved
   - Evidence references
   - Nature of disagreement
3. Advisory output must immediately:
   - Stop escalating conclusions
   - Switch to “deference mode”
   - Request human review
4. No synthesis or resolution may be attempted.
5. No “most likely” language may be used.
6. No confidence weighting across authoritative vs advisory sources.

Authoritative evidence always dominates.

---

### F) LoRA / Fine-Tuning Scope (Future)

If LoRA models are introduced, they may be trained only on:

- User-approved local QC reports  
- User-approved decision rationales  
- Public metadata sources  
- Cut/edition taxonomies  
- Known mislabel corpora  

They may be used only to improve:

- Explanatory clarity  
- Hypothesis generation  
- Source linking  
- Terminology normalization  

They MUST NOT be trained to:

- Perform identity resolution  
- Perform quality ranking  
- Perform duplication judgment  
- Replace deterministic engines  

---

### G) Output Contract

All outputs from Subsystem 8 must include:

- Advisory banner:
  “NON-AUTHORITATIVE – FOR HUMAN REVIEW ONLY”
- Source list with hashes
- Subsystem dependency list
- Reproducibility pointer (retrieval cache IDs)
- Confidence and uncertainty disclosure
- Approval state (unapproved / approved / rejected)

---

### H) Pipeline Placement Summary

Subsystem 8:

- Observes, never decides  
- Explains, never resolves  
- Suggests, never enforces  
- Remembers, never overrides  
- Hypothesizes, never concludes  
- Defers, never disputes authority  

It exists to make the system:

- Auditable  
- Reviewable  
- Understandable  
- Legally defensible  
- Scientifically cautious  

Not to make it “smarter,” but to make it **safer, clearer, and accountable**.

---

## Historical user message — `2d09ddcb-8fe4-447d-a1e8-7ff5549b0e74`

Subsystem 8 Patch (Advisory Intelligence Layer)
Add: AdvisoryPacket v1.0 Schema (Only allowed output)

No free-form claims; everything is packaged and explicitly non-authoritative.

Add: RetrievalSet Caching Requirements

Record:

sources

excerpt hashes

retrieval timestamp

retrieval_set_id

Add: Conflict Annotation Rule

If advisory hypothesis conflicts with authoritative evidence:

must mark conflict

must defer/stop

must never recommend action

---

## Historical assistant message — `84e2f22a-9d12-4c48-87d5-cc9711d066fc`

Below is a **clean, lock-ready Subsystem 8 Patch** that integrates your additions precisely, without expanding authority or introducing ambiguity. This is written to the same forensic, contract-grade standard as the other subsystems.

---

## Subsystem 8 Patch  
**Advisory Intelligence Layer (RAG / LoRA)**

### 1. Add: **AdvisoryPacket v1.0 Schema** (ONLY allowed output)

All outputs from Subsystem 8 **MUST** conform to this schema.  
Free-form text, uncapsulated claims, or informal summaries are **strictly prohibited**.

**AdvisoryPacket v1.0 (LOCKED)**

Required fields:

- `advisory_packet_id`
- `created_timestamp`
- `subsystem_version`
- `advisory_banner`  
  - MUST equal:  
    **“NON-AUTHORITATIVE – FOR HUMAN REVIEW ONLY”**
- `dependency_snapshot`
  - authoritative_subsystem_ids[]
  - evidence_object_ids[]
  - policy_snapshot_id
- `retrieval_set_ids[]`
- `advisory_sections[]`

Each `advisory_section` MUST be one of:

- `external_context`
- `hypothesis`
- `explanation`
- `conflict_notice`
- `historical_reference`

Each section MUST include:

- `section_id`
- `section_type`
- `claims[]`

Each `claim` MUST include:

- `claim_id`
- `claim_classification` ∈ {FACT, INFERENCE, HYPOTHESIS, EXTERNAL, CONFLICT}
- `claim_text`
- `supporting_references[]` (IDs only)
- `confidence_estimate`
- `uncertainty_notes`

**Explicit prohibitions:**

- No imperative language  
- No recommendations for action  
- No “most likely” or “best guess” phrasing  
- No merging of hypotheses into conclusions  

---

### 2. Add: **RetrievalSet Caching Requirements**

All RAG activity MUST produce a deterministic, auditable RetrievalSet.

**RetrievalSet v1.0 (REQUIRED)**

Each retrieval operation MUST record:

- `retrieval_set_id`
- `retrieval_timestamp`
- `query_fingerprint`
- `retrieved_sources[]`

Each `retrieved_source` MUST include:

- `source_identifier`
- `source_type` (API, database, document, web, local archive)
- `source_version` (if applicable)
- `excerpt_hash`
- `excerpt_length`
- `relevance_rationale`

Rules:

- RetrievalSets are immutable once created
- Advisory outputs MUST reference RetrievalSet IDs, not live sources
- Outputs MUST be reproducible solely from cached RetrievalSets
- Missing or partial retrievals MUST emit an Evidence Gap notice

---

### 3. Add: **Conflict Annotation Rule** (HARD STOP)

If **any** advisory hypothesis, explanation, or external context conflicts with authoritative outputs:

**Mandatory behavior:**

1. Conflict MUST be explicitly detected.
2. A `conflict_notice` section MUST be added to the AdvisoryPacket.
3. Each conflict MUST include:
   - Conflicting authoritative object IDs
   - Advisory claim IDs involved
   - Nature of the conflict
4. Advisory generation MUST immediately:
   - Halt further synthesis
   - Enter deference mode
   - Avoid confidence weighting
5. The subsystem MUST NOT:
   - Recommend corrective action
   - Suggest overrides
   - Suggest probabilistic resolution
   - Continue hypothesis escalation

**Authoritative evidence always dominates.  
No exceptions.**

---

### 4. Add: **Advisory Inertness Enforcement**

AdvisoryPackets:

- Are inert by default
- Cannot trigger downstream effects
- Cannot enter dedupe, quality, or archive loops
- Cannot influence execution plans
- Cannot bypass Subsystem 5 approval

Any system attempting to consume AdvisoryPacket content **as authority** MUST raise a hard validation error.

---

### 5. Add: **Audit & Traceability Guarantees**

Each AdvisoryPacket MUST be traceable to:

- Exact RetrievalSets
- Exact authoritative objects
- Exact policy snapshot
- Exact subsystem version

Any change to upstream authoritative data:

- INVALIDATES the AdvisoryPacket
- REQUIRES regeneration
- MUST be detectable via hash mismatch

---

### 6. Reinforcement Clause (Explicit)

Subsystem 8 exists to:

- Explain
- Contextualize
- Hypothesize
- Remember
- Assist review

It does **not** exist to:

- Decide
- Resolve
- Rank
- Correct
- Act

This distinction is structural, enforced, and non-negotiable.

---

If you want, the next logical hardening steps would be:

- A **JSON Schema** version of AdvisoryPacket v1.0  
- A **validator contract** for Subsystem 5 to safely ingest AdvisoryPackets  
- A **failure-mode table** for advisory misuse or leakage  
- A **LoRA training approval gate** tied to policy snapshots  

Tell me which one you want to lock down next.

---

## Historical user message — `a050381a-97d3-4ace-a9f6-187151495d1a`

Subsystem 8 (Advisory Intelligence Layer)
Add: Advisory Containment for Quality (LOCKED)

Subsystem 8 may:

summarize QualityObjects

explain why a WINNER won (by citing evidence IDs)

suggest additional probes to reduce UNKNOWN/INDISTINGUISHABLE

Subsystem 8 MUST NOT:

generate a PQ/EC score

recommend a winner without citing Subsystem 3 objects

override Subsystem 3 conclusions with internet opinions

If advisory output conflicts with Subsystem 3:

advisory must halt and flag conflict.

---

## Historical assistant message — `eb9c1d7e-9677-4ed0-891c-57240019660c`

Below is a **lock-ready patch** that integrates *Advisory Containment for Quality* into **Subsystem 8** without expanding authority or creating ambiguity. This is written to be appended verbatim as a hardened rule section.

---

## Subsystem 8 Patch  
### Add: **Advisory Containment for Quality (LOCKED)**

#### Scope

This rule governs **all interactions between Subsystem 8 (Advisory Intelligence Layer)** and **Subsystem 3 (Quality Assessment: PQ / EC)** outputs.

It is **non-negotiable** and **enforced structurally**, not by convention.

---

### Permitted Advisory Interactions with Quality

Subsystem 8 **MAY**:

1. **Summarize existing QualityObjects**
   - Restate PQ / EC outcomes *exactly as recorded*
   - Reference QualityObject IDs and EvidenceObject IDs only
   - Preserve original outcome labels (WINNER / LOSER / INDISTINGUISHABLE / UNKNOWN)

2. **Explain why a WINNER won**
   - Only by:
     - Citing Subsystem 3 QualityObjects
     - Citing their linked EvidenceObject IDs
     - Describing penalty applications already recorded
   - No reinterpretation, extrapolation, or weighting beyond what Subsystem 3 states

3. **Suggest additional probes**
   - Only to reduce:
     - UNKNOWN
     - INDISTINGUISHABLE
   - Suggestions must:
     - Be framed as *possible evidence to collect*
     - Reference which ambiguity they would resolve
     - Never imply likely outcomes

---

### Prohibited Quality Behaviors (HARD BAN)

Subsystem 8 **MUST NOT**:

- Generate, infer, or approximate:
  - PQ values
  - EC scores
  - Penalty magnitudes

- Recommend or imply a winner:
  - Without explicitly citing Subsystem 3 QualityObjects
  - Based on external reviews, ratings, forums, or internet consensus

- Re-rank versions
- Reconcile disagreements using advisory reasoning
- Override, soften, or contextualize away Subsystem 3 conclusions
- Use language implying reassessment (e.g., “should have won,” “arguably better”)

---

### Conflict Handling with Subsystem 3 (MANDATORY HALT)

If **any** advisory explanation, hypothesis, or external context:

- Contradicts a Subsystem 3 QualityObject  
- Suggests a different outcome  
- Introduces external opinion that disputes a recorded quality result  

Then Subsystem 8 **MUST**:

1. Immediately **halt advisory synthesis**
2. Emit a `conflict_notice` section in the AdvisoryPacket
3. Explicitly reference:
   - Conflicting QualityObject IDs
   - Advisory claim IDs involved
   - Nature of the disagreement
4. Enter **deference mode**
5. Request human review (without recommendation)

Subsystem 8 **MUST NOT**:

- Continue explanation past the conflict
- Offer probabilistic language
- Suggest re-evaluation paths
- Compare confidence between sources

**Subsystem 3 is final. Always.**

---

### Output Enforcement

All quality-related advisory content MUST:

- Be packaged exclusively inside an `AdvisoryPacket v1.0`
- Include explicit section labeling
- Cite authoritative object IDs
- Remain inert unless reviewed and approved externally

Any system that attempts to treat advisory quality commentary as authoritative MUST raise a **hard validation error**.

---

### Reinforcement Statement (Explicit)

Subsystem 8 may **explain quality**.  
It may **not judge quality**.

Subsystem 3 establishes quality truth.  
Subsystem 8 only helps humans understand it.

This boundary is **structural**, **auditable**, and **irreversible**.

---

If you want to continue hardening, the next highest-value additions would be:

- A **Quality Explanation Template** (canonical phrasing rules to prevent subtle bias)  
- A **Probe Suggestion Whitelist** (allowed probe classes only)  
- A **Cross-Subsystem Validator** ensuring AdvisoryPackets cannot smuggle inferred scores  

State which one you want to lock next.
