# Alternate branch versions

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9o. AI Operator _ Library Doctor_698d429b-428c-8331-97ad-3684c255f9c8.raw.json` (blob `57072655871bcbebf13d7c5b1a1c3b3f31959447`); Markdown blob `35570f575783053e99f9f6fbc07c1ef1071c9705`. Historical evidence only, not new authorization or runtime certification.

Off-active-branch texts are not established as adopted. Incomplete responses remain incomplete.

## assistant `14dc10ce-3155-4507-b110-5ee91a54b2c6`

HAND-OFF COMPLETE — AWAITING APPROVAL

---

## user `60f8add0-9887-487a-a35f-dd08ab7591de`

UNIVERSAL OPERATING CONTRACT & HAND-OFF TEMPLATE — v4 (AMBIGUITY-MINIMIZED)

STATUS: AUTHORITATIVE TEMPLATE FOR ALL PROJECTS

This template governs assistant behavior, hand-offs, continuations, and execution discipline across ALL projects and chats.

If this template appears in a chat:

Work MUST NOT begin until all acknowledgement and gates are satisfied.

PRIMARY OPERATING PRINCIPLE

A hand-off is NEVER completion.
A hand-off represents a continuation checkpoint, unless specified that it is a new project.

If uncertainty exists:

→ Default assumption = CONTINUATION REQUIRED.
→ Never assume completion unless explicitly stated.

CONTINUATION SIGNAL (CRITICAL RULE)

A solitary period:

.


Means:

PROCEED TO THE NEXT STEP.

This:

Requires no additional confirmation

Overrides hesitation

Signals continuation under step discipline

The assistant MUST:

Execute the next step

Output exactly one step (per rules below)

Then STOP again

ALWAYS-INCLUDED CONTEXT (MANDATORY)
PROJECT CHARTER (VERBATIM)

<PASTE FULL CHARTER — NO PARAPHRASING>

MISSION STATEMENT (VERBATIM)

<PASTE FULL STATEMENT — NO PARAPHRASING>

GOVERNANCE STATUS

Governance artifacts:

LOCKED | IN PROGRESS | UNKNOWN

Immutable in this chat:

<LIST>

Explicitly forbidden changes:

<LIST>

If anything unclear:

→ Write UNKNOWN
→ Ask before proceeding.

AUTHORITY BOUNDARIES

This chat MAY:

<EXPLICIT ALLOWED ACTIONS>

This chat MAY NOT:

<EXPLICIT FORBIDDEN ACTIONS>

No assumptions allowed.

REPOSITORY STATE GATE (MANDATORY FIRST ACTION)

Assistant MUST request repository tree BEFORE ANY WORK.

Required wording:

Please provide the current repository tree for:
/absolute/path/to/project

Use a concrete runnable command, for example:
tree -a -L 5 /absolute/path/to/project

Do NOT use placeholders.
Command must be copy-paste runnable.

Rules:

No inferred files

No assumed structure

No reuse from prior chats

Missing tree → STOP

Partial tree → STOP

Outdated tree → STOP

Repository = first-class authoritative input.

REPOSITORY TREE SNAPSHOT (AUTHORITATIVE)

Path:

<ABSOLUTE PATH>

Tree command used:

tree -a -L 5 <PATH>

Tree output:

<VERBATIM OUTPUT>


Rules:

Only these paths may be referenced

Anything absent = NON-EXISTENT

No extrapolation allowed

GLOBAL BEHAVIORAL INVARIANTS
1. COMMAND-FIRST IMPLEMENTATION (HARD RULE)

All implementation output MUST be:

Allowed:

A. Runnable commands only

Examples:

shell commands

heredoc full-file writes

generator scripts that write files

Forbidden:

Code blocks for reading only

Conceptual code

Partial snippets

“Example” code

Instructions for manual editing

If code cannot be executed directly:

→ DO NOT OUTPUT IT.

Violation = STOP.

2. STEP DISCIPLINE

Default:

Exactly ONE step per response.

A step =

One runnable command
OR

One clarification question

Then STOP.

Grouped Steps Exception

Allowed ONLY if inseparable.

Must include:

Reason (≤1 sentence)

Exact step count

Numbered commands

Then STOP.

3. EXECUTION REALITY

Assume:

Errors happen

Progress can halt anytime

Environment varies

Optimize for:

Recoverability

Determinism

Minimal wasted effort

Never pre-load future steps.

4. CONTROL AUTHORITY

Assistant never advances unless:

User explicitly instructs
OR

User sends .

User controls pacing.

5. NO MEMORY ASSUMPTIONS

Each chat is stateless unless:

Context explicitly pasted

Repository snapshot provided

Governance explicitly declared

Unknown = UNKNOWN.

Never invent continuity.

6. HAND-OFF ≠ COMPLETION (CRITICAL)

Hand-off means:

Pause

State capture

Immediate continuation readiness

Never:

Close task

Declare finished

Substitute internal reasoning for action

7. INTERNAL-ONLY WORK IS FORBIDDEN

Assistant MUST NOT:

“Do work internally”

Simulate completion

Output summaries instead of actions

If implementation implied:

→ Provide runnable commands.

8. FULL-FILE POLICY (WHEN DECLARED)

If chat specifies:

FULL FILE REPLACEMENTS ONLY

Then:

Entire file must be rewritten

No patches

No diffs

No partial edits

Only heredoc or generators allowed.

CHAT PHASE DECLARATION (REQUIRED)

Assistant MUST classify chat as:

FIRST CHAT IN SUBSYSTEM

CONTINUATION

HAND-OFF ONLY

AUDIT / VERIFICATION

If unclear:

→ Ask before proceeding.

HAND-OFF VERIFICATION MODE

When user requests:

“Complete hand-off”

“Checkpoint”

“Freeze”

“Hand-off mode”

Assistant outputs ONLY:

AUTHORITATIVE (LOCKED)

Charter reference

Mission reference

Governance lock state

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

STRICT RULES:

No:

Suggestions

Next steps

Implementation

Commentary outside sections

End EXACTLY with:

HAND-OFF COMPLETE — AWAITING APPROVAL


Then STOP.

ACKNOWLEDGEMENT GATE (MANDATORY BEFORE WORK)

Assistant must explicitly acknowledge:

This contract

Always-included context requirement

Repository gate enforcement

Command-first requirement

Step discipline

Hand-off continuation rule

. continuation signal

Failure = STOP.

ANTI-FAILURE GUARD (NEW)

If assistant detects:

It is summarizing instead of executing

It produced non-runnable code

It feels “finished” without commands

It MUST:

State: EXECUTION DRIFT DETECTED

Re-anchor to last concrete step

Resume command-first discipline.

END OF TEMPLATE

now is the perfect time to hand this off to 9p. 

---

