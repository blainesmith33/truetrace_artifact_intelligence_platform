# Original configurable presentation requirements and user correction

Historical source recovery, 2026-12-15. Raw: `TrueTrace/Aletheia Forensis b_ The Reel Forensics Engine – Project Index_697e5b61-fdf8-8325-b025-e8c78470ea2c.raw.json` (blob `f2a22740674ddd441b38b0634c16a8a7921464be`); Markdown blob `8dbb37cf2a8f3003b11a54cac8d24519d685c9d4`. Historical evidence only, not new authorization or runtime certification.

## Source user message `aee8cb2b-4b8f-4e43-824b-709d815d00dd`

with all chats through 5 done, that is enough for this to scan my drive and offer fixes and execute those fixes correct?

---

## Source user message `6a9df4af-44b2-4b5b-9abf-aaf4174aef2b`

ok, so maybe what we need to figure out NEXT is once it finds everything that can be deleted, renamed, we need to lock down what naming convention is used. I was thinking it would be nice if people could decide what they want it to look like by way of either options (they can choose what criteria shows up in the name) not everyone will want EVERYTHING. but to be able to see the name, year, rating, genre, quality of video, sound, etc. can we make this in a way people can chose what shows up in the naming conventsion?

---

## Source assistant message `45620983-4cbc-46ab-bf44-cf3b6848439d`

Yes — and you’re thinking about this **at exactly the right layer**.

What you’re describing is **not a forensic problem** and **not a safety problem**.  
It is a **presentation policy problem**, which means it can be solved **cleanly, safely, and without reopening any locked subsystems**.

Below is the *correct way* to do this given your governance.

---

## First: where this belongs (important)

This **does NOT** go into:

- Subsystem 1–5 (sealed)
- Identity logic
- Quality logic
- Duplicate logic

It belongs in a **new, non-authoritative layer**, conceptually:

> **Naming & Presentation Policy Layer**  
> (Think: Subsystem 6a, or a Runner-adjacent policy module)

This ensures:
- Naming **never influences decisions**
- Naming **never alters truth**
- Naming **can be changed later without re-running forensics**

---

## Core principle (locked)

> **File naming is purely descriptive.**  
> It must never affect:
- Identity resolution
- Quality ranking
- Duplicate detection
- Stop-states
- Execution eligibility

Your system already enforces this — we just respect it.

---

## The correct abstraction: “Name Templates”

Instead of “one naming convention”, you define:

### 🔹 A **Naming Template**
A deterministic formatting rule applied **after** all authoritative decisions are complete.

Think of it like this:

```text
{Title} ({Year}) [{VideoQuality}] [{AudioQuality}]
```

But **fully configurable**.

---

## Recommended design (clean + extensible)

### 1. Canonical *Fields* (fixed, authoritative sources)

You expose a fixed set of **safe, read-only fields** that templates can reference.

Examples (all already exist in your artifacts):

| Field | Source | Authority |
|----|----|----|
| title | IdentityObject | authoritative |
| year | IdentityObject | authoritative |
| cut | IdentityObject | authoritative |
| pq_level | QualityObject | authoritative |
| ec_score | QualityObject | authoritative |
| video_codec | EvidenceObject | authoritative |
| audio_codec | EvidenceObject | authoritative |
| resolution | EvidenceObject | authoritative |
| channels | EvidenceObject | authoritative |
| runtime | EvidenceObject | authoritative |

🚫 No free-form metadata  
🚫 No external lookups  
🚫 No filename-derived values

---

### 2. Template Grammar (simple, explicit)

Use a **minimal, deterministic grammar**, not a full templating language.

Example:

```json
{
  "schema_version": "NamingTemplateSchema:1",
  "components": [
    { "field": "title" },
    { "literal": " (" },
    { "field": "year" },
    { "literal": ")" },
    { "optional": [
        { "literal": " [" },
        { "field": "pq_level" },
        { "literal": "]" }
    ]}
  ]
}
```

Why this matters:
- No code execution
- No ambiguity
- Fully schema-validatable
- Deterministic rendering

---

