# User operating contract v4 and historical handoff

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9o. AI Operator _ Library Doctor_698d429b-428c-8331-97ad-3684c255f9c8.raw.json` (blob `57072655871bcbebf13d7c5b1a1c3b3f31959447`); Markdown blob `35570f575783053e99f9f6fbc07c1ef1071c9705`. Historical evidence only, not new authorization or runtime certification.

## Source user message `9305ba47-8d30-47e9-895a-563ccb523ab1`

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

now is the perfect time to hand this off to 9p using this template. 

---

## Source user message `2edad242-a5b7-45a7-b94e-578a664ce272`

do not include this in the hand-off, I will upload it in the next chat.

---

## Source user message `c67d94d3-30c8-49c9-a136-3c0950c24230`

but I still need you to give me the rest of the hand-off

---

## Source assistant message `c9def3f9-225c-4d58-83fb-ec19f635f48d`

Understood.

Below is the **complete hand-off body for 9p**, excluding the repository tree (which you will paste there).

You will paste this into 9p and then append:

- PROJECT CHARTER (VERBATIM)  
- MISSION STATEMENT (VERBATIM)  
- Governance status  
- Repository tree snapshot  

Then 9p will begin.

---

# UNIVERSAL OPERATING CONTRACT & HAND-OFF — 9p

STATUS: CONTINUATION CHECKPOINT — SUBSYSTEM 9

---

## CHAT PHASE DECLARATION

HAND-OFF ONLY

This is a continuation of Subsystem 9 (Full-Library Forensic Diagnosis).

This is NOT:

- AI integration
- Advisory activation
- CorrectionPlan execution
- Subsystem 8 modification

Subsystem 9 must be sealed before proceeding.

---

# PROJECT CONTEXT

Subsystem 9 Scope:

Authoritative full-library forensic diagnosis of:

```
/run/media/deck/20_TB/media_library
```

Completed Actions:

- 7.8 TB hashed (5870 files)
- EvidenceSnapshot persisted
- EvidenceObjects persisted
- DoctorReport generated
- Duplicate groups identified: 523
- Conservative reclaimable: ~2255.82 GiB
- Episodic candidate refs: 4809 files
- Runtime bucket groups: 592
- Dev harness assertion bug corrected
- Deterministic summary artifact generated

Artifacts of Record:

Doctor Report:
```
evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json
```

Derived Artifacts:
```
work/duplicate_filehash_groups.txt
work/duplicate_filehash_groups_reclaimable_sorted.txt
work/episodic_candidates_paths.txt
work/dev_diagnosis_summary.json
```

---

# GOVERNANCE STATUS

Subsystem 9: IN PROGRESS (sealing phase)

Immutable in this chat:

- EvidenceSnapshot ID:  
  blake3:9508aea26d0f15d7a233045a15e44eecff85c97fe4f2d560e92e18f26bde4e2c

- DoctorReport ID:  
  dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e

Explicitly forbidden changes:

- No re-hashing full library
- No modification of EvidenceObjects
- No destructive file operations
- No activation of Subsystem 8
- No CorrectionPlan execution
- No AI integration
- No scope expansion

If anything unclear → write UNKNOWN.

---

# AUTHORITY BOUNDARIES

This chat MAY:

- Finalize dev_diagnosis_test harness
- Emit deterministic summary artifacts
- Improve human-readable outputs
- Normalize final validation logic
- Prepare Subsystem 9 for lock

This chat MAY NOT:

- Re-run 24-hour scans
- Modify existing evidence artifacts
- Perform deletions
- Activate advisory AI
- Cross subsystem boundaries

---

# SUBSYSTEM 9 DEFINITION OF DONE

Subsystem 9 is complete when:

1. dev_diagnosis_test terminates cleanly
2. No post-run assertions can invalidate successful scan
3. Deterministic summary artifact emitted automatically
4. Duplicate groups clearly enumerated
5. Reclaimable space quantified
6. Episodic references enumerated
7. No manual scripts required to interpret results
8. Stop-state declared RESOLVED

---

# CURRENT STATE

Forensic phase: COMPLETE  
Validation harness: CLEANED  
Summary artifact: GENERATED  
Presentation layer: PARTIAL  
Execution layer: OUT OF SCOPE  

Remaining objective:

Seal Subsystem 9 with:

- Clean deterministic termination
- Human-usable outputs
- No open dev artifacts
- Clear lock declaration

---

# CONTINUATION RULE

After repository tree is provided and gates satisfied:

Assistant must:

1. Confirm repository state
2. Confirm file integrity
3. Perform exactly one step
4. STOP

Continuation signal:

```
.
```

means proceed exactly one step.

---

END OF HAND-OFF BODY

You now:

1. Open 9p
2. Paste the contract
3. Paste charter verbatim
4. Paste mission verbatim
5. Paste governance state
6. Paste repository tree
7. Then stop

9p will take over under strict contract discipline.

Stopping here.
