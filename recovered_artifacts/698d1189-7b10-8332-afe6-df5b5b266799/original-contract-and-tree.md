# Original charter and actual repository tree

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9n. AI Operator _ Library Doctor_698d1189-7b10-8332-afe6-df5b5b266799.raw.json` (blob `205ee3012c2e1fd38796c9075be111d60757ceda`); Markdown blob `fc0f6b0612edbd0999c7b2241ef7e1625aebb8f6`. Historical evidence only, not new authorization or runtime certification.

## Source user message `9c860219-b4fc-4d5e-9111-f6d92af83bc9`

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

EvidenceObjects are immutable and schema-validated

Determinism envelope enforced across subsystems

Stop-state algebra fixed:
RESOLVED
UNKNOWN
UNKNOWN_PENDING
BLOCKED_HUMAN
CONFLICT
HALT_CONFLICT
HALT_STRUCTURAL

Advisory outputs are non-authoritative

Quality decisions derive solely from authoritative EvidenceObjects

CorrectionPlan.dry_run_only MUST be true (hard-fail otherwise)

SafetyApprovalRequest / SafetyApprovalRecord schemas are locked

correction_apply executes ONLY PROPOSE_RENAME / PROPOSE_MOVE

MARK_REDUNDANT is non-executable in executor (informational only)

Explicitly forbidden changes:

Making CorrectionPlan executable directly

Bypassing SafetyApprovalRecord validation

Introducing destructive filesystem operations

Introducing new stop-states

Allowing descriptive metadata to influence authoritative decisions

Unknown:

Whether redundancy should remain informational only

Whether a reversible quarantine move stage will be implemented

────────────────────────────────────────────────────────
AUTHORITY BOUNDARIES
────────────────────────────────────────────────────────

This chat MAY:

Audit duplicate → plan → safety → approval → apply pipeline

Design an executable translation layer (e.g., MARK_REDUNDANT → PROPOSE_MOVE quarantine)

Implement new runner(s) using command-first full-file writes

Harden determinism, schema validation, or binding logic

Add reversible quarantine behavior

This chat MAY NOT:

Introduce destructive delete behavior

Modify locked schemas without explicit governance amendment

Remove dry_run_only constraint without governance review

Execute filesystem changes without SafetyApprovalRecord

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

MARK_REDUNDANT action

Non-executable in executor

Apply report: APPLIED / RESOLVED

Applied count: 0

Skipped count: 1

Errors: 0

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

please acknowledge this IS chat 9n

---

## Source user message `92fe33de-ebdb-4779-afe9-33701bc9b2e3`

ok, I know that hand-off restricted your ability to talk to me. I WANT you to explain what we're doing before we do it for each step. I don't want you to hand me a block of code without knowing what I'm supposed to be doing.

---

## Source user message `0bbe21ae-3337-41bd-bf4d-4347729e013d`

I want this subsystem to be as complete and functionally accurate as possible. 

---

## Source user message `cec79f5e-09df-44cd-b08d-b56bea54cbfc`

(126)(deck@steamdeck aletheia-forensis)$ tree -a -L 5 /home/deck/ai-computer-diagnostician/aletheia-forensis/
/home/deck/ai-computer-diagnostician/aletheia-forensis/
├── capability
│   ├── global_odds
│   └── Hubjidsa091!.md
├── config
│   └── policies
│       └── snapshots
│           └── blake3
│               ├── blake3_26b3e7bab060152aec0d0f1d33f61d4b14326d035cdb092d5d7b3773ba358e34.json
│               ├── blake3_338de18b317082d537a6165697cba64fc2d7725eda9cf6cd742daef20157fab1.json
│               ├── blake3_600c8e6be45d788f449db881db8d46c5fd8bfe23965da71a9eafc60476662feb.json
│               ├── blake3_694bd00810b07b4df07fd45c8dec660faafa3b400ef5fae2fe14b16a78d8e743.json
│               ├── blake3_7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9.json
│               ├── blake3_9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1.json
│               ├── blake3_a14fcbfdaf7e10989277133cbdb1e943ac8ed08a8b7a9c8184c043308cf51e5f.json
│               ├── blake3_f03b753c8499e99de9499f1b53bdb2ed9962735e34f844485dd374c74340fe76.json
│               └── blake3_fc9f1301c02960bbe06ddbcc980c065ce616af41d7b07a158d9b9e51eb7d342d.json
├── evidence_store
│   ├── artifacts
│   │   └── blake3
│   ├── gaps
│   │   └── blake3
│   │       └── e1
│   │           └── blake3:e1153d620a12dba4f2275b82f5d6c10f790f5053edccdf1126bf26e1d5466a5e.json
│   ├── index
│   ├── location_index
│   │   └── blake3
│   │       └── 85
│   │           └── blake3:853c9d7560145106177fea61675f4eeefdcd0dd9dffdda7a1d3023202507f7df.json
│   ├── objects
│   │   └── blake3
│   │       ├── bl
│   │       │   ├── blake3:148b7f726bac86ca725581a6a3bf8209c1d5d0640a9c5769a3124f6109498b0c.json
│   │       │   ├── blake3:1927386a0c423e055cdacd70a09328ea955c31dc7a73fba1e31bf1805790e2e2.json
│   │       │   ├── blake3:2614dc6199397e98bac6f348225bc9b49b5f608eacd6d2522fd3a560b9c74b2f.json
│   │       │   ├── blake3:271a89c2e0006348209ffdc403a197524bb46688327612a1a92cf3e9f0ce6a18.json
│   │       │   ├── blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811.json
│   │       │   ├── blake3:3a7681dac5b023ab9e293ec8fa77489bfcdc3731de71ec23353a141b65ea49a8.json
│   │       │   ├── blake3:3c7aadc0659bdc0b14a79c54666a5043e0c28174084a099ac427dce7127bb8a6.json
│   │       │   ├── blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a.json
│   │       │   ├── blake3:52f79c3bc2cc261a25948a7130d24fbd49cf217f1a0f8aa9e4ab0c41ed1f160f.json
│   │       │   ├── blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9.json
│   │       │   ├── blake3:5c43b1bb446c948f46a9116687e3ed228ebaed5a8f1697fd14cb7d3840f1129b.json
│   │       │   ├── blake3:665330d5b7b02d54affd4a03c33236707c5aa9be6d8db75671cc1a83c0208994.json
│   │       │   ├── blake3:6da08133c293788d3cdcd54c972d2ecb2080adda987e89a12b5251d26dc2d007.json
│   │       │   ├── blake3:8284814db0080a421f7ce7d00964eb1130eed7c8e7e528faee68ceb5b6f422c1.json
│   │       │   ├── blake3:9d36b8ccfe263aff7c5a199711a707503d97a60a5de1cb0078b0807deb562edb.json
│   │       │   ├── blake3:b0e853f2d7c888fcaae8c4f4b8f21665420725e13ef95285e1d43b5adbaec719.json
│   │       │   ├── blake3:b973ccd1f483b14a43da0abd4657cfd42988bbab714dcab150b87f0aec30b689.json
│   │       │   ├── blake3:cad38cda65cabe99d19cf924452bf200f7f92f7fea9cc194ff8a05ae168a54e3.json
│   │       │   ├── blake3:dbcbec1c716baaa894d2e7f30f80e2fa1e1f39bc74e13b618593da89843aece6.json
│   │       │   ├── blake3:ea789e90677574f35e0595a0fba91a22e74ea49eb9491fae7ae11cdd643a1dd9.json
│   │       │   ├── blake3:f3ff40674950baa15b5d1ebb7fd390f0d9a355b0d844b2e4c7371a1484ac25d0.json
│   │       │   └── blake3:fdb5a073bc5f03db1b54a53903f76d6bee507ea0a462879a3a88e5474ead616c.json
│   │       ├── blake3:0667b774a90b8f30b2cd6133e2609290563ba4f82f865a8ee6d826ea261b23fa.json
│   │       ├── blake3:0db5536029bdf7976f4a1a9ca998d5f9c06b80b36f6c221f4640e886ede39385.json
│   │       ├── blake3:197c622e49d2436ba1b08fffcaeec9ec9080534d2fa0e9282de2d15c6ea2d69b.json
│   │       ├── blake3:19cd3f120d200f1c94e2c70213075efa60788f2be863669c068384b288028a37.json
│   │       ├── blake3:22d4c9bdda37528be47067fbc202dc269c616ef6044ed0288fa289ea7f960762.json
│   │       ├── blake3:236156508e24f8ecac9f5dc924fb972005c47cd03f98f9aba4c48d99405d26a5.json
│   │       ├── blake3:41a59bbdf43cd77f8a21fab1708f9852fd0811bf0f390a242eea119a774fa549.json
│   │       ├── blake3:4ff510827f2d2aef73b615798a44f2c24c871b9fe51e4130852047b52d244af7.json
│   │       ├── blake3:532fb8a6f289d18ebceea6b199dc0082bf91d6fad0603b07ba0f58ee22e0e83a.json
│   │       ├── blake3:543a916713fa1ed9a94961dbb69ba0aa775d8dabed35c2bd16b56062c0e14710.json
│   │       ├── blake3:55d2e00be8122cd6969d9e1779c0366a1fd91b0f1a2dc5f484cf48f91002085c.json
│   │       ├── blake3:6b725e1cd5746d755371e972f627abd99b01ba2e44a3a78f061882c5e7a77d41.json
│   │       ├── blake3:bfb673fcf8f7ebc131413590773de70c0ca96803bfd54e276211e7b91208dd12.json
│   │       ├── blake3:c045efcd7972b0362671d0dd3a59becefdd3a0b9e9278511b56141ad144cfe1f.json
│   │       ├── blake3:ccc99d78cf4553334bbef6f1a3337a1cff83938c0d0a5bee8436596a9b2873c8.json
│   │       └── blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6.json
│   ├── operator_reports
│   │   ├── blake3_f1117358e8afadd2b1682a840ad06b5653feaa3e91aa3f58f35875019056531b.json
│   │   ├── dr_15822978ce3a4685359c62bd04600c4e0a239ff19855d354fe92408501b24a0c.json
│   │   ├── dr_472c3491474004d780e8c60d1175a4ea555416aa99c50275a0ac863c52bf2b79.json
│   │   ├── dr_6d05b7d545e0edf3a95af79a74a646e63bd606a0479b8dcdcda8eb6c507d62cf.json
│   │   ├── dr_8ca22c2e4bcb6c0fb2b28f7c80d9cbd4b90cd7b6b2af42b2a73fc192a1b734f8.json
│   │   ├── dr_937db5770a7c8e7dbe47363fbcd707b6df17877873ecbd1198e1654a009d642f.json
│   │   ├── dr_9a2f3cf3aea0c8bbc7fc6ced71456c004a1ed780ee0356bac3202f2e339f2f02.json
│   │   ├── dr_a31c3d8fcbcf42393761ab01cae28066464dc987f706c6314e3401d9f493ef1f.json
│   │   ├── dr_af6bbe55de349e464bf66f362fac6326573ad8d5a4e8030e33dc81799c1e863c.json
│   │   └── dr_e3717a3956c00526897226cc87b28ec3e95f0d22ef8c107c20fa7c00315c20d3.json
│   ├── plans
│   │   └── correction_plans
│   │       └── blake3
│   │           ├── blake3_18e56a99df301237411408aaf8c5d85414574b23163e6b9b90fc42afbba6397e.json
│   │           ├── blake3_1eb7a3dee12c9e35de08f5d92d48c89a25c7a11c99fec44ba83e763ddee5c0f0.json
│   │           ├── blake3_40fd61884e56aeeb912314aabc1c77e94493b37c012a2ec61d59c8166fd70c87.json
│   │           ├── blake3_e7c60c90346615a716bc99e760927c250273c5aaac70861050b55694ab9a6340.json
│   │           └── blake3_e7e4d926d4fa64245d66d85666be1dc06fe35556e4efcbb6297b630f3d2093c6.json
│   ├── quarantine
│   │   ├── corrupted
│   │   ├── partial
│   │   └── unreadable
│   ├── reports
│   │   ├── correction_dry_run
│   │   │   └── blake3
│   │   │       ├── blake3_1392044912ef04d96bc526d64cec70203192cf692755fc714bdbb804a098dabd.json
│   │   │       ├── blake3_2fd7ea0cb84a209ba369e73cb22eaf166a019bc1b94105f2f7f0e4af14a9b827.json
│   │   │       ├── blake3_8e8e35173706b2a48279b23c6a97a6cd59b9b19f4aaa5f44c4fda95163121e51.json
│   │   │       └── blake3_e450b6b4004a512b4a2bd0139b753d7d22b57bbd42760cb3dd46e3cbae9d605e.json
│   │   └── safety_bundle
│   │       └── blake3
│   │           ├── blake3_1a0397371c036d515cee68d9925920e2b90cde00d379db8c6750d9307caaef45.approval_request.json
│   │           ├── blake3_219a7e0c46dd3c5fd31f19e37e0336511271029257c87630d4cf31b652f14d93.safety_plan.json
│   │           ├── blake3:26930bcf152fe0c2bdead0d65e724394e7599d855d8912c894aeb7b26b2dd819.safety_plan.json
│   │           ├── blake3:8e8e35173706b2a48279b23c6a97a6cd59b9b19f4aaa5f44c4fda95163121e51.dry_run.json
│   │           ├── blake3_a68c5ee92e17b7dfae8f688163183c4aacdb59b7d351b2670c57221df6c1f1cc.safety_plan.json
│   │           ├── blake3_a9f0456ba99883b2163d5d646417a2dbf0d93271441507323e088f2d0dc1999e.dry_run.json
│   │           ├── blake3:b0b7b6d8f152665ca6b14e206bafa5af3bf0252c47d25f742c603151b261eb2a.approval_request.json
│   │           ├── blake3:b3490e7a3de1f3ed518fbf1e7ce7a437cdf96291684d2f26c5f0455c2dbc548d.approval_record.json
│   │           ├── blake3_bfd55f5eb9c70464cc671bb4bec975df9cde7676ac1d66fd7b7161ed98f036ab.approval_request.json
│   │           └── blake3_d0a3ba60a8dc59d14cacf661f35a50d05fe66380aac906298334561648c6f434.approval_request.json
│   └── snapshots
│       └── blake3
│           ├── blake3_38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec.json
│           ├── blake3_3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954.json
│           ├── blake3_477853680ca78942677f1a439ab7d3c0f644e979f0c49380e962f28b545724fa.json
│           ├── blake3_566ed231ddd57c356a50b3d367d03cb2a800d470655319df3f206824f2d439cc.json
│           ├── blake3_61132980b808f3dd1fed305bb4c3d598997f5537d62adcecc74ef9fbd50a3589.json
│           ├── blake3_7d7f35587217c007f95d4d4820ef2872ad6fd547e80d9e8b354106e00e9473f2.json
│           ├── blake3_919f58f8949963193dc0f1936171dbfefea2cf28b7db3205096e959193ef9436.json
│           ├── blake3_cb8bbfdacadfbe91e16fda15ee70b431009b52f05b4d3e0da95e30306c0c00a3.json
│           └── blake3_e566097dbeebf1cbe834e60990190e3a12db7d16ce4ae40df7e73864e1d2837b.json
├── fix_operator.UNSAFE_DISABLED.py
├── logs
│   └── sessions
│       ├── quality_persist_optionB_2026-02-10T16:28:37-07:00.log
│       ├── run_library_20260211T031107Z.err.log
│       └── run_library_20260211T031107Z.out.log
├── .pytest_cache
│   ├── CACHEDIR.TAG
│   ├── .gitignore
│   ├── README.md
│   └── v
│       └── cache
│           ├── lastfailed
│           └── nodeids
├── pytest.ini
├── src
│   └── aletheia_forensis
│       ├── advisory
│       │   ├── build.py
│       │   ├── cli.py
│       │   ├── config.py
│       │   ├── explain.py
│       │   ├── hypotheses.py
│       │   ├── ids.py
│       │   ├── __init__.py
│       │   ├── language_guard.py
│       │   ├── load.py
│       │   ├── object.py
│       │   ├── post_run.py
│       │   ├── presentation.py
│       │   ├── __pycache__
│       │   │   ├── build.cpython-313.pyc
│       │   │   ├── cli.cpython-313.pyc
│       │   │   ├── config.cpython-313.pyc
│       │   │   ├── explain.cpython-313.pyc
│       │   │   ├── ids.cpython-313.pyc
│       │   │   ├── __init__.cpython-313.pyc
│       │   │   ├── language_guard.cpython-313.pyc
│       │   │   ├── load.cpython-313.pyc
│       │   │   ├── object.cpython-313.pyc
│       │   │   ├── post_run.cpython-313.pyc
│       │   │   ├── presentation.cpython-313.pyc
│       │   │   ├── retrieval_binding.cpython-313.pyc
│       │   │   ├── retrieval_ids.cpython-313.pyc
│       │   │   ├── retrieval_validate.cpython-313.pyc
│       │   │   ├── runner.cpython-313.pyc
│       │   │   └── validate.cpython-313.pyc
│       │   ├── retrieval_binding.py
│       │   ├── retrieval_ids.py
│       │   ├── retrieval_object.py
│       │   ├── retrieval_validate.py
│       │   ├── runner.py
│       │   ├── schemas
│       │   │   ├── AdvisoryPacketSchema_1.json
│       │   │   ├── __init__.py
│       │   │   ├── __pycache__
│       │   │   └── RetrievalSetSchema_1.json
│       │   ├── tests
│       │   │   ├── __pycache__
│       │   │   ├── test_advisory_import_boundary.py
│       │   │   ├── test_advisory_validation.py
│       │   │   ├── test_cli_contract.py
│       │   │   ├── test_cli.py
│       │   │   ├── test_import_boundary.py
│       │   │   ├── test_inertness.py
│       │   │   ├── test_language_guard.py
│       │   │   ├── test_non_consumption.py
│       │   │   ├── test_retrieval_binding_enforcement.py
│       │   │   ├── test_retrieval_set.py
│       │   │   ├── test_run_library_with_advisory_inertness.py
│       │   │   ├── test_schema_immutability.py
│       │   │   ├── test_schema_loader_isolation.py
│       │   │   └── test_schema_load.py
│       │   └── validate.py
│       ├── archive
│       │   ├── assemble.py
│       │   ├── build.py
│       │   ├── ids.py
│       │   ├── __init__.py
│       │   ├── naming.py
│       │   ├── naming_schemas.py
│       │   ├── naming_templates.py
│       │   ├── object.py
│       │   ├── output.py
│       │   ├── presentation.py
│       │   ├── __pycache__
│       │   │   ├── assemble.cpython-313.pyc
│       │   │   ├── build.cpython-313.pyc
│       │   │   ├── ids.cpython-313.pyc
│       │   │   ├── __init__.cpython-313.pyc
│       │   │   ├── naming.cpython-313.pyc
│       │   │   ├── naming_schemas.cpython-313.pyc
│       │   │   ├── naming_templates.cpython-313.pyc
│       │   │   ├── object.cpython-313.pyc
│       │   │   ├── output.cpython-313.pyc
│       │   │   └── presentation.cpython-313.pyc
│       │   ├── README.md
│       │   ├── schemas
│       │   │   ├── ArchiveEntrySchema_1.json
│       │   │   ├── ArchiveListSchema_1.json
│       │   │   ├── CatalogOutputSchema_1.json
│       │   │   ├── UnresolvedItemEntrySchema_1.json
│       │   │   └── UnresolvedListSchema_1.json
│       │   └── tests
│       │       ├── __pycache__
│       │       ├── test_catalog_assemble.py
│       │       ├── test_catalog_build.py
│       │       └── test_naming_renderer.py
│       ├── cli.py
│       ├── core
│       │   ├── constants.py
│       │   ├── hashing.py
│       │   ├── ids.py
│       │   ├── __pycache__
│       │   │   ├── constants.cpython-313.pyc
│       │   │   ├── hashing.cpython-313.pyc
│       │   │   ├── ids.cpython-313.pyc
│       │   │   └── serialization.cpython-313.pyc
│       │   └── serialization.py
│       ├── dev_diagnosis_test.py
│       ├── dev_file_location_index.py
│       ├── dev_smoke.py
│       ├── dev_smoke_quality.py
│       ├── dupe_mislabel
│       │   ├── canonical.py
│       │   ├── correction_plan.py
│       │   ├── duplicate_cluster.py
│       │   ├── duplicate_object.py
│       │   ├── identity_scope.py
│       │   ├── ids.py
│       │   ├── __init__.py
│       │   ├── mislabel_object.py
│       │   ├── persist.py
│       │   ├── __pycache__
│       │   │   ├── canonical.cpython-313.pyc
│       │   │   ├── correction_plan.cpython-313.pyc
│       │   │   ├── duplicate_cluster.cpython-313.pyc
│       │   │   ├── duplicate_object.cpython-313.pyc
│       │   │   ├── identity_scope.cpython-313.pyc
│       │   │   ├── ids.cpython-313.pyc
│       │   │   ├── __init__.cpython-313.pyc
│       │   │   ├── mislabel_object.cpython-313.pyc
│       │   │   ├── persist.cpython-313.pyc
│       │   │   └── validate.cpython-313.pyc
│       │   ├── schemas
│       │   │   ├── correction_plan.schema.json
│       │   │   ├── duplicate_cluster.schema.json
│       │   │   ├── duplicate_object.schema.json
│       │   │   ├── __init__.py
│       │   │   ├── mislabel_object.schema.json
│       │   │   └── __pycache__
│       │   └── validate.py
│       ├── evidence
│       │   ├── file_location_index.py
│       │   ├── gap.py
│       │   ├── __init__.py
│       │   ├── location_index.py
│       │   ├── object.py
│       │   ├── __pycache__
│       │   │   ├── file_location_index.cpython-313.pyc
│       │   │   ├── gap.cpython-313.pyc
│       │   │   ├── __init__.cpython-313.pyc
│       │   │   ├── location_index.cpython-313.pyc
│       │   │   ├── object.cpython-313.pyc
│       │   │   └── snapshot.cpython-313.pyc
│       │   └── snapshot.py
│       ├── identity
│       │   ├── build.py
│       │   ├── ids.py
│       │   ├── __init__.py
│       │   ├── object.py
│       │   ├── persist.py
│       │   ├── __pycache__
│       │   │   ├── build.cpython-313.pyc
│       │   │   ├── ids.cpython-313.pyc
│       │   │   ├── __init__.cpython-313.pyc
│       │   │   ├── object.cpython-313.pyc
│       │   │   └── persist.cpython-313.pyc
│       │   └── schema
│       ├── ids
│       │   ├── primitives.py
│       │   └── __pycache__
│       │       └── primitives.cpython-313.pyc
│       ├── __init__.py
│       ├── __main__.py
│       ├── operator
│       │   ├── build.py
│       │   ├── ids.py
│       │   ├── __init__.py
│       │   ├── object.py
│       │   ├── __pycache__
│       │   │   ├── build.cpython-313.pyc
│       │   │   ├── ids.cpython-313.pyc
│       │   │   ├── __init__.cpython-313.pyc
│       │   │   ├── runner.cpython-313.pyc
│       │   │   └── validate.cpython-313.pyc
│       │   ├── README.md
│       │   ├── runner.py
│       │   ├── schemas
│       │   │   ├── DoctorReportSchema_1.json
│       │   │   ├── __init__.py
│       │   │   ├── OperatorRunSchema_1.json
│       │   │   ├── OperatorScopeSchema_1.json
│       │   │   └── __pycache__
│       │   ├── tests
│       │   │   ├── __init__.py
│       │   │   ├── __pycache__
│       │   │   ├── test_doctor_report_determinism.py
│       │   │   ├── test_doctor_report_schema.py
│       │   │   ├── test_operator_doctor_report_persist.py
│       │   │   ├── test_operator_import_boundary.py
│       │   │   ├── test_operator_run_binding.py
│       │   │   └── test_operator_scope_validation.py
│       │   └── validate.py
│       ├── policy
│       │   ├── __pycache__
│       │   │   └── snapshot_store.cpython-313.pyc
│       │   └── snapshot_store.py
│       ├── provenance
│       │   ├── extractor_config.py
│       │   ├── extractor_provenance.py
│       │   ├── __init__.py
│       │   └── __pycache__
│       │       ├── extractor_config.cpython-313.pyc
│       │       ├── extractor_provenance.cpython-313.pyc
│       │       └── __init__.cpython-313.pyc
│       ├── __pycache__
│       │   ├── cli.cpython-313.pyc
│       │   ├── dev_diagnosis_test.cpython-313.pyc
│       │   ├── dev_file_location_index.cpython-313.pyc
│       │   ├── dev_movies_test.cpython-313.pyc
│       │   ├── dev_smoke.cpython-313.pyc
│       │   ├── dev_smoke_quality.cpython-313.pyc
│       │   ├── __init__.cpython-313.pyc
│       │   ├── __main__.cpython-313.pyc
│       │   └── run_library.cpython-313.pyc
│       ├── quality
│       │   ├── build.py
│       │   ├── compare_build.py
│       │   ├── compare.py
│       │   ├── ec.py
│       │   ├── enums.py
│       │   ├── errors.py
│       │   ├── __init__.py
│       │   ├── object.py
│       │   ├── persist.py
│       │   ├── pq.py
│       │   ├── __pycache__
│       │   │   ├── build.cpython-313.pyc
│       │   │   ├── compare_build.cpython-313.pyc
│       │   │   ├── compare.cpython-313.pyc
│       │   │   ├── ec.cpython-313.pyc
│       │   │   ├── enums.cpython-313.pyc
│       │   │   ├── errors.cpython-313.pyc
│       │   │   ├── __init__.cpython-313.pyc
│       │   │   ├── object.cpython-313.pyc
│       │   │   ├── persist.cpython-313.pyc
│       │   │   ├── pq.cpython-313.pyc
│       │   │   ├── schema.cpython-313.pyc
│       │   │   ├── signals.cpython-313.pyc
│       │   │   └── validate.cpython-313.pyc
│       │   ├── quality_object_schema_v1.json
│       │   ├── schema.py
│       │   ├── signals.py
│       │   └── validate.py
│       ├── run_library.py
│       ├── runners
│       │   ├── correction_apply.py
│       │   ├── correction_dry_run.py
│       │   ├── correction_plan_snapshot.py
│       │   ├── doctor_report_cli.py
│       │   ├── dupe_mislabel_snapshot.py
│       │   ├── __init__.py
│       │   ├── operator_reports.py
│       │   ├── __pycache__
│       │   │   ├── correction_apply.cpython-313.pyc
│       │   │   ├── correction_dry_run.cpython-313.pyc
│       │   │   ├── correction_plan_snapshot.cpython-313.pyc
│       │   │   ├── doctor_report_cli.cpython-313.pyc
│       │   │   ├── dupe_mislabel_snapshot.cpython-313.pyc
│       │   │   ├── __init__.cpython-313.pyc
│       │   │   ├── operator_reports.cpython-313.pyc
│       │   │   └── quality_snapshot.cpython-313.pyc
│       │   └── quality_snapshot.py
│       ├── safety
│       │   ├── build.py
│       │   ├── evaluator.py
│       │   ├── evaluator_types.py
│       │   ├── from_correction_plan.py
│       │   ├── ids.py
│       │   ├── __init__.py
│       │   ├── __pycache__
│       │   │   ├── build.cpython-313.pyc
│       │   │   ├── evaluator.cpython-313.pyc
│       │   │   ├── evaluator_types.cpython-313.pyc
│       │   │   ├── from_correction_plan.cpython-313.pyc
│       │   │   ├── ids.cpython-313.pyc
│       │   │   ├── __init__.cpython-313.pyc
│       │   │   ├── rejection.cpython-313.pyc
│       │   │   ├── schemas.cpython-313.pyc
│       │   │   ├── scope_lock.cpython-313.pyc
│       │   │   └── validate.cpython-313.pyc
│       │   ├── rejection.py
│       │   ├── schemas
│       │   │   ├── ApprovalRecordSchema_1.json
│       │   │   ├── ApprovalRequestSchema_1.json
│       │   │   ├── DryRunReportSchema_1.json
│       │   │   ├── PlanSchema_1.json
│       │   │   ├── RejectionRecordSchema_1.json
│       │   │   └── StopArtifactSchema_1.json
│       │   ├── schemas.py
│       │   ├── scope_lock.py
│       │   ├── tests
│       │   │   ├── __pycache__
│       │   │   ├── test_approval_validation.py
│       │   │   ├── test_build_min.py
│       │   │   ├── test_evaluator_determinism.py
│       │   │   ├── test_evaluator_happy_path.py
│       │   │   ├── test_evaluator_policy_rejection.py
│       │   │   ├── test_evaluator_structural_halts.py
│       │   │   ├── test_plan_validation.py
│       │   │   ├── test_rejection_record.py
│       │   │   ├── test_scope_lock_determinism.py
│       │   │   └── test_validate.py
│       │   └── validate.py
│       ├── schema
│       │   ├── __pycache__
│       │   │   └── validate.cpython-313.pyc
│       │   ├── schemas
│       │   │   ├── cut_descriptor.schema.json
│       │   │   ├── evidence_gap.schema.json
│       │   │   ├── evidence_object.schema.json
│       │   │   ├── file_location_index.schema.json
│       │   │   ├── identity_object.schema.json
│       │   │   ├── __init__.py
│       │   │   └── __pycache__
│       │   └── validate.py
│       ├── storage
│       │   ├── atomic.py
│       │   ├── locks.py
│       │   └── __pycache__
│       │       ├── atomic.cpython-313.pyc
│       │       └── locks.cpython-313.pyc
│       ├── termination
│       │   ├── absence.py
│       │   ├── admissibility.py
│       │   ├── claims.py
│       │   ├── dependencies.py
│       │   ├── determinism.py
│       │   ├── orchestrator.py
│       │   ├── outcomes.py
│       │   ├── propagate.py
│       │   ├── __pycache__
│       │   │   ├── absence.cpython-313.pyc
│       │   │   ├── admissibility.cpython-313.pyc
│       │   │   ├── claims.cpython-313.pyc
│       │   │   ├── dependencies.cpython-313.pyc
│       │   │   ├── determinism.cpython-313.pyc
│       │   │   ├── orchestrator.cpython-313.pyc
│       │   │   ├── outcomes.cpython-313.pyc
│       │   │   ├── propagate.cpython-313.pyc
│       │   │   ├── scope.cpython-313.pyc
│       │   │   ├── stop_states.cpython-313.pyc
│       │   │   ├── terminal.cpython-313.pyc
│       │   │   └── validate.cpython-313.pyc
│       │   ├── schemas
│       │   │   ├── ClaimAbsenceSchema_1.json
│       │   │   ├── ClaimDependencySchema_1.json
│       │   │   ├── ClaimSchema_1.json
│       │   │   ├── DeterminismEnvelopeSchema_1.json
│       │   │   ├── EvidenceAdmissibilitySchema_1.json
│       │   │   ├── StopStateSchema_1.json
│       │   │   └── TerminalOutputSchema_1.json
│       │   ├── scope.py
│       │   ├── stop_states.py
│       │   ├── terminal.py
│       │   ├── tests
│       │   │   ├── __pycache__
│       │   │   ├── test_absence_recording.py
│       │   │   ├── test_claim_outcomes_closed.py
│       │   │   ├── test_determinism_envelope_binding.py
│       │   │   ├── test_evidence_admissibility.py
│       │   │   ├── test_runtime_enforcement.py
│       │   │   ├── test_scope_exhaustiveness.py
│       │   │   ├── test_stop_state_propagation.py
│       │   │   ├── test_terminal_output_exclusivity.py
│       │   │   └── test_undefined_behavior_halts.py
│       │   └── validate.py
│       ├── tests
│       │   ├── __pycache__
│       │   │   ├── test_correction_apply.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_correction_dry_run.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_cut_descriptor_schema.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_dev_file_location_index.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_dev_smoke_subsystem1.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_dupe_mislabel_canonical.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_dupe_mislabel_correction_plan.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_dupe_mislabel_correction_plan_invariants.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_dupe_mislabel_correction_plan_persist.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_dupe_mislabel_determinism_shuffle.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_dupe_mislabel_duplicate_cluster.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_dupe_mislabel_duplicate_object.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_dupe_mislabel_ids.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_dupe_mislabel_integration_pipeline.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_dupe_mislabel_invariants_fuzzerlite.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_dupe_mislabel_negative_hardfails.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_dupe_mislabel_requirements_stop_states.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_dupe_mislabel_schema_required_fields.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_dupe_mislabel_tier3_hardening.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_dupe_mislabel_validate_strict.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_evidence_gap.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_evidence_object.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_evidence_snapshot_min.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_evidence_snapshot_persist_min.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_exstractor_config.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_extractor_provenance.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_file_location_index.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_identity_ids.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_identity_object_build.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_identity_object_invariants.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_identity_object_persist.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_identity_object_schema.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_ids_primitives.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_policy_snapshot_store.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_primitives.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_quality_build_min.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_quality_compare_build_min.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_quality_compare_min.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_quality_ec_min.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_quality_object_schema_v1.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_quality_persist.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_quality_pq_monotonicity.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_quality_pq_unknown_minimum_evidence.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_quality_snapshot_runner.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_safety_from_correction_plan.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_schema_validate_tripwire.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_toolchain_manifest_id.cpython-313-pytest-9.0.2.pyc
│       │   │   ├── test_toolchain_manifest_persist.cpython-313-pytest-9.0.2.pyc
│       │   │   └── test_toolchain_manifest_schema_v1.cpython-313-pytest-9.0.2.pyc
│       │   ├── test_correction_apply.py
│       │   ├── test_correction_dry_run.py
│       │   ├── test_cut_descriptor_schema.py
│       │   ├── test_dev_file_location_index.py
│       │   ├── test_dev_smoke_subsystem1.py
│       │   ├── test_dupe_mislabel_canonical.py
│       │   ├── test_dupe_mislabel_correction_plan_invariants.py
│       │   ├── test_dupe_mislabel_correction_plan_persist.py
│       │   ├── test_dupe_mislabel_correction_plan.py
│       │   ├── test_dupe_mislabel_determinism_shuffle.py
│       │   ├── test_dupe_mislabel_duplicate_cluster.py
│       │   ├── test_dupe_mislabel_duplicate_object.py
│       │   ├── test_dupe_mislabel_ids.py
│       │   ├── test_dupe_mislabel_integration_pipeline.py
│       │   ├── test_dupe_mislabel_invariants_fuzzerlite.py
│       │   ├── test_dupe_mislabel_negative_hardfails.py
│       │   ├── test_dupe_mislabel_requirements_stop_states.py
│       │   ├── test_dupe_mislabel_schema_required_fields.py
│       │   ├── test_dupe_mislabel_tier3_hardening.py
│       │   ├── test_dupe_mislabel_validate_strict.py
│       │   ├── test_evidence_gap.py
│       │   ├── test_evidence_object.py
│       │   ├── test_evidence_snapshot_min.py
│       │   ├── test_evidence_snapshot_persist_min.py
│       │   ├── test_exstractor_config.py
│       │   ├── test_extractor_provenance.py
│       │   ├── test_file_location_index.py
│       │   ├── test_identity_ids.py
│       │   ├── test_identity_object_build.py
│       │   ├── test_identity_object_invariants.py
│       │   ├── test_identity_object_persist.py
│       │   ├── test_identity_object_schema.py
│       │   ├── test_ids_primitives.py
│       │   ├── test_policy_snapshot_store.py
│       │   ├── test_primitives.py
│       │   ├── test_quality_build_min.py
│       │   ├── test_quality_compare_build_min.py
│       │   ├── test_quality_compare_min.py
│       │   ├── test_quality_ec_min.py
│       │   ├── test_quality_object_schema_v1.py
│       │   ├── test_quality_persist.py
│       │   ├── test_quality_pq_monotonicity.py
│       │   ├── test_quality_pq_unknown_minimum_evidence.py
│       │   ├── test_quality_snapshot_runner.py
│       │   ├── test_safety_from_correction_plan.py
│       │   ├── test_schema_validate_tripwire.py
│       │   ├── test_toolchain_manifest_id.py
│       │   ├── test_toolchain_manifest_persist.py
│       │   └── test_toolchain_manifest_schema_v1.py
│       ├── toolchain
│       │   ├── build.py
│       │   ├── __init__.py
│       │   ├── manifest.py
│       │   ├── persist.py
│       │   ├── platform.py
│       │   ├── __pycache__
│       │   │   ├── build.cpython-313.pyc
│       │   │   ├── __init__.cpython-313.pyc
│       │   │   ├── persist.cpython-313.pyc
│       │   │   ├── platform.cpython-313.pyc
│       │   │   ├── schema.cpython-313.pyc
│       │   │   └── validate.cpython-313.pyc
│       │   ├── schema.py
│       │   ├── schemas
│       │   │   └── toolchain_manifest.schema.json
│       │   └── validate.py
│       └── util
│           ├── atomic_write.py
│           ├── canonical_json.py
│           ├── json_io.py
│           └── __pycache__
│               ├── atomic_write.cpython-313.pyc
│               ├── canonical_json.cpython-313.pyc
│               └── json_io.cpython-313.pyc
├── tests
│   └── test_cli_entrypoint.py
├── .venv
│   ├── bin
│   │   ├── activate
│   │   ├── activate.csh
│   │   ├── activate.fish
│   │   ├── Activate.ps1
│   │   ├── jsonschema
│   │   ├── pip
│   │   ├── pip3
│   │   ├── pip3.13
│   │   ├── pygmentize
│   │   ├── py.test
│   │   ├── pytest
│   │   ├── python -> /usr/bin/python
│   │   ├── python3 -> python
│   │   └── python3.13 -> python
│   ├── .gitignore
│   ├── include
│   │   └── python3.13
│   ├── lib
│   │   └── python3.13
│   │       └── site-packages
│   │           ├── attr
│   │           ├── attrs
│   │           ├── attrs-25.4.0.dist-info
│   │           ├── blake3
│   │           ├── blake3-1.0.8.dist-info
│   │           ├── iniconfig
│   │           ├── iniconfig-2.3.0.dist-info
│   │           ├── jsonschema
│   │           ├── jsonschema-4.26.0.dist-info
│   │           ├── jsonschema_specifications
│   │           ├── jsonschema_specifications-2025.9.1.dist-info
│   │           ├── packaging
│   │           ├── packaging-26.0.dist-info
│   │           ├── pip
│   │           ├── pip-24.3.1.dist-info
│   │           ├── pluggy
│   │           ├── pluggy-1.6.0.dist-info
│   │           ├── __pycache__
│   │           ├── pygments
│   │           ├── pygments-2.19.2.dist-info
│   │           ├── py.py
│   │           ├── _pytest
│   │           ├── pytest
│   │           ├── pytest-9.0.2.dist-info
│   │           ├── referencing
│   │           ├── referencing-0.37.0.dist-info
│   │           ├── rpds
│   │           └── rpds_py-0.30.0.dist-info
│   ├── lib64 -> lib
│   └── pyvenv.cfg
└── work
    ├── bin
    │   └── run_both.sh
    └── sessions

142 directories, 552 files
(deck@steamdeck aletheia-forensis)$ 

it was already in the hand-off