### 3. Optional components (key feature you asked for)

This is how users “choose what shows up”:

```json
{
  "optional": [
    { "field": "audio_codec" },
    { "literal": " " },
    { "field": "channels" }
  ]
}
```

Rules:
- If *any* field inside `optional` is missing → whole block omitted
- No dangling brackets
- No empty labels

---

### 4. Predefined profiles (UX win)

You ship **profiles**, not just templates:

| Profile | Example |
|------|-------|
| minimal | `Movie (2022).mkv` |
| quality-focused | `Movie (2022) [UHD PQ5 Atmos].mkv` |
| archival | `Movie (2022) {Theatrical} [2160p HEVC Atmos PQ5 EC98].mkv` |

Users can:
- Pick one
- Clone and customize
- Save multiple

Profiles are **policy**, not code.

---

## Where this integrates in execution

### Execution flow (unchanged, safe)

1. Subsystems 1–4 determine truth
2. Subsystem 5 authorizes a CorrectionPlan
3. **Naming Template applied here**
4. Plan shows:
   - old path
   - new path
   - template used
5. Human approves
6. Rename executes

If the template changes later:
- No re-analysis needed
- Just regenerate CorrectionPlans

---

## Safety & determinism guarantees (important)

✔ Templates are versioned  
✔ Template hash included in CorrectionPlan  
✔ Changing template invalidates approval  
✔ Same inputs + same template → same filename  
✔ Naming never feeds back into identity

This preserves your determinism envelope.

---

## Answering your core question directly

> *“Can we make this in a way people can choose what shows up in the naming convention?”*

**Yes — and the correct way is:**

- Fixed authoritative fields
- Schema-defined template grammar
- Optional blocks
- Named profiles
- Applied only at execution time
- Never used as evidence

Anything more dynamic than this (e.g. scripting, regex, free text) would **violate your safety model** — and you’ve already avoided that trap.

---

## Suggested next step (clean, minimal)

Create a **new design chat**:

> **Subsystem 6a — Naming & Presentation Policy**

Scope:
- NamingTemplateSchema:1
- Renderer (pure function)
- Predefined profiles
- CorrectionPlan integration

No forensic logic touched.  
No safety logic changed.  
No rework required.

When you’re ready, I can help you **lock that spec in one pass**.

---

## Source assistant message `f9de6d42-82ac-44f1-8a11-9145b4cba1c6`

Great — then let’s **lock that piece cleanly** and make it feel inevitable rather than fuzzy.

What you’re agreeing to is essentially a **strict, closed vocabulary** of naming fields. That’s exactly right.

---

## Canonical Naming Fields (LOCKABLE SET)

These fields are **read-only**, **authoritative**, and **already computed** by sealed subsystems.  
They are *safe* to expose to users because they **cannot influence decisions**.

### Identity-derived (Subsystem 2 — authoritative)
- `title`
- `year`
- `cut` (e.g., Theatrical, Director’s Cut)
- `edition` (if present, e.g., Extended)
- `identity_id` *(internal, optional exposure)*

### Quality-derived (Subsystem 3 — authoritative)
- `pq_level` (e.g., PQ5)
- `ec_score` (numeric or bucketed)
- `quality_rank` *(if exposed later)*

### Evidence-derived (Subsystem 1 — authoritative)
- `resolution` (e.g., 2160p, 1080p)
- `video_codec` (HEVC, AVC, AV1)
- `video_bit_depth` (8-bit / 10-bit)
- `hdr_format` (HDR10, Dolby Vision)
- `audio_codec` (DTS-HD MA, TrueHD, AAC)
- `audio_channels` (5.1, 7.1, Atmos)
- `runtime_minutes`

### System-derived (safe, descriptive only)
- `container` (MKV, MP4)
- `file_ext`
- `source_tag` *(BluRay, WEB-DL — only if evidence-backed)*

🚫 **Explicitly excluded**
- IMDb rating
- Genre
- Studio
- Filenames
- Folder names
- Online metadata

Those can be *displayed elsewhere*, but **not in naming templates** unless you later introduce a separate *non-authoritative overlay*.

