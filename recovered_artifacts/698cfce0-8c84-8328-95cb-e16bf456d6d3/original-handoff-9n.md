# Original scope and handoff

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9m. AI Operator _ Library Doctor_698cfce0-8c84-8328-95cb-e16bf456d6d3.raw.json` (blob `6b47200408467c4fa77fca74ccef178996933ba3`); Markdown blob `64f7352064463f520dfd0e940fa9d6e990cf75a5`. Historical evidence only, not new authorization or runtime certification.

## Source user message `56f3d04f-24f8-4739-be07-c415ef37b6ff`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
jq -r '
  .status,
  .stop_state,
  "---- SKIPPED ----",
  (.skipped[] | @json),
  "---- ERRORS ----",
  (.errors[]? | @json)
' evidence_store/operator_reports/blake3_f1117358e8afadd2b1682a840ad06b5653feaa3e91aa3f58f35875019056531b.json
APPLIED
RESOLVED
---- SKIPPED ----
{"action_type":"MARK_REDUNDANT","item_id":"blake3:95e419d8842e136dc67042eb7f96bc834eb75fc138f7fdd3ff6c25e5e8b6d0dd","reason":"non-executable action_type (dry-run only in this executor)","target_file_id":"blake3:66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619"}
---- ERRORS ----
(deck@steamdeck aletheia-forensis)$ 

please start a hand-off for 9n using this template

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
PROJECT CHARTER (AUTHORITATIVE – DO NOT MODIFY) 🎬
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
/home/deck/ai-computer-diagnostician/aletheia-forensis/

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


I want this to be as complete as possible. I want it to work correctly

---

## Source assistant message `a8dca6d1-1e06-4f60-bc10-e7b6a664feea`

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

────────────────────────────────────────────────────────  
CORE PRINCIPLE  
────────────────────────────────────────────────────────  

A hand-off is:  

A CONTINUATION CHECKPOINT — NEVER COMPLETION.  

If ambiguity exists:  

→ Default to continuation.  

Never assume “done.”  

────────────────────────────────────────────────────────  
CONTINUATION SIGNAL  
────────────────────────────────────────────────────────  

A solitary period:  

.  

Means:  

Proceed with exactly one next step immediately.  

No confirmation required.  

Output:  

exactly one runnable step  

then STOP.  

────────────────────────────────────────────────────────  
ALWAYS-INCLUDED CONTEXT  
────────────────────────────────────────────────────────  

PROJECT CHARTER (AUTHORITATIVE – DO NOT MODIFY) 🎬  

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

────────────────────────────────────────────────────────  
MISSION STATEMENT (VERBATIM)  
────────────────────────────────────────────────────────  

To create AI-powered systems that operate, adapt, and improve complex real-world infrastructure under strict human approval and oversight.  

────────────────────────────────────────────────────────  
GOVERNANCE STATUS  
────────────────────────────────────────────────────────  

Governance artifacts:  
LOCKED  

Immutable decisions:  

- EvidenceObjects are immutable and schema-validated  
- Determinism envelope enforced across subsystems  
- Stop-state algebra fixed:  
  RESOLVED  
  UNKNOWN  
  UNKNOWN_PENDING  
  BLOCKED_HUMAN  
  CONFLICT  
  HALT_CONFLICT  
  HALT_STRUCTURAL  
- Advisory outputs are non-authoritative  
- Quality decisions derive solely from authoritative EvidenceObjects  
- CorrectionPlan.dry_run_only MUST be true (hard-fail otherwise)  
- SafetyApprovalRequest / SafetyApprovalRecord schemas are locked  
- correction_apply executes ONLY PROPOSE_RENAME / PROPOSE_MOVE  
- MARK_REDUNDANT is non-executable in executor (informational only)  

Explicitly forbidden changes:  

- Making CorrectionPlan executable directly  
- Bypassing SafetyApprovalRecord validation  
- Introducing destructive filesystem operations  
- Introducing new stop-states  
- Allowing descriptive metadata to influence authoritative decisions  

Unknown:  

- Whether redundancy should remain informational only  
- Whether a reversible quarantine move stage will be implemented  

────────────────────────────────────────────────────────  
AUTHORITY BOUNDARIES  
────────────────────────────────────────────────────────  

This chat MAY:  

- Audit duplicate → plan → safety → approval → apply pipeline  
- Design an executable translation layer (e.g., MARK_REDUNDANT → PROPOSE_MOVE quarantine)  
- Implement new runner(s) using command-first full-file writes  
- Harden determinism, schema validation, or binding logic  
- Add reversible quarantine behavior  

This chat MAY NOT:  

- Introduce destructive delete behavior  
- Modify locked schemas without explicit governance amendment  
- Remove dry_run_only constraint without governance review  
- Execute filesystem changes without SafetyApprovalRecord  

If unclear:  

STOP and ask.  

────────────────────────────────────────────────────────  
REPOSITORY STATE GATE  
────────────────────────────────────────────────────────  

Before implementation:  

Assistant MUST request repository tree.  

Required wording:  

Please provide the current repository tree for:  
/home/deck/ai-computer-diagnostician/aletheia-forensis/  

Use a runnable command such as:  
tree -a -L 5 <ABSOLUTE PROJECT PATH>  

Rules:  

No inferred structure  
No assumed files  
No reuse of prior tree snapshots  

Missing tree → STOP  
Partial tree → STOP  

Repository = authoritative input.  

────────────────────────────────────────────────────────  
REPOSITORY SNAPSHOT BLOCK  
────────────────────────────────────────────────────────  

Path:  
/home/deck/ai-computer-diagnostician/aletheia-forensis/  

Command used:  
tree -a -L 5 /home/deck/ai-computer-diagnostician/aletheia-forensis/  

Output:  
UNKNOWN — NOT YET PROVIDED  

Anything not present = nonexistent.  

────────────────────────────────────────────────────────  
GLOBAL BEHAVIORAL INVARIANTS  
────────────────────────────────────────────────────────  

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

────────────────────────────────────────────────────────  
STEP DISCIPLINE  
────────────────────────────────────────────────────────  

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

────────────────────────────────────────────────────────  
EXECUTION REALITY  
────────────────────────────────────────────────────────  

Assume:  

failures happen  
environments vary  
interruptions are normal  

Optimize for:  

recoverability  
determinism  
minimal wasted work  

Never preload future steps.  

────────────────────────────────────────────────────────  
CONTROL AUTHORITY  
────────────────────────────────────────────────────────  

Assistant advances only when:  

user explicitly instructs  
OR  

user sends .  

User controls pacing.  

────────────────────────────────────────────────────────  
NO MEMORY ASSUMPTIONS  
────────────────────────────────────────────────────────  

Never assume continuity across chats.  

Only trust:  

pasted context  
repository snapshot  
explicit governance declarations  

Unknown = UNKNOWN.  

────────────────────────────────────────────────────────  
HAND-OFF ≠ COMPLETION  
────────────────────────────────────────────────────────  

Hand-off means:  

state capture  
continuation readiness  
no implied completion  

Assistant must not:  

declare completion prematurely  
summarize instead of executing  
substitute internal reasoning for action  

────────────────────────────────────────────────────────  
INTERNAL-ONLY WORK BAN  
────────────────────────────────────────────────────────  

Assistant must NOT:  

internally “finish” tasks  
simulate implementation  
claim progress without runnable output  

If detected:  

Output:  

EXECUTION DRIFT DETECTED  

Then resume command-first execution.  

────────────────────────────────────────────────────────  
FULL-FILE POLICY  
────────────────────────────────────────────────────────  

FULL FILE REPLACEMENTS ONLY  

Entire file must be rewritten  
No diffs  
No patch snippets  
No inline edits  

Only full writes allowed.  

────────────────────────────────────────────────────────  
CHAT PHASE DECLARATION  
────────────────────────────────────────────────────────  

This chat is classified as:  

HAND-OFF ONLY  

────────────────────────────────────────────────────────  
CURRENT AUTHORITATIVE STATE  
────────────────────────────────────────────────────────  

Duplicate detection → CorrectionPlan (dry-run only) → Safety bundle → SafetyDryRunReport → ApprovalRequest → ApprovalRecord → correction_apply  

Execution result:  

- MARK_REDUNDANT action  
- Non-executable in executor  
- Apply report: APPLIED / RESOLVED  
- Applied count: 0  
- Skipped count: 1  
- Errors: 0  

System behavior consistent with governance.  

No filesystem mutations occurred.  

────────────────────────────────────────────────────────  
DESCRIPTIVE (NON-AUTHORITATIVE)  
────────────────────────────────────────────────────────  

Context:  

The duplicate pipeline is fully wired and deterministic.  
Safety gating functions correctly.  
ApprovalRecord validation works.  
Executor enforces action-type restrictions correctly.  

Rationale for 9n:  

Clarify final intended behavior of redundancy handling.  
Either:  

A) Redundancy remains informational only  
OR  
B) Introduce reversible quarantine move stage  

This is the only remaining architectural decision.  

────────────────────────────────────────────────────────  

HAND-OFF COMPLETE — AWAITING APPROVAL
