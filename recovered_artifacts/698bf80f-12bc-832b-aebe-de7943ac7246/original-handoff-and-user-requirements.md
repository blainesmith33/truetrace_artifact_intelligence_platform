# Original contract and operator requirements

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9l. AI Operator _ Library Doctor_698bf80f-12bc-832b-aebe-de7943ac7246.raw.json` (blob `8d77689cb1e0adb2de8c662fd965b2178a3b408b`); Markdown blob `c18f035c710d4db945a8e32af40363b0d8140bfa`. Historical evidence only, not new authorization or runtime certification.

## Source user message `7f0857fa-726a-45d8-9504-48eff003f819`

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

MISSION STATEMENT (VERBATIM)

To create AI-powered systems that operate, adapt, and improve complex real-world infrastructure under strict human approval and oversight.

GOVERNANCE STATUS

Governance artifacts: LOCKED

Immutable decisions (authoritative, already enforced in codebase as of repo snapshot):

Evidence hierarchy: authoritative evidence dominates; descriptive metadata is non-authoritative.

Determinism envelope binding required (file_hash/bytes, extractor hashes, schema_version, policy_snapshot_id, evidence_snapshot_id, model_hash if used, advisory_retrieval_set_id if referenced).

Schema compatibility/version enforcement: unsupported schema versions hard-fail.

Stop-state algebra enforcement: only RESOLVED, UNKNOWN, UNKNOWN_PENDING, BLOCKED_HUMAN, CONFLICT, HALT_CONFLICT, HALT_STRUCTURAL.

Advisory non-authority: advisory outputs cannot influence decisions or stop-state transitions; display/explanation only.

Safety gating: no destructive actions without explicit human approval; reversible actions only.

Explicitly forbidden changes:

Introducing new stop-states or aliases.

Allowing descriptive metadata to affect decisions.

Allowing advisory data to affect identity/quality/stop-state resolution.

Relaxing schema validation or determinism envelope binding.

Any “silent” execution of corrective actions without Subsystem 5 approval artifacts.

AUTHORITY BOUNDARIES

This chat MAY:

Diagnose why the end-to-end “run library” invocation does not behave like a CLI.

Add/adjust a proper CLI wrapper entry point that drives the existing subsystems (command-first, full-file writes only).

Add tests validating the CLI contract and preventing regression (no-ops, exit codes, help output).

Add minimal ergonomic tooling to run the pipeline deterministically (without changing locked subsystem behavior).

This chat MAY NOT:

Change locked subsystem semantics (identity, quality, dupe/mislabel, safety, termination, archive, advisory).

Bypass safety approval gates or make any destructive filesystem changes outside the existing correction_apply runner.

Introduce new schemas or mutate locked schemas without explicit governance amendment.

Treat descriptive filenames/folders as authoritative evidence.

REPOSITORY STATE GATE

Repository tree provided and authoritative.

REPOSITORY SNAPSHOT BLOCK

Path:

/home/deck/ai-computer-diagnostician/aletheia-forensis/

Command used:

tree -a -L 5 /home/deck/ai-computer-diagnostician/aletheia-forensis/

Output:

/home/deck/ai-computer-diagnostician/aletheia-forensis/
├── capability
│ ├── global_odds
│ └── Hubjidsa091!.md
├── config
│ └── policies
│ └── snapshots
│ └── blake3
│ ├── blake3_26b3e7bab060152aec0d0f1d33f61d4b14326d035cdb092d5d7b3773ba358e34.json
│ ├── blake3_338de18b317082d537a6165697cba64fc2d7725eda9cf6cd742daef20157fab1.json
│ ├── blake3_600c8e6be45d788f449db881db8d46c5fd8bfe23965da71a9eafc60476662feb.json
│ ├── blake3_694bd00810b07b4df07fd45c8dec660faafa3b400ef5fae2fe14b16a78d8e743.json
│ ├── blake3_7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9.json
│ ├── blake3_9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1.json
│ ├── blake3_a14fcbfdaf7e10989277133cbdb1e943ac8ed08a8b7a9c8184c043308cf51e5f.json
│ ├── blake3_f03b753c8499e99de9499f1b53bdb2ed9962735e34f844485dd374c74340fe76.json
│ └── blake3_fc9f1301c02960bbe06ddbcc980c065ce616af41d7b07a158d9b9e51eb7d342d.json
├── evidence_store
│ ├── artifacts
│ │ └── blake3
│ ├── gaps
│ │ └── blake3
│ │ └── e1
│ │ └── blake3:e1153d620a12dba4f2275b82f5d6c10f790f5053edccdf1126bf26e1d5466a5e.json
│ ├── index
│ ├── objects
│ │ └── blake3
│ │ ├── bl
│ │ │ ├── blake3:1927386a0c423e055cdacd70a09328ea955c31dc7a73fba1e31bf1805790e2e2.json
│ │ │ ├── blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811.json
│ │ │ ├── blake3:3a7681dac5b023ab9e293ec8fa77489bfcdc3731de71ec23353a141b65ea49a8.json
│ │ │ ├── blake3:3c7aadc0659bdc0b14a79c54666a5043e0c28174084a099ac427dce7127bb8a6.json
│ │ │ ├── blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a.json
│ │ │ ├── blake3:52f79c3bc2cc261a25948a7130d24fbd49cf217f1a0f8aa9e4ab0c41ed1f160f.json
│ │ │ ├── blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9.json
│ │ │ ├── blake3:5c43b1bb446c948f46a9116687e3ed228ebaed5a8f1697fd14cb7d3840f1129b.json
│ │ │ ├── blake3:665330d5b7b02d54affd4a03c33236707c5aa9be6d8db75671cc1a83c0208994.json
│ │ │ ├── blake3:6da08133c293788d3cdcd54c972d2ecb2080adda987e89a12b5251d26dc2d007.json
│ │ │ ├── blake3:8284814db0080a421f7ce7d00964eb1130eed7c8e7e528faee68ceb5b6f422c1.json
│ │ │ ├── blake3:9d36b8ccfe263aff7c5a199711a707503d97a60a5de1cb0078b0807deb562edb.json
│ │ │ ├── blake3:b0e853f2d7c888fcaae8c4f4b8f21665420725e13ef95285e1d43b5adbaec719.json
│ │ │ ├── blake3:b973ccd1f483b14a43da0abd4657cfd42988bbab714dcab150b87f0aec30b689.json
│ │ │ ├── blake3:dbcbec1c716baaa894d2e7f30f80e2fa1e1f39bc74e13b618593da89843aece6.json
│ │ │ ├── blake3:ea789e90677574f35e0595a0fba91a22e74ea49eb9491fae7ae11cdd643a1dd9.json
│ │ │ ├── blake3:f3ff40674950baa15b5d1ebb7fd390f0d9a355b0d844b2e4c7371a1484ac25d0.json
│ │ │ └── blake3:fdb5a073bc5f03db1b54a53903f76d6bee507ea0a462879a3a88e5474ead616c.json
│ │ ├── blake3:0667b774a90b8f30b2cd6133e2609290563ba4f82f865a8ee6d826ea261b23fa.json
│ │ ├── blake3:0db5536029bdf7976f4a1a9ca998d5f9c06b80b36f6c221f4640e886ede39385.json
│ │ ├── blake3:197c622e49d2436ba1b08fffcaeec9ec9080534d2fa0e9282de2d15c6ea2d69b.json
│ │ ├── blake3:19cd3f120d200f1c94e2c70213075efa60788f2be863669c068384b288028a37.json
│ │ ├── blake3:22d4c9bdda37528be47067fbc202dc269c616ef6044ed0288fa289ea7f960762.json
│ │ ├── blake3:236156508e24f8ecac9f5dc924fb972005c47cd03f98f9aba4c48d99405d26a5.json
│ │ ├── blake3:41a59bbdf43cd77f8a21fab1708f9852fd0811bf0f390a242eea119a774fa549.json
│ │ ├── blake3:4ff510827f2d2aef73b615798a44f2c24c871b9fe51e4130852047b52d244af7.json
│ │ ├── blake3:532fb8a6f289d18ebceea6b199dc0082bf91d6fad0603b07ba0f58ee22e0e83a.json
│ │ ├── blake3:55d2e00be8122cd6969d9e1779c0366a1fd91b0f1a2dc5f484cf48f91002085c.json
│ │ ├── blake3:6b725e1cd5746d755371e972f627abd99b01ba2e44a3a78f061882c5e7a77d41.json
│ │ ├── blake3:bfb673fcf8f7ebc131413590773de70c0ca96803bfd54e276211e7b91208dd12.json
│ │ ├── blake3:c045efcd7972b0362671d0dd3a59becefdd3a0b9e9278511b56141ad144cfe1f.json
│ │ └── blake3:ccc99d78cf4553334bbef6f1a3337a1cff83938c0d0a5bee8436596a9b2873c8.json
│ ├── operator_reports
│ │ ├── dr_15822978ce3a4685359c62bd04600c4e0a239ff19855d354fe92408501b24a0c.json
│ │ ├── dr_472c3491474004d780e8c60d1175a4ea555416aa99c50275a0ac863c52bf2b79.json
│ │ ├── dr_6d05b7d545e0edf3a95af79a74a646e63bd606a0479b8dcdcda8eb6c507d62cf.json
│ │ ├── dr_8ca22c2e4bcb6c0fb2b28f7c80d9cbd4b90cd7b6b2af42b2a73fc192a1b734f8.json
│ │ ├── dr_937db5770a7c8e7dbe47363fbcd707b6df17877873ecbd1198e1654a009d642f.json
│ │ ├── dr_9a2f3cf3aea0c8bbc7fc6ced71456c004a1ed780ee0356bac3202f2e339f2f02.json
│ │ ├── dr_a31c3d8fcbcf42393761ab01cae28066464dc987f706c6314e3401d9f493ef1f.json
│ │ └── dr_e3717a3956c00526897226cc87b28ec3e95f0d22ef8c107c20fa7c00315c20d3.json
│ ├── plans
│ │ └── correction_plans
│ │ └── blake3
│ │ └── blake3_e7e4d926d4fa64245d66d85666be1dc06fe35556e4efcbb6297b630f3d2093c6.json
│ ├── quarantine
│ │ ├── corrupted
│ │ ├── partial
│ │ └── unreadable
│ ├── reports
│ │ ├── correction_dry_run
│ │ │ └── blake3
│ │ └── safety_bundle
│ │ └── blake3
│ │ ├── blake3_1a0397371c036d515cee68d9925920e2b90cde00d379db8c6750d9307caaef45.approval_request.json
│ │ ├── blake3_219a7e0c46dd3c5fd31f19e37e0336511271029257c87630d4cf31b652f14d93.safety_plan.json
│ │ ├── blake3_a68c5ee92e17b7dfae8f688163183c4aacdb59b7d351b2670c57221df6c1f1cc.safety_plan.json
│ │ ├── blake3_a9f0456ba99883b2163d5d646417a2dbf0d93271441507323e088f2d0dc1999e.dry_run.json
│ │ ├── blake3_bfd55f5eb9c70464cc671bb4bec975df9cde7676ac1d66fd7b7161ed98f036ab.approval_request.json
│ │ └── blake3_d0a3ba60a8dc59d14cacf661f35a50d05fe66380aac906298334561648c6f434.approval_request.json
│ └── snapshots
│ └── blake3
│ ├── blake3_3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954.json
│ ├── blake3_477853680ca78942677f1a439ab7d3c0f644e979f0c49380e962f28b545724fa.json
│ ├── blake3_566ed231ddd57c356a50b3d367d03cb2a800d470655319df3f206824f2d439cc.json
│ ├── blake3_61132980b808f3dd1fed305bb4c3d598997f5537d62adcecc74ef9fbd50a3589.json
│ ├── blake3_7d7f35587217c007f95d4d4820ef2872ad6fd547e80d9e8b354106e00e9473f2.json
│ ├── blake3_919f58f8949963193dc0f1936171dbfefea2cf28b7db3205096e959193ef9436.json
│ ├── blake3_cb8bbfdacadfbe91e16fda15ee70b431009b52f05b4d3e0da95e30306c0c00a3.json
│ └── blake3_e566097dbeebf1cbe834e60990190e3a12db7d16ce4ae40df7e73864e1d2837b.json
├── fix_operator.UNSAFE_DISABLED.py
├── logs
│ └── sessions
│ ├── quality_persist_optionB_2026-02-10T16:28:37-07:00.log
│ ├── run_library_20260211T031107Z.err.log
│ └── run_library_20260211T031107Z.out.log
├── pytest.ini
├── src
│ └── aletheia_forensis
│ ├── run_library.py
│ ├── runners
│ │ ├── dupe_mislabel_snapshot.py
│ │ ├── quality_snapshot.py
│ │ ├── correction_plan_snapshot.py
│ │ ├── correction_dry_run.py
│ │ ├── correction_apply.py
│ │ └── operator_reports.py
│ └── … (full contents already in provided tree)
└── work
├── bin
│ └── run_both.sh
└── sessions

138 directories, 522 files

(Anything not present = nonexistent.)

RECORDED STATE (NO INTERPRETATION)

User attempted to run python -m aletheia_forensis.run_library ... from Konsole.

First attempt caused Konsole to terminate (user-described “crashed Konsole”).

Second attempt produced no visible output.

Inspection showed src/aletheia_forensis/__main__.py does not exist, so python -m aletheia_forensis is not available.

python -m aletheia_forensis.run_library --help produced no output, consistent with run_library.py not being a CLI.

The dupe/mislabel snapshot runner successfully produced a correction plan:

PLAN_ID: blake3:e7e4d926d4fa64245d66d85666be1dc06fe35556e4efcbb6297b630f3d2093c6

PLAN_ITEMS_LEN: 0

Written to: evidence_store/plans/correction_plans/blake3/blake3_e7e4d926d926...d2093c6.json

Safety bundle was built from that plan and written to:

dry run: .../blake3_a9f0456b....dry_run.json

safety plan: .../blake3_219a7e0c....safety_plan.json

approval request: .../blake3_bfd55f5e....approval_request.json

The dry run report indicated:

would_happen: NO_OP with notes NO_VALID_PLAN_ITEMS

stop_state: BLOCKED_HUMAN

approval_request_allowed: false

User ran a repository-wide ripgrep for the all-zero blake3 sentinel and found stale artifacts containing it.

User deleted stale artifacts containing the all-zero sentinel from:

correction_plans

correction_dry_run reports

safety_bundle reports

After deletion and regeneration, ripgrep confirmed no remaining all-zero sentinel in those directories.

DESCRIPTIVE CONTEXT (NON-AUTHORITATIVE)

The immediate failure mode is ergonomic/runtime: run_library.py is present but appears not to expose a runnable CLI interface; invoking via -m yields no output, confusing the operator.

Current pipeline pieces exist and work as modules/runners, but there is no clearly discoverable “one command” entry point for end-to-end operation from shell.

The system is producing correction plans and safety bundles correctly, but the dupe/mislabel runner produced a plan with zero items in this run, leading to a safety dry-run NO_OP and a BLOCKED_HUMAN stop-state.

The Konsole termination is not yet proven to be a Python crash vs terminal/session issue; logs exist under logs/sessions/run_library_20260211T031107Z.*.

EXPLICIT UNKNOWNS (PRESERVED)

UNKNOWN: Exact cause of Konsole termination (Python segfault vs terminal/tab/session failure).

UNKNOWN: Intended “one true” operator entry point (should it be run_library or a new CLI wrapper / runner).

UNKNOWN: Whether run_library.py is intentionally non-CLI (library-only) or missing an intended CLI harness.

UNKNOWN: Whether Subsystem 9 “Operator / Library Doctor” is intended to supply the user-facing CLI.

REQUIRED NEXT ACTION (BLOCKING)

Establish an authoritative, runnable CLI entry point (or document the intended runner) so the operator can execute the pipeline without guessing module semantics.

HAND-OFF COMPLETE — AWAITING APPROVAL

This IS chat 9l, please acknowledge

---

## Source user message `82624bc7-822b-4434-8193-b801f4f6e1e4`

I don't want you to remain silent and paste code. I want you to explain what you're doing, not just paste code for me to guess what you want

---

## Source user message `866fb391-74fb-4fff-817b-85816b13f9ff`

no, just keep going, I'll stop when I can't go any further