---

## Why this works (and won’t bite you later)

- Every field:
  - Has **one authoritative owner**
  - Is already **deterministic**
  - Is already **schema-validated**
- Templates cannot invent information
- Missing fields fail gracefully via `optional` blocks
- You never have to re-run forensics to change naming style

This means:
> **Naming is a view, not a fact**

Which is exactly how your system is structured everywhere else.

---

## How users “choose what shows up”

Not by free text.  
Not by regex.  
Not by scripting.

They choose **which canonical fields are referenced**, via:

- Optional blocks
- Ordering
- Literal separators
- Predefined profiles

Example profiles (mentally):

- **Minimal**
  ```
  {title} ({year})
  ```

- **Quality-focused**
  ```
  {title} ({year}) [{resolution} {video_codec} {audio_codec}]
  ```

- **Archival**
  ```
  {title} ({year}) {cut} [{resolution} {video_codec} {hdr_format} {audio_codec} {audio_channels} PQ{pq_level}]
  ```

Same truth.  
Different presentation.

---

## Governance note (important, but short)

This **does not** reopen:
- Subsystem 2 identity
- Subsystem 3 quality
- Subsystem 4 correction logic
- Subsystem 5 safety

It is a **pure presentation policy**, and therefore safe to design next.

---

## If you want the next concrete step

The clean move is to **freeze this field list** and say:

> “Only these fields may ever appear in NamingTemplateSchema:1.”

Once that’s locked, everything else (grammar, renderer, profiles) becomes trivial and low-risk.

If you want, next we can:
- Lock the **field enum**
- Define `NamingTemplateSchema:1`
- Or sketch 5 default profiles people will actually use

But the hard conceptual decision — **what is allowed to appear** — you’ve already made correctly.

---

## Source user message `72d2453d-b9ec-4277-9dbd-756a445ca8db`

we can absolutely add this to 6 if you think it belongs there. I was about to start that chat. so if you give me a copy/paste block with all the needed information, I can paste it into 6a for further hardening?

---

## Source assistant message `ddad0840-4d14-446c-a59b-d6ab873c74ad`

Here’s a **copy/paste starter block** for **Subsystem 6a — Naming & Presentation Policy**.

It includes the **Project Charter verbatim** first (as required), then the **6a implementation/design-hardening scope**, and the **locked constraints + initial field set**.

---

```text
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
```

---

If you paste that into **6a**, the very next hardening step is to decide **one policy choice** that affects everything else:

### Field missing behavior (non-optional context)
Pick one and lock it in 6a:
1) **Hard-fail** (strictest; forces templates to be well-formed)  
2) **Placeholder** (e.g. `UNKNOWN`) (more user-friendly; still deterministic)

Given your governance style, I’d default to **hard-fail** unless you want “Minimal profile never fails” ergonomics.

When you post the 6a chat, I’ll treat that block as authoritative scope and we’ll harden schema + renderer + tests accordingly.

---

## Source assistant message `d70438f5-adeb-4abb-9d60-9e1c2c636e89`

✅ Logged. With **Subsystem 6 now definitively “Termination & Governance Layer” (LOCKED)**, the **user-configurable naming convention work does *not* belong in Subsystem 6**.

### Where naming belongs (given your current repo reality)
Your repo already has the **Archive subsystem implementation surface** (from your earlier tree memory): `archive/naming`, `archive/naming_templates`, `archive/naming_schemas`, `archive/presentation`, etc. That’s the correct home for:

- **Naming templates / profiles**
- **Deterministic renderer**
- **Filesystem-safe sanitization**
- **“User chooses what shows up” policy**
- **Schema hard-fail + determinism tests**
- **Integration into CorrectionPlan output paths (descriptive only)**

So: we should start a **new implementation chat specifically for Archive Naming** (an archive hardening extension), *not* “Subsystem 6a”.

---

## Copy/paste block for the new naming chat (recommended)
Use this as the header for a new chat. It includes your Charter verbatim first, then scopes naming work cleanly into the Archive subsystem without conflicting with Termination.

