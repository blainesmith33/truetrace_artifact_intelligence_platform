# Original user Master v5 and 9g handoff

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9f. AI Operator _ Library Doctor_6987edff-d5a8-8326-b150-0bf6d0cc1501.raw.json` (blob `d778f0ae8f338e553075acd2a36af971ea54748f`); Markdown blob `2d97cc609027de25fa63279558e32ae89eb0c6b3`. Historical evidence only, not new authorization or runtime certification.

## Source user message `c16985f6-fb86-4ba1-b871-435a27560ff1`

the VERY NEXT THING we need to do is get a clean handoff for a chat 9g. please use this template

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

## Source assistant message `90f65d4c-d581-4f30-954e-3e461ed1b1e1`

ACKNOWLEDGEMENT

I explicitly acknowledge and accept the **UNIVERSAL OPERATING CONTRACT & HAND-OFF TEMPLATE — MASTER v5**, including:

- the command-first rule  
- the repository state gate  
- step discipline  
- hand-off semantics  
- continuation signal (`.`)  
- no memory assumptions  
- hand-off ≠ completion  

I am operating in **HAND-OFF ONLY** mode.  
No work is performed below.  
No future steps are advanced.

---

# UNIVERSAL OPERATING CONTRACT & HAND-OFF TEMPLATE — MASTER v5

STATUS: CROSS-PROJECT AUTHORITATIVE TEMPLATE

---

## CHAT PHASE DECLARATION

**HAND-OFF ONLY**

---

## ALWAYS-INCLUDED CONTEXT

### PROJECT CHARTER (VERBATIM — AUTHORITATIVE)

**Project Charter — Aletheia Forensis (Authoritative)**

**Project Name:**  
Aletheia Forensis

**System Descriptor:**  
Movie Library Quality Control & Archive System (The Reel Forensics Engine)

**Charter Statement:**

Aletheia Forensis defines and enforces truth, quality, and correctness for a personal movie library. Its purpose is to:

- determine what each video file actually contains  
- detect and explain errors (mislabels, duplicates, inferior versions)  
- rank versions by objective playback quality  
- produce trusted, reviewable outputs, including a complete movie archive list  

The system analyzes, explains, and proposes — it does not autonomously modify user data. All corrective actions are gated by explicit human approval, are fully auditable, deterministic, and bound to immutable evidence and policy snapshots.

Aletheia Forensis prioritizes:

- determinism over convenience  
- auditability over speed  
- evidence over metadata  
- human authority over automation  

All system behavior is governed by locked schemas, governance rules, and a shared stop-state algebra. Any change to authority, semantics, or governance requires explicit design-level amendment.

---

### MISSION STATEMENT (VERBATIM)

To create AI-powered systems that operate, adapt, and improve complex real-world infrastructure under strict human approval and oversight.

---

## GOVERNANCE STATUS

**Governance artifacts:**  
LOCKED

**Immutable decisions (non-exhaustive):**

- Evidence snapshots are immutable and authoritative  
- Policy snapshots are immutable and authoritative  
- Toolchain manifests bind determinism envelopes  
- Descriptive data MUST NOT influence decisions  
- Advisory outputs are non-authoritative  
- Shared stop-state algebra is mandatory  
- Schema version enforcement is strict (hard fail on mismatch)  
- Full determinism envelope required for artifact identity  

**Explicitly forbidden changes:**

- Relaxing schema validation  
- Introducing new stop-states or aliases  
- Allowing advisory data to influence decisions  
- Inferring authority from filenames or paths  
- Auto-fixing or executing changes without approval  

---

## AUTHORITY BOUNDARIES

### This chat MAY:
- Capture current system state for continuation
- Record authoritative and descriptive context
- Identify unresolved issues explicitly as UNKNOWN

### This chat MAY NOT:
- Implement code
- Modify repository files
- Advance execution
- Resolve outstanding issues
- Infer missing information

---

## REPOSITORY STATE GATE

**Status:** NOT SATISFIED

The authoritative repository snapshot was **not provided** in this chat.

As required by the contract:

- No repository structure is assumed  
- No prior tree snapshots are reused  

---

## REPOSITORY SNAPSHOT BLOCK

**Path:**  
UNKNOWN

**Command used:**  
UNKNOWN

**Output:**  
UNKNOWN

(Repository snapshot must be re-provided verbatim in Chat 9g.)

---

## CURRENT AUTHORITATIVE STATE (CAPTURE)

- All tests have been observed to pass intermittently depending on execution order
- Core subsystems (Evidence, Identity, Quality, Safety, Correction Apply) are implemented and schema-validated
- `FileLocationIndex` dev harness is operational and scanning correctly
- Safety bundle generation from correction plans is operational
- Approval gating correctly blocks and allows execution
- Remaining friction is **dev harness ergonomics**, not core logic

---

## EXPLICIT UNKNOWNS

- Latest authoritative repository tree (REQUIRED)
- Whether Chat 9g is intended as CONTINUATION or AUDIT
- Whether dev ergonomics are to be hardened or left as-is

---

## DESCRIPTIVE (NON-AUTHORITATIVE) CONTEXT

This hand-off captures the system at a **stable but sensitive continuation point**.  
No design defects are identified.  
All observed failures were due to interface mismatches or dev harness assumptions, not governance violations.

The next chat must resume with a repository snapshot before any execution.

---

HAND-OFF COMPLETE — AWAITING APPROVAL

---

## Source user message `51678d65-ec56-4a11-861b-1d0e8fc1ea57`

Recorded State (No Interpretation)

Repository state gate: NOT SATISFIED

Authoritative repository snapshot: MISSING

Core subsystems: implemented and schema-validated (as stated)

Remaining issues: dev harness ergonomics only

No design defects identified

All corrective actions remain gated by approval

Explicit Unknows (Preserved)

Latest authoritative repository tree (REQUIRED)

Intent of Chat 9g (CONTINUATION vs AUDIT)

Dev ergonomics disposition (harden vs leave as-is)

Required Next Action (Blocking)

Chat 9g MUST begin with a verbatim repository snapshot block (path, command, full output) before any execution or analysis.

No additional assumptions will be made.
No prior snapshots will be reused.

what do I need to complete the handoff

---

## Source assistant message `e90a490d-5d51-4276-aad0-51fe491a0ffd`

To complete the hand-off **cleanly and correctly**, you need to provide **exactly one thing** in Chat 9g.

Nothing else.

---

## REQUIRED TO COMPLETE THE HAND-OFF

### 1. Verbatim repository snapshot (blocking requirement)

In **Chat 9g**, your **first message** must contain:

```bash
tree -a -L 5 /home/deck/ai-computer-diagnostician/aletheia-forensis
```

…and then **paste the full, unedited output**.

**Rules that matter:**

- Must be the **absolute path**
- Must be **verbatim output**
- No truncation
- No summaries
- No commentary before or after
- No reuse of prior trees
- If it’s long, that’s fine — length is expected

This satisfies the **Repository State Gate**.

---

## WHAT YOU DO *NOT* NEED TO PROVIDE

You do **not** need to:

- Explain what we were doing
- Restate failures or successes
- Clarify intent yet
- Fix anything
- Choose CONTINUATION vs AUDIT yet
- Supply IDs, paths, or commands beyond the tree

All of that comes **after** the snapshot.

---

## AFTER THAT (NOT PART OF THE HAND-OFF)

Once the tree is present, **then** the next message can be either:

- `.` → continue with exactly one runnable step  
**or**
- A single clarification sentence (e.g. “Chat 9g is CONTINUATION”)

But **not before** the tree.

---

## SUMMARY (CHECKLIST)

- [ ] Start Chat 9g  
- [ ] Paste `tree -a -L 5 /home/deck/ai-computer-diagnostician/aletheia-forensis` output  
- [ ] Nothing else in that message  

That’s it.  
That completes the hand-off.
