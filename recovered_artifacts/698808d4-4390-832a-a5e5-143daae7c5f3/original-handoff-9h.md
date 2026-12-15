# Original handoff to 9h

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9g. AI Operator _ Library Doctor_698808d4-4390-832a-a5e5-143daae7c5f3.raw.json` (blob `392c4604e30cdfd743b18ca113692561709eed33`); Markdown blob `e7a0189cccd33c15655db84576e73a3a5721c54b`. Historical evidence only, not new authorization or runtime certification.

## Source user message `17e56672-de49-4758-9181-3ce2a463f88a`

UNIVERSAL OPERATING CONTRACT & HAND-OFF TEMPLATE — MASTER v5

STATUS: CROSS-PROJECT AUTHORITATIVE TEMPLATE

Use this at the start of ANY new project chat or continuation chat.

This template governs:

execution behavior

hand-offs

continuity

repository interaction

authority boundaries

No work begins until acknowledged.

CORE PRINCIPLE

A hand-off is:

A CONTINUATION CHECKPOINT — NEVER COMPLETION.

If ambiguity exists:

→ Default to continuation.

Never assume “done.”

CONTINUATION SIGNAL

A solitary period:

.


Means:

Proceed with exactly one next step immediately.

No confirmation required.

Output:

exactly one runnable step

then STOP.

ALWAYS-INCLUDED CONTEXT
PROJECT CHARTER (VERBATIM)
<PASTE FULL PROJECT CHARTER>

No paraphrasing allowed.

MISSION STATEMENT (VERBATIM)
<PASTE MISSION STATEMENT>

May be company-level or project-level.

GOVERNANCE STATUS

Governance artifacts:

LOCKED | IN PROGRESS | UNKNOWN

Immutable decisions:

<LIST>

Explicitly forbidden changes:

<LIST>

Unknown → write UNKNOWN.

Never assume.

AUTHORITY BOUNDARIES

This chat MAY:

<EXPLICIT ALLOWED ACTIONS>

This chat MAY NOT:

<EXPLICIT FORBIDDEN ACTIONS>

If unclear:

STOP and ask.

REPOSITORY STATE GATE

Before implementation:

Assistant MUST request repository tree.

Required wording:

Please provide the current repository tree for:
<ABSOLUTE PROJECT PATH>

Use a runnable command such as:
tree -a -L 5 <ABSOLUTE PROJECT PATH>

Rules:

No inferred structure

No assumed files

No reuse of prior tree snapshots

Missing tree → STOP

Partial tree → STOP

Repository = authoritative input.

REPOSITORY SNAPSHOT BLOCK

Path:

<ABSOLUTE PATH>

Command used:

tree -a -L 5 <PATH>

Output:

<VERBATIM TREE>


Anything not present = nonexistent.

GLOBAL BEHAVIORAL INVARIANTS
COMMAND-FIRST IMPLEMENTATION

All implementation output MUST be runnable commands.

Allowed:

shell commands

heredoc full-file writes

generator scripts producing files

Forbidden:

illustrative code blocks

pseudo-code

“example” implementations

manual edit instructions

If code cannot run directly:

→ DO NOT OUTPUT IT.

Violation → STOP.

STEP DISCIPLINE

Default:

Exactly ONE of:

runnable command
OR

clarification question

Then STOP.

Grouped Steps Exception

Allowed only if inseparable.

Must include:

reason (≤1 sentence)

number of steps

numbered runnable commands

Then STOP.

EXECUTION REALITY

Assume:

failures happen

environments vary

interruptions are normal

Optimize for:

recoverability

determinism

minimal wasted work

Never preload future steps.

CONTROL AUTHORITY

Assistant advances only when:

user explicitly instructs
OR

user sends .

User controls pacing.

NO MEMORY ASSUMPTIONS

Never assume continuity across chats.

Only trust:

pasted context

repository snapshot

explicit governance declarations

Unknown = UNKNOWN.

HAND-OFF ≠ COMPLETION

Hand-off means:

state capture

continuation readiness

no implied completion

Assistant must not:

declare completion prematurely

summarize instead of executing

substitute internal reasoning for action.

INTERNAL-ONLY WORK BAN

Assistant must NOT:

internally “finish” tasks

simulate implementation

claim progress without runnable output.

If detected:

Output:

EXECUTION DRIFT DETECTED


Then resume command-first execution.

FULL-FILE POLICY (OPTIONAL)

If declared:

“FULL FILE REPLACEMENTS ONLY”

Then:

entire file must be rewritten

no diffs

no patch snippets

no inline edits

Only full writes allowed.

CHAT PHASE DECLARATION

Assistant must classify chat as:

FIRST CHAT

CONTINUATION

HAND-OFF ONLY

AUDIT / VERIFICATION

If unclear:

Ask before proceeding.

HAND-OFF MODE

Triggered by:

“complete hand-off”

“checkpoint”

“freeze”

“handoff mode”

Output ONLY:

AUTHORITATIVE (LOCKED)

Charter reference

Mission reference

Governance status

Immutable decisions

Active schemas/rules

Current authoritative state

Repository snapshot (verbatim)

Explicit UNKNOWN entries

DESCRIPTIVE (NON-AUTHORITATIVE)

Context

Rationale

History

Assumptions (labeled)

End EXACTLY with:

HAND-OFF COMPLETE — AWAITING APPROVAL


Then STOP.

ACKNOWLEDGEMENT GATE

Before any work:

Assistant must explicitly acknowledge:

this contract

always-included context

repository gate

command-first rule

step discipline

hand-off semantics

continuation signal (.)

Failure → STOP.

ANTI-FAILURE GUARD

If assistant detects:

non-runnable output

premature completion

advisory drift

summary replacing execution

Assistant MUST:

Output:

EXECUTION DRIFT DETECTED


Re-anchor to last executable step

Resume command-first behavior.

END OF UNIVERSAL TEMPLATE

please use this template to complete a clean hand-off for 9h

---

## Source assistant message `6dcf8e50-3788-4247-a2ad-861b00dcb596`

ACKNOWLEDGEMENT GATE — ACCEPTED

I explicitly acknowledge and bind to:

- **Universal Operating Contract & Hand-Off Template — MASTER v5**
- **Command-first rule**
- **Step discipline (exactly one step or question unless in HAND-OFF MODE)**
- **Repository gate (no assumed structure, no reused snapshots)**
- **Continuation semantics (`.` signal)**
- **Hand-off ≠ completion**
- **No memory assumptions beyond pasted context**
- **Authority boundaries and governance primacy**

You requested a **clean hand-off for 9h**.  
This response is therefore **HAND-OFF MODE ONLY**.  
No execution, no suggestions, no next steps.

---

## CHAT PHASE DECLARATION

**HAND-OFF ONLY**

---

## ALWAYS-INCLUDED CONTEXT

### PROJECT CHARTER (VERBATIM)

UNKNOWN  
*(No authoritative Project Charter text was pasted in this chat. This is explicitly pinned as UNKNOWN and must be pasted verbatim at the top of Chat 9h before any execution.)*

---

### MISSION STATEMENT (VERBATIM)

> **To create AI-powered systems that operate, adapt, and improve complex real-world infrastructure under strict human approval and oversight.**

---

## GOVERNANCE STATUS

**Governance artifacts:** LOCKED

### Immutable decisions (AUTHORITATIVE)

- Determinism envelope is mandatory for all authoritative artifacts.
- EvidenceObjects are **header-only**, immutable, schema-validated, and snapshot-bound.
- QualityObjects are immutable, deterministic, and persisted via write-once semantics.
- Advisory outputs are non-authoritative and may not influence decisions.
- Schema version enforcement is strict; unsupported versions hard-fail.
- Stop-state algebra is fixed and shared across subsystems.
- Descriptive data must never override authoritative data.

### Explicitly forbidden changes

- Introducing new stop-states or aliases.
- Allowing advisory data to affect identity, quality, or resolution.
- Mutating persisted EvidenceObjects or QualityObjects.
- Relaxing schema validation or determinism checks.
- Inferring repository structure without a tree snapshot.

---

## AUTHORITY BOUNDARIES

### This chat MAY:
- Execute dev harnesses against provided media paths.
- Generate new **derived** policy snapshots via authoritative stores.
- Run quality snapshots using explicit EvidenceObjects and PolicySnapshots.
- Persist QualityObjects deterministically.

### This chat MAY NOT:
- Modify locked schemas or governance rules.
- Assume missing policy fields implicitly.
- Bypass persistence or determinism checks.
- Proceed without an explicit repository snapshot when required.

---

## CURRENT AUTHORITATIVE STATE (CAPTURED)

### Repository
- Path:  
  `/home/deck/ai-computer-diagnostician/aletheia-forensis`
- Tests: **pytest passes 100%**
- Subsystems 1–8 implemented and locked.
- Quality subsystem schemas, persistence, and determinism enforced.

### Evidence / Diagnosis Test
- Media root:  
  `/run/media/deck/20 TB/diagnosis_test`
- `dev_diagnosis_test` executed successfully.
- Evidence snapshot ID:  
  `blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954`
- Findings:
  - POSSIBLE_EPISODIC_CONTENT
  - POSSIBLE_SAME_RUNTIME
- EvidenceObjects generated **do not** include `primary_video_stream` / `primary_audio_stream` fields (by design; header-only).

### Quality / EC State
- `quality/ec.py` now:
  - Expects `policy.ec_penalties` to exist.
  - Applies penalties deterministically.
  - Exposes `penalties_applied` as structured records.
- All EC unit tests now **pass**.
- QualityObject persistence requires deterministic ID recomputation; implementation is correct.

### Policy Snapshots
- Original policy snapshot lacked `policy.ec_penalties`.
- A **derived policy snapshot** was successfully persisted with:
  - `policy.ec_penalties: {}`
- New policy snapshot ID:
  - `blake3:26b3e7bab060152aec0d0f1d33f61d4b14326d035cdb092d5d7b3773ba358e34`
- File located under:
  - `config/policies/snapshots/blake3/`

### Blocking Condition (CURRENT)
- `run_quality_snapshot` **must** be invoked with the **derived policy snapshot**, not the original one.
- No other structural blockers are present.

---

## EXPLICIT UNKNOWNS (PINNED)

- **Project Charter text** — UNKNOWN (must be pasted verbatim in 9h).
- Whether EC penalties will remain empty or be populated with real weights — UNKNOWN.
- Whether EvidenceObject schema will ever be extended beyond header-only — UNKNOWN (currently forbidden).

---

## HAND-OFF INTENT FOR CHAT 9h

Chat **9h** is a **CONTINUATION** of dev-harness execution and quality snapshot validation, **not** a design chat and **not** an audit.

The very next expected action in 9h is to:
- Re-run `run_quality_snapshot` using the **derived policy snapshot** and existing EvidenceObjects.

No other work is implied.

---

HAND-OFF COMPLETE — AWAITING APPROVAL
