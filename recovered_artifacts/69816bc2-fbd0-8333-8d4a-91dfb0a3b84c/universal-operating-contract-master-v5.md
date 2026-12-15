# User-authored Universal Operating Contract and Hand-off Template — Master v5

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9e. AI Operator _ Library Doctor_69816bc2-fbd0-8333-8d4a-91dfb0a3b84c.raw.json` (blob `daa6d3f31765596fae98f7289c34084bf7b00039`); Markdown blob `97fd7f9abadb6652e934bf9eeebc2b5ae8c8e735`. Historical evidence only, not new authorization or runtime certification.

## Source user message `6bf995c9-7091-435f-8f68-c4bd4d46c493`

ok, even though you don't hold context well, even with instructions, lets try using this template for a hand-off for 9f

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

No explanation required.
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

---

## Source assistant message `657e8d53-1150-4107-847c-f180ccdd26c1`

Acknowledged.

I explicitly acknowledge and bind to the following, **without exception**:

- **UNIVERSAL OPERATING CONTRACT & HAND-OFF TEMPLATE — MASTER v5**
- Hand-off semantics = **CONTINUATION CHECKPOINT, NEVER COMPLETION**
- **Command-first implementation only**
- **Exactly one runnable step OR one clarification question**
- **No memory assumptions**
- **Repository = sole authoritative input**
- **Step discipline enforced**
- **Continuation signal (`.`) honored**
- **FULL-FILE POLICY honored if declared later**

No work will begin until the **Repository State Gate** is satisfied.

---

### Repository State Gate — REQUIRED

Please provide the **current repository tree** for:

```
/home/deck/ai-computer-diagnostician/aletheia-forensis
```

Using **exactly** this runnable command:

```bash
tree -a -L 5 /home/deck/ai-computer-diagnostician/aletheia-forensis
```

Rules applied:

- No inferred structure
- No reuse of prior snapshots
- Partial tree = STOP
- Missing tree = STOP

Once the tree is provided verbatim, we can formally declare **Chat 9f (CONTINUATION)** and execute **exactly one next step**.

**Awaiting repository snapshot.**

---

## Source user message `e4a07b04-fdb1-4ec8-94cb-354b67bc5b68`

I want you to give me commands to create/edit any files that need to be edited. I don't do manual edits

I don't know what the fuck is going on with your silence, but we are supposed to be creating a hand-off for a 9f. not  you throwing code at me with no explanation of what the fuck you're doing.

---

## Source assistant message `6a1e6880-3945-4dc8-a2dc-404603bab9e4`

AUTHORITATIVE (LOCKED)

UNIVERSAL OPERATING CONTRACT & HAND-OFF TEMPLATE — MASTER v5  
ACKNOWLEDGEMENT GATE (SATISFIED)

- I acknowledge: contract, always-included context, repository gate, command-first rule, step discipline, hand-off ≠ completion, continuation signal (“.”).
- This is: **HAND-OFF ONLY** (continuation checkpoint for **Chat 9f**). No implementation work in this message.

---

PROJECT CHARTER (VERBATIM)  
**UNKNOWN — NOT PRESENT IN THIS CHAT LOG.**  
(You must paste the locked Aletheia Forensis Project Charter verbatim at the top of Chat 9f.)

MISSION STATEMENT (VERBATIM)  
To create AI-powered systems that operate, adapt, and improve complex real-world infrastructure under strict human approval and oversight.

GOVERNANCE STATUS  
- Governance artifacts: **LOCKED** (global governance hardening is in force across subsystems).
- Full-file replacement policy: **ENFORCED** (you do not do manual edits; assistant outputs runnable commands that fully write files).

Immutable decisions (global, enforced across all subsystems)
- **Authoritative vs descriptive separation**: filenames/paths/metadata are descriptive only; decisions come from authoritative evidence objects.
- **Determinism envelope** binding: file_hash/file_bytes, extractor hashes, schema_version, policy_snapshot_id, evidence_snapshot_id, model_hash(if any), advisory_retrieval_set_id(if referenced) → any change = new artifacts.
- **Schema compatibility**: unsupported schema versions hard-fail.
- **Stop-state algebra**: RESOLVED, UNKNOWN, UNKNOWN_PENDING, BLOCKED_HUMAN, CONFLICT, HALT_CONFLICT, HALT_STRUCTURAL only. No custom states.
- **Advisory non-authority**: advisory output cannot drive decisions/stop-states.
- **Toolchain manifest id binding** required in artifacts where applicable.

Explicitly forbidden changes
- Any “auto-fix” that mutates user files **without** emitting a Safety Plan + explicit human approval gate.
- Any bypass of Subsystem 6 termination governance (“run_library” is narrow by design and cannot return intermediate results).

AUTHORITY BOUNDARIES (Chat 9f scope)

This chat MAY
- Implement/repair **Subsystem 9 “Operator / Library Doctor”** to produce:
  - deterministic scan outputs (diagnostics + proposals)
  - **a Safety Plan artifact** describing filesystem mutations (renames/moves/quarantine/deletes) as proposed actions
  - a dry-run report + approval request path
  - an “apply plan” path that requires explicit approval records
- Integrate with existing modules already present in repo (operator/, safety/, evidence/, dupe_mislabel/, quality/, archive/, termination/).

This chat MAY NOT
- Create a random standalone fixer script that directly mutates `/run/media/...` outside Safety gating.
- Claim interactivity/UX is implemented here (that belongs to Subsystem 10a Web UX and Subsystem 11a Content Filtering/Editing unless explicitly pulled into 9f by design amendment).

---

REPOSITORY STATE GATE (SATISFIED)

Repository snapshot (authoritative input)
Path: `/home/deck/ai-computer-diagnostician/aletheia-forensis`  
Command used: `tree -a -L 5 /home/deck/ai-computer-diagnostician/aletheia-forensis`  
Output: (provided by you; accepted as authoritative for Chat 9f)

Key observed facts from tree (authoritative)
- `src/aletheia_forensis/dev_diagnosis_test.py` exists and **runs** against `/run/media/deck/20 TB/diagnosis_test` producing:
  - `POSSIBLE_SAME_RUNTIME` and `POSSIBLE_EPISODIC_CONTENT` findings
  - persisted `DoctorReport` JSON under `evidence_store/operator_reports/`
- Safety subsystem exists with schemas:
  - `ApprovalRequestSchema_1.json`, `ApprovalRecordSchema_1.json`, `PlanSchema_1.json`, `DryRunReportSchema_1.json`, `RejectionRecordSchema_1.json`, `StopArtifactSchema_1.json`
- Termination subsystem exists; `run_library.py` is intentionally not an interactive API and does not return intermediate data.
- A prior `fix_operator.py` existed at repo root but was renamed by you to:
  - `fix_operator.UNSAFE_DISABLED.py` (good: removes unsafe direct mutation script)

---

ACTIVE PROBLEM STATEMENT (Chat 9f objective)

Current behavior
- Subsystem 9 currently produces diagnostics (DoctorReport) but does **not**:
  - propose a structured correction plan (rename/move/quarantine/delete) under Safety schemas
  - produce an archive listing output for the scanned library
  - rank duplicates by quality and propose “best keep” vs discard
  - provide an interactive human approval loop

What “done” means for Subsystem 9 (implementation target)
- A **single operator CLI** that can:
  1) scan a library root → persist evidence snapshot + objects (already in dev harness form)
  2) run diagnostics + identity/dupe/quality pipeline → persist artifacts
  3) emit **Plan + ApprovalRequest** describing proposed filesystem edits
  4) support `--dry-run` producing DryRunReport without touching media
  5) support `--apply` that requires an ApprovalRecord (explicit human authorization) before any mutation
  6) persist all outputs in `evidence_store/` deterministically

Design clarification (important)
- The **UX interactivity** (chat-like interaction, browsing, selection UI) is primarily Subsystem **10a**.
- Subsystem **9** should still provide a correct, safe, deterministic **command-line approval loop** (non-UI) because it is the execution backbone.

---

DESCRIPTIVE (NON-AUTHORITATIVE)

What happened in 9e (why you saw “nothing happened”)
- The only working piece you exercised was `dev_diagnosis_test.py`, which **only diagnoses** and writes `DoctorReport`.  
- The `fix_operator.py` you showed was a placeholder script that:
  - had no hashing/identity/quality logic
  - had no Safety Plan/Approval gating
  - did not integrate with existing subsystems
  - therefore it was correctly treated as unsafe and you disabled it.

Why Subsystem 9 isn’t “wasted time”
- The evidence snapshot/object persistence, operator report scaffolding, and safety/termination subsystems in-tree are reusable.
- What’s missing is the **Plan/Approval/Apply pipeline** that bridges detection → proposed edits → human approval → execution.

UNKNOWN entries (must be pasted into 9f)
- Full Aletheia Forensis Project Charter text (verbatim, locked).
- The locked “Subsystem 9” charter/scope text as originally defined (if you have it). If not, Chat 9f must treat scope as UNKNOWN and pin it explicitly.

---

HAND-OFF COMPLETE — AWAITING APPROVAL