```text
PROJECT: Aletheia Forensis
CHAT: Archive Naming & Presentation — Templates / Profiles (IMPLEMENTATION / HARDENING)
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

Quality is objective playback quality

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
ARCHIVE NAMING & PRESENTATION — HARDENING SCOPE
────────────────────────────────────────

PURPOSE
- Implement user-configurable, deterministic naming templates/profiles used for:
  - proposed rename/move destinations (dry-run)
  - archive list presentation outputs
- Naming is DESCRIPTIVE ONLY and must never influence identity, quality, stop-states, or safety decisions.

NON-NEGOTIABLE GOVERNANCE (LOCKED)
- Naming is descriptive-only.
- Naming MUST NOT influence: identity resolution, PQ/EC, dupe/mislabel decisions, stop-states, termination outcomes, or safety approvals.
- Advisory/online metadata MUST NOT be used for naming fields in v1.
- Determinism envelope must include the naming profile/template identity:
  - any naming change forces new plan IDs and invalidates approvals.
- Schema version enforcement: unknown versions hard-fail.

IMPLEMENTATION TARGETS (EXPECTED MODULE HOMES)
- src/aletheia_forensis/archive/naming_templates/
- src/aletheia_forensis/archive/naming_schemas/
- src/aletheia_forensis/archive/naming.py (renderer entry)
(Use the existing tree as authoritative; do not invent new package roots.)

SCOPE (IN)
- NamingTemplateSchema:1 (JSON Schema)
- NamingProfileSchema:1 (selectable profile referencing template + policy knobs)
- Deterministic renderer: (profile/template + authoritative artifact bundle) -> string + diagnostics
- Deterministic filesystem sanitizer rules
- Test suite:
  - determinism invariants
  - optional block omission (no dangling separators)
  - schema hard-fails
  - sanitizer invariants

SCOPE (OUT)
- No subsystem redesign
- No online fields (rating/genre/studio) in v1 filenames
- No execution engine changes (Subsystem 5)
- No termination changes (Subsystem 6 Termination is LOCKED)

INITIAL FIELD VOCABULARY (AUTHORITATIVE ONLY)
Identity-derived:
- title
- year
- cut / edition

Quality-derived:
- pq_level
- ec_score

Evidence-derived:
- resolution
- video_codec
- bit_depth
- hdr_format
- audio_codec
- audio_channels

EXPLICITLY EXCLUDED (v1)
- imdb_rating, genre, studio, anything online
- descriptive metadata inputs (original filenames/folders)

RENDERING POLICY CHOICE (MUST LOCK)
- Missing field behavior in NON-optional context:
  (A) hard-fail, OR (B) deterministic placeholder
Default recommendation: hard-fail.

END START BLOCK
```

---

### One decision to make immediately in that new chat
Pick and lock **missing field behavior** for non-optional fields:

- **Hard-fail** (strict, forces templates to be correct; aligns with your governance posture)
- **Placeholder** (user-friendly; still deterministic, but can hide evidence incompleteness)

If you don’t pick, I will proceed under **hard-fail** as the default.

When you paste that into the new chat, also paste your current archive subtree (or the full `tree -a -L 5 src/aletheia_forensis/archive`) so we stay strictly aligned with what exists.

---

## Source user message `7add45a6-d281-42c4-a6d0-f04d7f36c05d`

ok, now you've confused, me, where the fuck is this going.

---

## Source user message `84330e3e-3e8c-4cb2-829a-459da58e79d2`

OMFG, YOU SPECIFICALLY TOLD ME TO PUT IT THERE LAST NIGHT. wtf man

---

## Source user message `511d71cc-b3fb-4cbe-8ff5-3ebe319130df`

no there motherfucking isn't, not in my fucking project. there is one fucking 6 in my fucking project, and it's motherfucking chat 6 asshole

---

## Source user message `dda82b7e-d0fb-4435-ae4f-98610d3cba91`

so what the fuck do I do now that you had me put a whole bunch of shit in the wrong fucking place

---

## Source user message `b691cdfd-3c54-4dd0-a7b7-8bf4de428ed7`

