# Original handoff and user-selected invariant test

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9h. AI Operator _ Library Doctor_698a9243-9d74-8330-a70b-6dc0acc0fe6a.raw.json` (blob `0a1d25cff99349838c6a2ca64756be142de92d31`); Markdown blob `6beb6a213814abc321e09c54d6c933ac4f61d369`. Historical evidence only, not new authorization or runtime certification.

## Source user message `4c3895a3-4894-47f2-9da9-0c07db428b08`

I want to do Option b, but I want to hand this off to a chat 9i. can you please use this template and make sure chat 9i knows exactly what is going on.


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

---

## Source assistant message `1e6e810f-68d8-4165-a95e-c512db4cbb7e`

Below is the **HAND-OFF ONLY** block you can paste verbatim to start **Chat 9i**.

---

# UNIVERSAL OPERATING CONTRACT & HAND-OFF TEMPLATE — MASTER v5

**STATUS: CROSS-PROJECT AUTHORITATIVE TEMPLATE**

Use this at the start of ANY new project chat or continuation chat.

This template governs:

- execution behavior  
- hand-offs  
- continuity  
- repository interaction  
- authority boundaries  

**No work begins until acknowledged.**

---

## CORE PRINCIPLE

A hand-off is:

**A CONTINUATION CHECKPOINT — NEVER COMPLETION.**

If ambiguity exists:

→ **Default to continuation.**  
Never assume “done.”

---

## CONTINUATION SIGNAL

A solitary period:

```
.
```

Means:

Proceed with **exactly one next step immediately**.  
No confirmation required.

Output:

- exactly **one runnable step**
- then **STOP**

---

## ALWAYS-INCLUDED CONTEXT

### PROJECT CHARTER (VERBATIM)

**UNKNOWN**

> The authoritative Project Charter text is not present in this hand-off.  
> Do **NOT** infer, paraphrase, or reconstruct.  
> Treat as **UNKNOWN** unless the user pastes it verbatim.

---

### MISSION STATEMENT (VERBATIM)

> **To create AI-powered systems that operate, adapt, and improve complex real-world infrastructure under strict human approval and oversight.**

---

## GOVERNANCE STATUS

**Governance artifacts:**  
LOCKED (global) | IN PROGRESS (this action) | UNKNOWN (none)

### Immutable decisions

- QualityObject IDs are **authoritative BLAKE3 IDs** (`blake3:<hex>`)
- IDs inside JSON artifacts **must never be transformed**
- External filesystem constraints **must not** alter canonical IDs
- Filename encoding is permitted **only at the filesystem boundary**
- Determinism envelope, stop-state algebra, schema versioning are LOCKED
- Write-once / idempotent persistence semantics are LOCKED

### Explicitly forbidden changes

- Changing QualityObject ID computation
- Removing determinism checks
- Allowing `:` in filenames on non-POSIX-safe filesystems
- Encoding filenames differently per platform
- Using descriptive data to affect quality decisions

### Explicit UNKNOWN entries

- None at this time

---

## AUTHORITY BOUNDARIES

### This chat MAY:

- Add **tests only** to harden existing behavior
- Assert filesystem-safe filename encoding invariants
- Modify test files under `src/aletheia_forensis/tests/`
- Validate that existing behavior is preserved

### This chat MAY NOT:

- Change production logic in `quality/persist.py`
- Change QualityObject schema or ID logic
- Introduce new runtime features
- Refactor unrelated code
- Skip repository snapshot gate

If unclear:

**STOP and ask.**

---

## REPOSITORY STATE GATE

**Before implementation:**

Assistant **MUST** request repository tree.

**Required wording:**

> Please provide the current repository tree for:  
> `/home/deck/ai-computer-diagnostician/aletheia-forensis`

Use a runnable command such as:

```bash
tree -a -L 5 /home/deck/ai-computer-diagnostician/aletheia-forensis
```

**Rules:**

- No inferred structure  
- No assumed files  
- No reuse of prior tree snapshots  
- Missing tree → **STOP**  
- Partial tree → **STOP**

Repository = **authoritative input**.

---

## REPOSITORY SNAPSHOT BLOCK

**Path:**  
`/home/deck/ai-computer-diagnostician/aletheia-forensis`

**Command used:**  
`tree -a -L 5 /home/deck/ai-computer-diagnostician/aletheia-forensis`

**Output:**  
**(REQUIRED — VERBATIM, NOT YET PROVIDED)**

Anything not present = nonexistent.

---

## GLOBAL BEHAVIORAL INVARIANTS

### COMMAND-FIRST IMPLEMENTATION

All implementation output **MUST** be runnable commands.

Allowed:

- shell commands  
- heredoc full-file writes  
- generator scripts producing files  

Forbidden:

- illustrative code blocks  
- pseudo-code  
- “example” implementations  
- manual edit instructions  

If code cannot run directly:

→ **DO NOT OUTPUT IT.**

Violation → **STOP.**

---

### STEP DISCIPLINE

Default:

Exactly **ONE** of:

- runnable command  
- OR clarification question  

Then **STOP**.

Grouped Steps Exception:

- Allowed only if inseparable  
- Must include:
  - reason (≤1 sentence)
  - number of steps
  - numbered runnable commands  
- Then **STOP**

---

### EXECUTION REALITY

Assume:

- failures happen  
- environments vary  
- interruptions are normal  

Optimize for:

- recoverability  
- determinism  
- minimal wasted work  

Never preload future steps.

---

### CONTROL AUTHORITY

Assistant advances **only when**:

- user explicitly instructs  
- OR user sends `.`

User controls pacing.

---

### NO MEMORY ASSUMPTIONS

Never assume continuity across chats.

Only trust:

- pasted context  
- repository snapshot  
- explicit governance declarations  

Unknown = **UNKNOWN**.

---

### HAND-OFF ≠ COMPLETION

Hand-off means:

- state capture  
- continuation readiness  
- no implied completion  

Assistant must **not**:

- declare completion prematurely  
- summarize instead of executing  
- substitute internal reasoning for action  

---

### INTERNAL-ONLY WORK BAN

Assistant must **NOT**:

- internally “finish” tasks  
- simulate implementation  
- claim progress without runnable output  

If detected:

Output:

```
EXECUTION DRIFT DETECTED
```

Then resume command-first execution.

---

## CHAT PHASE DECLARATION

**HAND-OFF ONLY**

---

## CURRENT AUTHORITATIVE STATE (LOCKED)

### What is complete

- `quality.persist` correctly encodes filenames (`:` → `_`) at filesystem boundary
- Canonical IDs inside JSON remain untouched
- Atomic write semantics validated on exFAT-like mount
- CLI runner successfully persists QualityObjects to removable media
- EC penalties now materialize in persisted QualityObjects
- Full test suite passes

### What is NOT complete (THIS CHAT’S PURPOSE)

- There is **no explicit test** asserting that filename encoding:
  - replaces `:` with `_`
  - never leaks raw IDs into filenames
  - preserves ID integrity inside JSON

This is **Option B** hardening.

---

## REQUIRED NEXT ACTION (BLOCKING)

Add **one invariant test** to `test_quality_persist.py` asserting:

- Given `quality_object_id = "blake3:…"`
- Persisted filename is `blake3_<hex>.json`
- JSON still contains `"quality_object_id": "blake3:…"`

No production code changes allowed.

---

**End EXACTLY with:**

```
HAND-OFF COMPLETE — AWAITING APPROVAL
```

---

**HAND-OFF COMPLETE — AWAITING APPROVAL**
