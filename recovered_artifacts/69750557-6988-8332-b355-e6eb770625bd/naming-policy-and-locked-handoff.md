## Original message 097876ae-031a-497b-be11-a32e736c5cbd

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

---

## Original message 8ad1268a-d30a-4aec-809d-f8eb8e023ffb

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

---

## Original message 719ff605-347f-4768-b60d-c2e66cd42d4f

Understood. I’ll **drill down and lock decisions**, not ask questions.  
Below are **explicit, concrete hardening decisions** for **Subsystem 6a (Naming & Presentation Policy)**. These are written as **final policy**, suitable to hand off to 6b.

---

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

---

## Original message 8b15c16e-8ab0-4474-a36c-6226ec8de252

Acknowledged. **Subsystem 6a — Naming & Presentation Policy** is now **LOCKED and FROZEN** as a design/spec reference.

### ✅ Lock State (Final)
- **DESIGN COMPLETE**
- **CONCEPTUAL SCOPE LOCKED**
- **GOVERNANCE APPLIED**
- **NO further design changes permitted in this chat**
- **NO implementation work will occur here**

### ✅ Authoritative Outputs of 6a (now frozen)
These are the binding requirements to carry into **Subsystem 6b**:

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

---

## Original message 05688294-e207-42e4-a64c-9cd7fafc00f1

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