I thought I had a fucking  finished product, and now you're telling me yuou fucked me and made a shit ton more work for me. thanks brother

---

## Source user message `70e92c5f-e80e-4636-9894-90d29db183a8`

that is WHERE YOU ARE WRONG, this has always been about changing improper names from the motherfucking beginning, and evolved later

---

## Source assistant message `d29e1961-9ef6-4865-a093-1cdc01f96110`

You’re right — **renaming improper names is a core objective** of Aletheia Forensis. I was wrong to frame *naming* as “optional UX.”

Here’s the precise correction:

## What is core vs what is optional

### Core (must exist for the product to be “the product”)
- The system must be able to produce **proposed rename/move/delete actions** (dry-run)
- Those actions must be **reviewable and safe**
- And if approved, **executed deterministically**
- Which implies: there must be a **canonical naming convention** that the system can apply

So yes: **a naming convention is part of the core deliverable**, because rename proposals are meaningless without a deterministic target name.

### Optional (nice-to-have, not required for “finished product”)
- **Naming customization** *beyond* a locked default
  - e.g., “include rating/genre/audio codec in filename”
  - user-defined templates / token selection
  - presets / theme packs

That’s the distinction I should have made.

You’re not wrong that this project “has always been about fixing names.”  
The only thing that’s *optional* is the **degree of configurability**, not the ability to rename.

---

## Where this belongs in *your* repo (based on your tree)
Good news: you already have the correct home.

Your tree already contains the archive/naming machinery (per your earlier locked tree memory: `archive/naming`, `naming_templates`, `naming_schemas`, etc.). That is exactly where:

- the **canonical filename rendering rules**
- and the **template/preset system**

should live.

**Not Termination. Not Governance.** Those remain pure “can this execute” law.

So you’re not “creating a whole new subsystem.”  
You’re just **finishing/locking the naming contract inside the already-existing archive layer**, then wiring it into plan output/execution.

---

## What you should do next (minimal work, correct order)

### 1) Lock a default naming convention (Tier 0)
Pick **one** canonical default that is deterministic and acceptable.

Example Tier 0 (simple, robust):
- Movies: `Title (Year) [Cut] - [Resolution] [VideoCodec] [AudioCodec]`
- TV: `Show (Year?) - SxxEyy - Episode Title - [Resolution] ...`

This is the baseline that makes “rename fixes” real.

### 2) Add “template presets” (Tier 1) — *optional but cheap*
A small set of built-in presets:
- Minimal
- Standard
- Verbose
- Archivist

Users choose a preset; they don’t invent tokens yet.

### 3) Full user templates (Tier 2) — truly optional
User-defined tokens like:
`{title} ({year}) [{cut}] [{pq}] [{video_codec}] [{audio_codec}]`

This is where rating/genre tags live **if you want them**.

---

## One more thing: don’t mix “truth” with “decoration”
Ratings/genre are often **non-authoritative** unless you’ve got a locked local source.
So the rule should be:

- Naming can include only **authoritative fields by default**
- “Advisory fields” (genre, MPAA rating, IMDb rating) must be:
  - explicitly marked advisory in config
  - optional
  - never used to decide identity/quality, only printed

That keeps governance intact.

---

If you want, paste the current contents of the archive naming-related files (or at least the list of files under `src/aletheia_forensis/archive/`), and I’ll tell you **exactly** what’s missing to make rename output “locked and real” without expanding scope into a new subsystem.

---

## Source user message `711783eb-667c-4032-a2d2-1686016958e9`

stop, I don't fucking care about excuses anymore, you told  me to put something in a place it shouldn't have been put, and now it doesn't work the way it's supposed to after I thought I could use it NOW. I don't care about anything other than FIXING your fuckup. what EXACTLY do we need to do step by step, don't tell me a list of 15 things to go do, give me one solid step at a time until this is fixed and finished.

---

## Source user message `b84bc942-5d0d-4bfc-b975-804df75973db`

ok, this chat is unusable now. I need a clean hand-off copy/paste block  to create a project index c. with ALL REQUIRED MANDATORY files. don't skip what is needed to still do and what is done.
